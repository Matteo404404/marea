"""Figured pronunciation of French (standard Parisian) for Spanish, Italian or English readers.

usage: python3 -I figure_fr.py [--base it|en] <lesson file>... [--write]
       python3 -I figure_fr.py [--base it|en] --say "<French sentence>"
       python3 -I figure_fr.py --test

Fills the missing `pron.es:` lines (with --base it, `pron.it:`; --base en, `pron.en:`) of
Foundation lessons, following content/fr/pronunciation.md and its section
for those readers: in lessons 1–28 the whole line (and the
numeral, in every lesson), from lesson 29 only the words new in that lesson,
the rest left out ("…"), as the Assimil books do. Existing lines are kept,
so a hand correction survives; a line whose `es:` (`it:`) is the line
itself gets no figure. Without --write it prints what it would add.

With --base en, a lesson already figured for Spanish readers gets each
`pron.es:` line converted to the English signs (es_to_en): the same words,
hand corrections included; only a lesson with no `pron.es:` is figured anew.

The sounds come from espeak-ng (its French voice), the copy bundled with the
app's voices in ~/.local/share/marea/voices/piper. Each word is read on its
own; liaison, the long vowels and the final (ë) are added here by the rules
of the key. FIX holds the words espeak gets wrong.
"""
import re
import shutil
import stat
import subprocess
import sys
import unicodedata
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import progression  # noqa: E402

FULL = 28  # full_figured() in src/format.rs
BASE = "es"  # --base it: the Italian spelling (sc, gn, gh, ss); --base en: the English one (see letters())

# the app's data folder, by its name since the rename to Marea or the old one
PIPER = next((d for d in (Path.home() / ".local/share/marea/voices/piper", Path.home() / ".local/share/lingua-onde/voices/piper") if d.exists()), Path.home() / ".local/share/marea/voices/piper")
CACHE = Path.home() / ".cache/lingua-onde-espeak/espeak-ng"

# espeak-ng's French voice gets these wrong. Values are IPA, lowercase keys.
FIX = {
    "brassens": "bʁasɛ̃s",
    "fils": "fis",
    "jeune": "ʒœn", "jeunes": "ʒœn",
    "oignon": "ɔɲɔ̃", "oignons": "ɔɲɔ̃",
    "centième": "sɑ̃tjɛm",
    "est": "ɛ",
    "monsieur": "məsjø",
    "messieurs": "mesjø",
    "août": "ut",
    "œufs": "ø",
    "second": "səɡɔ̃", "seconde": "səɡɔ̃d",
    "femme": "fam", "femmes": "fam",
    "y": "i",  # alone espeak names the letter
    "week-end": "wikɛnd",
    "votre": "vɔtʁ", "notre": "nɔtʁ",
    "champs-élysées": "ʃɑ̃zelize",
    "bienvenüe": "bjɛ̃vəny",
    "richelieu": "ʁiʃəljø",
    "vis": "vis",  # la vis; the verb (je vis) is vi: see CHECK
    "as": "a",  # tu as; the ace (l'as) is as: see CHECK
    "huitième": "ɥitjɛm",
    "neuvième": "nœvjɛm",
    "parking": "paʁkiŋ",
    "dos": "do",
    "pull": "pyl", "pulls": "pyl",
    "rouen": "ʁwɑ̃",
    "presque": "pʁɛsk",
    "camping": "kɑ̃piŋ",
    "maths": "mat",
    "quelques": "kɛlk",
    "xviie": "disɛtjɛm",
    "ouvriers": "uvʁije",
    "d'ouvriers": "duvʁije",
    "thau": "to",
    "orage": "ɔʁaʒ",
    "misanthrope": "mizɑ̃tʁɔp",
    "vécut": "vekyt",
    "xiv": "katɔʁz",
    "rfi": "ɛʁɛfi",
    "tv5monde": "tevesɛ̃kmɔ̃d",
}

# Words said two ways by meaning: the tool prints them under "check" so the
# writer can correct that line by hand (plus: ply in ne ... plus, plys alone
# for "more"; tous: tus as a pronoun, tu before a noun; vis: vis the screw,
# vi the verb; fils: fis the son, fil the threads).
CHECK = {"plus", "tous", "vis", "fils", "est", "os", "as"}

# Words that carry their silent final consonant over to a next word that
# starts with a vowel (liaison), and the sound it takes there. Only the
# liaisons every speaker makes: determiners, subject and object pronouns,
# est, short prepositions and adverbs, adjectives before a noun.
LIAISON = {
    **dict.fromkeys(
        "les des ces mes tes ses nos vos leurs aux quels quelles plusieurs certains certaines "
        "quelques deux trois six dix nous vous ils elles chez dans sans sous très plus pas "
        "petits grands gros mauvais vieux beaux bons premiers".split(), "z"),
    **dict.fromkeys("est c'est quand tout petit grand vingt cent".split(), "t"),
    "quatre-vingts": "z",
    **dict.fromkeys("un aucun mon ton son on en rien bien".split(), "n"),
    **dict.fromkeys("bon certain ancien plein moyen".split(), "N"),  # the vowel loses its nasal: bon ami
    **dict.fromkeys("premier dernier léger".split(), "r"),
}
# Words whose h (or first sound) stops a liaison: les héros, les huit.
NO_LIAISON = {
    "haut", "haute", "hauts", "hautes", "huit", "huitième", "onze", "onzième", "héros", "hasard",
    "honte", "hibou", "hall", "haricot", "haricots", "hache", "haine", "hâte", "hausse", "hockey",
    "oui", "hollande", "hongrie", "homard", "hors", "hamburger",
}

VOWELS = [  # IPA (NFD), key spelling; nasal vowels first
    ("ɑ̃", "aⁿ"), ("ɛ̃", "èⁿ"), ("ɔ̃", "oⁿ"), ("œ̃", "œⁿ"),
    ("a", "a"), ("ɑ", "a"), ("e", "e"), ("ɛ", "è"), ("ə", "ë"), ("i", "i"), ("o", "o"),
    ("ɔ", "O"), ("u", "u"), ("y", "ü"), ("ø", "ø"), ("œ", "œ"),
]
VOWELS = [(unicodedata.normalize("NFD", v), k) for v, k in VOWELS]
GLIDES = {"j": "y", "w": "u", "ɥ": "ü"}
CONS = {
    "p": "p", "b": "b", "t": "t", "d": "d", "k": "k", "g": "g", "f": "f", "v": "v", "s": "s",
    "z": "z", "ʃ": "sh", "ʒ": "ž", "m": "m", "n": "n", "ɲ": "ñ", "ŋ": "ng", "l": "l", "ʁ": "r",
}
FRONT = ("e", "è", "ë", "i")  # g before them is written gu, as in Spanish guiso (Italian gh, as in ghiro)
OBSTRUENTS = set("pbtdkgfv")
LIQUIDS = set("ʁl")
LONG_CODA = set("ʁzʒv")


def espeak():
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(PIPER / "espeak-ng", CACHE)
        CACHE.chmod(CACHE.stat().st_mode | stat.S_IXUSR)
    return str(CACHE)


@lru_cache(maxsize=None)
def ipa(word):
    w = word.lower().replace("’", "'")
    if w in FIX:
        s = FIX[w]
    else:
        r = subprocess.run(
            [espeak(), f"--path={PIPER}", "-v", "fr", "-q", "--ipa"],
            input=w, capture_output=True, text=True, env={"LD_LIBRARY_PATH": str(PIPER)},
        )
        s = "".join(r.stdout.split())
    s = unicodedata.normalize("NFD", s)
    s = s.replace("ɡ", "g").replace(chr(0x200D), "")
    s = re.sub(r"\([a-z]+\)", "", s)  # espeak's language switches: (en)wikɛnd(fr)
    s = re.sub("[ˈˌː-]", "", s)
    # the t of vingt is silent in quatre-vingt-un ... quatre-vingt-dix-neuf(ième)
    if w.startswith("quatre-vingt-"):
        s = s.replace("vɛ\u0303t", "vɛ\u0303", 1)
    # espeak writes the gn of gagner, espagnol as nj
    if "gn" in w:
        s = s.replace("nj", "ɲ")
    # the u of suis, huit, lui glides into the i: one syllable
    s = re.sub(r"(?<![aeiouyøœɛɔɑə])y(?=i)", "ɥ", s)
    # eu before a final v, l, r, n is open (neuve, seul, peur, jeune), but not
    # in eû (jeûne)
    if "û" not in w:
        s = re.sub(r"ø(?=(?:[vlʁn]|vʁ)$)", "œ", s)
    # o before a final z is closed in Paris: rose, chose
    s = re.sub(r"ɔ(?=z$)", "o", s)
    return s


def tokens(s):
    """IPA -> [(kind, ipa)], kind 'v' vowel, 'g' glide, 'c' consonant."""
    out, i = [], 0
    while i < len(s):
        hit = next((v for v, _ in VOWELS if s.startswith(v, i)), None)
        if hit:
            out.append(("v", hit))
            i += len(hit)
        elif s[i] in GLIDES:
            out.append(("g", s[i]))
            i += 1
        elif s[i] in CONS:
            out.append(("c", s[i]))
            i += 1
        else:
            raise ValueError(f"unknown sound {s[i]!r} in {s!r}")
    return out


VKEY = dict(VOWELS)
# English readers (--base en): the vowels an English reader would misread are
# spelt as in English (café ka*fay*, lait leh, si see, beau boh, vous voo).
EN_VOWELS = {"e": "ay", "è": "eh", "i": "ee", "o": "oh", "u": "oo", "èⁿ": "ehⁿ"}


def letters(toks):
    """Each token's spelling by the key."""
    out = []
    for n, (kind, p) in enumerate(toks):
        nxt = next((toks[m] for m in range(n + 1, len(toks))), None)
        front = nxt and nxt[0] == "v" and VKEY[nxt[1]].startswith(FRONT)
        if kind == "v":
            out.append(EN_VOWELS.get(VKEY[p], VKEY[p]) if BASE == "en" else VKEY[p])
        elif kind == "g" and BASE == "en":
            # y before a vowel (yes); after a vowel with none following, ï closes
            # it (travail tra*vaï*), so that "ay" is never read as in "say"
            after_vowel = n and toks[n - 1][0] == "v" and not (nxt and nxt[0] == "v")
            before_vowel = bool(nxt) and nxt[0] == "v"
            out.append({"w": "w" if before_vowel else "oo", "ɥ": "ü"}.get(p) or ("ï" if after_vowel else "y"))
        elif kind == "g":
            out.append(GLIDES[p])
        elif BASE == "en" and p == "g":
            out.append("g")  # always hard, as in go: soft g is ž
        elif BASE == "en" and p == "s" and n and toks[n - 1][0] in "vg" and not (nxt and nxt[0] == "c"):
            out.append("ss")  # after a vowel one s would be read as in rose, as in poison
        elif p == "g" and (front or nxt == ("g", "j")):
            out.append("gh" if BASE == "it" else "gu")
        elif BASE == "it" and p == "g" and nxt == ("c", "l") and n + 2 < len(toks) and VKEY.get(toks[n + 2][1], "").startswith("i"):
            out.append("gh")  # église -> e*ghli‣z*: an Italian reads gli as in figli
        elif BASE == "it" and p == "ʃ":
            # as Italian sc: scena, sciarpa, and sc' where no vowel follows (dusc')
            out.append("sc" if front else "sc'" if not nxt or nxt[0] == "c" else "sci")
        elif BASE == "it" and p == "ɲ":
            out.append("gn")
        elif BASE == "it" and p == "s" and n and toks[n - 1][0] != "c" and "ⁿ" not in VKEY.get(toks[n - 1][1], "") and nxt and nxt[0] != "c":
            out.append("ss")  # one s between vowels would be read as in rosa
        else:
            out.append(CONS[p])
    return out


ES_VOWEL = set("aeèëioOuüøœ")


def es_to_en(fig):
    """A figure in the Spanish signs -> the same figure in the English ones, so
    pron.en shows the words pron.es shows, its hand corrections included."""
    out, i, n = [], 0, len(fig)

    def near(k, step):  # the next letter that is not a stress or length sign
        while 0 <= k < n and fig[k] in "*‣":
            k += step
        return fig[k] if 0 <= k < n else ""

    while i < n:
        c, nx = fig[i], fig[i + 1] if i + 1 < n else ""
        if fig.startswith("sh", i):
            out.append("sh"); i += 2; continue
        if c == "g" and nx == "u" and fig[i + 2: i + 3] in ("e", "è", "ë", "i", "y"):
            out.append("g"); i += 2; continue
        if nx == "ⁿ":
            out.append({"è": "ehⁿ"}.get(c, c + "ⁿ")); i += 2; continue
        prev, after = near(i - 1, -1), near(i + 1, 1)
        if c == "u":
            out.append("w" if nx in ES_VOWEL else "oo")
        elif c == "y":
            out.append("ï" if prev and prev in ES_VOWEL | {"ⁿ"} and after not in ES_VOWEL else "y")
        elif c == "s" and prev and prev in ES_VOWEL | {"ⁿ", "y"} and (after in ES_VOWEL or after == "y" or not after.isalpha()):
            out.append("ss")
        else:
            out.append(EN_VOWELS.get(c, c))
        i += 1
    return "".join(out)


def onset(cons):
    """How many of the sounds between two vowels open the second syllable."""
    k = 0
    while k < len(cons) and cons[-1 - k][0] == "g":
        k += 1  # glides go with the vowel: mon-*syø*
    rest = [p for _, p in cons[: len(cons) - k]]
    if len(rest) >= 2 and rest[-2] in OBSTRUENTS and rest[-1] in LIQUIDS:
        return k + 2
    return k + (1 if rest else 0)


def spell(word, next_starts_vowel=False):
    """One written word -> its figured spelling (no liaison)."""
    s = ipa(word)
    toks = tokens(s)
    lets = letters(toks)
    vs = [n for n, t in enumerate(toks) if t[0] == "v"]
    if not vs:
        return "".join(lets)
    # the last full vowel carries the voice (a final ë does not)
    last = next((n for n in reversed(vs) if toks[n][1] != "ə"), vs[-1])
    coda = [p for _, p in toks[last + 1:]]
    # ‣: a long vowel in the last syllable, before a final r, z, ž, v, vr; o and
    # ø before any final consonant; a vowel written with ^ before one.
    oral = VKEY[toks[last][1]] in ("a", "e", "è", "i", "o", "O", "u", "ü", "ø", "œ")
    hat = re.search(r"[âêô][^aeiouyàâéèêëîïôûùü]*(e|es|ent)?$", word.lower())
    if oral and coda and all(p in CONS for p in coda) and (
        coda[0] in LONG_CODA and (len(coda) == 1 or coda == ["v", "ʁ"])
        or VKEY[toks[last][1]] in ("o", "ø") or hat
    ):
        lets[last] += "‣"
    # (ë): a final consonant + r or l is said with a breath of ë (quatre katr(ë))
    tail = ""
    if len(coda) >= 2 and coda[-2] in OBSTRUENTS and coda[-1] in LIQUIDS and not next_starts_vowel:
        tail = "(ë)"
    if len(vs) > 1:
        prev = max((n for n in vs if n < last), default=None)
        if prev is not None:
            first = last - onset(toks[prev + 1:last])
            lets[first] = "*" + lets[first]
            lets[-1] += "*"
    return "".join(lets) + tail


WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|['’-])*|[.,;:?!…]")


def starts_vowel(word):
    """The word begins with a vowel sound (or the y of yeux), so a liaison can land on it."""
    if word.lower() in NO_LIAISON:
        return False
    toks = tokens(ipa(word))
    return bool(toks) and (toks[0][0] == "v" or toks[0] == ("g", "j"))


def figure_items(sentence):
    """[[token, figured, own]]: figured holds the liaison into the next word
    (nous avons -> nuz‿a*voⁿ*), own is the word alone."""
    items = WORD.findall(sentence.replace("’", "'"))
    words = [i for i in items if i[0].isalpha()]
    out = []
    for k, w in enumerate(items):
        if not w[0].isalpha():
            out.append([w, w, w])
            continue
        nxt = items[k + 1] if k + 1 < len(items) and items[k + 1][0].isalpha() else None
        vnext = bool(nxt) and starts_vowel(nxt)
        own = spell(w)
        f = spell(w, vnext)
        link = LIAISON.get(w.lower()) if vnext else None
        if w.lower() == "comment" and nxt and nxt.lower().startswith("allez"):
            link = "t"
        if link == "N":
            f = re.sub(r"(eh|[aèoœ])ⁿ(\*?)$", lambda m: {"o": "O"}.get(m.group(1), m.group(1)) + m.group(2), f) + "n"
        elif link == "n":
            pass  # the nasal stays and its n is heard: un‿ami, on‿a
        elif link == "z" and f.endswith("s"):
            f = f.rstrip("s") + "z"  # six euros: the s of six is heard as z
        elif link:
            f += link
        if link:
            f += "‿"
        if w.lower() == "neuf" and nxt and nxt.lower() in ("heures", "heure", "ans"):
            f = f[:-1] + "v‿"  # neuf heures: the f is heard as v
        if w.lower() == "y" and vnext:
            f = "y" + GLUE  # il y a -> il ya: the y glides into the vowel
        # six, dix, huit lose their final consonant before a consonant
        if w.lower() in ("six", "dix", "huit") and nxt and not vnext:
            f = re.sub(r"(ss|.)$", "", f)
        out.append([w, f, own])
    del words
    return out


GLUE = "\x00"  # an item that joins the next word with no space


def join(items):
    text = ""
    for w, f, _ in items:
        if not w[0].isalpha() or not text or text.endswith(("‿", GLUE)):
            text += f
        else:
            text += " " + f
    return text.replace(GLUE, "")


def figure(sentence):
    """A sentence -> (figured pronunciation, [])."""
    return join(figure_items(sentence)), []


def met_before(path, n):
    """Words of the dialogues of this course's lessons before lesson n (the
    lesson files next to `path`; content/fr holds older samples, not these)."""
    p = Path(path).resolve()
    found = {}
    for f in sorted(p.parent.glob("[0-9][0-9][0-9].txt")):
        found.update(progression.lessons(f.read_text(encoding="utf-8")))
    return progression.words(d for k, v in found.items() if k < n for d in v["dialogue"])


def new_words_only(sentence, met):
    """The figured spelling of the words not met yet, the rest left out."""
    items = [i for i in figure_items(sentence) if i[0][0].isalpha()]
    out, gap = [], False
    for n, (w, f, own) in enumerate(items):
        key = w.lower()
        new = key not in met and not ("-" in key and all(p in met for p in key.split("-") if p))
        met.add(key)
        if not new:
            gap = True
            continue
        if gap or not out and n:
            out.append("…")
        # a liaison into an old word stays on the printed word (nuz‿)
        out.append(f if f.endswith("‿") else own)
        gap = False
    if not out:
        return None
    if gap:
        out.append("…")
    return " ".join(out).replace("‿ ", "‿")


def fill(path, write):
    lines = Path(path).read_text(encoding="utf-8").split("\n")
    out, level, lesson, added, revision, met = [], None, 0, 0, False, set()
    i = 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        m = re.match(r"^== (\d+) (A1|A2|B1|B2|C1|C2)", line)
        if m:
            level, lesson = m.group(2), int(m.group(1))
        early = level in ("A1", "A2", "B1", "B2")
        full = lesson <= FULL
        if m:
            met = met_before(path, lesson) if not full else set()
            revision = False
        # After lesson 28 a revision dialogue has no new word and no pron line.
        if line.strip() == "kind: revision":
            revision = True
        # The numeral is figured in full in every lesson, as in the books' headers.
        if early and line.startswith("numeral: ") and not any(l.startswith(f"numeral.pron.{BASE}:") for l in lines[i + 1: i + 4]):
            while i + 1 < len(lines) and lines[i + 1].startswith("numeral.pron."):
                i += 1  # the other bases' figure stays first
                out.append(lines[i])
            text, _ = figure(line[len("numeral: "):])
            es_num = next((l[len("numeral.pron.es: "):] for l in lines[i - 2: i + 4] if l.startswith("numeral.pron.es: ")), None)
            if BASE == "en" and es_num:
                text = es_to_en(es_num)
            out.append(f"numeral.pron.{BASE}: {text}")
            added += 1
        if early and line.startswith("- ") and in_section(lines, i, "dialogue:") and not (revision and not full):
            j = i + 1
            block = []
            while j < len(lines) and lines[j].startswith("  "):
                block.append(lines[j])
                j += 1
            es_pron = next((b.strip()[len("pron.es: "):] for b in block if b.strip().startswith("pron.es: ")), None)
            if any(b.strip().startswith(f"pron.{BASE}:") for b in block):
                # a line figured on an earlier run still counts as met
                met.update(w.lower() for w in WORD.findall(line[2:]) if w[0].isalpha())
            elif BASE == "en" and es_pron:
                # the English figure shows the words of the Spanish one, its hand corrections too
                met.update(w.lower() for w in WORD.findall(line[2:]) if w[0].isalpha())
                at = next((k for k, b in enumerate(block) if b.strip().startswith("en:")), len(block) - 1)
                block.insert(at + 1, f"  pron.en: {es_to_en(es_pron)}")
                added += 1
            elif any(b.strip() == f"{BASE}: {line[2:]}" for b in block):
                pass  # a line said in Spanish (its translation is the line itself) gets no figure
            elif BASE == "en" and any(l.strip().startswith("pron.es:") for l in lines):
                pass  # the Spanish figures chose this line's words: none here, so none in English
            else:
                text, _ = figure(line[2:])
                if not full:
                    text = new_words_only(line[2:], met)
                if text is None:
                    out.extend(block)
                    i = j
                    continue
                at = next((k for k, b in enumerate(block) if b.strip().startswith(f"{BASE}:")), len(block) - 1)
                block.insert(at + 1, f"  pron.{BASE}: {text}")
                added += 1
            out.extend(block)
            i = j
            continue
        i += 1
    if write:
        Path(path).write_text("\n".join(out), encoding="utf-8")
    print(f"{path}: {added} lines {'added' if write else 'to add'}")
    flagged = sorted({w.lower() for l in out if l.startswith("- ") for w in WORD.findall(l[2:]) if w.lower() in CHECK})
    if flagged:
        print("check (said two ways by meaning; correct the pron line by hand if needed): " + " ".join(flagged))
    if not write:
        print("\n".join(out))


def in_section(lines, i, name):
    for k in range(i, -1, -1):
        l = lines[k]
        if re.match(r"^(dialogue|ex1|ex2|tasks|(sounds|notes|culture|aside)\.[a-z]+):\s*$", l) or l.startswith("== "):
            return l.strip() == name
    return False


# Hand-checked against the key (content/fr/pronunciation.md): every example
# word of the key, then sentences with liaison, e muet, nasals and silent
# final consonants.
CASES = {
    # vowels
    "madame": "ma*dam*", "café": "ka*fe*", "mère": "mè‣r", "fenêtre": "fë*nè‣tr*(ë)",
    "le": "lë", "petit": "pë*ti*", "si": "si", "pomme": "pOm", "rose": "ro‣z", "chaud": "sho",
    "vous": "vu", "rue": "rü", "deux": "dø", "heure": "œ‣r", "peur": "pœ‣r",
    # nasals
    "temps": "taⁿ", "enfant": "aⁿ*faⁿ*", "pain": "pèⁿ", "vin": "vèⁿ", "bon": "boⁿ",
    "un": "œⁿ", "lundi": "lœⁿ*di*", "bien": "byèⁿ", "pardon": "par*doⁿ*",
    # combinations and semivowels
    "quatre-vingt-cinquième": "katrvèⁿsèⁿ*kyèm*", "oui": "ui", "trois": "trua", "voilà": "vua*la*", "suis": "süi", "huit": "üit",
    "fille": "fiy", "travail": "tra*vay*", "monsieur": "më*syø*",
    # consonants
    "chose": "sho‣z", "rouge": "ru‣ž", "bonjour": "boⁿ*žu‣r*", "gentil": "žaⁿ*ti*",
    "montagne": "moⁿ*tañ*", "gagner": "ga*ñe*", "guide": "guid", "garçon": "gar*soⁿ*",
    "maison": "mè*zoⁿ*", "dessert": "dè*sè‣r*", "quatre": "katr(ë)", "table": "tabl(ë)",
    "taxi": "tak*si*", "hôtel": "o*tèl*", "Paris": "pa*ri*", "merci": "mèr*si*",
    "d'accord": "da*kO‣r*", "aujourd'hui": "ožur*düi*",
    # liaison
    "nous avons": "nuz‿a*voⁿ*", "vous êtes": "vuz‿è‣t", "les enfants": "lez‿aⁿ*faⁿ*",
    "un ami": "œⁿ‿a*mi*", "bon ami": "bOn‿a*mi*", "c'est à droite": "sèt‿a druat",
    "les amis": "lez‿a*mi*", "ils ont": "ilz‿oⁿ", "deux heures": "døz‿œ‣r", "les héros": "le e*ro*",
    "et elle": "e èl", "Comment allez-vous ?": "kO*maⁿ*t‿ale*vu*?",
    "six euros": "siz‿ø*ro*", "six livres": "si li‣vr(ë)", "il y a": "il ya", "on y va": "oⁿ‿i va",
    "neuf heures": "nœv‿œ‣r", "vingt ans": "vèⁿt‿aⁿ", "vingt et un": "vèⁿt‿e œⁿ", "août": "ut",
    "week-end": "ui*kènd*", "neuve": "nœ‣v", "il pleuve": "il plœ‣v", "votre": "vOtr(ë)",
    "vôtre": "vo‣tr(ë)", "Champs-Élysées": "shaⁿzeli*ze*",
    # sentences
    "Pardon, monsieur. Où est le métro ?": "par*doⁿ*, më*syø*. u è lë me*tro*?",
    "Je ne sais pas.": "žë në sè pa.",
    "Un café, s'il vous plaît.": "œⁿ ka*fe*, sil vu plè.",
    "Nous sommes à Paris.": "nu sOm a pa*ri*.",
    "Quatre baguettes et un croissant.": "katr(ë) ba*guèt* e œⁿ krua*saⁿ*.",
    "Première leçon": "prë*myè‣r* lë*soⁿ*",
    "Deuxième leçon": "dø*zyèm* lë*soⁿ*",
}


# The same for Italian readers (--base it), by the key's Italian section.
CASES_IT = {
    "église": "e*ghli‣z*",
    # sounds read as in Spanish keep their figure
    "madame": "ma*dam*", "rouge": "ru‣ž", "bonjour": "boⁿ*žu‣r*", "rue": "rü", "pardon": "par*doⁿ*",
    "Paris": "pa*ri*", "fille": "fiy", "bon ami": "bOn‿a*mi*", "nous avons": "nuz‿a*voⁿ*",
    # ch as Italian sc: sc before e, i; sci before the other vowels; sc' with no vowel after
    "chez": "sce", "chercher": "scèr*sce*", "chemise": "scë*mi‣z*", "chaud": "scio", "chose": "scio‣z",
    "chance": "sciaⁿs", "Enchanté": "aⁿsciaⁿ*te*", "choix": "sciua", "chien": "sciyèⁿ",
    "douche": "dusc'", "riche": "risc'", "acheter": "asc'*te*", "Champs-Élysées": "sciaⁿzeli*ze*",
    # gn as in Italian, g hard before e, i as gh
    "montagne": "moⁿ*tagn*", "gagner": "ga*gne*", "espagnol": "èspa*gnOl*",
    "guide": "ghid", "guitare": "ghi*ta‣r*", "baguette": "ba*ghèt*", "garçon": "gar*soⁿ*",
    # one s between vowels is written ss (it would be read as in rosa)
    "dessert": "dè*ssè‣r*", "désert": "de*zè‣r*", "poisson": "pua*ssoⁿ*", "poison": "pua*zoⁿ*",
    "aussi": "o*ssi*", "assiette": "a*ssyèt*", "monsieur": "më*ssyø*", "pensez": "paⁿ*se*",
    "merci": "mèr*si*", "ensemble": "aⁿ*saⁿbl*(ë)", "message": "mè*ssa‣ž*",
    # sentences
    "Pardon, monsieur. Où est le métro ?": "par*doⁿ*, më*ssyø*. u è lë me*tro*?",
    "Quatre baguettes et un croissant.": "katr(ë) ba*ghèt* e œⁿ krua*ssaⁿ*.",
    "Vous êtes espagnol ?": "vuz‿è‣t èspa*gnOl*?",
    "Je suis française. De Lyon.": "žë süi fraⁿ*sè‣z*. dë lyoⁿ.",
    "Première leçon": "prë*myè‣r* lë*ssoⁿ*",
    "Deuxième leçon": "dø*zyèm* lë*ssoⁿ*",
}


# The same for English readers (--base en), by the key's English section:
# every sign of the table, then sentences.
CASES_EN = {
    # vowels: a, ay, eh, ë, ee, oh, O, oo, ü, ø, œ
    "madame": "ma*dam*", "café": "ka*fay*", "été": "ay*tay*", "mère": "meh‣r", "lait": "leh",
    "merci": "mehr*see*", "le": "lë", "petit": "pë*tee*", "Paris": "pa*ree*", "chaud": "shoh",
    "beau": "boh", "rose": "roh‣z", "pomme": "pOm", "d'accord": "da*kO‣r*", "vous": "voo",
    "jour": "žoo‣r", "rue": "rü", "deux": "dø", "heure": "œ‣r", "sœur": "sœ‣r", "fenêtre": "fë*neh‣tr*(ë)",
    # nasals
    "enfant": "aⁿ*faⁿ*", "pain": "pehⁿ", "bien": "byehⁿ", "bon": "boⁿ", "lundi": "lœⁿ*dee*",
    # semivowels: y before a vowel, ï after one, w, ü
    "monsieur": "më*ssyø*", "fille": "feeï", "travail": "tra*vaï*", "soleil": "soh*lehï*",
    "travailler": "trava*yay*", "oui": "wee", "trois": "trwa", "voilà": "vwa*la*", "huit": "üeet",
    # consonants: k, s / ss, z, sh, ž, g, ñ, ks, gz
    "quatre": "katr(ë)", "qui": "kee", "garçon": "gar*soⁿ*", "aussi": "oh*ssee*", "France": "fraⁿss",
    "dessert": "deh*sseh‣r*", "désert": "day*zeh‣r*", "poisson": "pwa*ssoⁿ*", "poison": "pwa*zoⁿ*",
    "maison": "meh*zoⁿ*", "chose": "shoh‣z", "rouge": "roo‣ž", "bonjour": "boⁿ*žoo‣r*", "gentil": "žaⁿ*tee*",
    "guide": "geed", "baguette": "ba*geht*", "montagne": "moⁿ*tañ*", "gagner": "ga*ñay*",
    "taxi": "tak*see*", "examen": "ehgza*mehⁿ*", "hôtel": "oh*tehl*", "thé": "tay", "table": "tabl(ë)",
    # liaison
    "nous avons": "nooz‿a*voⁿ*", "les enfants": "layz‿aⁿ*faⁿ*", "un ami": "œⁿ‿a*mee*",
    "bon ami": "bOn‿a*mee*", "six euros": "seez‿ø*roh*", "six livres": "see lee‣vr(ë)",
    "neuf heures": "nœv‿œ‣r", "les héros": "lay ay*roh*", "et elle": "ay ehl", "il y a": "eel ya",
    # sentences
    "Pardon, monsieur. Où est le métro ?": "par*doⁿ*, më*ssyø*. oo eh lë may*troh*?",
    "Un café, s'il vous plaît.": "œⁿ ka*fay*, seel voo pleh.",
    "C'est à droite.": "seht‿a drwat.",
    "Quatre baguettes et un croissant.": "katr(ë) ba*geht* ay œⁿ krwa*ssaⁿ*.",
    "Première leçon": "prë*myeh‣r* lë*ssoⁿ*",
}


def selfcheck():
    global BASE
    keep, bad = BASE, []
    for BASE, cases in (("es", CASES), ("it", CASES_IT), ("en", CASES_EN)):
        for s, want in cases.items():
            if figure(s)[0] != want:
                bad.append(s)
                print(f"selfcheck ({BASE}): {s!r} gives {figure(s)[0]!r}, expected {want!r}")
    for s in list(CASES_EN) + ["Tu joues aux cartes ?", "Je travaille ici depuis six ans."]:
        BASE = "es"
        es = figure(s)[0]
        BASE = "en"
        if es_to_en(es) != figure(s)[0]:
            bad.append(s)
            print(f"selfcheck es_to_en: {s!r} gives {es_to_en(es)!r}, expected {figure(s)[0]!r}")
    BASE = "es"
    for line, met, want in [
        ("Nous avons des amis.", {"nous", "des"}, "… a*voⁿ* … a*mi*"),
        ("Où est la gare ?", {"où", "est", "la"}, "… ga‣r"),
        ("C'est très bon.", set(), "sè trè boⁿ"),
    ]:
        got = new_words_only(line, set(met))
        if got != want:
            print(f"selfcheck new words: {line!r} gives {got!r}, expected {want!r}")
            bad.append(line)
    BASE = keep
    return not bad


if __name__ == "__main__":
    if "--base" in sys.argv:
        k = sys.argv.index("--base")
        BASE = sys.argv[k + 1] if k + 1 < len(sys.argv) else ""
        del sys.argv[k:k + 2]
        if BASE not in ("es", "it", "en"):
            sys.exit("--base takes es, it or en")
    ok = selfcheck()
    if "--test" in sys.argv:
        print(f"figure_fr.py: {len(CASES) + len(CASES_IT) + len(CASES_EN)} cases {'ok' if ok else 'FAILED'}")
        sys.exit(0 if ok else 1)
    if not ok:
        sys.exit(1)
    if "--say" in sys.argv:
        for s in sys.argv[sys.argv.index("--say") + 1:]:
            print(figure(s)[0])
        sys.exit(0)
    for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
        fill(p, "--write" in sys.argv)
