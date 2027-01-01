#!/usr/bin/env python3
"""Checks the Arabic of lessons and books, and its transliteration, against dictionaries: vowels, šadda, hamza, endings, agreement.
usage: python3 -I work/tools/check_ar.py FILE...               file:line: what is wrong, only what is certain
       python3 -I work/tools/check_ar.py --unknown FILE...     what is doubtful: a person reads these
       python3 -I work/tools/check_ar.py --level [B1] FILE...  the words of each level, and those above it (or in no list)
       python3 -I work/tools/check_ar.py --say كِتَاب مدرسة     a word's readings, with or without signs: meaning, plural, root, level
       python3 -I work/tools/check_ar.py --build DOWNLOADS | --test
What it reads: every Arabic sentence (dialogue, exercises, tasks, title, numeral) with the transliteration of its pron: line, and in the
notes, tables and books every run of Arabic, with the transliteration that follows it: «كِتَاب kitāb», «كِتَاب» kitāb, كِتَاب (kitāb),
| كِتَاب | kitāb |. A quotation after "non" or "mai" is a wrong form shown as wrong; a piece of a word is written with a tatweel at its
edge (ـُك, سَـ, عـ ـعـ ـع) and is not checked. Text and transliteration follow work/ar/it/PLAN.md; the last letter may stand bare.
Certain: an inner letter without its sign; signs that no reading of the letters has (كِتُاب), when the word meant is a common one; a wrong
hamza; a sign or a hamza on hamzat al-waṣl; ى for ي, ه for ة; šadda missing on a sun letter or put on a moon letter; a sukūn at the end of a word
that has an ending, and the reverse (هَل); no ending before hamzat al-waṣl, in the past, in the subjunctive, in 11–19; شُكْرَا without its -an; ٱ,
tatweel, Latin punctuation, figures; in two neighbouring words the gender of a demonstrative or of an adjective, the noun after 3–10 and after 11–99,
the genitive after a preposition, the verb after لَمْ, لَنْ, أَنْ, لِـ, أَنَا, نَحْنُ, لَيْسَ before a verb, لَا before a past, the object in -an after «I» or «you»; a pron: line that is not the one translit_ar.py
writes; in a note, a plural that neither dictionary gives (كِتَاب kitāb, pl. كُتَّاب kuttāb; | singolare | plurale |).
It does not see a possible reading that is not the one meant (عَلِمَ for عَلَّمَ, مُدَرِّسَة for مَدْرَسَة: --unknown lists the rare ones), a wrong ending
that is possible (الكِتَابَ for الكِتَابُ), the object after «he» or «she», agreement at a distance, a wrong word, a wrong sentence.
The data stay out of the repository, in ~/.local/share/marea-arabic (arabic.sqlite, built from DOWNLOADS, a folder with):
  calima-msa-r13-0.4.0.zip  CAMeL Tools' morphological database, from AraMorph 1.2.1, GPL v2
                            https://github.com/CAMeL-Lab/camel-tools-data/releases/download/2022.03.21/morphology_db_calima-msa-r13-0.4.0.zip
  Arabic.jsonl.gz           Wiktionary, CC BY-SA    https://kaikki.org/dictionary/Arabic/kaikki.org-dictionary-Arabic.jsonl.gz
  ar_m3.csv                 the KELLY list, CC BY-NC-SA 2.0: https://ssharoff.github.io/kelly/ar_m3.xls saved as "word;level;per million"
  ar_50k.txt                OpenSubtitles word counts, repository under MIT  https://raw.githubusercontent.com/hermitdave/FrequencyWords/master/content/2018/ar/ar_50k.txt
Names of the course's people and places go in NAMES; a right form that the dictionaries lack goes in OK, with the reason."""
import csv, difflib, gzip, io, json, re, sqlite3, sys, zipfile
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # translit_ar.py, imported where it is needed
DATA = Path.home() / ".local/share/marea-arabic/arabic.sqlite"
# People and places of the course: capital in the transliteration, and never "not in the dictionaries". Here go the names that the dictionaries
# lack, and those that are also a common word (سَمِير «who sits up at night», مِصْر «border»); a name that is only a name (بَيْرُوت, فَاطِمَة) needs no line.
# Without the article: قَاهِرَة. The value, when there is one, is the transliteration itself, for a foreign name whose letters do not give it.
NAMES = dict.fromkeys("""مِصْر مُتَنَبِّي قَاهِرَة إِسْكَنْدَرِيَّة أَسْوَان مَغْرِب رِبَاط فَاس جَزَائِر قَيْرَوَان صَفَاقُس حَلَب عَمَّان بَتْرَاء عَقَبَة قُدْس عِرَاق سُعُودِيَّة رِيَاض جُدَّة دَوْحَة بَحْرَيْن
    مَنَامَة إِمَارَات مَسْقَط نِزْوَى يَمَن سُودَان خُرْطُوم نِيل رُومَا بُنْدُقِيَّة صِقِلِّيَّة
    كَرِيم لَيْلَى سَمِير سَمِيرَة أَحْمَد مُحَمَّد عَلِيّ عُمَر خَالِد هِشَام طَارِق هُدَى عَائِشَة خَدِيجَة مَارْكُو لُوكَا
    يُوسُف مَرْيَم سَلْمَى سَامِي رِيم مَاجِد كِلْيُوبَاتْرَا حَسَن جُحَا يُونُس زِيَاد نَبِيل آدَم وَلِيد رَشِيد أَنَس أَيْمَن نَادِيَة لِينَا سَيْف مَيْثَاء سُعَاد هَانِي
    طَرَابُلُس بُلَيْدَة لَنْدَن جِرْبَة
    حُنَيْن عُرْقُوب حَوْمَل حَوْمَلِ دَخُولِ لِوَى حِيرَة صَلَالَة فَوَّاز سَعْد حَمَّادِي عَدْنَان زُهْرَة فَادِي نِزَار جِيبُوتِي مَازَارَا دِيل فَالُّو مَهْدِيَّة رُوزَا
    فَطُّومَة تُورِينُو بُورْتَا بَالَاتْسُو تُوزَر إِدْرِيس صَوِيرَة عُلَا مَازِن دُبَيّ رِفْعَت بَاسِل تِلِمْسَان بَطُّوطَة مَالْدِيف دِلْهِي
    فُولْغَا حِمْص بَابِل طَنْجَة يَاسَمِين غَدَامِس مُوسَى صَفَاقِس نِزْوَى سَنْدَوِيتْش سَنْدَوِيتْشَات كَاتْشَب رَنَا شَهْرَزَاد شَهْرَيَار بَلَرْم
    بَالِيرْمُو حَوْقَل كَلْسَا كَاسَّارُو زِيزَا هَيْثَم نُورْمَان جِنْوَة أُوكِي رَنَا سَان فِيتَالِي بُولُونْيَا غِيرُوس بَارِي سَلْمَى
    سَامِي شَاوِرْمَا نَابُولِي جِينَّارُو زِرْيَاب أَنْدَلُس قُرْطُبَة إِحْسَان بَادُوفَا مِيلَانِيزِي دَمَنْهُور بُرَيْدَة غَزَالَة سَارَة عِمَاد وَائِل
    رَؤُوف إِينَاس سَلْوَى فُؤَاد لَيَان لُوكَا فِيرَّارَا صَيْدَا رَنَا مَايَا طَارِق سُعَاد نَادِيَة مُنِير أَنِيس وَفِيقَة رِيَاض مُنْصِف سَمِير جُورْج مِنْيَا عُثْمَانُ أَحْمَدَ عَنْتَرَةُ عَنْتَرَةَ دِمَشْقَ لِشْبُونَة مِيلَانُو فْرَانْكْفُورْت إِسْطَنْبُول بَارِيس أَكَادِير إِدْرِيس حَمْزَة تِطْوَان طَنْجَة غِرَام غِرَامَات بَاجَة سَالِم مُرَاد سَعِيدٍ عَدَنَ صَفَرٍ مُنَى حَمَاة فِرْنَاس عَبَّاس مَقَّرِيّ قُرْطُبَة فَاكْس فَرِيد زَحْلَة نُوَاكْشُوط زَيْد أَمِيرَة سُوسَة مَوْصِل رَشَا فَاس فَالِيتَا نَابُولِي مِيلَانُو أَشْعَب مَسْعُودٍ هَمَذَانِيّ سَلْمَى نَبِيل نَجْمَة مُتَنَبِّي يَاسِين لَيْلَى حَوْمَل بُولُونْيَا غَرْنَاطَةَ سَامَرَّاءَ حُطَيْئَةِ سَوَّارٍ جَاحِظ مِكْنَبُ مُكْنِبُ كَنُوبُ هُدَى نَاصِرَة جَنْوَة بُنْدُقِيَّة دَانْتِي كِرْكُوك مُودِينَا أَمِين أَمِينُ صَالِح صَالِحِ بِينَا مَارْتَا كَارْلُو بْيِيرُو رُوجَر سَبْتَة إِدْرِيسِيّ مَدْرِيد جُوزِيبِينَا مَارِيَّا كُونْتْشِيتَّا سَان مَاغَارِي زِيرُو تْشِيفْرَا بُورُّو
    حَرِيصَا غَرْدَقَة آدَم خَلِيل لَاذِقِيَّة فَهْد عِمَاد شَنّ شَنٌّ طَبَقَةَ طَبَقَةُ حُنَيْنًا شَهْرَيَارُ
""".split(), "")
# Right, and in neither dictionary
OK = {"سِقْطِ": "where a dune ends (Imru' al-Qays)", "أَلَمْ": "أَ + لَمْ: didn't", "أَلَيْسَ": "أَ + لَيْسَ: isn't", "أَلُو": "on the telephone", "أَهُوَ": "أَ + هُوَ", "أَهِيَ": "أَ + هِيَ",
      "أَسْمَاك": "plural of سَمَك (Wiktionary)", "حَلَوِيَّات": "sweets", "كُشَرِي": "the Egyptian dish",
      "إِلِكْتُرُونِيّ": "with the u that everybody says", "إِلِكْتُرُونِيَّة": "its feminine",
      "أَلَنْ": "أَ + لَنْ: won't", "أَرَأَيْتِ": "did you see?", "أَرَأَيْتَ": "did you see?", "تَخُنِّي": "لَمْ تَخُنِّي: تَخُنْ + نِي", "لَوْلَاك": "if it were not for you", "وَلَوْلَاك": "the same", "لَوْلَايَ": "for me", "لَوْلَاهُ": "for him", "فَلْيُقَلْ": "let it be said", "عُرْضَ": "ضَرَبَ بِهِ عُرْضَ الحَائِط", "عُرْض": "the same", "المُقَابِلَة": "opposite, the flat opposite", "أَهٰذَا": "is this?", "ضَاحِكَات": "laughing, of women", "تَارِكَات": "leaving, of women", "جَارَاتِهِنَّ": "their neighbours", "ظَانِّين": "believing", "شَهْرَيَارُ": "a name with its ending", "عَايِز": "Egypt: I want", "بِدِّي": "Syria, Lebanon: I want", "بْغِيتْ": "Morocco: I want", "أَبِي": "my father; Kuwait: I want", "فَلْيَشْتَرِ": "let him buy: لَمْ يَشْتَرِ", "النُّورْمَانُ": "a name with its ending", "كَبِرَ": "to grow older, Hans Wehr", "كَبِرْتُ": "the same", "يَكْبَر": "the same", "يَخُنِّي": "لَمْ يَخُنِّي: يَخُنْ + نِي", "قُوَايَ": "my faculties", "يَقْرَؤُنَا": "he reads us", "تْرِي": "the auctioneers' tre", "قُطَيْطَات": "kittens, the small form of قِطَّة", "عِمَادِ": "a name with its ending",
      # words of one country, named as such in a note
      "مَعْلِشّ": "never mind, Egypt", "دُغْرِي": "straight on, the Levant", "مَاكُو": "there is not, Iraq", "أَكُو": "there is, Iraq", "شَكُو": "what is there, Iraq",
      "لَلْهَوْل": "يَا لَلْهَوْل: what a horror", "لَلْهَوْلِ": "the same", "لَلْعَجَب": "يَا لَلْعَجَب: how strange",
      "يَمْلَؤُهَا": "fills it: the hamza sits on و before a suffix",
      "كُمْبْيُوتَر": "computer, as people say it", "فَلْنُسَمِّهَا": "let us call it", "فَلْنُسَمِّهِ": "let us call it",
      "ضِفْدَعَة": "ḍifdaʿa, one frog", "ثَرْ": "the sound of chatting",
      "مَعْلِشّ": "Egyptian: never mind", "بُوه": "Italian boh", "يُسْعِدْ": "Levantine greeting", "تْرِيق": "Maltese triq", "بِيب": "Maltese bieb", "حُبْز": "Maltese ħobż", "بِلْت": "Maltese belt", "مْدِينَة": "Maltese Mdina", "كُونْت": "Maltese kont", "إِلْ": "Maltese il-", "أَعْطُونِي": "give me", "انْصَحُونِي": "advise me", "دَارْسِينَا": "darsena", "وَصَايَايَ": "my counsels", "الكَاسِي": "in the verse of al-Ḥuṭayʾa", **{w: "a verb that «sofa» never had (Mastery 87)" for w in "كَنَبَ يَكْنُبُ كُنُوبًا وَكَنَبَ وَكَنَّبَ وَكَانَبَ وَأَكْنَبَ وَتَكَنَّبَ وَتَكَانَبَ وَانْكَنَبَ وَاكْتَنَبَ وَاكْنَبَّ وَاسْتَكْنَبَ وَاكْنَوْنَبَ كَنَّبَ كَانَبَ أَكْنَبَ تَكَنَّبَ تَكَانَبَ انْكَنَبَ اكْتَنَبَ اكْنَبَّ اسْتَكْنَبَ اكْنَوْنَبَ كَنَبٌ اسْتَخْبَزْتَ وَاسْتَخْبَزَ اسْتَخْبَزَ".split()}, "فَاعِلُنْ": "a foot of verse", "فَعِلُنْ": "a foot of verse", "الدَّخُولِ": "a place in the same verse", "تَأْخِيرَة": "one delay, in the saying", "أَكْوِيهِ": "I iron it", "انْتَظِرُونِي": "wait for me", "بَحِبّ": "Egyptian: I love", "هَيْدَا": "Lebanese: this", "فِيي": "Lebanese: I can", "زِين": "Gulf: well", "مَسَاك": "Levantine greeting", "يْهِمِّك": "Levantine: matters to you",
      "شْلُونَك": "Gulf, Iraq: how are you", "هَلَا": "Gulf, Iraq: hello", "عَسْلَامَة": "Tunisian: hello", "لَابَاس": "Maghrebi: fine", "شَكُو": "Iraqi: what is there",
      "مَاكُو": "Iraqi: there is not", "بَرْشَا": "Tunisian: a lot", "هْوَايَة": "Iraqi: a lot", "يَعْطِيكِ": "Levantine: gives you", "يْعَاوْنِك": "Moroccan: helps you",
      "كْتِير": "Levantine: a lot", "قَوِي": "Egyptian, Yemeni: a lot", "وَايِد": "Gulf: a lot", "بَزَّاف": "Maghrebi: a lot",
      "مَوْلَايَ": "my lord", "فُلْفُل": "pepper (Hans Wehr)", "فُلْفُلًا": "the same", "مَشْيَة": "one walk", "جِلْسَة": "a way of sitting",
      "كَبِرْتَ": "you have grown up: كَبِرَ of age",
      "لَاكِنَّ": "misspelt on purpose, Mastery 13", "لَاكِنْ": "the same", "لَاكِنَّنِي": "the same",
      "دِلْوَقْتِي": "now, Egypt", "هَلَّأ": "now, Lebanon and Jordan", "دَابَا": "now, Morocco"}
OK |= {f"{who}قْرَؤُ{it}": "he reads it: the hamza sits on و before a suffix (the dictionary writes يَقْرَأُهُ)" for who in ("أَ", "تَ", "يَ", "نَ") for it in ("هُ", "هَا", "هُمْ")}

LETTERS = "ءآأؤإئابةتثجحخدذرزسشصضطظعغفقكلمنهويى"
HAMZA = "ءأإؤئ"
SUN = "تثدذرزسشصضطظلن"
VOWELS = {"\u064e": "a", "\u064f": "u", "\u0650": "i", "\u0652": "0", "\u064b": "an", "\u064c": "un", "\u064d": "in", "\u0670": "ā"}
SIGN = {v: k for k, v in VOWELS.items()}
SHADDA = "\u0651"
MARKS = "".join(VOWELS) + SHADDA
AR = f"{LETTERS}ٱـ{MARKS}"
WORD = re.compile(f"[{AR}]+")


# ---------------------------------------------------------------- a word as letters with their signs
def units(word):
    """كِتَّ -> [["ك", False, "i"], ["ت", True, "a"]]: letter, šadda, vowel ("0" sukūn, "ā" dagger alif, "" none), the signs in any order."""
    out = []
    for c in word:
        if c == SHADDA and out:
            out[-1][1] = True
        elif c in VOWELS and out:
            v = VOWELS[c]
            out[-1][2] = "ā" if {v, out[-1][2]} == {"a", "ā"} else v
        elif c not in MARKS and c != "ـ":
            out.append([c, False, ""])
    return out


def spell(us):
    return "".join(c + (SHADDA if s else "") + SIGN.get(v, "") for c, s, v in us)


def bare(word):
    return "".join(c for c in word if c in LETTERS + "ٱ").replace("ٱ", "ا")


def plain(word):
    """The letters as the lists and careless texts write them: no signs, no hamza on alif, ي for ى, ه for ة."""
    return bare(word).translate(str.maketrans("أإآىة", "اااي" + "ه"))


def long(us, i):
    """Is letter i a long vowel: ا or ى after a, و after u, ي after i, with no sign of its own?"""
    c, s, v = us[i]
    return i > 0 and not s and v == "" and us[i - 1][2] == {"ا": "a", "ى": "a", "و": "u", "ي": "i"}.get(c, "-")


def tidy(us):
    """A dictionary's spelling in ours: no sign on hamzat al-waṣl nor on the article's lām before it, the tanwīn before its alif, a fatḥa before
    every ا and ى that is long, none before the silent alif of كَتَبُوا."""
    us = [list(u) for u in us]
    for i, u in enumerate(us):
        if u[0] in "اى" and u[2] in ("an", "a") and i:
            us[i - 1][2], u[2] = u[2], ""
    for i in range(1, len(us)):
        silent = us[i][0] == "ا" and i == len(us) - 1 and us[i - 1][0] == "و" and long(us, i - 1)
        if us[i][1:] == [False, ""] and us[i - 1][2] == "" and us[i - 1][0] not in "اىآٱ" and not silent:
            if us[i][0] in "اى":
                us[i - 1][2] = "a"
            elif us[i][0] in "وي" and us[i - 1][0] not in "وي":
                us[i - 1][2] = "u" if us[i][0] == "و" else "i"
    for i, u in enumerate(us):
        if u[0] == "ٱ" or u[0] == "ا" and u[2] in ("i", "u"):
            us[i] = ["ا", False, ""]
            if i > 1 and us[i - 1][0] == "ل" and us[i - 2][0] in "ال" and us[i - 1][2] == "i":
                us[i - 1][2] = ""
    return us


# ---------------------------------------------------------------- the dictionary
KEEP = ("pos", "asp", "vox", "mod", "per", "gen", "num", "stt", "cas", "enc0", "prc0", "form_gen", "form_num", "rat")
PARTICLE = re.compile("part|conj|prep|pron|interj|verb_pseudo|adv_interrog|adv_rel")


def features(text):
    return dict(re.findall(r"(?:^| )(\w+):(\S*)", text))


def build(folder):
    folder = Path(folder)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    new = DATA.with_suffix(".new")
    new.unlink(missing_ok=True)
    db = sqlite3.connect(new)
    db.executescript("""CREATE TABLE stem(letters, cat, voc, lex, root, lp REAL, gloss, feats); CREATE TABLE wiki(letters, voc, lemma INT, tags);
        CREATE TABLE lemma(id INTEGER PRIMARY KEY, letters, voc, pos, gender, gloss, plurals); CREATE TABLE said(voc, roman);
        CREATE TABLE level(letters PRIMARY KEY, level, per_million REAL); CREATE TABLE count(letters PRIMARY KEY, place INT); CREATE TABLE part(name PRIMARY KEY, json);""")
    # ---- the morphological database
    tables, section = defaultdict(list), ""
    with zipfile.ZipFile(folder / "calima-msa-r13-0.4.0.zip") as z:
        name = next(n for n in z.namelist() if n.endswith("morphology.db"))
        for line in io.TextIOWrapper(z.open(name), encoding="utf-8"):
            line = line.rstrip("\n")
            if line.startswith("###"):
                section = line.strip("#")
            elif section in ("PREFIXES", "SUFFIXES"):
                _, cat, text = (line.split("\t") + [""])[:3]
                f = features(text)
                tables[section].append([f.get("diac", ""), cat, f.get("bw", ""), {k: f[k] for k in KEEP if k in f}])
            elif section == "STEMS":
                _, cat, text = line.split("\t")
                f = features(text)
                if f["pos"] in ("abbrev", "punc", "latin", "digit") or not f["diac"]:
                    continue
                voc = f["diac"].replace("#", "")
                db.execute("INSERT INTO stem VALUES(?,?,?,?,?,?,?,?)", (bare(voc), cat, voc, f["lex"].rsplit("_", 1)[0], f.get("root", ""), float(f["lex_logprob"]),
                                                                        f["gloss"].replace("_", " "), json.dumps({k: f[k] for k in KEEP if k in f and f[k] not in ("na", "0")})))
            elif section.startswith("TABLE"):
                tables[section[-2:]].append(line)
    db.executemany("INSERT INTO part VALUES(?,?)", ((k, json.dumps(v)) for k, v in tables.items()))
    # ---- Wiktionary: every form of every lemma, with its tags; and its romanisation, to test translit_ar.py
    skip = {"table-tags", "inflection-template", "romanization", "root", "class", "alternative"}
    for n, line in enumerate(gzip.open(folder / "Arabic.jsonl.gz", "rt", encoding="utf-8")):
        e = json.loads(line)
        senses = [s for s in e.get("senses", []) if s.get("glosses")]
        forms = [f for f in e.get("forms", []) if WORD.fullmatch(f["form"].replace(" ", "")) and not skip & set(f.get("tags", []))]
        head = next((f for f in forms if "canonical" in f["tags"]), None)
        if e["pos"] in ("character", "symbol", "punct", "suffix", "prefix", "root") or not senses or not head:
            continue
        # A page of a mere form (كَتَبْتُ) repeats its lemma's table: only the form itself is kept, for its lemma gives the rest.
        of_a_form = all("form-of" in s.get("tags", []) and not {"noun-from-verb", "participle"} & set(s["tags"]) for s in senses)
        gloss = "; ".join(dict.fromkeys(s["glosses"][-1] for s in senses))[:160]
        gender = next((g for g in ("masculine", "feminine") if g in head["tags"]), "")[:1]
        plurals = " ".join(dict.fromkeys(f["form"] for f in forms if f["tags"] == ["plural"]))
        db.execute("INSERT INTO lemma VALUES(?,?,?,?,?,?,?)", (n, bare(head["form"]), head["form"], e["pos"], gender, gloss, plurals))
        for form, tags, roman in dict.fromkeys((f["form"], " ".join(sorted(f["tags"])), f.get("roman", "")) for f in ([head] if of_a_form else forms)):
            if " " not in form:
                db.execute("INSERT INTO wiki VALUES(?,?,?,?)", (bare(form), form, n, tags))
                if roman and "informal" not in tags:
                    db.execute("INSERT INTO said VALUES(?,?)", (form, roman))
    # ---- levels and counts
    for word, level, count in csv.reader(open(folder / "ar_m3.csv", encoding="utf-8"), delimiter=";"):
        for w in re.split(r"[\s/،,()]+", word):
            old = db.execute("SELECT level FROM level WHERE letters=?", (plain(w),)).fetchone()
            if WORD.fullmatch(w) and (not old or level < old[0]):
                db.execute("INSERT OR REPLACE INTO level VALUES(?,?,?)", (plain(w), level, float(count or 0)))
    for place, line in enumerate(open(folder / "ar_50k.txt", encoding="utf-8"), 1):
        if WORD.fullmatch(w := line.split()[0]):
            db.execute("INSERT OR IGNORE INTO count VALUES(?,?)", (plain(w), place))
    db.executescript("CREATE INDEX s ON stem(letters); CREATE INDEX x ON stem(lex); CREATE INDEX w ON wiki(letters); CREATE INDEX l ON lemma(letters);")
    for t in ("stem", "wiki", "lemma", "said", "level", "count"):
        print(t, db.execute(f"SELECT count(*) FROM {t}").fetchone()[0])
    db.commit()
    db.execute("VACUUM")
    db.close()
    new.replace(DATA)


class Analysis:
    """One reading of a written word: us, its letters with every sign, the ending too; pre, what is prefixed (وَ, بِ, ال, سَ); f, its features."""
    __slots__ = ("us", "lex", "root", "lp", "gloss", "f", "pre", "source")

    def __init__(self, *values):
        for name, value in zip(self.__slots__, values):
            setattr(self, name, value)

    def __getattr__(self, name):
        return self.f.get(name, "")

    def __repr__(self):
        return f"<{spell(self.us)} {self.lex} {self.f} {self.pre} {self.lp}>"

    @property
    def the(self):
        return "ال" in self.pre or self.pre[-1:] == ("ل",)

    @property
    def gender(self):
        return self.gen if self.gen in ("m", "f") else self.form_gen

    @property
    def number(self):
        return self.num if self.num in ("s", "d", "p") else self.form_num

    @property
    def nominal(self):
        return self.pos.startswith(("noun", "adj"))


WIKI_POS = {"name": "noun_prop", "particle": "part", "intj": "interj", "num": "noun_num"}
ENDS = {"nominative": "n", "accusative": "a", "genitive": "g"}


def wiki_features(tags, pos, gender):
    f = {"pos": WIKI_POS.get(pos, pos), "num": "p" if tags & {"plural", "paucal"} else "d" if "dual" in tags else "s"}
    f["gen"] = "f" if "feminine" in tags else "m" if "masculine" in tags else gender if f["num"] == "s" else ""
    if pos == "verb" and tags & {"noun-from-verb", "participle"}:
        f["pos"] = "noun" if "noun-from-verb" in tags else "adj"
    elif pos == "verb":
        f["asp"] = "c" if "imperative" in tags else "p" if tags & {"past", "canonical"} else "i"
        f["mod"] = "s" if "subjunctive" in tags else "j" if "jussive" in tags else "i"
        f["per"] = next((n for n, t in (("1", "first-person"), ("2", "second-person")) if t in tags), "3")
    if case := next((c for t, c in ENDS.items() if t in tags), None):
        f["cas"], f["stt"] = case, "d" if "definite" in tags else "c" if "construct" in tags else "i"
    return f


def proclitics(letters):
    """(what is prefixed, the rest): وبالبيت gives (), (وَ), (وَ, بِ), (وَ, بِ, ال)."""
    out = [((), letters)]
    for conj in ("", "و", "ف"):
        rest = letters[len(conj):]
        if not letters.startswith(conj) or len(rest) < 2:
            continue
        first = (conj + "\u064e",) if conj else ()
        if conj:
            out.append((first, rest))
        if rest.startswith("ال") and len(rest) > 3:
            out.append((first + ("ال",), rest[2:]))
        if rest[0] == "س" and len(rest) > 3 and rest[1] in "أتين":
            out.append((first + ("س\u064e",), rest[1:]))  # سَيُسْتَعْمَل: AraMorph has few passives of the forms II–X
        if rest[0] == "أ" and len(rest) > 3 and rest[1] in "أتين":
            out.append((first + ("أ\u064e",), rest[1:]))  # أَتَظُنّ «do you think»
        if rest[0] == "ل" and len(rest) > 3 and rest[1] in "أتين":
            out.append((first + ("ل\u064e",), rest[1:]))  # إِنَّنِي لَأَخْسَر
        for prep in "بكل":
            if rest.startswith(prep) and len(rest) > 2:
                sign = first + (prep + ("\u064e" if prep == "ك" else "\u0650"),)
                out.append((sign, rest[1:]))
                if rest[1:3] == "ال" and prep != "ل" and len(rest) > 4:
                    out.append((sign + ("ال",), rest[3:]))
                if rest[:2] == "لل" and len(rest) > 3:
                    out.append((sign + ("ل",), rest[2:]))
    return out


ENCLITICS = {"هُ": "3ms_x", "هَا": "3fs_x", "هُمْ": "3mp_x", "هُنَّ": "3fp_x", "هُمَا": "3d_x", "كَ": "2ms_x", "كِ": "2fs_x", "كُمْ": "2mp_x", "كُنَّ": "2fp_x", "كُمَا": "2d_x", "نَا": "1p_x", "ي": "1s_x", "نِي": "1s_x"}


def enclitics(letters):
    """(the word, its -an with alif, its suffix): كتابه gives كتابه and كتاب + هُ; سيارته also سيارة + هُ."""
    out = [(letters, False, "")]
    if letters.endswith("ا") and len(letters) > 3:
        out.append((letters[:-1], True, ""))
    for e in ENCLITICS:
        stem = letters.removesuffix(bare(e))
        if stem != letters and len(stem) > 1:
            out.append((stem, False, e))
            if stem[-1] in "تا":
                out.append((stem[:-1] + {"ت": "ة", "ا": "ى"}[stem[-1]], False, e))
    return out


class Dictionary:
    def __init__(self):
        self.db = sqlite3.connect(f"file:{DATA}?mode=ro", uri=True)
        table = {k: json.loads(v) for k, v in self.db.execute("SELECT name, json FROM part")}
        self.ab, self.bc, self.ac = (set(table[k]) for k in ("AB", "BC", "AC"))
        self.prefixes, self.suffixes = defaultdict(list), defaultdict(list)
        for diac, cat, bw, f in table["PREFIXES"]:
            pre = tuple(p.split("/")[0] for p in bw.split("+") if p and not re.search(r"/IV\d", p))
            if diac.endswith("لِل"):
                pre = (*pre[:-1], "ل")
            self.prefixes[bare(diac)].append((diac, cat, pre, f))
        for diac, cat, bw, f in table["SUFFIXES"]:
            mood = re.search(r"MOOD:(\w+)", bw)
            f = {**f, "mod": mood[1].lower() if mood else "isj" if "IVSUFF_SUBJ:FP" in bw else ""}
            if m := re.match("ه(ما|م|ن)", diac):  # the database leaves the vowel of هُمْ out after some stems
                diac = "هُ" + diac[1:]
            self.suffixes[bare(diac)].append((diac, cat, f))

    @lru_cache(None)
    def stems(self, letters):
        return [(*row[:6], json.loads(row[6])) for row in self.db.execute("SELECT cat, voc, lex, root, lp, gloss, feats FROM stem WHERE letters=?", (letters,))]

    @lru_cache(None)
    def wiki(self, letters):
        rows = self.db.execute("SELECT w.voc, w.tags, l.pos, l.gender, l.gloss, l.voc FROM wiki w JOIN lemma l ON l.id=w.lemma WHERE w.letters=?", (letters,))
        return [(voc, set(tags.split()), *more) for voc, tags, *more in rows if "obsolete" not in tags]

    @lru_cache(None)
    def analyses(self, letters):
        """Every reading of these letters (no signs), the ending in full; the likeliest first."""
        out = {}

        attested = {}

        def add(us, lex, root, lp, gloss, f, pre, source):
            voc = spell(us)
            same = voc, f["pos"], f.get("asp")
            if source == "calima":
                if f["pos"] == "noun_prop" and len(us) < 3:
                    return  # هُو, the Ho of Ho Chi Minh
                lp = max(lp, -6.5)
                attested[same] = max(lp, attested.get(same, -99))
            elif source == "wiki":  # Wiktionary has no counts: as likely as the database says, else rather rare
                lp = attested.get(same, -4.8) - 0.1
            out.setdefault((voc, lex, pre, *sorted(f.items())), Analysis(us, lex, root, lp, gloss, f, pre, source))

        for p in range(min(6, len(letters)) + 1):
            for s in range(min(8, len(letters) - p - 1) + 1) if letters[:p] in self.prefixes else ():
                suffixes = self.suffixes.get(letters[len(letters) - s:], ())
                for cat, voc, lex, root, lp, gloss, f in self.stems(letters[p:len(letters) - s]) if suffixes else ():
                    for diac, pcat, pre, pf in self.prefixes[letters[:p]]:
                        for sdiac, scat, sf in suffixes if f"{pcat} {cat}" in self.ab else ():
                            if f"{cat} {scat}" in self.bc and f"{pcat} {scat}" in self.ac:
                                for us, mood in readings(diac, voc, sdiac, cat, pre, f, sf):
                                    add(us, lex, root, lp, gloss, {k: v for k, v in {**f, **pf, **sf, **mood}.items() if v}, pre, "calima")
        for pre, rest in proclitics(letters):
            article = pre[-1:] in (("ال",), ("ل",))
            for stem, tail, suffix in enclitics(rest):
                if article and suffix:
                    continue
                for voc, tags, pos, gender, gloss, lemma in self.wiki(stem):
                    if article and tags & {"definite", "construct", "indefinite"} and tags & set(ENDS) | tags & {"definite"} and article or pre and pre[-1][0] in "بكلا" and pre[-1] != "ل\u064e" and pos not in ("noun", "adj", "name", "num", "pron"):
                        continue
                    f, us = wiki_features(tags, pos, gender), tidy(units(voc))
                    if pre[-1:] in (("س\u064e",), ("ل\u064e",), ("أ\u064e",)) and (f["pos"], f.get("asp"), f.get("mod")) != ("verb", "i", "i"):
                        continue
                    if suffix:
                        # the ending is said before a suffix; the ى of a verb or a noun is an alif there (رَآهُ apart)
                        if f["pos"] == "verb" and tags & {"noun-from-verb", "participle"} or not (pos == "verb" or "construct" in tags) or us[-1][2] in ("", "an", "un", "in") and not long(us, len(us) - 1):
                            continue
                        if us[-1][0] in "ةى":
                            us[-1][0] = {"ة": "ت", "ى": "ا"}[us[-1][0]]
                        e = units(suffix)
                        if e[0] == ["ه", False, "u"] and suffix not in ("هَا",) and (us[-1][2] == "i" or us[-1][0] == "ي" and us[-1][2] in ("", "0")):
                            e[0][2] = "i"
                        if suffix == "ي":
                            if pos == "verb" or us[-1][2] != "i":
                                continue
                        us, f = us + e, {**f, "enc0": ENCLITICS[suffix]}
                    own = ()
                    if stem.startswith("ال") and ("definite" in tags or pos == "name"):
                        own = ("ال",)
                        us[1][2] = "" if us[1][2] == "0" else us[1][2]
                    if article and us[0][0] in SUN:
                        us[0][1] = True
                    if us[-1][2] == "" and PARTICLE.match(f["pos"]) and us[-1][0] not in "اىوي":
                        us[-1][2] = "0"
                    if tags <= {"canonical", "plural", "masculine", "feminine", "collective", "singulative"} and us[-1][2] == "" and f["pos"].startswith(("noun", "adj")):
                        f["any"] = "yes"  # a form with no table of its endings
                    if tail:
                        if not f.get("any"):
                            continue
                        us = [*us[:-1], [*us[-1][:2], "an"], ["ا", False, ""]]
                    add([u for part in pre for u in units(part)] + us, lemma, "", -4.6, gloss, f, pre + own, "wiki")
            for word in (*NAMES, *OK):
                if bare(word) == rest and pre[-1:] not in (("س\u064e",), ("ل\u064e",), ("أ\u064e",)):
                    us = units(word)
                    us[0][1] = pre[-1:] in (("ال",), ("ل",)) and us[0][0] in SUN
                    add([u for part in pre for u in units(part)] + us, word, "", -2.5, "", {"pos": "noun_prop" if word in NAMES else "other"}, pre, "course")
        for a in [*out.values()]:
            # فَلْيَذْهَبْ «let him go»: after وَ and فَ this لِ has a sukūn
            if a.pre[:2] in (("وَ", "لِ"), ("فَ", "لِ")) and a.pos == "verb" and "j" in a.mod:
                add([a.us[0], ["ل", False, "0"], *a.us[2:]], a.lex, a.root, a.lp, a.gloss, {**a.f, "mod": "j"}, a.pre, a.source)
        return sorted(out.values(), key=lambda a: -a.lp)

    @lru_cache(None)
    def fitting(self, word):
        """The readings that a written word allows: the same signs, but the last letter may be bare."""
        us = units(word)
        return [a for a in self.analyses(bare(word)) if fits(us, a.us) or a.any and us[-1][2] in ("a", "i", "u", "un", "in") and fits([*us[:-1], [*us[-1][:2], ""]], a.us)]

    def level(self, a_word):
        return (self.db.execute("SELECT level FROM level WHERE letters=?", (plain(a_word),)).fetchone() or [""])[0]

    def place(self, a_word):
        return (self.db.execute("SELECT place FROM count WHERE letters=?", (plain(a_word),)).fetchone() or [0])[0]

    @lru_cache(None)
    def plurals(self, word):
        """The plurals of a singular: {plural: the sources that give it}."""
        us, out = units(word), defaultdict(set)
        ending = lambda stem, v, tail: spell([*stem[:-1], [stem[-1][0], stem[-1][1], v], *units(tail)])  # noqa: E731
        for a in self.fitting(word):
            if a.source != "calima" or not a.nominal or a.number != "s" or a.pre:
                continue
            for voc, cat, f in self.db.execute("SELECT voc, cat, feats FROM stem WHERE lex=?", (a.lex,)):
                f, stem = json.loads(f), tidy(units(voc))
                if f["pos"][:3] not in ("nou", "adj"):
                    continue
                if f.get("num") == "p":
                    out[spell(stem)].add("calima")
                if cat.removesuffix("_L") in ("Nall", "NAt", "NduAt", "NapAt", "N/At"):
                    out[ending(stem, "a", "ات")].add("calima")
                if cat.removesuffix("_L") == "Nall":
                    out[ending(stem, "u", "ون")].add("calima")
        for voc, plurals in self.db.execute("SELECT voc, plurals FROM lemma WHERE letters=? AND plurals<>''", (bare(word),)):
            if fits(us, tidy(units(voc)), True):
                for p in plurals.split():
                    out[spell(tidy(units(p)))].add("wiki")
        return dict(out)

    @lru_cache(None)
    def singular_gender(self, lex, pos):
        """The gender of one of them: كُتُب counts as masculine, for كِتَاب is. "" when the dictionary does not say one."""
        found = set()
        for f, cat in self.db.execute("SELECT feats, cat FROM stem WHERE lex=?", (lex,)):
            f = json.loads(f)
            if f["pos"] == pos and f.get("num") != "p" and not cat.startswith("NAt"):
                found.add(f["gen"] if f.get("gen") in ("m", "f") else "f" if cat.startswith(("Napdu", "NapAt", "Nap", "N-|t")) else f.get("form_gen"))
        name = tidy(units(lex))
        found |= {g for g, voc in self.db.execute("SELECT gender, voc FROM lemma WHERE letters=? AND pos='noun' AND gender<>''", (bare(lex),)) if tidy(units(voc)) == name}
        return found.pop() if len(found) == 1 else ""


def readings(diac, voc, sdiac, cat, pre, f, sf):
    """The signs of prefix + stem + suffix. An imperfect with no suffix has three moods; a noun with none has no ending."""
    stem = units(voc)
    if pre[-1:] in (("ال",), ("ل",)) and stem[0][0] in SUN:
        stem[0][1] = True
    us = tidy(units(diac + spell(stem) + sdiac))
    if us[-1][0] == "ا" and us[-1][1:] == [False, ""] and len(us) > 1 and us[-2][0] == "ا":
        return
    imperfect = f["pos"] == "verb" and cat.startswith("IV") and not sdiac
    ends = lambda v, k=1: [*us[:-k], [*us[-k][:2], v], *us[len(us) - k + 1:]]  # noqa: E731
    suffix = len(units("ا" + sdiac)) - 1
    if sf.get("enc0", "").startswith("3ms") and us[-1] == ["ه", False, ""]:  # its vowel is in no entry of the database
        us = ends("i" if us[-2][2] == "i" or us[-2][0] == "ي" and us[-2][2] in ("", "0") else "u")
    if f["pos"] == "verb" and cat.startswith("IV") and suffix and "dobj" in sf.get("enc0", "") and us[-suffix - 1][2] == "" and not long(us, len(us) - suffix - 1) and us[-suffix - 1][0] not in "اىآ":
        double = us[-suffix - 1][1]
        if not cat.startswith("IV_C"):
            yield ends("u", suffix + 1), {"mod": "i"}
            yield ends("a", suffix + 1), {"mod": "sj" if double else "s"}
        if not cat.startswith("IV_V") and not double:
            yield ends("0", suffix + 1), {"mod": "j"}
        return
    if f["pos"] != "verb" and suffix and sf.get("enc0") and us[-suffix - 1][2] == "" and not long(us, len(us) - suffix - 1) and us[-suffix - 1][0] not in "اىآ" and sdiac[0] in "هكن":
        return  # بَيْتهُ: before a suffix the ending is said
    c, double, vowel = us[-1]
    if vowel or c in "اىآ" or long(us, len(us) - 1):
        yield us, {"mod": "j" if vowel else "is"} if imperfect else {}
        return
    if imperfect:
        if not cat.startswith("IV_C"):
            yield ends("u"), {"mod": "i"}
            yield ends("a"), {"mod": "sj" if double else "s"}
        if not cat.startswith("IV_V") and not double:
            yield ends("0"), {"mod": "j"}
    elif (f["pos"] == "verb" or PARTICLE.match(f["pos"]) or sf.get("enc0")) and not double:
        yield ends("0"), {}
    else:
        yield us, {}


def fits(ours, theirs, loose=False):
    """Do our signs say this reading? The last letter may stand bare, unless that makes it another sound (هُو for هُوَ)."""
    if len(ours) != len(theirs) or any(a[0] != b[0] for a, b in zip(ours, theirs)) or any(a[1:] != b[1:] for a, b in zip(ours[:-1], theirs[:-1])):
        return False
    double, vowel, double2, vowel2 = *ours[-1][1:], *theirs[-1][1:]
    if double != double2 or vowel == vowel2:
        return double == double2
    if loose and not (vowel and vowel2):
        return True
    return vowel == "" and vowel2 != "0" and not long(ours, len(ours) - 1)


# ---------------------------------------------------------------- one word
SWAPS = {"ا": "أإآى", "أ": "اإؤئء", "إ": "اأ", "آ": "اأ", "ؤ": "وئءأ", "ئ": "يؤءأ", "ء": "أئؤ", "ي": "ىئ", "ى": "يا", "ه": "ة", "ة": "هت", "و": "ؤ", "ت": "ة"}
NAMED = {"0": "sukūn", "ā": "dagger alif", "": "no sign", "an": "-an", "un": "-un", "in": "-in"}


def wasl(word):
    """Does the word begin with hamzat al-waṣl, the article's too?"""
    return units(word)[:1] == [["ا", False, ""]]


def distance(ours, theirs):
    """How many signs differ; one that is only missing counts half."""
    sign = lambda x, y: 0 if x == y else 0.5 if x == "" or {x, y} == {"a", "ā"} else 1  # noqa: E731
    n = sum((a[0] != b[0]) + (a[1] != b[1]) + sign(a[2], b[2]) for a, b in zip(ours[:-1], theirs[:-1]))
    a, b = ours[-1], theirs[-1]
    return n + (a[0] != b[0]) + (a[1] != b[1]) + (0 if a[2] == "" and b[2] != "0" else sign(a[2], b[2]))


@lru_cache(None)
def nearest(d, word):
    """The readings closest to a word that none fits, one letter perhaps written wrong (hamza, ى, ة): [(distance, reading)]."""
    letters, ours = bare(word), units(word)
    other = [letters[:i] + x + letters[i + 1:] for i, c in enumerate(letters) for x in SWAPS.get(c, "") if x != "ة" or i == len(letters) - 1]
    found = {}
    for w in (letters, *other):
        for a in d.analyses(w):
            key = spell([*a.us[:-1], [*a.us[-1][:2], ""]]) if a.us[-1][2] != "0" else spell(a.us)
            n = distance(ours, a.us)
            if key not in found or n < found[key][0]:
                found[key] = (n, a)
    return sorted(found.values(), key=lambda x: (x[0], -x[1].lp))


def shown(a, ours):
    """The right form, its ending bare when ours is."""
    us = [list(u) for u in a.us]
    if ours[-1][2] == "" and us[-1][2] != "0":
        us[-1][2] = ""
    return spell(us)


def why_not(ours, a):
    """What the written word has different from the reading a, in words."""
    out, theirs = [], a.us
    for i, (x, y) in enumerate(zip(ours, theirs)):
        last = i == len(ours) - 1
        article = i > 1 and ours[i - 1][0] == "ل" and ours[i - 2][0] in "ال" and a.the and ours[i - 1][2] == ""
        if x[0] != y[0]:
            out.append("the hamza" if {x[0], y[0]} & set(HAMZA + "آ") else f"{y[0]}, not {x[0]}")
        if x[1] != y[1]:
            out.append((f"šadda on the sun letter {y[0]}" if article else f"šadda on {y[0]}") if y[1] else f"no šadda on the moon letter {y[0]}" if article else f"no šadda on {y[0]}")
        if x[2] != y[2] and not (last and x[2] == "" and y[2] != "0"):
            if last and x[2] == "0":
                out.append("no sukūn at the end: the ending is not said, the letter stands bare")
            elif last and x[2] == "":
                out.append(f"a real sukūn on the last {y[0]}")
            else:
                out.append(f"{NAMED.get(y[2], y[2])} on {y[0]}, not {NAMED.get(x[2], x[2])}")
    return "; ".join(dict.fromkeys(out)) or "without the vowel of the last letter it would be a long one"


def emphatic(d, word):
    """لَأَدْفَعَنَّهُ, after an oath: the present inside it, أَدْفَعَ, when the dictionaries have it."""
    m = re.fullmatch("(?:[وف]\u064e)?ل\u064e([أتني][\u064e\u064f].*\u064e|آ.*\u064e)ن[\u0651\u064e]{2}(?:ه[\u064f\u064e]ا?|ك|ن[\u0650\u064e][يا])?", word)
    return next((x for x in (m[1], m[1][:-2] + "ى") if d.fitting(x)), None) if m else None


def word_findings(d, word, linked):
    """(certain, word, why) for the signs of one word. linked: the next word begins with hamzat al-waṣl, so a sukūn has turned into a vowel."""
    ours = units(word)
    if emphatic(d, word):
        return
    if "ٱ" in word:
        yield True, word, "no ٱ: a bare ا"
    if "ـ" in word:
        yield True, word, "no tatweel"
    if re.search("ا\u064b", word):
        yield True, word, "the two signs of -an stand on the letter before the alif: " + spell(tidy(ours))
    if re.search(f"^[{MARKS}]", word) or re.search("([\u064e\u064f\u0650\u0652\u064b-\u064d])\\1|[\u064f\u0650\u0652][\u064e\u064f\u0650\u0652]|\u064e[\u064f\u0650\u0652]|\u0651\u0651", word.replace(SHADDA, "") if SHADDA * 2 not in word else word):
        yield True, word, "a sign too many"
    if len(ours) < 2:
        return
    if ours[0][0] in "اٱ" and ours[0][2] in ("a", "i", "u") and not (len(ours) == 2):
        yield True, word, f"hamzat al-waṣl carries no sign: {spell([['ا', False, ''], *ours[1:]])}"
        ours[0] = ["ا", False, ""]
    at = next((i for i in range(1, min(4, len(ours) - 1)) if ours[i] == ["ل", False, "0"] and ours[i - 1] == ["ا", False, ""]), None)
    if at:
        without = [*ours[:at], ["ل", False, ""], *ours[at + 1:]]
        if any(a.the for a in d.fitting(spell(without))):
            yield True, word, f"the article's ل carries no sukūn: {spell(without)}"
            ours = without
    us = tidy([["ا", s, v] if c == "ٱ" else [c, s, v] for c, s, v in ours])
    if us != ours and d.fitting(spell(us)):
        i = next(i for i in range(len(us)) if us[i] != ours[i])
        if ours[i][2] == "":
            yield True, word, f"no sign on {ours[i][0]}: {spell(us)}"
        ours = us
    if found := d.fitting(spell(ours)):
        # a reading, but the slip of a letter is a much commoner word: إِبْن, سَيَّارَه
        slips = [[["ا", False, ""], *ours[1:]]] if ours[0][0] in "أإ" else []
        if ours[-1] == ["ه", False, ""] and found[0].enc0.startswith("3ms"):
            slips.append([*ours[:-1], ["ة", False, ""]])
        for slip in slips:
            meant = d.fitting(spell(slip))
            if meant and meant[0].lp > found[0].lp + 0.8:
                yield True, word, f"{spell(slip)}: {why_not(ours, meant[0])}"
        return
    if linked and ours[-1][2] in ("i", "u", "a"):
        kept = [*ours[:-1], [*ours[-1][:2], "0"]]
        if ours[-1][0] == "ي" and ours[-1][2] == "a" and any(a.enc0.startswith("1s") for a in d.fitting(spell([*ours[:-1], ["ي", False, ""]]))):
            return  # هِوَايَتِيَ المُفَضَّلَة: the other form of the suffix ـِي
        link = "a" if spell(kept) in ("مِنْ", "وَمِنْ") else "u" if re.search("[كهت][ُِ]مْ$|تُمْ$|أَنْتُمْ$", spell(kept)) else "u" if kept[-1][0] == "و" and len(kept) > 2 and spell(kept) not in ("وَلَوْ", "وَأَوْ", "فَلَوْ") else "i"
        if d.fitting(spell(kept)):
            if ours[-1][2] != link and not (link == "a" and ours[-1][2] == "i") and not (link == "u" and ours[-1][2] == "i" and "هِمْ" in spell(kept)):
                yield True, word, f"before hamzat al-waṣl: {spell([*kept[:-1], [*kept[-1][:2], link]])}"
            return
    if linked and spell(ours).endswith("وُا") and d.fitting(spell(ours)[:-2] + "\u0652ا"):
        return
    near = nearest(d, spell(ours))
    missing = [i for i, u in enumerate(ours[:-1]) if u[2] == "" and not long(ours, i) and u[0] not in "اآى" and not (u[0] == "ل" and i and ours[i - 1][0] in "ال" and not u[1])]
    sun = re.match("(?:[وف]َ)?(?:[بك][َِ])?ال([تثدذرزسشصضطظن])(?!ّ)", spell(ours))
    if not near:
        if missing or sun:
            yield True, word, f"no sign on {ours[missing[0]][0]}" if missing else f"šadda on the sun letter {sun[1]}"
        return (yield False, word, "not in the dictionaries")
    n, best = near[0]
    # Certain: a sign that is not there; and a wrong one when the word meant is a common one, for a rare word may be missing from the dictionaries.
    common = best.source == "course" or best.source == "calima" and best.lp > -4.9 or d.level(best.lex.split("-")[0]) or d.level(bare(word))
    certain = bool(missing or sun or {x[0] for x in ours} & set("إ") and any(u[0] == "إ" and u[2] != "i" for u in ours) or common and n <= 2)
    if n > 1 and any(x[0] != y[0] and not {x[0], y[0]} & set(HAMZA + "آ") for x, y in zip(ours, best.us)):
        certain = False
    if not missing and (m := re.fullmatch("(.{3,})ِيّ(?:َة)?[َُِ]?", spell(ours))) and d.fitting(m[1]):
        certain = False  # جِينِيّ from جِين: adjectives in -iyy are made freely
    others = [o for k, a in near[1:5] if k <= n + 0.5 and a.lp > -5.7 and (o := shown(a, ours)) != shown(best, ours)]
    yield certain, word, f"{shown(best, ours)}: {why_not(ours, best)}" + (f" (or {', '.join(dict.fromkeys(others))})" if others else "")


def rare(d, word):
    """The same letters are much more often another word: عَلِمَ, or عَلَّمَ? A person looks."""
    found = d.fitting(word)
    if not found or found[0].source == "course":
        return
    ours = units(word)
    if found[0].pos == "noun_prop" and any(a.nominal and a.pos != "noun_prop" for a in found) and found[0].lp > -4.4:
        yield False, word, "a name here? Then it goes in NAMES (it gets no capital now)"
    better = [a for a in d.analyses(bare(word)) if a.source == "calima" and a.lp > max(found[0].lp, -5.7) + 1.2 and a.lp > -4.3]
    if better:
        yield False, word, f"a rare reading ({found[0].gloss[:40]}): is it {', '.join(dict.fromkeys(shown(a, ours) for a in better[:3]))}?"


# ---------------------------------------------------------------- the word and its neighbours
PREPOSITIONS = set("في من إلى على عن مع منذ عند بعد قبل تحت فوق أمام وراء خلف بين حول دون بدون خلال ضد نحو عبر قرب حسب".split())
SUBJUNCTIVE = set("أن لن كي لكي ألا لئلا كيلا".split())
THIS = {"هذا": "m", "هذه": "f", "ذلك": "m", "تلك": "f"}
PERSON = {"أنا": "1s", "نحن": "1p", "هو": "3", "هي": "3"}
UNITS = set("ثلاث أربع خمس ست سبع ثماني ثمان تسع عشر ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة عشرة".split())
TENS = set("عشرون عشرين ثلاثون ثلاثين أربعون أربعين خمسون خمسين ستون ستين سبعون سبعين ثمانون ثمانين تسعون تسعين".split())
HUNDRED = set("مئة مائة ألف مليون مئتا مئتي ألفا ألفي".split())


def one(values):
    values = set(values) - {""}
    return values.pop() if len(values) == 1 else ""


class Word:
    """A word of the sentence with its readings, and its bare letters without وَ and فَ."""

    def __init__(self, d, text):
        self.text, self.us = text, units(text)
        found = d.fitting(text)
        self.found = [a for a in found if a.lp > found[0].lp - 1.7]
        self.letters = bare(text)
        self.key = self.letters
        if self.found and self.found[0].pre[:1] in (("وَ",), ("فَ",)):
            self.key = self.letters[1:]
        self.last = self.us[-1][2]
        self.bare_end = self.last == "" and not long(self.us, len(self.us) - 1) and self.us[-1][0] not in "اىآ"

    def all(self, test):
        return bool(self.found) and all(test(a) for a in self.found)

    @property
    def nominal(self):
        return self.all(lambda a: a.nominal or a.pos == "other" or a.pos == "adv")

    @property
    def verb(self):
        return self.all(lambda a: a.pos == "verb")

    @property
    def gender(self):
        return one(a.gender for a in self.found)

    @property
    def number(self):
        return one(a.number for a in self.found)

    @property
    def the(self):
        return self.all(lambda a: a.the)


def with_an(d, w):
    """The form in -an with its alif, when the word has one: كِتَابًا; None for سَيَّارَة, أَحْمَد, سِينَمَا."""
    if not w.bare_end or w.us[-1][0] in "ةء" or w.the or not w.found or w.found[0].pos == "noun_prop":
        return None
    if any(p[0] in "بلك" for p in w.found[0].pre):
        return None  # بِأَلَم is no object
    if re.fullmatch("[أآ].{2,3}", w.letters) and w.found[0].pos.startswith("adj"):
        return None  # آخَر, أَسْوَد, أَكْبَر take no -an
    form = spell([*w.us[:-1], [*w.us[-1][:2], "an"], ["ا", False, ""]])
    return form if any(a.nominal for a in d.fitting(form)) else None


def neighbours(d, words):
    """(certain, words, why) for a clause: the words between two signs of punctuation."""
    ws = [Word(d, w) for w in words]
    for i, w in enumerate(ws):
        then, after, before = (ws[k] if 0 <= k < len(ws) else None for k in (i + 1, i + 2, i - 1))
        pair = w.text + (f" {then.text}" if then else "")
        if then and wasl(then.text) and w.letters in ("من", "ومن", "فمن") and "مِن" in w.text and w.last in ("a", "i") and (w.last == "a") != then.letters.startswith("ال"):
            yield True, pair, "مِنَ before the article, مِنِ before any other hamzat al-waṣl"
        if not w.found:
            continue
        # ---- the ending where it is said
        if then and wasl(then.text) and w.last not in ("a", "i", "u", "an", "un", "in", "ā") and (w.bare_end or w.last == "0"):
            link = "َ" if w.key == "من" else "ُ" if re.search("[كهت][ُِ]مْ$", w.text) else "ِ" if w.last == "0" else ""
            yield True, pair, "before hamzat al-waṣl the first word has its ending" + (f": {w.text[:-1] + link if link else ''}" if link else "")
        elif w.bare_end and not (w.text == "مَات" and before and before.text == "شَاه") and w.all(lambda a: a.pos == "verb" and a.asp == "p" and not a.enc0 and a.us[-1][2] in ("a", "i", "u")):
            yield True, w.text, "the ending of the past is written: " + " or ".join(dict.fromkeys(spell(a.us) for a in w.found))
        elif w.bare_end and w.found[0].pos == "verb" and w.found[0].asp == "p" and not w.found[0].enc0 and w.found[0].us[-1][2] in ("a", "i", "u"):
            yield False, w.text, f"if it is the past, its ending is written: {spell(w.found[0].us)}"
        if w.last in ("a", "i") and w.us[-1][0] == "ك" and not (then and wasl(then.text)) and w.all(lambda a: a.enc0[:2] in ("2m", "2f")):
            yield False, w.text, "the last vowel of the suffix is not said: " + spell([*w.us[:-1], [*w.us[-1][:2], ""]])
        if w.bare_end and w.us[-1][0] == "ه" and w.all(lambda a: a.enc0.startswith("3m")):
            yield False, w.text, f"the suffix is said whole: {spell(w.found[0].us)}"
        if w.last == "u" and not (then and wasl(then.text)) and w.all(lambda a: a.pos == "verb" and a.asp == "i" and not a.enc0):
            yield False, w.text, "an ending that nothing asks for: " + spell([*w.us[:-1], [*w.us[-1][:2], ""]])
        if not then and w.last in ("a", "i", "u", "un", "in") and w.found[0].cas in ("n", "a", "g") and w.found[0].nominal and not w.found[0].enc0:
            yield False, w.text, "an ending that nothing asks for: is it meant?"
        if then and w.the and w.last in ("a", "i", "u") and w.nominal and not wasl(then.text) and then.letters != "عشر" and w.key not in ("الحمد", "السلام", "بالرغم"):
            yield False, pair, "an ending that nothing asks for: nothing links after the article"
        # ---- the numbers
        teens = w.letters in ("عشر", "عشرة") and before and before.key in UNITS | {"أحد", "إحدى", "اثنا", "اثني", "اثنتا", "اثنتي"}
        number = w.key in UNITS and not teens and not (before and before.key in ("الساعة", "ساعة"))
        if number and then and then.letters in ("عشر", "عشرة"):
            if w.last != "a" and w.key not in ("ثماني",) or then.last != "a":
                yield True, pair, "in 11–19 both words end in -a: خَمْسَةَ عَشَرَ"
        elif then and then.nominal and not then.the and then.letters not in HUNDRED | {"آلاف", "ملايين", "فقط"} and not (then.found and then.found[0].pre[:1] in (("وَ",), ("فَ",))):  # خَمْسَة وَعِشْرُون
            if number and w.all(lambda a: a.nominal):
                if w.letters[-1] == "ة" and w.last == "":
                    yield True, pair, "a number's ة is linked to its noun: " + spell([*w.us[:-1], [*w.us[-1][:2], "u"]])
                if then.number == "s":
                    yield True, pair, "after 3–10 the noun is plural" + (f": {', '.join(list(d.plurals(then.text))[:3])}" if d.plurals(then.text) else "")
                elif then.number == "p" and (g := one(d.singular_gender(a.lex, a.pos) for a in then.found if a.source == "calima")):
                    if (w.letters[-1] == "ة") == (g == "f"):
                        yield True, pair, f"one of them is {'feminine' if g == 'f' else 'masculine'}: the number {'without' if g == 'f' else 'with'} ة"
            if w.key in TENS or w.key in HUNDRED or teens:
                if then.number == "p" and then.all(lambda a: a.nominal):
                    yield True, pair, "after 11–99, 100 and 1000 the noun is singular"
                elif w.key not in HUNDRED and then.number == "s" and (form := with_an(d, then)):
                    yield True, pair, f"after 11–99 the noun is in -an: {form}"
                if w.key in ("مئة", "مائة") and w.last == "" and then.number == "s" and then.all(lambda a: a.nominal and not a.pos.startswith("adj")):
                    yield True, pair, "the ة of the number is linked to its noun"
        elif w.us[-1][0] == "ة" and w.last == "" and then and not then.the and not wasl(then.text) and then.found and then.found[0].pos in ("noun", "noun_prop") and not then.found[0].pre and not w.the:
            yield False, pair, "is the second its complement? Then the ة is linked: " + spell([*w.us[:-1], [*w.us[-1][:2], "u"]])
        if w.key == "كم" and then and then.nominal and not then.the:
            if form := with_an(d, then):
                yield then.number == "s" and then.all(lambda a: a.pos.startswith("noun")), pair, f"after كَمْ the noun is singular, in -an: {form}"
            elif then.number == "p":
                yield False, pair, "after كَمْ «how many» the noun is singular"
        if not then:
            continue
        # ---- the verb and what governs it
        imperfect = then.verb and then.all(lambda a: a.asp == "i" and a.pre[-1:] != ("سَ",))
        if w.key == "لم" and "لَم" in w.text and then.verb:
            short = spell([*then.us[:-1], [*then.us[-1][:2], "0"]])
            if then.bare_end and any("j" in a.mod for a in d.fitting(short)):
                yield True, pair, "after لَمْ the last letter has a real sukūn: " + short
            elif then.last != "0" and not any("j" in a.mod for a in then.found):
                yield True, pair, "after لَمْ the jussive"
        if w.key in SUBJUNCTIVE and (w.key != "ألا" or then.verb and w.us[1][1]) and (imperfect or w.key == "لن" and then.verb):
            if not any("s" in a.mod and a.asp == "i" for a in then.found):
                yield True, pair, f"after {w.text} the subjunctive"
            elif then.bare_end and not then.all(lambda a: a.enc0):
                yield True, pair, "the subjunctive's -a is said: " + spell([*then.us[:-1], [*then.us[-1][:2], "a"]])
        if w.key == "حتى" and imperfect and then.bare_end:
            yield False, pair, "the subjunctive's -a is said: " + spell([*then.us[:-1], [*then.us[-1][:2], "a"]])
        if w.key == "سوف" and then.verb and not any("i" in a.mod and a.asp == "i" for a in then.found):
            yield True, pair, "after سَوْفَ the indicative"
        # ---- the genitive after a preposition, when the ending is written
        if (w.key in PREPOSITIONS and w.all(lambda a: a.pos in ("prep", "adv", "noun", "conj_sub", "noun_prop") or a.source == "wiki")) and then.all(lambda a: a.nominal) and then.found:
            cases = {a.cas for a in then.found if a.us[-1][2] == then.last or then.last == ""} - {"", "u"}
            written = then.last in ("u", "un", "an") or then.last == "a" and then.the or not then.last and not then.bare_end and then.number in ("p", "d") or then.us[-1][0] == "ن" and then.number in ("p", "d")
            if written and cases and cases <= {"n", "a"} and not (after and after.text in ("عَشَرَ", "عَشْرَةَ")):  # عِنْدَ السَّابِعَ عَشَرَ
                yield True, pair, "after a preposition the genitive"
        # ---- agreement
        if w.key in THIS and not then.the and then.number == "s" and then.all(lambda a: a.pos == "noun" and not a.enc0 and not a.pre) and then.gender and then.gender != THIS[w.key]:
            yield then.gender == "f" and then.us[-1][0] == "ة", pair, f"{then.text} is {'feminine' if then.gender == 'f' else 'masculine'}: this is {'هٰذِهِ' if then.gender == 'f' else 'هٰذَا'}"
        if w.key in THIS and then.the and then.all(lambda a: a.pos in ("noun", "noun_prop")) and then.number in ("s", "p"):
            g = then.gender if then.number == "s" else "f" if then.all(lambda a: a.source != "calima" or a.rat == "i") else ""
            if g and g != THIS[w.key]:
                right = {"هذا": "هٰذِهِ", "هذه": "هٰذَا", "ذلك": "تِلْكَ", "تلك": "ذٰلِكَ"}[w.key]
                yield True, pair, f"{then.text} is {'feminine' if g == 'f' else 'masculine'}{'' if then.number == 's' else ', as every plural of things'}: {right}"
        adjective = then.all(lambda a: a.pos.startswith("adj") and a.pos != "adj_num") and then.number == "s"
        if adjective and w.key not in ("غير", "كل", "بعض", "مثل", "أي", "نفس", "الآن") and w.all(lambda a: a.pos == "noun" and not a.enc0) and w.number == "s" and w.gender and then.gender and w.gender != then.gender and w.the == then.the:
            alone = not before or not before.found or not (before.nominal and not before.the)
            certain = w.us[-1][0] == "ة" and w.last == "" if not w.the else alone
            yield certain, pair, f"{w.text} is {'feminine' if w.gender == 'f' else 'masculine'}, the adjective is not"
        elif adjective and w.the and not then.the and w.all(lambda a: a.pos == "noun" and not a.enc0 and a.pre == ("ال",)) and w.gender and then.gender and (w.number == "s" and w.gender != then.gender) and not (before and before.found):
            yield False, pair, f"{w.text} is {'feminine' if w.gender == 'f' else 'masculine'}: does the adjective speak of it?"
        # ---- the verb, its person, its negation
        if re.match("(?:ليس|ليست|لست|لسنا|لستم|ليسوا)$", w.key) and then.verb and pair not in ("فَلَيْسَ تَزُورُ", "لَيْسَ يَغْضَبُ", "لَسْتُ أَدْرِي"):  # verse: al-Mutanabbī, the rajaz of Mastery 81, and what prose kept of it
            yield True, pair, "لَيْسَ denies a noun or an adjective, never a verb: لَا, لَمْ, لَنْ"
        if w.key == "لا" and then.verb and then.all(lambda a: a.asp == "p") and then.letters not in ("زال", "زالت", "زلت", "بأس") and not (after and after.key == "الله"):  # لَا أَعْطَاكِ اللّٰهُ: a curse
            yield True, pair, "لَا does not deny the past: مَا, or لَمْ + the present"
        if w.key in PERSON and then.verb and not any((a.per + a.num).startswith(PERSON[w.key]) for a in then.found) and all(a.per for a in then.found):
            yield w.key in ("أنا", "نحن") or then.all(lambda a: a.per == "1"), pair, "the verb is not of this person"
        if w.verb and w.all(lambda a: a.per == "3" and not a.enc0) and w.number == "p" and then.the and then.nominal and then.number == "p" and not (before and before.nominal):
            yield False, pair, "the verb before its subject is singular; is this its object?"
        if w.the and w.last in ("u", "a", "i") and then.the and then.all(lambda a: a.pos == "noun" and a.pre == ("ال",)) and w.all(lambda a: a.pos == "noun") and then.key not in {"اليوم", "الآن", *("ال" + x for x in TENS | HUNDRED)} and not any(x.found and x.found[0].pos == "verb" for x in ws[:i]):
            yield False, pair, "two nouns with the article: in a chain the first has none"
        if form := with_an(d, then):
            ends = not after or after.found and after.all(lambda a: PARTICLE.match(a.pos) or a.pre[:1] in (("وَ",), ("فَ",), ("بِ",), ("لِ",)))
            person = w.verb and w.all(lambda a: a.per in ("1", "2") and a.vox != "p" and not a.enc0) and w.key not in ("كنت",)
            if w.last == "an" and w.us[-1][0] != "ة" and adjective and then.gender == "m" or w.us[-1][0] == "ا" and w.us[-2:][0][2] == "an" and adjective and then.gender == "m" and w.all(lambda a: a.nominal):
                yield True, pair, f"the adjective of a noun in -an: {form}"
            elif (person or re.match("(?:كان|ليس|كانت|ليست|كنت|لست)$", w.key)) and ends and then.number == "s" and then.all(lambda a: a.pos in ("noun", "adj")) and (adjective or person):
                yield True, pair, f"the indefinite object is in -an: {form}"
    for w in ws:
        if w.found and "لِ" in w.found[0].pre and w.verb and w.all(lambda a: a.asp == "i") and w.bare_end:
            yield True, w.text, "after لِـ the subjunctive's -a is said: " + spell([*w.us[:-1], [*w.us[-1][:2], "a"]])


# ---------------------------------------------------------------- a sentence
def characters(text, quoted=False):
    for m in re.finditer(r"[,;?](?!\w)|[٪-٭۔]|[\u06a9\u06cc\u06af\u067e\u06d5\ufb50-\ufdff\ufe70-\ufeff\u200e\u200f\u202a-\u202e]", text):
        if not quoted or m[0] not in ",;?" or re.search(f"[{AR}]$", text[:m.start()]):
            right = {",": "،", ";": "؛", "?": "؟"}.get(m[0])
            yield True, text[max(0, m.start() - 8):m.end()], f"Arabic punctuation: {right}" if right else f"not a sign of Arabic text here: U+{ord(m[0]):04X}"
    if not quoted:
        if m := re.search(r"[0-9٠-٩]+", text):
            yield True, m[0], "numbers are written in words"
        if m := re.search(r"[«»\"]", text):
            yield True, text[max(0, m.start() - 8):m.end() + 8], "“ ” for a quotation in the Arabic"
        if m := re.search(r"[A-Za-zÀ-ÿ]+", text):
            yield False, m[0], "Latin letters"
    if m := re.search(rf"[{AR}]\s+[،؛؟!.:]", text):
        yield True, m[0], "no space before the sign"


def arabic(d, text, quoted=False):
    """(certain, words, why) for a run of Arabic."""
    yield from characters(text, quoted)
    text = re.sub(r"[\[\]]", "", text)
    for clause in re.split(rf"[^{AR}\s]+", text):
        words = [w for w in clause.split() if bare(w)]
        for w, then in zip(words, [*words[1:], ""]):
            if len(units(w)) > (2 if quoted else 0) or not quoted:
                yield from word_findings(d, w, bool(then) and wasl(then))
                yield from rare(d, w)
            if quoted and len(words) == 1 and len(units(w)) > 1 and not d.fitting(w) and len(units(w)) <= 2 and "ـ" not in w:
                yield False, w, "not a word: a fragment?"
        yield from neighbours(d, words)


def first_difference(ours, theirs):
    a, b = ours.split(), theirs.split()
    for op, i, j, k, m in difflib.SequenceMatcher(None, a, b, False).get_opcodes():
        if op != "equal":
            return " ".join(a[i:j]) or "(nothing)", " ".join(b[k:m]) or "(nothing)"
    return ours, theirs


def pron_findings(d, text, pron, sentence=True):
    import translit_ar

    right, problems = translit_ar.said(d, text, sentence)
    if problems:
        yield False, text[:40], "no transliteration: " + "; ".join(problems)
    elif pron != right:
        yield True, *(lambda x: (x[0], f"the text says {x[1]}"))(first_difference(pron, right))


# ---------------------------------------------------------------- the notes
SHOWN_WRONG = re.compile(r"(?:\b(?:non|mai|no|né|errore|sbagliat[oaie]|invece di|anziché)\b|[*✗])[^«»|.;]{0,25}$", re.I)
PRINTED = re.compile(r"(?:\bsenza (?:le )?vocali\b|- As printed:)[^«»]{0,40}(?:«[^«»]*)?$")  # a line shown as a newspaper prints it: it has no signs on purpose
RUN = re.compile(rf"[{AR}]+(?:[ ،؛؟.!:…“”–-]+[{AR}]+)*(?:[؟!…”]|\.(?=[»”]| [{'A-ZĀĪŪʿṢṬḌḤŠṮḎ'}]))*")
AFTER = re.compile(r"(?:»|\*+)?(?: \| | ?\(| ?[=:] ?| )(?:«|\*+)?([A-Za-zāīūḥṣḍṭẓṯḏẖšġʿĀĪŪḤṢḌṬẒṮḎŠĠ'’“][^|«»()*]*)")
OURS_ONLY = re.compile("[āīūḥṣḍṭẓṯḏẖšġʿ]")
PLURAL = re.compile(r"^[^|«»]{0,30}[»)]?[^|«»]{0,40}\bpl(?:\.|urale)[^|«»؀-ۿ]{0,12}[«]?$", re.I)


def skeleton(s):
    return re.sub("[^a-z]", "", s.lower().translate(str.maketrans("āīūḥṣḍṭẓṯḏẖšġ", "aiuhsdtztdhsg")))


def notes(d, text):
    """The runs of Arabic in a line of a note, each with the transliteration after it, when there is one."""
    import translit_ar

    runs = list(RUN.finditer(text))
    for k, m in enumerate(runs):
        run = m[0]
        if "ـ" in run and all(re.search("^ـ|ـ$", w) for w in run.split() if "ـ" in w):
            continue  # ـُك, سَـ, عـ ـعـ ـع: a piece of a word, a letter's form
        if SHOWN_WRONG.search(text[:m.start()].rstrip("«(")) or PRINTED.search(text[:m.start()]) and not set(run) & set(MARKS):
            continue
        yield from arabic(d, run, True)
        if k and (link := text[runs[k - 1].end():m.start()]) and PLURAL.match(link):
            yield from plural(d, runs[k - 1][0], run)
        after = AFTER.match(text, m.end())
        right, problems = translit_ar.said(d, run, False)
        if len(run.split()) > 2 and all(w in translit_ar.CONSONANTS for w in run.split()):  # a root, ه د ء: here the hamza is written wherever it stands
            right, problems = " ".join(translit_ar.CONSONANTS[w] for w in run.split()), []
        if not after or problems or len(units(run)) < 2:
            continue
        n = len(right.split())
        said = " ".join(after[1].split()[:n]).rstrip(",.;:" if right[-1:] not in ".,;:" else "")
        if said in (right, right.rstrip(".")) or said[:1].lower() + said[1:] == right[:1].lower() + right[1:]:
            continue
        # Is it a transliteration at all, or already the Italian? When it is like ours, or has a sign that Italian has not.
        like = difflib.SequenceMatcher(None, skeleton(said), skeleton(right)).ratio()
        inside = text[m.end():after.start(1)] == " " and "«" in text[:m.start()] and text.rfind("«", 0, m.start()) > text.rfind("»", 0, m.start())
        if like >= 0.6 or OURS_ONLY.search(said) or inside:
            a, b = first_difference(said, right)
            yield like >= 0.6 or inside, a, f"the text says {b}"


def plural(d, single, many):
    """كِتَاب, pl. كُتَّاب: do the dictionaries give this plural?"""
    if " " in single.strip() or " " in many.strip() or not d.fitting(single):
        return
    known = d.plurals(single)
    ours = units(many)
    ours[-1][2] = ""
    if known and not any(fits(ours, units(p)[:-1] + [[*units(p)[-1][:2], ""]]) for p in known):
        yield len(set().union(*known.values())) == 2, f"{single}, {many}", "the dictionaries' plural: " + ", ".join(sorted(known, key=lambda p: -len(known[p])))


def pieces(text):
    """(line number, Arabic, pron or None, is it a sentence) of what a learner reads."""
    part, lines = None, text.split("\n")
    # The transliteration of the lesson's numeral stands in its numeral.pron.it: line
    numerals = {n: lines[n].split(":", 1)[1].strip() for n, line in enumerate(lines[:-1], 1) if line.startswith("numeral:") and lines[n].startswith("numeral.pron.it:")}
    for n, line in enumerate(lines, 1):
        head = re.match(r"([a-z][\w.]*):", line)
        part = head[1] if head else part
        if line.startswith("- ") and part in ("dialogue", "ex1", "ex2", "tasks"):
            pron = None
            for below in lines[n:]:
                if not below.startswith("  "):
                    break
                if below.strip().startswith("pron:"):
                    pron = below.split(":", 1)[1].strip()
            yield n, line[2:], pron, True
        elif m := re.match(r"(?:title|numeral): (.*)", line):
            yield n, m[1], numerals.get(n), True
        elif not re.match(r"\s*(?:pron|numeral\.pron|voices|name|course|stage|bases|refs|kind|#)", line):
            yield n, line, None, False


def table_plurals(d, line, columns):
    """A row under the headings «singolare» and «plurale»."""
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) > max(columns):
        runs = [RUN.search(cells[c]) for c in columns]
        if all(runs):
            yield from plural(d, *(r[0] for r in runs))


NOT_SAID = ("an ending that nothing asks for", "the last vowel of the suffix is not said", "if it is the past")


def whole(text):
    """Is this text said with all its endings (Fondamenti 95, one lesson in seven of the second course)? Then -un and -in come back in it."""
    return len(re.findall(rf"[ٌٍ]{SHADDA}?(?![{AR}])", text)) > 3


def findings(d, text):
    """(line number, certain, words, why)"""
    columns = None
    dialogue = re.search(r"(?ms)^dialogue:\n(.*?)(?=^[a-z][\w.]*:|\Z)", text)
    said_whole = range(text.count("\n", 0, dialogue.start(1)) + 1, text.count("\n", 0, dialogue.end(1)) + 1) if dialogue and whole("\n".join(re.findall("(?m)^- .*", dialogue[1]))) else ()
    for n, s, pron, is_sentence in pieces(text):
        if is_sentence:
            found = [*arabic(d, s), *(pron_findings(d, s, pron) if pron else ())]
        else:
            found = [*notes(d, s)]
            if s.startswith("|"):
                heads = [c.strip().lower() for c in s.strip("|").split("|")]
                if not re.search(f"[{AR}]", s) and any("plural" in h for h in heads):
                    columns = [next((i for i, h in enumerate(heads) if "singol" in h or "parola" in h), 0), next(i for i, h in enumerate(heads) if "plural" in h)]
                elif columns:
                    found += table_plurals(d, s, columns)
            else:
                columns = None
        for x in dict.fromkeys(found):
            if x[0] or not x[2].startswith(NOT_SAID) or not (n in said_whole or s.startswith("- Dialogue: ") and whole(s)):
                yield n, *x


# ---------------------------------------------------------------- levels, and a word's entry
def headword(d, word):
    """The dictionary form of a word of a text, written always in the same way: وَكُتُبًا gives كِتَاب. The word itself when no dictionary has it."""
    import translit_ar

    a = translit_ar.choose(d, word)
    if not a:
        return word
    if translit_ar.and_apart(d, a, units(word)):
        return headword(d, spell(units(word)[1:]))
    own = bare(word)[sum(len(bare(p)) for p in a.pre):]
    near = {bare(x.lex.split("-")[0]): x for x in reversed(translit_ar.fitting(d, word)) if x.lp > a.lp - 1.7}
    if own[-1] in "ةي" and own[:-1] in near and (a.pos == "adj" or own[-1] == "ي"):
        a = near[own[:-1]]  # قَدِيمَة, اسْمِي
    elif own in near and a.nominal and near[own].pos == a.pos and re.match("م...|ت...|ا..?.?ا", own):
        a = near[own]  # مُمْتَاز, اسْتِقْبَال: not the verb they come from
    return dictionary_form(a)


def dictionary_form(a):
    return re.sub("[َُِْ]$", "", spell(tidy(units(a.lex.split("-")[0]))))


def dictionary_forms(d, letters):
    """The dictionary forms that a word written without vowels may be, the likely ones."""
    found = d.analyses(bare(letters))
    best = max((a.lp for a in found), default=0)
    return {dictionary_form(a) for a in found if a.lp > best - 1.7}


def lemma_level(d, word):
    """The KELLY level of the word or of its dictionary form, "" when the list has neither."""
    import translit_ar

    a = translit_ar.choose(d, word)
    if not a:
        return ""
    if a.source == "course":
        return "A1"
    skip = sum(len(bare(p)) for p in a.pre)
    forms = [a.lex.split("-")[0], bare(word)[skip:]] + [x.lex.split("-")[0] for x in translit_ar.fitting(d, word) if x.lp > a.lp - 1]
    return min((l for f in forms if (l := d.level(f))), default="")


def levels(d, files, top):
    first, count = {}, Counter()
    for f in files:
        for n, s, _, is_sentence in pieces(Path(f).read_text(encoding="utf-8")):
            for w in WORD.findall(re.sub(r"[\[\]]", "", s)) if is_sentence else ():
                key = headword(d, w)
                count[key] += 1
                first.setdefault(key, (f"{f}:{n}", w))
    level = {k: lemma_level(d, first[k][1]) for k in count}
    for l in ("A1", "A2", "B1", "B2", "C1", "C2", ""):
        here = [k for k in count if level[k] == l]
        if here:
            print(f"{l or 'in no level'}: {len(here)} words, {sum(count[k] for k in here)} times" + ("" if top else ": " + " ".join(here)))
    if top:
        for k in sorted(count, key=lambda k: (level[k] or "D", k)):
            if level[k] > top or not level[k]:
                place = d.place(first[k][1]) or d.place(k)
                print(f"{k}\t{level[k] or '-'}\t{f'subtitles {place}' if place else 'rare'}\t{count[k]}\t{first[k][0]}")


def say(d, word):
    import translit_ar

    found = d.fitting(word) if set(word) & set(MARKS) else d.analyses(bare(word))
    if not found:
        near = nearest(d, word)[:4]
        return f"{word}: not in the dictionaries" + (f"; near it {', '.join(shown(a, units(word)) for _, a in near)}" if near else "")
    out, seen = [], set()
    for a in found:
        past = a.pos == "verb" and a.asp == "p"
        voc = spell(a.us) if past else shown(a, units("كت"))
        if (voc, a.pos) in seen or a.lp < -6.4 and seen or len(seen) > 7:
            continue
        seen.add((voc, a.pos))
        kind = {"noun": "noun", "noun_prop": "name", "adj": "adjective"}.get(a.pos, a.pos.replace("_", " "))
        more = [kind + (f" {a.gender}." if a.nominal and a.gender else "") + (" plural" if a.nominal and a.number == "p" else "")]
        lemma = spell(tidy(units(a.lex.split("-")[0])))
        if lemma not in (voc, spell(a.us)) and lemma != voc[:-1]:
            more.append("from " + lemma)
        if a.nominal and (p := d.plurals(voc)):
            more.append("pl. " + ", ".join(f"{x} {translit_ar.said(d, x, False)[0]}" for x in sorted(p, key=lambda x: -len(p[x]))[:4]))
        if past:
            for row, in d.db.execute("SELECT id FROM lemma WHERE letters=? AND pos='verb' AND voc=?", (bare(voc), voc)):
                rest = d.db.execute("SELECT voc, tags FROM wiki WHERE lemma=? AND tags IN ('non-past', 'noun-from-verb')", (row,)).fetchall()
                more += [f"{'present' if t == 'non-past' else 'masdar'} {v} {translit_ar.said(d, spell(tidy(units(v))), False)[0]}" for v, t in rest[:4]]
        if a.root and "#" not in a.root:
            more.append("root " + a.root.replace(".", "-"))
        more.append(d.level(lemma) or "in no level")
        out.append(f"  {voc} {translit_ar.said(d, voc, False)[0]}: {'; '.join(more)}; {a.gloss[:90]}")
    return f"{word}:\n" + "\n".join(out)


RIGHT = """السَّلَامُ عَلَيْكُمْ! | أَهْلًا وَسَهْلًا، كَيْفَ حَالُك؟ | أَنَا بِخَيْر، الحَمْدُ لِلّٰه. | هَلْ تُرِيد جَرِيدَة؟ | لَا، شُكْرًا. أُرِيد عُلْبَةَ شَاي. | مَا اسْمُك؟ اسْمِي كَرِيم.
    هٰذَا بَيْت كَبِير، وَهٰذِهِ سَيَّارَة جَدِيدَة. | الدَّرْسُ الأَوَّل | أَعْرِف مَطْعَمًا مُمْتَازًا فِي وَسَطِ المَدِينَة. | لَمْ يَكْتُبْ رِسَالَة. | أُرِيد أَنْ أَذْهَبَ إِلَى السُّوق. | لَنْ أَنْسَى هٰذَا اليَوْم!
    ذَهَبْتُ إِلَى القَاهِرَة مَعَ أَخِي. | عِنْدِي ثَلَاثَةُ كُتُب وَثَلَاثُ سَيَّارَات. | فِي الفُنْدُق عِشْرُون غُرْفَة. | خَمْسَةَ عَشَرَ كِتَابًا | إِنْ شَاءَ اللّٰه! | مِنَ البَيْتِ إِلَى المَطَار | هَلِ القَهْوَة بَارِدَة؟
    أَيْنَ مِفْتَاحُ الغُرْفَة؟ | تَفَضَّلْ، اجْلِسْ هُنَا. | لِمَاذَا لَا تَأْكُل؟ لِأَنَّنِي لَسْتُ جَائِعًا. | سَأَكْتُب لَك غَدًا. | يَوْمُ الجُمُعَة | قَالَتِ البِنْت: “أَنَا مِنْ إِيطَالِيَا.” | عَلَيْكُمُ السَّلَام.
    المُدَرِّسُون فِي المَدْرَسَة. | مَعَ المُدَرِّسِين | هٰذِهِ الكُتُب جَدِيدَة. | كَمْ كِتَابًا عِنْدَك؟ | حَضْرَتُك مِصْرِيّ؟ | تَعَالَ مَعِي! | لٰكِنْ أَيْنَ الطَّبِيب؟ | لِلطَّبِيبِ بَيْتٌ وَاسِع. | وَالآن نَشْرَبُ القَهْوَة، أَلَيْسَ كَذٰلِكَ؟
    السَّاعَةُ الآنَ التَّاسِعَة. | هٰذَا مُسْتَشْفًى كَبِير. | سِتَّة فَقَطْ! | خَمْسَة وَعِشْرُون شَخْصًا | رَأَيْتُ شَيْئًا آخَر. | ابْنِي أَطْوَلُ مِنِ ابْنِك. | هَلْ مِنِ اعْتِرَاض؟ | هٰذِهِ الكُتُب نَقْرَؤُهَا فِي البَيْت. | شَعَرْتُ بِأَلَم. | لَوِ اشْتَرَيْتُ بِطَاقَة | أُرِيد أَنْ أَشْكُرَك.
    لَيْسَ جَائِعًا. | لَا يَعْرِف. | أَنَا أَعْرِف. | هِيَ تَعْرِف."""
WRONG = {  # Arabic: what a certain finding must say
    "هٰذَا كِتُاب.": "a on ت", "هٰذَا كِتاب.": "no sign on ت", "عِنْدِي قلَم.": "a on ق, not no sign", "مُدرِّس": "مُدَرِّس", "الشَمْس جَمِيلَة.": "šadda on the sun letter ش", "القَّمَر جَمِيل.": "no šadda on the moon letter ق",
    "المَدِينَة الْكَبِيرَة": "no sukūn: الكَبِيرَة", "إِبْن كَرِيم": "ابْن", "اِسْمِي كَرِيم.": "carries no sign", "أَلبَيْت": "البَيْت", "انَا كَرِيم.": "أَنَا", "سُأَال": "سُؤَال", "قِرَائَة": "قِرَاءَة",
    "أَنَا فِى البَيْت.": "ي, not ى", "أَذْهَب إِلَي البَيْت.": "إِلَى", "هٰذِهِ سَيَّارَه.": "ة, not ه", "هَذَا بَيْت.": "dagger alif", "إِنْ شَاءَ اللَّه.": "dagger alif", "هُو كَبِير.": "without the vowel of the last", "كِتَابْ كَبِير": "no sukūn at the end",
    "هَل تَعْرِف؟": "real sukūn", "شُكْرَا لَك.": "-an on ر", "شُكْراً لَك.": "before the alif", "الدَّرْس الأَوَّل": "has its ending", "مِنْ البَيْت": "مِنَ", "هَلْ اسْمُك كَرِيم؟": "هَلِ", "قَالَتْ البِنْت": "قَالَتِ", "ٱلبَيْت": "no ٱ", "كِتَـاب": "tatweel",
    "نَعَمْ, أَعْرِف.": "،", "هَلْ تَعْرِف?": "؟", "عِنْدِي 3 كُتُب.": "in words", "أَيْنَ البَيْت ؟": "no space", "قَالَ: «نَعَمْ».": "“ ”", "هٰذَا السَّيَّارَة جَدِيدَة.": "هٰذِهِ", "هٰذِهِ البَيْت كَبِير.": "هٰذَا", "هٰذَا الكُتُب": "plural of things",
    "ذٰلِكَ المَدِينَة": "تِلْكَ", "سَيَّارَة جَدِيد": "the adjective is not", "البَيْتُ الجَدِيدَة": "the adjective is not", "ثَلَاثَةُ كِتَاب": "plural", "ثَلَاثُ كُتُب": "with ة", "أَرْبَعَةُ سَيَّارَات": "without ة", "ثَلَاثَة كُتُب": "is linked",
    "عِشْرُون كُتُب": "singular", "عِشْرُون كِتَاب": "كِتَابًا", "خَمْسَة عَشَر": "11–19", "فِي البَيْتُ": "genitive", "مَعَ المُدَرِّسُون": "genitive", "لَمْ يَكْتُب": "يَكْتُبْ", "لَمْ يَكُونُ": "jussive", "لَمْ يَكْتُبُونَ": "jussive", "أُرِيد أَنْ أَذْهَب.": "أَذْهَبَ",
    "لَنْ يَذْهَبُونَ": "subjunctive", "ذَهَبْت إِلَى السُّوق.": "past", "أَعْرِف مَطْعَم.": "مَطْعَمًا", "أَعْرِف مَطْعَمًا مُمْتَاز.": "مُمْتَازًا", "أَنَا جِئْتُ لِأَعْمَل.": "لِأَعْمَلَ", "بَيْتك جَمِيل.": "بَيْتُك",
    "أَطْوَلُ مِنَ ابْنِك": "مِنِ", "هٰذَا مَدِينَة جَمِيلَة.": "هٰذِهِ", "لَيْسَ يَعْرِف.": "never a verb", "لَا ذَهَبْتُ.": "does not deny the past", "أَنَا تَعْرِف.": "not of this person", "نَحْنُ أَعْرِف.": "not of this person"}
NOTES = {  # a line of a note: what a certain finding must say, "" for a right one
    "1. «كِتَاب kitāb» è maschile; «كِتَاب» kitāb, كِتَاب (kitāb), pl. كُتُب kutub.": "", "| كِتَاب | kitāb | libro |": "", "non «كِتُاب», ma il finale ـُك e سَـ": "", "عـ ـعـ ـع": "", "«مَا اسْمُك؟ Mā smuk?» «come ti chiami»": "", "**بَيْت** bayt, casa": "",
    "«هٰذَا البَيْت hāḏā l-bayt» e «البَيْت al-bayt»": "", "البَيْت è la casa": "", "«كِتَاب kitab»": "kitāb", "| بَيْت | bait |": "bayt", "الشَّمْس (al-šams)": "aš-šams", "كِتَاب kitāb, pl. كِتَابَات kitābāt": "kutub" and "كُتُب", "«كِتَاب kitāb» (plurale «كِتَابَات kitābāt»)": "كُتُب", "«كِتَاب kitāb» (plurale «كُتُب kutub»)": "", "بَيْتُك (baytuka)": "baytuk"}


def test():
    assert units("كِت" + SHADDA + SIGN["a"]) == units("كِت" + SIGN["a"] + SHADDA) == [["ك", False, "i"], ["ت", True, "a"]] and units("هَٰذَا") == units("هٰذَا")
    assert bare("الدَّرْسُ") == "الدرس" and plain("إلى مدرسة") == "اليمدرسه" and spell(tidy(units("ٱلِٱسْم"))) == "الاسْم"
    assert fits(units("بَيْت"), units("بَيْتُ")) and not fits(units("هُو"), units("هُوَ")) and not fits(units("هَل"), units("هَلْ")) and not fits(units("بَيْتْ"), units("بَيْتُ"))
    assert SHOWN_WRONG.search("non ") and not SHOWN_WRONG.search("si scrive ")
    if not DATA.exists():
        return print("the dictionary is not built: only the rules were tested")
    d, bad = Dictionary(), 0

    one_order = lambda s: WORD.sub(lambda m: spell(units(m[0])), s)  # noqa: E731

    def expect(what, found, why):
        nonlocal bad
        if (found if not why else not any(one_order(why) in one_order(f"{x[1]} -> {x[2]}") for x in found)):
            bad += 1
            print(f"{what}: {found}, expected {why or 'nothing'!r}")

    for text in re.split(r"\s*[|\n]\s*", RIGHT):
        expect(text, [x for x in arabic(d, text) if x[0]], "")
    for text, why in WRONG.items():
        expect(text, [x for x in arabic(d, text) if x[0]], why)
    for line, why in NOTES.items():
        expect(line, [x for x in notes(d, line) if x[0]], why)
    lesson = "title: الدَّرْسُ الأَوَّل\ndialogue:\n- هٰذَا [بَيْت] كَبِير.\n  pron: Hāḏā bayt kabir.\n  it: Questa è una casa grande.\nnotes.it:\n| singolare | plurale |\n| بَيْت bayt | بُيُوت buyūt |\n| كِتَاب kitāb | كُتَّاب kuttāb |"
    got = [(n, w) for n, ok, w, _ in findings(d, lesson) if ok]
    if got != [(4 - 1, "kabir."), (9, "كِتَاب, كُتَّاب")]:
        bad += 1
        print("lesson:", got)
    assert [lemma_level(d, w) for w in ("كِتَاب", "وَالبَيْت", "مُدَرِّسَة")] == ["A1", "A1", "A1"], [lemma_level(d, w) for w in ("كِتَاب", "وَالبَيْت", "مُدَرِّسَة")]
    got = " ".join(headword(d, w) for w in "المُمْتَازَة قُدَمَاء اسْمِي أَسْمَاء وَعَلَيْكُمُ هٰذِهِ مِنَ لِلكُتُب مُدُن أُرِيد وَلٰكِنَّ".split())
    assert got == "مُمْتَاز قَدِيم اسْم اسْم عَلَى هٰذَا مِن كِتَاب مَدِينَة أَرَاد لٰكِنّ", got
    n = len(re.split(r"[|\n]", RIGHT)) + len(WRONG) + len(NOTES) + 1
    print(f"{n - bad} of {n} pass")
    return bad == 0


def main(args):
    if args[:1] == ["--build"]:
        return build(args[1])
    if args[:1] == ["--test"]:
        sys.exit(0 if test() is not False else 1)
    d = Dictionary()
    if args[:1] == ["--say"]:
        return print("\n".join(say(d, w) for w in args[1:]))
    if args[:1] == ["--level"]:
        top = args[1] if re.fullmatch("[ABC][12]", args[1]) else ""
        return levels(d, args[1 + bool(top):], top)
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
    for (said, why), k in sorted(words.items(), key=lambda x: (x[0][1], x[0][0])):
        print(f"{said}\t{k}\t{first[said, why]}\t{why}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
