#!/usr/bin/env python3
"""Adds the pinyin that a quotation lacks in the free text of Chinese lessons and books.
usage: python3 -I quote_zh.py <file>... [--write]
       python3 -I quote_zh.py --test

Three places: a «...» of characters alone in a note (or in the instruction and the check list of a Mastery task), unless the same words stood with their pinyin earlier in that note; the measure words
in brackets after a noun, (个、位); a table cell of characters alone, unless a cell of its row has that very pinyin. Lines of the dialogue
and of the exercises are pinyin_zh.py's job. What the dictionary cannot settle is printed and left as it is."""
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_zh as zh  # noqa: E402
import pinyin_zh as py  # noqa: E402

HAN = f"[{zh.HAN}]"
LATIN = re.compile("[A-Za-zÀ-ÿĀ-ǿ]")
ALONE = {"了": "le", "的": "de", "着": "zhe", "吧": "ba", "呢": "ne", "吗": "ma", "啊": "a", "只": "zhī", "把": "bǎ", "个": "ge", "里": "lǐ", "得": "de", "地": "de", "还": "hái", "会": "huì", "两": "liǎng", "都": "dōu", "行": "xíng", "过": "guo"}


def said(d, text):
    """The pinyin of a quotation: a phrase starts small, a sentence with its capital; None when it is not certain."""
    bare = text.strip(" ")
    if bare in ALONE:
        return ALONE[bare]
    out, problems = py.pinyin(d, bare)
    if problems or "_" in out or not out:
        return None
    out = re.sub("(?<=… )(?:Le|Ba|Ma|Ne|De)(?![a-zà-ÿā-ǿ])", lambda m: m[0].lower(), out)  # 有……没……了？
    first = re.search(f"{HAN}+", bare)[0]
    if not re.search("[。？！]”?$", bare) and not py.clause_pinyin(d, first, [])[0][3]:
        out = re.sub(LATIN, lambda m: m[0].lower(), out, count=1)
        out = re.sub("(?<=… )[A-ZÀ-Þ]", lambda m: m[0].lower(), out)  # 太……了 tài…… le
    return out


def plain(s):
    return "".join(re.findall(HAN, s))


def note(d, line, asked):
    met = set()

    def quoted(m):
        inner = m[1]
        if not re.search(HAN, inner):
            return m[0]
        if LATIN.search(inner):
            met.add(plain(inner))
            return m[0]
        if plain(inner) in met:
            return m[0]
        p = said(d, inner)
        if p is None:
            asked.append(inner)
            return m[0]
        met.add(plain(inner))
        return f"«{inner.strip()} {p}»"

    def measures(m):
        ps = [said(d, c) for c in m[1].split("、")]
        if None in ps:
            asked.append(m[0])
            return m[0]
        return "(" + ", ".join(f"{c} {p}" for c, p in zip(m[1].split("、"), ps)) + ")"

    line = re.sub("«([^«»]*)»", quoted, line)
    return re.sub(rf"(?<=» )\(({HAN}(?:、{HAN})*)\)", measures, line)


def bare(s):
    """The letters alone: no tones, no spaces."""
    return re.sub("[^a-z]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)))


def row(d, line, asked):
    cells = line.strip().strip("|").split("|")
    letters = [bare(c) for c in cells]
    out = []
    for n, c in enumerate(cells):
        s = c.strip()
        reading = len(plain(s)) == 1 and n + 1 < len(cells) and re.fullmatch("[a-zà-ÿā-ǿ]+", cells[n + 1].strip())  # | 行 | háng |: another reading
        if re.search(HAN, s) and not LATIN.search(s) and not reading:
            p = said(d, s)
            if p is None:
                asked.append(s)
            elif not any(bare(p) in x for x in letters):  # without tones: a reading put by hand (bēizhe) wins
                s = f"{s} {p}"
        out.append(f" {s} " if s else " ")
    return "|" + "|".join(out) + "|"


def fill(d, path, write):
    old, new, part, asked = Path(path).read_text(encoding="utf-8").split("\n"), [], None, []
    book = not any(l.startswith("== ") for l in old)
    for l in old:
        part = m[1] if (m := re.match(r"([a-z][\w.]*):", l)) else part
        free = book or (part or "").split(".")[0] in ("notes", "sounds", "culture", "aside") or part == "tasks" and re.match(r" +(?:task|rubric)\.", l)
        new.append(l if not free or "tradizionale" in l and "|" in l else row(d, l, asked) if l.startswith("|") else note(d, l, asked))
    n = sum(a != b for a, b in zip(old, new))
    print(f"{path}: {n} lines {'completed' if write else 'to complete'}" + (f"; by hand: {' / '.join(dict.fromkeys(asked))}" if asked else ""))
    if write:
        Path(path).write_text("\n".join(new), encoding="utf-8")
    elif n:
        print("\n".join(b for a, b in zip(old, new) if a != b))


def selfcheck():
    d = zh.Dictionary()
    a = []
    assert note(d, "1. «很忙» come «很忙», «了» e «电影 diànyǐng» (部、个), «电影»", a) == "1. «很忙 hěn máng» come «很忙», «了 le» e «电影 diànyǐng» (部 bù, 个 ge), «电影»"
    assert note(d, "«你吃什么？» e «王先生»", a) == "«你吃什么？ Nǐ chī shénme?» e «王先生 Wáng xiānsheng»"
    assert said(d, "太……了") == "tài…… le"
    assert row(d, "| 几点 | jǐ diǎn | 几点开始？ | 16 |", a) == "| 几点 | jǐ diǎn | 几点开始？ Jǐ diǎn kāishǐ? | 16 |"
    assert row(d, "| 行 | háng | 银行 |", a) == "| 行 | háng | 银行 yínháng |"
    assert row(d, "| 背着电脑 | bēizhe diànnǎo |", a) == "| 背着电脑 | bēizhe diànnǎo |"
    assert row(d, "| 他 | | numero + 个 | 12 |", a) == "| 他 tā | | numero + 个 | 12 |" and not a
    print("ok")


if __name__ == "__main__":
    if "--test" in sys.argv:
        selfcheck()
        sys.exit()
    D = zh.Dictionary()
    for f in sys.argv[1:]:
        if not f.startswith("--"):
            fill(D, f, "--write" in sys.argv)
