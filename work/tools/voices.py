#!/usr/bin/env python3
"""Who speaks each dialogue line: proposes a 'voices: f m f ...' line per lesson.

Rules only (no model): a new line is a new speaker (98.5% in the lessons that
name their speakers); 'Name :' prefixes name them; monsieur/madame, sir/madam,
señor/señora give the listener's gender; 'je suis contente', 'estoy cansado',
'enchantée' give the speaker's own; 'je m'appelle Claire' names the speaker.
A lesson is settled when no speaker has contradicting clues and every name
used has a known gender (work/tools/names.json). The rest goes to Haiku.

  voices.py content/fr                 report
  voices.py content/fr --unsettled out.json   dump the unsettled lessons
  voices.py content/fr --write [--answers haiku.json]   write the voices lines
  voices.py work/fr/it/foundation --check    new lessons: every one has a
      voices line, and none contradicts what the rules can tell
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from words import unvowelled  # noqa: E402

# First names (and roles) with a known gender; "x" marks words that are not.
NAMES = {k: v for k, v in json.loads((HERE / "names.json").read_text()).items() if v in ("f", "m")}

VOC = {  # forms of address: the listener's gender
    "fr": {"monsieur": "m", "madame": "f", "mademoiselle": "f", "messieurs": None},
    "es": {"señor": "m", "señora": "f", "señorita": "f", "caballero": "m"},
    "en": {"sir": "m", "madam": "f", "ma'am": "f"},
    "de": {"mein herr": "m", "gnädige frau": "f"},
    "zh": {"先生": "m", "小姐": "f", "女士": "f", "太太": "f", "妈妈": "f", "爸爸": "m", "阿姨": "f", "叔叔": "m"},  # also 王先生
    "ar": {"سيدي": "m", "سيدتي": "f", "آنستي": "f", "أمي": "f", "أبي": "m", "أختي": "f", "أخي": "m", "أستاذ": "m", "أستاذة": "f", "دكتور": "m", "دكتورة": "f"},  # also يَا سَيِّدِي
}
TITLE = {  # titles before a name: that person's gender
    "fr": {"monsieur": "m", "madame": "f", "mademoiselle": "f", "m.": "m", "mme": "f"},
    "es": {"señor": "m", "señora": "f", "señorita": "f", "don": "m", "doña": "f"},
    "en": {"mr": "m", "mrs": "f", "ms": "f", "miss": "f"},
    "de": {"herr": "m", "frau": "f"},
}
INTRO = {  # the speaker gives their name
    "fr": r"\b(?:je m'appelle|moi,? c'est|je suis)\s+([A-ZÉÈ][\w-]+)",
    "es": r"\b(?:me llamo|soy)\s+([A-ZÁÉÍÓÚÑ][\w-]+)",
    "en": r"\b(?:my name is|my name's|i'm|i am)\s+([A-Z][\w-]+)",
    "de": r"\b(?:ich heiße|mein name ist|ich bin(?: der| die)?|hier ist)\s+([A-ZÄÖÜ][\w-]+)",
}
SELF = {  # the speaker's own adjective or participle
    "fr": r"\bje (?:suis|me sens|serai|étais|reste)\s+(?:(?:très|un peu|si|trop|bien|assez|vraiment|tellement|pas|plus|déjà|toujours|encore)\s+)*(\w+)",
    "es": r"\b(?:estoy|soy|estaba|era|me siento|me quedo|me quedé|estaré)\s+(?:(?:muy|un poco|tan|bastante|algo|demasiado|ya|todavía|aún|siempre|no)\s+)*(\w+)",
    "en": None,
}
INTERJ = {  # one word said of oneself
    "fr": {"enchanté": "m", "enchantée": "f", "désolé": "m", "désolée": "f", "ravi": "m", "ravie": "f"},
    "es": {"encantado": "m", "encantada": "f", "perdonado": None},
    "en": {},
}
DEFAULT = {"fr": "f", "es": "m", "en": "f", "de": "m", "zh": "f", "ar": "m"}  # the gender of each language's main voice
PLAIN = str.maketrans({"，": ", ", "。": ". ", "？": "? ", "！": "! ", "：": ": ", "،": ",", "؟": "?", "؛": ";"})  # Chinese and Arabic punctuation, for the rules below
NAME_LINE = re.compile(r"^([A-ZÀ-Ý][\w'-]+(?: [A-ZÀ-Ýa-zà-ÿ][\w'-]+){0,2})\s?:\s")


def lessons(path):
    text = path.read_text()
    for block in re.split(r"^== ", text, flags=re.M)[1:]:
        n = int(block.split()[0])
        title = re.search(r"^title: (.*)", block, re.M)
        lines, inside = [], False
        for l in block.split("\n"):
            if l == "dialogue:":
                inside = True
            elif inside and l.startswith("- "):
                lines.append(unvowelled(l[2:]).translate(PLAIN).strip())
            elif inside and not l.startswith("  "):
                break
        if lines:
            yield n, (title.group(1) if title else ""), lines, ("\nvoices: " in "\n" + block)


STOP = {"dans", "avec", "pour", "comme", "encore", "chez", "ici", "très", "aussi", "desde", "para", "como", "aquí", "allí", "muy", "esta", "este", "una", "uno", "nada", "toda", "todo", "sola", "solo"} - {"sola", "solo"}


def gender_of_word(word, lang, vocab):
    w = word.lower()
    if len(w) < 4 or w in STOP:
        return None
    if lang == "fr":
        if w.endswith("ée"):
            return "f"
        if w.endswith("é"):
            return "m"
        if w.endswith("e") and w[:-1] in vocab and not w.endswith("ne") or w.endswith(("euse", "ive", "enne")) and len(w) > 5:
            return "f"
        if w + "e" in vocab and not w.endswith("e"):
            return "m"
    if lang == "es":
        if w.endswith(("ada", "ida")):
            return "f"
        if w.endswith(("ado", "ido")):
            return "m"
        if w.endswith("a") and w[:-1] + "o" in vocab:
            return "f"
        if w.endswith("o") and w[:-1] + "a" in vocab:
            return "m"
    return None


def settle(lines, lang, vocab, proven=False):
    """(letters or None, reason, speakers): letters when the rules decide.
    With proven, only the genders the text shows (None for the rest)."""
    named = [NAME_LINE.match(l) for l in lines]
    is_named = sum(1 for m in named if m) >= max(2, len(lines) * 0.6)
    if not is_named:
        # A text read by one voice (a biography, a letter, a lecture) has long
        # lines and almost no questions; a conversation, short lines and many.
        q = sum(l.rstrip(' »"”').endswith("?") for l in lines) / len(lines)
        avg = sum(len(l) for l in lines) / len(lines) * (3 if lang == "zh" else 1)  # a character says what three letters do
        if q < 0.1 and avg >= 45:
            return [DEFAULT[lang]] * len(lines), "", ["A"] * len(lines)
        if not (q >= 0.2 and avg <= 60) and len(lines) > 2:
            return None, f"conversation or text? ({q:.0%} questions, lines of {avg:.0f})", ["?"] * len(lines)
    if is_named:
        who, last = [], None
        for m in named:
            last = m.group(1) if m else last
            who.append(last or "?")
    else:
        who = ["A" if i % 2 == 0 else "B" for i in range(len(lines))]
    people = sorted(set(who))
    clues = {p: set() for p in people}
    for p in people:
        if p not in ("A", "B", "?"):
            base = p.split()[-1] if p.split()[0].lower() in TITLE.get(lang, {}) else p.split()[0]
            first = p.split()[0].lower()
            if first in ("la", "le", "el", "the"):  # 'La directrice'
                g = gender_of_word(p.split()[-1], lang, vocab) or {"la": "f", "le": "m", "el": "m"}.get(first)
            elif first in TITLE.get(lang, {}):
                g = TITLE[lang][first]
            else:
                g = NAMES.get(base)
                if g is None:
                    return None, f"unknown name {base}", who
            if g:
                clues[p].add(g)
    two = len(people) == 2
    for i, l in enumerate(lines):
        s = who[i]
        text = NAME_LINE.sub("", l)
        low = text.lower()
        other = [p for p in people if p != s]
        for word, g in VOC.get(lang, {}).items():
            if g and two and re.search(rf"(?:^|[,¡¿!.;:]\s*){'[一-鿿]?' if lang == 'zh' else '(?:يا )?' if lang == 'ar' else ''}{re.escape(word)}\s*(?:[,!?.;]|$)", low):
                clues[other[0]].add(g)
        for t, g in TITLE.get(lang, {}).items():
            for m in re.finditer(rf"(?:^|[,¡¿!.]\s*){re.escape(t)}\s+([A-ZÀ-Ý][\w-]+)\s*(?:[,!?.]|$)", text, re.I):
                if two:
                    clues[other[0]].add(g)
        for m in re.finditer(r"(?:^|[,¡¿!]\s*)([A-ZÀ-Ý][a-zà-ÿ]+)\s*[!?]?$|,\s*([A-ZÀ-Ý][a-zà-ÿ]+)\s*[.!?]*$", text):
            name = m.group(1) or m.group(2)
            if name in NAMES and two:
                clues[other[0]].add(NAMES[name])
        if INTRO.get(lang):
            for m in re.finditer(INTRO[lang], text, re.I):
                name = m.group(1)
                if name[0].isupper() and name in NAMES:
                    clues[s].add(NAMES[name])
        if SELF.get(lang):
            for m in re.finditer(SELF[lang], low):
                g = gender_of_word(m.group(1), lang, vocab)
                if g:
                    clues[s].add(g)
        first = re.match(r"[¡¿]?(\w+)", low)
        if first and INTERJ.get(lang, {}).get(first.group(1)):
            clues[s].add(INTERJ[lang][first.group(1)])
    for p in people:
        if len(clues[p]) > 1:
            return None, f"{p} has both genders", who
    g = {p: next(iter(clues[p])) for p in people if clues[p]}
    if proven:
        return [g.get(p) for p in who], "", who
    # Unknown speakers: the main voice first, then the other one, so two
    # people never share a voice unless the text says they are alike.
    other = {"f": "m", "m": "f"}
    if two:
        a, b = people if who[0] == people[0] else people[::-1]
        if a not in g and b not in g:
            g[a] = DEFAULT[lang]
        if a not in g:
            g[a] = other[g[b]]
        if b not in g:
            g[b] = other[g[a]]
    else:
        for p in people:
            if p not in g:
                return None, f"no gender for {p}", who
    return [g[p] for p in who], "", who


def main():
    folder = Path(sys.argv[1])
    lang = next((p for p in folder.parts if p in DEFAULT), folder.name)
    if "--check" in sys.argv:
        return check(folder, lang)
    files = sorted(f for f in folder.glob("*.txt") if not f.name.startswith("appendix"))
    vocab = set(re.findall(r"\w+", " ".join(f.read_text().lower() for f in files)))
    answers = {}
    for i, a in enumerate(sys.argv):
        if a == "--answers":
            for k, v in json.loads(Path(sys.argv[i + 1]).read_text()).items():
                if k.startswith(lang + "/"):
                    # A text read by one person keeps the language's main voice.
                    answers[k.split("/", 1)[1]] = [DEFAULT[lang]] * len(v) if len(set(v)) == 1 else v
    settled, unsettled, out = 0, [], {}
    for f in files:
        for n, title, lines, has in lessons(f):
            key = f"{f.name}#{n}"
            letters, why, who = settle(lines, lang, vocab)
            if letters is None and key in answers:
                letters = answers[key]
                if len(letters) != len(lines) or set(letters) - {"f", "m"}:
                    sys.exit(f"{key}: the answer has {len(letters)} letters for {len(lines)} lines")
            if letters is None:
                unsettled.append({"key": key, "title": title, "why": why, "lines": lines})
            else:
                settled += 1
                out[key] = letters
    print(f"{lang}: {settled} settled, {len(unsettled)} unsettled")
    for u in unsettled[:400]:
        print(f"  {u['key']}: {u['why']}")
    if "--unsettled" in sys.argv:
        Path(sys.argv[sys.argv.index("--unsettled") + 1]).write_text(json.dumps(unsettled, ensure_ascii=False, indent=1))
    if "--write" in sys.argv:
        for f in files:
            text = f.read_text()
            def put(m):
                n = int(m.group(1))
                letters = out.get(f"{f.name}#{n}")
                block = m.group(0)
                block = re.sub(r"^voices: .*\n", "", block, flags=re.M)
                if letters:
                    block = block.replace("\ndialogue:\n", f"\nvoices: {' '.join(letters)}\ndialogue:\n", 1)
                return block
            f.write_text(re.sub(r"^== (\d+) .*?(?=^== |\Z)", put, text, flags=re.M | re.S))


def check(folder, lang):
    """Writers' lessons: a voices line in each, agreeing with the rules."""
    files = sorted(folder.glob("*.txt"))
    vocab = set(re.findall(r"\w+", " ".join(f.read_text().lower() for f in files)))
    bad = 0
    for f in files:
        text = f.read_text()
        for n, title, lines, has in lessons(f):
            written = re.search(r"^voices: (.*)$", text, re.M)
            if not has or not written:
                print(f"{f.name}#{n}: no voices line")
                bad += 1
                continue
            given = written.group(1).split()
            shown, why, who = settle(lines, lang, vocab, proven=True)
            if shown is None:
                print(f"{f.name}#{n}: {why}; check the voices line by hand")
                continue
            # Only what the text proves counts, not the rules' default guesses.
            wrong = [i + 1 for i, (s, g) in enumerate(zip(shown, given)) if s and s != g]
            if len(given) != len(lines) or wrong:
                print(f"{f.name}#{n}: lines {wrong or 'count'} contradict the text ({' '.join(given)})")
                bad += 1
    print(f"{bad} to look at" if bad else "voices: all fine")


if __name__ == "__main__":
    main()
