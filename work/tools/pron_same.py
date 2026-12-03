"""Lines kept from the original must keep their figured pronunciation.
usage: python3 -I pron_same.py <dir> <orig dir> <base> <from> <to>"""
import sys
from pathlib import Path
new, orig, base, a, b = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5])


def prons(p):
    out, cur = {}, None
    for l in p.read_text().split("\n"):
        if l.startswith("- "):
            cur = l[2:]
        elif cur and l.strip().startswith(f"pron.{base}:"):
            out[cur] = l.strip()
    return out


for n in range(a, b + 1):
    f = f"{n:03d}.txt"
    if not (new / f).exists():
        continue
    o, x = prons(orig / f), prons(new / f)
    diff = [(k, o[k], x.get(k)) for k in o if k in x and o[k] != x[k]]
    print(f, "same" if not diff else diff)
