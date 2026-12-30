#!/usr/bin/env python3
"""Checks the tables of the Chinese and Arabic revisions: an example with a lesson number must stand in that lesson's dialogue.
usage: python3 -I table_zh.py LESSON_DIR [FROM TO]
Prints each row whose Chinese or Arabic (the longest cell in that script; Arabic without its vowels) is not in the dialogue or the title of the lesson in its last cell that is a number;
"Fondamenti 12" and "Perfezionamento 12" in a table of a later course are lessons of the folders beside it."""
import re
import sys
from pathlib import Path

HAN = re.compile("[一-鿿\u0621-\u064a]")  # Chinese characters and Arabic letters, without the vowel signs


def han(s):
    return "".join(HAN.findall(s))


def lines(path):
    """The Chinese of a lesson's title and dialogue, one string a line."""
    text = path.read_text(encoding="utf-8")
    part = re.search(r"(?ms)^dialogue:\n(.*?)(?=^[a-z][\w.]*:|\Z)", text)
    return [han(re.search(r"(?m)^title: (.*)$", text)[1])] + [han(l) for l in part[1].split("\n") if l.startswith("- ")]


def main(folder, first=1, last=999):
    said, bad = {int(p.stem): lines(p) for p in sorted(Path(folder).glob("[0-9]*.txt"))}, 0
    for name, stage in (("Fondamenti", "foundation"), ("Perfezionamento", "perfectionnement")):
        said |= {f"{name} {int(p.stem)}": lines(p) for p in Path(folder).with_name(stage).glob("[0-9]*.txt")}
    for p in sorted(Path(folder).glob("[0-9]*.txt")):
        if int(p.stem) % 7 or not int(first) <= int(p.stem) <= int(last):
            continue
        for l in p.read_text(encoding="utf-8").split("\n"):
            cells = [c.strip() for c in l.strip("|").split("|")] if l.startswith("|") else []
            number = next((int(c) if c.isdigit() else c for c in reversed(cells) if re.fullmatch(r"(?:Fondamenti |Perfezionamento )?\d+", c)), None)
            example = max((han(c) for c in cells if not re.search(r"\+|……|…", c)), key=len, default="")
            if number in said and example and not any(example in s for s in said[number]):
                bad += 1
                at = [n for n, ss in said.items() if any(example in s for s in ss)]
                print(f"{p.name}: {example}: not in the dialogue of {number}" + (f", first in {at[0]}" if at else ", in no dialogue"))
    print(f"{bad} rows to look at")


if __name__ == "__main__":
    main(*sys.argv[1:])
