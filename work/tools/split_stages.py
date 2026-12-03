"""Split content/<lang>/<level>.txt (one 300-lesson plan) into the three
courses: content/<lang>/<stage>-<level>.txt.

Foundation = old 1-100, Perfectionnement = old 106-175 (minus 105),
Mastery = old 176-300 (minus 175). Old 101-105 are left out. The shifts are
multiples of 7, so every 7th lesson stays a revision slot.
"""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1])
FILES = [("foundation", "A1", 1, 25), ("foundation", "A2", 26, 50), ("foundation", "B1", 51, 75),
         ("foundation", "B2", 76, 100), ("perfectionnement", "B2", 106, 150), ("perfectionnement", "C1", 151, 175),
         ("mastery", "C1", 176, 200), ("mastery", "C2", 201, 300)]
SHIFT = {"foundation": 0, "perfectionnement": 105, "mastery": 175}
NAMES = {
    "foundation": ("Foundation (A1 → B2)", "Fondamenti (A1 → B2)", "Fundamentos (A1 → B2)"),
    "perfectionnement": ("Perfectionnement (B2 → C1)", "Perfezionamento (B2 → C1)", "Perfeccionamiento (B2 → C1)"),
    "mastery": ("Mastery (C1 → C2)", "Padronanza (C1 → C2)", "Maestría (C1 → C2)"),
}

def blocks(text):
    head, *rest = re.split(r"(?m)^(?===\s)", text)
    out = {}
    for b in rest:
        num, lvl = b.split("\n", 1)[0].split()[1:3]
        out[int(num)] = (lvl, b.rstrip() + "\n")
    return head, out

for langdir in sorted(p for p in root.iterdir() if p.is_dir()):
    lang = langdir.name
    old = sorted(langdir.glob("[abc][12].txt"))
    if not old:
        continue
    head, lessons = blocks((langdir / "a1.txt").read_text())
    for f in old[1:]:
        lessons.update(blocks(f.read_text())[1])
    names = dict(re.findall(r"(?m)^(name(?:\.\w+)?):\s*(.+)$", head))
    lang_name = {k: v.split(" – ")[0] for k, v in names.items()}
    seen = set()
    for stage, lvl, a, b in FILES:
        header = f"course: {lang}\nstage: {stage}\n"
        if stage not in seen:
            seen.add(stage)
            en, it, es = NAMES[stage]
            header += f"name: {lang_name['name']} – {en}\n"
            for code, label in (("it", it), ("en", en), ("es", es)):
                if f"name.{code}" in lang_name:
                    header += f"name.{code}: {lang_name['name.' + code]} – {label}\n"
        body = []
        for n in range(a, b + 1):
            if n in lessons:
                l, text = lessons[n]
                assert l == lvl, (lang, n, l, lvl)
                new = n - SHIFT[stage]
                body.append(re.sub(r"^== \d+ ", f"== {new} ", text, count=1))
        (langdir / f"{stage}-{lvl.lower()}.txt").write_text(header + "\n" + "\n".join(body))
    for f in old:
        f.unlink()
    print(lang, len(lessons), "lessons split")
