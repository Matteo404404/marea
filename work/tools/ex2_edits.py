"""Applies edits to exercise 2 and to the notes (work/tools/ex2-prompt.md says how the edits file is written).
usage: python3 -I work/tools/ex2_edits.py EDITS [CORRECTIONS] [--check]     (from the repository; the name of EDITS starts with lang-stage)
CORRECTIONS has the same form with only the lines to change (a reader's work on what ex2_widen.py proposed).
--check writes nothing. The notes that stay are numbered again, and so is every "nota 5" / "note 5" that points at them."""
import glob, re, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ex2_widen import aim

W = r"[^\W\d_]+(?:['’][^\W\d_]+)?"
STAGE = {"Fondamenti": "foundation", "Foundation": "foundation", "Perfezionamento": "perfectionnement", "Perfectionnement": "perfectionnement",
         "Padronanza": "mastery", "Mastery": "mastery", "Fundamentos": "foundation", "Perfeccionamiento": "perfectionnement", "Maestría": "mastery"}
BASE = {"lezione": "it", "lesson": "en", "lección": "es"}
# a note cited from another lesson: "lezione 8, nota 17", "Foundation, lesson 54, note 2"
CITED = re.compile(r"(?:(%s)[^()\n]{0,4})?([Ll]ezione|[Ll]esson|[Ll]ección) (\d+)(?: d\w+ \w+| of \w+)?,? (note|nota) (\d+)" % "|".join(STAGE))


def least(stage, n, lang):
    return max(1, aim(stage, n, lang)[0] - 1)


def count(t):
    """Words; Chinese has no spaces, a word is about a character and a half."""
    t = "".join(c for c in unicodedata.normalize("NFD", t) if not unicodedata.combining(c))
    han = len(re.findall("[\u3400-\u9fff]", t))
    return round(han / 1.6 + 0.3) + len(re.findall(W, re.sub("[\u3400-\u9fff]", " ", t)))


def read(path):
    out, n, part, last = {}, None, None, None
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = line.split(" | ")[0].rstrip()
        if line.startswith("== doubts"):
            break
        if m := re.match(r"== (\d+)", line):
            n = int(m[1]); out.setdefault(n, {"ex2": {}, "cut": {}})
        elif m := re.match(r"cut\.(it|en|es)\s*:?([\d ,]*)$", line):
            out[n]["cut"][m[1]] = {int(x) for x in re.findall(r"\d+", m[2])}
        elif m := re.match(r"(\d)(!?)[.)]? (.+)$", line):
            last = out[n]["ex2"][int(m[1])] = {"text": m[3].strip(), "new": bool(m[2])}
        elif m := re.match(r"\s+(it|en|es): (.+)$", line):
            last[m[1]] = m[2].strip()
        elif line.strip() not in ("", "ex2", "ex2:"):
            sys.exit(f"line {i} not understood: {line}")
    return out


def main():
    path, check = Path(sys.argv[1]), "--check" in sys.argv
    lang, stage = path.stem.split("-")[:2]
    edits, bad, cuts, moved = read(path), [], 0, {}
    for more in [a for a in sys.argv[2:] if a != "--check"]:
        for n, e in read(more).items():
            edits[n]["ex2"].update(e["ex2"]); edits[n]["cut"].update(e["cut"])
    files = {f: Path(f).read_text(encoding="utf-8") for f in sorted(glob.glob(f"content/{lang}/*.txt"))}
    cited = {}
    for f, t in files.items():
        here = re.match(r"(?:appendix-)?([a-z]+)", Path(f).name)[1]
        for m in CITED.finditer(t):
            cited.setdefault((STAGE.get(m[1], here), int(m[3]), BASE[m[2].lower()]), set()).add(int(m[5]))
    words, sentences = 0, 0
    for f in [f for f in files if Path(f).name.startswith(stage)]:
        head, *blocks = re.split(r"(?m)^(?=== \d)", files[f])
        for bi, b in enumerate(blocks):
            n = int(b.split()[1]); e = edits.pop(n, None)
            if not e:
                continue
            at = f"{stage} {n}"
            x = re.search(r"(?m)^ex2:[ \t]*\n((?:(?:- |  ).*\n?)+)", b)
            items = re.findall(r"- .*\n(?:  .*\n?)*", x[1]) if x else []
            if not e["ex2"]:
                items = []  # only notes to cut
            elif sorted(e["ex2"]) != list(range(1, len(items) + 1)):
                bad.append(f"{at}: {len(items)} sentences, {sorted(e['ex2'])} given"); continue
            for i, old in enumerate(items, 1):
                new = e["ex2"][i]; was = old.split("\n")[0][2:]; s = new["text"]
                plain = lambda t: re.sub(r"[\[\]]", "", t)
                if not new["new"] and plain(s) != plain(was):
                    bad.append(f"{at}.{i}: the sentence changed without !: {plain(was)} -> {plain(s)}")
                if new["new"] and not any(g in new for g in BASE.values()):
                    bad.append(f"{at}.{i}: a new sentence needs its translations")
                k = re.findall(r"\[([^\[\]]*)\]", s); miss = sum(map(count, k)); all_ = count(plain(s))
                if not 1 <= len(k) <= 2 or s.count("[") != len(k) or s.count("]") != len(k) or any(q != q.strip() for q in k):
                    bad.append(f"{at}.{i}: one or two [brackets]: {s}")
                if miss < min(least(stage, n, lang) if n > 6 or stage != "foundation" else 1, all_):
                    bad.append(f"{at}.{i}: only {miss} of {all_} words left out: {s}")
                if re.search(r"[¿¡]|[.?!。？！؟]$", " ".join(k)) :
                    bad.append(f"{at}.{i}: ¿ ¡ and the final mark stay outside: {s}")
                words += miss; sentences += 1
                lines = old.split("\n"); lines[0] = "- " + s
                for g in BASE.values():
                    if g in new:
                        if not any(l.startswith(f"  {g}: ") for l in lines):
                            bad.append(f"{at}.{i}: no {g}: line to change")
                        lines = [f"  {g}: {new[g]}" if l.startswith(f"  {g}: ") else l for l in lines]
                items[i - 1] = "\n".join(lines)
            if items:
                b = b[:x.start(1)] + "".join(items) + b[x.end(1):]
            for g, cut in e["cut"].items():
                sec = re.search(rf"(?m)^notes\.{g}:[ \t]*\n(.*?)(?=^[a-z][\w.]*:|\Z)", b, re.S)
                notes = re.split(r"(?m)^(?=\d+\. )", sec[1]) if sec else [""]
                nums = [int(k.split(".")[0]) for k in notes[1:]]
                if cut - set(nums):
                    bad.append(f"{at}: no note {sorted(cut - set(nums))} in notes.{g}"); continue
                if hit := cut & cited.get((stage, n, g), set()):
                    bad.append(f"{at}: notes.{g} {sorted(hit)} cited from another lesson")
                new = {k: i for i, k in enumerate([k for k in nums if k not in cut], 1)}
                word = "note" if g == "en" else "nota"
                keep = []
                for k, t in zip(nums, notes[1:]):
                    if k in cut:
                        continue
                    t = re.sub(r"^\d+", str(new[k]), t)

                    def renumber(m):
                        if CITED.search(t[max(0, m.start() - 60):m.end()]) and re.search(r"(?:[Ll]ezione|[Ll]esson|[Ll]ección) \d+(?: \w+ \w+)?,? $", t[:m.start()]):
                            return m[0]  # a note of another lesson
                        if int(m[1]) not in new:
                            line = t[t.rfind("\n", 0, m.start()) + 1:m.end()]
                            if re.search(r"\((?:fras[ei]s?|sentences?|righ?[ae]|lines?|líneas?) [^()]*, $", t[:m.start()]):
                                return "\0"  # the list of expressions: the phrase stays, without its note
                            bad.append(f"{at}: notes.{g} {k} points at the cut note {m[1]}: {line[-80:]}")
                            return m[0]
                        return f"{word} {new[int(m[1])]}"
                    t = re.sub(rf"\b{word} (\d+)\b", renumber, t)
                    keep.append(t.replace(", \0", "").replace("\0", ""))
                cuts += len(cut); moved[(stage, n, g)] = new
                tail = re.search(r"\n*\Z", sec[1])[0]
                b = b[:sec.start(1)] + (notes[0] + "".join(keep)).rstrip("\n") + tail + b[sec.end(1):]
            blocks[bi] = b
        files[f] = head + "".join(blocks)
    bad += [f"no lesson {n}" for n in edits]
    for f in files:
        here = re.match(r"(?:appendix-)?([a-z]+)", Path(f).name)[1]

        def far(m):
            new = moved.get((STAGE.get(m[1], here), int(m[3]), BASE[m[2].lower()]), {})
            return m[0][:m.start(5) - m.start()] + str(new.get(int(m[5]), m[5]))
        files[f] = CITED.sub(far, files[f])
    # shortcut: pointers in the plural ("notes 12 and 13") are only listed, to be renumbered by hand; renumber them here if notes are cut again
    for f in files if moved else ():
        for m in re.finditer(r"[^\n]{0,50}\b(?:notes|notas|note) \d+(?:, \d+)*(?: e | y | and |[-–])\d+", files[f]):
            print(f"by hand, {Path(f).name}: {m[0]}")
    print("\n".join(bad))
    print(f"{len(bad)} problems; {sentences} sentences, {words / max(sentences, 1):.1f} words to write; {cuts} notes cut")
    if bad:
        sys.exit(1)
    if not check:
        for f, t in files.items():
            Path(f).write_text(t, encoding="utf-8")


main()
