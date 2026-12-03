"""Split the old content/<lang>.txt + <lang>-part2.txt into content/<lang>/<level>.txt."""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1])
LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
for first in sorted(root.glob("*.txt")):
    if "-" in first.stem:
        continue
    lang = first.stem
    header, blocks = None, {}
    for f in [first, root / f"{lang}-part2.txt"]:
        text = f.read_text()
        head, *rest = re.split(r"(?m)^(?===\s)", text)
        if header is None:
            header = head.strip() + "\n"
        for b in rest:
            num, lvl = b.split("\n", 1)[0].split()[1:3]
            assert int(num) not in blocks, (lang, num)
            blocks[int(num)] = (lvl, b.rstrip() + "\n")
    out = root / lang
    out.mkdir(exist_ok=True)
    for lvl in LEVELS:
        head = header if lvl == "A1" else f"course: {lang}\n"
        body = [b for n, (l, b) in sorted(blocks.items()) if l == lvl]
        (out / f"{lvl.lower()}.txt").write_text(head + "\n" + "\n".join(body))
    print(lang, len(blocks))
