"""What the tools count as a word: a run of letters, with its apostrophes, Russian stress marks (U+0301) and Arabic vowels.
Chinese is written without spaces: there each character counts."""
import re
import sys
from functools import lru_cache
from pathlib import Path

HAN = "\u3400-\u9fff"
SIGNS = "\u064b-\u0652\u0670"  # over and under the Arabic letters
WORD = re.compile(rf"[{HAN}]|(?:[^\W\d_{HAN}]|[\u0301{SIGNS}])+(?:['’][^\W\d_{HAN}]+)*")
ARABIC = re.compile("[\u0621-\u064a]")


def unvowelled(s):
    """Its letters: the Arabic vowel signs do not count."""
    return re.sub(f"[{SIGNS}]", "", s)


@lru_cache(None)
def arabic():
    sys.path.insert(0, str(Path(__file__).parent))
    import check_ar

    return check_ar, check_ar.Dictionary()


@lru_cache(None)
def plain(word):
    """The same for two forms of one word: lower case; an Arabic word is its dictionary form (الكِتَاب, وَكُتُبًا: كِتَاب)."""
    if not ARABIC.search(word):
        return word.lower()
    check_ar, d = arabic()
    return check_ar.headword(d, word)


def unmet_arabic(frequent, course):
    """The words of a frequency list (no vowels, article and endings on) whose dictionary form no sentence of the course has."""
    check_ar, d = arabic()
    met = {plain(w) for l in course.split("\n") if l.startswith("- ") for w in WORD.findall(l[2:])}
    return [w for w in frequent if not met & check_ar.dictionary_forms(d, w)]


if __name__ == "__main__":
    assert WORD.findall("我不是老师，OK？") == ["我", "不", "是", "老", "师", "OK"]
    assert WORD.findall("L’eau, зна\u0301ю 3 I'm") == ["L’eau", "зна\u0301ю", "I'm"]
    assert WORD.findall("هٰذَا البَيْتُ، شُكْرًا!") == ["هٰذَا", "البَيْتُ", "شُكْرًا"] and unvowelled("سَيَّارَة") == "سيارة"
    print("ok")
