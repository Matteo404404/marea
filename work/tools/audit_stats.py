"""Words and notes per lesson of a Perfectionnement or Mastery course.
usage: python3 -I audit_stats.py <repo> <lang> <course> <base>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from audit import WORD, parse  # noqa: E402
repo, lang, course, base = sys.argv[1:5]
t = "".join(p.read_text() for p in sorted((Path(repo) / "content" / lang).glob(course + "-*.txt")))
ls = parse(t, base)
rev = [n for n, l in sorted(ls.items()) if l["kind"] == "revision"]
o = [(n, l) for n, l in sorted(ls.items()) if l["kind"] != "revision"]
w = [sum(len(WORD.findall(s)) for s in l["d"]) for _, l in o]
nn = [l["notes"] for _, l in o]
print(course, len(ls), "lessons; revision", rev)
print("words", min(w), max(w), "avg", sum(w) // len(w), "| lines", min(len(l["d"]) for _, l in o), max(len(l["d"]) for _, l in o))
print("notes", min(nn), max(nn), "avg", round(sum(nn) / len(nn), 1), "| ex", sorted({(l["ex1"], l["ex2"]) for _, l in o}))
print("short (<150 words):", [n for (n, _), x in zip(o, w) if x < 150])
