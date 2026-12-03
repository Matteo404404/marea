"""Copy lessons out of content/<lang>/<course>-*.txt into DIR/NNN.txt (one block each).
usage: python3 -I extract_lessons.py <repo> <lang> <course> <dir> <from> <to>"""
import re
import sys
from pathlib import Path

repo, lang, course, out, a, b = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
out.mkdir(parents=True, exist_ok=True)
for p in sorted((Path(repo) / "content" / lang).glob(course + "-*.txt")):
    for block in re.split(r"(?m)^(?===\s)", p.read_text())[1:]:
        n = int(block.split()[1])
        if a <= n <= b and not (out / f"{n:03d}.txt").exists():
            (out / f"{n:03d}.txt").write_text(block.rstrip() + "\n")
print(len(list(out.glob("*.txt"))), "lessons in", out)
