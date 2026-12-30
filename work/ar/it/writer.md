# Arabic for Italian speakers, Foundation: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "How a Foundation lesson is built", "The revision lesson" and "Checks". Where it speaks of English, read Arabic; where it speaks of a figured pronunciation, read transliteration: Arabic has a `pron:` line (the transliteration) under every sentence and never a `pron.it:` one.
2. METHOD.md section 1, content/FORMAT.md (with its section "Arabic"), work/PATTERNS.md.
3. The plan: work/ar/it/foundation.md: its opening sections (above all "How the Arabic is written here"), the grammar path table, and your lessons' blocks.
4. The pronunciation key: content/ar/pronunciation.md. Your sounds points and notes say nothing that contradicts it.
5. Every lesson already written in work/ar/it/foundation/ (all of them in the first weeks; later at least the two weeks before yours): point back to their notes, match their voice and format. 001.txt and 002.txt are the models.

**The three things that come first**

- **The Arabic of the dialogue is in the plan. Copy it, sign for sign**, with its vowels and its punctuation. You write the rest: the Italian, the notes, the sounds, the exercises, the culture. A line that seems wrong to you is copied all the same and named in your report.
- **No vowel, no plural, no gender and no transliteration from memory, ever.** The transliteration comes from `translit_ar.py`; the vowels, the plural and the gender of a word from the plan or from `check_ar.py --say`. A word that neither gives is not used.
- **Nothing before its lesson.** Exercises, examples in notes and tables use only words met in a dialogue up to this lesson and only structures the plan has brought.

Files: work/ar/it/foundation/NNN.txt, one lesson each, a new file you create, starting:

    course: ar
    stage: foundation
    bases: it

    == N A1
    numeral: الدَّرْسُ الثَّالِث
    title: ...
    title.it: ...

Levels: A1 1–25, A2 26–50, B1 51–75, B2 76–100.

## The lesson

- `numeral:` the plan's Numeral, without its transliteration (the tool writes `numeral.pron.it:` under it).
- `title:` the plan's Arabic title, `title.it:` its Italian. No transliteration line for a title. Revision lessons: مُرَاجَعَة, "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per dialogue line (f or m), from the plan's Voices field: who is named first opens, speakers alternate; a list in [...] is copied as it is. A text with one voice repeats one letter. (The app has one Arabic voice, a man's: write the real letters all the same.)
- `dialogue:` one item per line of the plan, in its order, each with `it:`, and `pron:` from the tool.
- `it:` a natural Italian translation, what an Italian would say there. Where Arabic builds the sentence differently, add the word-for-word sense in brackets, lower case, only where it teaches something: `Ho (presso-di-me) succo di limone.`, `Come va (come lo-stato)?`. One Arabic word that takes two Italian ones is joined by a hyphen, the article too. Often in weeks 1–6, then only for the new structure of the lesson, one per new structure, never none. Never two sets of brackets for one thing, and no more than two in a line.
- Address: Arabic says أَنْتَ, أَنْتِ and -k to everybody. The Italian has tu among family, friends and children, Lei (with a capital: Lei, Suo, La) between strangers and at work: the scene tells which. Fix it once, and keep it for every line, title included. أَنْتُمْ is voi. The gender of who speaks and of who is spoken to comes from the scene and from `voices:`; the text writes it in أَنْتَ / أَنْتِ, in the past and in the order, not in ـُك, which is one for both.
- `pron:` never written by hand. Run `python3 -I work/tools/translit_ar.py work/ar/it/foundation/NNN.txt --write`: it adds the missing lines and the transliteration that a «...» or a table cell of the notes lacks, and says which letter has no vowel or which word lacks its link when it cannot read a sentence. Then correct the Arabic, never the transliteration. If you change an Arabic sentence afterwards, delete its old pron line and run the tool again.
- `sounds.it:` one to three points on a sound of this lesson compared with Italian, from the plan's Sounds field, on words of the dialogue. In every lesson of weeks 1–4, in most of weeks 5–10, then when the plan has one. The long vowels first: an Italian shortens them, or lengthens the one where his accent falls.
- `notes.it:` four to eight notes, never more, on words of the dialogue, in the order of the lines. Each starts with the Arabic word or phrase in «» and a colon: «عِنْدِي ʿindī»: ... Explain the plan's grammar step fully and nothing beyond it, simply and truly, compared with Italian. Point back ("l'abbiamo visto nella lezione 3") and ahead ("lo vedremo più avanti").
- The plan's **Letters** point (first weeks) and **Roots** point are one note each: the root note starts from a word of the dialogue, names the root by its letters with spaces between them and hyphens in the transliteration as the plan gives it, and lists only words that the learner has met, or that the plan's Roots field gives with their meaning. Add no word of your own to a root, and no story about it.
- `ex1:` five sentences, new combinations of met words, each with `it:`; `ex2:` five sentences (four in lessons 1–2) with [blanks]. The brackets stand round whole words, the ones this lesson brings: `الشَّمْس [جَمِيلَة].` The learner types without vowels, and the app takes ا for أ, ه for ة, ى for ي: a blank never turns on those signs, on a vowel or on an ending. Numbers in words, never in figures. One right answer for each blank, settled by the Italian: beware of pairs with the same Italian (هَلْ and أَ, لِكَيْ and لِـ, أُرِيد and أَوَدّ, كَبِير for old and big, لٰكِنْ and لٰكِنَّ, عِنْدِي and لَدَيَّ, سَـ and سَوْفَ, مَا and لَمْ). If two answers are right, blank another word.
- `culture.it:` a paragraph of 60 to 110 words on the plan's subject, `aside.it:` when the plan has one, as BRIEF.md says. A lesson whose block has no Culture ("none") has none.
- Revision lessons (7, 14 ... 98): BRIEF.md "The revision lesson", in Italian, with the plan's Sections and full tables, `kind: revision`, `refs:` on every dialogue line (the lessons its words and forms come from), no exercises. The new words of its dialogue are named with their Italian in the opening lines of the notes, from the plan's Notes field.

## The exercises: how to stay inside what the learner knows

Nobody checks your Arabic but a reviewer who sees only the finished sentence, so do not invent. For each sentence:

1. Take a line of a dialogue already met, this lesson's or an earlier one.
2. Change **one** thing: another noun of the same gender and number, another person of a verb whose form stands in a dialogue or in the plan, a statement into a question with هَلْ, an affirmation into the negation the plan has brought, another place, another number.
3. Follow the change through the sentence: the adjective, the suffix, the verb, the number, هٰذَا / هٰذِهِ; the link of the word before, if the next one now begins with ا; the -an, if the noun is now an object without article.
4. A form that stands in no dialogue is looked up: `check_ar.py --say تَكْتُبُونَ`. If it is not there, choose another sentence.
5. Say it aloud, from the point of view of somebody who is in that scene: would he say it? A correct sentence that nobody says is thrown away.

ex1 and ex2 never repeat a whole line of the dialogue, not even with a blank in it. They grow with the lessons: 2–4 words a sentence in week 1, 4–7 in week 5, 6–10 from week 9, 8–13 from week 12; count them. They practise the lesson's new structure: at least two of the five blanks are on it.

## Conventions

- Arabic stands in «» with its transliteration inside, after a space: «كِتَاب kitāb», «مَاذَا تُرِيد؟ Māḏā turīd?»: a word or phrase with a small letter and no full stop, a whole sentence with its capital and its final mark. Write «كِتَاب» and let the tool add the rest. Italian glosses and literal senses are in "..." or plain. In a table no «»: `| كِتَاب | kitāb | libro |`. In `it:` lines there is no «» and no Arabic at all. Arabic speech inside an Arabic line takes “ and ”.
- A **new noun** has its plural after it, in round brackets, as the plan gives it: «كِتَاب kitāb» (plurale «كُتُب kutub»). A new verb is given as "he did, he does": «كَتَبَ kataba», «يَكْتُب yaktub» (scrivere). When the plan gives no plural, write none.
- A piece of a word is written with a stroke at the edge where it joins: «ـِي», «ـُك», «سَـ», «الـ»; and named in words in Latin letters when the tool gives no transliteration: «ـِي», -ī. A pattern of a word is shown by an example or in Latin letters (ma- + radice), never with the letters ف ع ل.
- A wrong form is shown only right after "non" or "mai": non «البَيْتِي», mai «ثَلَاث كِتَاب». Anywhere else check_ar.py and the learner take it for a mistake.
- A word of one country only (دِلْوَقْتِي, هَلَّأ, دَابَا) only where the plan has it, with the name of its country in the same sentence.
- One Italian term for each thing in the whole course: lettera, vocale breve, vocale lunga, šadda, sukūn, articolo, lettera del sole, lettera della luna, desinenza (the ending that is or is not said), possessivo (-ī, -k ...), radice, forma (II, III: from lesson 44 "la seconda forma"), nome del verbo (never masdar, never infinito for an Arabic word), participio, duale, plurale irregolare (never spezzato or fratto), "catena" for two nouns with "di" (never stato costrutto, annessione, iḍāfa), complemento, congiuntivo only as "la forma in -a", imperativo. A structure is named by its words: «أَنْ an» + forma in -a.
- Italian prose stays Italian: no English words where Italian has one, no terms of Arabic grammar that the plan does not use.
- Free text is never hard-wrapped: each note, each sounds point, the culture paragraph and the aside are one line each, as in 001.txt.
- Apostrophes are straight ('), in Italian and in the transliteration (mā'). ʿ is ʿ, not ' nor ‘. Arabic punctuation is ، ؛ ؟ “ ” and the dot; the transliteration's is ours.
- Tables have a row of headings first and no `|---|` row.

## Arabic to keep exact

These are the faults an Italian makes, and a writer too. The tools see some of them; read every Arabic sentence you wrote yourself (exercises, examples in notes, tables) once for each point.

1. **What is written is what is said.** Every inner vowel, šadda and sukūn. The last letter bare, unless: the next word begins with hamzat al-waṣl (article, اسْم, ابْن, اثْنَان...: البَيْتُ الكَبِير, هَلِ البَيْت); it is a ة whose complement follows (زُجَاجَةَ مَاء) or, from lesson 28 on, any first noun of a chain (كُوبَ شَاي), but not in عَصِير لَيْمُون and the like, nor كُلّ before a noun without article (كُلّ يَوْم); a suffix follows; it is a past, a form after أَنْ / لَنْ / لِكَيْ, a number from 11 to 19, a word that never changes (أَيْنَ, مَعَ, بَعْدَ ...); it is an -an with its alif. No -u or -a where nothing links: «البَيْت كَبِير», mai «البَيْتُ كَبِير». A comparative before مِنْ is bare too: أَطْوَل مِنْ. تَكْتُبُون and كَثِيرِين take their -a only before hamzat al-waṣl.
2. **The link has the right vowel**: -u for who acts and what one speaks of, -a for the object and after كَانَ, لَيْسَ, أَنَّ, -i after a preposition and on the second noun of a chain.
3. **-an** on the object without article and its adjective (أُرِيد كِتَابًا جَدِيدًا), after كَانَ, لَيْسَ, كَمْ, after 11–99; not on ة (سَيَّارَة), not on colours, comparatives and names.
4. **The article** on both noun and adjective, or on none; on one alone it makes a sentence (البَيْت كَبِير = la casa è grande). Never on a noun with a suffix (بَيْتِي) nor on the first noun of a chain (بَابُ البَيْت).
5. **Agreement**: the adjective after its noun, in its gender; things in the plural take the feminine singular (الكُتُب جَدِيدَة); people take their plural. شَمْس, أَرْض, نَار and the parts of the body that come in two are feminine without ة: look a noun up.
6. **The verb before its subject is singular** (وَصَلَ الأَوْلَاد), after it it agrees (الأَوْلَاد وَصَلُوا).
7. **3–10**: the noun in the plural, the number with ة for a masculine singular and without for a feminine one (ثَلَاثَةُ كُتُب, ثَلَاثُ سَيَّارَات); 11–99: the noun in the singular, in -an.
8. **"Non"**: لَا + present; لَمْ + the present cut short, or مَا + past; لَنْ + form in -a; لَيْسَ + noun or adjective, never a verb; لَا + present cut short for an order.
9. **No "essere" in the present**, no هُوَ or يَكُون put in its place. **No verb "avere"**: عِنْدِي for things, مَعِي for what one has on oneself, لِي for people.
10. **No infinitive**: أُرِيد أَنْ أَذْهَبَ, each verb with its person; or the noun of the verb, from lesson 30.
11. **أَنْ** + verb; **أَنَّ** + noun or suffix; **إِنَّ** after قَالَ.
12. **The preposition belongs to the verb**: أَبْحَث عَنْ, أَنْتَظِر (none), أَسْأَل (none) عَنْ, أَتَّصِل بِـ, أَحْتَاج إِلَى, أَخَاف مِنْ, قَرِيب مِنْ, بَعِيد عَنْ, أَذْهَب إِلَى, أَدْخُل (none, or إِلَى), شُكْرًا عَلَى. The Italian one is no guide: take the verb with its preposition from a dialogue.
13. **A word that exists with another vowel is the worst fault**, since no tool sees it: جَمَل (camel), جُمَل (sentences); مَلِك (king), مُلْك (property); شَقَّة (flat), شُقَّة (distance); حَمَّام (bath), حَمَام (pigeons); عَلِمَ (he knew), عَلَّمَ (he taught); مُدَرِّسَة (teacher), مَدْرَسَة (school). Copy a word from the plan, letter by letter and sign by sign, never write it from its sound.
14. Natural first: short sentences, the subject left out when the verb says it, يَا before a name or a title, the formulas where people put them. Nothing translated word for word from Italian: age is عُمْرِي, the time is السَّاعَة, the weather is الجَوّ, "faccio una domanda" is أَسْأَل.

## What an Italian gets wrong (name it when it comes)

- He looks for "è", "ho", "un", "Lei", an infinitive, a subjunctive: say what Arabic does instead.
- He puts the article on one of the two words, or on the first of a chain ("la porta della casa").
- He makes the verb plural before "i ragazzi", and the adjective plural for "le case".
- He says "grazie" to accept something: that is a no; the yes is مِنْ فَضْلِك.
- He gives 3–10 the gender of the noun.
- He uses one "non", one "se" (إِذَا, إِنْ, لَوْ, هَلْ), one "che" (أَنْ, أَنَّ, الَّذِي), one "quando" (مَتَى, عِنْدَمَا, إِذَا), one "ma", one "di".
- He reads the long vowel short and the short one long when his accent falls there; he drops ʿ, h and hamza, says ḥ and ẖ as c, q as k, and hears no difference between s and ṣ, d and ḍ, t and ṭ.
- What is easier than in Italian: say so, it is good news (two tenses, no "un", no "essere", one article, double consonants, words that grow from a root).

## Rules

- Everyday modern life, gently humorous: no politics, war, religion as a topic, or jokes about nations. إِنْ شَاءَ اللّٰه and الحَمْدُ لِلّٰه are phrases of every day: say how people use them, no more. Everything original. Never open the reference course books (they are kept outside the repository), a PDF, an audio file. Only well-established facts; a fact the plan marks "to check with a source" is written only as far as you are sure, and named in the report; never invent legends, sayings, statistics or anecdotes. Never "gli arabi" for what one country or one family does: name the place.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- Every element of the plan's Grammar field that is "explained" is stated in full in a note, not put off to the revision; what is "seen" gets one sentence.
- A note explains only words that stand in the dialogue, and its claim is true for the very forms quoted; when unsure, cut the claim. No "always" where there are exceptions.
- A note starts from the few words it explains, not from the whole line with its translation, and says one or two things: a note of more than about 90 words is two notes, or has something to cut.
- Any count a note states is true; every "(lezione N)" points to the lesson where that very form first stands in a dialogue line, with the same meaning: `python3 -I work/tools/first_seen.py work/ar/it/foundation 'شُكْرًا'` finds it (with or without vowels).
- `python3 -I work/tools/progression.py . ar/it foundation 1 N` lists the new words of each lesson and the exercise words not met yet: there must be none.
- ex2 Italian is a plain translation, never a riddle or a hint. An exercise never contradicts the dialogue and repeats none of its lines.
- Names belong to one lesson; exercises use no names but those of their own dialogue.

## Faults that came back in every course before this one

- **Tick off the block** element by element before finishing, clause by clause: Grammar, every listed word that a note should explain, every pair of the Notes field, Sounds, Letters, Roots, Culture, Aside. In every course and in every week something was missing.
- **The last line is not given away**: no title, translation, note, sounds point or culture paragraph above it says what it reveals. The note on the last line comes last. A culture paragraph never mentions the scene or its characters.
- A translation is what an Italian would say there; courtesy goes where an Italian puts it; the Italian agrees with the Italian noun; a saying is translated with an Italian saying, its literal words go in the note. When the scene plays on a word, the Italian shows it.
- Read each Italian line against its own Arabic once more for who does what, and that every word has its share (فَقَطْ, أَيْضًا, فَجْأَةً, حَتَّى are easily lost).
- An exercise's Italian must force the blank: "È grande" does not ask for جِدًّا, "È molto grande" does.
- No more than eight notes: join two points on the same line in one note. No words about the course's own making, no label of the plan ("Seen", "Sounds", "Roots").
- A note gives a reason only if it is the real one. No comparison with an Italian word before checking the Italian side; no comparison with an Italian sound that is not really the same; no history of a word that the plan does not give.
- A note quotes the line as it stands in the dialogue, every word and sign of it.
- Before writing "non si dice", ask whether the form exists with another meaning: then say so.
- A culture paragraph is on the plan's subject, never on a neighbouring one that is easier; it says something the reader did not know and that is certain, takes the angle no earlier one has used, and has no "the most common", "nobody minds", "more than", no general remark on hospitality or family.
- A thing keeps one Italian name in the whole course, and a word one Italian sense where the sense is the same.
- An Italian word quoted ("che", "e", "a") stands in "...", never in «». Quotation marks in an `it:` line are "...", never “...”.
- Revision: the dialogue of the plan, `refs:` on every line; every section the plan lists, every item it names, every row of a table filled; examples are lines or words of the lessons cited, in that very form, copied from that lesson's dialogue (grep it first), with the lesson number in the last cell or in brackets; a form no dialogue holds goes in a "Completamento" line, after a grep over every lesson, the revision's own dialogue included. The number in brackets is always a lesson, never a line. Headings and examples name the right class; a row's class is true. A table holds only what its title says. The revision opens with words of its own on what that week taught, never the opening of an earlier one, and ends with its last table: no closing line that sums up the week.
- No filler, no line of praise for the learner's Arabic.

## Commands you may run

Besides reading files and grep, only these:

- `python3 -I work/tools/translit_ar.py work/ar/it/foundation/NNN.txt --write` (adds the missing transliteration, in the sentences and in the notes; prints what it cannot read, and why)
- `python3 -I work/tools/translit_ar.py --say "كِتَابُ الوَلَد"` (the transliteration of a phrase)
- `python3 -I work/tools/plan_ar.py work/ar/it/foundation.md work/ar/it/foundation/NNN.txt` (dialogue, title, numeral, voices as in the plan; forms used too early in the exercises; it must print nothing)
- `python3 -I work/tools/check_ar.py work/ar/it/foundation/NNN.txt` (what is certainly wrong: vowels, hamza, endings, links, numbers, agreement, plurals; it must print nothing)
- `python3 -I work/tools/check_ar.py --unknown work/ar/it/foundation/NNN.txt` (what is doubtful: read each line, correct or keep; "a rare reading" and "a name here?" are mostly right forms, a reason in words is mostly a fault)
- `python3 -I work/tools/check_ar.py --say كِتَاب مدرسة` (a word's readings with and without vowels, plural, gender, root, level, meaning)
- `python3 -I work/tools/progression.py . ar/it foundation 1 N`
- `python3 -I work/tools/first_seen.py work/ar/it/foundation 'شُكْرًا'`
- `python3 -I work/tools/lengthen_check.py work/ar/it/foundation work/ar/it/foundation N N`
- `target/release/marea --check work/ar/it/foundation/NNN.txt`

No git, no cargo, nothing outside your own lesson files. Arabic is searched with `LC_ALL=C.UTF-8 grep`.

## Review checklist, for each lesson before you finish

1. The plan's block: dialogue, title, numeral and voices as they stand (plan_ar.py prints nothing), grammar step, sounds, letters, roots, culture, aside.
2. **Every Arabic sentence you wrote yourself, one by one: from which line does it come, and does everything follow the change? Is each word the one of the plan, sign by sign? The article, the agreement, the link, the -an, the preposition? Would somebody say it?** ("Arabic to keep exact").
3. Italian natural, no English; tu or Lei the same through the lesson; gender right for the scene; Arabic in «» with its transliteration everywhere in free text, none in `it:` lines.
4. Notes in dialogue order, four to eight, each starting from its «phrase»; every claim true and within the plan's path; new nouns with their plural; every "(lezione N)" right; the last line not given away.
5. ex1 five items, ex2 five (four in lessons 1–2), one answer per blank, no unmet word (progression.py), no structure the plan brings later, no blank that turns on a vowel or a hamza.
6. translit_ar.py --write run last on the final text, check_ar.py prints nothing, its --unknown list read, then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the checker output, for each exercise sentence the lesson and line it was built from, any fact you were not sure of, any line of the plan that seems wrong or unnatural to you.

## Rules added after week 1

- Every "explained" point, every pair of the Notes and Letters fields and every new noun's plural stands in a note: tick them off before finishing. A culture paragraph never ends on something that hints at the twist (a seat taken, with a cat on the chair as last line).
- Say each exercise aloud in Italian and Arabic: «هٰذِهِ حَقِيبَتِي كَبِيرَة» for "questa è la mia borsa grande" is broken, «هَلِ الاسْم جَمِيل؟» is never said. No name from outside the lesson (nor a flower as a name).
- Every lesson of weeks 1–6 has at least one word-for-word bracket in its dialogue.
- In notes `*` is the stress sign: never use it to mark unmet forms; write a "Completamento: ..." line under the table.
- In the `it:` lines a name is written as an Italian newspaper would, without signs: Karim, Yusuf, Layla, Sami; the signs belong to the transliteration.
- A note never repeats what the translation already says ("la sedia è sotto la gatta: la gatta ci sta sopra"): it says what Arabic does differently.
- A table cell holds one form or one word: the column is about ten letters wide in the app, and a list in a cell becomes a tower. Lists of letters go in a line of text under the table.
- In a revision the text that follows a section's heading runs on in the same line in the app: end the heading with a full stop when text and not a table comes next.

## Rules added after week 2

- A claim about spelling or word order is checked on the very word quoted: the hamza of «شَيْء» has no seat, a noun follows «هُنَاكَ», the -n falls after «أَنْ», not before.
- Every explained point, new verb ("he did, he does") and new plural of the block stands in a note, the revision's persons and table rows included; "not in any dialogue" is said only after a grep («عَلَى» is in «عَلَيْكُمْ»).
- At least two ex1 sentences use the lesson's new structure, and every ex2 blank is a word the lesson brings, not «نَعَمْ» or «لَا».
- «فِي البَحْر» is "in the water", not "al mare"; a word for a place and one for a drink that are both "caffè" in Italian must be told apart in the same lesson.
- One note per line: a number glued to the end of the line above loses a note.
- The "Completamento" line of a revision is one short sentence for the learner: which forms he has already read, and that the others complete the table. Never a list of all the forms that stand in no dialogue.
- Two tables in a row need a line of text between them. A cell that mixes Arabic and Italian starts with the Italian: "entrare (دَخَلَ)", never "دَخَلَ, entrare": the comma jumps to the wrong side.
- alif is masculine (un alif, l'alif), so is sukūn; hamza, fatḥa, kasra and ḍamma are feminine; šadda is masculine as in the key (lo šadda).

## Rules added after week 3

- A "Completamento" line never lists forms (week 2 said it, and it came back in six lessons): "nei dialoghi hai letto le forme di io e di tu; le altre completano la tabella". An example column holds only lines of the lessons cited, with the lesson number.
- Tick off the block clause by clause, the small ones too: "one: alone or with «وَاحِد»", "the noun in the plural", "-īn after a preposition", "also «لٰكِنَّهُ»", and every plural of the Words field.
- No -a or -u left at the end of an exercise: «غَسَلَ القَمِيص», «وَرَقْم مَقْعَدِك» (link only before the article). Eight with a feminine noun is «ثَمَانِي».
- Every ex2 blank is a word this lesson brings (not «أَيْنَ», «أَنْتَ», «لَا», «طَيِّب» again), and every ex1 sentence means something: «عِنْدَنَا خَمْسَة وَعِشْرُون» without a noun is not said.
- The keys are `sounds.it:`, `notes.it:`, `culture.it:`, `aside.it:`. A lesson without culture has no culture line at all: "culture: none." is shown to the learner as it stands.
- Every word of the Arabic line is in its Italian: «خَمْسَة وَعِشْرُون» had been lost. A table of a series (13–19, the days) has all its rows.
- عَرَبَة is "carrozza" in the whole course.

## Rules added after week 4

- Say the Italian of every exercise too: «[يُغَنِّي] الأَوْلَاد» is "I bambini cantano", never "Canta i bambini"; 19:00 is "le sette di sera", never "le tre di sera" for 15:00. Adjectives like «عَطْشَان», «تَعْبَان», «جَوْعَان» take no -an: after «لَسْتُ» use another word.
- A revision has every section of the plan with its full tables (all the persons of «لَيْسَ», hours 1–12, the four parts of the day, every family name listed): a "Completamento" line does not stand for them.
- A note quotes and explains in clear Italian: no "già sentite", "dice è e insiste" or half sentences; an ordinal is not the feminine of another one («الثَّالِثَة» is "terza", not the feminine of «الثَّانِي»).
- A culture paragraph says only what a source gives: no reason added for why a custom helps, no "the fish everybody eats". Time differences are checked: Morocco is on UTC+0 since September 2026.
- One name for each thing: "possessivo" for -ī, -k, -hu ... on a noun or a preposition, "pronome attaccato" on a verb and after «لٰكِنَّ»; never "suffisso". "Desinenza" is only the short ending -u, -a, -i, -an and the end of a verb.
- A sounds point is on words of this lesson's dialogue, never on words of other lessons only.
- An exam passed is "Congratulazioni!", not "Auguri!". Lei, Suo and La keep their capital inside the notes too.

## Rules added after week 5

- Count the words of ex1 and ex2: four to seven in week 5, never a two-word sentence or a piece without a sense of its own, and at least two ex2 blanks on the lesson's new structure («لَمْ», «مَا», «لَا تَقُلْ»).
- A case table is checked row by row against the plan: the second noun of a chain is -i, the predicate -un, what follows «كَأَنَّ» and «لٰكِنَّ» is -a; an example shows the ending its row names. A conjugation table has no «—»: every person is filled.
- No "indefinite + article" link in an exercise: «سَآكُل سَلَطَةَ الآن», «عِنْدَك مَوْز اليَوْم» are wrong or unsaid; put another word between.
- Tick off the block: every new verb with its two forms, every plural, every word of each root, every item of the Grammar field («لَمْ تَدْخُلِي», «إِلَيْك», «كَأَنَّ»).
- One Italian name per thing across lessons («قِطَّة» is "gatta" since lesson 5), and the title keeps the lesson's tu or Lei.
- The diphthong -aw- is the one of "auto", in every lesson; a sounds point compares two forms that both stand in the dialogue.
- "Desinenza, desinenze", never "la fine, le fini" of a word.
- The transliteration of «سَآكُل» is sa'ākul (the tool is corrected): a hamza inside a word is always written.

## Rules added after week 6

- A note states every clause of the block's Grammar, Notes, Roots and Words, and states it in full when it says "explained": the second pattern («آخِر» beside «أَوَّل»), every weak vowel (u and i), the dual verb before its subject, «بَقِينَا» and «كُنَّا» beside «زُرْنَا», both forms of every new verb, every new plural. In week 6 six lessons of seven lacked some.
- Count every exercise sentence (four words at least in week 6) and make at least two ex2 blanks the lesson's structure itself («أَنَّهُ», «إِنَّهُ»); «كَذٰلِكَ» is not "così" and «جِدًّا» does not make «أَعْرِف» "conosco molto bene".
- No sound claim from memory: the Arabic z is the s of "rosa", not the z of "zio"; ḏ is not a z; «مِنِ» keeps its n; the u of "uomo" is w, not a long ū.
- Verb forms: «سَافَرَ» is III, «تَكَلَّمَ» V, «انْتَظَرَ» VIII. A revision opens with its own words and every "Completamento" line speaks of a row or form that exists.
- A line of the dialogue is called "battuta 3", never "riga 3". In the Italian lines the three points are "...", the sign … stays in the Arabic only.
- Every Arabic word quoted in a note has its transliteration at least the first time, the roots too: ه د ء (h d ').
- "Che ne dici se" and "e se" take "andassimo" in Italian.

## Rules added after week 7

- Kinship and grammar words are checked on their meaning: «عَمَّة» is the father's sister and «عَمّ» his brother, never "zia/zio del padre"; before a pronoun it is "pronome attaccato", not "desinenza".
- A word the scene plays on stays as it is in the `it:` lines (tammuz, yulyu): translated as "luglio", "che cos'è luglio?" makes no sense.
- Tick off Roots, Notes and Grammar of the block again at the end: a whole root note, a feminine («إِصْبَع»), a time expression or the table the Grammar field asks for were missing.
- In a revision no cell says "completa": fill every cell with its form, or drop the lesson column; the "Completamento" line under the table says what no dialogue holds.
- Count the words of each exercise (four at least in week 7) and read it as a remark somebody makes: no «هُوَ» for "è", no «هُوَ يَبِيعُ البَيْت كُلّ سَنَة».
- A set phrase is checked for its colour, not only its words: «أَوْلَاد الشَّارِع» are homeless children, the boys one plays with are «أَوْلَاد الحَيّ».
- Names in Italian as they sound: «حَسَن» is Hasan with one s (Hassan would be «حَسَّان»). Month names in the tables are written small, tišrīnu.
- «مَرْأَة» stands only with the article: without it «امْرَأَة».

## Rules added after week 8

- An exercise noun that is the object takes -a when a link follows («تُشَاهِدُ التِّلِفِزْيُونَ اليَوْم», never -u), and «ـُك» is written bare («أَتَّصِل بِك»).
- A blank has one answer: «لَمَّا» and «عِنْدَمَا» both fit a past, and «أَخْبِرْنِي» needs something that says it is a man («يَا أَبِي»); every ex2 blank is a word of this lesson.
- No «فِي البَحْر» for "al mare", no «بِسُرْعَة جِدًّا», no sentence that opens with «فَـ» with nothing before it.
- Every explained point, new verb and plural of the block stands in a note, the lists inside the Grammar field too («قَابَلَ», «أَعْطَى», «يَقِف», «يَضَع», «مَتَى» only asks); week 8 lost several in each lesson.
- A table row is true of its class: «مَنْ طَبَخَ؟» is a question, not a relative; every note starts with its «phrase».
- A table has 6 columns at most (seen on the screen: with 9 the words break in two). The form's number and its Italian go in one cell («II, insegnare»); the examples of the dialogues go in a sentence under the table.
- The Italian pronoun follows the Italian noun: "il caffè ... lo berrò", though «قَهْوَة» is feminine; «اسْم» of a book is "titolo".
- "plurale", in full, never "pl.".

## Rules added after week 9

- A note quotes the dialogue sign for sign («ثَمَانِيَ», not «ثَمَانِي») and there are never more than eight: lessons 59 and 61 had 9 and 13. Count them.
- From week 9 every exercise sentence has six words at least and is something a person says; no «هُوَ» for "è", no «هُنَا» or «فِي البَيْت» added to fill it.
- Every new verb of the block stands in a note with both forms, every new noun with its plural: tick the Words field off one by one.
- A revision table has no «»; each section holds what the plan lists (the order column, "per" with no preposition, «لَيْسَ» in the sisters) and nothing false of its class («كَادَ» takes a present, not -an).
- From week 9 the dialogue still has one or two word-for-word brackets, on the new structure.
- A stressed syllable is written between stars, *...*, which the app draws in bold: na-*sī*-tu, never na-SĪ-tu.
- After a comparative with "di quanto" the Italian takes the subjunctive: "più bello di quanto pensassi"; "per poco non dimenticavo" keeps its "non".
- The note's Italian keeps the Lei of the dialogue («ادْخُلْ», "entri"), and the Italian line drops no word of the Arabic («الآن», «مَا زَالَ»).

## Rules added after week 10

- After «إِنْ» both verbs are cut short (or both past), and nowhere else: not «نَذْهَبْ» after «حَسَنًا», not in «نَذْهَبْ … إِنْ لَمْ …» with the "if" second, and a «لَا» + short form after the condition needs «فَـ»: avoid it.
- From week 9 count ex2 too: lessons 65–69 had sentences of two to five words. Widen with words that belong («أَمْسِ سُرِقَ كِتَابِي مِنَ المَكْتَب»), and «تَسْتَيْقِظُون» keeps no -a before «فِي».
- A note states the whole Grammar, Notes and Roots fields of the block (the eighth form's list, the proverb, the second root, «تِلْكَ», «خَلْفِيّ»): tick them off; in week 10 every lesson lacked some.
- The `it:` line keeps the Lei on the verb's person («تَأْكُلَ»: "Lei ha mangiato"), and the title too («اسْتَيْقِظْ!»: "Si svegli!"); «عَلَى الجَبَل» is in montagna, not in collina.
- «ẓ» is always "la ḏ scura", in the words of the key, never "una z scura". Alif is masculine: "un alif", "l'alif", never "la alif".
- A word-for-word bracket shows a structure; "(non ... ancora)" shows nothing: leave it out.
- In the everyday lessons the Italian past is the passato prossimo ("ha portato"); the passato remoto is for the tales (64 and the like).

## Rules added after week 11

- Claims on sounds and grammar are checked on the very word: «مَرَرْتُ» has no double r; «إِنَّ» and «أَنَّ» differ by the vowel, not the hamza; the -iyy colours do take -an; two words "one after the other" must stand so in the line.
- A revision section that asks for a table of a verb or of the family has every person or every relative in the table: the «أَحَبَّ» paradigm, the order, «ابْن» and «بِنْت» of each uncle and aunt. A "Completamento" line or a list of met forms does not stand for it.
- Tick off the block: Roots and the "met" verbs were missing again (س ج ل, ف و ز, «أَحَبَّ», «قَلَبَ», «أَكْمَلَ», «شَمَّ يَشُمّ»). A line of the dialogue is "battuta", never "riga".
- Every exercise has six words at least, is something a person says, and «إِلَّا» «soltanto» needs a negation («لَا يُوجَد … إِلَّا»), never a plain question with «هَلْ».
- Suo, Sua, La, Gliel' take the capital in every line said to a person called Lei ("davanti al Suo negozio"): week 11 had lost it in three lessons.
- The Italian pronoun agrees with the Italian word of the line before ("un profumo ... lo sento, non l'ho trovato"), not with the Arabic feminine.
- A bracket stands beside the words it explains and leaves the sentence whole: "finché non segnano (fino-a-che segnano)", never "Resta (fino-a-che) non segnano".

## Rules added after week 12

- From week 12 every ex1 and ex2 sentence has eight words at least (count them, a blank is one word): week 12 came with three to seven. Widen with a second clause from a dialogue, not with «فِي البَيْت كُلّ يَوْم».
- Tick off the block: 80 lacked the hundreds and thousands, 78 «وَضْع», 79 the colours of the face, 81 half the Words field, 83 «جَاءَ» beside «أَتَى».
- A "(lezione N)" is checked on the whole word: first_seen.py also finds it inside a longer one («كَتَبَ» in «مَكْتَب»). Read the dialogue line it prints.
- A revision table "with two participles" has both, and no form is called «non esiste» unless it is certain.
- A culture paragraph has 60–110 words and only what a source gives; the `it:` line keeps the tense of the Arabic («سَتَصِل» is "arriva", not "chiamerà").
- Every Arabic word named for the first time in a note has its transliteration («صَبْر ṣabr», «وَضْع waḍʿ»); without it only a word already written there.
- A bracket gives the word-for-word sense where it differs from the Italian: "(si-ferma sull'insegnante)", never the same words again ("Chi lo nutre (chi-lo-nutre)").
- After «مَهْمَا, أَيْنَمَا, كُلَّمَا» two Arabic pasts often hold for every time: the Italian is then a present ("dovunque metta la gabbia, sente tutto").
- A gloss in a note keeps the Lei of the dialogue line it explains ("dopo il Suo arrivo"), and an Italian proverb is quoted as people say it ("chi tace acconsente").
- A table has no column that repeats another one.

## Rules added after week 13

- A note is checked against the sentence it quotes: who is the subject, what is the object, who speaks. Week 13 called the object of «أَكَلَتِ السَّتَائِر» its subject, gave the runner's line to the reporter, and quoted «مِثْلِك» as «مِثْلَك».
- A claim on a word holds in the whole lesson and the next ones: «قَبْلَ الغَد» has the article, «إِذْ» does not always take «إِنَّ», «بَيْنَمَا» does not need «كَانَ».
- Read each exercise for its logic too: no "non ho tempo per cambiarmi perché fa bello", no "tocca a te mangiare il pane", no «لِذٰلِكَ» or «غَيْرَ أَنَّ» with nothing before it.
- Tick off the block: tables asked by the Grammar field (88), a line said both ways (85), «أَثْنَاءَ» against «بَيْنَمَا» (86), «مِنَ المُهِمّ أَنْ» (90), «لِأَنَّ» and «بِفَضْلِ» (88). Revision tables have no «».
- A culture paragraph stays on the plan's subject and says nothing a source does not give.
- A person in an exercise is somebody's: «صَدِيقِي ṣadīqī», «أَخِي aẖī», «المُدِير al-mudīr», never a bare «الصَّدِيق» "l'amico" that nobody has named.
- The five sentences of ex1 use five points of the lesson: three "hanno bussato alla porta" in one lesson teach one thing.
- «الحَدِيقَة» is "il parco" where one runs, "il giardino" at home; «قَبْلَ المَوْعِد» is "prima del previsto"; a medicine «si prende», its literal sense goes in a bracket.

## Rules added after week 14

- A rule in a note is checked on the word it quotes: «خَيْمَةً» does take -an (no alif on ة); «رَقْم» in «رَقْم اثْنَيْ عَشَرَ» is the first noun of the chain; the joke of a last line is read again before it is explained.
- Outside 95 no -un or -in, and no -ni on a dual that nothing follows; after «لَمْ أَعُدْ» the second verb is a plain present («أَعْمَل», «يَشْرَبُ القَهْوَة»), never cut short.
- A word quoted alone from a linked line keeps no linking vowel: quote the next word too («غَيَّرْتُمُ القُفْل»).
- An exercise sentence is a whole sentence with its own sense: no fragment («هٰذَا المِفْتَاح الَّذِي ...»), no filler «هُنَا» or «أَيْضًا» to reach eight words.
- A revision example with a lesson number is copied from that lesson's dialogue, never a form made up from its verb («يَشْرَبُونَ»); grep before writing the number.
- "Words never met" are looked for with grep in every lesson, notes and tables too, before the line says so («مُسَافِر» was in 51 and 83).
- No grammar name the course has not used: the endings are "la -u, la -a, la -i", never nominativo, accusativo, genitivo.
- When the transliteration tool cannot read a right form, the form stays and the tool is told in the report: no ending is added to please it.

## Rules added after week 15

- A sound or grammar claim is checked on the very word and line quoted: the ḥ of «حَلَمْتُ» stands before a vowel, not before l; «فَتَحْتُ» after «كُلَّمَا» was "aprivo" in that line, not "apro".
- A past fact said of an exercise carries «كَانَ» in the Arabic too: «المُنَاقَشَة حَادَّة» is "è accesa", "è stata" asks for «كَانَتِ».
- The aside and the notes state the whole block of the last lessons too: the second wave, every new word of Words («سَابِق»), both halves of a Notes pair; no plan label ("Roots:") in a note.
- The app's word is "la seconda onda", never "ondata".
