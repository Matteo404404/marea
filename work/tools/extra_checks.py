"""Extra content checks the format checker cannot do.

usage: python3 -I extra_checks.py <file>...
- Latin: the pron line without macrons equals the sentence; the sentence has no macrons.
- Chinese: pron has tone marks; the sentence has Han characters. Arabic: the sentence has Arabic letters.
- Any: a lesson title repeated in the same course; a dialogue line repeated in another lesson.
- Any: an it: line printed again, nearly the same, under one of the next two sentences: lines that slipped down.
- Any: a * without its pair; the plan's label "F:" left in a note.
- German, Chinese and Arabic for Italians: an empty line before section 1 of a revision. No «» in an it: line, "..." there.
- German for Italians: the three grammar terms the course does not use (desinenza, trapassato, dieresi).
- Italian notes: a «quotation» beside "(frase N)" or "(battuta N)", "lezione N, frase M" or "(Perfezionamento, lezione N)" that is not in
  the line or lesson named; an example under "Esempio della lezione N" (or "Esempio (lezione)") that is not in
  lesson N. Lessons that are not among the files are not looked at.
"""
import re
import sys
import unicodedata
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from words import ARABIC, unvowelled  # noqa: E402

MACRON = str.maketrans("āēīōūȳĀĒĪŌŪȲ", "aeiouyAEIOUY")


def items(block):
    """(section, text, pron) for every sentence of a lesson block."""
    out, section, cur = [], None, None
    for line in block.split("\n"):
        t = line.strip()
        if re.fullmatch(r"(dialogue|ex1|ex2|notes(\.\w+)?):", t):
            section = t[:-1]
            continue
        if section in ("dialogue", "ex1", "ex2"):
            if line.startswith("- "):
                cur = [section, t[2:], ""]
                out.append(cur)
            elif t.startswith("pron:") and cur:
                cur[2] = t[5:].strip()
    return out


def letters(s):
    s = unicodedata.normalize("NFC", s).replace("[", "").replace("]", "")
    return re.sub(r"[^\w]", "", s).lower()


STAGES = {"Fondamenti": "foundation", "Perfezionamento": "perfectionnement", "Padronanza": "mastery"}
QUOTES = r"((?:«[^»]+»(?:,| e| o)? ?)+)"


def numbers(s):
    """[8, 9, 10, 13] for "8–10 e 13"."""
    out = []
    for a, b in re.findall(r"(\d+)(?:[–-](\d+))?", s):
        out += range(int(a), int(b or a) + 1)
    return out


def quoted(q, text):
    """Whether every word of a quotation begins like one of the text: a note may give the words in another order or
    in their dictionary form. Chinese words have no endings: its characters are looked for as they are, without the pinyin."""
    if chinese := re.findall("[㐀-鿿]+", q):
        return all(run in text for run in chinese)
    if ARABIC.search(q):  # without its transliteration
        q = " ".join(w for w in q.split() if ARABIC.search(w))
    return all(w[:max(3, len(w) - 3)] in text for w in (letters(x) for x in q.split()))


def references(num, stage, block, lessons):
    """The quotations of a lesson's Italian notes that are not where the note says."""
    def text(stage, n, phrases=None):
        whole, dialogue = lessons.get((stage, n), ("", []))
        return "".join(dialogue[i - 1] for i in phrases if i <= len(dialogue)) if phrases else whole

    notes = re.search(r"(?ms)^notes\.it:\n(.*?)(?=^[a-z][\w.]*:$|\Z)", block)  # not at "Completamento: ..."
    example = None  # the lesson a revision table takes its last column from
    for line in notes[1].split("\n") if notes else []:
        found = []
        head = re.search(r"Esempio (?:della lezione (\d+)|(\(lezione\))) *\|\s*$", line)
        if head or not line.startswith("|"):
            example = head and (head[1] or head[2])
        elif example and re.search(r"\w", line):
            last = line.strip("| ").split("|")[-1]
            own = re.search(r"\((\d+)\)\s*$", last)  # "Esempio (lezione)": each row names its lesson
            n = own[1] if own else example
            for cell in re.sub(r"\((?:lezione )?\d+[^)]*\)", "", last).split(";"):
                if text(stage, n) and letters(cell) not in text(stage, n):
                    yield f"the table's example is not in {stage} {n}: {cell.strip()[:90]}"
        row = re.search(r"lezione (\d+), (?:fras[ei]|battut[ae]) ([\d–, e]+)", line) if line.startswith("|") else None
        if row:
            found.append((re.findall(r"«([^»]+)»", line), any, stage, row[1], numbers(row[2])))
        for qs, n, phrases in [] if row or line.startswith("|") else re.findall(
                QUOTES + r"\((?:lezione (\d+), )?(?:fras[ei]|battut[ae]) ([\d–, e]+)\)", line):
            found.append((re.findall(r"«([^»]+)»", qs), all, stage, n or num, numbers(phrases)))
        for q, name, n in re.findall(r"«([^»]+)» \((?:(\w+), )?lezione (\d+)\)", line):
            found.append(([q], any, STAGES.get(name, stage), n, None))
        for name, n, q in re.findall(r"\((\w+), lezione (\d+): «([^»]+)»", line):
            found.append(([q], any, STAGES.get(name, stage), n, None))
        for qs, need, where, n, phrases in found:
            t = text(where, n, phrases)
            if qs and t and not need(quoted(q, t) for q in qs):
                yield f"«{'», «'.join(qs)}» is not in {where} {n}" + (f", line {phrases}" if phrases else "")


assert quoted("你好 nǐ hǎo", "妈妈你好我来了") and not quoted("我来吧", "妈妈你好我来了")
assert quoted("البَيْت al-bayt", "هذاالبيتكبير") and not quoted("كِتَاب kitāb", "هذاالبيتكبير")
assert numbers("8–10 e 13") == [8, 9, 10, 13] and quoted("заме́на до́ма", "озаменедомофона") and not quoted("окно́", "дом")
problems = []
lessons, blocks = {}, []
titles = defaultdict(list)
lines = defaultdict(list)
for f in sys.argv[1:]:
    text = open(f).read()
    lang = re.search(r"(?m)^course:\s*(\w+)", text).group(1)
    for b in re.split(r"(?m)^(?===\s)", text)[1:]:
        num = b.split()[1]
        at = f"{f} {lang} {num}"
        stage = re.search(r"(?m)^stage:\s*(\w+)", text)
        lessons[(stage and stage[1], num)] = letters(b), [letters(s) for sec, s, _ in items(b) if sec == "dialogue"]
        blocks.append((at, num, stage and stage[1], b))
        m = re.search(r"(?m)^title:\s*(.+)$", b)
        if m:
            titles[(lang, m.group(1).strip())].append(num)
        for sec, s, pron in items(b):
            if sec == "dialogue" and len(unvowelled(s)) > (12 if lang == "zh" else 25):
                lines[(lang, s)].append(num)
            if lang == "la":
                if s.translate(MACRON) != s:
                    problems.append(f"{at}: Latin text has macrons: {s}")
                if pron and letters(pron.translate(MACRON)) != letters(s):
                    problems.append(f"{at}: pron differs from text:\n    {s}\n    {pron}")
            if lang == "ar" and not ARABIC.search(s):
                problems.append(f"{at}: no Arabic letters: {s}")
            if lang == "zh":
                if not re.search(r"[一-鿿]", s):
                    problems.append(f"{at}: no Chinese characters: {s}")
                if pron and not re.search(r"[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]", pron):
                    problems.append(f"{at}: pinyin without tone marks: {pron}")
for at, num, stage, b in blocks:
    problems += [f"{at}: {r}" for r in references(num, stage, b, lessons)]
    if at.split()[1] in ("de", "zh", "ar") and re.search(r"(?m)^kind: revision", b) and re.search(r"(?m)^notes\.it:\n.+\n1\. ", b):
        problems.append(f"{at}: no empty line between the opening sentence and section 1")
    pairs = re.findall(r"(?m)^- (.+)\n(?:  (?!it:).*\n)*  it: (.+)$", b)
    alike = lambda x, y: SequenceMatcher(None, x, y).ratio()
    for i, (s, it) in enumerate(pairs):
        for s2, it2 in pairs[i + 1:i + 3]:
            if (len(it) > 25 and alike(it, it2) > .85 or min(len(it), len(it2)) > 40 and alike(it, it2) > .7) and alike(s, s2) < .5:
                problems.append(f"{at}: the Italian of the line before is printed again: {it2[:80]}")
    if at.split()[1] == "ar":
        for s, it in pairs:  # an Italian line that has slipped onto the next sentence: «لَا.» with three sentences under it
            if len(it) > 40 and len(it) > 5 * len(unvowelled(s)):
                problems.append(f"{at}: the Italian is far longer than its line, has it slipped?: {s[:40]} | {it[:60]}")
    part = ""
    for l in b.splitlines():  # an unclosed * prints the stress sign itself, and the wrong syllable in bold
        part = l if re.match(r"[a-z]", l) else part
        if l.count("*") % 2 and (re.match(r"\s*(\w+\.)*pron\.", l) or part.startswith(("sounds.", "notes."))):
            problems.append(f"{at}: a * without its pair: {l.strip()[:90]}")
        if at.split()[1] == "de" and re.search(r"(?i)\b(desinenz[ae]|trapassato|dieresi)\b", l):
            problems.append(f"{at}: this course says finale, piuccheperfetto, Umlaut: {l.strip()[:90]}")
        if at.split()[1] in ("de", "zh", "ar") and re.match(r"\s+it:.*[«»]", l):
            problems.append(f"{at}: «» in an it: line: {l.strip()[:90]}")
        if at.split()[1] == "ar" and l.count("«") != l.count("»"):
            problems.append(f"{at}: a « without its »: {l.strip()[:90]}")
        if at.split()[1] == "ar" and (part.startswith("notes.") or re.match(r"\s+rubric\.", l)) and not l.startswith("|"):  # a word in «» has its transliteration the first time a note quotes it; a particle or an ending (بِـ, ـِي) may go without
            quotes = [q for lead, q in re.findall(r"(senza vocali: )?«([^»]*)»", l) if not lead]
            for q in quotes:
                if re.search(r"[؀-ۿ]{3}", q) and "ـ" not in q and not re.search("[a-zʿāīū]", q) and not any(q in o and re.search("[a-zʿāīū]", o) for o in quotes):
                    problems.append(f"{at}: no transliteration in the note: «{q}»")
        if part.startswith("notes.") and re.search(r"\bF: ", l):  # the plan's own mark for a false friend
            problems.append(f"{at}: the plan's label F: in a note: {l.strip()[:90]}")
for (lang, t), nums in titles.items():
    if len(nums) > 1 and any(int(n) % 7 for n in nums):  # the revisions share one title
        problems.append(f"{lang}: title '{t}' used by lessons {nums}")
for (lang, s), nums in lines.items():
    if len(set(nums)) > 1:
        problems.append(f"{lang}: line repeated in lessons {sorted(set(nums))}: {s[:70]}")
print("\n".join(problems))
print(f"{len(problems)} problems", file=sys.stderr)
