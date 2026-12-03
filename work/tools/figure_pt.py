"""Figured pronunciation of European Portuguese (Lisbon) for Italian readers.

usage: python3 -I figure_pt.py <lesson file>... [--write]
       python3 -I figure_pt.py --say "<Portuguese sentence>"
       python3 -I figure_pt.py --test

Fills the missing `pron.it:` lines of Foundation lessons, following
content/pt/pronunciation.md: in lessons 1–28 the whole line (and the
numeral, in every lesson), from lesson 29 only the words new in that lesson,
the rest left out ("…"), as the Assimil books do. Existing lines are kept,
so a hand correction survives; a line whose `it:` is the line itself gets no
figure. Without --write it prints what it would add.

The sounds come from espeak-ng (its European Portuguese voice), the copy
bundled with the app's voices in ~/.local/share/lingua-onde/voices/piper.
Its stress and a few sounds are wrong for some words: FIX holds the right ones.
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
BASE = "it"

# the app's data folder, by its name since the rename to Marea or the old one
PIPER = next((d for d in (Path.home() / ".local/share/marea/voices/piper", Path.home() / ".local/share/lingua-onde/voices/piper") if d.exists()), Path.home() / ".local/share/marea/voices/piper")
CACHE = Path.home() / ".cache/lingua-onde-espeak/espeak-ng"

# espeak-ng's Portuguese voice gets these wrong (a lone é or à is read as the
# letter's name, some open/closed vowels, some stresses). Values are IPA; a ˌ
# before an unstressed vowel keeps its quality (no o -> u, e -> ë).
FIX = {
    "o": "u",
    "os": "uʃ",
    "e": "i",
    # espeak drops the nasal of the plurals (muitos mˈuɪtʊʃ).
    "muitos": "mwˈiŋtʊʃ", "muitas": "mwˈiŋtɐʃ",
    # the silent c of octogésimo keeps the o open: ò, not u
    "octogésima": "ˌɔtuʒˈɛzimɐ", "octogésimo": "ˌɔtuʒˈɛzimʊ",
    "é": "ˈɛ",
    "à": "a",
    "às": "aʃ",
    "você": "vˌosˈe",
    "vocês": "vˌosˈeʃ",
    "hotel": "ˌɔtˈɛl",
    "olá": "ˌɔlˈa",
    "quero": "kˈɛɾʊ",
    "queres": "kˈɛɾɨʃ",
    "ser": "sˈeɾ",
    "ter": "tˈeɾ",
    "moras": "mˈɔɾɐʃ",
    "horas": "ˈɔɾɐʃ",
    "homem": "ˈɔmeɪŋ",
    "homens": "ˈɔmeɪŋʃ",
    "telefone": "tɨlɨfˈɔnɨ",
    "telemóvel": "tˌɛlˌɛmˈɔvɛl",
    "esse": "ˈesɨ",
    "comboio": "kumbˈɔɪʊ",
    "voo": "vˈou",
    "somos": "sˈomʊʃ",
    "fomos": "fˈomʊʃ",
    "tomo": "tˈɔmʊ",
    "olhar": "ˌɔʎˈaɾ",
    "viu": "vˈiw",
    "italiano": "itɐljˈɐnʊ",
    "italiana": "itɐljˈɐnɐ",
    "pressa": "pɾˈɛsɐ",
    "preocupação": "pɾiukupɐsˈɐ̃ʊ̃",
    "sexta": "sˈeɪʃtɐ",
    "cerveja": "sɨɾvˈɛʒɐ",
    "fixe": "fˈiʃɨ",
    "este": "ˈeʃtɨ",
    "porque": "pˈuɾkɨ",
    "nossas": "nˈɔsɐʃ",
    "vossas": "vˈɔsɐʃ",
    "abertos": "ɐbˈɛɾtʊʃ",
    "abertas": "ɐbˈɛɾtɐʃ",
    "golo": "gˈolʊ",
    # espeak closes these Lisbon open vowels (the feminine and plural demonstratives)
    "melhores": "mɨʎˈɔɾɨʃ",
    "estas": "ˈɛʃtɐʃ",
    "nestas": "nˈɛʃtɐʃ",
    "destas": "dˈɛʃtɐʃ",
    "essas": "ˈɛsɐʃ",
    "nessas": "nˈɛsɐʃ",
    "dessas": "dˈɛsɐʃ",
    "aquela": "ɐkˈɛlɐ",
    "aquelas": "ɐkˈɛlɐʃ",
    "naquela": "nɐkˈɛlɐ",
    "naquelas": "nɐkˈɛlɐʃ",
    "daquela": "dɐkˈɛlɐ",
    "daquelas": "dɐkˈɛlɐʃ",
    "caiu": "kɐˈiw",
}

# The small words that lean on the next one (content/pt/pronunciation.md,
# Le parole deboli): a linked s does not make them stressed.
WEAK = {
    "o", "a", "os", "as", "de", "do", "da", "dos", "das", "que", "se", "me", "te", "lhe", "lhes",
    "e", "em", "no", "na", "nos", "nas", "ao", "aos", "à", "às", "um", "com", "por", "sem", "mas",
    "nem", "ou",
}

# The signs follow the key: Italian spelling, the stressed syllable in bold
# (*...*), è é ò ó for open and closed e and o, ë for the weak e, ' for a
# consonant said without its vowel, ⁿ after a nasal vowel, sh for the s that
# ends a syllable.
VOWELS = [  # IPA, internal key; longest first
    ("ɐ̃ʊ̃", "auⁿ"), ("ɐ̃j", "aiⁿ"), ("ɐ̃ɪ", "aiⁿ"), ("ɐ̃ɨ", "aiⁿ"), ("õj", "oiⁿ"), ("õɪ", "oiⁿ"),
    ("ũj", "uiⁿ"), ("ũɪ", "uiⁿ"), ("ẽj", "eiⁿ"), ("ẽɪ", "eiⁿ"),
    ("eɪ", "èi"), ("ɛɪ", "èi"), ("ɐɪ", "èi"), ("aɪ", "ai"), ("aʊ", "au"), ("ɐʊ", "au"), ("eʊ", "éu"), ("ɛʊ", "èu"),
    ("oɪ", "oi"), ("ɔɪ", "òi"), ("uɪ", "ui"), ("oʊ", "O"),
    ("ɐ̃", "aⁿ"), ("ẽ", "eⁿ"), ("ĩ", "iⁿ"), ("õ", "oⁿ"), ("ũ", "uⁿ"),
    ("a", "a"), ("ɐ", "a"), ("ɑ", "a"), ("e", "é"), ("ɛ", "è"), ("ɨ", "ë"), ("i", "i"), ("ɪ", "i"),
    ("o", "ó"), ("ɔ", "ò"), ("u", "u"), ("ʊ", "u"),
]
VOWELS = [(unicodedata.normalize("NFD", v), k) for v, k in VOWELS]  # espeak writes ũ as u + ◌̃
# A glide closes these only when no vowel follows it (praia: pra-ia).
GLIDED = {
    "ej": "èi", "ɐj": "èi", "aj": "ai", "aw": "au", "ɐw": "au", "ew": "éu", "ɛw": "èu", "oj": "oi", "ɔj": "òi",
    "uj": "ui", "iw": "iu", "ow": "O", "uw": "O",
}
NASAL = {"a": "aⁿ", "é": "eⁿ", "è": "eⁿ", "ë": "eⁿ", "i": "iⁿ", "ó": "oⁿ", "ò": "oⁿ", "u": "oⁿ",
         "uⁿ": "uⁿ", "aⁿ": "aⁿ", "eⁿ": "eⁿ", "iⁿ": "iⁿ", "oⁿ": "oⁿ", "èi": "eⁿ"}
ORAL = {"aⁿ": "a", "eⁿ": "é", "iⁿ": "i", "oⁿ": "ó", "uⁿ": "u"}
CONS = {
    "p": "p", "b": "b", "t": "t", "d": "d", "f": "f", "v": "v", "m": "m", "n": "n", "l": "l",
    "s": "s", "z": "z", "ʒ": "j", "ɾ": "r", "ʁ": "rr", "ɲ": "gn", "j": "i", "w": "u", "ŋ": "n",
}
E_CLASS = ("é", "è", "ë")
FRONT = ("i", "e", "è", "é", "ë")
VOICED = "bdgvzʒmnlɾʁɲʎ"
# Onsets a syllable may start with (IPA), for the bold stressed syllable.
ONSETS = {a + b for a in "pbtdkgfv" for b in "ɾl"} - {"tl", "dl", "vl"} | {c + g for c in "pbtdkgfvszʃʒmnlɾʁɲʎ" for g in "jw"}


def espeak():
    if not CACHE.exists():
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(PIPER / "espeak-ng", CACHE)
        CACHE.chmod(CACHE.stat().st_mode | stat.S_IXUSR)
    return str(CACHE)


@lru_cache(maxsize=None)
def ipa(word):
    if word.lower() in FIX:
        return FIX[word.lower()]
    if "-" in word.strip("-"):
        return "-".join(ipa(p) for p in word.split("-") if p)
    r = subprocess.run(
        [espeak(), f"--path={PIPER}", "-v", "pt", "-q", "--ipa"],
        input=word, capture_output=True, text=True, env={"LD_LIBRARY_PATH": str(PIPER)},
    )
    s = "".join(r.stdout.split()).replace(chr(0x200D), "").replace("ɡ", "g").replace("ˌ", "")
    # The ə between r and a consonant (porta pˈɔɾətɐ) is not said; ɹ is the r.
    s = s.replace("ə", "").replace("ɹ", "ɾ")
    # espeak says the l of sul, azul, desculpe as a Brazilian u.
    if re.search(r"ul(?![aeiouáéíóúâêôãõ])", word.lower()) and "ou" not in word.lower():
        s = re.sub(r"uw(?![aeiouɐɛɔɨʊ])", "ul", s)
    # A stressed e before nh or lh is open in Lisbon: tenho -> *tè*gnu, coelho -> cu*è*gliu.
    if re.search(r"[eéê](nh|lh)", word.lower()):
        s = re.sub(r"ˈ[eɐɛ][ɪj]?(?=[ɲʎ])", "ˈɛ", s)
    # A syllable-final s or z rustles: sh before a voiceless sound or at the end,
    # j before a voiced one (espeak leaves está, és with a plain s).
    s = re.sub(r"[sz](?=ˈ?[ptkfʃ])", "ʃ", s)
    s = re.sub(r"[sz](?=ˈ?[" + VOICED + "])", "ʒ", s)
    return re.sub(r"[sz]$", "ʃ", s)


def tokens(s):
    """IPA string -> [[kind, key, stressed, kept]], kind 'v' or 'c'."""
    s = unicodedata.normalize("NFD", s)
    out, stress, kept, i = [], False, False, 0
    vowel_ch = "aɐɑeɛɨiɪoɔuʊ"

    def vowel_at(k):
        while k < len(s) and s[k] in "ˈˌ":
            k += 1
        return k < len(s) and s[k] in vowel_ch

    while i < len(s):
        ch = s[i]
        if ch in "ˈˌ":
            stress, kept = (True, kept) if ch == "ˈ" else (stress, True)
            i += 1
            continue
        two = s[i:i + 2]
        if two in GLIDED and not vowel_at(i + 2):
            key, n = GLIDED[two], 2
        else:
            key, n = next(((k, len(v)) for v, k in VOWELS if s.startswith(v, i)), (None, 0))
        if key:
            i += n
            nasal_next = s[i:i + 1]
            # A vowel before a nasal consonant that ends the syllable is nasal and
            # the consonant is not said (canto, sempre, com); before a vowel the
            # consonant is said and the vowel is oral (ano, cama, amanhã).
            if nasal_next == "ŋ" or nasal_next in ("m", "n") and not vowel_at(i + 1):
                if key == "èi" and not vowel_at(i + 1):
                    key = "eiⁿ" if s[i + 1:] in ("", "ʃ") else "eⁿ"  # bem, tens, but dente
                elif key in ("é", "è") and nasal_next == "m" and i + 1 == len(s):
                    key = "eiⁿ"  # quem
                else:
                    key = NASAL.get(key, key)
                i += 1
            elif key in ORAL and nasal_next in ("m", "n", "ɲ") and vowel_at(i + 1):
                key = ORAL[key]
            out.append(["v", key, stress, kept])
            stress = kept = False
            continue
        if ch == "̃":
            i += 1
            continue
        if ch in CONS or ch in "kgʃʎ":
            out.append(["c", ch, False, False])
        else:
            raise ValueError(f"unknown sound {ch!r} in {s!r}")
        i += 1
    return out


def onset_size(cons):
    """How many of the consonants before a vowel start its syllable."""
    for size in range(min(3, len(cons)), 0, -1):
        if size == 1 or "".join(cons[-size:]) in ONSETS:
            return size
    return 0


def spell(ipa_word):
    """One word's IPA -> figured spelling, by content/pt/pronunciation.md."""
    if "-" in ipa_word:
        return "-".join(spell(p) for p in ipa_word.split("-"))
    toks = tokens(ipa_word)
    bare = set()  # consonants said without their vowel, written 'C

    def vowels():
        return [n for n, t in enumerate(toks) if t[0] == "v"]

    # Syllables are counted before any vowel drops: estar -> 'sh*tar*.
    one_syllable = len(vowels()) == 1
    # Vowels out of the stress weaken: o -> u, e -> ë (an e before a final l
    # stays open: móvel), ou -> o.
    for n, t in enumerate(toks):
        if t[0] != "v":
            continue
        kind, key, stressed, kept = t
        if key == "O":
            t[1] = "ó" if stressed and not one_syllable else "o"
        elif stressed:
            continue
        elif kept:
            t[1] = {"ó": "o", "é": "e"}.get(key, key)  # você -> vosé, hotel -> òtèl
        elif key in ("ó", "ò"):
            t[1] = "u"
        elif key in E_CLASS:
            coda_l = n + 1 < len(toks) and toks[n + 1][1] == "l" \
                and (n + 2 == len(toks) or toks[n + 2][0] == "c")
            t[1] = "è" if key == "è" and coda_l else "ë"
    # A word-initial e: before s + consonant it drops (estar -> 'shtar),
    # otherwise it is i (exame -> izamë).
    if toks and toks[0][0] == "v" and not toks[0][2] and not toks[0][3] and toks[0][1] in E_CLASS:
        if len(toks) > 2 and toks[1][1] in "ʃʒ" and toks[2][0] == "c" and toks[2][1] not in "jw":
            toks.pop(0)
        else:
            toks[0][1] = "i"
    if len(toks) > 1 and toks[0][1] in "ʃʒ" and toks[1][0] == "c" and toks[1][1] not in "jw":
        bare.add(id(toks[0]))
    # An unstressed e inside the word, before the stress, in an open syllable
    # after one consonant, drops: professor -> pru'fsór.
    vs = vowels()
    stressed_at = next((n for n in vs if toks[n][2]), None)
    dropped = set()
    for k in range(1, len(vs)):
        n = vs[k]
        if stressed_at is None or n >= stressed_at or toks[n][1] != "ë" or toks[n][3]:
            continue
        cons = [toks[m][1] for m in range(vs[k - 1] + 1, n)]
        if cons and onset_size(cons) == 1 and n + 2 < len(toks) and toks[n + 1][0] == "c" \
                and toks[n + 1][1] not in "jw" and toks[n + 2][0] == "v" and vs[k - 1] not in dropped \
                and toks[n - 1][1] != toks[n + 1][1]:  # protetor stays prutë*tór*, not pru't*tór*
            bare.add(id(toks[n - 1]))
            dropped.add(n)
    toks = [t for n, t in enumerate(toks) if n not in dropped]
    vs = vowels()

    letters = []
    for n, (kind, v, stressed, _) in enumerate(toks):
        if kind == "v":
            letters.append(v)
            continue
        nxt = toks[n + 1][1] if n + 1 < len(toks) and toks[n + 1][0] == "v" else ""  # the next vowel
        vowel_next = bool(nxt)
        front = nxt.startswith(FRONT)
        if v == "k":
            f = "ch" if front else "c"
        elif v == "g":
            f = "gh" if front else "g"
        elif v == "ʃ":
            f = "sc" if front else "sci" if vowel_next else "sh"
        elif v == "ʎ":
            f = "gl" if nxt.startswith("i") else "gli"
        else:
            f = CONS[v]
        letters.append(("'" if id(toks[n]) in bare else "") + f)
    stressed = [n for n in vs if toks[n][2]]
    if not one_syllable and stressed:
        vi = stressed[0]
        k = vs.index(vi)

        def start(v_at, prev_v):
            cons, m = [], v_at - 1
            while m > prev_v and id(toks[m]) not in bare:
                cons.insert(0, toks[m][1])
                m -= 1
            return v_at - (len(cons) if prev_v < 0 else onset_size(cons))

        first = start(vi, vs[k - 1] if k else -1)
        last = start(vs[k + 1], vi) - 1 if k + 1 < len(vs) else len(toks) - 1
        letters[first] = "*" + letters[first]
        letters[last] = letters[last] + "*"
    return "".join(letters)


WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|['’-])*|[.,;:?!…]")
VOWEL_LETTERS = "aeiouàèéòóë"


def figure_items(sentence):
    """[[token, figured, glued, own, linked]] for a sentence: glued marks a word
    fused into the one before (que é -> chè), whose figure then holds both; own
    is the word's figure on its own; linked marks a word that took the s of the
    word before (os amigos -> u zamigush)."""
    items = WORD.findall(sentence.replace("’", "'"))
    out = []
    for w in items:
        if not w[0].isalpha():
            out.append([w, w, False, w, False])
            continue
        word = own = spell(ipa(w))
        linked = False
        prev = out[-1] if out and out[-1][0][0].isalpha() else None
        bare = word.lstrip("*")
        if prev and bare[:1] in VOWEL_LETTERS:
            p = prev[1]
            if p.endswith("sh"):
                # os amigos -> u zamigush, mas é -> ma zè: the s goes to the next word.
                prev[1] = p[:-2]
                linked = True
                if word.startswith("*"):
                    word = "*z" + word[1:]
                elif "*" not in word and w.lower() not in WEAK:
                    word = "*z" + word + "*"
                else:
                    word = "z" + word
            elif p.endswith("ë") and "*" not in p and not w.lower().startswith("h"):
                # que é -> chè: the weak e of a small word melts into the vowel after
                # (not into a written h: que horas -> chë *ò*rash).
                stem = p[:-1]
                v = bare[0]
                if stem.endswith(("ch", "gh")) and not v.startswith(FRONT):
                    stem = stem[:-1]
                elif stem.endswith("sc") and not v.startswith(FRONT):
                    stem += "i"
                prev[1] = ("*" + stem + word[1:]) if word.startswith("*") else stem + word
                out.append([w, "", True, own, False])
                continue
        out.append([w, word, False, own, linked])
    return out


def join(items):
    text = ""
    for w, f, glued, _, _ in items:
        if glued:
            continue
        elif not w[0].isalpha() or not text:
            text += f
        else:
            text += " " + f
    return text


def figure(sentence):
    """A sentence -> (figured pronunciation, [])."""
    return join(figure_items(sentence)), []


def met_before(path, n):
    """Words of the dialogues of the course's lessons before lesson n."""
    p = Path(path).resolve()
    repo = next((d for d in p.parents if (d / "Cargo.toml").exists()), None)
    found = {}
    if repo:
        for f in sorted((repo / "content" / "pt").glob("foundation-*.txt")):
            found.update(progression.lessons(f.read_text(encoding="utf-8")))
    for f in sorted(p.parent.glob("[0-9][0-9][0-9].txt")):
        found.update(progression.lessons(f.read_text(encoding="utf-8")))
    return progression.words(d for k, v in found.items() if k < n for d in v["dialogue"])


def new_words_only(sentence, met):
    """The figured spelling of the words not met yet, the rest left out."""
    items = [i for i in figure_items(sentence) if i[0][0].isalpha()]

    def known(w):
        parts = w.lower().split("-")
        return w.lower() in met or (len(parts) > 1 and all(p in met for p in parts))

    new = []  # each word is figured once, at its first occurrence
    out, gap = [], False
    for n, (w, f, glued, own, _) in enumerate(items):
        new.append(not known(w))
        met.add(w.lower())
        met.update(w.lower().split("-"))
        if not new[n] or glued and new[n - 1]:
            # an old word, or one already printed inside the new word it fused with
            gap = gap or not new[n]
            continue
        if glued:
            f = own  # o que aconteceu: the old que does not leak into aconteceu
        if n + 1 < len(items) and items[n + 1][4] and known(items[n + 1][0]):
            f += "z"  # chegares a casa: the linked s stays, as z, on the printed word
        if gap or not out and n:
            out.append("…")
        out.append(f)
        gap = False
    if not out:
        return None
    if gap:
        out.append("…")
    return " ".join(out)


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
        if early and line.startswith("numeral: ") and not any(l.startswith(f"numeral.pron.{BASE}:") for l in lines[i + 1 : i + 4]):
            text, _ = figure(line[len("numeral: "):])
            out.append(f"numeral.pron.{BASE}: {text}")
            added += 1
        if early and line.startswith("- ") and in_section(lines, i, "dialogue:") and not (revision and not full):
            j = i + 1
            block = []
            while j < len(lines) and lines[j].startswith("  "):
                block.append(lines[j])
                j += 1
            if any(b.strip().startswith(f"pron.{BASE}:") for b in block):
                # A line figured on an earlier run still counts as met, so a
                # second run adds nothing for its words further down.
                met.update(w.lower() for w in WORD.findall(line[2:]) if w[0].isalpha())
            elif any(b.strip() == f"{BASE}: {line[2:]}" for b in block):
                pass  # a line said in Italian (its translation is the line itself) gets no figure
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
    if not write:
        print("\n".join(out))


def in_section(lines, i, name):
    for k in range(i, -1, -1):
        l = lines[k]
        if re.match(r"^(dialogue|ex1|ex2|tasks|(sounds|notes|culture|aside)\.[a-z]+):\s*$", l) or l.startswith("== "):
            return l.strip() == name
    return False


# Every example of content/pt/pronunciation.md, then common words of a beginner course.
CASES = {
    "casa": "*ca*za", "já": "ja", "falar": "fa*lar*", "câmara": "*ca*mara", "café": "ca*fè*",
    "ela": "*è*la", "você": "vo*sé*", "mesa": "*mé*za", "grande": "*graⁿ*dë", "que": "chë",
    "professor": "pru'f*sór*", "estar": "'sh*tar*", "e": "i", "exame": "i*za*më", "aqui": "a*chi*",
    "avó": "a*vò*", "porta": "*pòr*ta", "avô": "a*vó*", "todo": "*tó*du", "obrigado": "ubri*ga*du",
    "livro": "*li*vru", "rua": "*rru*a", "primeiro": "pri*mèi*ru", "sou": "so", "outro": "*ó*tru",
    "pai": "pai", "meu": "méu", "noite": "*noi*të", "maçã": "ma*saⁿ*", "canto": "*caⁿ*tu",
    "dente": "*deⁿ*të", "bem": "beiⁿ", "mãe": "maiⁿ", "sim": "siⁿ", "bom": "boⁿ", "um": "uⁿ",
    "mundo": "*muⁿ*du", "não": "nauⁿ", "falam": "*fa*lauⁿ", "lições": "li*soiⁿsh*", "ano": "*a*nu",
    "uma": "*u*ma", "cena": "*sé*na", "português": "purtu*ghésh*", "faz": "fash", "mesmo": "*méj*mu",
    "Lisboa": "lij*bó*a", "os amigos": "u za*mi*gush", "chá": "scia", "peixe": "*pèi*scë",
    "gente": "*jeⁿ*të", "fazer": "fa*zér*", "sala": "*sa*la", "isso": "*i*su", "faço": "*fa*su",
    "trabalho": "tra*ba*gliu", "mulher": "mu*glièr*", "vinho": "*vi*gnu", "senhor": "së*gnór*",
    "caro": "*ca*ru", "tarde": "*tar*dë", "carro": "*ca*rru", "quatro": "*cua*tru",
    "quero": "*chè*ru", "guitarra": "ghi*ta*rra", "hora": "*ò*ra", "hotel": "ò*tèl*",
    "Portugal": "purtu*gal*", "o livro": "u *li*vru", "de Lisboa": "dë lij*bó*a",
    "que quero": "chë *chè*ru", "mas é": "ma *zè*", "que é": "chè",
    # beginner words
    "Bom dia!": "boⁿ *di*a!", "Boa noite.": "*bó*a *noi*të.", "desculpe": "dësh*cul*pë",
    "sul": "sul", "azul": "a*zul*", "está": "'sh*ta*", "estou": "'sh*tó*", "és": "èsh",
    "escola": "'sh*cò*la", "estação": "'shta*sauⁿ*", "espanhol": "'shpa*gnòl*",
    "quente": "*cheⁿ*të", "com": "coⁿ", "quem": "cheiⁿ", "também": "taⁿ*beiⁿ*",
    "sempre": "*seⁿ*prë", "contar": "coⁿ*tar*", "amanhã": "ama*gnaⁿ*", "cães": "caiⁿsh",
    "irmão": "ir*mauⁿ*", "muito": "*muiⁿ*tu", "muita": "*muiⁿ*ta", "muitos": "*muiⁿ*tush", "muitas": "*muiⁿ*tash", "água": "*a*gua", "ouvir": "o*vir*",
    "doutor": "do*tór*", "pequeno": "pë*ché*nu", "semana": "së*ma*na", "avenida": "a'v*ni*da",
    "telefone": "të'l*fò*në", "móvel": "*mò*vèl", "obrigada": "ubri*ga*da", "olá": "ò*la*",
    "Itália": "i*ta*lia", "família": "fa*mi*lia", "inglês": "iⁿ*glésh*", "três": "trésh",
    "seis": "sèish", "dez": "dèsh", "cidade": "si*da*dë", "chegar": "scë*gar*",
    "esquerda": "'sh*chér*da", "elétrico": "i*lè*tricu", "computador": "coⁿputa*dór*",
    "aprender": "apreⁿ*dér*", "Coimbra": "cu*iⁿ*bra", "laranja": "la*raⁿ*ja",
    "de onde": "*doⁿ*dë", "Muito prazer. De onde é?": "*muiⁿ*tu pra*zér*. *doⁿ*dë è?",
    "Um copo de água.": "uⁿ *cò*pu *da*gua.", "Giulia": "jiu*li*a", "aos": "aush", "Atlântico": "at*laⁿ*ticu",
    "protetor": "prutë*tór*", "ofereceram": "u'frë*sé*rauⁿ", "tens": "teiⁿsh",
    # Lisbon: stressed e before nh, lh is è (content/pt/pronunciation.md)
    "tenho": "*tè*gnu", "venho": "*vè*gnu", "tenha": "*tè*gna", "venha": "*vè*gna",
    "joelho": "ju*è*gliu", "coelho": "cu*è*gliu", "espelho": "'sh*pè*gliu", "velho": "*vè*gliu",
    "conselho": "coⁿ*sè*gliu", "vermelho": "vër*mè*gliu", "abelha": "a*bè*glia",
    "orelha": "u*rè*glia", "senha": "*sè*gna", "senhor": "së*gnór*", "banho": "*ba*gnu",
    "sexta-feira": "*sèish*ta-*fèi*ra", "cerveja": "sër*vè*ja", "cedo": "*sé*du", "ele": "*é*lë",
    "este": "*ésh*të", "esta": "*èsh*ta", "isto": "*ish*tu", "aquele": "a*ché*lë",
    "porque": "*pur*chë", "irmã": "ir*maⁿ*", "depois": "dë*poish*", "ontem": "*oⁿ*teiⁿ",
    "hoje": "*ó*jë", "agora": "a*gò*ra", "nunca": "*nuⁿ*ca", "pouco": "*pó*cu",
    "faz favor": "fash fa*vór*", "até logo": "a*tè* *lò*gu", "adeus": "a*déush*",
    "fixe": "*fi*scë", "pequeno-almoço": "pë*ché*nu-al*mó*su", "autocarro": "autu*ca*rru",
    "comboio": "coⁿ*bòi*u", "telemóvel": "tèlè*mò*vèl", "sumo": "*su*mu",
    "casa de banho": "*ca*za dë *ba*gnu", "bacalhau": "baca*gliau*",
    "pastel de nata": "pash*tèl* dë *na*ta", "saudade": "sau*da*dë", "fado": "*fa*du",
    "nosso": "*nò*su", "nossa": "*nò*sa", "nossos": "*nò*sush", "nossas": "*nò*sash",
    "vosso": "*vò*su", "vossa": "*vò*sa", "vossos": "*vò*sush", "vossas": "*vò*sash",
    "aberto": "a*bèr*tu", "aberta": "a*bèr*ta", "abertos": "a*bèr*tush", "abertas": "a*bèr*tash",
    "golo": "*gó*lu", "que horas": "chë *ò*rash", "de hoje": "dë *ó*jë",
    "Que horas são?": "chë *ò*rash sauⁿ?",
    "melhor": "më*gliòr*", "melhores": "më*gliò*rësh", "esta": "*èsh*ta", "estas": "*èsh*tash",
    "nesta": "*nèsh*ta", "nestas": "*nèsh*tash", "desta": "*dèsh*ta", "destas": "*dèsh*tash",
    "essa": "*è*sa", "essas": "*è*sash", "nessa": "*nè*sa", "nessas": "*nè*sash",
    "dessa": "*dè*sa", "dessas": "*dè*sash", "aquela": "a*chè*la", "aquelas": "a*chè*lash",
    "naquela": "na*chè*la", "naquelas": "na*chè*lash", "daquela": "da*chè*la",
    "daquelas": "da*chè*lash", "esse": "*é*së", "todo": "*tó*du", "toda": "*tó*da",
    "todos": "*tó*dush", "todas": "*tó*dash", "pena": "*pé*na", "caiu": "ca*iu*", "ela": "*è*la",
    "janela": "ja*nè*la", "fechaste": "fë*sciash*të", "pior": "pi*òr*", "avó": "a*vò*", "Os meus amigos moram em Lisboa.": "ush méu za*mi*gush *mò*rauⁿ eiⁿ lij*bó*a.",
}


def selfcheck():
    bad = [(s, figure(s)[0], want) for s, want in CASES.items() if figure(s)[0] != want]
    for s, got, want in bad:
        print(f"selfcheck: {s!r} gives {got!r}, expected {want!r}")
    # The fused words of a sentence stay one group when only new words are shown.
    for line, met, want in [
        ("Que é isto?", {"que", "é"}, "… *ish*tu"),
        ("Quando chegares a casa", {"quando", "a", "casa"}, "… scë*ga*rëz …"),
        ("Vamos ao cinema.", {"ao", "cinema"}, "*va*muz …"),
        ("Lês o jornal?", {"o", "jornal"}, "léz …"),
        ("Os amigos chegaram.", {"os", "chegaram"}, "… za*mi*gush …"),
        ("O que aconteceu?", {"o", "que"}, "… acoⁿ't*séu*"),
        ("Que é isto?", {"isto"}, "chè …"),
        ("Água. Muita água. Vinha da cozinha.", {"da"}, "*a*gua *muiⁿ*ta … *vi*gna … cu*zi*gna"),
    ]:
        got = new_words_only(line, set(met))
        assert got == want, (line, got, want)
    return not bad


if __name__ == "__main__":
    if not selfcheck():
        sys.exit(1)
    if "--test" in sys.argv:
        print(f"figure_pt.py: {len(CASES)} cases ok")
        sys.exit(0)
    if "--say" in sys.argv:
        for s in sys.argv[sys.argv.index("--say") + 1 :]:
            print(figure(s)[0])
        sys.exit(0)
    for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
        fill(p, "--write" in sys.argv)
