"""The coordinator's corrections of a week: python3 -I work/tools/coord/fix.py EDITS.py
EDITS.py defines PAIR="ar/it", STAGE, BRIEF (file name), WEEK, E={lesson: [(old, new), ...]}, RULES="- ..." (added to the brief's
"Rules added after week N"). Every old text must stand exactly once in its lesson (applied in order), or nothing is written."""
import runpy, sys
from pathlib import Path

v = runpy.run_path(sys.argv[1])
D = Path(__file__).resolve().parents[3] / "work" / v["PAIR"]
bad, out = 0, {}
for n, edits in v["E"].items():
    p = D / v["STAGE"] / f"{n:03d}.txt"
    s = p.read_text(encoding="utf-8")
    for a, b in edits:
        if s.count(a) != 1:
            bad += 1
            print(n, s.count(a), a[:70])
        s = s.replace(a, b, 1)
    out[p] = s
if bad:
    sys.exit(f"{bad} not found once, nothing written")
for p, s in out.items():
    p.write_text(s, encoding="utf-8")
if v.get("RULES"):
    p, head = D / v["BRIEF"], f"## Rules added after week {v['WEEK']}\n"
    s, rules = p.read_text(encoding="utf-8"), v["RULES"].strip("\n") + "\n"
    i = s.find(head)
    if i < 0:
        s = s.rstrip("\n") + f"\n\n{head}\n{rules}"
    else:
        j = s.find("\n## ", i + 5)
        j = len(s) if j < 0 else j
        s = s[:j].rstrip("\n") + "\n" + rules + s[j:]
    p.write_text(s, encoding="utf-8")
print("written", len(out), "lessons,", sum(map(len, v["E"].values())), "edits")
