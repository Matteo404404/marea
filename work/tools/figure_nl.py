"""Figured pronunciation of Netherlands Dutch for Italian or English readers.

usage: python3 -I figure_nl.py [--base en] <lesson file>... [--write]
       python3 -I figure_nl.py [--base en] --say "<Dutch sentence>"

Fills the missing `pron.it:` lines (with --base en, `pron.en:`) of Foundation
lessons, following content/nl/pronunciation.md and its section for those
readers: in lessons 1–28 the whole line (and the
numeral, in every lesson), from lesson 29 only the words new in that lesson,
the rest left out ("…"), as the Assimil books do. Existing lines are kept,
so a hand correction survives. Without --write it prints what it would add.
With --base en, only items that have a `pron.it:` line get a `pron.en:`
line, placed after `en:`; the Italian figures stay first. From lesson 29 the
English line figures the very words its Italian line figures (same_words), so
both show the same words, whatever the Italian writer chose.

The sounds come from espeak-ng (its Dutch voice), the copy bundled with the
app's voices in ~/.local/share/lingua-onde/voices/piper. Its stress and a few
sounds are wrong for some words: FIX holds the right ones.
"""
import re
import shutil
import stat
import subprocess
import sys
from difflib import SequenceMatcher
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import progression  # noqa: E402

FULL = 28  # full_figured() in src/format.rs
BASE = "it"  # --base en: the English signs of the key's English section (VOWELS_EN, spell())

# the app's data folder, by its name since the rename to Marea or the old one
PIPER = next((d for d in (Path.home() / ".local/share/marea/voices/piper", Path.home() / ".local/share/lingua-onde/voices/piper") if d.exists()), Path.home() / ".local/share/marea/voices/piper")
CACHE = Path.home() / ".cache/lingua-onde-espeak/espeak-ng"

# espeak-ng's Dutch voice gets these wrong (mostly the stress).
FIX = {
    "mevrouw": "məvrˈʌʊ",
    "meneer": "mənˈeːr",
    "koffie": "kˈɔfi",
    "team": "tˈim",  # espeak gives a long iː the key has no sign for
    "goedemorgen": "ɣudəmˈɔrɣən",
    "goedemiddag": "ɣudəmˈɪdɑx",
    "goedenavond": "ɣudənˈaːvɔnt",
    "goedenacht": "ɣudənˈɑxt",
    "jullie": "jˈɵli",
    "vakantie": "vaːkˈɑnsi",
    "italiaan": "itaːliˈaːn",
    "italiaans": "itaːliˈaːns",
    "italiaanse": "itaːliˈaːnsə",
    "italië": "itˈaːliə",
    "amsterdam": "ɑmstərdˈɑm",
    "rotterdam": "rɔtərdˈɑm",
    "alsjeblieft": "ɑlʃəblˈift",
    "alstublieft": "ɑlstyblˈift",
    "dankjewel": "dɑŋkjəʋˈɛl",
    "politie": "poːlˈitsi",
    "station": "staːʃˈɔn",
    "informatie": "ɪnfɔrmˈaːtsi",
    "natuurlijk": "naːtˈyrlək",
    "eigenlijk": "ˈɛɪɣənlək",
    "waarschijnlijk": "ʋaːrsxˈɛɪnlək",
    "bologna": "boːlˈɔɲaː",
    "hè": "hˈɛ",
    "perfect": "pɛrfˈɛkt",
    "ophaalbrug": "ˈɔphaːlbrʏx",
    "allebei": "ɑləbˈɛɪ",
    "gisteravond": "ɣɪstərˈaːvɔnt",
    "detective": "ditˈɛktɪf",
    "opstaan": "ˈɔpstaːn",
    "opstaat": "ˈɔpstaːt",
    "kilometer": "kiloːmˈeːtər",
    "appeltaart": "ˈɑpəltaːrt",
    "parkeerplaats": "pɑrkˈeːrplaːts",
    "goedkoop": "ɣˈutkoːp",
    "goedkope": "ɣˈutkoːpə",
    "ingecheckt": "ˈɪnɣətʃɛkt",
    "check": "tʃˈɛk",
    "afstandsbediening": "ˈɑfstɑntsbədinɪŋ",
    "wanneer": "ʋɑnˈeːr",
    "oh": "ˈoː",
    "wc": "ʋeːsˈeː",
    "waarmee": "ʋaːrmˈeː",
    "jawel": "jaːʋˈɛl",
    "precies": "prəsˈis",
    "omdat": "ɔmdˈɑt",
    "modern": "moːdˈɛrn",
    "moderner": "moːdˈɛrnər",
    "ertussenin": "ɛrtɵsənˈɪn",
    "weekend": "ʋˈikɛnt",
    "ernaar": "ɛrnˈaːr",
    "overschakelen": "ˈoːvərsxaːkələ",
    "toerist": "turˈɪst",
    "journaal": "ʃurnˈaːl",
    "aruba": "aːrˈubaː",
    "curaçao": "kyraːsˈʌʊ",
    "bonaire": "boːnˈɛːr",
    "portugees": "pɔrtyɣˈeːs",
    "onafhankelijk": "ɔnɑfhˈɑŋkələk",
    "intelligent": "ɪntɛliɣˈɛnt",
    "zeldzaam": "zˈɛltsaːm",
    "rondvertellen": "rˈɔntfərtɛlə",
    "direct": "dirˈɛkt",
    "overgenomen": "ˈoːvərɣənoːmə",
    "taalgebied": "tˈaːlɣəbit",
    "cookie": "kˈuki",
    "breukelen": "brˈøːkələ",
    "provincie": "proːvˈɪnsi",
    "engelse": "ˈɛŋəlsə",
    "dialecten": "diaːlˈɛktə",
    "dialect": "diaːlˈɛkt",
    "aparte": "aːpˈɑrtə",
    "taalunie": "tˈaːlyni",
    "tweetalig": "tʋˈeːtaːləx",
    "zuiderzee": "zˈœydərzeː",
    "noordzee": "nˈoːrtseː",
    "cornelis": "kɔrnˈeːlɪs",
    "onderhouden": "ɔndərhˈʌʊdə",
    "product": "proːdˈʏkt",
    "onbeleefd": "ˈɔmbəleːft",
    "functioneert": "fʏŋkʃoːnˈeːrt",
    "lawaai": "laːʋˈaːj",
    "overleg": "ˈoːvərlɛx",
    "drumstel": "drˈʏmstɛl",
    "badge": "bˈɛtʃ",
    "makkie": "mˈɑki",
    "ijsselmeer": "ˈɛɪsəlmeːr",
    "waddenzee": "ʋˈɑdənzeː",
    "verven": "vˈɛrvə",
    "keukenschaar": "kˈøːkənsxaːr",
    "tenminste": "tɛnmˈɪnstə",
    "borrel": "bˈɔrəl",
    "stoomboot": "stˈoːmboːt",
    "hardop": "hɑrdˈɔp",
    "surprise": "syrprˈizə",
    "chocoladeletters": "ʃoːkoːlˈaːdəlɛtərs",
    "fietspaden": "fˈitspaːdə",
    "achterkant": "ˈɑxtərkɑnt",
    "zijkant": "zˈɛɪkɑnt",
    "onze": "ˈɔnzə",
    "gastvrij": "ɣɑstfrˈɛɪ",
    "tegenwindfietsen": "ˈteːɣənʋɪntfitsə",
    "online": "ˈɔnlɑin",
    "koningin": "koːnɪŋˈɪn",
    "koninginnedag": "koːnɪŋˈɪnədɑx",
    "terwijl": "tɛrʋˈɛɪl",
    "voordat": "voːrdˈɑt",
    "voorbij": "voːrbˈɛɪ",
    "oranje": "oːrˈɑnjə",
    "miljoenen": "mɪljˈunə",
    "doodmoe": "doːtmˈu",
    "maastricht": "maːstrˈɪxt",
    "thuisgebleven": "tˈœysxəbleːvən",
    "thuisgekomen": "tˈœysxəkoːmən",
    "terugvinden": "tərˈɵxfɪndən",
    "slagroom": "slˈɑxroːm",
    "rabarber": "raːbˈɑrbər",
    "chocolademelk": "ʃoːkoːlˈaːdəmɛlk",
    "naartoe": "naːrtˈu",
    "gewoontes": "ɣəʋˈoːntəs",
    "waarom": "ʋaːrˈɔm",
    "vannacht": "vˈɑnɑxt",
    "schoonmaken": "sxˈoːnmaːkən",
    "hoi": "hˈɔj",
    "hallo": "hɑlˈoː",
    "aangenaam": "aːnɣənˈaːm",
    "milaan": "milˈaːn",
    "stroopwafel": "strˈoːpʋaːfəl",
    "stroopwafels": "strˈoːpʋaːfəls",
    "sorry": "sˈɔri",
    "vriendin": "vrindˈɪn",
    "gefeliciteerd": "ɣəfeːlisitˈeːrt",
    "honderdste": "hˈɔndərtstə",
}

# Hand corrections made in the Italian lines, for the English lines only, so
# the Italian output of the tool stays exactly as it was.
FIX_EN = {
    "ingenieur": "ɪnʃənjˈøːr",
    "tonen": "tˈoːnə",
    "nos": "nˈɔs",
    "eindigt": "ˈɛɪndəxt",
    "uitnodiging": "ˈœytnoːdəɣɪŋ",
    "uitjes": "ˈœytʃəs",
    "tafeltje": "tˈaːfəltʃə",
}

# Weak forms of small words inside a sentence; at the end of a sentence or
# before punctuation the full form stays.
WEAK = {
    "het": "ət",
    "een": "ən",
    "de": "də",
    "te": "tə",
    "je": "jə",
    "ze": "zə",
    "we": "ʋə",
    "me": "mə",
}

# The signs follow Assimil's Italian editions: Italian spelling, the stressed
# syllable in bold (*...*), ‣ after a long vowel, ë for the weak e, è for the
# open e, ü, ø and œ (Il Francese senza sforzo), I for the relaxed short i
# (as Le nouveau néerlandais sans peine writes it), χ for the throaty g / ch
# (the jota of Lo Spagnolo), sc/sci for sh and y for the i of ieri, as in the
# English course for Italians.
VOWELS = [  # IPA, figured
    ("ɛɪ", "èi"), ("yʊ", "üu"), ("ʌʊ", "au"), ("œy", "œi"), ("eʊ", "e‣u"),
    ("aː", "a‣"), ("eː", "e‣"), ("oː", "o‣"), ("øː", "ø‣"), ("ɛː", "è‣"), ("ɔː", "o‣"), ("ɪː", "e‣"), ("ʏː", "ø‣"),
    ("i", "i"), ("u", "u"), ("y", "ü"),
    ("ɪ", "I"), ("ɛ", "è"), ("ɑ", "a"), ("a", "a"), ("ɔ", "o"), ("ɵ", "œ"), ("ʏ", "œ"),
    ("ə", "ë"), ("e", "e"), ("o", "o"),
]
LONG = "‣"
# English readers (--base en), by the key's section "For English speakers":
# the signs of the French key's English section where the sound is the same
# (ay, eh, ee, oh, O, oo, ï, sh, ž, ñ, ss), the shared ones (ë, ü, ø, œ, χ, ‣).
VOWELS_EN = {
    "ɛɪ": "ehï", "yʊ": "üw", "ʌʊ": "ow", "œy": "œï", "eʊ": "ay‣w",
    "aː": "a‣", "eː": "ay‣", "oː": "oh‣", "øː": "ø‣", "ɛː": "eh‣", "ɔː": "oh‣", "ɪː": "ay‣", "ʏː": "ø‣",
    "i": "ee", "u": "oo", "y": "ü",
    "ɪ": "i", "ɛ": "eh", "ɑ": "a", "a": "a", "ɔ": "O", "ɵ": "œ", "ʏ": "œ",
    "ə": "ë", "e": "ay", "o": "oh",
}
CONS = {
    "p": "p", "b": "b", "t": "t", "d": "d", "k": "k", "f": "f", "v": "v", "m": "m", "n": "n",
    "l": "l", "h": "h", "s": "s", "z": "z", "ʒ": "ž", "r": "r", "ʀ": "r", "ɾ": "r", "ʁ": "r", "ɹ": "r", "j": "y",
    "ʋ": "w", "w": "u", "x": "χ", "ɣ": "χ", "ŋ": "ng", "ɲ": "gn",
}
# Onsets a syllable may start with (IPA), for the bold stressed syllable.
ONSETS = {
    "pl", "bl", "kl", "ɣl", "xl", "fl", "sl", "vl", "pr", "br", "tr", "dr", "kr", "ɣr", "xr",
    "fr", "vr", "ʋr", "sp", "st", "sk", "sm", "sn", "sʋ", "kʋ", "tʋ", "dʋ", "zʋ", "kn",
    "sxr", "spr", "str", "skr", "spl",
}
VOICELESS_END = ("p", "t", "k", "s", "f", "χ")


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
        [espeak(), f"--path={PIPER}", "-v", "nl", "-q", "--ipa"],
        input=word, capture_output=True, text=True, env={"LD_LIBRARY_PATH": str(PIPER)},
    )
    s = "".join(r.stdout.split()).replace(chr(0x200D), "")
    # The j-glide of -tje / -sje is the sh / ch of meisje, katje.
    return s.replace("tʲ", "tʃ").replace("tj", "tʃ").replace("sj", "ʃ").replace("ɡ", "g")


def tokens(s):
    """IPA string -> [(kind, ipa, stressed)] with kind 'v' or 'c'."""
    out, stress, i = [], False, 0
    while i < len(s):
        ch = s[i]
        if ch == "ˈ":
            stress = True
            i += 1
            continue
        if ch in "ˌʔ":
            i += 1
            continue
        if s.startswith("tʃ", i) or s.startswith("dʒ", i):
            out.append(("c", s[i : i + 2], False))
            i += 2
            continue
        for v, _ in VOWELS:
            if s.startswith(v, i):
                out.append(("v", v, stress))
                stress = False
                i += len(v)
                break
        else:
            if ch in CONS or ch in "ʃg":
                out.append(("c", ch, False))
            else:
                raise ValueError(f"unknown sound {ch!r} in {s!r}")
            i += 1
    return out


def syllable_of(toks, vi):
    """(first, last) token index of the syllable whose vowel is toks[vi]."""
    vowels = [n for n, t in enumerate(toks) if t[0] == "v"]
    k = vowels.index(vi)

    def onset_start(v_at, prev_v):
        cons = [toks[n][1] for n in range(prev_v + 1, v_at)]
        for size in range(min(3, len(cons)), 0, -1):
            tail = cons[-size:]
            if size == 1 and tail[0] != "ŋ" or "".join(tail) in ONSETS:
                return v_at - size
        return v_at

    first = onset_start(vi, vowels[k - 1]) if k else 0
    last = onset_start(vowels[k + 1], vi) - 1 if k + 1 < len(vowels) else len(toks) - 1
    return first, last


def spell(ipa_word):
    """One word's IPA -> figured spelling, by content/nl/pronunciation.md."""
    if "-" in ipa_word:
        return "-".join(spell(p) for p in ipa_word.split("-"))
    toks = tokens(ipa_word)
    # -en at the end of a longer word loses its n: maken -> ma‣kë.
    if len(toks) > 2 and toks[-1] == ("c", "n", False) and toks[-2][1] == "ə" \
            and sum(t[0] == "v" for t in toks) > 1:
        toks = toks[:-1]
    figured = dict(VOWELS) if BASE == "it" else VOWELS_EN
    vowels = [n for n, t in enumerate(toks) if t[0] == "v"]
    one_syllable = len(vowels) == 1
    letters = []
    for n, (kind, v, stressed) in enumerate(toks):
        if kind == "v":
            f = figured[v]
            # ie, oe, uu are short, as Le nouveau néerlandais sans peine writes
            # them (ziek "sik"), and long only before r (vier).
            if v in ("i", "u", "y") and n + 1 < len(toks) and toks[n + 1][1] == "r":
                f += LONG
            # Only a stressed syllable (or a word of one) is heard long.
            if not (stressed or one_syllable):
                f = f.replace(LONG, "")
            letters.append(f)
            continue
        nxt = toks[n + 1] if n + 1 < len(toks) else None
        vowel_next = nxt is not None and nxt[0] == "v"
        vowel_before = n > 0 and toks[n - 1][0] == "v"
        if BASE == "en":
            if v in ("tʃ", "dʒ", "ʃ", "g"):
                letters.append({"tʃ": "ch", "dʒ": "j", "ʃ": "sh", "g": "g"}[v])
            elif v == "ŋ":
                letters.append("n" if nxt and nxt[1] in ("k", "g") else "ng")
            elif v == "j" and vowel_before and not vowel_next:
                letters.append("ï")  # mooi, haai: a quick y closes the vowel, as in boy
            elif v == "s" and vowel_before and not (nxt and nxt[0] == "c"):
                letters.append("ss")  # one s after a vowel could be read as in is, rose
            else:
                letters.append({"ʋ": "w", "w": "w", "ɲ": "ñ"}.get(v, CONS[v]))
            continue
        nf = figured[nxt[1]] if vowel_next else ""
        front = vowel_next and nf[0] in "iIeèë"
        if v == "tʃ":
            letters.append("c" if front else "ci" if vowel_next else "c'")
        elif v == "dʒ":
            letters.append("g" if front else "gi" if vowel_next else "g'")
        elif v == "ʃ":
            letters.append("sc" if front else "sci" if vowel_next else "sc'")
        elif v == "g":
            letters.append("gh" if front else "g")
        elif v == "ŋ":
            letters.append("n" if nxt and nxt[1] in ("k", "g") else "ng")
        elif v == "w" and vowel_next:
            letters.append("w")  # nieuwe: the u of nieuw opens onto the next vowel
        elif v == "j" and vowel_before and not vowel_next:
            letters.append("i")  # mooi, haai: the glide closes the vowel
        elif v == "s" and vowel_before and vowel_next:
            letters.append("ss")  # as in Lo Spagnolo: a single s would sound like rosa
        else:
            letters.append(CONS[v])
    stressed = [n for n in vowels if toks[n][2]]
    if len(vowels) > 1 and stressed:
        first, last = syllable_of(toks, stressed[0])
        letters[first] = "*" + letters[first]
        letters[last] = letters[last] + "*"
    return "".join(letters)


WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|['’-])*|[.,;:?!…]")


def assimilate(prev, word):
    """Voicing across a word boundary: ik zie -> ik sie, op vakantie -> op fakantie,
    ik ben -> ig ben (content/nl/pronunciation.md, Le parole che si legano)."""
    bare = word.lstrip("*")
    star = word[: len(word) - len(bare)]
    p = prev.rstrip("*")
    if p.endswith(VOICELESS_END) and bare[:1] in ("v", "z"):
        return prev, star + {"v": "f", "z": "s"}[bare[0]] + bare[1:]
    if bare[:1] in ("b", "d") and p[-1:] in ("k", "p", "t") and not p.endswith(("ss",)):
        tail = prev[len(p):]
        return p[:-1] + {"k": "g", "p": "b", "t": "d"}[p[-1]] + tail, word
    return prev, word


def figure(sentence):
    """A sentence -> (figured pronunciation, [])."""
    items = WORD.findall(sentence.replace("’", "'"))
    out = []
    for n, w in enumerate(items):
        if not w[0].isalpha():
            out.append(w)
            continue
        lw = w.lower()
        nxt = items[n + 1] if n + 1 < len(items) else "."
        if lw in WEAK and nxt[0].isalpha():
            sound = WEAK[lw]
        elif BASE == "en" and lw in FIX_EN:
            sound = FIX_EN[lw]
        else:
            sound = ipa(w)
        word = spell(sound)
        if out and out[-1][0].isalpha() or out and out[-1][:1] == "*":
            out[-1], word = assimilate(out[-1], word)
        if BASE == "en":
            c = last_consonant_en(out[-1]) if out else None
            if c and word.lstrip("*")[:1] == c[0]:
                out[-1] = out[-1][: -len(c)]  # is zo -> i soh, kost dat -> kos dat
        elif out and out[-1][-1:].isalpha() and out[-1][-1] not in "aeiouèëüøœ‣" \
                and word.lstrip("*")[:1] == out[-1][-1]:
            out[-1] = out[-1][:-1]  # kost dat -> kos dat: one consonant, heard once
        out.append(word)
    text = ""
    for t in out:
        text += t if t in ".,;:?!…" or not text else " " + t
    return text, []


def last_consonant_en(w):
    """The consonant an English figure ends with (ss counts as one), or None
    after a vowel sign: the h of eh, oh, the y of ay, the w of ow, ï."""
    if not w[-1:].isalpha() or w.endswith(("eh", "oh", "ay", "sh", "ch")) or w[-1] in "aeiouOëüøœïw":
        return None
    return "ss" if w.endswith("ss") else w[-1]


def met_before(path, n):
    """Words of the dialogues of the course's lessons before lesson n."""
    p = Path(path).resolve()
    repo = next((d for d in p.parents if (d / "Cargo.toml").exists()), None)
    found = {}
    if repo:
        for f in sorted((repo / "content" / "nl").glob("foundation-*.txt")):
            found.update(progression.lessons(f.read_text(encoding="utf-8")))
    for f in sorted(p.parent.glob("[0-9][0-9][0-9].txt")):
        found.update(progression.lessons(f.read_text(encoding="utf-8")))
    return progression.words(d for k, v in found.items() if k < n for d in v["dialogue"])


def new_words_only(sentence, met):
    """The figured spelling of the words not met yet, the rest left out."""
    full, _ = figure(sentence)
    items = [w for w in WORD.findall(sentence.replace("’", "'"))]
    spelled = re.sub(r"[.,;:?!…]", " ", full).split()
    words = [w for w in items if w[0].isalpha()]
    if len(words) != len(spelled):
        return None
    out, gap = [], False
    for w, s in zip(words, spelled):
        parts = w.lower().split("-")
        if w.lower() in met or (len(parts) > 1 and all(p in met for p in parts)):
            gap = True
            continue
        if gap or not out and w is not words[0]:
            out.append("…")
        out.append(s)
        met.add(w.lower())
        met.update(parts)
        gap = False
    if not out:
        return None
    if gap:
        out.append("…")
    return " ".join(out)


def same_words(sentence, it_line):
    """The English figure of the words that the Italian line `it_line` figures,
    with its "…", or None if a word of it is not one of the sentence's. A word
    the Italian writer corrected by hand is found by its closest figure."""
    global BASE
    keep = BASE
    BASE = "it"
    it_words = re.sub(r"[.,;:?!]", " ", figure(sentence)[0]).split()
    BASE = "en"
    en_words = re.sub(r"[.,;:?!]", " ", figure(sentence)[0]).split()
    BASE = keep
    if len(it_words) != len(en_words):
        return None
    out, k = [], 0
    for tok in it_line.split():
        if tok == "…":
            out.append(tok)
            continue
        bare = lambda w: w.replace("*", "").replace(LONG, "").strip(".,;:?!")
        score = [(SequenceMatcher(None, bare(tok), bare(w)).ratio(), -n) for n, w in enumerate(it_words) if n >= k]
        best, at = max(score, default=(0, 0))
        if best < 0.6:
            return None
        k = -at
        out.append(en_words[k])
        k += 1
    return " ".join(out)


def fill(path, write):
    lines = Path(path).read_text().split("\n")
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
            while BASE != "it" and i + 1 < len(lines) and lines[i + 1].startswith("numeral.pron."):
                i += 1  # the Italian figure stays first
                out.append(lines[i])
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
            elif BASE == "en" and not any(b.strip().startswith("pron.it:") for b in block):
                pass  # the Italian figures chose the lines: none there, none here
            else:
                text, _ = figure(line[2:])
                if not full and BASE == "en":
                    it_line = next(b.strip()[len("pron.it: "):] for b in block if b.strip().startswith("pron.it:"))
                    text = same_words(line[2:], it_line)
                    if text is None:
                        print(f"check by hand (the Italian figure has a word the sentence lacks): {line[2:]}")
                        text = new_words_only(line[2:], met)
                elif not full:
                    text = new_words_only(line[2:], met)
                if text is None:
                    out.extend(block)
                    i = j
                    continue
                after = ("it:",) if BASE == "it" else ("en:", "pron.it:")
                at = next((k for want in after for k, b in enumerate(block) if b.strip().startswith(want)), len(block) - 1)
                block.insert(at + 1, f"  pron.{BASE}: {text}")
                added += 1
            out.extend(block)
            i = j
            continue
        i += 1
    if write:
        Path(path).write_text("\n".join(out))
    print(f"{path}: {added} lines {'added' if write else 'to add'}")
    if not write:
        print("\n".join(out))


def in_section(lines, i, name):
    for k in range(i, -1, -1):
        l = lines[k]
        if re.match(r"^(dialogue|ex1|ex2|tasks|(sounds|notes|culture|aside)\.[a-z]+):\s*$", l) or l.startswith("== "):
            return l.strip() == name
    return False


def selfcheck():
    global BASE
    keep, bad = BASE, []
    BASE = "it"
    cases = {
        "Goedemorgen, mevrouw. Een kopje koffie, alstublieft.":
            "χudë*mor*χë, më*vrau*. ën *kop*yë *ko*fi, alstü*blift*.",
        "Het meisje zit op de fiets.": "ët *mèi*scë zIt ob dë fits.",
        "Ik zie het. We gaan op vakantie.": "Ik si hët. wë χa‣n op fa*kan*si.",
        "Sorry. Hoeveel kost dat?": "*so*ri. hu*ve‣l* kos dat?",
        "Een broodje kaas, en wat te drinken.": "ën *bro‣*cë ka‣s, èn wa të *drIn*kë.",
        "Mooi weer vandaag. Nieuw huis, nieuwe buren.":
            "mo‣i we‣r van*da‣χ*. niu hœis, *ni*wë *bü‣*rë.",
        "Eerste les": "*e‣r*stë lès",
        "Waar woont u? In Utrecht. Vier uur.": "wa‣r wo‣nt ü? In *œ*trèχt. vi‣r ü‣r.",
    }
    for BASE, table in (("it", cases), ("en", CASES_EN)):
        for s, want in table.items():
            got = figure(s)[0]
            if got != want:
                bad.append(s)
                print(f"selfcheck ({BASE}): {s!r} gives {got!r}, expected {want!r}")
    BASE = keep
    return not bad


# English readers (--base en), by the key's English section: every sign of
# its tables, then sentences with weak words and sounds joined across words.
CASES_EN = {
    # vowels: a, a‣, eh, ay, ay‣, ë, i, ee, ee‣, O, oh, oh‣, oo, oo‣, œ, ü, ü‣, ø, ø‣, eh‣
    "man": "man", "maan": "ma‣n", "bed": "beht", "zee": "zay‣", "maken": "*ma‣*kë",
    "zit": "zit", "ziet": "zeet", "vier": "vee‣r", "pot": "pOt", "koffie": "*kO*fee",
    "zo": "zoh‣", "moment": "moh*mehnt*", "goed": "χoot", "boer": "boo‣r", "bus": "bœss",
    "nu": "nü", "buren": "*bü‣*rë", "deur": "dø‣r", "neutraal": "nø*tra‣l*", "Bonaire": "boh*neh‣r*",
    "gefeliciteerd": "χëfayleessee*tay‣rt*",
    # diphthongs: ehï, œï, ow, a‣ï, oh‣ï, ooï, eew, ay‣w, üw
    "mijn": "mehïn", "huis": "hœïss", "mevrouw": "më*vrow*", "lawaai": "la*wa‣ï*", "mooi": "moh‣ï",
    "moei": "mooï", "nieuw": "neew", "leeuw": "lay‣w", "duw": "düw",
    # consonants: χ, sχ, h, y, w, v, z, s, ss, sh, ch, ng, nk, ñ, k, g (ik ben), final b, d said p, t
    "acht": "aχt", "school": "sχoh‣l", "praktisch": "*prak*teess", "jij": "yehï", "water": "*wa‣*tër",
    "kassa": "*ka*ssa", "meisje": "*mehï*shë", "station": "sta*shOn*", "broodje": "*broh‣*chë",
    "jongen": "*yOng*ë", "dank": "dank", "champagne": "sham*pa*ñë", "cola": "*koh‣*la",
    "citroen": "si*troon*", "heb": "hehp", "ik ben": "ig behn",
    # sentences: weak words, sounds joined across words
    "Goedemorgen, mevrouw. Een kopje koffie, alstublieft.":
        "χoodë*mOr*χë, më*vrow*. ën *kOp*yë *kO*fee, alstü*bleeft*.",
    "Ik zie het. We gaan op vakantie.": "ik see hët. wë χa‣n Op fa*kan*see.",
    "Een broodje kaas, en wat te drinken.": "ën *broh‣*chë ka‣ss, ehn wa të *drin*kë.",
    "Mooi weer vandaag. Het is zo.": "moh‣ï way‣r van*da‣χ*. ët i soh‣.",
}


if __name__ == "__main__":
    if "--base" in sys.argv:
        k = sys.argv.index("--base")
        BASE = sys.argv[k + 1] if k + 1 < len(sys.argv) else ""
        del sys.argv[k : k + 2]
        if BASE not in ("it", "en"):
            sys.exit("--base takes it or en")
    if "--say" in sys.argv:
        for s in sys.argv[sys.argv.index("--say") + 1 :]:
            print(figure(s)[0])
        sys.exit(0)
    if not selfcheck():
        sys.exit(1)
    for p in [a for a in sys.argv[1:] if not a.startswith("--")]:
        fill(p, "--write" in sys.argv)
