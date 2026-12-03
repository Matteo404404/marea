"""Merge work/<lang>/lessons/NNN.txt into content/<lang>/<level>.txt.

usage: python3 -I merge.py <repo> [--write]
Existing lessons in content/ win; a staged lesson must carry the number of
its file and a level matching its number. Prints what is missing per language.
"""
import re
import sys
from pathlib import Path

LEVELS = [("A1", 1, 25), ("A2", 26, 50), ("B1", 51, 75), ("B2", 76, 150), ("C1", 151, 200), ("C2", 201, 300)]


def level_of(n):
    return next(l for l, a, b in LEVELS if a <= n <= b)


def blocks(text):
    """(header, {number: (level, block text)})"""
    head, *rest = re.split(r"(?m)^(?===\s)", text)
    out = {}
    for b in rest:
        num, lvl = b.split("\n", 1)[0].split()[1:3]
        out[int(num)] = (lvl, b.rstrip() + "\n")
    return head, out


def main():
    repo = Path(sys.argv[1])
    write = "--write" in sys.argv
    bad = False
    for langdir in sorted((repo / "content").iterdir()):
        if not langdir.is_dir():
            continue
        lang = langdir.name
        headers, have = {}, {}
        for lvl, _, _ in LEVELS:
            h, bl = blocks((langdir / f"{lvl.lower()}.txt").read_text())
            headers[lvl] = h.strip() + "\n"
            have.update(bl)
        staged = 0
        for f in sorted((repo / "work" / lang / "lessons").glob("*.txt")):
            n = int(f.stem)
            _, bl = blocks(f.read_text())
            if list(bl) != [n]:
                print(f"{f}: expected one lesson numbered {n}, found {list(bl)}")
                bad = True
                continue
            lvl, text = bl[n]
            if lvl != level_of(n):
                print(f"{f}: level {lvl}, but {n} belongs to {level_of(n)}")
                bad = True
                continue
            if n in have:
                continue  # the original lesson stays
            have[n] = (lvl, text)
            staged += 1
        missing = [n for n in range(1, 301) if n not in have]
        print(f"{lang}: {len(have)} lessons ({staged} new), missing {len(missing)}: {missing[:30]}")
        if write:
            for lvl, a, b in LEVELS:
                body = [have[n][1] for n in sorted(have) if a <= n <= b]
                (langdir / f"{lvl.lower()}.txt").write_text(headers[lvl] + "\n" + "\n".join(body))
    sys.exit(1 if bad else 0)


main()
