"""Measures a course against the Assimil patterns (work/PATTERNS.md): per band of
lessons, dialogue lines and words, notes, exercise sizes, figured lines, and
the revision rhythm; lessons outside the band's range are listed.

usage: python3 -I audit.py <repo> <lang> <course> <base>
"""
import re
import sys
from pathlib import Path

WORD = re.compile(r"(?:[^\W\d_]|\u0301)+(?:['’][^\W\d_]+)*", re.UNICODE)  # \u0301: Russian stress marks
# Foundation targets from PATTERNS.md: (first, last, lines, words, notes)
BANDS = [(1, 3, (3, 6), (15, 30), (4, 8)), (4, 14, (5, 8), (30, 60), (5, 9)), (15, 25, (6, 9), (45, 70), (5, 10)),
         (26, 35, (8, 10), (45, 90), (6, 9)), (36, 50, (9, 15), (70, 150), (6, 12)), (51, 75, (8, 20), (70, 150), (4, 14)),
         (76, 100, (6, 20), (85, 190), (3, 12))]


def parse(text, base):
    out = {}
    for block in re.split(r"(?m)^(?===\s)", text)[1:]:
        n = int(block.split()[1])
        sec, l = None, {"kind": "", "d": [], "pron": 0, "notes": 0, "ex1": 0, "ex2": 0}
        for line in block.split("\n"):
            if line.startswith("kind:"):
                l["kind"] = line.split(":", 1)[1].strip()
            m = re.match(r"^([a-z0-9.]+):\s*$", line)
            if m:
                sec = m.group(1)
            elif sec == "dialogue" and line.startswith("- "):
                l["d"].append(line[2:])
            elif sec == "dialogue" and line.strip().startswith(f"pron.{base}:"):
                # a partial figured line (new words only) leaves the rest as …
                l["pron"] += "…" not in line
            elif sec == f"notes.{base}" and re.match(r"^\d+\.", line):
                l["notes"] += 1
            elif sec in ("ex1", "ex2") and line.startswith("- "):
                l[sec] += 1
        out[n] = l
    return out


def main():
    repo, lang, course, base = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    text = "".join(p.read_text() for p in sorted((repo / "content" / lang).glob(f"{course}-*.txt")))
    ls = parse(text, base)
    rev = [n for n, l in sorted(ls.items()) if l["kind"] == "revision"]
    print(f"{len(ls)} lessons; revision lessons: {rev}")
    off = [n for n in rev if n % 7]
    print("revision not every 7th:", off or "none", "| missing:", [n for n in range(7, max(ls) + 1, 7) if n not in rev] or "none")
    for a, b, lines, words, notes in BANDS:
        rows = [(n, ls[n]) for n in range(a, b + 1) if n in ls and ls[n]["kind"] != "revision"]
        if not rows:
            continue
        nl = [len(l["d"]) for _, l in rows]
        nw = [sum(len(WORD.findall(s)) for s in l["d"]) for _, l in rows]
        nn = [l["notes"] for _, l in rows]
        print(f"\n{a}-{b}: lines {min(nl)}-{max(nl)} (avg {sum(nl)/len(nl):.1f}, book {lines[0]}-{lines[1]}); "
              f"words {min(nw)}-{max(nw)} (avg {sum(nw)/len(nw):.0f}, book {words[0]}-{words[1]}); "
              f"notes {min(nn)}-{max(nn)} (avg {sum(nn)/len(nn):.1f}, book {notes[0]}-{notes[1]})")
        for (n, l), x, w, k in zip(rows, nl, nw, nn):
            why = []
            if x > lines[1] + 2 or x < lines[0] - 1:
                why.append(f"{x} lines")
            if w > words[1] * 1.25 or w < words[0] * 0.75:
                why.append(f"{w} words")
            if k > notes[1] + 2 or k < notes[0] - 1:
                why.append(f"{k} notes")
            if l["ex1"] not in (4, 5, 6) or l["ex2"] not in (3, 4, 5, 6):
                why.append(f"ex {l['ex1']}/{l['ex2']}")
            whole = l["pron"] == len(l["d"])
            if n <= 28 and not whole:
                why.append(f"figured {l['pron']}/{len(l['d'])} (whole until 28)")
            if n > 28 and whole and len(l["d"]) > 3:
                why.append("figured whole after 28")
            if why:
                print(f"  {n}: " + ", ".join(why))
    # a long lesson after each revision, a short or medium one before it
    print("\naround revisions (lines before / after):", [(n, len(ls[n - 1]["d"]) if n - 1 in ls else None, len(ls[n + 1]["d"]) if n + 1 in ls else None) for n in rev])


if __name__ == "__main__":
    main()
