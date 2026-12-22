#!/usr/bin/env python3
"""Checks the stress marks of Russian text against a dictionary of stressed word forms (and «подо мной», «об у́жине»).
usage: python3 -I work/tools/stress_ru.py FILE...            file:line: word -> the dictionary's stress, for a
                                                             wrong mark or a missing one
       python3 -I work/tools/stress_ru.py --fix FILE...      corrects the words that have only one right stress
                                                             (not one quoted as wrong beside the right one),
                                                             then prints what is left
       python3 -I work/tools/stress_ru.py --unknown FILE...  the words the dictionary does not have
       python3 -I work/tools/stress_ru.py --say 'сло́во'      one word
       ~/.local/share/marea-stress/venv/bin/python -I work/tools/stress_ru.py --context FILE...
       python3 -I work/tools/stress_ru.py --build RU.jsonl.gz | --test
The dictionary is English Wiktionary's Russian (https://kaikki.org/dictionary/Russian/, CC BY-SA), kept
out of the repository in ~/.local/share/marea-stress/forms.tsv; --build writes it from the download.
It cannot tell homographs apart: «сло́ва» and «слова́» are both words, so a wrong one of the two passes.
--context reads the sentence instead: it prints where the lessons and the Silero model (silero-stress and
the CPU torch in that venv) disagree. The model errs too, so a person decides there.
A right form that the dictionary lacks goes in OK below, with the reason."""
import gzip, json, re, sys
from collections import ChainMap
from pathlib import Path

DATA = Path.home() / ".local/share/marea-stress/forms.tsv"
ACUTE = "\u0301"
VOWELS = "аеёиоуыэюя"
LETTERS = f"[а-яёА-ЯЁ{ACUTE}]+"
# not a prefix, root or ending quoted with its hyphen («-лете́-», «-ого́»)
WORD = re.compile(rf"(?<![-а-яёА-ЯЁ{ACUTE}]){LETTERS}(?:-{LETTERS})*(?![-а-яёА-ЯЁ{ACUTE}])")
# tags of Wiktionary forms that are not words, and of forms a course must not teach as standard
NOT_WORDS = {"romanization", "table-tags", "inflection-template", "class"}
NOT_STANDARD = {"nonstandard", "proscribed", "dated", "archaic", "obsolete", "dialectal", "colloquial", "regional",
                "misspelling", "slang"}
HARD = "ый ого ому ым ом ая ой ую ою ое ые ых ыми".split()
SOFT = "ий его ему им ем ая ей ую ею ее ие их ими".split()
OK = {
    "кра́сна": "the folk tale's fixed epithet, кра́сна де́вица",
    "со́чах": "quoted as wrong: Со́чи does not decline",
    "зву́копись": "Russian Wiktionary",
    "скольки́": "Russian Wiktionary: colloquial, до скольки́",
    "не́откуда": "Russian Wiktionary; the dictionary has only the wrong form",
    "нове́е": "English Wiktionary has only но́вее; Russian Wiktionary (Zaliznyak) gives нове́е",
}
# what a lesson quotes as wrong, and where
QUOTED = {"ква́ртал": "mastery/054 mastery/056", "тиха́я": "perfectionnement/023"}
# words too («го́лос зво́нок», «вы пого́дите»), but in these lessons always written for звоно́к, звонки́, те́сно, погоди́те, поездо́в
RARE = "неотку́да зво́нок зво́нки тесно́ пого́дите по́ездов по́ездам по́ездами по́ездах".split()
UNSTRESSED = {"из-за", "из-под", "обо", "безо", "изо", "ото", "подо", "передо"}
# «Под мной» and «о ужине» passed every reading: подо мной, со мной, ко мне, обо мне; об before a vowel
PREPOSITION = re.compile(r"(?<![-а-яё])(?:(?:под|над|перед|с|к|об?) мн(?:ой|е)(?![а-яё])|о [аоуиэ])", re.I)


def bare(w):
    return w.replace(ACUTE, "").lower()


def vowels(w):
    return sum(c in VOWELS for c in bare(w))


def stress(w):
    """The number of the stressed vowel (0 is the first), None when the word shows none. The last mark counts:
    the dictionary also marks the secondary stress of compounds («Са́нкт-Петербу́рг»)."""
    n, yo, last = -1, None, None
    for i, c in enumerate(w.lower()):
        if c in VOWELS:
            n += 1
            if w[i + 1:i + 2] == ACUTE:
                last = n
            if c == "ё":
                yo = n
    return yo if last is None else last


def mark(w, n):
    """The unmarked word w with its vowel number n stressed."""
    out, k = "", -1
    for c in w:
        out += c
        if c.lower() in VOWELS:
            k += 1
            if k == n and c not in "ёЁ":
                out += ACUTE
    return out


def participle(p):
    """The other forms of a participle given in the nominative masculine: the stress stays where it is, but a
    short feminine may move it to the ending, and -ённый moves it in every short form."""
    m = re.fullmatch(r"(.+?)(ый|ий)(ся)?", p)
    if not m:
        return
    stem, end, refl = m[1], m[2], m[3] or ""
    for e in HARD if end == "ый" else SOFT:
        yield stem + e + refl
    if end == "ый" and not refl and re.search(r"(нн|т)$", stem):
        short = stem[:-1] if stem.endswith("нн") else stem
        yield short
        if short.endswith("ён"):
            yield from (short[:-2] + "ен" + v + ACUTE for v in "аоы")
        else:
            yield from (short + v for v in "аоы")
            yield short.replace(ACUTE, "") + "а" + ACUTE


def build(src):
    forms = {}  # bare form -> {stressed vowel: True when a standard form has it}

    def add(w, standard=True):
        # «кто́-нибу́дь»: the particle's stress is not the word's
        w = re.sub(r"-(нибу́дь|ли́бо)$", lambda m: m[0].replace(ACUTE, ""), w.replace("\u0300", ""))
        if WORD.fullmatch(w) and vowels(w) > 1 and stress(w) is not None:
            d = forms.setdefault(bare(w), {})
            d[stress(w)] = d.get(stress(w), False) or standard

    with gzip.open(src, "rt", encoding="utf-8") as f:
        for line in f:
            entry = json.loads(line)
            add(entry["word"])  # a word with ё has no other form that shows its stress
            for x in entry.get("forms", []):
                tags = set(x.get("tags", []))
                if tags & NOT_WORDS:
                    continue
                for w in re.split(r"[\s,/]+", re.sub(r"[*△¹²³⁴⁵]", "", x["form"])):
                    for v in {w.replace("(", "").replace(")", ""), re.sub(r"\(.*?\)", "", w)}:
                        add(v, not tags & NOT_STANDARD)
                        if "participle" in tags and "adverbial" not in tags:
                            for p in participle(v):
                                add(p, not tags & NOT_STANDARD)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text("".join(f"{w}\t{' '.join(f'{n}' if s else f'{n}?' for n, s in sorted(d.items()))}\n"
                            for w, d in sorted(forms.items())), encoding="utf-8")
    print(f"{len(forms)} forms in {DATA}")


def load():
    if not DATA.exists():
        sys.exit(f"no stress dictionary in {DATA}: see --build in {Path(__file__).name}")
    out = {}
    for line in DATA.read_text(encoding="utf-8").splitlines():
        w, _, ns = line.partition("\t")
        out[w] = {int(n.rstrip("?")): not n.endswith("?") for n in ns.split()}
    for w in OK:
        out.setdefault(bare(w), {})[stress(w)] = True
    for w in RARE:
        out[bare(w)].pop(stress(w), None)
    return out


def accept(d, f):
    """The dictionary for one file: what the lesson quotes as wrong passes there."""
    here = [w for w, where in QUOTED.items() if any(x in f for x in where.split())]
    return ChainMap({bare(w): {**d[bare(w)], stress(w): True} for w in here}, d) if here else d


def known(d, w):
    """The dictionary's stresses of the bare word w, also through a «не-» or «по-» it does not list."""
    if w in d:
        return d[w]
    for p in ("не", "по"):
        if w.startswith(p) and w[len(p):] in d and (p == "не" or w.endswith(("е", "ей"))):
            return {n + 1: s for n, s in d[w[len(p):]].items()}
    return None


def words(line):
    """The words of a line that show their stress: not an unstressed preposition, nor the word after a preposition,
    «не» or «ни» that takes the stress (на́ пол, не́ был)."""
    before = ""
    for m in WORD.finditer(line):
        w = m[0].lower()
        lost = ACUTE not in w and ACUTE in before and vowels(before) == 1
        before = w
        if not (lost or w in UNSTRESSED or w == "надо" and line[m.end():].startswith(" мн")):
            yield m


def look(d, token):
    """(None, None) when the stress is right, ("", None) when unknown, else (word, its right forms)."""
    # «ку́пли-прода́жи» shows a stress in each part, «ка́к-нибудь» one for the whole
    whole = "-" not in token or known(d, bare(token)) and token.count(ACUTE) < 2
    for w in [token] if whole else token.split("-"):
        n, k = stress(w), known(d, bare(w))
        if vowels(w) < 2:
            continue
        if not k:
            # a stressed «е» in place of «ё» («пойме́те»)
            yo = w.replace("е" + ACUTE, "ё").replace("Е" + ACUTE, "Ё")
            return (w, [yo]) if yo != w and (known(d, bare(yo)) or {}).get(n) else ("", None)
        if not k.get(n):
            plain = w.replace(ACUTE, "")
            return w, [mark(plain, x) for x, standard in k.items() if standard or not any(k.values())]
    return None, None


def fix(d, line):
    """The line with every wrong stress corrected that has one right form, unless the line has that one too:
    then the wrong one is quoted as wrong («звони́т», а не «зво́нит»)."""
    out, end = "", 0
    for m in words(line):
        t = m[0]
        for _ in t.split("-"):
            w, forms = look(d, t)
            if w and len(forms) == 1 and (ACUTE not in w or forms[0].lower() not in line.lower()):
                t = t.replace(w, forms[0])
        out, end = out + line[end:m.start()] + t, m.end()
    return out + line[end:]


def context(files):
    """Where the lessons' stress differs from the one the Silero model gives the word in its sentence."""
    from silero_stress import load_accentor
    say = load_accentor()
    for f in files:
        for i, line in enumerate(Path(f).read_text(encoding="utf-8").splitlines(), 1):
            # Russian sentences: whole lines, or what an Italian line quotes
            for s in re.findall("«([^«»]+)»", line) if re.search("[a-z]{3}", re.sub("^[a-z0-9.]+:", "", line)) else [line]:
                mine = WORD.findall(s)
                if not any(ACUTE in w for w in mine):
                    continue
                theirs = WORD.findall(re.sub(r"\+(.)", rf"\1{ACUTE}", say(s.replace(ACUTE, "").replace("+", " "))))
                if len(mine) != len(theirs):
                    print(f"{f}:{i}: not compared: {s[:60]}")
                    continue
                for k, (a, b) in enumerate(zip(mine, theirs)):
                    if vowels(a) > 1 and stress(a) is not None and stress(b) not in (None, stress(a)):
                        print(f"{f}:{i}: {a} | {b} | {' '.join(mine[max(0, k - 4):k + 4])}")


def test():
    assert stress("томо́в") == 1 and stress("ещё") == 1 and stress("трёхэта́жный") == 2 and stress("слова") is None
    assert mark("слова", 1) == "слова́" and mark("ещё", 1) == "ещё"
    p = list(participle("и́зданный"))
    assert "и́зданное" in p and "и́здан" in p and "издана́" in p
    assert {"решён", "решена́", "решённых"} <= set(participle("решённый"))
    assert "заня́вшегося" in participle("заня́вшийся")
    d = {"томов": {1: True}, "творог": {0: True, 1: True}, "звонит": {1: True, 0: False}, "нужно": {0: True},
         "милее": {1: True}, "лучший": {0: True}}
    assert look(d, "томо́в") == (None, None) and look(d, "то́мов") == ("то́мов", ["томо́в"])
    assert look(d, "тво́рог") == look(d, "творо́г") == (None, None)
    assert look(d, "зво́нит") == ("зво́нит", ["звони́т"])
    assert fix(d, "Говоря́т «звони́т», а не «зво́нит».") == "Говоря́т «звони́т», а не «зво́нит»."
    assert fix(d, "Из-за́ томов, на́ томов, надо мной: томов.") == "Из-за́ томо́в, на́ томов, надо мной: томо́в."
    assert look(d, "НУЖНО́") == ("НУЖНО́", ["НУ́ЖНО"]) and look(d, "томов") == ("томов", ["томо́в"])
    assert look(d, "помиле́е") == (None, None) and look(d, "поми́лее") == ("поми́лее", ["помиле́е"])
    assert look(d, "абракада́бра") == ("", None)
    assert all(map(PREPOSITION.search, ["Под мной окно", "письмо к мне", "думала о ужине"]))
    assert not PREPOSITION.search("Надо мной, со мной, обо мне, об ужине, о еде, к мнению, О, это он")
    k = {"квартал": {1: True}, "тихая": {0: True}}
    assert look(accept(k, "work/ru/it/mastery/054.txt"), "ква́ртал") == (None, None) != look(accept(k, "x.txt"), "ква́ртал")
    assert look({**d, "поймёте": {1: True}}, "Пойме́те") == ("Пойме́те", ["Поймёте"])
    assert WORD.findall("«-лете́-», «при-», кто́-то и вы-") == ["кто́-то", "и"]
    d.update({"купли": {0: True}, "продажи": {1: True}, "купли-продажи": {3: True}, "санкт-петербург": {3: True},
              "полили": {0: True, 1: True}})
    assert look(d, "ку́пли-прода́жи") == look(d, "Санкт-Петербу́рг") == (None, None)
    assert fix(d, "Нужно́ со́рок то́мов: купли́-про́дажи полили́.") == "Ну́жно со́рок томо́в: ку́пли-прода́жи полили́."
    print("ok")


def main(args):
    if args[:1] == ["--build"]:
        return build(args[1])
    if args[:1] == ["--test"]:
        return test()
    if args[:1] == ["--context"]:
        return context(args[1:])
    words_of = load()
    d = words_of
    if args[:1] == ["--say"]:
        k = known(d, bare(args[1]))
        return print(" / ".join(mark(bare(args[1]), n) + ("" if s else " (not standard)") for n, s in k.items())
                     if k else "not in the dictionary")
    unknown = {} if args[:1] == ["--unknown"] else None
    fixing = args[:1] == ["--fix"]
    bad = 0
    for f in args[unknown is not None or fixing:]:
        text = Path(f).read_text(encoding="utf-8")
        d = accept(words_of, f)
        if fixing and (new := "".join(fix(d, line) for line in text.splitlines(keepends=True))) != text:
            Path(f).write_text(new, encoding="utf-8")
            text = new
        for i, line in enumerate(text.splitlines(), 1):
            for t in (m[0] for m in words(line)):
                w, right = look(d, t)
                if w == "" and unknown is not None:
                    unknown.setdefault(t.lower(), []).append(f"{f}:{i}")
                elif w and unknown is None:
                    bad += 1
                    print(f"{f}:{i}: {w} -> {' / '.join(right)}")
            if unknown is None and (m := PREPOSITION.search(line.replace(ACUTE, ""))):
                bad += 1
                print(f"{f}:{i}: {m[0]} -> the preposition needs its «о» or «б»")
    for w, where in sorted((unknown or {}).items()):
        print(f"{w}\t{len(where)}\t{where[0]}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
