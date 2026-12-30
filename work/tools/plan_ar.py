#!/usr/bin/env python3
"""Checks the Arabic plan of a course, and the lessons against it.
usage: python3 -I work/tools/plan_ar.py PLAN.md [FROM TO]       what is wrong in the plan's blocks, then a table: lines, words, new words
       python3 -I work/tools/plan_ar.py PLAN.md FILE...         each lesson file against its block; prints only faults
       python3 -I work/tools/plan_ar.py --words PLAN.md [A2]    the words of the plan in no list or above a level, with the lesson
       python3 -I work/tools/plan_ar.py --lacks PLAN.md [600]   the most frequent words that no dialogue of the plan has
       python3 -I work/tools/plan_ar.py --test
Every block holds its whole dialogue, so the plan can be judged before a lesson exists: a line that check_ar.py calls wrong or that
translit_ar.py cannot read; a form used before the lesson that brings it (GRAMMAR, the path table in machine form); a new word that the
block does not name; a length off the curve or shorter than the lesson before; a last line said by the wrong voice; a line or a title said
twice. In a lesson file: a dialogue line, a title or a numeral that is not the plan's, voices that do not alternate as the plan says, a form too
early in an exercise. The patterns are few and cautious: they see لَمْ, الَّذِي, a past or a dual, not a wrong ending, an agreement or a sentence
nobody says. The vowels and the transliteration are the job of check_ar.py and translit_ar.py."""
import re
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ar as ar  # noqa: E402
import translit_ar as tr  # noqa: E402
from lengthen_check import target  # noqa: E402
from words import WORD  # noqa: E402

E = f"(?![{ar.AR}])"  # the end of a word


def w(x):
    """A whole word, with وَ or فَ before it or not."""
    return rf"(?<![{ar.AR}])(?:[وف]َ)?(?:{x}){E}"


# (first lesson, what, pattern): the lesson that brings it, or first shows it as a fixed phrase ("seen")
GRAMMAR = [
    (2, "هَلْ", w("هَل[ْ\u0650]")), (2, "لَا + verb", w("لَا [أتين][ُ\u064e][^ ]*")), (3, "أَيْنَ", w("أَيْنَ")), (5, "هٰذَا, هٰذِهِ", w("[بكل]?ِ?ه[ٰ][ذ][َِ][اه]ِ?")),
    (12, "أَنْ + subjunctive", w("أَن[ْ\u0650]")), (12, "يَجِب", w("يَجِبُ?")), (13, "هُنَاكَ, يُوجَد", w("يُوجَدُ?|هُنَاكَ")), (15, "كَمْ + noun", w("كَم[ْ\u0650]")),
    (19, "لٰكِنَّ", w("لٰكِنَّ[^ ]*")), (20, "سَوْفَ", w("سَوْفَ")), (20, "لِكَيْ", w("لِكَيْ")), (22, "أَ in a question", w("أَ(?:لَا|لَمْ|لَيْسَ|هٰذَا|أَنْتَ|أَنْتِ)")),
    (22, "بَعْض", w("بَعْض[َُِ]?")), (23, "يُمْكِن", w("يُمْكِن[ُ]?[^ ]*")), (23, "غَيْر", w("غَيْر[َُِ]?")), (24, "أَمْ", w("أَمِ?ْ?")), (26, "مُنْذُ", w("مُنْذُ")),
    (27, "لَيْسَ", w("لَيْس[^ ]*|لَسْ[^ ]*")), (29, "كَأَنَّ", w("كَأَنَّ[^ ]*")), (32, "لَمْ + jussive", w("لَم[ْ\u0650]")), (33, "لَا + jussive", w(rf"لَا ت[َُ][{ar.AR}]+[^َُِينا]ْ|لَا تَ[^ ]+ِي")),
    (34, "لَنْ", w("لَن[ْ\u0650]")), (34, "جَمِيع", w("(?:ال)?جَمِيع[^ ]*")), (37, "أَنَّ, إِنَّ", w("(?:ب?ِ?)[أإ][َِ]نَّ[^ ]*")), (43, "relatives", w("الَّذِي|الَّتِي|الَّذِينَ?|اللَّوَاتِي")),
    (50, "عِنْدَمَا, لَمَّا", w("عِنْدَمَا|لَمَّا")), (50, "لِأَنَّ", w("لِأَنَّ[^ ]*")), (53, "بَعْدَ أَنْ, قَبْلَ أَنْ", w("(?:بَعْدَ|قَبْلَ) أَنْ")), (54, "إِذَا", w("إِذَا")), (57, "كُلَّمَا, مِمَّا", w("كُلَّمَا|مِمَّا")), (60, "مَا زَالَ", w("مَا ز[َِ][اا]?ل[^ ]*")), (66, "إِنْ", w("إِن[ْ\u0650](?! شَاءَ)")),
    (71, "إِلَّا", w("إِلَّا")), (79, "دُونَ أَنْ", w("دُونَ أَنْ")), (82, "مَهْمَا, أَيْنَمَا", w("مَهْمَا|أَيْنَمَا")), (86, "بَيْنَمَا", w("بَيْنَمَا")), (87, "رَغْمَ", w("(?:بِال)?رَّ?غْمِ?َ?|مَعَ أَنَّ[^ ]*")),
    (88, "بِمَا أَنَّ, إِذْ", w("بِمَا أَنَّ[^ ]*|إِذِ?ْ?")), (90, "أَمَّا … فَـ", w("أَمَّا")), (93, "حَيْثُ", w("حَيْثُ")), (94, "كِلَا, كِلْتَا", w("كِل(?:َا|ْت)[^ ]*")), (94, "سَوَاء أَ … أَمْ", w("سَوَاءٌ?")),
]
# (first lesson, what, the readings of a word that show it, words allowed before as fixed phrases)
FORMS = [
    (16, "a past tense", lambda a: a.pos == "verb" and a.asp == "p", "كان كنت كانت كنا تشرفنا شاء ليس ليست لست اه آه"),
    (67, "a passive", lambda a: a.pos == "verb" and a.vox == "p", "يوجد توجد"),
    (39, "a dual verb", lambda a: a.pos == "verb" and a.asp == "i" and [u[0] for u in a.us[-2:]] == ["ا", "ن"], ""),
    (20, "سَـ of the future", lambda a: a.pos == "verb" and any(p == "سَ" for p in a.pre), "سيكون ستكون"),
]
TABLE = {"foundation": (GRAMMAR, FORMS)}

ORDINALS = ["", "الأَوَّل", "الثَّانِي", "الثَّالِث", "الرَّابِع", "الخَامِس", "السَّادِس", "السَّابِع", "الثَّامِن", "التَّاسِع", "العَاشِر", "الحَادِي"]
TENS = ["", "", "العِشْرُون", "الثَّلَاثُون", "الأَرْبَعُون", "الخَمْسُون", "السِّتُّون", "السَّبْعُون", "الثَّمَانُون", "التِّسْعُون"]


def numeral(n):
    """The heading of lesson n: الدَّرْسُ الثَّالِثَ عَشَرَ."""
    if n == 100:
        return "الدَّرْسُ المِئَة"
    if n <= 10:
        return f"الدَّرْسُ {ORDINALS[n]}"
    unit = ORDINALS[11 if n % 10 == 1 else n % 10]
    if n < 20:
        return f"الدَّرْسُ {unit}َ عَشَرَ"
    return f"الدَّرْسُ {TENS[n // 10]}" if n % 10 == 0 else f"الدَّرْسُ {unit} وَ{TENS[n // 10]}"


@lru_cache(None)
def dictionary():
    return ar.Dictionary()


def blocks(text):
    """{number: {level, revision, lines, count, title, numeral, voices, dialogue, last, all}} of the plan."""
    out = {}
    for part in re.split(r"(?m)^(?=### \d+ · )", text)[1:]:
        part = re.split(r"(?m)^## ", part)[0]
        m = re.match(rf"### (\d+) · (\w\d) · (?:([\w' -]+) · )?(\d+) lines · ~(\d+) words · ([{ar.AR} ،؛؟!.:…“”]+?) (?=[^{ar.AR} ])", part)
        assert m, f"header not understood: {part[:90]}"
        field = dict(re.findall(r"(?m)^- (\w[\w -]*): (.*)$", part))
        out[int(m[1])] = {"level": m[2], "revision": m[3] == "revision", "lines": int(m[4]), "count": int(m[5]), "title": m[6], "numeral": (re.findall("«([^«»]*)»", field.get("Numeral", "")) or [""])[0],
                          "voices": field.get("Voices", ""), "dialogue": re.findall("«([^«»]*)»", field.get("Dialogue", "")),
                          "last": (re.findall("«([^«»]*)»", field.get("Last line", "")) or [""])[0], "all": "\n".join(v for k, v in field.items() if k not in ("Dialogue", "Last line", "Numeral"))}
    return out


def voices(block):
    """The letters of `voices:` that the block asks for: [m f f m] letter by letter, or two in turn."""
    if listed := re.match(r"\[([fm ]+)\]", block["voices"]):
        return listed[1].split()
    pair = re.findall(r"\b[fm]\b", re.sub(r"\([^)]*\)", "", block["voices"]).split(":")[0])[:2]
    return [pair[i % len(pair)] for i in range(len(block["dialogue"]))] if pair else []


def early(n, text, table):
    """What a text of lesson n uses before the lesson that brings it."""
    grammar, forms = table
    out = [f"{what} (lesson {first}): {text}" for first, what, rx in grammar if n < first and re.search(rx, text)]
    d = dictionary()
    for word in ar.WORD.findall(text):
        found = [a for a in d.fitting(word) if a.source == "calima"]
        found = [a for a in found if a.lp > found[0].lp - 1.7]
        for first, what, test, allowed in forms:
            if n < first and found and all(test(a) for a in found) and re.sub("^[وف](?=...)", "", ar.bare(word)) not in allowed.split() and ar.bare(word) not in allowed.split():
                out.append(f"{what} (lesson {first}): {word}")
    return out


@lru_cache(None)
def headword(word):
    return ar.headword(dictionary(), word)


def parts(word):
    """Its letters, whole and without what may be added: وَبِالبَيْت gives وبالبيت, بالبيت, البيت, بيت; طَوِيلًا also طويل."""
    letters, out = ar.bare(word), {ar.bare(word)}
    for rest in re.findall("^(?:[وف])?((?:[بلك])?((?:ا?ل)?(.{2,})))", letters):
        out |= set(rest)
    return out | {x[:-1] for x in out if len(x) > 3 and x[-1] == "ا"}


def heads(text):
    """The dictionary forms of a text's words, and the bare letters of the words themselves."""
    return {h for x in ar.WORD.findall(text) for h in {ar.bare(headword(x)), *parts(x)}}


def learnt(b):
    return {h for s in b["dialogue"] for h in heads(s)} | heads(b["all"])


def size(lines):
    return sum(len(WORD.findall(s)) for s in lines)


def check_plan(path, first, last):
    d, plan = dictionary(), blocks(path.read_text(encoding="utf-8"))
    met, words, before, rows, said, titles = set(), set(), 0, [], {}, {}
    for n in sorted(plan):
        b, bad = plan[n], []
        count = size(b["dialogue"])
        here = [x for s in b["dialogue"] for x in ar.WORD.findall(s)]
        near = {headword(x): parts(x) | {ar.bare(ar.dictionary_form(a)) for a in tr.fitting(d, x)} for x in here}
        new = list(dict.fromkeys(h for x in here if (h := headword(x)) not in words and not ((a := tr.choose(d, x)) and (a.source == "course" or a.pos == "noun_prop" and tr.is_name(d, x)))))
        if first <= n <= last:
            if (len(b["dialogue"]), count) != (b["lines"], b["count"]):
                bad.append(f"the header says {b['lines']} lines, {b['count']} words: they are {len(b['dialogue'])}, {count}")
            if not b["dialogue"] or not b["last"].startswith(b["dialogue"][-1] + " "):
                bad.append(f"the last line is not the dialogue's: {b['last']}")
            if b["numeral"].split(" (")[0].rsplit(" Ad-", 1)[0] != numeral(n):
                bad.append(f"the numeral is {numeral(n)}")
            if len(voices(b)) != len(b["dialogue"]):
                bad.append(f"voices not understood: {b['voices']}")
            ends = re.search(r"\b([fm]) ends", b["voices"])
            if ends and voices(b) and voices(b)[-1] != ends[1]:
                bad.append(f"{len(b['dialogue'])} lines: the last one falls to the other voice")
            for s in [b["title"], *b["dialogue"]]:
                bad += [f"{x[1]}: {x[2]} | {s}" for x in dict.fromkeys(ar.arabic(d, s)) if x[0]]
                bad += [f"no transliteration, {p} | {s}" for p in tr.said(d, s)[1]]
            bad += [x for s in b["dialogue"] for x in early(n, s, TABLE[path.stem])]
            known = heads(b["all"])
            bad += [f"a new word the block does not name: {h}" for h in new if not ({ar.bare(h)} | near[h]) & (known | met)]
        aim, lo, hi, cap = target(path.stem, n, "ar")
        if not lo <= count <= hi or len(b["dialogue"]) > cap:
            bad.append(f"{len(b['dialogue'])} lines, {count} words: the curve asks {lo}-{hi}, at most {cap} lines")
        if not b["revision"]:
            if count < before - 4:
                bad.append(f"{count} words: shorter than a lesson before ({before})")
            before = max(before, count)
            if b["title"] in titles:
                bad.append(f"the title of lesson {titles[b['title']]}")
            titles[b["title"]] = n
        for s in b["dialogue"]:
            if len(s.split()) > 3 and said.get(s, n) != n:
                bad.append(f"already in lesson {said[s]}: {s}")
            said.setdefault(s, n)
        if first <= n <= last:
            for x in bad:
                print(f"{n}: {x}")
            rows.append(f"{n:4}{'R' if b['revision'] else ' '}{len(b['dialogue']):3} lines {count:4} words (aim {aim}) {len(new):3} new: {' '.join(new)}")
        words |= set(new)
        met |= learnt(b)
    print("\n".join(rows))
    print(f"{len(words)} words in {len(plan)} lessons")


def check_lessons(path, files):
    plan, bad = blocks(path.read_text(encoding="utf-8")), 0
    for f in files:
        lesson = Path(f).read_text(encoding="utf-8")
        n = int(re.search(r"(?m)^== (\d+)", lesson)[1])
        b, found = plan[n], []
        part, items = None, {}
        for line in lesson.split("\n"):
            if m := re.match(r"([a-z][\w.]*):", line):
                part = m[1]
            elif line.startswith("- "):
                items.setdefault(part, []).append(line[2:].strip())
        for key, want in (("title", b["title"]), ("numeral", numeral(n))):
            given = re.search(rf"(?m)^{key}: (.*)", lesson)
            if not given or given[1].strip() != want:
                found.append(f"the plan's {key} is {want}")
        mine = items.get("dialogue", [])
        for i in range(max(len(mine), len(b["dialogue"]))):
            a, p = (x[i] if i < len(x) else "(no line)" for x in (mine, b["dialogue"]))
            if a != p:
                found.append(f"dialogue line {i + 1}: {a} -> the plan has {p}")
        letters = re.search(r"(?m)^voices: (.*)", lesson)
        if not letters or letters[1].split() != voices(b):
            found.append("voices: the plan asks " + " ".join(voices(b)))
        found += [f"too early, {x}" for part in ("ex1", "ex2") for s in items.get(part, []) for x in early(n, re.sub(r"[\[\]]", "", s), TABLE[path.stem])]
        found += [f"\"{x}\": the app shows this as it stands; {x.split(':')[0]}.it:, or no line at all" for x in re.findall(r"(?m)^(?:sounds|notes|culture|aside):.*", lesson)]
        found += [f"a table of {x.count('|') - 1} columns breaks its words on the screen, 6 at most: {x[:60]}" for x in re.findall(r"(?m)(?:^[^|\n].*\n|^\n)(\|.*)", lesson) if x.count("|") > 7]
        for x in found:
            print(f"{f}: {x}")
        bad += len(found)
    return bad


def list_words(path, top):
    d, first = dictionary(), {}
    for n, b in sorted(blocks(path.read_text(encoding="utf-8")).items()):
        for s in b["dialogue"]:
            for x in ar.WORD.findall(s):
                first.setdefault(headword(x), (n, x))
    for h, (n, x) in first.items():
        level = ar.lemma_level(d, x)
        if not level or level > top:
            print(f"{n}\t{h}\t{level or '-'}\t{d.place(x) or d.place(h) or 'rare'}")


def lacks(path, top):
    """The first words of the subtitles' list that no dialogue has, as their dictionary forms."""
    d = dictionary()
    met = {ar.plain(h) for b in blocks(path.read_text(encoding="utf-8")).values() for s in b["dialogue"] for x in ar.WORD.findall(s) for h in (headword(x), x)}
    shown = set()
    for letters, place in d.db.execute("SELECT letters, place FROM count ORDER BY place LIMIT ?", (top,)):
        forms = {ar.plain(x) for x in ar.dictionary_forms(d, letters)}
        if letters not in met and forms and not forms & met and not forms & shown:
            shown |= forms
            print(place, letters, " ".join(sorted(ar.dictionary_forms(d, letters))[:4]), d.level(letters))


def test():
    text = ("## Week 1\n\n### 1 · A1 · 2 lines · ~5 words · صَبَاحَ الخَيْر! Ṣabāḥa l-ẖayr! (Buongiorno!)\n- Numeral: «الدَّرْسُ الأَوَّل Ad-darsu l-awwal»\n- Voices: f (a neighbour) and m: m ends.\n"
            "- Dialogue: «صَبَاحَ الخَيْر!» «كَيْفَ الحَال اليَوْم؟»\n- Last line: «كَيْفَ الحَال اليَوْم؟ Kayfa l-ḥāl al-yawm?» = Come va?\n- Words: خَيْر ẖayr = bene.\n\n## Week 2\n")
    b = blocks(text)[1]
    assert (b["dialogue"][0], b["title"], voices(b), size(b["dialogue"])) == ("صَبَاحَ الخَيْر!", "صَبَاحَ الخَيْر!", ["f", "m"], 5), b
    assert numeral(3) == "الدَّرْسُ الثَّالِث" and numeral(11) == "الدَّرْسُ الحَادِيَ عَشَرَ" and numeral(40) == "الدَّرْسُ الأَرْبَعُون" and numeral(52) == "الدَّرْسُ الثَّانِي وَالخَمْسُون", numeral(11)
    for n, s in ((5, "لَمْ أَكْتُبْ."), (10, "كَتَبْتُ رِسَالَة."), (30, "هُمَا يَكْتُبَان."), (40, "الرَّجُلُ الَّذِي يَكْتُب"), (9, "أُرِيد أَنْ أَكْتُبَ.")):
        assert early(n, s, TABLE["foundation"]), s
    assert not early(60, "لَمْ أَكْتُبْ. الرَّجُلُ الَّذِي كَتَبَ", TABLE["foundation"]) and not early(8, "كَانَ الجَوّ جَمِيلًا.", TABLE["foundation"])
    assert not [x for n in range(1, 101) for x in tr.said(dictionary(), numeral(n))[1]]
    print("ok")


if __name__ == "__main__":
    ARGS = sys.argv[1:]
    if ARGS[:1] == ["--test"]:
        test()
    elif ARGS[:1] == ["--words"]:
        list_words(Path(ARGS[1]), ARGS[2] if len(ARGS) > 2 else "")
    elif ARGS[:1] == ["--lacks"]:
        lacks(Path(ARGS[1]), int(ARGS[2]) if len(ARGS) > 2 else 600)
    elif len(ARGS) > 1 and not ARGS[1].isdigit():
        sys.exit(1 if check_lessons(Path(ARGS[0]), ARGS[1:]) else 0)
    else:
        a, b = (int(ARGS[1]), int(ARGS[2])) if len(ARGS) > 2 else (1, 999)
        check_plan(Path(ARGS[0]), a, b)
