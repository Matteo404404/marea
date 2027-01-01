#!/usr/bin/env python3
"""Writes the transliteration of Arabic lessons from their vocalised text, with the signs of work/ar/it/PLAN.md.
usage: python3 -I translit_ar.py FILE... [--write]      the pron: line of the dialogue and of both exercises, and the transliteration that a
                                                        quotation or a table cell of the notes lacks: «كِتَاب» becomes «كِتَاب kitāb»
       python3 -I translit_ar.py FILE... --write --all  the pron: lines that are there are written again (after a correction of the Arabic)
       python3 -I translit_ar.py --say "الدَّرْسُ الأَوَّل"
       python3 -I translit_ar.py --vowels "الدرس الأول"  a text without vowels: the word's only reading as a proposal, else all of them
       python3 -I translit_ar.py --test

Nothing is guessed: each sign of the text gives its sound, so text and transliteration cannot differ. The dictionary of check_ar.py (its
docstring says how to build it) settles only what the signs do not: which و, ف, ب, ل, ك is a word of its own (وَلَد, but وَ + لَم), the vowel
of hamzat al-waṣl at the start (اكْتُبْ uktub, اسْم ism), and what is a name. A letter without the vowel it needs, a word that needs its ending before
hamzat al-waṣl, a figure: the line is reported and not written. The choices that PLAN.md leaves open are the constants below."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_ar as ar  # noqa: E402

CONSONANTS = dict(zip("بتثجحخدذرزسشصضطظعغفقكلمنهويةءأإؤئ", "b t ṯ j ḥ ẖ d ḏ r z s š ṣ ḍ ṭ ẓ ʿ ġ f q k l m n h w y t ' ' ' ' '".split()))
# وَ and فَ are always a word of their own (wa l-ān, wa huwa); بِ, لِ and كَ before a noun, a number or a name (bi l-qahwa, li Karīm), but joined to
# a pronoun, a particle or a verb (bihi, bikam, liyaktuba). سَ is joined (sa'aḏhab).
APART_ALWAYS, APART_BEFORE = "وف", re.compile("noun|adj|other")
# ة with no ending is silent also after a long vowel: حَيَاة ḥayā, and حَيَاةُ ḥayātu.
MARKS = {"،": ",", "؛": ";", "؟": "?"}
STOP = ".?!…"
SMALL = re.compile(r"^(?:(?:Sun|Mon|Tues|Wednes|Thurs|Fri|Satur)day|January|February|March|April|May|June|July|August|September|October|November|December"
                   r"|Muharram|Safar|Rabi|Jumada|Rajab|Shaban|Shawwal|Ramadan|God|Allah)")  # small in Italian too, or never capital after a vowel
LATIN = "A-Za-zāīūḥṣḍṭẓṯḏẖšġʿĀĪŪḤṢḌṬẒṮḎH̱ŠĠ"


def fitting(d, word):
    return d.fitting(word) or d.fitting(re.sub("[َُِ]$", "ْ", word))  # عَلَيْكُمُ السَّلَام, مِنَ البَيْت: a vowel that is only the link


def choose(d, word):
    """The reading that tells what is prefixed: the likeliest, but a word of its own (وَلَد) before a prefix and a rarer word (وَ + لَد)."""
    found = fitting(d, word)
    whole = next((a for a in found if not a.pre or a.pre == ("ال",)), None)
    if whole and whole.source == "wiki" and whole.lp < -4.8 and found[0].source == "calima":
        whole = None  # a likelihood that nobody counted: وَأَيْنَ is وَ + أَيْنَ, not a verb; بِخَيْر is بِ + خَيْر
    if whole and whole.source == "wiki" and found[0].source == "calima" and whole.pos == found[0].pos == "verb":
        whole = None  # وَدَعَانَا is وَ + دَعَانَا, not the rare وَدَعَ
    if whole and not whole.pre and "ال" in found[0].pre[1:]:
        whole = None  # بِالفِعْل is بِ + الفِعْل, though a dictionary has it as one word
    if whole and whole.source == "calima" and found[0].source == "wiki":
        return whole  # nor may it win: فَرَامِل is brakes, not فَ + رَامِل
    return whole if whole and whole.lp > found[0].lp - 1.5 else found[0] if found else None


# A name and a plain word too: a name only after a title or a call, or beside these words (نَجْمَة: a star, or the cow of Mastery 77)
BOTH = {"نجمة": "أكلت|تختار", "أميرة": "أنا", "أمين": "حداد", "صالح": "", "نبيل": "“", "نادر": "", "حافظ": "", "فريد": "", "حماة": "في|من|إلى", "حداد": "أمين|الكريم", "حلبي": "الحداد", "سعيد": "", "محمود": "", "علا": "قرب"}
TITLES = "[وف]?(?:يا|(?:ال)?(?:سيدة?|عم|خالة?|دكتورة?|أستاذة?|شيخ|حاج)|عمي|عمتي|خالي|خالتي|زميلي|زميلتي|عزيزي|عزيزتي|أب[ويا]|بن|ابن|بنت|اسمي|اسمه|اسمها)"
SUNSET = re.compile("[وف]?(?:حتى|قبل|بعد|عند|وقت|صلاة|أذان)")


def is_name(d, word, near=("", "")):
    """A name: in NAMES, or a word that the dictionaries know only as one (بَيْرُوت). سَعِيد, a man or «happy», is one only from NAMES. near: the words before and after, with no pause between."""
    if re.fullmatch("[وفبلك]?عبد", ar.bare(near[0])) or re.fullmatch("[وفبلك]?عبد", ar.bare(word)) and ar.bare(near[1]).startswith("ال"):
        return True  # عَبْدُ الكَرِيم
    if any(re.fullmatch("بْن[\u064e-\u0650]?", x or "") for x in near):
        return True  # سَعْدُ بْنُ مَسْعُود, not بُنٌّ يَفُورُ
    if ar.bare(word) == "كريم" and re.fullmatch("[وف]?الرجل|مضيف|“", ar.bare(near[0]) or near[0] or ""):
        return False  # فَالرَّجُل كَرِيم: generous, not the Karīm of Fondamenti
    if ar.bare(word).endswith(("الكريم", "الأيمن", "السيف", "سندويتش", "سندويتشات", "كاتشب", "غيروس", "شاورما", "غرام", "غرامات", "فاكس", "أوكي", "زيرو", "تشيفرا", "بورو")):
        return False  # loans that a dictionary has as names; and يَا سَيِّدِي الكَرِيم: with the article it is «generous», not the man of Fondamenti 6
    if m := re.fullmatch(f"[وفبلك]?((?:ال|لل)?)({'|'.join(BOTH)})", ar.bare(word)):
        beside = BOTH[m[2]]
        return any(re.fullmatch(pattern, ar.bare(x) or x) for pattern, x in (("" if m[1] else TITLES, near[0]), (beside, near[0]), (beside, near[1])) if pattern and x)
    if ar.bare(word) == "المغرب" and SUNSET.fullmatch(ar.bare(near[0])):
        return False
    if ar.bare(word) == "الرياض" and ar.bare(near[0]) == "مدينة" or re.fullmatch("([وفبل][َِ])?مِصْرَ?", word) or word.endswith("\u064bا") and not re.search("(سعيد|كريم)ا$", ar.bare(word)) and any(a.source == "course" and a.pos == "noun_prop" for a in d.fitting(word[:-2])):
        return True  # فِي مِصْرَ, وَسَمِيرًا: NAMES has them without the ending
    found = d.fitting(word)
    called = d.fitting(re.sub("[\u064b-\u0650]$", "", word)) if re.fullmatch(TITLES, ar.bare(near[0])) else []  # يَا سَمِيرُ: NAMES has it without the ending
    if any(a.source == "course" and a.pos == "noun_prop" for a in found + called):
        return True
    return bool(found) and all(a.pos == "noun_prop" or a.pos == "verb" and a.lp < found[0].lp - 1 for a in found) and not any(SMALL.match(a.gloss) for a in found)


def link_vowel(us, a):
    """The vowel of hamzat al-waṣl when it is said: a in the article, u in an imperative with u (اكْتُبْ) and in a passive, else i."""
    if us[1][0] == "ل" and (us[1][1] or us[1][2] == ""):
        return "a"
    letters = ar.bare(ar.spell(us))
    if re.match("ا(?:بن|سم|ثن|مر[ؤأئ]|ست$)", letters):
        return "i"
    v = us[1][2] if us[1][1] else us[2][2] if len(us) > 2 else ""
    if v == "u" and re.search("وا$", letters) and len(us) == 5 and a and re.search("-i|ى$|ى_", a.lex):
        return "i"  # امْشُوا imšū, from يَمْشِي
    return "u" if v == "u" else "i"


def letters(us, i, start, after_vowel, a, problems, word):
    """The sounds of the letters from i on. start: the beginning of a word, where a hamza is not written."""
    out, n = "", len(us)
    first = i
    while i < n:
        c, double, v = us[i]
        last = i == n - 1
        if c == "ا" and v == "" and not double:
            if i == first:  # hamzat al-waṣl
                out += "" if after_vowel else link_vowel(us[i:], a) if n - i > 1 else "ā"
            elif not (us[i - 1][2] == "i" and not last and us[i + 1][0] in "ئأ") and not (last and us[i - 1][0] == "و"):  # مِائَة mi'a, كَتَبُوا
                problems.append(f"{word}: ا after {ar.spell([us[i - 1]])}")
            i += 1
            continue
        if c == "ة" and v == "":
            i += 1
            continue
        if c == "آ":
            out += "ā" if i == first and start else "'ā"
            i += 1
            continue
        if c == "ى" or c == "ٱ" or c == "ا":
            problems.append(f"{word}: {ar.spell([us[i]])} is no letter here")
            i += 1
            continue
        sound = "" if c in ar.HAMZA and i == first and start else CONSONANTS[c]
        out += sound * (1 + double)
        i += 1
        if v == "" and not last:
            problems.append(f"{word}: no vowel on {c}")
        if v in ("an", "un", "in"):
            out += v
            if i < n and us[i][0] in "اى" and us[i][2] == "":
                i += 1
            continue
        if v == "0" or v == "":
            continue
        follows = us[i][0] if i < n and us[i][1:] == [False, ""] else ""
        if v == "u" and i == first + 1 and follows == "و" and re.match("أول(?:ئك|اء|و|ات)", ar.bare(ar.spell(us[first:]))):
            out += "u"  # أُولٰئِكَ ulā'ika: this و is silent
            i += 1
        elif v == "ā" or v == "a" and follows in ("ا", "ى") and follows:
            out += "ā"
            i += v == "a" or follows == "ى"
        elif v == "i" and follows == "ي" or v == "u" and follows == "و":
            out += "ī" if v == "i" else "ū"
            i += 1
        else:
            out += v
    return out


def and_apart(d, a, us):
    """وَلٰكِنْ, وَعَلَيْكُمْ are words of their own in a dictionary, for us وَ and a word; وَقَدِ, وَهَلِ, وَلَدَيْنَا, وَلَسْتُ and وَعَيْنَاهَا look like others."""
    if a and a.source == "course" and us[0] in (["و", False, "a"], ["ف", False, "a"]) and (us[1] == ["ل", False, "0"] or ar.spell(us[1:]) in ar.OK):
        return True  # فَلْيُقَلْ, وَلَوْلَاك: in OK of check_ar.py as they stand
    if not a or a.pre or us[0] != ["و", False, "a"]:
        return False
    if re.fullmatch("لَدَي(?:[َّ]{1,2}|ْ?(?:ن.?ا|ك|ه).*)", rest := ar.spell(us[1:])) and rest != "لَدَيْ":
        return True  # but وَلَدِي is my son and وَلَدَيْن two boys
    return re.fullmatch("قد|هل|هن|لست(?:ما?|ن)?|لسنا|عين.*", ar.bare(ar.spell(us[1:]))) or a.pos in ("conj", "prep", "interj") and any(x.pos in ("conj", "prep") for x in fitting(d, ar.spell(us[1:])))


def split(d, word):
    """(the letters, the reading, what is prefixed, the index where the word itself starts, has it the article)."""
    us, a = ar.units(word), choose(d, word)
    for k in range(min(3, len(us) - 2)):  # الْقَمَر: a sukūn on the article says nothing more (but الْتَقَى, الْعَبْ)
        if us[k] == ["ا", False, ""] and us[k + 1] == ["ل", False, "0"] and (a is None or a.the or a.nominal and us[k + 2][0] != "ت" or not d.fitting(word)):
            us[k + 1][2] = ""
            a = choose(d, ar.spell(us))
            break
    pre = [p for p in a.pre if p != "أَ"] if a else []  # أَتَظُنّ ataẓunn: one word
    if not a and (m := re.match("([وف]َ)?([بك][َِ])?(?=ال[^َُِْ])", ar.spell(us))):
        pre = [p for p in m.groups() if p]
    if not a and re.match("[وف]َا[^لَُِْ]ْ|[وف]َلَ.+ن[\u064e\u0651]{2}", ar.spell(us)):  # فَاعْصِرُوهُ, وَلَآكُلَنَّ: verbs that the dictionaries lack
        pre = [ar.spell(us[:1])]
    if and_apart(d, a, us):
        pre = [ar.spell(us[:1])]
    i, article = 0, False
    said = []
    for p in pre:
        if p in ("ال", "ل"):
            article = True
        else:
            said += us[i:i + len(ar.bare(p))]
            i += len(ar.bare(p))
    rest = us[i:]
    if len(rest) > 2 and rest[0] == ["ا", False, ""] and rest[1] == ["ل", False, ""]:
        article, i = True, i + 2
    elif article and len(rest) > 2 and rest[0] == ["ل", False, ""]:
        i += 1
    elif article and rest and rest[0][0] == "ا":
        article = False  # اللّٰه, الَّذِي
    return us, a, said, i, article


GOD = re.compile("^([وف]َ)?(?:([بت][َِ])?الل|(لِ)ل)ّ[َٰ]*ه([َُِ]?)$")  # اللّٰه, لِلّٰه: its l is not joined with a hyphen


def word_sounds(d, word, after_vowel, capital, problems, near=("", "")):
    if m := GOD.match(ar.spell(ar.units(word))):
        parts = [CONSONANTS[p[0]] + ar.units(p)[0][2] for p in m.groups()[:3] if p]
        return " ".join([*parts, ("llāh" if parts or after_vowel else "Allāh") + ar.VOWELS.get(m[4], "")]), ar.units(word)
    us, a, said, i, article = split(d, word)
    if near[0] == "يَا" and said and said[0][0] == "و":
        said, i = [], 0  # يَا وَلَدَيَّ: who is called has no "and" before
    out, start = "", True
    for q in said:
        out += CONSONANTS[q[0]] + q[2].replace("0", "")
        after_vowel = q[2] != "0"
        apart = q[0] in APART_ALWAYS and len(said) >= 1 and q is said[0] or q[0] in "بلك" and q[2] in "ia" and (not a or article or APART_BEFORE.match(a.pos)) and a is not None and a.pos != "verb"
        start = bool(apart)
        out += " " if apart else ""
    if article:
        first = us[i]
        sun = first[0] in ar.SUN and first[1]
        out += ("" if after_vowel else "a") + (CONSONANTS[first[0]] if sun else "l") + "-"
        after_vowel, start = False, True
        us = [*us[:i], [first[0], first[1] and not sun, first[2]], *us[i + 1:]]
    body = a and ar.NAMES.get(a.lex) or letters(us, i, start, after_vowel, a, problems, word)
    return out + (big(body) if capital and is_name(d, word, near) else body), us


def big(s):
    return re.sub("[a-zāīūḥṣḍṭẓṯḏẖšġ]", lambda m: m[0].upper(), s, count=1)


def ends_in_vowel(us):
    c, double, v = us[-1]
    return v in ("a", "i", "u", "ā") or ar.long(us, len(us) - 1) or c == "ا" and len(us) > 1 and (us[-2][0] == "و" or us[-2][2] == "a") or c == "آ"


def said(d, text, sentence=True):
    """(the transliteration, the problems that a person must settle). A phrase (sentence=False) starts small, unless it ends as a sentence."""
    problems, out = [], ""
    text = re.sub(r"[\[\]]", "", text).strip()
    before = None  # the letters of the word just said, None after a pause
    pieces = re.findall(rf"[{ar.AR}]+|\s+|.", text)
    for n, piece in enumerate(pieces):
        if not ar.WORD.fullmatch(piece):
            if piece.strip():
                before = None
                if piece.isalnum():
                    problems.append(f"{piece}: write it in Arabic words")
            out += MARKS.get(piece, piece)
            continue
        after = before is not None and ends_in_vowel(before)
        linked = before is not None and ar.units(piece)[0] == ["ا", False, ""]
        if linked and (before[-1][2] in ("an", "un", "in") or len(before) > 1 and before[-1][0] in "اى" and before[-2][2] == "an"):
            after, out = True, out.rstrip() + "i "  # ابْنَةٌ اسْمُهَا ibnatuni smuhā: the -n is joined with an i
        near = [pieces[k] if 0 <= k < len(pieces) and pieces[(k + n) // 2].isspace() and ar.WORD.fullmatch(pieces[k]) else "" for k in (n - 2, n + 2)]
        near[0] = "“" if n and pieces[n - 1] == "“" else near[0]  # “نَبِيل”: a name that somebody proposes
        sounds, us = word_sounds(d, piece, after, True, problems, near)
        if linked and not after and before[-1][2] not in ("an", "un", "in"):
            problems.append(f"{ar.spell(before)} {piece}: the first word needs its ending before hamzat al-waṣl")
        out += sounds
        before = us
    out = re.sub(r"\s+", " ", out)
    out = re.sub(r"\b(wa|fa|bi|li|ka)“", r"\1 “", out)  # وَ“الحَدَّاد”: wa “al-ḥaddād”
    if sentence or text.rstrip("”»)")[-1:] in "؟!." and text:
        out = re.sub(rf"(^[“(]?|[{STOP}]+[”)]? [“(]?|: “)(?=[ʿ']?[a-zāīūḥṣḍṭẓṯḏẖšġ])(.)(.?)", lambda m: m[1] + big(m[2] + m[3]), out)
    return out, problems


# ---------------------------------------------------------------- the files
RUN = re.compile("«([^«»]*)»")


def quoted(d, line, problems):
    """«كِتَاب» gets its transliteration, unless the same words stood with it earlier in the note; a piece of a word (ـُك, سَـ) and a wrong form stay."""
    met = set()

    def add(m):
        nonlocal problems
        inner = m[1].strip()
        if not re.search(f"[{ar.LETTERS}]", inner) or "ـ" in inner:
            return m[0]
        letters_only = ar.bare(inner)
        after = ar.AFTER.match(line, m.end() - 1)  # «كِتَاب» kitāb: it is there, outside the quotation
        here = after and ar.skeleton(said(d, inner, False)[0])[:4] == ar.skeleton(after[1])[:4]
        if re.search(f"[{LATIN}]", inner) or letters_only in met or here:
            met.add(letters_only)
            return m[0]
        if ar.SHOWN_WRONG.search(line[:m.start()]) or ar.PRINTED.search(line[:m.start()]) and not set(inner) & set(ar.MARKS):
            return m[0]
        latin, wrong = said(d, inner, False)
        problems += wrong
        if wrong:
            return m[0]
        met.add(letters_only)
        return f"«{inner} {latin}»"

    return RUN.sub(add, line)


def row(d, line, problems):
    """A table cell of Arabic alone gets its transliteration, unless a cell of the row has it."""
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    others = [ar.skeleton(c) for c in cells]
    for n, c in enumerate(cells):
        if re.search(f"[{ar.LETTERS}]", c) and not re.search(f"[{LATIN}]", c) and "ـ" not in c and len(ar.bare(c)) > 1:
            latin, wrong = said(d, c, False)
            problems += wrong
            if not wrong and not any(ar.skeleton(latin) == x for x in others):
                cells[n] = f"{c} {latin}"
    return "|" + "|".join(f" {c} " if c else " " for c in cells) + "|"


def fill(d, path, write, again):
    lines = Path(path).read_text(encoding="utf-8").split("\n")
    out, part, bad, changed, k = [], None, 0, 0, 0
    book = not any(line.startswith("== ") for line in lines)

    def report(n, line, problems):
        nonlocal bad
        bad += 1
        print(f"{path}:{n + 1}: {'; '.join(dict.fromkeys(problems))}\n    {line.strip()}")

    while k < len(lines):
        line, n = lines[k], k
        k += 1
        part = m[1] if (m := re.match(r"([a-z][\w.]*):", line)) else part
        item, numeral = line.startswith("- ") and part in ("dialogue", "ex1", "ex2"), line.startswith("numeral:")
        if item or numeral:
            out.append(line)
            key = "  pron:" if item else "numeral.pron.it:"
            below = []
            while k < len(lines) and (lines[k].startswith("  ") if item else lines[k].startswith(key)):
                below.append(lines[k])
                k += 1
            old = next((b for b in below if b.startswith(key)), None)
            if old and not again:
                out += below
                continue
            latin, problems = said(d, line[2:] if item else line.split(":", 1)[1])
            if problems:
                report(n, line, problems)
                out += below
                continue
            new = f"{key} {latin}"
            changed += new != old
            out += [new, *(b for b in below if b is not old)]
            continue
        free = book or (part or "").split(".")[0] in ("notes", "sounds", "culture", "aside") or part == "tasks" and re.match(r" +(?:task|rubric)\.", line)
        if free and re.search(f"[{ar.LETTERS}]", line):
            problems = []
            new = (row if line.startswith("|") else quoted)(d, line, problems)
            if problems:
                report(n, line, problems)
            changed += new != line
            line = new
        out.append(line)
    print(f"{path}: {changed} lines {'written' if write else 'to write'}" + (f", {bad} to settle by hand" if bad else ""))
    if write:
        Path(path).write_text("\n".join(out), encoding="utf-8")
    elif changed:
        print("\n".join(b for b in out if b not in set(lines)))
    return bad == 0


def vowels(d, text):
    """Each word of a text without vowels with its only reading (the endings left out), or with all of them: a proposal, for a person to judge."""
    out = []
    for w in ar.WORD.findall(text):
        found = {}
        for a in d.analyses(ar.bare(w)):
            if a.lp > -6.4 and ar.distance(ar.units(w), a.us) <= len(ar.units(w)) / 2 and all(x[2] in ("", y[2]) and x[1] <= y[1] for x, y in zip(ar.units(w)[:-1], a.us)):
                found.setdefault(ar.shown(a, ar.units(w)), a.gloss[:30])
        if len(found) == 1:
            out.append(f"{next(iter(found))}\tthe only reading: {next(iter(found.values()))}")
        else:
            out.append(f"{w}\t" + (" | ".join(f"{v} ({g})" for v, g in list(found.items())[:7]) if found else "not in the dictionaries"))
    return "\n".join(out)


CASES = {
    "الدَّرْسُ الأَوَّل": "Ad-darsu l-awwal", "هَلْ تُرِيد جَرِيدَة؟": "Hal turīd jarīda?", "أُرِيد عُلْبَةَ شَاي.": "Urīd ʿulbata šāy.", "الشَّمْس، وَالآن.": "Aš-šams, wa l-ān.", "بَيْتُك كَبِير.": "Baytuk kabīr.",
    "أَعْرِف مَطْعَمًا مُمْتَازًا.": "Aʿrif maṭʿaman mumtāzan.", "أَنَا أُخْبِرُك.": "Anā uẖbiruk.", "هٰذَا البَيْت وَذٰلِكَ البَيْت": "Hāḏā l-bayt wa ḏālika l-bayt", "إِنْ شَاءَ اللّٰه! الحَمْدُ لِلّٰه.": "In šā'a llāh! Al-ḥamdu li llāh.",
    "اللّٰهُ أَكْبَر، بِاللّٰهِ عَلَيْك!": "Allāhu akbar, bi llāhi ʿalayk!", "اسْمِي كَرِيم. مَا اسْمُك؟": "Ismī Karīm. Mā smuk?", "أَنَا مِنْ مِصْر، مِنَ القَاهِرَة.": "Anā min Miṣr, mina l-Qāhira.", "هَلِ اسْمُهُ عَلِيّ؟": "Hali smuhu ʿAliyy?",
    "وَلَدِي وَبِنْتِي فِي البَيْت.": "Waladī wa bintī fī l-bayt.", "سَأَذْهَبُ غَدًا إِلَى السُّوق.": "Sa'aḏhabu ġadan ilā s-sūq.", "اكْتُبْ! اجْلِسْ! امْشُوا! ادْعُوا": "Uktub! Ijlis! Imšū! Udʿū", "يَوْمُ الاثْنَيْنِ وَاجْتِمَاع": "Yawmu l-iṯnayni wa jtimāʿ",
    "مِئَة وَمِائَة وَخَمْسَةَ عَشَرَ": "Mi'a wa mi'a wa ẖamsata ʿašara", "كَتَبُوا رِسَالَة لِلدُّكْتُور وَلِلمُدِير.": "Katabū risāla li d-duktūr wa li l-mudīr.", "لِمَاذَا؟ لِأَنَّ… بِكَمْ؟ بِهِ، لَهُمْ.": "Limāḏā? Li'anna… Bikam? Bihi, lahum.",
    "بِقَهْوَة، لِكَرِيم، كَالعَسَل": "Bi qahwa, li Karīm, ka l-ʿasal", "بِخَيْر. وَأَيْنَ البَاب؟": "Bi ẖayr. Wa ayna l-bāb?", "سُؤَال، شَيْء، مَاء، قِرَاءَة، قُرْآن، آخِر": "Su'āl, šay', mā', qirā'a, qur'ān, āẖir", "سَآكُل، وَآكُل، فَرَامِل": "Sa'ākul, wa ākul, farāmil", "وَدَعَانَا، وَجَدْتُهُ، وَصَلَ.": "Wa daʿānā, wajadtuhu, waṣala.", "وَلَسْتُ، وَقَدِ ابْتَلَّتْ، وَهَلِ البَيْت": "Wa lastu, wa qadi btallat, wa hali l-bayt", "وَلَدَيْنَا سُؤَال. ابْدَئِي بِالفِعْل.": "Wa ladaynā su'āl. Ibda'ī bi l-fiʿl.", "مَعَ وَلَدَيْن، وَلَدَيَّ وَقْت، وَلَدَيْهِ": "Maʿa waladayn, wa ladayya waqt, wa ladayhi", "عَرَبِيّ، عَرَبِيَّة، عَدُوّ، أَيَّام، بَيْت، يَوْم": "ʿArabiyy, ʿarabiyya, ʿaduww, ayyām, bayt, yawm",
    "هٰؤُلَاءِ، أُولٰئِكَ، الَّذِي، وَالَّتِي": "Hā'ulā'i, ulā'ika, allaḏī, wa llatī", "مُسْتَشْفًى، حَيَاة، حَيَاتِي": "Mustašfan, ḥayā, ḥayātī", "اللَّيْل، لِلَّيْل، وَاللُّغَة": "Al-layl, li l-layl, wa l-luġa", "قَالَ: “أَهْلًا يَا سَمِير!” ثُمَّ ذَهَبَ.": "Qāla: “Ahlan yā Samīr!” Ṯumma ḏahaba.",
    "أَنَا مِنْ [مِصْر].": "Anā min Miṣr.", "وَعَلَيْكُمُ السَّلَام! وَلٰكِنَّ وَلَدِي وَرَاءَ البَاب": "Wa ʿalaykumu s-salām! Wa lākinna waladī warā'a l-bāb", "امْرَأَة، المَرْأَة، ابْنَتِي": "Imra'a, al-mar'a, ibnatī", "كِتَابٌ جَدِيدٌ، فِي بَيْتٍ كَبِيرٍ": "Kitābun jadīdun, fī baytin kabīrin", "فَلْنَذْهَبْ! لِنَأْكُلَ وَنَشْرَبَ.": "Fa lnaḏhab! Lina'kula wa našraba.", "الْقَمَرُ وَالْهَدَايَا الْعَرَبِيَّةُ. الْتَقَى بِهِ": "Al-qamaru wa l-hadāyā l-ʿarabiyyatu. Iltaqā bihi", "أَنَا مُوَظَّف، هٰذَا سَيِّدِي": "Anā muwaẓẓaf, hāḏā sayyidī"}
CASES["نَجْمَة وَاحِدَة. فِي نَجْمَة، يَا نَجْمَة! خَالِي نَادِر رَجُل أَمِين، وَالعَقْد صَالِح."] = "Najma wāḥida. Fī najma, yā Najma! H̱ālī Nādir rajul amīn, wa l-ʿaqd ṣāliḥ."
CASES["إِذَنْ “نَبِيل”: رَجُل نَبِيل."] = "Iḏan “Nabīl”: rajul nabīl."
CASES["يَا وَلَدَيَّ، لَدَيَّ شَيْء وَلَدَيَّ وَقْت."] = "Yā waladayya, ladayya šay' wa ladayya waqt."
CASES["سَعْدُ بْنُ مَسْعُودٍ قَالَ"] = "Saʿdu bnu Masʿūdin qāla"
CASES["إِلَى مَدِينَةِ الرِّيَاض"] = "Ilā madīnati r-Riyāḍ"
CASES["وَكَنَّبَ ضَيْفَهُ"] = "Wa kannaba ḍayfahu"
CASES["كَنَب وَكَنَبَات"] = "Kanab wa kanabāt"
CASES["وَاكْنَبَّ"] = "Wa knabba"
CASES["وَالكَنُوبُ مِنْهُمْ"] = "Wa l-kanūbu minhum"
CASES["لِينَا بِنْتُ أَمِين، وَهِيَ"] = "Līnā bintu Amīn, wa hiya"
CASES["وَلَآكُلَنَّ الكَعْكَة، وَلَأُعِيدَنَّ المَال!"] = "Wa la'ākulanna l-kaʿka, wa la'uʿīdanna l-māl!"
CASES["مُضِيف كَرِيم"] = "Muḍīf karīm"
CASES["فِي مِصْرَ"] = "Fī Miṣra"
CASES["أَنَا وَسَمِيرًا"] = "Anā wa Samīran"
CASES["بِسِقْطِ اللِّوَى بَيْنَ الدَّخُولِ فَحَوْمَلِ"] = "Bi siqṭi l-Liwā bayna d-Daẖūli fa Ḥawmali"
CASES["فَاعْصِرُوهُ"] = "Fa ʿṣirūhu"
CASES["بُنٌّ يَفُورُ"] = "Bunnun yafūru"
CASES["فَالرَّجُل كَرِيم"] = "Fa r-rajul karīm"
CASES["أَبَا مَحْمُود"] = "Abā Maḥmūd"
CASES["قُرْبَ العُلَا"] = "Qurba l-ʿUlā"
CASES["مَنْ طَلَبَ العُلَا"] = "Man ṭalaba l-ʿulā"
CASES["البَابُ الأَيْمَن"] = "Al-bābu l-ayman"
CASES["قَلْبُهَا سَلِيم، وَعَيْنَاهَا صَافِيَتَان."] = "Qalbuhā salīm, wa ʿaynāhā ṣāfiyatān."
CASES["يَنَام حَتَّى المَغْرِب فِي المَغْرِب، وَالعَمّ صَالِح فِي حَمَاة، وَعَبْدُ الكَرِيم."] = "Yanām ḥattā l-maġrib fī l-Maġrib, wa l-ʿamm Ṣāliḥ fī Ḥamā, wa ʿAbdu l-Karīm."
CASES["أَمِينُ بْنُ عَبْدِ الكَرِيمِ الحَدَّادُ الحَلَبِيّ. هَلْ أَنْتَ حَدَّاد؟"] = "Amīnu bnu ʿAbdi l-Karīmi l-Ḥaddādu l-Ḥalabiyy. Hal anta ḥaddād?"
CASES["يَا سَمِيرُ، يَا كَرِيمُ، أَيْنَ السَّيْف؟"] = "Yā Samīru, yā Karīmu, ayna s-sayf?"
CASES["وَ“الاسْم”، وَ“دَار”."] = "Wa “al-ism”, wa “dār”."
CASES["ابْنَةٌ اسْمُهَا لَيْلَى، رَأَيْتُ رَجُلًا اسْمُهُ عَلِيّ."] = "Ibnatuni smuhā Laylā, ra'aytu rajulani smuhu ʿAliyy."
ASKED = {"كتَاب": "no vowel on ك", "البَيْت الكَبِير": "ending before hamzat al-waṣl", "عِنْدِي 3 كُتُب": "Arabic words", "مِنْ البَيْت": "ending before hamzat al-waṣl"}


def selfcheck():
    d, bad = ar.Dictionary(), 0
    for text, want in CASES.items():
        for form in (text, "".join(ar.WORD.sub(lambda m: "".join(c + "".join(sorted(s)) for c, s in re.findall(f"([^{ar.MARKS}])([{ar.MARKS}]*)", m[0])), text))):  # the signs in either order
            got, problems = said(d, form)
            if got != want or problems:
                bad += 1
                print(f"{form} gives {got!r} {problems}, expected {want!r}")
    for text, why in ASKED.items():
        problems = said(d, text)[1]
        if not any(why in p for p in problems):
            bad += 1
            print(f"{text} gives {problems}, expected {why!r}")
    for line, want in (("1. «كِتَاب» e «بَيْت bayt», «بَيْت»; ـُك, «سَـ», non «كِتُاب», «مَا اسْمُك؟»", "1. «كِتَاب kitāb» e «بَيْت bayt», «بَيْت»; ـُك, «سَـ», non «كِتُاب», «مَا اسْمُك؟ Mā smuk?»"), ("«كِتَاب» kitāb", "«كِتَاب» kitāb")):
        if (got := quoted(d, line, [])) != want:
            bad += 1
            print(got)
    if (got := row(d, "| كِتَاب | kitāb | هٰذَا كِتَاب. | libro |", [])) != "| كِتَاب | kitāb | هٰذَا كِتَاب. Hāḏā kitāb. | libro |":
        bad += 1
        print(got)
    # Wiktionary romanises its forms: a sample of them, with its signs in ours
    signs = str.maketrans({"ʔ": "'", "ʾ": "'", "ʕ": "ʿ", "ḡ": "ġ", "ḵ": "ẖ"})
    same = total = 0
    for voc, roman in d.db.execute("SELECT voc, roman FROM said WHERE rowid % 97 = 0"):
        us = ar.tidy(ar.units(voc))
        if roman.startswith("al-") or re.match("a([^aeiou])+-", roman):
            us[1][2] = ""
        roman = re.sub("(^|-)'", r"\1", roman.translate(signs))
        total += 1
        same += said(d, ar.spell(us), False)[0].lower().replace(" ", "") == roman.lower().replace(" ", "")
    print(f"{2 * len(CASES) + len(ASKED) + 3 - bad} of {2 * len(CASES) + len(ASKED) + 3} pass; {same} of {total} forms as Wiktionary romanises them")
    return not bad and same > 0.99 * total


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--test" in args:
        sys.exit(0 if selfcheck() else 1)
    D = ar.Dictionary()
    if args[:1] == ["--say"]:
        ok = True
        for s in args[1:]:
            text, wrong = said(D, s, False)  # as in a note: small, unless it ends as a sentence
            print(text)
            for p in wrong:
                ok = False
                print(p, file=sys.stderr)
        sys.exit(0 if ok else 1)
    if args[:1] == ["--vowels"]:
        sys.exit(print("\n".join(vowels(D, s) for s in args[1:])))
    sys.exit(0 if all([fill(D, p, "--write" in args, "--all" in args) for p in args if not p.startswith("--")]) else 1)
