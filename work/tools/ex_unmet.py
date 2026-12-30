"""Exercise words a learner has not met yet (not in this or an earlier dialogue), for
lesson files in a directory, against the course in content/ (lessons from the directory win).
usage: python3 -I ex_unmet.py <repo> <lang> <course> <dir> [from] [to]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from words import WORD, plain  # noqa: E402
repo, lang, course, d = Path(sys.argv[1]), sys.argv[2], sys.argv[3], Path(sys.argv[4])
a, b = (int(sys.argv[5]), int(sys.argv[6])) if len(sys.argv) > 6 else (1, 999)


def blocks(text):
    return {int(x.split()[1]): x for x in re.split(r"(?m)^(?===\s)", text)[1:]}


L = {}
for p in sorted((repo / "content" / lang).glob(f"{course}-*.txt")):
    L.update(blocks(p.read_text()))
for p in sorted(d.glob("*.txt")):
    L.update(blocks(p.read_text()))


def lines(block, section):
    sec, out = None, []
    for l in block.split("\n"):
        m = re.match(r"^([a-z0-9.]+):\s*$", l)
        if m:
            sec = m.group(1)
        elif sec == section and l.startswith("- "):
            out.append(l[2:].replace("[", "").replace("]", "").replace("\u0301", ""))  # Russian stress marks
    return out


met = set()
for n in sorted(L):
    met |= {plain(w) for s in lines(L[n], "dialogue") for w in WORD.findall(s)}
    if a <= n <= b and (d / f"{n:03d}.txt").exists():
        un = sorted({w for s in lines(L[n], "ex1") + lines(L[n], "ex2") for w in WORD.findall(s) if plain(w) not in met and not w[0].isupper()})
        if un:
            print(n, " ".join(un))
