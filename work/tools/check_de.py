#!/usr/bin/env python3
"""Checks the German of lessons and books against a dictionary: articles, plurals, cases, capitals, spelling, haben/sein.
usage: python3 -I work/tools/check_de.py FILE...            file:line: what is wrong, only what is certain
       python3 -I work/tools/check_de.py --unknown FILE...  the words the dictionary does not have, and the
                                                            doubtful agreements: a person reads these
       python3 -I work/tools/check_de.py --say Tür gehen    a noun's article and plural, a verb's forms, the sounds
       python3 -I work/tools/check_de.py --build German.jsonl.gz Deutsch.jsonl.gz | --test
What it reads: every German sentence (dialogue, exercises, tasks, title, numeral) and the German in «» of the Italian
notes; in the notes' whole text also «die Tür, -en» (the forms: -en, -, ¨-e, ¨-er, ¨-, die Türen), «gehen, ging, ist
gegangen» (or its table row) and "«Tür» è femminile". A quotation after "non" or "mai" is a wrong form shown as wrong.
The dictionary is Wiktionary (CC BY-SA), kept out of the repository in ~/.local/share/marea-german/german.sqlite: the
German entries of the English edition and, for the sounds figure_de.py needs and as a second opinion, the German edition:
  curl -A curl -O https://kaikki.org/dictionary/German/kaikki.org-dictionary-German.jsonl.gz
  curl -A curl -O https://kaikki.org/dewiktionary/Deutsch/kaikki.org-dictionary-Deutsch.jsonl.gz
A finding needs both editions to exclude the form. It does not see a wrong but possible form (der Frau for die Frau,
«das» for «dass», a right word in the wrong place), word order, or a pronoun of the wrong gender.
A right form that both editions lack goes in OK below, with the reason."""
import gzip, json, re, sqlite3, sys
from collections import Counter
from functools import lru_cache
from itertools import islice, product
from pathlib import Path

DATA = Path.home() / ".local/share/marea-german/german.sqlite"
OK = {"eurem": "form of euer"}  # word: why it is right
NAMED = {"Faust": "the drama: auf den Faust"}  # a common noun that is a name of another gender too: not checked
W = r"[^\W\d_]+"
GENDERS = {"masculine": "m", "feminine": "f", "neuter": "n"}
CASES = {"nominative": "n", "genitive": "g", "dative": "d", "accusative": "a"}
NOT_FORMS = {"romanization", "table-tags", "inflection-template", "class", "auxiliary", "diminutive", "alternative",
             "abbreviation", "variant"}
NOT_STANDARD = {"nonstandard", "proscribed", "archaic", "obsolete", "dialectal", "misspelling", "slang"}
WRONG = re.compile(r"deprecated in the spelling|Switzerland and Liechtenstein|misspelling|obsolete (?:spelling|form) of"
                   r"|superseded spelling|nonstandard spelling", re.I)

# ---------------------------------------------------------------- the dictionary: one JSON record per word
# p  kinds: n noun, N place or brand, S surname or first name, v verb form, A adjective as in the dictionary, a declined
#    adjective, o any other word            r  a noun form's case, number, gender: "dsf", "np-"
# e, d  genders by the English and the German edition ("p" plural only)          E, D  plurals, likewise
# x, X  the right spelling of an old or a Swiss one, by the English and the German edition
# i  sounds (every word of the German edition has them); j  sounds as a name
# aux, past, part, pres  an infinitive's forms                                   of  a participle's infinitives


def readings(form, genders):
    """The readings of a form of a noun's table: its tags say case, number, sometimes the gender."""
    tags = set(form.get("tags", []))
    cases, numbers = [CASES[t] for t in tags if t in CASES], [t[0] for t in ("singular", "plural") if t in tags]
    own = [GENDERS[t] for t in tags if t in GENDERS] or genders
    for c, n in product(cases, numbers):
        yield from ([f"{c}p-"] if n == "p" else [f"{c}s{g}" for g in own])


def verb(e, add):
    w = e["word"]
    for x in e.get("forms", []):
        t, form = set(x.get("tags", [])), x["form"].rstrip("!")
        if "auxiliary" in t:
            add(w, "aux", *re.findall("haben|sein", form))
        elif "source" in x or t & NOT_STANDARD:
            continue
        elif t == {"past"}:
            add(w, "past", form)
        elif t in ({"present", "singular", "third-person"}, {"present"}) and "ich" not in x.get("pronouns", []):
            add(w, "pres", form)
        elif t in ({"participle", "past"}, {"participle-2", "perfect"}):
            add(w, "part", form)
            add(form, "of", w)


def from_english(e, add):
    w, senses, pos = e["word"], e["senses"], e["pos"]
    glosses = [(s.get("glosses") or [""])[0] for s in senses]
    if all(s.get("alt_of") for s in senses) and all(map(WRONG.search, glosses)):
        return add(w, "x", re.split(r" (?:which|used) ", senses[0]["alt_of"][0]["word"])[0])
    if all(s.get("form_of") for s in senses) and {h["name"] for h in e.get("head_templates", [])} <= {"head"}:
        return  # the table of its dictionary form has it
    if pos in ("prefix", "suffix", "character", "symbol") or all(set(s.get("tags", [])) & NOT_STANDARD for s in senses):
        return
    kind = {"noun": "n", "verb": "v", "adj": "A", "name": "N"}.get(pos, "o")
    if kind == "N" and re.search("surname|given name", glosses[0]):
        kind = "S"
    add(w, "p", kind)
    if kind == "v":
        verb(e, add)
    tags = {t for s in senses for t in s.get("tags", [])}
    genders = [g for t, g in GENDERS.items() if t in tags]
    if kind == "n":
        add(w, "e", *genders or (["p"] if "plural" in tags else []))
    for x in e.get("forms", []):
        t = set(x.get("tags", []))
        if " " in x["form"] or t & (NOT_FORMS | NOT_STANDARD) or kind == "n" and t <= set(GENDERS) | {"rare"}:
            continue
        if kind == "n":
            add(x["form"], "p", "n")
            add(x["form"], "r", *readings(x, genders))
            if "plural" in t and not t & set(CASES):
                add(w, "E", x["form"])
        elif kind in "vA":
            add(x["form"], "p", "v" if kind == "v" else "A" if t == {"comparative"} else "a")


def from_german(e, add):
    w, pos, title, tags = e["word"], e["pos"], e.get("pos_title") or "", set(e.get("tags", []))
    if pos == "unknown" and {"alt-of", "obsolete"} <= tags or title == "Alte Schreibweise":
        return add(w, "X", *[a["word"] for s in e["senses"] for a in s.get("alt_of", [])][:1])
    if " " in w or w[0] == "-" or w[-1] == "-" or tags & NOT_STANDARD:
        return
    kind = {"noun": "n", "verb": "v", "name": "N"}.get(pos, "o")
    if pos == "adj" or "Partizip" in title:
        kind = "A" if title in ("Adjektiv", "Komparativ") else "a" if "Dekl" in title or title == "Superlativ" else "vA"
    if title in ("Nachname", "Vorname"):
        kind = "S"
    add(w, "p", *kind)
    # the first pronunciation is the standard one; those with a label are regional or rare
    ipa = [s for s in e.get("sounds", []) if "ipa" in s and "…" not in s["ipa"]]
    ipa.sort(key=lambda s: bool(s.get("tags") or s.get("raw_tags")))
    if ipa:
        add(w, "j" if kind == "S" else "i", ipa[0]["ipa"].strip("[]/"))
    if title == "Verb":
        verb(e, add)
    if kind == "n" and title == "Substantiv":
        genders = [g for t, g in GENDERS.items() if t in tags]
        add(w, "d", *genders)
        for x in e.get("forms", []):
            t = set(x.get("tags", []))
            if " " in x["form"] or t & (NOT_FORMS | NOT_STANDARD):
                continue
            add(x["form"], "r", *readings(x, genders))
            if {"nominative", "plural"} <= t:
                add(w, "D", x["form"])


def parse(job):
    german, lines = job
    out = []
    for line in lines:
        (from_german if german else from_english)(json.loads(line), lambda w, k, *v: out.extend((w, k, x) for x in v))
    return out


def build(english, german):
    from multiprocessing import Pool

    def jobs():
        for n, f in enumerate((english, german)):
            with gzip.open(f, "rb") as lines:
                while part := list(islice(lines, 3000)):
                    yield bool(n), part
    words = {}
    with Pool() as pool:
        for out in pool.imap(parse, jobs()):
            for w, k, v in out:
                old = words.setdefault(w, {}).setdefault(k, [])
                if v not in old:
                    old.append(v)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.unlink(missing_ok=True)
    with sqlite3.connect(DATA) as db:
        db.execute("create table words (w text primary key, j text) without rowid")
        db.executemany("insert into words values (?, ?)",
                       ((w, json.dumps(words[w], ensure_ascii=False)) for w in sorted(words)))
    print(f"{len(words)} words in {DATA}")


class Dictionary:
    def __init__(self):
        if not DATA.exists():
            sys.exit(f"no German dictionary in {DATA}: see --build in {Path(__file__).name}")
        self.db = sqlite3.connect(f"file:{DATA}?mode=ro", uri=True)
        self.get = lru_cache(maxsize=None)(self.find)

    def find(self, w):
        row = self.db.execute("select j from words where w = ?", (w,)).fetchone()
        return json.loads(row[0]) if row else {"p": ["o"]} if w in OK else None


# ---------------------------------------------------------------- one word
def kinds(d, w):
    """The word's kinds, "" when the dictionary lacks it or has it only as a wrong spelling."""
    return "".join((d.get(w) or {}).get("p", []))


def split(d, w):
    """The ways to read an unknown noun as a compound: [(first part, linking s, last part)]."""
    out = []
    for k in range(3, len(w) - 2):
        last = w[k:].capitalize()
        for link in ("", "s"):
            first = w[:k - len(link)]
            if w[:k].endswith(link) and len(first) > 2 and "n" in kinds(d, last) \
                    and set(kinds(d, first) + kinds(d, first.lower())) & set("nNvAo"):
                out.append((first, link, last))
    return out


UNITS = "ein|eins|zwei|zwo|drei|vier|fünf|sech|sechs|sieb|sieben|acht|neun|zehn|elf|zwölf|zwanzig|dreißig|(?:vier|fünf|sech|sieb|acht|neun)zig"
NUMBER = re.compile(rf"(?:(?:{UNITS}|hundert|tausend|und)+)(?:s?te[nrsm]?)?")


def known(d, w):
    """Whether the word exists, its first letter small or capital."""
    if kinds(d, w) or w[0].isupper() and kinds(d, w[0].lower() + w[1:]) or NUMBER.fullmatch(w.lower()):
        return True
    if "-" in w:
        return all(known(d, p) for p in w.split("-") if p)
    return w[0].isupper() and bool(split(d, w))


def right_spelling(d, w):
    """The word's right spelling when it certainly has a wrong one: an old or Swiss one, ss for ß, ae for ä."""
    here = d.get(w) or d.get(w[0].lower() + w[1:]) or {}
    old = "X" in here and not here.keys() & {"i", "d"} or "x" in here and "p" not in here
    if w in SWISS or old and not (w[0].isupper() and kinds(d, w[0].lower() + w[1:])):
        x = SWISS.get(w) or here.get("X", here.get("x"))[0]
        return x[0].upper() + x[1:] if w[0].isupper() else x
    if "ss" in w and "i" not in here:  # the English edition has the forms of Swiss words too (grosse)
        v = w.replace("ss", "ß")
        if "i" in (d.get(v) or d.get(v[0].lower() + v[1:]) or {}):
            return v
    if known(d, w):
        return None
    for a, b in (("ss", "ß"), ("ß", "ss"), ("ae", "ä"), ("oe", "ö"), ("ue", "ü"), ("Ae", "Ä"), ("Oe", "Ö"), ("Ue", "Ü")):
        v = w.replace(a, b)
        if v != w and (set(kinds(d, v) + kinds(d, v[0].lower() + v[1:])) - set("NS") or "ß" in a + b and split(d, v)):
            return v
    return None


SWISS = {"Strasse": "Straße", "Strassen": "Straßen"}  # also a form of «Strass», rhinestones
FORMAL = "sie ihr ihre ihren ihrem ihrer ihres ihnen du dich dir dein deine deinen deinem deiner deines euch euer".split()

# ---------------------------------------------------------------- a determiner and its noun
DER = {"der": "nsm dsf gsf gp-", "die": "nsf asf np- ap-", "das": "nsn asn", "den": "asm dp-", "dem": "dsm dsn",
       "des": "gsm gsn"}
ENDINGS = {"er": DER["der"], "e": DER["die"], "es": "nsn asn gsm gsn", "en": DER["den"], "em": DER["dem"]}
DET = {w: set(r.split()) for w, r in DER.items()}
for stem in "dies jed jen welch".split():
    DET.update({stem + e: set(r.split()) for e, r in ENDINGS.items()})
EIN = {}
for stem in "ein kein mein dein sein unser euer eur ihr".split():
    if stem != "euer":
        EIN.update({stem + e: set(r.split()) - ({"nsm", "nsn", "asn"} if e != "e" else set()) for e, r in ENDINGS.items()})
    if stem not in ("eur", "sein", "ihr"):  # «sein», «ihr» are other words too
        EIN[stem] = {"nsm", "nsn", "asn"}
MERGED = {"im": "dsm dsn", "am": "dsm dsn", "vom": "dsm dsn", "zum": "dsm dsn", "beim": "dsm dsn", "zur": "dsf",
          "ins": "asn", "ans": "asn", "aufs": "asn", "fürs": "asn", "durchs": "asn", "ums": "asn"}
MERGED = {w: set(r.split()) for w, r in MERGED.items()}
DET |= EIN | MERGED
# These are pronouns too («Macht das Spaß?», «Hat jeder Zeit?»): certain only where a pronoun cannot stand
PRONOUNS = set("der die das den dem einem einer eines keiner keins".split()) | {
    s + e for s in ("dies", "jed", "jen", "welch") for e in ENDINGS}
# These never stand without their noun
ATTRIBUTIVE = {"ein", "mein", "dein", "kein", "unser", *MERGED}
# prepositions with their cases; not those that are something else too (um, seit, während, bis, nach, aus, außer)
PREPOSITIONS = dict.fromkeys("mit bei von zu".split(), "d") | dict.fromkeys("für durch ohne gegen".split(), "a") | \
    dict.fromkeys("in an auf unter über vor hinter neben zwischen".split(), "da")
ADVERBS = set("sehr ganz so zu besonders wirklich".split())
TOKEN = re.compile(rf"{W}(?:[-'’]{W})*-?|\d[\d.,]*|[^\w\s]")


def noun_readings(d, w):
    """All the readings a capitalised word can have as a noun, None when they are not known for certain."""
    e = d.get(w) or {}
    p, low = "".join(e.get("p", [])), w[0].lower() + w[1:]
    # a name; a nominalised adjective (das Gute, ein Bekannter)
    if w in NAMED or "N" in p and not ("e" in e and "d" in e) or "a" in kinds(d, low):
        return None
    r = set(e.get("r", []))
    if not r and not p:
        heads = {last for _, _, last in split(d, w)}
        r = {x for h in heads for x in (d.get(h) or {}).get("r", [])}
    if r and "v" in kinds(d, low) and low.endswith("n"):  # das Essen, beim Kochen
        r |= {"nsn", "asn", "dsn"}
    return r or None


def certain(d, noun, det):
    """Whether the dictionary is enough to exclude the noun: both editions have it; for a compound known by its last
    part, and for a noun that is a name too (an der Elbe), only when the gender is another. A form that is also a family
    name («die Richters») is not enough."""
    e = d.get(noun)
    if (not e or "N" in kinds(d, noun)) and {x[1:] for x in noun_readings(d, noun)} & {x[1:] for x in det}:
        return False
    if not e:
        return True
    if "e" in e or "d" in e:
        return "e" in e and "d" in e
    return "S" not in kinds(d, noun) + (kinds(d, noun[:-1]) if noun.endswith("s") else "")


def weak(r, ein):
    """The adjective's ending after der or ein for one reading."""
    if ein and r in ("nsm", "nsn", "asn"):
        return "er" if r == "nsm" else "es"
    return "e" if r in ("nsm", "nsf", "nsn", "asf", "asn") else "en"


def agreement(d, text):
    """(certain, words, why) for every determiner whose noun cannot go with it."""
    t = [(m[0], m.start(), m.end()) for m in TOKEN.finditer(text)]
    word = lambda k: t[k][0] if 0 <= k < len(t) else ""
    for i, (det, start, _) in enumerate(t):
        low = det.lower()
        if low not in DET:
            continue
        k, adjectives = i + 1, []
        while word(k).islower() and (word(k) in ADVERBS or set(kinds(d, word(k))) & set("aA")) and "o" not in kinds(d, word(k)) \
                or word(k) in ADVERBS:
            adjectives.append(word(k))
            k += 1
        noun, prev, after = word(k), word(i - 1), word(k + 1)
        if not noun or any(text[t[j][2]:t[j + 1][1]] != " " for j in range(i, k)):
            continue
        if noun.islower() and noun != "sie" and set(kinds(d, noun)) == {"v"}:  # «mein haus»: haus is a form of hausen too
            fit = "n" in kinds(d, noun.capitalize()) and DET[low] & (noun_readings(d, noun.capitalize()) or set())
            # not «Das lachen alle», «Am besten sitzen wir»
            if fit and low not in PRONOUNS and not (low in MERGED and adjectives):
                yield low in ATTRIBUTIVE, " ".join(t[j][0] for j in range(i, k + 1)), f"a noun has a capital: {noun.capitalize()}"
            continue
        if not noun[0].isupper() or noun.endswith("-"):
            continue
        r = noun_readings(d, noun)
        # «das Berliner Schloss», «das Hotel Adlon»: the first word is not the noun
        if not r or after[:1].isupper() and noun.endswith("er") or low in EIN and noun == "Uhr" or noun.lower() in FORMAL:
            continue
        prep = PREPOSITIONS.get(prev.lower()) if prev and (prev.islower() or i == 1) and low not in MERGED else None
        if prev == "für" and low in EIN and re.search(r"\bwas\b", text[:start], re.I):
            prep = None  # «Was für ein Tag!»
        relative = word(i - 2) == "," if prep else prev == ","
        sure = low not in PRONOUNS or prep and not relative or not prep and (
            prev == "" or prev in ".!?:;…«»„“(|=→+–-*" or relative and not after[:1].isalnum())
        if low in PRONOUNS and any("v" in kinds(d, a) for a in adjectives):  # «Das lassen Kinder», but «das weiße Haus»
            sure = False
        sure = sure and certain(d, noun, DET[low])
        fit = DET[low] & r
        if prep and not (relative and low in PRONOUNS):
            fit = {x for x in fit if x[0] in prep}
        said = " ".join([prev] * bool(prep) + [det, *adjectives, noun])
        if not fit:
            case = f"{prev} takes the {' or '.join(k for k, v in CASES.items() if v in prep)}; " if prep else ""
            yield bool(sure), said, case + "; ".join(sorted(describe(d, noun)))
            continue
        # The ending of the adjectives, unless the word also stands without one (teuer, müde)
        ends = {weak(x, low in EIN) for x in fit}
        for a in adjectives:
            m = re.search(r"(?:e[nrsm]?)$", a)
            if m and "a" in kinds(d, a) and "A" not in kinds(d, a) and m[0] not in ends:
                yield bool(sure), said, f"the adjective ends in -{' or -'.join(sorted(ends))}"


def describe(d, noun):
    e = d.get(noun) or {}
    if not e:
        return {x for *_, last in split(d, noun) for x in describe(d, last)}
    articles = [{"m": "der", "f": "die", "n": "das", "p": "die (plural only)"}[g] for g in dict.fromkeys(e.get("e", []) + e.get("d", []))]
    if articles:
        return {f"{'/'.join(articles)} {noun}"}
    names = {v: k for k, v in CASES.items()}
    said = {n: "/".join(sorted({names[c] for c, m, _ in e.get("r", []) if m == n})) for n in "sp"}
    return {f"{noun} is " + " or ".join(f"{word} {said[n]}" for n, word in (("s", "singular"), ("p", "plural")) if said[n])}


# ---------------------------------------------------------------- what a note states
UMLAUT = str.maketrans("aouAOU", "äöüÄÖÜ")
STATED = re.compile(rf"\b(der|die|das) ([A-ZÄÖÜ][\w-]+)(?:, | \| )(¨?-¨?[a-zß]*|die [A-ZÄÖÜ][\w-]+)(?![\w-])")
GENDER = re.compile(rf"«(?:(?:der|die|das|ein|eine) )?([A-ZÄÖÜ]\w+)» è (?:un )?(?:nome )?(maschile|femminile|neutro)\b")
PARTS = re.compile(rf"\b({W}n)(?:, | \| )(?:({W}(?: {W})?)(?:, | \| ))?(?:({W}(?: {W})?)(?:, | \| ))?(?:(hat/ist|ist/hat|hat|ist) )?({W})\b")
SHOWN_WRONG = re.compile(r"(?:\b(?:non|mai|no|né|errore|sbagliat[oaie]|invece di|anziché)\b|[*✗])[^«»|.;]{0,25}$", re.I)


def shown_wrong(before):
    """Whether what follows is quoted as wrong: «die Tür», non «das Tür»."""
    return bool(SHOWN_WRONG.search(before.rstrip("«(")))


def umlaut(w):
    """The last a, o, u of the word with its umlaut (Haus, Häus-)."""
    return re.sub(r"(a(?=u)|[aouAOU])(?=u?[^aouAOU]*$)", lambda m: m[0].translate(UMLAUT), w, count=1)


def stated(d, line):
    """(certain, words, why) for the genders, plurals and verb forms a note gives."""
    for m in STATED.finditer(line):
        art, noun, plural = m.groups()
        e = d.get(noun)
        if not e or shown_wrong(line[:m.start()]) or not e.get("e", e.get("d")) or "a" in kinds(d, noun[0].lower() + noun[1:]):
            continue
        form = plural[4:] if plural.startswith("die ") else (umlaut(noun) if "¨" in plural else noun) + plural.strip("¨-")
        fold = lambda w: w[:3].lower().replace("ä", "a").replace("ö", "o").replace("ü", "u")
        if fold(form) != fold(noun) or plural.startswith("die ") and "f" in (d.get(form) or {}).get("e", []):
            continue  # a list of nouns, or the feminine: der Lehrer, die Lehrerin
        genders, plurals = (e.get("e"), e.get("d")), (e.get("E"), e.get("D"))
        g = {"der": "m", "die": "f", "das": "n"}[art]
        yield from verdict(g, genders, m[0], lambda: "; ".join(describe(d, noun)))
        if any(plurals):
            yield from verdict(form, plurals, m[0], lambda: "plural " + "/".join(dict.fromkeys((e.get("E") or []) + (e.get("D") or []))))
    for m in GENDER.finditer(line):
        e = d.get(m[1])
        if e and "p" not in e.get("e", []) and (e.get("e") or e.get("d")):
            yield from verdict(m[2][0], (e.get("e"), e.get("d")), m[0], lambda: "; ".join(describe(d, m[1])))
    line = line.replace(" sich", "")  # sich freuen, freute sich, hat sich gefreut
    for m in PARTS.finditer(line):
        inf, one, two, aux, part = m.groups()
        e = d.get(inf) or {}
        parts = e.get("part")
        middle = [x for x in (one, two) if x and x.split()[0] not in ("ich", "du", "er", "sie", "es")]
        # a list of forms, not a list of verbs: it has the auxiliary or a right form
        if not parts or not (aux or part in parts and middle) or shown_wrong(line[:m.start()]):
            continue
        right = f"{inf}, {'/'.join(e.get('past', []))}, {'/'.join({'haben': 'hat', 'sein': 'ist'}[a] for a in e['aux'])} {'/'.join(parts)}"
        if part not in parts:
            if middle and middle[-1] in e.get("past", []):
                yield True, m[0], right
            continue
        if any(x not in e.get("past", []) + e.get("pres", []) for x in middle) and all(set(kinds(d, x.split()[0])) & set("v") or not kinds(d, x) for x in middle):
            yield True, m[0], right
        elif aux and any({"hat": "haben", "ist": "sein"}[a] not in e["aux"] for a in aux.split("/")):
            yield True, m[0], right


def verdict(value, sources, said, right):
    """Wrong for certain when no edition has the value, doubtful when only one of the two that know the noun has it."""
    has = [value in s for s in sources if s]
    if not all(has):
        yield not any(has), said, right()


HABEN = set("habe hast hat haben habt hatte hattest hatten hattet hätte hättest hätten hättet".split())


def auxiliary(d, text):
    """«Ich habe gegangen»: haben with the participle of a verb that takes only sein, alone in its clause."""
    for clause in re.split(r"[,.;:!?…«»()–]| (?:und|oder|aber|denn|sondern) ", text):
        w = re.findall(W, clause)
        if len(w) < 2 or not HABEN & {x.lower() for x in w[:-1]}:
            continue
        infinitives = (d.get(w[-1]) or {}).get("of", [])
        aux = {a for v in infinitives for a in (d.get(v) or {}).get("aux", ["haben"])}
        if aux == {"sein"} and set(kinds(d, w[-1])) <= set("vAa"):
            yield True, clause.strip(), f"{'/'.join(infinitives)} takes sein"


# ---------------------------------------------------------------- the words of a sentence
REFORMED = [(re.compile(r"\bauf (deutsch|englisch|italienisch|französisch|spanisch)\b"), "with a capital: auf {}"),
            (re.compile(r"\b(?:heute|gestern|vorgestern) (morgen)\b"), "with a capital: {}")]


def spelling(d, text):
    """(certain, word, why) for the words of a German sentence."""
    t = TOKEN.findall(text)
    foreign = sum(w[0].isalpha() and not known(d, w) for w in t) > 1  # a line of dialect, a quotation of another language
    for k, w in enumerate(t):
        if not w[0].isalpha() or len(w) < 2 or w.endswith("-") or w.isupper():
            continue
        prev, after = t[k - 1] if k else "", t[k + 1] if k + 1 < len(t) else ""
        w = re.sub("['’]s?$", "", re.sub("['’]s$", "", w))
        if "'" in w or "’" in w or after in ("'", "’") or prev in ("'", "’", "-"):
            continue
        if after == "." and kinds(d, w + "."):
            continue
        right = right_spelling(d, w)
        if right:
            yield True, w, f"spelt {right}"
        elif w.islower() and not known(d, w) and "n" in kinds(d, w.capitalize()):
            sure = not foreign and (prev.lower() in {**DET, **PREPOSITIONS} or prev in MARKERS or "a" in kinds(d, prev))
            yield sure, w, f"a noun has a capital: {w.capitalize()}"
        elif not known(d, w):
            yield False, w, "not in the dictionary"
        elif w[0].isupper() and not kinds(d, w) and w.lower() in MARKERS and w.lower() not in FORMAL and prev.islower() and after.islower():
            yield prev not in DET, w, f"no capital: {w.lower()}"
    for pattern, why in REFORMED:
        for m in pattern.finditer(text):
            yield True, m[0], why.format(m[1].capitalize())


MARKERS = set("der die das den dem des ein eine einen einem einer ich du er sie es wir ihr ist sind war und oder nicht kein keine "
              "mit für auf zum zur im am habe hat haben wird werden sich mich dich mir dir".split())


def is_german(d, quote):
    """A quotation of two words or more, German for certain: one of its words is only German, the others exist."""
    w = re.findall(W, quote)
    return len(w) > 1 and any(x.lower() in MARKERS for x in w) and sum(bool(kinds(d, x) or kinds(d, x.lower())) for x in w) >= len(w) - 1


def pieces(text):
    """(line number, is it a German sentence, text) of what a learner reads."""
    part = None
    for n, line in enumerate(text.split("\n"), 1):
        head = re.match(r"([a-z][\w.]*):", line)
        part = head[1] if head else part
        if line.startswith("- ") and part in ("dialogue", "ex1", "ex2", "tasks"):
            yield n, True, re.sub(r"[\[\]*]", "", line[2:])
        elif m := re.match(r"(?:title|numeral): (.*)", line):
            yield n, True, m[1]
        elif not re.match(r"\s*(?:pron|numeral\.pron|voices|name|course|stage|bases|refs|kind|#)", line):
            yield n, False, line.replace("*", "")


def findings(d, text):
    """(line number, certain, words, why)"""
    for n, sentence, s in pieces(text):
        if sentence:
            for check in (spelling, agreement, auxiliary):
                yield from ((n, *x) for x in check(d, s))
            continue
        yield from ((n, *x) for x in stated(d, s))
        for m in re.finditer("«([^«»]+)»", s):
            if is_german(d, m[1]) and not shown_wrong(s[:m.start()]):
                for check in (spelling, agreement, auxiliary):
                    yield from ((n, *x) for x in check(d, m[1]))


def say(d, w):
    e = d.get(w)
    if not e:
        return f"{w}: not in the dictionary" + "".join(f"; {a} + {b}: {', '.join(describe(d, b))}" for a, _, b in split(d, w))
    out = []
    if right_spelling(d, w):
        out.append(f"now spelt {right_spelling(d, w)}")
    if e.get("e") or e.get("d"):
        plurals = "/".join(dict.fromkeys(e.get("E", []) + e.get("D", [])))
        out.append(", ".join(describe(d, w)) + (f", die {plurals}" if plurals else ", no plural"))
    elif e.get("r"):
        out.append("noun form: " + " ".join(sorted(e["r"])))
    if e.get("part"):
        out.append(f"{w}, {'/'.join(e.get('past', []))}, {'/'.join({'haben': 'hat', 'sein': 'ist'}[a] for a in e.get('aux', []))} {'/'.join(e['part'])}")
    if e.get("of"):
        out.append("participle of " + "/".join(e["of"]))
    out.append(" ".join(f"[{i}]" for i in e.get("i", e.get("j", []))))
    return f"{w}: " + "; ".join(x for x in out if x)


def test():
    n = lambda g, sg, pl, **k: {"p": ["n"], "e": [g], "d": [g], "r": sg.split(), **({"E": [pl], "D": [pl]} if pl else {}), **k}
    d = {
        "Tür": n("f", "nsf gsf dsf asf", "Türen"), "Türen": {"p": ["n"], "r": "np- gp- dp- ap-".split()},
        "Tisch": n("m", "nsm dsm asm", "Tische"), "Kind": n("n", "nsn dsn asn", "Kinder"),
        "Kinder": {"p": ["n"], "r": "np- gp- ap-".split()}, "Haus": n("n", "nsn dsn asn", "Häuser"),
        "Spaß": n("m", "nsm dsm asm", "Späße"), "Geld": n("n", "nsn dsn asn", "Gelder"), "Berliner": n("m", "nsm np-", "Berliner"),
        "Schloss": n("n", "nsn dsn asn", "Schlösser"), "Essen": n("n", "nsn dsn asn", "Essen"), "Zeit": n("f", "nsf gsf dsf asf", "Zeiten"),
        "Lehrer": n("m", "nsm dsm asm np- gp- ap-", "Lehrer"), "Lehrerin": n("f", "nsf", "Lehrerinnen"), "Baum": n("m", "nsm", "Bäume"),
        "Meter": {**n("m", "nsm nsn", "Meter"), "d": ["m", "n"]}, "Kaffee": n("m", "nsm dsm asm", "Kaffees"), "Abend": n("m", "nsm asm", "Abende"),
        "Tasse": n("f", "nsf gsf dsf asf", "Tassen"), "Fluss": n("m", "nsm", "Flüsse"), "Fluß": {"x": ["Fluss"]}, "abend": {"X": ["Abend"]}, "läßt": {"X": ["lässt"], "p": ["v"]},
        "große": {"p": ["a"], "i": ["ˈɡʁoːsə"]}, "grosse": {"p": ["a"]},
        "essen": {"p": ["v"]}, "haus": {"p": ["v"]}, "heißt": {"p": ["v"], "i": ["haɪ̯st"]}, "für": {"p": ["o"]}, "macht": {"p": ["v"]},
        "alte": {"p": ["a"]}, "alten": {"p": ["a"]}, "altes": {"p": ["a"]}, "alter": {"p": ["a"]}, "Masse": n("f", "nsf", "Massen"), "Maße": {"p": ["n"], "r": ["np-"]},
        "gehen": {"p": ["v"], "aux": ["sein"], "past": ["ging"], "pres": ["geht"], "part": ["gegangen"]},
        "ging": {"p": ["v"]}, "geht": {"p": ["v"]}, "gegangen": {"p": ["v", "A"], "of": ["gehen"]},
        "machen": {"p": ["v"], "aux": ["haben"], "past": ["machte"], "part": ["gemacht"]}, "machte": {"p": ["v"]},
        "gemacht": {"p": ["v"], "of": ["machen"]}, "kommen": {"p": ["v"], "aux": ["sein"], "part": ["gekommen"]},
        "ankommen": {"p": ["v"], "aux": ["sein"], "past": ["kam an"], "part": ["angekommen"]},
        **{w: {"p": ["o"]} for w in "und ich der die das ein nicht ist habe wir auf deutsch aber mit zum im".split()},
    }
    bad = lambda f, s: [f"{w}: {why}" if not sure else w for sure, w, why in f(d, s) if sure]
    # agreement: what no reading allows, and only where the word is certainly an article
    for s in ("Das Tür ist offen.", "Wo ist mein Tasse?", "Die Tisch, die Tür", "mit den Kinder", "mit das Kind", "auf der Tisch",
              "im Tür", "Das alten Haus", "ein altes Tisch", "ein alte Haus", "zum essen", "mein haus", "eine Kaffeetasse und ein Kaffeetasse", "die Tür, das Tisch, und"):
        assert len(bad(agreement, s)) == 1, (s, bad(agreement, s))
    for s in ("Die Tür ist offen.", "Macht das Spaß?", "Hat der Geld?", "der Mann, der Geld hat", "der Mann, mit dem Zeit", "das Berliner Schloss", "Was für ein Kaffee!", "um ein Uhr", "Das lassen Sie",
              "in der Tür", "in die Tür", "den Kindern", "Das alte Haus", "ein altes Haus", "Das Essen ist gut.", "mit dem Kind", "ein Meter", "der Kinder"):
        assert not bad(agreement, s), (s, bad(agreement, s))
    assert [x[0] for x in agreement(d, "Macht das Spaß?")] == [False]  # listed by --unknown
    # genders, plurals and verb forms in the notes
    for s in ("die Tür, -en", "das Haus, ¨-er", "der Baum, ¨-e", "der Lehrer, -", "das Haus, die Häuser", "| die Tür | die Türen |", "der Lehrer, die Lehrerin",
              "der Tisch, die Tür", "«Tür» è femminile", "gehen, ging, ist gegangen", "| gehen | ging | ist gegangen |", "gehen, geht, ging, ist gegangen",
              "machen, machte, gemacht", "ankommen, kam an, ist angekommen", "gehen, kommen, machen", "non «das Tür, -en»", "gehen, ist gegangen"):
        assert not list(stated(d, s)), (s, list(stated(d, s)))
    for s in ("das Tür, -en", "die Tür, -e", "das Haus, -er", "der Baum, die Baume", "«Tür» è neutro", "gehen, ging, hat gegangen", "gehen, gehte, ist gegangen",
              "machen, machte, ist gemacht", "gehen, ging, ist gegeht", "| gehen | ging | hat gegangen |"):
        assert [x[0] for x in stated(d, s)] == [True], (s, list(stated(d, s)))
    assert [x[0] for x in stated(d, "das Meter, -")] == [False]  # one edition only
    assert bad(auxiliary, "Ich habe nach Hause gegangen.") and not bad(auxiliary, "Ich habe das gemacht und ist gegangen.")
    # spelling
    for s, w in (("Der Fluß", "Fluß"), ("Heute abend", "abend"), ("ich heisst", "heisst"), ("ich läßt", "läßt"), ("die grosse", "grosse"), ("fuer", "fuer"), ("die tür", "tür"), ("auf deutsch", "auf deutsch"),
                 ("ich Und ich", "Und"), ("die Strasse", "Strasse")):
        assert bad(spelling, s) == [w], (s, bad(spelling, s))
    for s in ("Die Masse und die Maße", "Und ich", "die Kaffeetasse", "Wir machen’s nicht", "die Tür-", "hundertzwölf", "non vanitas", "Zeit abendlos tür xyz"):
        assert not bad(spelling, s), (s, bad(spelling, s))
    assert [x[:2] for x in spelling(d, "ein Quatschwort")] == [(False, "Quatschwort")]
    assert [umlaut(w) for w in ("Haus", "Bahnhof", "Mutter", "Vater", "Baum", "Apfel")] == ["Häus", "Bahnhöf", "Mütter", "Väter", "Bäum", "Äpfel"]
    text = "title: Das Tür\n- Das Tür\ndialogue:\n- Das [Tür] ist\n  it: Das Tür\n  pron.it: das tür\nnotes.it:\n1. «das Tür ist», non «das Tür ist»"
    assert [f[0] for f in findings(d, text)] == [1, 4, 8], list(findings(d, text))
    if DATA.exists():
        real = Dictionary()
        for line in ("die Tür, -en", "das Mädchen, -", "der Bahnhof, ¨-e", "das Buch, ¨-er", "fahren, fährt, fuhr, ist gefahren", "bleiben, blieb, ist geblieben",
                     "aufstehen, stand auf, ist aufgestanden", "der See, -n", "die See", "das Restaurant, -s", "der Student, -en", "das Museum, die Museen", "sich freuen, freute sich, hat sich gefreut"):
            assert not list(stated(real, line)), (line, list(stated(real, line)))
        for line in ("der Tür, -en", "das Fenster, -s", "der Mädchen, -", "das Buch, -e", "bleiben, blieb, hat geblieben", "die Bahnhof, ¨-e", "sich freuen, freute sich, ist gefreut"):
            assert any(x[0] for x in stated(real, line)), line
        for s in ("Ich heiße Jonas und komme aus Italien.", "Wir haben heute Abend keine Zeit, aber morgen früh geht’s.", "Die Kaffeetasse steht auf dem Küchentisch."):
            assert not [x for c in (spelling, agreement, auxiliary) for x in c(real, s)], (s, [x for c in (spelling, agreement, auxiliary) for x in c(real, s)])
    else:
        print("the dictionary is not built: only the rules were tested")
    print("ok")


def main(args):
    if args[:1] == ["--build"]:
        return build(*args[1:3])
    if args[:1] == ["--test"]:
        return test()
    d = Dictionary()
    if args[:1] == ["--say"]:
        return print("\n".join(say(d, w) for w in args[1:]))
    unsure = args[:1] == ["--unknown"]
    bad, words, first = 0, Counter(), {}
    for f in args[unsure:]:
        for n, sure, said, why in findings(d, Path(f).read_text(encoding="utf-8")):
            if sure and not unsure:
                bad += 1
                print(f"{f}:{n}: {said} -> {why}")
            elif unsure and not sure:
                words[said, why] += 1
                first.setdefault((said, why), f"{f}:{n}")
    for (said, why), k in sorted(words.items(), key=lambda x: (x[0][1] != "not in the dictionary", x[0])):
        print(f"{said}\t{k}\t{first[said, why]}" + ("" if why == "not in the dictionary" else f"\t{why}"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
