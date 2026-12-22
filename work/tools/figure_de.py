"""Figured pronunciation of German for Italian readers.

usage: python3 -I figure_de.py <lesson file>... [--write]
       python3 -I figure_de.py --say "<deutscher Satz>"
       python3 -I figure_de.py --test

Fills the missing `pron.it:` lines of Foundation lessons, following
content/de/pronunciation.md: in lessons 1–28 the whole line (and the
numeral, in every lesson), from lesson 29 only the words new in that lesson,
the rest left out ("…"), as the other courses do. Existing lines are kept,
so a hand correction survives. Without --write it prints what it would add.

The sounds are the German Wiktionary's, inflected forms included, from the
dictionary of check_de.py (its docstring says how to build it). Stress and
vowel length cannot be read off German spelling, so nothing is guessed: a
word the dictionary lacks, or has with two sounds (die Band, das Band;
übersetzen), is reported and its line gets no figure until the word is in FIX
or the line is written by hand. A compound the dictionary lacks is put
together from its parts, with the first one stressed, and printed as "built".
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_de  # noqa: E402
import progression  # noqa: E402
from figure_ru import in_section  # noqa: E402

FULL = 28  # full_figured() in src/format.rs

# Loans, names and irregular stress, in IPA: words the dictionary lacks, or has with two sounds of which one is rare,
# regional or another word (der Tag, das Tag; die Post, the Post on a forum). The word as it is written in the sentence.
FIX = {
    "Giulia": "ˈd͡ʒuːli̯a", "Luca": "ˈluːka", "Rossi": "ˈʁɔsi", "Mimi": "ˈmiːmi", "Bertha": "ˈbɛʁta", "Schilda": "ˈʃɪlda", "Anna": "ˈana", "Maria": "maˈʁiːa", "Lena": "ˈleːna", "Hans": "hans",
    "Paris": "paˈʁiːs", "Rom": "ʁoːm", "China": "ˈçiːna", "Sechs": "zɛks",
    "Kaffee": "ˈkafe", "Tee": "teː", "Eis": "aɪ̯s", "Rum": "ʁʊm", "Quark": "kvaʁk", "Burger": "ˈbœːɐ̯ɡɐ", "Cafeteria": "kafeteˈʁiːa",
    "Garage": "ɡaˈʁaːʒə", "Garagen": "ɡaˈʁaːʒən", "Service": "ˈsœːɐ̯vɪs", "Job": "d͡ʒɔp", "Star": "ʃtaːɐ̯", "Uni": "ˈʊni", "Tunnel": "ˈtʊnl̩", "Orange": "oˈʁɑ̃ːʒə",
    "Bus": "bʊs", "Boot": "boːt", "Rad": "ʁaːt", "Post": "pɔst", "Tag": "taːk", "Art": "aːɐ̯t", "Gang": "ɡaŋ", "Lob": "loːp", "Funk": "fʊŋk",
    "Papa": "ˈpapa", "Lachen": "ˈlaxn̩", "Hochzeit": "ˈhɔxˌt͡saɪ̯t", "Hochzeiten": "ˈhɔxˌt͡saɪ̯tn̩", "Geduld": "ɡəˈdʊlt", "Besitz": "bəˈzɪt͡s",
    "Abteilung": "apˈtaɪ̯lʊŋ", "Unterlagen": "ˈʊntɐlaːɡn̩", "Roman": "ʁoˈmaːn", "Humor": "huˈmoːɐ̯", "Kredit": "kʁeˈdiːt",
    "Kanton": "kanˈtoːn", "Parole": "paˈʁoːlə", "Göttin": "ˈɡœtɪn", "Folien": "ˈfoːli̯ən", "Male": "ˈmaːlə", "Hexen": "ˈhɛksn̩", "August": "aʊ̯ˈɡʊst",
    "so": "zoː", "fast": "fast", "egal": "eˈɡaːl", "hi": "haɪ̯", "vorn": "fɔʁn", "modern": "moˈdɛʁn", "trotzdem": "ˈtʁɔt͡sdeːm",
    "offenbar": "ˈɔfn̩baːɐ̯", "hinzu": "hɪnˈt͡suː", "naja": "naˈjaː", "hierher": "ˈhiːɐ̯heːɐ̯", "demnach": "ˈdeːmnaːx", "eiskalt": "ˈaɪ̯skalt",
    "irgendwo": "ɪʁɡn̩tˈvoː", "irgendwer": "ɪʁɡn̩tˈveːɐ̯", "irgendwann": "ɪʁɡn̩tˈvan", "irgendwie": "ɪʁɡn̩tˈviː", "irgendwas": "ɪʁɡn̩tˈvas", "irgendein": "ɪʁɡn̩tˈʔaɪ̯n",
    "irgendeine": "ɪʁɡn̩tˈʔaɪ̯nə", "irgendeinen": "ɪʁɡn̩tˈʔaɪ̯nən", "irgendeinem": "ɪʁɡn̩tˈʔaɪ̯nəm", "irgendeiner": "ɪʁɡn̩tˈʔaɪ̯nɐ",
    "tun": "tuːn", "kosten": "ˈkɔstn̩", "kostet": "ˈkɔstət", "koste": "ˈkɔstə", "handeln": "ˈhandl̩n", "raten": "ˈʁaːtn̩", "rate": "ˈʁaːtə",
    "sucht": "zuːxt", "suchte": "ˈzuːxtə", "verbracht": "fɛɐ̯ˈbʁaxt", "beachten": "bəˈʔaxtn̩", "beachtet": "bəˈʔaxtət",
    "dreieinhalb": "dʁaɪ̯ʔaɪ̯nˈhalp", "Werde": "ˈveːɐ̯də",
    "eurem": "ˈɔɪ̯ʁəm", "zurecht": "t͡suˈʁɛçt", "umziehen": "ˈʊmˌt͡siːən", "ausschalten": "ˈaʊ̯sˌʃaltn̩", "durchgehen": "ˈdʊʁçˌɡeːən", "umgeben": "ʊmˈɡeːbn̩",
}
# Verbs whose prefix is stressed only in a rare sense (übersetzen, to ferry): the usual one is taken.
INSEPARABLE = re.compile("(?:über(?:setz|leg|nacht|seh|sieh|sah|geb|gib|gab|nehm|nimm|nahm|nomm|lass|läss|ließ|fall|fäll|fiel|steh|stand)"
                         "|unter(?:halt|hält|hielt|stütz|nehm|nimm|nahm|nomm)|wiederhol)", re.I)
# Written short, said in full.
SPOKEN = {"z. B.": "zum Beispiel", "d. h.": "das heißt", "usw.": "und so weiter", "Dr.": "Doktor", "Nr.": "Nummer", "ca.": "circa"}

# The signs are those of the app's other Italian keys: the stressed syllable in bold
# (*...*), ‣ after a long vowel, ë for the weak e, è for the open one, ü and ø
# (French, Dutch), χ, š, ž, c/ci/c' and ts (Russian), y and z (English, Dutch), ⁿ for
# the nasal vowels of French words. ç, for the sound of ich, is the only new one.
VOWELS = {
    "aɪ̯": "ai", "aʊ̯": "au", "ɔɪ̯": "oi", "ɔʏ̯": "oi", "ʊɪ̯": "ui", "uɪ̯": "ui", "ɛɪ̯": "ei", "eɪ̯": "ei", "ɔʊ̯": "ou", "oʊ̯": "ou",
    "ɑ̃": "aⁿ", "ã": "aⁿ", "ɛ̃": "èⁿ", "ɔ̃": "oⁿ", "õ": "oⁿ", "œ̃": "øⁿ",
    "a": "a", "ɑ": "a", "ʌ": "a", "ɐ": "a", "ɛ": "è", "æ": "è", "e": "e", "ə": "ë", "i": "i", "ɪ": "i",
    "o": "o", "ɔ": "o", "ɒ": "o", "u": "u", "ʊ": "u", "y": "ü", "ʏ": "ü", "ø": "ø", "œ": "ø",
}
# a vowel that is not a syllable of its own: Familie, Linguist, Etui
GLIDES = {"i̯": "y", "ɪ̯": "y", "u̯": "u", "ʊ̯": "u", "y̯": "ü", "o̯": "o"}
CONSONANTS = {
    "ʧ": "c", "ʤ": "g", "ʦ": "ts", "P": "pf", "b": "b", "d": "d", "f": "f", "ɡ": "g", "h": "h", "j": "y", "k": "k", "l": "l", "ɫ": "l",
    "m": "m", "ɱ": "m", "n": "n", "ŋ": "ng", "ɲ": "gn", "p": "p", "ʁ": "r", "r": "r", "ʀ": "r", "ɹ": "r", "ɾ": "r", "R": "r", "s": "s", "z": "z",
    "ʃ": "š", "ʒ": "ž", "t": "t", "v": "v", "ʋ": "v", "w": "w", "x": "χ", "χ": "χ", "ç": "ç", "θ": "θ", "ð": "dh",
}
LONG = "‣"
# The groups a syllable starts with, for the bold; any one consonant but ŋ starts one too.
ONSETS = {a + b for a in "pbkɡf" for b in "lʁ"} | {"tʁ", "dʁ", "vʁ", "kn", "ɡn", "kv", "ʦv"} | \
    {"ʃ" + c for c in "lmnptvʁ"} | {"ʃpʁ", "ʃtʁ", "ʃpl"}

TENS = re.compile("(ein|zwei|drei|vier|fünf|sechs|sieben|acht|neun)und((?:zwan|vier|fünf|sech|sieb|acht|neun)zig.*|dreißig.*)", re.I)

DICT = None  # check_de.Dictionary, opened at the first word


def sounds(ipa):
    """IPA -> [(kind, sound, long)] with kinds v (vowel), g (glide), c (consonant), ' (stress) and | (a syllable starts)."""
    if "ˈ" not in ipa and len(re.findall("[aeiouyæøœɑɒɔɛɪʊʏ](?!\u032f)", ipa)) == 1:
        ipa = "ˈ" + ipa  # its only full vowel is the stressed one (ließen)
    s = re.sub(r"\([^)]*\)|[\u0325\u030a\u031a\u032a\u033a\u031d\u031eʰˑ]", "", ipa)
    for a, b in (("t͡ʃ", "ʧ"), ("d͡ʒ", "ʤ"), ("t͡s", "ʦ"), ("p͡f", "P"), ("͡", ""), ("g", "ɡ"), ("ɐ̯", "R"),
                 ("l̩", "əl"), ("n̩", "ən"), ("ŋ̍", "ən"), ("ŋ̩", "ən"), ("ʁ̩", "əʁ"),
                 ("m̩", "əm")):
        s = s.replace(a, b)
    out, i = [], 0
    while i < len(s):
        if s[i] in "ˈˌʔ.‿ ":
            out.append(("'" if s[i] == "ˈ" else "|", "", False))
            i += 1
            continue
        for kind, table in (("v", VOWELS), ("g", GLIDES), ("c", CONSONANTS)):
            c = next((c for c in table if s.startswith(c, i) and s[i + len(c):i + len(c) + 1] != "\u032f"), None)
            if c:
                i += len(c)
                long = s[i:i + 1] == "ː"
                out.append((kind, c, long))
                i += long
                break
        else:
            raise ValueError(f"no sign for {s[i]!r} in [{ipa}]")
    return out


def spell(ipa):
    """One word's IPA -> its figure, by content/de/pronunciation.md. ValueError when it cannot be written."""
    toks = sounds(ipa)
    marks = [k for k, t in enumerate(toks) if t[0] == "'"]
    vowels = [k for k, t in enumerate(toks) if t[0] == "v"]
    if len(vowels) > 1 and len(marks) != 1:
        raise ValueError(f"{'no' if not marks else 'two'} main stress{'es' if marks else ''} in [{ipa}]")
    real = [k for k, t in enumerate(toks) if t[0] in "vgc"]
    letters = {}
    for n, k in enumerate(real):
        kind, c, long = toks[k]
        before = toks[real[n - 1]] if n else None
        after = toks[real[n + 1]] if n + 1 < len(real) else None
        next_letter = VOWELS[after[1]][0] if after and after[0] == "v" else ""
        vowel_after = after and after[0] in "vg"
        if kind == "v":
            f = VOWELS[c]
            f += LONG if long and f[-1] != "ⁿ" else ""
        elif kind == "g":
            f = GLIDES[c]
        elif c == "R":  # the r after a vowel: a dark a after a long one (hier), but Jahr keeps its r
            f = "a" if before and before[2] and VOWELS[before[1]] != "a" else "r"
        elif c == "ʧ" or c == "ʤ":
            f = CONSONANTS[c] + ("" if next_letter and next_letter in "eèëi" else "i" if vowel_after else "'")
        elif c == "ɡ" and next_letter and next_letter in "eèëi":
            f = "gh"
        elif c == "ŋ" and after and after[1] in ("k", "ɡ"):
            f = "n" if after[1] == "k" else "ng"
        elif c == "s" and before and before[0] == "v" and vowel_after:
            f = "ss"  # one s between vowels reads as in rosa
        else:
            f = CONSONANTS[c]
        letters[k] = f
    if len(vowels) < 2:
        return "".join(letters[k] for k in real)
    # The bold runs from the stress mark to where the next syllable starts.
    start = marks[0]
    stressed = next(k for k in vowels if k > start)
    later = next((k for k in vowels if k > stressed), None)
    end = len(toks)
    if later is not None:
        edge = next((k for k in range(stressed, later) if toks[k][0] in "|'"), None)
        group = [k for k in range(stressed + 1, later) if toks[k][0] in "cg"]
        size = next((n for n in (3, 2, 1) if len(group) >= n and ("".join(toks[k][1] for k in group[-n:]) in ONSETS
                                                                 or n == 1 and toks[group[-1]][1] not in ("ŋ", "R"))), 0)
        if group and toks[group[-1]][0] == "g":  # fa*mi‣*lyë: the glide goes with the consonant before it
            size = min(2, len(group))
        end = edge if edge is not None else group[-size] if size else later
    text = "".join(("*" if k == start else "") + letters.get(k, "") + ("*" if k == end - 1 else "") for k in range(len(toks)))
    if end - 1 <= start:
        raise ValueError(f"no stressed syllable in [{ipa}]")
    return text


def candidates(word, start):
    """The IPA sounds the dictionary gives a word as it is written there (at the start of a sentence a capital may
    hide a small letter)."""
    def said(w):
        e = DICT.get(w) or {}
        out = [FIX[w]] if w in FIX else e.get("i", []) + e.get("j", [])
        if INSEPARABLE.match(w) and len(out) > 1:
            out = [i for i in out if i[0] != "ˈ"]
        # haben is [ˈhaːbm̩] too: the ending is written -ën, but -ëm in großem
        return [i if w.endswith("m") else i.replace("m̩", "n̩") for i in out]

    if word[0].islower():
        return said(word) or said(word.capitalize())
    small = word[0].lower() + word[1:]
    if word.lower() in check_de.FORMAL or start and (small in FIX or "o" in check_de.kinds(DICT, small)) and word not in FIX:
        return said(small)
    return said(word) + (said(small) if start else []) or said(small)


def ipa_of(word, start, built):
    """A word's IPA, by the dictionary, else put together from its parts. ValueError says why there is none."""
    m = re.fullmatch(r"(.+)['’](s?)", word)
    if m:  # geht’s, hab’
        return ipa_of(m[1], start, built) + m[2]
    m = TENS.fullmatch(word)
    if m:  # the dictionary stresses now the unit, now the tens; most often the tens, so all of them here
        return ipa_of(m[1].lower(), False, built).replace("ˈ", "") + "ʊnt" + ipa_of(m[2], False, built)
    found = {}
    for i in candidates(word, start):
        try:
            found.setdefault(spell(i), i)
        except ValueError as e:
            found.setdefault("", f"{word!r}: {e}")
    good = [f for f in found if f]
    if len(good) == 1:
        return found[good[0]]
    if good:
        raise ValueError(f"{word!r} has {len(good)} sounds: {', '.join(f'{f} [{found[f]}]' for f in good)}")
    # A compound: the first part keeps its stress, the last gets none.
    made = {}
    if "-" in word:
        ways = [(word.partition("-")[0], "", word.partition("-")[2])]
    elif word[0].isupper():
        ways = check_de.split(DICT, word)
        # «Sommerkurs» is not «Som» + «Merkurs»
        ways = [x for x in ways if min(len(x[0]), len(x[2])) > 3] or ways
    else:
        ways = []
    for first, link, last in ways:
        try:
            whole = ipa_of(first if DICT.get(first) else first.lower(), False, built) + link + "ˌ" + ipa_of(last, False, built).replace("ˈ", "")
            if "ˈ" not in whole:  # a first part of one syllable carries the stress
                whole = "ˈ" + whole
            made.setdefault(spell(whole), (whole, first, link, last))
        except ValueError:
            continue
    if len(made) == 1:
        f, (whole, first, link, last) = next(iter(made.items()))
        built[word] = f"{f} = {first} +{' s +' if link else ''} {last}"
        return whole
    if made:
        raise ValueError(f"{word!r} can be split in {len(made)} ways: {', '.join(made)}")
    raise ValueError(found.get("") or f"{word!r} is not in the dictionary")


WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|['’-](?=[^\W\d_]))*(?:['’](?!\w))?|\d+(?:[.,]\d+)*|[.,;:?!…]")


def figure(sentence):
    """A sentence -> (figured pronunciation, problems, [(word, figure)], {compound: how it was put together})."""
    global DICT
    DICT = DICT or check_de.Dictionary()
    for short, full in SPOKEN.items():
        sentence = re.sub(rf"(?<!\w){re.escape(short)}", full, sentence)  # not the end of «Luca.»
    parts, problems, pairs, built = [], [], [], {}
    start = True
    for t in WORD.findall(sentence):
        if t[0].isalpha():
            try:
                f = spell(ipa_of(t, start, built))
            except ValueError as e:
                problems.append(str(e))
                f = t
            pairs.append((t, f))
            t = f
            start = False
        elif not t[0].isdigit():
            start = t != ","
            parts[-1:] = [parts[-1] + t] if parts else []
            continue
        parts.append(t)
    return " ".join(parts), problems, pairs, built


def met_before(path, n):
    """Words of the dialogues of the course's lessons before lesson n."""
    p = Path(path).resolve()
    repo = next((d for d in p.parents if (d / "Cargo.toml").exists()), None)
    found = {}
    if repo:
        for f in sorted((repo / "content" / "de").glob("foundation-*.txt")):
            found.update(progression.lessons(f.read_text(encoding="utf-8")))
    for f in sorted(p.parent.glob("[0-9][0-9][0-9].txt")):
        found.update(progression.lessons(f.read_text(encoding="utf-8")))
    return progression.words(d for k, v in found.items() if k < n for d in v["dialogue"])


def word_parts(w):
    return re.sub(r"['’]s?$", "", w.lower()).split("-")


def new_words_only(pairs, met):
    """The figures of the words not met yet, the rest left out ("…")."""
    out, gap = [], False
    for k, (word, f) in enumerate(pairs):
        if all(p in met for p in word_parts(word)):
            gap = True
            continue
        if gap:
            out.append("…")
        out.append(f)
        met.update(word_parts(word))
        gap = False
    return " ".join(out + ["…"] * gap) if out else None


def fill(path, write):
    lines = Path(path).read_text(encoding="utf-8").split("\n")
    out, lesson, early, added, revision, met, bad, made = [], 0, False, 0, False, set(), 0, {}

    def figured(sentence):
        """The figure, or None when a word stops it (it is then reported)."""
        nonlocal bad
        text, problems, pairs, built = figure(sentence)
        made.update(built)
        if problems:
            bad += 1
            print(f"{path}: lesson {lesson}: {'; '.join(problems)}: {sentence}")
            return None, pairs
        return text, pairs

    i = 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        m = re.match(r"^== (\d+) (A1|A2|B1|B2|C1|C2)", line)
        if m:
            lesson, early, revision = int(m[1]), m[2][0] in "AB", False
            met = met_before(path, lesson) if lesson > FULL else set()
        # After lesson 28 a revision dialogue has no new word and no pron line.
        if line.strip() == "kind: revision":
            revision = True
        if early and line.startswith("numeral: ") and not any(l.startswith("numeral.pron.it:") for l in lines[i:i + 3]):
            text, _ = figured(line[len("numeral: "):])
            if text:
                out.append(f"numeral.pron.it: {text}")
                added += 1
        if early and line.startswith("- ") and in_section(lines, i - 1, "dialogue:") and not (revision and lesson > FULL):
            block = []
            while i < len(lines) and lines[i].startswith("  "):
                block.append(lines[i])
                i += 1
            if any(b.strip().startswith("pron.it:") for b in block):
                # A line figured on an earlier run still counts as met.
                met.update(p for w in WORD.findall(line[2:]) if w[0].isalpha() for p in word_parts(w))
            else:
                text, pairs = figured(line[2:])
                if text and lesson > FULL:
                    text = new_words_only(pairs, met)
                if text:
                    at = next((k for k, b in enumerate(block) if b.strip().startswith("it:")), len(block) - 1)
                    block.insert(at + 1, f"  pron.it: {text}")
                    added += 1
            out.extend(block)
    for w, how in made.items():
        print(f"{path}: built: {w}: {how}")
    if write:
        Path(path).write_text("\n".join(out), encoding="utf-8")
    print(f"{path}: {added} lines {'added' if write else 'to add'}" + (f", {bad} lines need a word in FIX or a figure by hand" if bad else ""))
    if not write:
        print("\n".join(out))
    return bad == 0


KEY = Path(__file__).resolve().parents[2] / "content/de/pronunciation.md"
CASES = {
    "Hallo! Ich heiße Jonas. Und du?": "*ha*lo! iç *hai*ssë *yo‣*nas. unt du‣?",
    "Ich bin Giulia. Ich komme aus Italien.": "iç bin *giu‣*lya. iç *ko*më aus i*ta‣*lyën.",
    "Wie geht es Ihnen? – Danke, gut.": "vi‣ ghe‣t ès *i‣*nën? *dan*kë, gu‣t.",
    "Geht’s dir gut? Ich hab’ keine Zeit.": "ghe‣ts di‣a gu‣t? iç ha‣p *kai*në tsait.",
    "Die Tür ist offen.": "di‣ tü‣a ist *o*fën.", "Er ruft um 8 Uhr an.": "e‣a ru‣ft um 8 u‣a an.", "Ich heiße Luca.": "iç *hai*ssë *lu‣*ka.",
    "Dr. Weber, z. B.": "*dok*to‣a *ve‣*ba, tsum *bai*špi‣l",
    # numerals, one stress for all of them; a compound the dictionary lacks; a word whose only full vowel is stressed
    "Einundzwanzigste Lektion": "ainunt*tsvan*tsiçstë lèk*tsyo‣n*", "Neunundneunzigste Lektion": "noinunt*noin*tsiçstë lèk*tsyo‣n*",
    "Kaffeehauskultur": "ka*fe‣*hauskultu‣a", "ließen": "*li‣*ssën",
    "Wir übersetzen, ihr unterhaltet euch.": "vi‣a ü‣ba*zè*tsën, i‣a unta*hal*tët oiç.",
}


def selfcheck():
    """The sentences above, and every «word → figure» of the key: the key and the tool cannot differ."""
    text = " ".join(KEY.read_text(encoding="utf-8").split())
    cases = dict(CASES)
    for w, f in re.findall(r"([\w’'-]+(?: [\w’'-]+)*) → (\*?[^\s(),.;:|]+(?: [^\s(),.;:|]+)*?)(?=[\s]*(?:[(),.;:|]| e | ma | non ))", text):
        n = len(f.split())
        cases.setdefault(" ".join(w.split()[-n:]), f)
    bad = 0
    for s, want in cases.items():
        got, problems, *_ = figure(s)
        if got != want or problems:
            bad += 1
            print(f"{s!r} gives {got!r}{' ' + str(problems) if problems else ''}, expected {want!r}")
    # What the spelling cannot tell is refused: two sounds, no entry, two stresses.
    for s, why in (("Die Band spielt.", "has 2 sounds"), ("Das Quiddelfix", "not in the dictionary"), ("Kinderleicht!", "two main stresses")):
        problems = figure(s)[1]
        if len(problems) != 1 or why not in problems[0]:
            bad += 1
            print(f"{s!r} gives {problems}")
    if len(cases) < 150:
        bad += 1
        print(f"only {len(cases)} examples read from {KEY.name}")
    print(f"selfcheck: {len(cases) + 3 - bad} of {len(cases) + 3} pass")
    return bad == 0


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(0 if selfcheck() else 1)
    if "--say" in sys.argv:
        ok = True
        for s in sys.argv[sys.argv.index("--say") + 1:]:
            text, problems, _, built = figure(s)
            print(text)
            for p in problems + [f"built: {w}: {how}" for w, how in built.items()]:
                ok = ok and p not in problems
                print(p, file=sys.stderr)
        sys.exit(0 if ok else 1)
    if not selfcheck():
        sys.exit(1)
    ok = all([fill(p, "--write" in sys.argv) for p in sys.argv[1:] if not p.startswith("--")])
    sys.exit(0 if ok else 1)
