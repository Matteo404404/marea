"""Figured pronunciation of Russian for Italian readers.

usage: python3 -I figure_ru.py <lesson file>... [--write]
       python3 -I figure_ru.py --say "<frase russa>"
       python3 -I figure_ru.py --test

Fills the missing `pron.it:` lines of Foundation lessons, following
content/ru/pronunciation.md: in lessons 1–28 the whole line (and the
numeral, in every lesson), from lesson 29 only the words new in that lesson,
the rest left out ("…"), as the other courses do. Existing lines are kept,
so a hand correction survives. Without --write it prints what it would add.

The sounds come from the Russian text itself, by the key's rules: every word
of two or more syllables carries its stress (U+0301 on the stressed vowel, or
ё; content/FORMAT.md, "Russian"). Stress cannot be guessed, so a word without
it is reported and its line gets no figure until the mark is added.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import progression  # noqa: E402

FULL = 28  # full_figured() in src/format.rs
ACUTE = "\u0301"
VOWELS = "аеёиоуыэюя"
DEVOICE = dict(zip("бвгджз", "пфктшс"))
VOICE = {v: k for k, v in DEVOICE.items()}
VOICELESS = set("пфктшсхцчщ")
HARD = set("жшц")  # always hard
SOFT = set("чщ")  # always soft
LATIN = {
    "б": "b", "в": "v", "г": "g", "д": "d", "ж": "ž", "з": "z", "к": "k", "л": "l",
    "м": "m", "н": "n", "п": "p", "р": "r", "с": "s", "т": "t", "ф": "f", "х": "χ",
    "ц": "ts", "ч": "c", "ш": "š", "щ": "sc", "й": "i",
}
# Words said with the next one (prepositions, не, ни) or the one before (ли, же, бы):
# one figured word, as Assimil joins them ("в теа́тре" ftiatri). Never marked.
PROCLITICS = {
    "в", "во", "к", "ко", "с", "со", "у", "о", "об", "обо", "от", "ото", "до", "из", "изо",
    "за", "на", "по", "под", "подо", "над", "при", "про", "без", "безо", "не", "ни",
    "изза", "изпод",
}
ENCLITICS = {"ли", "же", "ж", "бы", "б"}
# Spelt one way, said another; э marks a hard consonant before е in loanwords.
SAID = {
    "что": "што", "чтобы": "штобы", "ничто": "ништо", "конечно": "конешно",
    "скучно": "скушно", "нарочно": "нарошно", "пожалуйста": "пожалста",
    "сегодня": "севодня", "сегодняшний": "севодняшний", "здравствуй": "здраствуй",
    "здравствуйте": "здраствуйте", "кофе": "кофэ", "кафе": "кафэ", "отель": "отэль",
    "тест": "тэст", "интернет": "интэрнэт", "компьютер": "компьютэр", "модель": "модэль",
}
# Words in -ого/-его whose г is a г (not the genitive ending, said в).
G_STAYS = {"много", "немного", "строго", "дорого", "недорого", "убого", "ого"}
WORD = re.compile(rf"[^\W\d_](?:[^\W\d_]|{ACUTE}|-(?=[^\W\d_]))*|\d+|[.,;:?!…]")


def bare(w):
    return w.replace(ACUTE, "").replace("-", "").lower()


def vowels(w):
    return sum(c in VOWELS for c in w.lower())


def said(w):
    """The word's letters as said: the spellings of SAID, -ого/-его with в,
    -тся/-ться as ца. The stress mark stays on its vowel."""
    w = w.lower().replace("-", "")
    b = bare(w)
    if b in SAID:
        at = next((vowels(w[:k]) for k, c in enumerate(w) if c == ACUTE), None)
        w = SAID[b]
        if at is not None:  # the mark back on the same vowel
            k = [i for i, c in enumerate(w) if c in VOWELS][at - 1]
            w = w[: k + 1] + ACUTE + w[k + 1 :]
    if b not in G_STAYS and len(b) >= 3:
        w = re.sub(rf"([ое]{ACUTE}?)г(о{ACUTE}?)$", r"\1в\2", w)
    return re.sub(r"ть?ся$", "ца", w)


def check(word):
    """Why the word cannot be figured, or None."""
    b = bare(word)
    if word.count(ACUTE) > 1:
        return f"two stress marks in {word!r}"
    if any(c == ACUTE and (k == 0 or word[k - 1].lower() not in VOWELS) for k, c in enumerate(word)):
        return f"a stress mark not on a vowel in {word!r}"
    if b in PROCLITICS or b in ENCLITICS:
        return None
    if vowels(b) >= 2 and ACUTE not in word and "ё" not in b:
        return f"no stress mark on {word!r}"
    return None


def figure_group(words):
    """Words said as one (proclitics, one word, enclitics) -> figured word."""
    forms = [said(w) for w in words]
    # Without a mark or ё, the stress is on the one vowel of the word that is
    # not a clitic (checked before: it has one), else on the group's first.
    if not any(ACUTE in f or "ё" in f for f in forms):
        k = next((k for k, w in enumerate(words) if bare(w) not in PROCLITICS | ENCLITICS and vowels(w)), None)
        k = next((k for k, f in enumerate(forms) if vowels(f)), None) if k is None else k
        if k is not None:
            v = next(i for i, c in enumerate(forms[k]) if c in VOWELS)
            forms[k] = forms[k][: v + 1] + ACUTE + forms[k][v + 1 :]
    s = "|".join(forms)
    s = re.sub(r"[сзж]\|?ч", lambda m: ("|" if "|" in m.group() else "") + "щ", s)
    for a, b in (("стн", "сн"), ("здн", "зн"), ("вств", "ств"), ("лнц", "нц"), ("рдц", "рц"), ("стл", "сл"), ("гк", "хк"), ("гч", "хч"), ("дц", "ц"), ("тц", "ц")):
        s = s.replace(a, b)
    letters, start, marked = [], [], []
    new = True
    for c in s:
        if c == "|":
            new = True
        elif c == ACUTE:
            marked.append(len(letters) - 1)
        else:
            letters.append(c)
            start.append(new)
            new = False
    # A double consonant before another consonant or at the end is said once (ру́сский).
    for i in reversed(range(len(letters) - 1)):
        if letters[i] == letters[i + 1] and letters[i] in LATIN and (i + 2 == len(letters) or letters[i + 2] not in VOWELS):
            del letters[i], start[i]
            marked = [m - 1 if m > i else m for m in marked]
    n = len(letters)
    vow = [i for i, c in enumerate(letters) if c in VOWELS]
    if not all(c in VOWELS or c in LATIN or c in "ьъ" for c in letters):
        return "".join(letters)  # not Russian (a name in Latin letters): as written
    stress = marked[0] if marked else next((i for i in vow if letters[i] == "ё"), None)

    # Voicing, right to left: final devoicing, then each obstruent takes the
    # voice of the one after it (в gives none).
    snd = letters[:]
    after = "end"
    for i in reversed(range(n)):
        c = snd[i]
        if c in "ьъ":
            continue
        if c in VOWELS or c in "лмнрй":
            after = "son"
        elif c in DEVOICE:
            if after in ("end", "vl"):
                snd[i], after = DEVOICE[c], "vl"
            else:
                after = "son" if c == "в" else "vd"
        elif c in VOICELESS:
            if after == "vd" and c in VOICE:
                snd[i] = VOICE[c]
            else:
                after = "vl"

    out = []
    for i, c in enumerate(letters):
        prev = letters[i - 1] if i else ""
        nxt = letters[i + 1] if i + 1 < n and not start[i + 1] else ""
        nxt2 = letters[i + 2] if i + 2 < n and not start[i + 2] and nxt else ""
        last = i == n - 1
        stressed = i == stress
        if c == "ь":
            out.append("" if prev in HARD | SOFT else "'")
        elif c == "ъ":
            out.append("")
        elif c not in VOWELS:
            x = snd[i]
            t = LATIN[x]
            if x == "г" and (nxt in "еёиюяьн" and nxt or nxt == "л" and nxt2 and nxt2 in "еёиюя"):
                t = "gh"  # as in ghiro: g + e, i is never the g of gelato
            elif x == "с" and prev in VOWELS and prev and nxt and nxt in VOWELS:
                t = "ss"  # one s between vowels reads as in rosa
            elif x in SOFT and not (nxt and nxt in VOWELS):
                t += "'"
            out.append(t)
        else:
            if not prev or start[i] and c != "и":
                ctx = "start"
            elif start[i]:
                ctx = "hard"  # в Ита́лии: и after a hard consonant is ы
            elif prev in VOWELS or prev in "ьъ":
                ctx = "start"
            elif prev in HARD or prev == "й":
                ctx = "hard"
            elif prev in SOFT:
                ctx = "soft"
            else:
                ctx = "cons"
            weak = "ia" if last else "i"  # unstressed я, final or not
            if c == "а":
                t = "a" if ctx != "soft" else ("ia" if stressed else weak)
            elif c == "о":
                t = ("o" if stressed else "a") if ctx != "soft" else ("io" if stressed else "i")
            elif c == "у":
                t = "iu" if ctx == "soft" else "u"
            elif c == "ы":
                t = "y"
            elif c == "э":
                t = "e"
            elif c == "и":
                t = "y" if ctx == "hard" and prev != "й" else "i"
            elif c == "е":
                t = {
                    "cons": "ie" if stressed else "i",
                    "start": "ie" if stressed or last else "i",
                    "hard": "e" if stressed or last else "y",
                    "soft": "e" if stressed else "i",
                }[ctx]
            elif c == "ё":
                t = "o" if ctx == "hard" else "io"
            elif c == "я":
                t = "a" if ctx == "hard" else ("ia" if stressed else weak)
            else:  # ю
                t = "u" if ctx == "hard" else "iu"
            out.append(t)

    if len(vow) < 2 or stress is None:
        return "".join(out)
    # The stressed syllable in bold, split as Italian splits syllables: one
    # consonant goes with the vowel after it, and so do s + consonant and
    # consonant + l or r (*ie*sli, *do*bryi); the start of the word goes with
    # the first vowel.
    real = lambda a, b: [k for k in range(a, b) if letters[k] not in "ьъ"]

    def onset(cl):
        k = len(cl) - 1
        if k >= 1 and letters[cl[k]] in "лр" and letters[cl[k - 1]] not in "лрмнй" and cl[k] - cl[k - 1] == 1:
            k -= 1
        if k >= 1 and letters[cl[k - 1]] in "сз" and letters[cl[k]] not in "сз" and cl[k] - cl[k - 1] == 1:
            k -= 1
        return cl[k]

    before = [v for v in vow if v < stress]
    cl = real(before[-1] + 1, stress) if before else []
    lo = 0 if not before else onset(cl) if cl else stress
    later = [v for v in vow if v > stress]
    cons = real(stress + 1, later[0]) if later else []
    hi = n - 1 if not later else onset(cons) - 1 if cons else stress
    return "".join(out[:lo]) + "*" + "".join(out[lo : hi + 1]) + "*" + "".join(out[hi + 1 :])


def groups(sentence):
    """[(words, problem or None)] and punctuation, in order: proclitics go with
    the next word, enclitics with the one before."""
    items = WORD.findall(sentence.replace("’", "'"))
    out, pending = [], []
    for t in items:
        if not t[0].isalpha():
            if pending:
                out.append(pending)
                pending = []
            out.append(t)
            continue
        b = bare(t)
        if b in PROCLITICS:
            pending.append(t)
        elif b in ENCLITICS and not pending and out and isinstance(out[-1], list):
            out[-1].append(t)
        else:
            out.append(pending + [t])
            pending = []
    if pending:
        out.append(pending)
    return out


def figure(sentence):
    """A sentence -> (figured pronunciation, problems, [(words, figured)])."""
    parts, problems, pairs = [], [], []
    for g in groups(sentence):
        if isinstance(g, str):
            parts.append(g)
            continue
        if g[0].isdigit():
            parts.append(g[0])
            continue
        stressed_clitic = any(ACUTE in w for w in g if bare(w) in PROCLITICS)
        for w in g:
            why = check(w)
            if why and not (why.startswith("no stress") and stressed_clitic):
                problems.append(why)
        f = figure_group(g)
        parts.append(f)
        pairs.append((g, f))
    text = ""
    for t in parts:
        text += t if t in ".,;:?!…" or not text else " " + t
    return text, problems, pairs


def met_before(path, n):
    """Words of the dialogues of the course's lessons before lesson n."""
    p = Path(path).resolve()
    repo = next((d for d in p.parents if (d / "Cargo.toml").exists()), None)
    found = {}
    if repo:
        for f in sorted((repo / "content" / "ru").glob("foundation-*.txt")):
            found.update(progression.lessons(f.read_text(encoding="utf-8")))
    for f in sorted(p.parent.glob("[0-9][0-9][0-9].txt")):
        found.update(progression.lessons(f.read_text(encoding="utf-8")))
    return progression.words(d for k, v in found.items() if k < n for d in v["dialogue"])


def new_words_only(sentence, met):
    """The figured groups with a word not met yet, the rest left out ("…")."""
    _, _, pairs = figure(sentence)
    out, gap = [], False
    for k, (words, f) in enumerate(pairs):
        parts = [p.lower() for w in words for p in w.replace(ACUTE, "").split("-") if bare(p) not in PROCLITICS | ENCLITICS]
        if all(p in met for p in parts):
            gap = True
            continue
        if gap or not out and k > 0:
            out.append("…")
        out.append(f)
        met.update(parts)
        gap = False
    if not out:
        return None
    if gap:
        out.append("…")
    return " ".join(out)


def fill(path, write):
    lines = Path(path).read_text().split("\n")
    out, level, lesson, added, revision, met, bad = [], None, 0, 0, False, set(), 0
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
        if early and line.startswith("numeral: ") and not any(l.startswith("numeral.pron.it:") for l in lines[i + 1 : i + 4]):
            text, problems, _ = figure(line[len("numeral: "):])
            if problems:
                bad += 1
                print(f"{path}: lesson {lesson}: {'; '.join(problems)}")
            else:
                out.append(f"numeral.pron.it: {text}")
                added += 1
        if early and line.startswith("- ") and in_section(lines, i, "dialogue:") and not (revision and not full):
            j = i + 1
            block = []
            while j < len(lines) and lines[j].startswith("  "):
                block.append(lines[j])
                j += 1
            if any(b.strip().startswith("pron.it:") for b in block):
                # A line figured on an earlier run still counts as met.
                met.update(p.lower() for w in WORD.findall(line[2:]) if w[0].isalpha() for p in w.replace(ACUTE, "").split("-"))
            else:
                text, problems, _ = figure(line[2:])
                if problems:
                    bad += 1
                    print(f"{path}: lesson {lesson}: {'; '.join(problems)}: {line[2:]}")
                    text = None
                elif not full:
                    text = new_words_only(line[2:], met)
                if text is not None:
                    at = next((k for k, b in enumerate(block) if b.strip().startswith("it:")), len(block) - 1)
                    block.insert(at + 1, f"  pron.it: {text}")
                    added += 1
            out.extend(block)
            i = j
            continue
        i += 1
    if write:
        Path(path).write_text("\n".join(out))
    print(f"{path}: {added} lines {'added' if write else 'to add'}" + (f", {bad} lines need stress marks" if bad else ""))
    if not write:
        print("\n".join(out))
    return bad == 0


def in_section(lines, i, name):
    for k in range(i, -1, -1):
        l = lines[k]
        if re.match(r"^(dialogue|ex1|ex2|tasks|(sounds|notes|culture|aside)\.[a-z]+):\s*$", l) or l.startswith("== "):
            return l.strip() == name
    return False


A = ACUTE
# Every rule of content/ru/pronunciation.md, with the words the key shows.
CASES = {
    # stress in bold; one-syllable words without it
    f"молоко{A}": "mala*ko*", f"ма{A}ма": "*ma*ma", "дом": "dom", "мы": "my", "вы": "vy", "он": "on",
    # unstressed о, а -> a; е, я -> i
    f"хорошо{A}": "χara*šo*", f"окно{A}": "ak*no*", f"спаси{A}бо": "spa*ssi*ba", f"молоде{A}ц": "mala*diets*",
    f"меня{A}": "mi*nia*", f"тебя{A}": "ti*bia*", f"язы{A}к": "i*zyk*", f"неде{A}ля": "ni*die*lia",
    f"мо{A}ре": "*mo*ri", f"Евро{A}па": "i*vro*pa",
    # iotated vowels: at the start, after a vowel, after ь and ъ
    "я": "ia", "ёлка": "*iol*ka", f"е{A}сли": "*ie*sli", "есть": "iest'", f"зна{A}ю": "*zna*iu",
    "моё": "ma*io*", f"семья{A}": "si*m'ia*", "пьёт": "p'iot", f"пла{A}тье": "*pla*t'ie",
    f"объясни{A}ть": "abi*snit'*", f"Росси{A}я": "ras*si*ia",
    # soft consonants: i before a vowel, ' before a consonant or at the end
    "день": "dien'", "мать": "mat'", f"письмо{A}": "pis'*mo*", f"говори{A}ть": "gava*rit'*",
    f"говорю{A}": "gava*riu*", "тётя": "*tio*tia", "соль": "sol'",
    # ы, and и after ж, ш, ц
    "сын": "syn", f"жи{A}ли": "*žy*li", f"маши{A}на": "ma*šy*na", "цирк": "tsyrk",
    # ж ш (hard), ч щ (soft), ц, х, г before e, i
    f"жена{A}": "žy*na*", "шесть": "šest'", f"ва{A}ше": "*va*še", f"чита{A}ть": "ci*tat'*", "час": "cias",
    f"часы{A}": "ci*ssy*", f"хочу{A}": "χa*ciu*", "врач": "vrac'", "ночь": "noc'", f"ча{A}шка": "*ciaš*ka",
    "щи": "sci", "ещё": "i*scio*", "борщ": "borsc'", "центр": "tsentr", "хлеб": "χliep",
    f"сло{A}во": "*slo*va", f"кни{A}ги": "*kni*ghi", f"Ге{A}рман": "*ghier*man",
    # final devoicing and voicing assimilation
    "друг": "druk", "рад": "rat", f"Ивано{A}в": "iva*nof*", "муж": "muš", "всё": "fsio",
    f"второ{A}й": "fta*roi*", f"вокза{A}л": "vag*zal*", f"футбо{A}л": "fud*bol*", f"сде{A}лать": "*zdie*lat'",
    f"про{A}сьба": "*proz'*ba", "здесь": "zdies'", "жизнь": "žyzn'", f"Москва{A}": "mask*va*",
    # -ого, -его; тся, ться
    f"его{A}": "i*vo*", f"ничего{A}": "nici*vo*", f"кого{A}": "ka*vo*", f"ру{A}сского": "*ru*skava",
    f"мно{A}го": "*mno*ga", f"учи{A}ться": "u*ci*tsa", f"нра{A}вится": "*nra*vitsa",
    # spelt one way, said another; silent letters
    "что": "što", f"коне{A}чно": "ka*nieš*na", f"пожа{A}луйста": "pa*žal*sta", f"сего{A}дня": "si*vod*nia",
    f"здра{A}вствуйте": "*zdrast*vuiti", f"со{A}лнце": "*son*tse", f"по{A}здно": "*po*zna",
    f"че{A}стный": "*ce*snyi", f"сча{A}стье": "*scia*st'ie", f"мужчи{A}на": "mu*sci*na", f"лёгкий": "*lioχ*kii",
    f"два{A}дцать": "*dva*tsat'", f"отца{A}": "a*tsa*", f"ко{A}фе": "*ko*fe", f"до{A}брый": "*do*bryi",
    # words said together: prepositions, не, ли
    f"в теа{A}тр": "fti*atr*", f"в го{A}роде": "*vgo*radi", f"не зна{A}ю": "ni*zna*iu", "у вас": "u*vas*",
    f"с дру{A}гом": "*zdru*gam", f"к до{A}му": "*gdo*mu", f"без са{A}хара": "bis*sa*χara",
    f"в Ита{A}лии": "vy*ta*lii", f"не{A} был": "*nie*byl", f"по-ру{A}сски": "pa*ru*ski", "с чем": "scem",
    f"на стол": "na*stol*", f"Был ли он до{A}ма?": "*byl*li on *do*ma?",
    f"До свида{A}ния!": "dasvi*da*niia!",
    f"Где вы живёте?": "gdie vy žy*vio*ti?",
    f"Здра{A}вствуйте! Я не понима{A}ю.": "*zdrast*vuiti! ia nipani*ma*iu.",
}


def selfcheck():
    bad = 0
    for s, want in CASES.items():
        got, problems, _ = figure(s)
        if got != want or problems:
            bad += 1
            print(f"{s!r} gives {got!r}{' ' + str(problems) if problems else ''}, expected {want!r}")
    # A word of two syllables without its mark is refused.
    _, problems, _ = figure("Я не знаю.")
    if problems != ["no stress mark on 'знаю'"]:
        bad += 1
        print(f"'знаю' without its mark gives {problems!r}")
    print(f"selfcheck: {len(CASES) + 1 - bad} of {len(CASES) + 1} pass")
    return bad == 0


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(0 if selfcheck() else 1)
    if "--say" in sys.argv:
        ok = True
        for s in sys.argv[sys.argv.index("--say") + 1 :]:
            text, problems, _ = figure(s)
            print(text)
            for p in problems:
                ok = False
                print(p, file=sys.stderr)
        sys.exit(0 if ok else 1)
    if not selfcheck():
        sys.exit(1)
    ok = all([fill(p, "--write" in sys.argv) for p in sys.argv[1:] if not p.startswith("--")])
    sys.exit(0 if ok else 1)
