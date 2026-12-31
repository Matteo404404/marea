# Arabic for Italian speakers, Perfectionnement: what every week must follow

This brief is complete: every rule of the course stands here. Read, in this order:

1. This file, whole, with every section "Rules added after week N" at its end.
2. The plan, work/ar/it/perfectionnement.md: its opening sections (above all "How the Arabic is written here"), the grammar path table, then your lessons' blocks, twice.
3. The model, work/ar/it/perfectionnement/001.txt (a word lesson): match its layout, the length of its notes and its voice. For the layout of a revision only: work/ar/it/foundation/098.txt (never its content). For a text said with all its endings: work/ar/it/foundation/095.txt.
4. The lessons already written in work/ar/it/perfectionnement/, all of the week before yours at least.
5. Foundation is known to the learner: work/ar/it/foundation/*.txt (100 lessons) and its plan work/ar/it/foundation.md, whose grammar path table names the lesson that explains each point. You open them to point back, not to read them through.

**The three things that come first**

- **The Arabic of the text is in the plan. Copy it, sign for sign**, with its vowels and its punctuation. You write the rest: the Italian, the notes, the exercises, the tables. A line that seems wrong to you is copied all the same and named in your report.
- **No vowel, no plural, no gender, no root and no transliteration from memory, ever.** The transliteration comes from `translit_ar.py`; the vowels, the plural, the gender and the root of a word from the plan or from `check_ar.py --say`. A word that neither gives is not used.
- **Nothing before its lesson.** Exercises, examples in notes and tables use only words met in a text of Foundation or of this course up to this lesson, and only structures the path has brought.

Files: work/ar/it/perfectionnement/NNN.txt, one lesson each, a new file you create, starting:

    course: ar
    stage: perfectionnement
    bases: it

    == N B2
    numeral: الدَّرْسُ الثَّانِي
    title: ...
    title.it: ...

Levels: B2 1–45, C1 46–70.

## The lesson

- `numeral:` the plan's Numeral, without its transliteration (the tool writes `numeral.pron.it:` under it).
- `title:` the plan's Arabic title, `title.it:` its Italian, no Arabic in it, no transliteration line. Revisions: `kind: revision` on the line after `== N B2`, مُرَاجَعَة, "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per line of the text, f or m, from the plan's Voices field: two speakers alternate line by line; "one voice" is the same letter throughout, also where the text quotes other people; a list in [ ] is copied as it stands.
- `dialogue:` one item per line of the plan, in its order, each with `it:`, and `pron:` from the tool.
- `pron:` never written by hand. `translit_ar.py FILE --write` adds the missing lines and the transliteration that a «...» or a table cell of the notes lacks, and says which letter has no vowel or which word lacks its link when it cannot read a sentence. Then correct the Arabic, never the transliteration. If you change an Arabic sentence afterwards, delete its old pron line and run the tool again. When the tool cannot read a right form, the form stays and you name it in the report: no ending is added to please it.
- `notes.it:` six to eight notes, never more (see "Notes").
- `ex1:` five sentences, `ex2:` five with [blanks] (see "Exercises").
- `aside.it:` only where the block has an Aside field (lessons 1, 35, 49), whole, in your own Italian.
- No `sounds.it:`, no `culture.it:`: this course has none, not even an empty line for it. A cultural fact goes in a note of the text.
- Free text is never hard-wrapped: each note, each row of a table and the aside are one line each. One note per line: a number glued to the end of the line above loses a note.

## The Italian

- Each `it:` line is first of all what an Italian would say or write there, in the register of the Arabic: an office letter sounds like an office letter ("in riferimento alla Sua"), a boy like a boy, a verse like a verse, a law like a law. Where the Arabic image or construction teaches something, its literal sense follows in brackets, lower case, beside the words it explains, and leaves the sentence whole: "Eccoti il conto (ti aspetta il-conto)". One Arabic word that takes two Italian ones is joined by a hyphen. One pair of brackets a line at most, one to three in a lesson (up to five in a word lesson), for the lesson's own structure first; a bracket that says the same words again, or shows no structure, stays out.
- **Every word of the Arabic line has its share in the Italian**: فَقَطْ (soltanto), أَيْضًا, حَتَّى (perfino), فَجْأَةً, مَا زَالَ, الآن, بَلْ, قَدْ + present (forse, può darsi), لَقَدْ, إِنَّ (in a dialogue often "davvero", "guardi che"). And nothing is added that the Arabic lacks. Read each Italian line once more against its own Arabic for who does what to whom, for the tense (سَتَصِل is future, كَانَ يَفْعَل imperfect) and for the number.
- أَنْتَ, أَنْتِ and -k are one for everybody. The Italian has tu among family, friends, children and to the learner, Lei between strangers and at work: the scene tells which. Fix it once and keep it for every line, title and notes included, fixed phrases too ("ادْخُلْ" to a customer is "entri"). Lei, Suo, La, Le take the capital in every line and every note. أَنْتُمْ is voi, and in the office letters (10, 68) the "Lei" or "Voi" of an Italian letter. The gender of who speaks and of who is spoken to comes from the scene and from `voices:`.
- Tenses: a tale, a figure's life and the page of the Nights in passato remoto and imperfetto; a story of yesterday in passato prossimo; one choice through the text. After كُلَّمَا, مَهْمَا, أَيْنَمَا, مَنْ two Arabic pasts often hold for every time: the Italian is a present. "Per poco non" keeps its "non"; "di quanto", "sebbene", "a meno che", "prima che", "magari" take the congiuntivo.
- The Italian pronoun and adjective follow the Italian noun, not the Arabic one ("il caffè ... lo berrò", though قَهْوَة is feminine). One thing keeps one Italian name in the whole course (عَرَبَة carrozza, قِطَّة gatta), and a word one sense where the sense is the same; قَبْلَ المَوْعِد is "in anticipo", عَلَى الجَبَل "in montagna", فِي البَحْر "in acqua".
- A saying is translated with an Italian saying as people say it ("chi tace acconsente") when there is one of the same sense; its own words go in the note. When a line plays on a word, the Italian keeps the play, or shows the word in transliteration in quotation marks.
- In the `it:` lines names are written as an Italian newspaper would, without signs: Khalid, Ziryab, Ibn Battuta; the signs belong to the transliteration. Places have their Italian name when they have one (Damasco, Bassora, Latakia, Palermo).
- In `it:` lines there is no «» and no Arabic; quoted speech takes "...", straight; apostrophes are straight; three points are "...". The sign … and “ ” belong to the Arabic line only.

## Notes

- Six to eight, in the order of the lines. Each starts with the words it explains, **quoted from the line exactly as they stand there**, sign for sign, with their transliteration, then a colon: «كِدْتُ أَنْجَح kidtu anjaḥ» (battuta 2): ... A few words, not the whole line. A word quoted from a link is quoted with the next word («زَوْجَتُكَ الآن»), or it would show a vowel that nothing asks for.
- Each says one or two things, in 40 to 90 words. More is two notes, or has something to cut. Two points on the same line are one note. Count the notes: never nine.
- **What the block calls "explained" is explained whole**, clause by clause: what it means, what follows it (a noun, a form in -a, a short form, «أَنَّ»), how it is denied, its everyday or written sister, what an Italian would say wrongly, one example from the text. Not "lo vedremo", not left for the revision. What is "recalled" or "seen" gets one sentence with its lesson. A table the Grammar field asks for stands in the note.
- Then the words: a family built on the same root, the other senses of a known word, an idiom with its real sense first and its image after, the register (parlato, scritto, d'ufficio, antico), false friends. A new noun that a note names has its plural after it in round brackets, as the plan gives it: «دِيك dīk» (plurale «دُيُوك duyūk»); a new verb "he did, he does": «أَيْقَظَ ayqaẓa», «يُوقِظ yūqiẓ» (svegliare). When the plan gives no plural, write none. "Plurale" in full, never "pl.".
- Roots: one note at most, from the plan's Roots field: the letters with spaces, in «» («ي ق ظ»: the tool adds y q ẓ), only the words the plan gives, each with its meaning. No word of your own, no story about it.
- **As printed**: in about one lesson out of two (and always where the plan's Notes ask) one note shows the plan's line, or a word of it, as a newspaper prints it, and says how the reader knows. It is written: senza vocali: «...», with those very words before it, the line copied from the plan without any sign, and no transliteration after it. Without "senza vocali" in front, an Arabic word without vowels is a fault.
- Culture and facts: only what the block has. "Checked" and the names of the sources are the coordinator's: they never go in a note; write the fact with the caution the block asks for ("molte", "si racconta", "probabilmente"), add nothing. Tales and sayings are told as such ("si racconta che"). No statistics, etymologies, legends, quotations or anecdotes of your own. Never "gli arabi" for what one country or one family does: name the place.
- **The last line is not given away**: no title, translation or note above it says what it reveals. Its note, if any, comes last (in a word lesson, last before the list), and explains the joke only after you have read it again.
- Word lessons (1, 9, 16, 23, 30, 37, 44, 51, 58): the last note is the list of the expressions of the text and of the block, one a line, each with its Italian and "(battuta N, nota M)", as in the model.
- Every claim is true for the very form quoted, in this line and in the others: when unsure, cut it. Who is the subject, what is the object, who speaks: check it against the sentence. No "sempre", "mai", "non si dice" where the form exists with another sense: then say so. A reason is given only if it is the real one. "Il contrario di" only of a real opposite. A count is a true count.
- References: "(Fondamenti, lezione N)" for the first course, "(lezione N)" for this one, "(battuta N)" and "(nota N)" inside the lesson. N is the lesson where that very form, in that sense, first stands in a text: `first_seen.py` finds it; read the line it prints, since it also finds a word inside a longer one. Never write a number from memory, never point forward.
- A note says what Arabic does differently, never what the translation already says. No label of the plan ("explained", "Roots", "as printed", "false friend"), no word on the making of the course, no praise for the learner's Arabic, no closing line.

## Exercises

- `ex1` five sentences to translate, `ex2` five with [blanks]: new sentences that practise **this lesson's structure and words**: at least three of each five, and at least three of the five blanks are the structure itself or a word the lesson brings. The five sentences use five different points or situations. No line of the text, not even with one word changed; no example of a note.
- Real length: eight to twelve words in weeks 1–3, nine to fifteen after (the article, "and", "my" are part of the word they lean on; a blank is one word). Count them. They grow with a second clause that belongs («لِأَنَّ», «حَتَّى», a relative, a state), never with a filler: no «هُنَا», «أَيْضًا», «كُلّ يَوْم», «فِي البَيْت» to reach the number.
- **How to stay inside what is certain.** Nobody checks your Arabic but a reviewer who sees only the finished sentence, so do not invent. (1) Take a line of a text already met. (2) Change one or two things: a noun for another of the same gender and number, the person of a verb whose form you have looked up, a statement into its negation, another place, another number. (3) Follow the change through the sentence: the adjective, the pronoun, the verb, the number, the link of the word before, the -an. (4) Look up every form that stands in no text: `check_ar.py --say تَكْتُبُونَ`. If it is not there, choose another sentence. (5) Say it aloud from the point of view of somebody who is in that scene: a correct sentence that nobody says is thrown away.
- Each is a whole sentence with its own sense and its own logic: no fragment, no sentence that opens with «فَـ», «لِذٰلِكَ» or «غَيْرَ أَنَّ» with nothing before it, no "non ho tempo perché fa bello". A person is somebody's or has a trade («صَدِيقِي», «المُدِير»), never a bare «الصَّدِيق» that nobody has named. No names but those of the text, no figures: numbers in words.
- **One right answer for each blank, settled by the Italian.** The brackets stand round whole words, never a piece. The learner types without vowels, and the app takes ا for أ, ه for ة, ى for ي: a blank never turns on those signs, on a vowel or on an ending. Beware of the pairs that both fit: سِوَى and إِلَّا and غَيْر, كَيْ and لِكَيْ and لِـ and حَتَّى, لٰكِنْ and لٰكِنَّ and غَيْرَ أَنَّ and بَيْدَ أَنَّ, لَعَلَّ and رُبَّمَا and قَدْ, عِنْدَمَا and لَمَّا and حِينَ, لِذٰلِكَ and لِذَا and مِنْ ثَمَّ, عِنْدِي and لَدَيَّ, أَخَذَ and رَاحَ and بَدَأَ, ظَلَّ and بَقِيَ and مَا زَالَ, شَرِيطَةَ أَنْ and بِشَرْطِ أَنْ and عَلَى أَنْ, إِنْ and إِذَا. If two are right, blank another word or make the Italian decide.
- The Italian of an exercise is a plain translation, no riddle and no hint; it says what the blank says ("È molto grande" for جِدًّا) and nothing the Arabic lacks; "era" needs كَانَ in the Arabic. An exercise never contradicts the text.
- In the eight lessons said with all their endings the exercises follow the usual rule (last vowel only where it is said), unless the sentence is a piece of the text with one change.

## Revisions (7, 14 ... 70)

- The dialogue of the plan with `refs:` on every line: the earlier lessons of this course (never this one or a later one) whose words or forms it uses. No exercises.
- `notes.it:` opens with one or two lines on what this week taught, in words of their own (never the opening of an earlier revision), then a line with the new words of the dialogue, with transliteration, plural and Italian (the plan's Notes field). An empty line, then the numbered sections of the plan, in its order, all of them, with every item they name.
- A table: a row of headings first, no `|---|` row, no «», **six columns at most**, one form or one word in a cell (a column is about ten letters wide in the app: a list in a cell becomes a tower), every cell filled, the transliteration in its own cell or after the Arabic, the lesson in the last cell: `7` for this course, `Fondamenti 95` for the first one. A cell that mixes Arabic and Italian starts with the Italian: "entrare (دَخَلَ)". No column repeats another one. Two tables in a row need a line of text between them. A heading that is followed by text and not by a table ends with a full stop.
- **An example is copied from the text of the lesson cited, in that very form**, a whole line or a piece of one, never two pieces joined, never from its exercises, never made up from its verb: grep it before writing the number. It shows the ending, the form, the use its row names. A form that no text holds goes in one short line under the table, "Completamento: ...", which says which forms the learner has already read and that the others complete the table, after a grep that shows there is none; it never lists them, and never stands for a table the plan asks for.
- A table holds only what its title says, and each row belongs to its row's class: «مَنْ طَبَخَ؟» is a question, not a relative. A paradigm has all its persons, a series all its members.
- Where the plan asks for a sentence taken apart: the Arabic, then row by row the verb, who does it, what stands between commas, what the pronoun goes back to, with the Italian.
- Where the plan asks for lines as printed: senza vocali: «...», one line of text each, then under them the same lines with vowels and transliteration, so that the eye does not see the answer first.
- It ends with its last table: no closing line. Only lesson 70 names the third course, "Padronanza".

## Conventions

- Arabic stands in «» with its transliteration inside, after a space: «كِتَاب kitāb», «مَاذَا تُرِيد؟ Māḏā turīd?»: a word or phrase with a small letter and no full stop, a whole sentence with its capital and its final mark. Write «كِتَاب» and let the tool add the rest. The second time in the same note the transliteration may stay out if the first is near. Italian words and glosses are in "..." or plain, never in «». Roots too have their transliteration: «ه د ء h d '».
- A piece of a word is written with a stroke at the edge where it joins: «ـِي», «ـُك», «سَـ», «الـ», and named in Latin letters: -ī, -k, sa-. A pattern of a word is shown by an example or in Latin letters (ma- + radice), never with the letters ف ع ل; only 39 and 67 name the foot of a verse.
- A wrong form is shown only right after "non" or "mai": non «البَيْتِي». Anywhere else check_ar.py and the learner take it for a mistake.
- A word of one country only (54, and where the plan has one) stands with the name of its country in the same sentence.
- One Italian term for each thing: lettera, vocale breve, vocale lunga, šadda (lo šadda), sukūn, articolo, lettera del sole, lettera della luna, **desinenza** (the short ending -u, -a, -i, -an, and the end of a verb), "**la -u, la -a, la -i**" for the endings (never nominativo, accusativo, genitivo), "la forma in -a", "la forma breve" of the verb, **possessivo** (-ī, -k, -hu on a noun), **pronome attaccato** (on a verb, on «إِنَّ», «لٰكِنَّ», «لَيْتَ», on a preposition that is not possession), radice, forma ("la seconda forma"), nome del verbo (never masdar, never infinito), participio, duale, plurale irregolare (never spezzato or fratto), **catena** (two nouns with "di": never stato costrutto, annessione, iḍāfa), complemento, imperativo, femminile plurale. A structure is named by its words: «مَا إِنْ mā in» ... «حَتَّى ḥattā». A line of the text is "**battuta 3**", in a text without dialogue too, never "riga" or "frase".
- Gender in Italian: alif and sukūn are masculine (un alif, l'alif), hamza, fatḥa, kasra and ḍamma feminine. «ẓ» is "la ḏ scura".
- The first course is "Fondamenti", never "Foundation"; this one is "questo corso"; the third is "Padronanza".
- `*` is the stress sign, two stars round a syllable (na-*sī*-tu): never for anything else.
- Arabic punctuation is ، ؛ ؟ “ ” and the dot; the transliteration's is ours. ʿ is ʿ, not ' nor ‘. No English word where Italian has one.

## Arabic to keep exact

These are the faults an Italian makes, and a writer too. The tools see some of them; read every Arabic sentence you wrote yourself (exercises, examples in notes, tables) once for each point.

1. **What is written is what is said.** Every inner vowel, šadda and sukūn. The last letter bare, unless: the next word begins with hamzat al-waṣl (the article, اسْم, ابْن, امْرَأَة, اثْنَان, the past, the order and the noun of the forms VII–X: البَيْتُ الكَبِير, هَلِ البَيْت); it is the first word of a chain, an adjective before its noun too (كُوبَ شَاي, زُجَاجَةَ مَاء, طَوِيلُ القَامَة), but not كُلّ, أَيّ, غَيْر, شِبْه before a noun without article; a pronoun follows; it is a past, a form after أَنْ, لَنْ, كَيْ, لِـ, أَلَّا, a number from 11 to 19, a word that never changes (أَيْنَ, مَعَ, بَعْدَ, حَيْثُ ...); it is an -an with its alif. No -u or -a where nothing links: «البَيْت كَبِير», mai «البَيْتُ كَبِير»; «تُرِيد أَنْ», mai «تُرِيدُ أَنْ». A comparative before مِنْ is bare: أَطْوَل مِنْ. -ūn, -īn, -ān take their last vowel only before hamzat al-waṣl. -un and -in never outside the eight texts said with all their endings: a word that would need one before hamzat al-waṣl is moved, or another put between.
2. **The link has the right vowel**: -u for who acts and what one speaks of, -a for the object and after كَانَ, لَيْسَ, أَنَّ, إِنَّ, لَعَلَّ, لَيْتَ, -i after a preposition and on the second noun of a chain. أَبُو, أَبَا, أَبِي; ذُو, ذَا, ذِي.
3. **-an** on the object without article and its adjective (أُرِيد كِتَابًا جَدِيدًا), after كَانَ, لَيْسَ, كَمْ, after 11–99, on how, why and in what (وَاقِفًا, خَوْفًا مِنْ, أَكْثَر هُدُوءًا); not on ة (but رَغْبَةً فِي, عَادَةً, and a participle with its object), not on colours, comparatives, عَطْشَان and its like, irregular plurals such as مَدَارِس, most names.
4. **The article** on both noun and adjective, or on none; on one alone it makes a sentence. Never on a noun with a possessivo nor on the first noun of a chain.
5. **Agreement**: the adjective after its noun, in its gender, also two words away; things in the plural take the feminine singular; people their plural, women the feminine plural (from lesson 40). شَمْس, أَرْض, نَار, نَفْس, رِيح, يَد and the other parts that come in two are feminine without ة.
6. **The verb before its subject is singular** (وَصَلَ الأَوْلَاد), after it it agrees (الأَوْلَاد وَصَلُوا).
7. **Numbers**: 3–10 with the plural, the number with ة for a masculine singular and without for a feminine one; 11–99 with the singular in -an; hundreds and thousands with the singular; ثَمَانِي with a feminine.
8. **"Non"**: لَا + present; لَمْ + short form, or مَا + past; لَنْ + form in -a; لَيْسَ + noun or adjective, never a verb; لَا + short form for an order; لَا + noun in -a without article for "nessuno"; سِوَى and إِلَّا "soltanto" need a negation before them.
9. **No "essere" in the present**, no هُوَ or يَكُون put in its place. **No verb "avere"**.
10. **No infinitive**: أَنْ + the verb with its person, or the noun of the verb. كَادَ, أَخَذَ, رَاحَ, ظَلَّ, مَا زَالَ, لَمْ يَعُدْ take a plain present, أَوْشَكَ takes أَنْ; مَا إِنْ and لَمَّا a past.
11. **أَنْ** + verb; **أَنَّ** + noun or pronoun; **إِنَّ** after قَالَ and at the head of a sentence.
12. **Conditions**: after إِنْ, مَنْ, مَهْمَا both verbs short, or both past; فَـ before a second half that is no such verb (a noun, an order, سَـ, لَنْ, لَيْسَ, قَدْ); nowhere else a short form.
13. **The preposition belongs to the verb**: أَبْحَث عَنْ, أَنْتَظِر (none), أَسْأَل (none) عَنْ, أَتَّصِل بِـ, أَحْتَاج إِلَى, أَخَاف مِنْ, أَرْغَب فِي, أُوَافِق عَلَى, أَشْتَاق إِلَى, أَعْتَذِر عَنْ, قَرِيب مِنْ, بَعِيد عَنْ. The Italian one is no guide: take the verb with its preposition from a text.
14. **A word that exists with another vowel is the worst fault**, since no tool sees it: جَمَل, جُمَل; مَلِك, مُلْك; شَقَّة, شُقَّة; حَمَّام, حَمَام; عَلِمَ, عَلَّمَ; مُدَرِّسَة, مَدْرَسَة; نَفْس, نَفَس; شَعْر, شِعْر; حَمَل, حِمْل; كَتَبَ, كُتِبَ. Copy a word from the plan, letter by letter and sign by sign, never write it from its sound.
15. **Register does not mix**: بَيْدَ أَنَّ, عِلَاوَةً عَلَى, يُرْجَى, تَمَّ + noun live on the page; a sentence said at the table has لٰكِنْ, أَيْضًا, مِنْ فَضْلِك.
16. Natural first: short sentences, the subject left out when the verb says it, the verb before its subject in a text, يَا before a name or a title, the formulas where people put them, nothing translated word for word from Italian.

## Content

- Everyday modern life, gently humorous. No politics, conflicts, borders, religion as a topic, no jokes about nations. إِنْ شَاءَ اللّٰه, الحَمْدُ لِلّٰه, رَحِمَهُ اللّٰه are phrases of every day: say how people use them, no more. Everything original. Never open the reference course books (they are kept outside the repository), a PDF, an audio file. Only well-established facts.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- What an Italian gets wrong, to be named when it comes: he looks for "è", "ho", "un", an infinitive, a subjunctive; he puts the article on the first of a chain; he makes the verb plural before "i ragazzi" and the adjective plural for "le case"; he uses one "non", one "se" (إِذَا, إِنْ, لَوْ, هَلْ), one "che" (أَنْ, أَنَّ, الَّذِي, مَا), one "quando", one "ma". What is easier than in Italian is good news: say so.

## Commands you may run

Besides reading files and grep, only these:

- `python3 -I work/tools/translit_ar.py work/ar/it/perfectionnement/NNN.txt --write` (adds the missing transliteration, in the sentences and in the notes; prints what it cannot read, and why)
- `python3 -I work/tools/translit_ar.py --say "كِتَابُ الوَلَد"` (the transliteration of a phrase)
- `python3 -I work/tools/plan_ar.py work/ar/it/perfectionnement.md work/ar/it/perfectionnement/NNN.txt` (dialogue, title, numeral, voices as in the plan; in the exercises a form used too early or a word not met; it must print nothing)
- `python3 -I work/tools/check_ar.py work/ar/it/perfectionnement/NNN.txt` (what is certainly wrong: vowels, hamza, endings, links, numbers, agreement, plurals; it must print nothing)
- `python3 -I work/tools/check_ar.py --unknown work/ar/it/perfectionnement/NNN.txt` (what is doubtful: read each line, correct or keep; "a rare reading" and "a name here?" are mostly right forms, a reason in words is mostly a fault)
- `python3 -I work/tools/check_ar.py --say كِتَاب مدرسة` (a word's readings with and without vowels, plural, gender, root, level, meaning)
- `python3 -I work/tools/first_seen.py work/ar/it/foundation 'شُكْرًا'` and the same with `work/ar/it/perfectionnement`
- `python3 -I work/tools/table_zh.py work/ar/it/perfectionnement N N` (a revision: it reads Arabic too; every example stands in the lesson cited; only pieces of words may remain)
- `python3 -I work/tools/extra_checks.py work/ar/it/perfectionnement/NNN.txt`
- `python3 -I work/tools/lengthen_check.py work/ar/it/perfectionnement work/ar/it/perfectionnement N N`
- `target/release/marea --check work/ar/it/perfectionnement/NNN.txt`

No git, no cargo, nothing outside your own lesson files. Arabic is searched with `LC_ALL=C.UTF-8 grep`.

## Review checklist, for each lesson before you finish

1. The block ticked off item by item: dialogue, title, numeral and voices as they stand (plan_ar.py prints nothing); every "explained" clause of Grammar; every pair of the Notes field you chose; every new noun with its plural and every new verb with its two forms, where a note names it; the root whole; Culture only as the block has it; Aside where there is one. In every course before this one, half of the faults were items of the block left out.
2. **Every Arabic sentence you wrote yourself, one by one**: from which line does it come, and does everything follow the change? Is each word the one of the plan, sign by sign? The article, the agreement, the link, the -an, the preposition? Would somebody say it, there, today?
3. The Italian, line by line against the Arabic: every word rendered, who does what, tu / Lei with capitals, gender, number, tense; no English, no Arabic, no «».
4. Notes: six to eight, each starting from its «phrase» as it stands in the battuta named, under 90 words, every claim true, every reference opened, every «...» with its transliteration (those after "senza vocali" excepted); the last line not given away.
5. ex1 five, ex2 five; the lesson's structure in most; the words counted; one answer for each blank; no blank that turns on a vowel or a hamza.
6. A revision: every section and row of the plan, every cell filled, six columns at most, every example found in the lesson cited (table_zh.py).
7. translit_ar.py --write run last on the final text, check_ar.py prints nothing, its --unknown list read, then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the checker output, for each exercise sentence the lesson and battuta it was built from, any line of the plan that seems wrong or unnatural to you.

## Rules added after week 1

1. An exercise is a thing somebody says in a believable scene, with its own logic, never words joined to show the structure: not «قَرَأْتُ كُلَّ الكُتُب أَمْسِ مَا عَدَا الكِتَابَ الأَوَّل», «أَكَلْتُ الكَعْكَة ... وَلَمْ أَتْرُكْ غَيْرَهَا» (lessons 3, 4, 6); no filler to reach the length.
2. After a change, follow the case and the mood to the end: -an on an indefinite object («خُطَبًا», 2), -i after «لَا سِيَّمَا» as in «كُتُبِ الشِّعْر» (2), the second verb after «فَلْنَذْهَبْ» (6), the šadda of «حَارّ» (6).
3. A note's rule must be true of the very form: after «عَنْ» the -i comes from the preposition (2); «اثْنَيْ» is the dual as object, not "a dual and a singular" (6); the dual loses -n in a chain, not "before the article" (5); never point forward («lezione 6» in 2 and 3, «lezione 43» in 7).
4. The Italian must be Italian: "begli stivaletti", "di una riunione: una, due"; a literal bracket only where it shows a structure, never «per grazia di» (2, 3, 5, 6).
- «وَ» + pronoun + present (الحَال) is not "e": "mentre", "senza" + infinitive when it is denied («وَأَنَا لَا أُصَدِّق», 2). "«كَانَ» con un presente", never "«كَانَ» con l'imperfetto" (4).
- "Forse" is قَدْ, رُبَّمَا, لَعَلَّ alike: in such a sentence the blank is the verb after it, not the word for "forse" (3).
- The literal bracket is the words alone, joined by hyphens: "(con la-madre del-mio-occhio)", never "(letteralmente: ...)" (7).
- "بَسِيط" is semplice, not piccolo; "حَضَرَ" a meeting is "essere a", not "frequentare" (6).

## Rules added after week 2

1. After a noun, look up its gender and follow it to the adjective and the verb: «قِدْر» is feminine, «تُغَطَّى القِدْرُ الكَبِيرَة» (lesson 8); «نُشِرَتْ» agrees with «صُورَتُهَا», not with the dish.
2. An exercise is read for its sense, not for its structure: no salt "put in the broth before evening", no guests sitting «عَلَى الطَّاوِلَة», no key that I have and cannot find, no bare «الجَدَّة», «الطَّالِب»; a time in a link says -a, «صَبَاحَ أَمْسِ» (lessons 8, 10, 12).
3. Every item of the block's Grammar and Notes is ticked before finishing: forms IV and X of the passive (8), «أَرَأَيْتِ» and the unit counted (9), «بِنَاءً عَلَى» (10), «لَوْ لَمْ» (11), «كَمْ أَنَا» and «رُبَّمَا» (13).
4. In a revision table each row is the same thing in each column: active and passive of one verb, the two-word verb beside its plain verb, trade, place and tool of one root, a dash where no text gives it (lesson 14).
5. A note says only what is true and plain: no sentence that explains nothing, «رَشَّ» is the first form, «أَحَاطَ عِلْمًا» is to inform, not to be informed (lessons 8, 10, 11, 13).
- The joke of a line must live in the Italian too: «قَامَتِ النَّخْلَة بِالسُّقُوط» is "la palma ha provveduto a cadere", not "è caduta" (10); "ne ha picchiati cinque", not "ha picchiato cinque" (9).
- An Italian line follows the Italian gender: the tavolo is "lo", though «الطَّاوِلَة» is feminine (14). "Anche ... non" is "nemmeno" (12).
- A revision table with more dashes than words is the wrong table: one word a row, and a column that says what it is (14).
- The reference is always in brackets, "(Fondamenti, lezione 41)", never "in Fondamenti, lezione 41" or "nella Fondamenti" (11, 12).

## Rules added after week 3

1. A revision table is built from pairs that are the same thing: a verb beside its own noun, never «أَغْضَبَنِي» beside «رَفْضَ» or «اقْتَرَحْتُ» beside «شِرَاءَ»; a plan's "table of nine" has nine rows (lesson 21).
2. Every reason in a note is checked against the form: «جَارِي» is who refuses, not a possessivo; «ثَمَانِي» goes with «مِئَة», not with «سَنَة»; «لَيْلَةَ رَأْسِ السَّنَة» has -i because of the chain, not the article (lessons 15, 16, 18). A note that explains nothing is cut.
3. An exercise is something a person says: not a brother working on the beach «لَا طَبِيبًا بَلْ صَيَّادًا», not "I looked at her out of shame", not «سَأَسْأَل مِمَّنْ» (lessons 17, 18, 20).
4. In an ordinary lesson no -in and no -a that nothing links, also in exercises: «بِسُرْعَة», «الجَدِيد لَجَمِيل», «الصَّغِير،», «الوَاحِد مُنْذُ» (lessons 15, 18, 19, 20).
5. One to three literal brackets in every lesson, and every «طَلَبًا», «احْتِرَامًا» and other item of the block named in a note (lessons 15–20).
- An Arabic word in a note always has its transliteration, also in a list of the same root: «شُبَّاك šubbāk», never «شُبَّاك» alone (15, 17–20). Only a prefix («لَـ») or a word already read in the same note goes without.
- No note says "riletta la battuta": it tells what the last line gives away, and stops (15, 18–20).
- «» holds Arabic only; an Italian word is in straight quotes: "loro", never «essi» (18).

## Rules added after week 4

1. After «سَـ» and «سَوْفَ» the verb is never short, also in the second half of a condition: «فَسَتَنْجَح», not «فَسَتَنْجَحْ»; and «مَنْ يَعْرِفُنَا يَعْرِف» is "colui che", not two short forms (lessons 22, 26).
2. An exercise is thrown away unless somebody would say it: not "who enters this shop every day buys a present for his mother", not "almost empty, and nobody in it", no «يَا أَخِي» or «كُلّ يَوْم» put in to reach the length, no blank that two words fill (lessons 22–27).
3. Every lesson has one to three literal brackets: lessons 22–27 had none.
4. A note carries every item of the block's Grammar, Words and Notes fields, is written for the learner and never labels itself ("Culture:", "Riga senza vocali:"); none before the last one names what the last line reveals (lessons 22, 24, 26).
5. A revision table's "non compare in nessun testo" is checked by grep, the revision's own dialogue too, and a condition table has the two short forms and the two pasts, not only «فَـ» (lesson 28).
- After «كُلّ» and a preposition the noun behind «هٰذَا» has -i: «كُلَّ هٰذَا الخُبْزِ الآن», never «الخُبْزَ» (22).
- «أَمْسِ amsi» keeps its -i everywhere, as in Fondamenti (23–25).
- A -n of «ـٌ ـً ـٍ» before an alif without hamza is joined with an i: «ابْنَةٌ اسْمُهَا ibnatuni smuhā» (25); the tool writes it now.
- «قَبْلَ سَاعَة» after a promise reads two ways ("within an hour", "an hour ago"): choose words that say one thing (22).

## Rules added after week 5

1. Read a changed exercise to the end for gender, case and ending: «جَدَّتِي نَقَصَ», «الصُّنْدُوق ثَقِيلًا» without «كَانَ», «إِنَّنِي أَبَا المِفْتَاح», «أَنْ أَفْعَل», «يَوْمِ الجُمُعَة» (lessons 30–34).
2. The usual rule holds in exercises and notes: no «عَلَيْكَ», «عِشْرِينَ عَامًا» before a consonant, «سَنَةً», «قَامَةً» or «يَفْرَحُ» (lessons 29, 31–33).
3. A note is checked word by word against its own line: the same «لَمْ يَعُدْ» is two verbs, «سَبْعَ سَنَوَات» has -a for time and not for the number, «يَحْكِي» is he who tells (lessons 33, 34).
4. Every item of the block is ticked, Culture and the clause "explained" with another verb included; «ذَاتَ يَوْم», the book's title and Ibn Battuta's airport were missing (lessons 29, 33, 34).
5. In a dialogue between strangers the Italian is Lei in every line and table (lesson 35), and a story keeps one past (lesson 34).
- «عَلَى أَنْ» is "a patto che" between two people, "con l'idea di" when one decides alone (33).
- What one measures in -an is a bare noun: «نَقَصَ وَزْنًا»; with an adjective («شَعْرًا كَثِيرًا») it is an object, and «نَقَصَ» does not take one (31).
- The word that gives the last line away gets its note, in the last note: «مُؤْتَمَر mu'tamar» was in none (31).
- The -an is feminine in Italian too: "la -an", as "la -a", "la -i" (31).

## Rules added after week 6

1. An exercise in or after a lesson said with all its endings follows the usual rule: not «لَا أَعْرِفُ رَجُلًا فِي هٰذِهِ المَدِينَةِ»; nor «كَلِمَةَ وَاحِدَة», «أَكْثَرَ مِنَ» (lessons 36, 38–41).
2. A note's reason is checked on the form: «قَوَاعِدَ» after «عَنْ» is a plural without -n, not an object; «فَاتُورَةٍ» has -in from the chain; «خَمْسُ كَبَوَات» follows the singular «كَبْوَة» (lessons 36, 38, 39).
3. Every item of the block's Grammar and Notes fields is ticked before the list is closed: the loans lesson lacked most of them, and «قَامُوس», «شَرّ», «صِفْر» were missing (lessons 36–41).
4. The `it:` of an exercise is re-read against its own Arabic, never pasted from another one; a blank never stands on a word any sentence would take («يَا», «أَيْنَ», «بَعْدَ») (lessons 37–39).
5. In a revision table every cell is filled with a word, never «—», and a paradigm the plan asks for is given whole, not replaced by «Completamento» (lesson 42).
- A note opens with the word it explains; "senza vocali:" never opens a note, and what follows it is a whole sentence (39, 40).
- «كَلِمَةُ “هَاتِف”» is a chain: the ة is said, "kalimatu" (41).
- The -a after «لَا» falls before a comma or a full stop, as every short vowel: «وَلَا قَهْوَة،», «وَلَا مَال،» (39).
- "Non compare in nessun testo" is written only after a grep in the first course too: «بِالرَّغْمِ مِنْ» is in Fondamenti 87 (42).
- The Italian keeps the word the joke lives on: "con la Visa?" – "Con la carta!" (41).

## Rules added after week 7

1. A reason in a note must hold for the line as quoted: without vowels there is no «-i» and no doubled letter to see; «قَدَم» is feminine; «دُهِشَ» does say who feels (lessons 43–47).
2. Tick the block's Notes and Culture fields one by one before writing the list: «مِفْتَاح», «أَلُو», «تَنْقُصُهَا سِنَّان», the end of the Nights' story, Marsala and Caltanissetta, «ضَوْء» and «نُور» were all left out (lessons 44–48); ten notes are two too many (47).
3. An exercise needs a logic a person would have: not «لَا أَتْعَب لِأَنَّ الطَّرِيق قَصِير، بَلْ لِأَنَّ الجَوَّ حَارّ», not «فَأَنَا أُحَضِّرُ الغَدَاء» as the second half of «سُرْعَانَ مَا», not a household trifle told with «يُرْوَى» (lessons 43, 47, 48).
4. A revision table is the plan's, row for row and column for column: all the expressions with «قَطَعَ», subject and object for the body in twos, the five senses of «حَتَّى» as lesson 47 gives them (lesson 49).
5. «» never holds an Italian word, also in the opening lines of a revision (lesson 49).
- A root is given with its letters in both scripts, «ق ط ع q ṭ ʿ», and every word of its family with its transliteration (43–48).
- "La stessa battuta, senza vocali:" and never "la riga" (43–47).
- A historical name in Italian is written as Italian books write it, without dots: Ibn Hawqal, Shahrazad (47); a ruler is a "sovrano", not a "governatore", when he governs for nobody (48).

## Rules added after week 8

1. An exercise needs a logic of its own, and never opens with «لِذَا» or «عِلَاوَةً عَلَى ذٰلِكَ»: not "go to bed late unless you have an exam", not "without the rain I would not have slept in the garden" (lessons 50–55).
2. The reason for an ending is checked on the word: «سَتَائِرَ» has -a as a plural of that pattern, «قَوَانِينَ» as an object, «أَرْبَعَ مَرَّاتٍ» -in from the chain; «لَعَلَّ» does not govern a noun that follows «مِنْ» (lessons 53, 54).
3. «إِحْدَى», «أَحَد» before a superlative take it in -i, «أَحَدُ أَكْبَرِ البُيُوتِ», and after «حَتَّى لَا» the verb is in -a (lesson 53).
4. One person in the Italian through the whole lesson: a «نَفْس» that is "il mio io" is "lui", and a speaker addressed as Lei is never "Ascoltala"; «الشَّقَّة الرَّابِعَة» is flat number four, not a fourth edition (lessons 50, 51).
5. The `it:` of ex2 has no square brackets (lessons 50–55).
- A note never talks about the table or the course ("la tabella usa", "Completamento", "le tabelle riprendono"): it says the form and where it is (56).
- In Italian text the comma is Italian: «...», «...», never «...»، «...» (50).
- A thing that Italian has in the other gender changes its title too: the coffee is "il re delle bevande", with (la-regina) in brackets (55).

## Rules added after week 9

1. Every "explained" item of the block stands in a note, the whole list: the verbs that begin, go on and stop, «مِمَّا», the four steps of a long sentence, «يُسْعِدُنِي» and «يُؤْسِفُنِي» were left out (lessons 59, 60, 62); after the last note check that no number is glued to the line above (61).
2. An `it:` is checked for quantity and direction: «يَزِيد وَزْنُهَا عَلَى كِيلُو وَنِصْف» is "supera il chilo e mezzo", not "pesa un chilo e mezzo in più"; «لَا يَلْتَقِي بَعْضُهَا بِبَعْض» is not "pochi si incontrano" (lesson 62).
3. "Nei dialoghi non c'è" in a revision is grepped first: «بِأَنْ» stood in 59 and «اقْتَصَرَ» in 57 (lesson 63).
4. An exercise has somebody in it and a logic: no bare «الرَّجُل», «الطِّفْل» or «هُوَ», no «يَا صَدِيقِي» or «فِي المَكْتَب» to reach the length, no half line of the text (lessons 57–62).
5. In the usual rule also no -un on a predicate and no -an on ة or on a colour: «لَذِيذ جِدًّا», «صَعْبَة», «مُضْحِكَة», «قَمِيصًا أَبْيَض» (lessons 57, 58, 61).
- The hidden word of ex2 is one the course has already used: «أَجَّلَ» was in no text (60).
- A root that has a hamza writes it in Latin too: «ء ث ر ' ṯ r» (57).
- The opening of a revision names the six scenes of the week and says "ti hanno insegnato", never "questa settimana hai visto" (56, 63).

## Rules added after week 10

1. ex1 and ex2 are scenes on the lesson's structure, never a subject-free line filled up with «هٰذَا الصَّبَاح», «هُنَا», «هٰذَا المَسَاء» or a bare «الرَّجُل»: most of lessons 64–70 had to be rewritten.
2. A note's claim is checked on the line: «أُمُّهُمْ» is the subject, so the verb is not singular "because there are many brothers"; «يَا أُخْتِي» has a possessivo; «أَنَّهُ المُحِيط» is the pool, not the grandfather (lessons 64, 65, 69).
3. Every word of the line reaches the Italian: «كَمَا يُرْوَى», «مَشْكُورِين» ("gentilmente"), a feminine «القَمَر» seen as "la luna" ("la chiamo"), «جِينَّارُو» is Gennaro, «الرَّحَّالَة» with a man's voice is "il viaggiatore" (lessons 64, 67–69).
4. In a revision the lines without vowels all come first and the vowelled ones after; no "riga", "accusativo" or "genitivo"; a table of numbers has every class, from 1 to 1000 (lesson 70).
5. In an ordinary lesson no -in, also after «رُبَّ», and no -ka said before «أَنْ»: «رُبَّ صَدِيق», «إِيَّاك أَنْ»; "-īn" is bare before a noun, «خَمْسِين رَجُلًا» (lessons 65, 66, 69).
- "senza vocali:" never opens a sentence: the words before it say what is printed so ("La stessa battuta, senza vocali: ...") (64–69).
- A place has the name an Italian map gives it: Hurghada, Harissa (69).
- Newspapers have no vowels: never "leggi l'articolo prima con le vocali" (70).
