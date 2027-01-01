# Arabic for Italian speakers, Mastery: what every week must follow

This brief is complete: every rule of the course stands here. Read, in this order:

1. This file, whole, with every section "Rules added after week N" at its end.
2. The plan, work/ar/it/mastery.md: its opening sections (above all "How the Arabic is written here"), the thread table, then your lessons' blocks, twice.
3. The two models, work/ar/it/mastery/001.txt (an essay) and 002.txt (a dialogue): match their layout, the length and voice of their notes, their exercises, tasks and rubrics. For the layout of a revision only: work/ar/it/perfectionnement/070.txt (never its content), with the task that a revision has here.
4. The lessons already written in work/ar/it/mastery/, all of the week before yours at least.
5. The learner knows the two courses before this one: work/ar/it/foundation/*.txt (100 lessons, "Fondamenti") and work/ar/it/perfectionnement/*.txt (70 lessons, "Perfezionamento"), with their plans foundation.md and perfectionnement.md, whose tables "The grammar path at a glance" name the lesson that explains each point. You open them to point back, not to read them through.

**The five things that come first**

- **The Arabic of the text is in the plan. Copy it, sign for sign**, with its vowels and its punctuation. So are the model answers of the tasks. You write the rest: the Italian, the notes, the exercises, the instructions and rubrics of the tasks, the tables. A line that seems wrong to you is copied all the same and named in your report.
- **No vowel, no plural, no gender, no root and no transliteration from memory, ever.** The transliteration comes from `translit_ar.py`; the vowels, the plural, the gender and the root of a word from the plan or from `check_ar.py --say`. A word that neither gives is not used.
- **The end is not given away.** No title, no Italian line, no note and no task above the last line says what it reveals, draws its conclusion or uses its key word. This is the fault that came back most in the courses before.
- **The Italian keeps the joke.** An Italian who reads only your `it:` lines must smile where an Arab smiles.
- **Nothing before its lesson.** Exercises, examples and tables use words met in a text of the three courses up to this lesson, and structures that the path has brought.

Files: work/ar/it/mastery/NNN.txt, one lesson each, a new file you create, starting:

    course: ar
    stage: mastery
    bases: it

    == N C1
    numeral: الدَّرْسُ الثَّالِث
    title: ...
    title.it: ...

Levels: C1 1–25, C2 26–100.

## The lesson

- `numeral:` the plan's Numeral, without its transliteration (the tool writes `numeral.pron.it:` under it).
- `title:` the plan's Arabic title, `title.it:` its Italian, no Arabic in it, no transliteration line. Revisions: `kind: revision` on the line after `== N C1`, مُرَاجَعَة, "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per line of the text, f or m, from the plan's Voices field: two speakers alternate line by line; "one voice" is the same letter throughout, also where the text quotes other people; a list in [ ] is copied as it stands.
- `dialogue:` one item per line of the plan, in its order, each with `it:`, and `pron:` from the tool.
- `pron:` never written by hand. `translit_ar.py FILE --write` adds the missing lines and the transliteration that a «...» or a table cell of notes, tasks and rubrics lacks, and says which letter has no vowel or which word lacks its link when it cannot read a sentence. Then correct the Arabic, never the transliteration. If you change an Arabic sentence afterwards, delete its old pron line and run the tool again. A right form that the tool cannot read stays, and you name it in the report: no ending is added to please it.
- `notes.it:` ten to twelve notes, fourteen at most, never more (see "Notes").
- `ex1:` five sentences, `ex2:` five with [blanks] (see "Exercises"). `tasks:` the block's one or two open tasks (see "Open tasks").
- `aside.it:` only where the block has an Aside field (lessons 25 and 49), one line.
- No `sounds.it:`, no `culture.it:`, no `pron.it:`: this course has none, not even an empty line for them. A cultural fact goes in a note on its own line of the text.
- The sections stand in this order: numeral, title, title.it, voices, dialogue, notes.it, ex1, ex2, tasks, aside.it. Free text is never hard-wrapped: each note, each row of a table, each task and rubric is one line, and every note begins on its own line: a number glued to the end of the line above loses a note.

## Register: the subject of this course

- Before you write a lesson, say to yourself what the register of its text is, and which shift is its joke. The Italian has the same register and shifts in the same line: office Arabic becomes real Italian office language ("si comunica che", "il sottoscritto"), a contract a contract, the press an agency ("Ultim'ora", "secondo fonti attendibili"), old prose an Italian a little older and barer ("v'era", "disse"), a cartoon hero a dubbed cartoon hero ("Sciagurato!"), a grandmother a grandmother.
- Irony here comes from a register kept with a straight face over an object that does not deserve it. So nobody winks and nobody explains: no exclamation mark that the Arabic lacks, no "ironicamente" in a translation.
- A note names the register of a word with the same terms through the course: parlato, della stampa, scritto, d'ufficio, letterario, antico, di un solo paese (with the country); and gives the word's sister in the register next to it: «قَامَ بِالشِّرَاء» / «اشْتَرَى», «لَقِيَ حَتْفَهُ» / «مَات».
- Between the language of books and that of the street stands the educated speech of those who talk of serious things without reading: its signs are the endings left out, short sentences, and a word of one's country now and then. Name it "il parlato colto".
- A word of one country is a usage of one language: it stands with the name of its country in the same sentence and with the word of the common language beside it, never "sbagliato", never "rozzo", no joke on an accent.

## The Italian of the lines

- Each `it:` line is first of all what an Italian would say or write there. **Say to yourself what the line means, then write it.** Where the Arabic image or construction teaches something, its literal sense follows in brackets, lower case, beside the words it explains: "Eccoti il conto (ti aspetta il-conto)". The words alone, joined by a hyphen where one Arabic word takes two; never "(letteralmente: ...)", never a bracket that says the same words again or shows no structure. One pair of brackets a line at most; **one to four in every lesson**: a lesson with none has forgotten them.
- **Every word of the Arabic line has its share in the Italian**: «فَقَطْ» (soltanto), «أَيْضًا», «حَتَّى» (perfino), «فَجْأَةً», «مَا زَالَ», «الآن», «بَلْ» (anzi), «قَدْ» + present (può darsi), «لَقَدْ» and «إِنَّ» (davvero, guardi che), «إِنَّمَا» (soltanto, invece), «كَمَا يُرْوَى». In every course before this one half of the lost jokes were a lost small word. And nothing is added that the Arabic lacks. Read each Italian line once more against its own Arabic for who does what to whom, for the tense, the number and the direction («يَزِيد عَلَى كِيلُو» is "supera il chilo", not "pesa un chilo in più"; «أَحَاطَ عِلْمًا» is to inform, not to be informed).
- **Do not translate the words and lose the sense.** An idiom takes an Italian idiom of the same sense when there is one; otherwise its sense in plain words, and its own image in the note. A saying is translated with an Italian saying as people say it; its own words go in the note.
- When a line plays on a word, the Italian finds a play of its own, or shows the word in transliteration in "..." and lets one see why it is funny, in every line that takes it up, with its sense in brackets the first time. A word that a later line takes up again gets one Italian word that works in every place, chosen before the first line. "La palma ha provveduto a cadere", not "è caduta": the comic form is the joke.
- **Tu and Lei.** «أَنْتَ», «أَنْتِ» and -k are one for everybody; the Italian has tu among family, friends, children and to the learner, Lei between strangers and at work: the scene tells which, and the block when it is not plain. Fix it once and keep it for every line, title, notes, tables and tasks included, fixed phrases too («ادْخُلْ» to a customer is "entri"). **Lei, Suo, Sua, La, Le take the capital in every line and every note.** «أَنْتُمْ» is voi, and in office letters the "Lei" or "Voi" of an Italian letter.
- The gender of who speaks and of who is spoken to comes from the scene and from `voices:`, before the first line is written, trades and surnames too. **Pronouns and adjectives follow the Italian noun, not the Arabic one**: «قَهْوَة» is feminine, the coffee is "lo"; «الطَّاوِلَة» is "il tavolo", so "lo"; «القَمَر» is "la luna", so "la chiamo"; when a title or a joke lives on the gender, the bracket shows it: "il re delle bevande (la-regina)".
- Tenses: a tale, an old page, a life in passato remoto and imperfetto; a story of yesterday in passato prossimo; one choice from the first line to the last, tasks included. After «كُلَّمَا», «مَهْمَا», «أَيْنَمَا», «مَنْ» two Arabic pasts often hold for every time: the Italian is a present. "Per poco non" keeps its "non" and takes the imperfetto; "sebbene", "a meno che", "prima che", "magari", "purché" take the congiuntivo; what is not real takes congiuntivo and condizionale.
- «وَ» + pronoun + verb (the state) is "mentre", or "senza" + infinitive when it is denied: never "e".
- One thing keeps one Italian name in the three courses («عَرَبَة» carrozza, «قِطَّة» gatta, «مُعَلِّمَة» maestra), and a word one sense where the sense is the same. «أَمْسِ» is "ieri", «قَبْلَ المَوْعِد» "in anticipo".
- Verse: the sense line by line, in good Italian prose cut like the verse, half-lines separated by " / "; a rhyme only if it comes by itself, but where the Arabic rhymes to make one laugh (81, 57) the Italian lets one hear a rhyme now and then. The note says what is lost.
- Names are written as an Italian newspaper or book would, without signs: Khalid, Ibn Battuta, al-Mutanabbi, al-Jahiz; the signs belong to the transliteration. A place has the name an Italian map gives it (Bassora, Aleppo, Il Cairo, Damasco, Fez). «سَيِّدَتِي» and «سَيِّدِي» to a stranger are "signora", "signore".
- In `it:` lines there is no «» and no Arabic; quoted speech takes "...", straight, a quotation inside it '...'; apostrophes are straight; three points are "...". No English word where Italian has one.
- A line whose joke is given by a printed word (a sign, a headline, a misprint) keeps it a printed word.
- Last of all read the Italian alone, from the title to the last line: does the end land?

## Notes

- Ten to twelve, fourteen at most, **in the order of the lines**. Each starts with the words it explains, **quoted from the line exactly as they stand there**, sign for sign, with their transliteration, then a colon: «لَقِيَتْ حَتْفَهَا laqiyat ḥatfahā» (battuta 4): .... A few words, not the whole line; never two pieces of a line joined; a word quoted from a link is quoted with the next word («زَوْجَتُكَ الآن»), or it would show a vowel that nothing asks for.
- Each says one or two things, in 40 to 90 words. More is two notes, or has something to cut. Two points on the same line are one note, unless one of them is the lesson's step. A note that explains nothing, or only repeats the translation, is cut.
- **The step the block calls "explained" is explained whole**, clause by clause, in as many notes as its parts need: what it does to the sentence and to the reader, what follows it, its sister in another register, what an Italian would say wrongly, the example of the text. Not "lo vedremo", not left for the revision. What is "recalled" gets one sentence with its lesson. A table the Grammar field asks for stands in the note. Before you finish, tick every clause of Grammar and every subject of Notes, the ones after the last semicolon too: in every course half of the faults were items of the block left out.
- Then the rest: register and its shift; what is meant and not said; the word against its near-synonyms, with the difference said in one line; collocations (which noun this verb takes); an idiom with its real sense first and its image after; irony, and how it is made; rhetoric with its Arabic name when the block gives it («الجِنَاس», «التَّوْرِيَة»), then its Italian one.
- A new noun that a note names has its plural after it in round brackets, as the plan gives it: «قَارِب qārib» (plurale «قَوَارِب qawārib»); a new verb "he did, he does": «أَفْسَدَ afsada», «يُفْسِد yufsid» (rovinare). When the plan gives no plural, write none. "Plurale" in full, never "pl.".
- Roots: one note at most, from the plan's Roots field: the letters with spaces **in both scripts**, «ق ط ع q ṭ ʿ», a hamza written in Latin too («ء ث ر ' ṯ r»), only the words the plan gives, each with its transliteration and its meaning. No word of your own, no story about it.
- **An Arabic word in a note always has its transliteration**, also in a list; only a prefix («لَـ») or a word already read in the same note goes without.
- **As printed**: in about one lesson out of two, and always where the Notes field asks, one note shows the plan's line, or a word of it, as a newspaper prints it, and says how the reader knows. The note opens with the words it explains, like every other, and then: "La stessa battuta, senza vocali: «...»", the line copied from the plan without any sign and with no transliteration after it. **"senza vocali:" never opens a note or a sentence**: the words before it say which line is printed so. Without "senza vocali" in front, an Arabic word without vowels is a fault.
- Culture and facts: **only what the block has**, no more surely than the block says it ("molti", "si racconta", "probabilmente"). "To check with a source" and "checked" are the coordinator's: write the fact as the block has it, add nothing, name it in the report. Tales, sayings and origins are told as such ("si racconta che"). No statistics, dates, etymologies, legends, quotations or anecdotes of your own; no subject of culture that the block does not have. Never "gli arabi" for what one country or one family does: name the place.
- **The last line has its note last**, and it alone may speak of the end: what turns, on which word, why it is funny or why it touches, in two or three sentences, without explaining the joke to death. No note before it, not even in passing, names what the last line reveals, explains the scene as a whole or says "come vedremo alla fine".
- Every claim is true for the very form quoted, in this line and in the others: when unsure, cut it. No "sempre", "mai", "non si dice" where the form exists with another sense: then say so. **A reason for an ending is given only if it is the real one**: ask of each what puts it there: the verb, the preposition, the chain, the number, the pattern of the word («قَوَاعِدَ» after «عَنْ» is a plural without -n, not an object; «سَبْعَ سَنَوَات» has -a because it says how long). "Il contrario di" only of a real opposite. A count is a true count. Without vowels there is no "-i" and no doubled letter to see.
- Who is the subject, who speaks, to whom: checked in `voices:` and in the sentence before the note says "lui" or "lei". In a dialogue the odd lines are one person's and the even lines the other's.
- References: "(Fondamenti, lezione N)", "(Perfezionamento, lezione N)", "(lezione N)" for this course, "(battuta N)" and "(nota N)" inside the lesson, always in brackets. N is the lesson where that very form, in that sense, first stands in a text: `first_seen.py` finds it; read the line it prints, since it also finds a word inside a longer one. Never write a number from memory, never point forward.
- Say what a word does in this sentence. No label of the plan ("explained", "Roots", "as printed", "Culture"), no word on the making or checking of the course or of the note ("la tabella usa", "qui si mostra"), no praise for the learner's Arabic, no closing line.

## Exercises

- `ex1` five sentences to translate, `ex2` five with [blanks]: new sentences. **At least six of the ten practise the step the lesson brings**: tick them, and say in the report which six. At least three blanks of ex2 are the step itself. No line of the text, not even with one word changed; no example of a note, no sentence of a task.
- Real length: ten to eighteen words, with two clauses or more; one of the five of ex1 may be a short passage of twenty-five. Count them (the article, "and", "my" are part of the word they lean on; a blank is one word). They grow with a second clause that belongs («لِأَنَّ», «حَتَّى», a relative, a state), **never with a filler**: no «هُنَا», «أَيْضًا», «كُلّ يَوْم», «هٰذَا الصَّبَاح», «فِي البَيْت», «يَا صَدِيقِي» to reach the number.
- **How to stay inside what is certain.** Few check your Arabic, so do not invent. (1) Take a line of a text already met. (2) Change one or two things: a noun for another of the same gender and number, the person of a verb whose form you have looked up, a statement into its negation, another place, another number. (3) Follow the change through the sentence to its end: the adjective, the pronoun, the verb, the number, the link of the word before, the -an, the mood of the second verb. (4) Look up every form that stands in no text: `check_ar.py --say تَكْتُبُونَ`. If it is not there, choose another sentence. (5) Say it aloud from the point of view of somebody who is in that scene: a correct sentence that nobody says is thrown away.
- Each is a whole sentence that a person would say or write in that register, in a scene one can see, with its own logic: no cause that does not cause, no "I have the key and cannot find it", no sentence that opens with «فَـ», «لِذٰلِكَ», «لِذَا» or «غَيْرَ أَنَّ» with nothing before it. It has somebody in it: a person is somebody's or has a trade («صَدِيقِي», «المُدِير»), never a bare «الرَّجُل», «الطِّفْل», «هُوَ» that nobody has named. No names but those of the text, no figures: numbers in words. The five sentences of an exercise use five different points or situations; two exercises never share a frame.
- An exercise on a register holds that register from its first word to its last; an exercise on an idiom keeps the idiom's own sense and its own kind of object; an exercise on a structure is a real instance of it.
- **One right answer for each blank, settled by the Italian.** The brackets stand round whole words, never a piece. The learner types without vowels, and the app takes ا for أ, ه for ة, ى for ي: a blank never turns on those signs, on a vowel or on an ending. Never blank a word that any sentence would take («يَا», «أَيْنَ», «بَعْدَ»), nor one printed elsewhere in ex1 or ex2, nor one the learner has not met. Beware of the pairs that both fit: سِوَى and إِلَّا and غَيْر and مَا عَدَا, كَيْ and لِكَيْ and لِـ and حَتَّى, لٰكِنْ and لٰكِنَّ and غَيْرَ أَنَّ and بَيْدَ أَنَّ, لَعَلَّ and رُبَّمَا and قَدْ, عِنْدَمَا and لَمَّا and حِينَ, لِذٰلِكَ and لِذَا and مِنْ ثَمَّ, عِنْدِي and لَدَيَّ, أَخَذَ and رَاحَ and بَدَأَ, ظَلَّ and بَقِيَ and مَا زَالَ, شَرِيطَةَ أَنْ and بِشَرْطِ أَنْ and عَلَى أَنْ, إِنْ and إِذَا, مُنْذُ and قَبْلَ, جِدًّا and لِلغَايَة, هَلْ and أَ, رَأَى and شَاهَدَ, قَالَ and أَجَابَ. If two are right, blank another word or make the Italian decide.
- The Italian of an exercise is a plain translation, no riddle and no hint, in the register of its Arabic; it says what the blank says and nothing the Arabic lacks; no square brackets in it. "Era" needs «كَانَ» in the Arabic. Never pasted from another exercise: re-read each against its own Arabic.
- In and after a lesson said with all its endings the exercises follow the usual rule, unless the sentence is a piece of the text with one change.

## Open tasks

- One or two a lesson, those of the block, in its order. Each is an item of `tasks:`: the model answer in Arabic, **copied from the block sign for sign** ("Model"), on one line; under it `it:` its Italian, `task.it:` the instruction, `rubric.it:` the check list. No `pron:` under a task.
- `task.it:` tells the learner (tu) what to write, for whom, in which register and how long, in one to three sentences: "Riscrivi ..., in circa 40 parole". It gives what is to be rewritten or answered, and never shows the solution, nor names what the last line of the text reveals before the learner has read it.
- `rubric.it:` four or five points separated by `;`, each a thing the learner can tick by looking at his own text: a fact kept, a register, a form used, a length, an effect. They come from the block's rubric, made clear; the Arabic in them stands in «» with its transliteration. The model answer meets every one of them: check it. A rubric never asks for a word or a form that the lesson has not explained.
- From week 8 the task of a revision is a short text without vowels: the instruction gives it after "senza vocali:" as the block has it, and the model answer is the same text with its vowels.

## Revisions (7, 14 ... 98)

- The text of the plan with `refs:` on every line, numbers separated by spaces: the lessons of this course, earlier than this one, whose words, forms or devices it uses, found by grep, never guessed. No exercises. One task.
- `notes.it:` opens with one or two lines on what this week taught, in words of their own, naming its six scenes ("ti hanno insegnato", never the opening of an earlier revision), then a line with the new words of the text with transliteration, plural and Italian (the plan's Notes field). An empty line, then the numbered sections of the plan, in its order, all of them, with every item they name.
- A table: a row of headings first, no `|---|` row, no «», **six columns at most**, one form or one word in a cell, every cell filled with a word (never "—"), the transliteration in its own cell or after the Arabic, the lesson in the last cell: `5` for this course, `Perfezionamento 36`, `Fondamenti 95`. A cell that mixes Arabic and Italian starts with the Italian: "entrare (دَخَلَ)". Two tables in a row need a line of text between them. A heading followed by text ends with a full stop.
- **An example is copied from the text of the lesson cited, in that very form**, a whole line or a piece of one, never two pieces joined, never from its exercises, tasks or notes, never made up: grep it before writing the number. It shows the form and the use its row names.
- A form that no text holds goes in one short line under the table, without a label, with its transliteration and its meaning, after a grep in all three courses that shows there is none; it never stands for a table the plan asks for.
- A table holds only what its title says; each row is the same kind of thing in each column; the Italian heading of a column is true of every cell under it; a paradigm has all its persons, a series all its members, a "table of nine" nine rows. No heading or cell with a label of the plan.
- Where the plan says "no table", the section is two or three sentences or a short list. Where it asks for lines as printed, those without vowels all come first, after "senza vocali:", and the vowelled ones under them.
- It ends with its last table or line: no closing remark.

## Conventions

- Arabic stands in «» with its transliteration inside, after a space: «كِتَاب kitāb», «مَاذَا تُرِيد؟ Māḏā turīd?»: a word or phrase with a small letter and no full stop, a whole sentence with its capital and its final mark. Write «كِتَاب» and let the tool add the rest. Italian words and glosses are in "..." or plain, never in «», in the opening lines of a revision too.
- A piece of a word is written with a stroke at the edge where it joins: «ـِي», «ـُك», «سَـ», «الـ», and named in Latin letters: -ī, -k, sa-. A pattern of a word is shown by an example or in Latin letters (ma- + radice), never with the letters ف ع ل, except the feet of the verse (78–81) and where a block has them.
- A wrong form is shown only right after "non" or "mai": non «البَيْتِي». Anywhere else check_ar.py and the learner take it for a mistake. Words invented by a text (47, 60, 87) are called invented in the note.
- One Italian term for each thing: lettera, vocale breve, vocale lunga, šadda (lo šadda), sukūn, articolo, lettera del sole, lettera della luna, **desinenza**, "**la -u, la -a, la -i, la -an**" for the endings (never nominativo, accusativo, genitivo), "la forma in -a", "la forma breve" of the verb, **possessivo** (on a noun), **pronome attaccato** (on a verb, on «إِنَّ», on a preposition), radice, forma ("la seconda forma"), nome del verbo (never masdar, never infinito), nome della volta (30), nome del modo (32), participio, aggettivo intensivo (68), duale, plurale irregolare, **catena** (two nouns with "di"), complemento, imperativo, femminile plurale. A structure is named by its words: «مَا mā» ... «إِلَّا illā». A line of the text is "**battuta 3**" in every kind of text, never "riga" or "frase"; a verse is "verso".
- Gender in Italian: alif, sukūn and šadda are masculine, hamza, fatḥa, kasra and ḍamma feminine; a letter is feminine ("la mīm", "la ḍād"). «ẓ» is "la ḏ scura".
- The first course is "Fondamenti", the second "Perfezionamento", this one "questo corso"; "Padronanza" only in lessons 25, 49 and 99.
- `*` is the stress sign, two stars round a syllable (na-*sī*-tu): never for anything else.
- Arabic punctuation is ، ؛ ؟ “ ” and the dot; in Italian text the comma is Italian: «...», «...». ʿ is ʿ, not ' nor ‘.

## Arabic to keep exact

These are the faults an Italian makes, and a writer too. The tools see some of them; read every Arabic sentence you wrote yourself (exercises, examples in notes, tables) once for each point.

1. **What is written is what is said.** Every inner vowel, šadda and sukūn. The last letter bare, unless: the next word begins with hamzat al-waṣl (the article, اسْم, ابْن, امْرَأَة, اثْنَان, the past, the order and the noun of the forms VII–X: البَيْتُ الكَبِير, هَلِ البَيْت); it is the first word of a chain, an adjective before its noun too (كُوبَ شَاي, طَوِيلُ القَامَة), but not كُلّ, أَيّ, غَيْر, شِبْه before a noun without article; a pronoun follows; it is a past, a form after أَنْ, لَنْ, كَيْ, لِـ, أَلَّا, حَتَّى لَا, a number from 11 to 19, a word that never changes (أَيْنَ, مَعَ, بَعْدَ, حَيْثُ, أَمْسِ ...); it is an -an with its alif. No -u or -a where nothing links: «البَيْت كَبِير», mai «البَيْتُ كَبِير»; «تُرِيد أَنْ», mai «تُرِيدُ أَنْ»; «عَلَيْك», mai «عَلَيْكَ». A comparative before مِنْ is bare. -ūn, -īn, -ān take their last vowel only before hamzat al-waṣl: «عِشْرِين عَامًا». -un and -in never outside the lines said with all their endings, not after رُبَّ either: a word that would need one before hamzat al-waṣl is moved, or another put between.
2. **The link has the right vowel**: -u for who acts and what one speaks of, -a for the object and after كَانَ, لَيْسَ, أَنَّ, إِنَّ, لَعَلَّ, لَيْتَ, -i after a preposition, on the second noun of a chain and behind هٰذَا there («كُلَّ هٰذَا الخُبْزِ الآن»). إِحْدَى, أَحَد, سَوَاء: look them up. أَبُو, أَبَا, أَبِي; ذُو, ذَا, ذِي. A time in a link says -a: «صَبَاحَ أَمْسِ».
3. **-an** on the object without article and its adjective (أُرِيد كِتَابًا جَدِيدًا), after كَانَ, لَيْسَ, كَمْ, after 11–99, on how, why and in what (وَاقِفًا, خَوْفًا مِنْ, أَكْثَر هُدُوءًا); not on ة (but رَغْبَةً فِي, عَادَةً, and a participle with its object), not on colours, comparatives, عَطْشَان and its like, irregular plurals such as مَدَارِس, most names; not on a predicate of a sentence without كَانَ.
4. **The article** on both noun and adjective, or on none; on one alone it makes a sentence. Never on a noun with a possessivo nor on the first noun of a chain.
5. **Agreement**: the adjective after its noun, in its gender, also two words away; things in the plural take the feminine singular; people their plural, women the feminine plural. شَمْس, أَرْض, نَار, نَفْس, رِيح, قِدْر, قَدَم, يَد and the other parts that come in two are feminine without ة.
6. **The verb before its subject is singular** (وَصَلَ الأَوْلَاد), after it it agrees (الأَوْلَاد وَصَلُوا).
7. **Numbers**: 3–10 with the plural, the number with ة for a masculine singular and without for a feminine one; 11–99 with the singular in -an; hundreds and thousands with the singular; ثَمَانِي with a feminine; 1 and 2 after their noun.
8. **"Non"**: لَا + present; لَمْ + short form, or مَا + past; لَنْ + form in -a; لَيْسَ + noun or adjective, never a verb; لَا + short form for a prohibition; لَا + noun in -a without article for "nessuno" (its -a falls before a pause); سِوَى and إِلَّا "soltanto" need a negation before them. After سَـ and سَوْفَ never a short form.
9. **No "essere" in the present**, no هُوَ or يَكُون put in its place (but هُوَ between two nouns that both have the article: 72). **No verb "avere"**.
10. **No infinitive**: أَنْ + the verb with its person, or the noun of the verb. كَادَ, أَخَذَ, رَاحَ, ظَلَّ, مَا زَالَ, لَمْ يَعُدْ take a plain present, أَوْشَكَ takes أَنْ; مَا إِنْ and لَمَّا a past.
11. **أَنْ** + verb; **أَنَّ** + noun or pronoun; **إِنَّ** after قَالَ and at the head of a sentence.
12. **Conditions**: after إِنْ, مَنْ, مَهْمَا both verbs short, or both past; an order followed by its answer has the answer short («تَعَالَ نَشْرَبْ»); فَـ before a second half that is no such verb (a noun, an order, سَـ, لَنْ, لَيْسَ, قَدْ); nowhere else a short form.
13. **The preposition belongs to the verb**: أَبْحَث عَنْ, أَنْتَظِر (none), أَسْأَل (none) عَنْ, أَتَّصِل بِـ, أَحْتَاج إِلَى, أَخَاف مِنْ, أَرْغَب فِي, أُوَافِق عَلَى, أَشْتَاق إِلَى, أَعْتَذِر عَنْ, أَشْكُرُك عَلَى, قَرِيب مِنْ, بَعِيد عَنْ. The Italian one is no guide: take the verb with its preposition from a text.
14. **A word that exists with another vowel is the worst fault**, since no tool sees it: جَمَل, جُمَل; مَلِك, مُلْك; شَقَّة, شُقَّة; حَمَّام, حَمَام; عَلِمَ, عَلَّمَ; مُدَرِّسَة, مَدْرَسَة; نَفْس, نَفَس; شَعْر, شِعْر; حَمَل, حِمْل; كَتَبَ, كُتِبَ. Copy a word from the plan, letter by letter and sign by sign, never write it from its sound.
15. **Register does not mix**, unless the mixing is the joke of the sentence: بَيْدَ أَنَّ, عِلَاوَةً عَلَى, يُرْجَى, تَمَّ + noun, يَتَعَيَّن live on the page; a sentence said at the table has لٰكِنْ, أَيْضًا, مِنْ فَضْلِك.
16. **The verb and the noun that go together**: اتَّخَذَ قَرَارًا, أَلْقَى خُطْبَة, أَجْرَى مُقَابَلَة, ارْتَكَبَ خَطَأ, أَدَّى دَوْرًا, وَجَّهَ سُؤَالًا: use a pair only as a text or the plan has it; when unsure that people join two words, take a plainer pair.
17. Natural first: short sentences, the subject left out when the verb says it, the verb before its subject in a text, يَا before a name or a title, the formulas where people put them, nothing translated word for word from Italian.

## Content

- Everyday modern life, gently humorous. No politics, war, borders, religion as a topic, no jokes about nations, regions, bodies or accents. «إِنْ شَاءَ اللّٰه», «الحَمْدُ لِلّٰه», «رَحِمَهُ اللّٰه» are phrases of every day: say how people use them, no more. Real people only where the block names them, with the block's facts; never an invented saying. Everything original. Never open the reference course books (they are kept outside the repository), a PDF, an audio file. Never open a file named pron-key*.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- What an Italian gets wrong, to be named when it comes: he looks for "è", "ho", "un", an infinitive, a subjunctive; he puts the article on the first of a chain; he makes the verb plural before "i ragazzi"; he uses one "se" (إِذَا, إِنْ, لَوْ, هَلْ), one "che" (أَنْ, أَنَّ, الَّذِي, مَا), one "ma"; at this level above all he keeps one register for everything. What is easier than in Italian is good news: say so.
- The app has one voice, a man's: no note or exercise depends on hearing who speaks.

## Commands you may run

Besides reading files and grep, only these:

- `python3 -I work/tools/translit_ar.py work/ar/it/mastery/NNN.txt --write` (adds the missing transliteration, in the sentences, the notes, the tasks and the rubrics; prints what it cannot read, and why)
- `python3 -I work/tools/translit_ar.py --say "كِتَابُ الوَلَد"` (the transliteration of a phrase)
- `python3 -I work/tools/plan_ar.py work/ar/it/mastery.md work/ar/it/mastery/NNN.txt` (text, title, numeral, voices and model answers as in the plan; in the exercises a form used too early or a word not met; it must print nothing)
- `python3 -I work/tools/check_ar.py work/ar/it/mastery/NNN.txt` (what is certainly wrong: vowels, hamza, endings, links, numbers, agreement, plurals; it must print nothing)
- `python3 -I work/tools/check_ar.py --unknown work/ar/it/mastery/NNN.txt` (what is doubtful: read each line, correct or keep; "a rare reading" and "a name here?" are mostly right forms, a reason in words is mostly a fault)
- `python3 -I work/tools/check_ar.py --say كِتَاب مدرسة` (a word's readings with and without vowels, plural, gender, root, level, meaning)
- `python3 -I work/tools/first_seen.py work/ar/it/foundation 'شُكْرًا'` and the same with `work/ar/it/perfectionnement` and `work/ar/it/mastery`
- `python3 -I work/tools/table_zh.py work/ar/it/mastery N N` (a revision: it reads Arabic too; every example stands in the lesson cited; only pieces of words may remain)
- `python3 -I work/tools/extra_checks.py work/ar/it/mastery/NNN.txt`
- `python3 -I work/tools/lengthen_check.py work/ar/it/mastery work/ar/it/mastery N N`
- `target/release/marea --check work/ar/it/mastery/NNN.txt`

No git, no cargo, nothing outside your own lesson files. Arabic is searched with `LC_ALL=C.UTF-8 grep`.

## Review checklist, for each lesson before you finish

1. The block ticked off item by item: text, title, numeral, voices and model answers as they stand (plan_ar.py prints nothing); every "explained" clause of Grammar; every subject of Notes and the root, in line order; every new noun with its plural and every new verb with its two forms, where a note names it; Culture only as the block has it; Aside where there is one.
2. **Every Arabic sentence you wrote yourself, one by one**: from which line does it come, and does everything follow the change? Is each word the one of the plan, sign by sign? The article, the agreement, the link, the -an, the preposition, the register? Would somebody say it, there, today?
3. The Italian, line by line against the Arabic: every small word rendered, who does what, tu / Lei with capitals, gender, number, tense, the register; one to four literal brackets; no English, no Arabic, no «». Then the Italian alone: does the end land?
4. Notes: ten to twelve, each starting from its «phrase» as it stands in the battuta named, under 90 words, every claim true, every reference opened, every «...» with its transliteration (those after "senza vocali" excepted); the end only in the last one; no note glued to the line above.
5. ex1 five, ex2 five; the step in at least six; the words counted; one answer for each blank; no filler; no blank that turns on a vowel or a hamza.
6. Tasks: model copied, `it:`, `task.it:`, `rubric.it:` with four or five points; the model ticks them all.
7. A revision: every section and row of the plan, headings in every table, every cell filled, six columns at most, every example found in the lesson cited (table_zh.py).
8. translit_ar.py --write run last on the final text, check_ar.py prints nothing, its --unknown list read, then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the checker output, for each exercise sentence the lesson and battuta it was built from, which six exercises practise the step, the facts marked "to check with a source", any line of the plan that seems wrong or unnatural to you.

## Faults of the second course, week after week

Tick each one before you finish a lesson.

- The finale given away: by a note on an early line ("la gatta sotto il mucchio"), by the Italian title, by a note that explains the scene; the word that gives the last line away has its note last.
- "Riga" or "frase" for "battuta"; "senza vocali:" at the head of a note; a transliteration missing in a list; Arabic words in "..." or Italian ones in «».
- Words about the page itself: "la tabella usa", "Completamento" in running text, "nota culturale:", "le tabelle riprendono".
- A form explained by a sense it has not, or by a rule that holds only for that line: test the rule on two other lines of the course before writing it.
- A revision example that is not in the lesson cited, or two halves joined; "non compare in nessun testo" without a grep in the three courses.
- Exercises that nobody would say: a man who looks at a woman "out of shame", guests sitting on the table, salt put in the broth "before evening", a soup that is both a cause and its effect; the text's own line with one word changed; a blank for "forse", where three words fit.
- An Italian line pasted under the wrong Arabic; half of a line untranslated; "e" for a state; "anche ... non" for "nemmeno"; the Arabic gender kept in Italian ("il luna", "la caffè").
- «-n» of «ـٌ ـً ـٍ» before hamzat al-waṣl is read -ni by the tool: «ابْنَةٌ اسْمُهَا ibnatuni smuhā»: right.
- A phrase that belongs to one person said by the other: «عَلَى أَنْ» is "a patto che" between two, "con l'idea di" when one decides alone.

## Rules added after week 1

- An adjective, a number or a verb that stands alone speaks of a noun or somebody said before: find it before writing the Italian (005 «عَنِ السَّادِسَة» is the sixth piece, not six o'clock; 006 «لَقَدْ ضَاعَ» is the shoe that is lost, not "he lost it").
- The noun after a passive is its subject («لَمْ تُعْرَفْ أَسْبَابُ الحَادِث»): only a verb with its preposition («عُثِرَ عَلَى») has a passive without one (005, note 2).
- In a table cell that mixes Italian and Arabic the tool adds no transliteration: take it from translit_ar.py --say and write it after the Arabic (005, 007).
- The letters of a root stand inside the «», in both scripts: «ص د ر ṣ d r», never «ص د ر» ṣ d r outside (003, 005, 006); a word named inside a note about a root has its transliteration too.
- A line that is all in quotation marks in the Arabic keeps them in the Italian, and the quotation inside becomes '...' (004, last line).
- The first word of a chain in ة has its link, in an exercise too: «مُبَارَاةُ كُرَةِ قَدَم», mai «مُبَارَاة كُرَة» (005). The cry is «يَا لَلْ», with -a: «يَا لَلْعَجَب», mai «يَا لِلعَجَب» (006).
- The Italian word fits the scene: «السَّائِقِين» shouted at from a car are automobilisti, not autisti; «إِلَى الحَمَّام» for a child who must wash is "per il bagno", not "in bagno" (004, 006).

## Rules added after week 2

- Read the last line first and settle what it shows about who said or wrote every earlier line: the notes stay true to that without saying it (013: the "father's" replies are Anis's, and the notes spoke of a father who learns).
- In a ritual between two people, ask who does each verb and whom each pronoun takes up: «تَعْتَذِر taʿtaḏir» is the guest declining, not the host insisting (008, line 2); «أُوصِيكُمْ بِهِ ūṣīkum bihi» recommends the man, not "quanto precede" (012).
- A line that can be read twice keeps both readings in Italian (012: «شَعَرْنَا بِكُلّ يَوْم مِنْهَا šaʿarnā bi kull yawm minhā» is "anni che abbiamo sentito passare", not "ce ne siamo accorti").
- Where the Arabic addresses somebody with «ـكُمْ» (-kum), the Italian is Lei or Voi with its capital in every line, exercise, model and task (012, 013: «أَخْبَارِكُمْ aẖbārikum» is the mother's family news, not the daughter's).
- The letters of a root stand in both scripts in every note, not only in the first ones: «ذ و ق ḏ w q» (008, 009, 011); a word named inside a root's list too: «حَفِظَ ḥafiẓa».
- A note about two lines says which line each phrase is in: "nella battuta 7" (011, note 6).
- Never the label "Completamento:" before what a lesson adds from another one: it is a word of the plan. The new phrase is one more item of the list (014).
- A rubric that asks for "two of the ways of the lesson" names them in brackets (012).
- A school or an office speaks to a parent with «ـكُمْ» in the exercises too: «ابْنَتُكُمْ», not «ابْنَتُك» (013).

## Rules added after week 3

- An exercise that asks for a blank of the step: at least three blanks of ex2 are the step's own words, and none of them stands anywhere else in ex1 or ex2 (017 had no blank on "only"; 015 printed «أَيَّتُهَا» in both).
- A note never states a sense or a rule the form has not: «أَغْمَضَ عَيْنًا عَلَى» is not "chiudere un occhio su", Italian "se fossi... avrei" is not "il condizionale in tutte e due le parti", «لٰكِنَّنِي» has a pronome attaccato, not a possessivo (016, 018).
- A revision's table row takes its example from the text of the very lesson in its last cell, and has every item the section names (021: «هُوَ السَّيْف» given as lesson 16; «لَوْ أَنَّ», «مَاذَا لَوْ», «إِنْ لَمْ», «نِعْمَ», «بِئْسَ» missing).
- A plan label never opens a note ("As printed, battuta 2:", "Recalled:"), and no note is glued to the end of the one above (018, 019, 020, 015).
- Tick the block's Notes field and Roots line subject by subject before finishing: they were left out in five lessons of six (015 «يَا سَمِيرُ»; 016 and 018 and 019 and 020 the root).
- **The length a task asks is the length of its model**, counted in Arabic words as written (the article, "and", "my" are part of their word): the plan's figures were all too high and are corrected; if the model changes, count again (017 asked 45–55 with a model of 33).
- Italian lines and glosses have "..." and never "…"; a literal gloss has a hyphen between all its words, "(le-frasi-doppie)" (021).
- A particle of one letter has its transliteration too: «لِـ li-», «لَـ la-», «كَـ ka-», «بِـ bi-» (017, 018, 020).
- An image that the text has not is not made up in a note: "una grancassa davanti a un topo" (019).
- Read the Italian of an exercise once more without the Arabic: "se ne va a letto" for a sleepiness that leaves one in bed says something else (016).

## Rules added after week 4

- A table or a claim about endings is tested row by row against the forms it shows: «زَبَائِنِ المَقْهَى» has -i because it is first in a chain, so it is no example of -a, and «أَحْمَدَ» is no "nome in -a" (025).
- A note says about a character only what the line shows: read the line again after the note (025: the wife takes Antara for a real man, not for paper; 027: the king answers twice, not once).
- Where the text is thought or memory, the Italian keeps one tense of thought (imperfetto, "avrebbe") from its first line to its last, exercises included (023).
- In «إِلَى بَيْتِهَا», when somebody else does the action, "a casa sua" points to the wrong person: "a casa di lei" (026).
- A blank is never a name of the exercises: where the step is about names, blank the other words that show it (025).
- Every verb of a root's family has its transliteration too, also when it only opens the list: «قَتَلَ qatala», uccidere (24, 25, 27).
- A table's label covers its example: «مُسْرِعِين musriʿīn» is no "parola in -an o in ة"; the label names -īn as well (26, 28).
- A revision's table on two or three ways of saying a thing has a row for each way, each with an example of its lesson, not one row and a paragraph (28).
- In the Italian of a feminine speaker, «غَيْرِي ġayrī» is "le altre" (26).
- What a person says stands between quotation marks in the Arabic whenever the Italian has them (27).

## Rules added after week 5

- A word the lesson plays on is never translated before the story explains it: show it in transliteration in every line that takes it up (034, «غَرِيمِي» written "il mio creditore" killed the whole lesson; 030, «ـهَا» must fit both the light and the lady).
- "La stessa battuta, senza vocali" is copied from this lesson's "As printed" line, then compared letter by letter (031 had lesson 30's line).
- A sentence built round a blank is a real event with somebody in it: no invented sense («الجَوْن» as "in bianco e nero"), no rope in one's hand for no reason, and the object without article keeps its -an (029, 030, 033, 034).
- A rubric is ticked against the model before it is written ("un solo verbo per frase" where the model has two, 030), and a revision's verb table shows in a column the form that the text has (035).
- In a revision only the sections have a number: a line that follows a table inside a section starts without one, and its Arabic words stand between «» (35).
- «كَـ», «لِـ», «بِـ» between «» have their transliteration too: ka-, li-, bi- (29, 32, 34).
- «لَبَن laban» is "lo yogurt" in these courses, «حَلِيب ḥalīb» "il latte" (29).
- A note that lists what a line says is checked against that line alone (30, note 12: the dress was in another one).

## Rules added after week 6

- Exercises are new sentences: not one is a line of the text, whole, cut short or with a blank put in it (39, 40 and 41 had all or nearly all ten copied), and no blank's word is printed in another of the ten.
- Read a clause of exception or exclusion for who is in and who is out before writing its Italian: «تُسْتَثْنَى عَائِلَةُ زَوْجَتِهِ» excludes the wife's family, it does not admit it (38, article 4 and two notes).
- Before the notes, make one tick list from the block's Notes field, "As printed", Culture and Roots, and give each item its note: every lesson of the week lost three to six of them.
- A table has every column and row the Sections line names («the order it stands for», "five amounts"), and a revision ends with its last table: what the plan says to add after it goes into the opening lines (39, 42).
- A rubric point the plan's model does not meet ("both parties named", "present and absent") is reworded so that it does, and named in the report (40, 42).
- Whoever is "Lei" stays "Lei" to the last line, also where the Arabic goes from «حَضْرَتُكُمْ» to «أَنْتَ» (37).
- Words that are counted in a note ("due parole") are counted in the Arabic first: «مَا شَاءَ اللّٰه» is three (40).
- A table: headers in small letters, no «» in its cells (38, 39, 42).
- The literal sense in brackets says what the Arabic words say, not the same Italian once more: «كَأَنَّ شَيْئًا لَمْ يَكُنْ» (come-se una-cosa non-fosse-stata) (41).

## Rules added after week 7

- Ask what each noun after a preposition takes up before writing the Italian: «لَمْ يَقْتَنِعَا بِالفِعْل» after the choice of a verb is "non convinti del verbo", not "non convinti affatto" (046, line 9 and its note).
- Say who is the subject when it stands after its object, and read a chain to its end: «تَحْمِلُ اسْمَهُ فُوَّهَة» is "un cratere porta il suo nome", «جَدُّ أَبِي» "il nonno di mio padre", «الجَيْب الآخَر» "l'altra tasca", «أَقْدَمُ ثُقْب مَعْرُوف مَحْفُوظ فِي مُتْحَف» is "il più antico buco conosciuto è conservato in un museo" (045, 048).
- The Italian for the turn of the last line is "la svolta", never "il turno" (043, 044, 045).
- A list or a scale in a revision is copied whole from the plan block of its lesson: the four verbs of proof, not two; the other ways of making a word, not the pattern again (049).
- The first noun of a chain has its ending also before a noun with "my": «أَزْرَارُ قَمِيصِي», «مِفْتَاحُ صُنْدُوقِي», as before one with the article (45, 46, 47).
- The names of the letters are written as the course writes the sounds: "la šīn", never "la shīn" (43, 49).
- "In cinque parole" in a note: count the Arabic words first (47).
- «قَدْ» with the present stays in the Italian: "si può forse spiegare" (49).

## Rules added after week 8

- A dialect word the lesson plays on stays visible in the Italian, in transliteration, so that the next line's misunderstanding works (052, 053: «شْلُونَك» written "come stai?" lost "che colore").
- Every ending before the article or a past of forms VII–X is written, and no other: check each exercise word by word (050–055: «الضَّيْفُ فِي», «الجَارُ لِلطَّبَّاخِ», «أَعْرِف اسْمَ»).
- A note's claim about who speaks, a form or an image is read against the line again; no filler sentence that sums up what the note "shows" (051: the passer-by called "il narratore"; 054: the mother's wish given to the mother-in-law).
- A family word is translated by who it is in the scene, not by its dictionary entry: «عَمِّي» said by a daughter-in-law is "mio suocero" (054).
- A form the course has taught is written as the course wrote it, also when the plan writes another: «الحَادِيَ عَشَرَ al-ḥādiya ʿašara» (Fondamenti), not «الحَادِي عَشَرَ» (52, 56).
- Also a particle has its transliteration in a note: «بِـ bi-», «كَـ ka-», «ـنِي -nī», «مَا … ـش mā … -š» (50, 51, 53, 54, 55); `extra_checks.py` now reports every whole word in «» that has none.
- An hour, a number or a place said again in a note is the one of the text: it is one o'clock in Mosul, not two (53); Tripoli of Lebanon is named so, because lesson 38 is in the Libyan one (54).
- "Lei" has its capital also as "La" and "con Lei" (51).

## Rules added after week 9

- Where a word with two senses carries the lesson, the Italian shows it in transliteration in every line that takes it up, and no note before the twist names the second sense (59: «بَيْت bayt», «بَحْر baḥr»; 57, note 3 had already called the old man a swindler).
- Jussive forms are read for their root before the Italian: «لَمْ تَضِعِ النُّقَط» is "i punti non sono andati persi", from «ضَاعَ», not "non si sono messi" (60).
- Where the step is a device (rhyme, double sense, a dot, a noise, hope), every exercise is built on it from the start: lesson 57 had ten unrhymed sentences and 59 had none of the second half on a double sense.
- A rubric never quotes the model answer: its Arabic example comes from the text of the lesson (57, 58, 61, 62).
- Every numbered note starts its own line, and a table the block asks for is in the note (61: two notes glued, no noise table; 60: no table of letters).
- A revision with many short lines: after the last edit read each Arabic line with the Italian right under it. In 63 six Italian lines had slipped by one («لَا.» had the examiner's question under it); `extra_checks.py` now reports it.
- «رَقَصَتْ» and «رَفَضَتْ» differ by one dot that goes from one letter to the next: count the dots of both words before a note says how many change (60).
- An exercise of a rhyme lesson rhymes, all ten (57, ex1 4); one of a hope lesson hopes, all ten (62, ex2 5).
- The capital of Sudan is «الخُرْطُوم al-H̱urṭūm», as in Perfezionamento (56, 59).

## Rules added after week 10

- Every ex sentence is new: copying the text line whole, cut or blanked is no exercise, and a structure that only fills ten words («فِي المَطْبَخ», «دَائِمًا») says nothing (069 had all ten copied; 064, 067, 068 had cats on beds and pens "arriving").
- A kināya, a proverb or a fable formula is used in its own sense and case: «كَثِيرُ الضَّيْف», «خُفَّيْ حُنَيْن» for a forgetful schoolboy, «نَؤُومُ الضُّحَى» for somebody who reads all night are not (065, 067).
- Tick every clause of Grammar against a note, in the sayings weeks too: the form of the aphorism, the other adjective patterns, the «وَلَا» comparison, the collections' two terms were all missing (066, 067, 068, 069).
- An Italian verb of daily life can be its opposite in the Arabic: «يَدْفَع» is "paga", not "spinge"; «كَالعَادَة» after a noun may be "come l'abitudine"; «انْتَظِرْنَا» is "aspettaci" (067, 068).
- A rubric that counts a device is counted in the model first (066: "three times «فَلَمَّا … قَالَ»", the model has two).
- «مَنْ» takes the two short forms only when it is a condition («مَنْ يَشْرَحْ … يَضْحَكْ»). With «كَمَنْ», «هُوَ» or a noun as the other half it is "he who", and the verb is the plain one: «مَنْ يَشْرَح مَثَلًا كَمَنْ …» (069).
- The «X، وَلَا Y» of preference is always "meglio X che Y" in Italian, in the task's model too (069).
- An adjective that is also a name (كَرِيم, سَعِيد) has no capital when it is the adjective; the man of a proverb has one («عُرْقُوب ʿUrqūb», «سِنِمَّار Sinimmār») (065, 066).
- Count before writing "altrettanti": five ages of a date have four delays between them (066).

## Rules added after week 11

- An object put at the head is still the object: its Italian keeps who does what with "l'ha" («كَلْبًا عَضَّ رَجُل» is "un cane l'ha morso un uomo", never "un cane ha morso un uomo") (071, three lines and a note).
- Before a note says who says or does something, count the line and read `voices:`: 072 gave Nabil's reply on the onions to the sister and Salma's question to "the father"; 074 spoke of a suitcase "of the first line" that is not there; 076 read «تَبْدَأُ» (the lines) as "cominciate".
- A revision's table is built from the block's Sections line, column by column, and each row is read as a claim: «نَجْمَةُ البَقَرَة» is "la stella della mucca", not "Najma is the cow", and «لَا حَفِظَكَ اللّٰه» is a curse, not a plainer answer (077, four tables of six).
- The exercises of a step are not one frame ten times: 071 had ten "my X, I V-it" and no object with -a or -an, 074 had none that held its word for the end, 076 five «نَحْنُ، X، V» without a second half.
- A lesson whose step is an order of words needs it visible in the Italian, and every lesson needs its literal bracket: 072–074 and 077 had none.
- The plan's Scene line (the city, the trade, who is who) is for you, not for the learner: a revision's opening names only what its six lessons say. Cities that no lesson named were in six revisions (014 to 063) and in 077.
- «يَنْتَظِرُ الجَمِيع» with no subject named is "aspetta tutti", not "tutti aspettano": with a verb in "he" and a noun after it, ask who does it before writing the Italian (074).
- The Italian of an object put at the head keeps the experiment visible when the text is about the order: «الكَعْكَةَ أَكَلْتُ» is "la torta ho mangiato", without "io" (072).
- «هُمْ» is for three or more, «هُمَا» for two (072). Count the words when a note counts them: «مَنْ يَسْأَل؟» is two (074).

## Rules added after week 12

- A word the plan uses with two senses keeps the sense of the scene, checked in every Italian line and note: in verse «بَيْت» is "il verso" and «حَتَّى السَّاعَة» after a silence is "perfino l'orologio" (084, "Ho una casa"); a «كِتَاب» in a pocket is "una lettera", as the block says (081).
- A transliterated or technical word of the text stays in the Italian line: a foot, a metre or a hand is never paraphrased into "un passo che torna" (079: «مُسْتَفْعِلُنْ», «رَجَز», the camels were all gone).
- Patterns, counts and rules of a craft are copied from the block's Grammar field, then checked against it: mustafʿilun is — — ᴗ —, metres count feet per half-line, ة in pause is still read -a (079, 080, 084).
- "To check with a source" never appears in a note: it is a remark for the coordinator (082, 083).
- A blank that any verb would fill is no blank on the step: «طَبَخَتِ», «يَقْرَأُ», «تَحْمِلُ» practise nothing (078, 079, 080, 081).
- A model in verse is scanned foot by foot before it is kept: «لَا يَغْضَبُ» left the last foot of 081 a syllable short, and «لَيْسَ يَغْضَبُ» fills it.
- "Mai", "sempre", "è vietato" in a note need a check against the classics: «لَيْسَ» with a verb is good Arabic («لَسْتُ أَدْرِي») (078).
- Endings in full belong to the verses and to the lessons printed in full; the prose around a verse keeps the course's rule, and so do the exercises (079–084, ten stray -u).
- The sections of a revision are "1. Title (lezioni …)." with the full stop after the number, and the headers of its tables are in small letters (084).

## Rules added after week 13

- Follow every possessive to its owner when somebody speaks of himself as "your father": «أَقَلَّ صَبْرًا مِنْ أَبِيكَ» is "meno paziente di Suo padre", not "di Lei"; an order stays an order («أَرْسِلْ مَالًا» is "manda dei soldi", not "servono dei soldi") (086).
- The Italian never gives back what the joke takes away: people without heads have no "visi" on which pain does not show (085).
- The "today" column of a table of old formulas holds what one says today, never a second old formula or a word that only means "then" (091: «أَدَامَ» given as today's «أَطَالَ», «ثُمَّ» as today's «أَمَّا بَعْدُ»).
- A grammar claim about a verb is read on that verb: «حَتَّى لَا» takes the form in -a, not the short one; «سَلَّمَ» and «رَدَّ» are two verbs; «كَنَبَ» of a dictionary joke is invented, «جَلَسَ» is the real one (085, 087).
- A table of verb forms gives for each sense a real verb that has that sense: «اسْتَيْقَظَ» (svegliarsi) is no example of "chiedere", nor «تَكَلَّمَ» of "diventare a poco a poco" (087, 091).
- Names in Italian text are plain, without the signs of the transliteration: al-Jahiz, Ibn Battuta (088).
- «صَدَقَ» is telling the truth, «صَدَّقَ» believing: read the verb of a maxim with its preposition before translating it (090).

## Rules added after week 14

- Read `voices:` before translating a name-calling or an address: an adjective in the masculine speaks of a man, whoever hears it («مِسْكِين» of the man who answers "yes" is "Poveretto", never "Poverina") (092).
- A word with two readings is settled by its sentence: «فِي المَشْهَد ثَانِيَة» is "there is a second in the scene", not "in the second scene"; «المُحَامِي» is a lawyer, not a notary (098).
- A note that says who proposes, refuses or serves is checked against the line: the officer offered «سَفَر», the mother-in-law (not the wife) beamed and served (092, 095).
- An ex2 bracket never stands round part of a word («لِ[سَمَر]», «بِ[طَرَب]»), and no sentence of an exercise is reused in the exercises of another lesson (092, 095).
- An "as printed" note stands in every lesson whose block has the field: four of six lessons had none (093, 094, 096, 097).
- A false friend works only if the Italian word fits the scene: a neighbour says "sana" of his daughter, never of his son (095).
- A person is called by name in the notes only if the dialogue names them; otherwise "l'amica", "il narratore" (093).
- A table of formulas gives the answer itself, not a description of it ("un augurio di salute"); words of a European language are in that language's own spelling: "bieb", "ħobż", not their sound (098).

## Rules added after week 15

- A count of letters is made word by word over the whole line, the small words too: line 5 of lesson 99 has nine ḍād, not eight («أَيْضًا»).
- A claim about letters is read on their shapes: «د» and «ض» do not differ by a dot («دَلَّ», «ضَلَّ», 99).
- The answer after a prohibition holds only if "se non ..." makes sense: «لَا تُسْرِعْ فِي المَطْبَخ، تَكْسِرِ الفِنْجَان» says the opposite (100); and every second verb joined to the first takes its mood («تَجِدِ … وَتَرْجِعْ», «فَتَفْهَمَ … وَتَحْفَظَهُ»).
- Every subject of Notes and Culture is ticked in the last week too: the Spanish "l", the cost of the sentence and the shape of the essay had no note (99, 100).
- Between two «» of an Italian line the comma is the Italian one, never «،»; the hamza of the transliteration is ', never ʾ (099, 100).
- The same letter is not "la" and "lui" in one line of Italian (099).
