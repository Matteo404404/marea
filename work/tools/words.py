"""What the tools count as a word: a run of letters, with its apostrophes and Russian stress marks (U+0301).
Chinese is written without spaces: there each character counts."""
import re

HAN = "\u3400-\u9fff"
WORD = re.compile(rf"[{HAN}]|(?:[^\W\d_{HAN}]|\u0301)+(?:['’][^\W\d_{HAN}]+)*")

if __name__ == "__main__":
    assert WORD.findall("我不是老师，OK？") == ["我", "不", "是", "老", "师", "OK"]
    assert WORD.findall("L’eau, зна\u0301ю 3 I'm") == ["L’eau", "зна\u0301ю", "I'm"]
    print("ok")
