# Russian for Italian speakers, Foundation: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "How a Foundation lesson is
   built", "The revision lesson" and "Checks". Where it speaks of English,
   read Russian; where it names figure_en.py and content/en/pronunciation.md,
   use the tool and key below.
2. METHOD.md section 1, content/FORMAT.md (with its section "Russian"),
   work/PATTERNS.md.
3. The plan: work/ru/it/foundation.md: its opening sections, the grammar
   path table, and your lessons' blocks.
4. The pronunciation key: content/ru/pronunciation.md, section "Per chi
   parla italiano". Learn it: sounds lines and notes quote sounds with
   exactly its signs.
5. Every lesson already written in work/ru/it/foundation/ (all of them in
   the first weeks; later at least the two weeks before yours): reuse their
   words, point back to their notes, match their voice and format.
   001.txt and 002.txt are the models.

Files: work/ru/it/foundation/NNN.txt, one lesson each, a new file you
create, starting:

    course: ru
    stage: foundation
    bases: it

    == N A1
    numeral: Тре́тий уро́к
    title: ...
    title.it: ...

Levels: A1 1–25, A2 26–50, B1 51–75, B2 76–100.

## The lesson

- `numeral:` the Russian ordinal + уро́к, stressed: Пе́рвый уро́к, Второ́й,
  Тре́тий, Четвёртый, Пя́тый, Шесто́й, Седьмо́й, Восьмо́й, Девя́тый,
  Деся́тый, Оди́ннадцатый, Двена́дцатый, Трина́дцатый, Четы́рнадцатый,
  Пятна́дцатый, Шестна́дцатый, Семна́дцатый, Восемна́дцатый,
  Девятна́дцатый, Двадца́тый уро́к; then Два́дцать пе́рвый уро́к, Два́дцать
  второ́й ... Тридца́тый, Три́дцать пе́рвый ... Сороково́й, Со́рок пе́рвый
  ... Пятидеся́тый, Пятьдеся́т пе́рвый ... Шестидеся́тый, Шестьдеся́т
  пе́рвый ... Семидеся́тый, Се́мьдесят пе́рвый ... Восьмидеся́тый,
  Во́семьдесят пе́рвый ... Девяно́стый, Девяно́сто пе́рвый ... Девяно́сто
  девя́тый, Со́тый уро́к. The tool adds `numeral.pron.it:`.
- `title:` a short Russian title of the scene (the plan's), stressed;
  `title.it:` its Italian. Revision lessons: title "Повторе́ние",
  title.it "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per dialogue
  line (f or m). Russian shows the speaker's gender in the past (я был / я
  была́), in short adjectives (рад / ра́да, гото́в / гото́ва, до́лжен /
  должна́, свобо́ден / свобо́дна), in nouns for people (я студе́нтка) and in
  the words others use to address them: each letter must match every such
  form in that line. A text with one voice repeats one letter.
- `dialogue:` one item per line of the plan's size, each with `it:`, a
  natural Italian translation; where Russian builds the sentence
  differently, add the word-for-word sense in brackets, only where it
  teaches something: «Mi chiamo Luca (mi chiamano Luca).»
- Address: вы to strangers, older people, in shops and offices, to a boss;
  ты among friends, family, children, young people of the same age. In
  Italian use lei / tu to match, one form per speaker through the lesson.
  вы takes a plural verb and plural short adjectives even for one person
  (вы свобо́дны), and Italian then says "lei è libero".
- `pron.it:` never write it by hand. Run
  `python3 -I work/tools/figure_ru.py work/ru/it/foundation/NNN.txt --write`
  after the dialogue is final: it adds the numeral line and, in lessons
  1–28, the whole sentence; from lesson 29 only the new words. It reads
  the sounds from the stressed Russian, so it refuses a word without its
  mark ("no stress mark on ...", "N lines need stress marks"): add the
  mark in the Russian line and run it again. Never edit a pron line to
  hide a problem in the Russian.
- `sounds.it:` one to three points on a sound of this lesson compared with
  Italian, quoting figured sounds with the key's signs (y, š, ž, χ, the
  apostrophe for softness, c / ci / c', sc / sci / sc', ts, gh, ss, z for
  the s of rosa) and the stressed syllable between asterisks, copied from
  the lesson's own pron lines (mala*ko*). In nearly every lesson of weeks
  1–4, then when a sound is new or tricky. In lessons 1–13 the sounds
  points also bring in the Cyrillic letters the plan names, a few at a
  time; 7 and 14 hold the whole alphabet table.
- `notes.it:` four to eight notes on words of the dialogue, in order, as
  BRIEF.md says. Each starts with the Russian word or phrase in «» and a
  colon: «Слу́шаю вас»: ... Explain cases, aspect, motion verbs and the
  like simply and truly, compared with Italian, with the plan's grammar
  step and nothing beyond it. Point back ("l'abbiamo visto nella lezione
  3") and ahead ("lo vedremo nella lezione di ripasso").
- `ex1:` five items, `ex2:` five sentences (four in lessons 1–2) with
  [blanks], `culture.it:` and `aside.it:` as BRIEF.md and the plan say.
- Revision lessons: BRIEF.md "The revision lesson", in Italian, with the
  plan's sections and full tables (case endings, conjugations, the
  pronouns, numbers...). The dialogue is a NEW little scene between two
  people about one situation, never a montage of the week's lines: no names
  or people from earlier lessons, one speaker per line, speakers alternate,
  the twist makes sense on its own. Lessons 7, 14, 21 and 28 get pron.it on
  their dialogue too (the tool does it).

## Stress and script

- Every Russian word of two or more syllables carries its stress mark, a
  combining acute (U+0301) typed right after the stressed vowel: зна́ю,
  молоко́. Everywhere Russian is written: titles, numerals, dialogue, ex1,
  ex2 (inside the brackets too), and Russian quoted in notes, sounds,
  culture and asides. ё is always written as ё (never е) and takes no
  mark: ещё, всё, тётя. One-syllable words have no mark (дом, вот, как),
  except a preposition or не that takes the word's stress (на́ пол, не́
  был). A hyphenated word counts as one: по-ру́сски, кто́-нибудь.
  Prepositions written with a hyphen (из-за, из-под) stay unmarked.
- Stress cannot be guessed: it is the dictionary's. It moves inside a word:
  была́ but бы́ли, жила́, начала́; го́род / города́, дом / дома́; за́нят /
  занята́; могу́ / мо́жешь; пишу́ / пи́шешь. When you are not sure of a
  form's stress, use another word whose stress you are sure of. Never
  leave a mark out to get past the tool.
- Cyrillic only in Russian text. Russian lines are all Cyrillic: never a
  Latin letter inside a Russian word (a Latin o, a, e, c, p, x, y look the
  same: type Cyrillic). Translations (`it:`), titles in Italian and the
  pron lines have no Cyrillic at all.
- In Italian free text (notes, sounds, culture, aside) every Russian word,
  phrase, ending or letter stands inside «»: «вы», «-ом», «ы». Table rows
  in a revision lesson are the only exception. Figured sounds are in Latin
  letters and take no «»: mala*ko*. Italian glosses and literal senses go
  in "..." ("ascolto voi").
- Italian prose stays Italian: quote a Russian word as an example, never
  use it as an Italian word ("ha preso il treno", not "ha preso il
  «по́езд»"; "la dacia" is Italian and fine). Write "tè", never "the".

## Rules

- Standard Russian as people in Moscow say it today, correct spelling and
  punctuation (commas before что, кото́рый, когда́ in clauses; the dash
  for a missing "is" between two nouns: Мой муж — фото́граф). Natural
  Russian, nothing a Russian speaker would find odd or bookish unless the
  plan asks for a written register.
- Everyday modern life, gently humorous: no politics, war, religion as a
  topic, or jokes about nations. Everything original. Never open the
  reference course books (they are kept outside the repository) or any
  PDF. Only well-established facts about Russia; never invent legends,
  sayings or anecdotes about real people or places.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi
  to the learner, no English words in Italian text where Italian has one.
- Each lesson uses only words and forms met before plus the plan's new
  step. Check with `python3 -I work/tools/progression.py . ru/it foundation
  1 N`. It counts every inflected form as a new word, so its "new words"
  are higher than the real count, and an exercise word it lists as "not
  met" may be another case of a word met: that is fine only if the form
  itself was explained (a case already taught); otherwise change the
  sentence.
- Any count a note states is true; every "(lezione N)" points to the lesson
  where the word first appears in a dialogue line
  (`python3 -I work/tools/first_seen.py work/ru/it/foundation 'word'`
  finds it; stress marks are ignored); ex2 Italian is a plain
  translation, never a riddle or a hint about the answer; no line
  contradicts another; one answer per blank (if ты and вы forms both fit,
  the Italian must settle it with tu or lei).
- Names belong to one lesson; no continuing story, no recurring cast.
  Russian first names with the patronymic where the scene is formal.
- Length: the plan's line count and word aim, within the curve:
  `python3 -I work/tools/lengthen_check.py work/ru/it/foundation
  work/ru/it/foundation N N` must print ok (it counts the dialogue's
  words; revision lessons are not counted). Reach the aim with natural
  lines, never with padding; a later lesson is never clearly shorter than
  an earlier one.
- Grammar truths to keep exact: six cases (nominative, genitive, dative,
  accusative, instrumental, prepositional; Italian names: nominativo,
  genitivo, dativo, accusativo, strumentale, prepositivo); в / на + the
  prepositional for where, + the accusative for where to; the accusative
  of a masculine noun for a living being is its genitive (ви́жу бра́та); no
  present "to be", no articles; the past agrees in gender and number,
  never in person; the perfective has no present, its present form is a
  future; after 2, 3, 4 the genitive singular, after 5–20 the genitive
  plural, and the last word of a compound number decides; идти́ / е́хать
  is one direction now, ходи́ть / е́здить is habit or there and back;
  never one negation with ни- words (никто́ не); unstressed о is said a,
  unstressed е and я are said i; final б в г д ж з are said p f k t š s.
- Italian traps to name when they come: ты and вы against tu and lei;
  no articles; aspect against passato prossimo and imperfetto (чита́л may
  be "ho letto" as well as "leggevo"); cases where Italian uses
  prepositions; "andare" as four verbs; "mettere" as three (положи́ть,
  поста́вить, пове́сить); "sposarsi" as three (вы́йти за́муж за, жени́ться
  на, пожени́ться); half past as "half of the next hour" (полови́на
  второ́го = l'una e mezza); пе́рвый эта́ж is the ground floor; false
  friends: фами́лия (cognome), магази́н (negozio), кварти́ра
  (appartamento), журна́л (rivista), газе́та (giornale), анекдо́т
  (barzelletta), симпати́чный (carino, of looks), кабине́т (studio,
  ambulatorio), ба́нка (barattolo), ма́рка (francobollo), обе́д (pranzo),
  котле́та (polpetta schiacciata), реце́пт (ricetta medica), купе́
  (scompartimento), арти́ст (attore, interprete).
- Revision dialogues: a scene that makes sense line by line when read
  aloud, with a clear twist at the end. Never a string of the week's
  sentences.
- Revision tables: every example true and from the lesson cited, stressed.
- Facts in the plan are checked: if you change one, say so in the report
  with the reason; never replace a true fact with a guess.
- Free text is never hard-wrapped: each note, each sounds point, the
  culture paragraph and the aside are one line each, as in 001.txt.
- One speaker per dialogue line; tenses consistent inside a story told in
  the past.

## Commands you may run

Besides reading files and grep, only these:

- `target/release/marea --check work/ru/it/foundation/NNN.txt`
- `python3 -I work/tools/figure_ru.py work/ru/it/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_ru.py --say "фра́за по-ру́сски"` (prints the
  figure of a stressed phrase, to quote in sounds)
- `python3 -I work/tools/progression.py . ru/it foundation 1 N`
- `python3 -I work/tools/first_seen.py work/ru/it/foundation 'word'`
- `python3 -I work/tools/lengthen_check.py work/ru/it/foundation work/ru/it/foundation N N`
- `grep -nP '[а-яёА-ЯЁ]\x{301}?[a-zA-Z]|[a-zA-Z][а-яёА-ЯЁ]' FILE` (Latin
  letters inside Russian words: must print nothing)

No git, no cargo, nothing outside your own lesson files.

## Review checklist, for each lesson before you finish

1. The plan's block: scene, twist kept for the last line, grammar step,
   words, sounds, culture, aside; the lines and words within the plan's
   size (lengthen_check ok).
2. Every Russian word of two or more syllables stressed, and stressed
   right; ё written; no mark on one-syllable words; no Latin letter in a
   Russian word (the grep above).
3. Each voices letter matches the gender of that line's speaker in every
   past, short adjective and noun for people; ты / вы and tu / lei
   consistent per speaker.
4. Italian natural; no Cyrillic in it: lines; every Russian word in notes,
   sounds, culture and aside inside «»; no English.
5. Notes in dialogue order, each starting from its «phrase»; every grammar
   claim true and within the plan's path; every "(lezione N)" right.
6. Sounds quote the figures exactly as the pron lines give them.
7. ex1 five items, ex2 five (four in lessons 1–2), one answer per blank,
   no unmet word (progression.py).
8. figure_ru.py --write run last, then `marea --check` prints only
   "ok, 1 lessons".

Report briefly: per lesson the lines and words, the checker output, any
word whose stress you were unsure of and what you did, anything in the
plan you changed or think is wrong.

## Rules added after week 1

- A note's claim must be true for the very forms quoted: the stress on «жить» never moves (живу́, живёшь ... all on the ending), and «жить» is first conjugation. Do not give "the stress moves" examples unless the stress really moves; when unsure, cut the claim.
- The revision dialogue is a new scene with its own twist, in new sentences that reuse the week's words (refs: to the lessons they come from), never the week's lines copied one after another.
- Revision tables: a letter counts as met if any dialogue word has it (ф in ко́фе, ц in италья́нец, ю in слу́шаю); the example must show the very sound claimed (ss between vowels: спаси́бо, not сего́дня).
- Italian text: «» only around Russian, never around an Italian word; "..." or plain text for Italian; no Cyrillic in `it:` lines, so a Russian reply is not quoted there.
- Keep every line of the plan's scene (here «Как по-ру́сски ...?» in lesson 3); a line that only praises the other's Russian, repeated from an earlier lesson, does not belong in a new scene. If a fix shortens the dialogue, add natural lines until lengthen_check is ok.

## Rules added after week 2

- The twist speaker must be the one the scene sets up: before writing the last line, check who asks, who answers and that the speakers alternate so that person really speaks last (lesson 11: the one who invited says "then I'll come to you"; lesson 13: the guard who reveals the window). A line that does not answer the previous one ("А днём?" → "Хорошо́.") is a bug.
- A word or form a note or exercise uses must already be in a dialogue line (у меня́ есть, был / была́, днём): put it in the dialogue, or change the exercise. Do not rely on the note to introduce it.
- Sounds points quote only words from the lesson's own pron lines (not де́лали if the dialogue lacks it) and say only what is true: -его / -ого has г = v after е or о; что is što, the т stays.
- Asides and notes give counts and claims only after checking (lesson 10: after lesson 7 only ъ was missing, so "a third of the alphabet left" was false). In revision lessons, a possessive example must really be a possessive (её in "я её не понима́ю" is "la"), and every table example must be a word that appears in a dialogue (но́вый did not).
- ex2 with a past tense: the Italian must settle the gender (use он / она́ as subject), because "facevi" fits both де́лал and де́лала.

## Rules added after week 3

- Read each scene aloud as a conversation: every line must answer the one before it and belong to its speaker's role (lesson 20: the teacher counts "раз, два, три", not the student; lesson 18: a woman going to Moscow cannot ask a man going to Petersburg "do you live there?"; lesson 17: the "Вме́сте? Но я бу́ду спать" objection led nowhere). Keep the plan's opening lines when they set up the scene.
- Do not repeat a joke or a phrase in several lines ("Он то́же до́ма" three times, "Э́то далеко́!" twice) and do not hand the twist over before the last line; a last line that repeats what the previous lines already agreed (lesson 15) has no twist.
- The grammar example the plan names must be in a dialogue line, with the right form: lesson 18 needs «в Москву́» (accusative) next to «в Москве́»; a revision table must hold every form the plan lists (the neuter short forms, «-ой» / «-ем» / «-ей», the imperative in «-й», «сюда́»), and each example word must be in some dialogue, so put the word there.
- A sound note says only what is true: «ь» makes the consonant soft (вальс is val', спать is spat'), it is not a "dark л" or a "final т"; a note on «его́» as an object pronoun points to «её» (lesson 13), not to the possessive of lesson 8; never claim a word "does not change" («вальс» has cases). Cite a lesson only after first_seen (the «что» of «потому́ что» is lesson 6).
- Stress every Russian word in ex1 and ex2 too (Э́тот, not Этот), and after every rewrite run lengthen_check: a lesson that falls under the minimum needs more natural lines, not padding.

## Rules added after week 4

- Do not give the twist away before the last line: lesson 27 said "я там не плаваю" and "другие плавают" before "Плавать я не умею"; lesson 25 had the girl say "Мне шесть лет" twice. Ask yourself what the last line reveals and keep every earlier line from saying it.
- Neighbouring lines must not contradict each other or ask the wrong person (lesson 26: "we don't know what he likes" then "he likes to rest"; lesson 24: the waiter asked "что у вас есть?"; lesson 28: "Нет!" did not answer "я еду один?"). A revision dialogue gets a real set-up and a last line that answers the one before.
- Stress: «ничего́» is always on the о; a long adjective (голо́дная) is not a short one (ра́да), so do not compare them; a sound note on «-ть» says the т is soft (pla*vat'), never "hard", and quotes the figure exactly as the pron line gives it (pada*ri*li, not padar*i*li).
- Cite the lesson of the very phrase you quote: «мне нра́вится» first appears in lesson 18 (only «нра́вится» is lesson 5); «ничего́ не» is lesson 11. A note that promises to explain a plan step (age: год / го́да / лет) must state it fully, not defer it to the revision.
- Revision tables: after any edit of earlier lessons every quoted example must still be a line of that lesson; forms that no dialogue holds (the other pronouns, the other days) go in a "Completamento" line, stressed, not in an example column. ex2 sentences with он / она́ need the Italian subject (Lui non legge).

## Rules added after week 5

- Count the speakers before the twist: with two voices alternating, line 1 and the last odd line belong to the same person, so an odd line count gives the twist to the one who opened. Never double a voice letter (lesson 30 had "m m") to fix it; change the line count (16 is allowed) so the right person speaks last, and do not let a middle line (lesson 29: "Тогда́ гуля́ть не на́до?") say what the last line says.
- Stress is marked in every Russian word of the file, not only the dialogue: ex1, ex2, table cells and Russian in notes (lesson 32's exercises had none). «пото́м» is stressed on the о́ (по́том is "sweat"); one-syllable «мной», «ночь», «зонт» take no mark, but «зонта́», «зонто́м» do.
- Notes state only what is true and cite the lesson where the form first appears in a dialogue: «на́ми» is not a «н-» form (only «ни́ми» from «и́ми» is); «секрета́рь» softens the р, not the т; do not claim a prefix for «подожду́» when unsure; «подари́ли» and «пода́рим» are both perfective, so they are not an aspect pair (the pair is дари́ть / подари́ть); a table cell cites the first lesson («мы» 11, «с молоко́м» 1).
- Keep every plan element in a dialogue line: lesson 30 needs an accusative adjective («на ти́хую у́лицу») next to the prepositional one, lesson 32 needs «наза́д»; and a past-tense blank in ex2 takes он / она́ in the Italian ("Lui li stava facendo"). Italian translation of «вы» is lei throughout ("le racconto", never "ve lo racconto").
- A revision dialogue lets the twist come from a fact the first lines set up (lesson 35: the neighbour above plays, and she is the colleague), and its examples in tables are words that really occur in a dialogue of the cited lesson.

## Rules added after week 6

- Stress slips to check word by word: «до́ма» (at home; «дома́» is "houses"), «лю́бишь» (not люби́шь), «нужна́» (short feminine; «ну́жен», «ну́жно»), a one-syllable word takes no mark («парк», «друг», «мной», «что»), and the numeral of lesson 40 is «Сороково́й уро́к». Type every Russian word of notes and tables with its mark too («съе́ла»).
- A line must not contradict the next one: lesson 41 had «Нигде́ не был, я дома» (nowhere, yet at home), lesson 38 said the medicine «Ну́жно» and then offered none, and the revision dialogue of lesson 42 had «Нет» and a few lines later «Я то́же зна́ю». Read the scene aloud once for facts, not only for grammar.
- Use only words and idioms the plan or an earlier lesson brought: «идёт» for "suits", «в основно́м», «ми́мо», «ведь» and «поле́зно» were all new and unexplained. When a plan form needs a dialogue line (бегу́ in lesson 40, нигде́ with нет in 41), put it in the dialogue.
- A note's claim is checked for the very word: «шкаф» is a wardrobe or cabinet, not a bookcase; «Ем» is not in lesson 23; «учи́ться» and «сде́лать» are not in any dialogue (the quoted forms are «улыба́ешься», «сде́лал»); «со мно́й» is written «со мной». Use first_seen on the exact form before citing a lesson.
- A revision table lists only what a dialogue holds: «под-» had no example, «приходи́ть» is now a dialogue form, and a line saying the second column of motion verbs does not serve ability is false («Пла́вать я не уме́ю» uses it). After rewriting a dialogue, regenerate pron.it (delete the old lines of the lesson first) so a new word's figure sits at its first occurrence.

## Rules added after week 7

- A twist must not come from a speaker who contradicts himself: in lesson 46 the future director said «Я опа́здываю ка́ждый день» before revealing he is the new director, and in lesson 47 the girl hinted «ме́ньше рабо́тать» before the grandmother line. Check what each early line of the twist speaker implies about who he is, and keep the plan's punchline for the last line only.
- Do not cite a lesson for a form or a meaning it does not hold: «играть» is in no dialogue («игра́ю» is 35), «ничего́» as "non importa" is lesson 22 (lesson 11 is "nothing"), «мно́го» is lesson 9 (lesson 3 has «немно́го»), «как всегда́» is 12, «в магази́не» is 21. Run first_seen on the exact form, and when the plan puts a rule in a later lesson (the number with persons, lesson 56), do not name that lesson in a note: say "più avanti".
- A scene's questions must answer the line before them (lesson 44: «Что ты ду́маешь?» asked twice, and «Тогда́ пода́рок я не покупа́ю» with no setup; the fix is a line that makes the last one fall: «А ты же уже́ бы́ла на их сва́дьбе!»). A plan element (пожени́лись, за́мужем / жена́т, кем) belongs in a dialogue line, not only in a note; and the plan's culture subject (Gagarin, birthdays) must be written, not replaced by another fact.
- A revision dialogue uses only words met before: the plan's twist (the car at the mechanic's) needed «маши́на» and «ремо́нт», so the twist became a mix-up with tickets built from met words. One-syllable words take no mark («да», «спал»), and the unstressed prefix of a hyphenated form is not a word: run the stress check on every file before finishing.
- Exercises and ex2 must not contradict the dialogue (lesson 43: «В пя́тницу я не рабо́таю», lesson 47: «Ми́ша ста́нет врачо́м») and a past blank needs он / она́ in the Italian («L'altra volta lei ha già regalato...»). After a rewrite that shortens the lines, lengthen_check again: lessons 47 and 48 fell under the minimum.

## Rules added after week 8

- A time joke needs a clear mechanism and a call time that fits it (lesson 52: "Полови́на второ́го — э́то полвторо́го" explained nothing, and "уже́ час жду" did not fit the clock). Say the two readings once each (полвторо́го = 1:30, полтре́тьего = 2:30), let the confused speaker also speak the last line, and write a clock the numbers agree with. The plan's hours step needs «в три часа́», «в пять часо́в», «полтора́ часа́» in the dialogue, and the ordinals only as a note.
- Age and "to whom" questions take the dative: «Ско́лько лет ста́ршей до́чери?» is a dative like «Ско́лько тебе́ лет?» (lesson 25), not a genitive; and «до́чери» is genitive, dative and prepositional, but the instrumental is «до́черью». Check the case of every form a note names.
- Never compare stress with a verb that behaves differently: «шучу́ / шу́тите» moves, «говорю́ / говори́те» does not. Stress slips of this week: «заче́м» (not за́чем), «бланк» has one syllable and takes no mark, even in the title.
- Every plan element must stand in a dialogue line and every note must quote only forms that stand there: «в гостя́х», «и́мени» (as «по и́мени и о́тчеству»), «пена́лов» and «ждать / жду» were missing or only in notes; a one-syllable «мост» in an exercise needs the nominative / accusative in the dialogue, not only «к мосту́».
- Revision tables name the true class of each example (рубль is masculine, so it is not a "feminine in -ь"); a scene's last lines must not be written as a recap that two speakers narrate in turn (lesson 55: "Мы перешли́ мост... Пото́м мы прошли́..." became one move per line).

## Rules added after week 9

- Every speaker's lines must fit who that person is in the scene: in lesson 62 the husband who came to meet his wife said «у меня́ рейс из Берли́на», and the two boards showed different cities long before the twist. Keep every clue before the last line identical on both sides (same cities, same cafés), and put the plan's grammar items in the lines (в како́м часу́ / во второ́м часу́; в ма́рте), not only in notes.
- Check each word's form and its register: «таки́ми» (not тако́ми), «пока́ магази́н не закро́ется» or «не закры́лся» only where the meaning fits, «всё ста́новится бе́лым» (instrumental), «Ты же из Ита́лии» (ведь is not yet taught), «поле́зно» is a new word (use «хорошо́»). A one-syllable vocative «Мам» and the noun «хлеб» take no mark, and a ё word is never marked twice («прилётов», not прилёто́в).
- Do not give a revision table a pronoun as an example of a noun ending («вам», «с ни́ми» are not «-ам» / «-ами»), and cite the lesson where the very form first stands in a dialogue: «ху́же» 45, «ме́ньше» 22, «не забу́дь» 48, «Подожди́» 36, «вам нра́вится» 5, «рабо́тал» 12, «э́тот» 13, «в магази́не» 21. Run first_seen before writing "(lezione N)"; it also matches inside longer words, so read the line it prints.
- A revision dialogue needs words already met: «бы́ло» and «на о́зере» were not. Write the line with met words (an elliptical sentence is fine) and check progression.py shows no new word of consequence before you finish.
- A note that defers a plan step ("più avanti") must still state it when the plan says "explained" in this lesson: the genitive after a comparative («деше́вле того́») belongs in lesson 59; «за + instrumental» may wait only if the plan says "seen".

## Rules added after week 10

- A scene's facts must hold until the twist, and the twist stays in the last lines: lesson 65 had the shoes and the crème already "in the case" although the twist is that the case is in the sold car (put the things on the floor, on a shelf, in a pocket); lesson 64 had the driver say «Вы зна́ете, где она́?» and «Не она́!» before «не по́мню, где поста́вил маши́ну»; lesson 69 had «Значи́т, я не там?» eight lines before «я попа́л не на ту сва́дьбу». Clues are fine, the conclusion belongs to the last lines. Never write nonsense to fill a line (lesson 69 had «как гло́по»).
- When the plan says a pair is explained, both aspects or both verbs stand in dialogue lines, not only in a note «more later»: класть («кладу́») next to положи́ть, ста́вить («ста́влю») next to поста́вить, ве́шать («ве́шаю») next to пове́сить; нести́ with носи́ть («ношу́»), вести́ with води́ть («води́л»), везти́ with вози́ть. In the multidirectional verbs only the first person moves the stress: ношу́ / но́сишь, вожу́ / во́дишь; the other forms of нести́ and вести́ keep it on the ending, so never write "the stress moves" for несу́ / несёшь.
- A scene that needs two actors in a given order (plan: the woman says «Не опа́здывай», the man answers; the one who asks last is not the one who answers last) needs the line count that gives the twist to the right person: with two voices alternating, an odd count ends with whoever opened, so lessons 65 and 68 use 16 lines. Write the voices line first, then the dialogue.
- Stress and forms slipped this week: «вид» and «лифт» are one syllable (no mark), «ли́фтом», «быстре́е», «семью́» (accusative of семья́), «на́шему жениху́», «выруча́ть» is stressed on -ча́- (lesson 58 has it wrong), «ви́дел», «ста́рую». A one-syllable word of a hyphen pair keeps the mark on the stressed part only («что́-то»).
- In `it:` lines never use «» around an Italian quotation (a spoken line inside the Italian takes plain "..."), and a «жить» pun (lesson 67) is carried by the Italian verb "vivere" so the translation keeps the joke. Notes cite a lesson only after first_seen on the exact form («нас» is 34, «фами́лия» 51, «три часа́» 39, «куплю́» 28, «никто́ не» 41).

## Rules added after week 11

- A story must make sense fact by fact: lesson 73 had keys "not found", then found, then "nobody came in" with no order, and the third loss never reached the door. Write the events in order (Monday, Wednesday, Friday), put each place where the keys were found in its own line, and keep the reveal (the keys hang in the lock) one line before the last-line joke.
- Plural stress and forms: «по́езд» has the plural «поезда́» (stress on the ending, like «го́род / города́»); «две» takes no mark; never write a made-up «или две» for "every minute or two" (use «ка́ждые две мину́ты»); a metro «открыт у́тром, а по́здно закрыт» is nonsense, say «рабо́тает ра́но у́тром и по́здно но́чью».
- Do not hand over the twist early: lesson 72 had «Мы бе́дные» four lines before «Сейча́с я не бога́тый». Facts in a scene must agree through the exercises too (lesson 76 ex1 said a painting was created in Moscow, the dialogue in Saint Petersburg). A guide's «зал» is a room, not a «ко́мната».
- A sound note quotes only words that have a pron line in that lesson (lesson 74 quoted «ску́чно», met in lesson 57); a revision table example must be the very word («сто» is in lesson 25, «сто́ит» is a different word) and its «Completamento» line must not misname forms («слу́шают» is the verb form, «слу́шая» the gerund).
- Italian: «da ieri sera» for «с ве́чера» at night was false; an ex2 blank on a past form needs the gender settled in Italian; a note must not equate homonyms («есть» "to eat" is not the «есть» of «у меня́ есть»).

## Rules added after week 12

- A one-syllable word never takes a mark, even when it carries the stress in a phrase: «мой» (not мо́й), «ком», «то же», «со мной». In `it:` lines no «» at all, not even around a Russian quotation or a station name: plain "..." or no quotes.
- Real-world facts in a scene must be true: «Тверска́я» and «Пу́шкинская» are on different lines, so one train never announces them in a row (Тверска́я → Теа́тральная is right); a train does not announce where "the entrance to the metro" is. A scene that needs a premise (the bag on her lap, the husband gone) says it in an earlier line (she has just woken up) instead of leaving the logic to the twist.
- Check what a note says about a form's class: «привы́к» is the past of «привы́кнуть», not a short adjective, even if it takes «к» like «гото́в»; «наше́дший» is irregular, not "a -д- before the ending". Cite the lesson where the very form is in a dialogue («кто́-то» is 41, not 71) and keep notes in the order of the lines, including notes on the false friend (журна́л is in line 1).
- Every question must be answered by the next line and every joke must follow its own logic: lesson 79 had «А сосед тоже их видит?» with no answer and a fish both «ничья́» and «чья́ же она́?»; lesson 82 asked about a forgotten «су́мка» in a scene about umbrellas; lesson 83 had «Значит, книга не подойдёт» answering nothing. Do not state the twist's two halves before the last lines (lesson 83 had both «говори́ть и ры́бу лови́ть» before the microphone and the rod).
- A revision dialogue has a `voices:` line, uses only met words (no «командиро́вка», «Каза́нь») and keeps each speaker's gender in every past form; its tables are complete when the plan says so (all six cases of the plural, with the endings) and every example is a line of the cited lesson.

## Rules added after week 13

- Name the speaker of every line before you write it and read the scene aloud once: lesson 89 had «Хотя́ я хоте́ла» answered by «Потому́ что в саду́...» from the wrong voice, a man who "went home" and then "went out", and lesson 90 had the grandmother's line «Ты же к нам ре́дко прихо́дишь» sitting on the grandson's voice letter. A scene needs time to pass in the lines (he says «я пойду́», she says «Не выходи́»), not between them.
- A fact in the plan is kept to the last line and never contradicted inside the scene: in lesson 86 she was asked to buy a cake and then the grandmother "already bakes it", in lesson 90 «мне давно́ не пять лет» gave away the age before «мне три́дцать лет». Keep the plan's twist lines (lesson 87: «такой же, как у тебя́» / «как бу́дет у тебя́»), not a new twist that answers nothing.
- Forms checked this week: «дома́» is not "of the house" (genitive «до́ма»); «реши́тся» (not ре́шится); «прихо́дят» (not приходя́т); «внук», «дво́р»→«двор», «что»: one syllable, no mark; «решилось, что...» is not Russian (use «реши́ли, что» or «реша́ется»); «варе́ньице» takes «-ице», not «-еньице»; «-ённый» is the stressed «-енный».
- A note's "(lezione N)" is checked on the exact phrase, not a part of it: «то есть» is lesson 82 (23 only has «что есть»), «чья» is 80, «поняла́» is 81. Words the plan does not bring (положи́ть, сна́чала, спроси́л with another ending...) are replaced by met words unless the plan lists them.
- Every plan element that a revision table names must be in a dialogue line of the cited lesson: «люби́мый» / «уважа́емые» (85), «ва́жно, что́бы» (87), «тако́й же» (87), «Разведённые мосты́» (85).

## Rules added after week 14

- Stress slips of this week: «слова́» (nominative plural; «сло́ва» is the genitive singular), «глубина́» (not глуби́на), «стано́вится» (not ста́новится; lessons 57 and 75 still have it), «Бо́льше», «Ста́ли», «и́ли» in notes and exercises too, and a one-syllable word takes no mark even after «на» («на дне»). Check every file with a script that lists Cyrillic words of two or more vowels without a mark.
- A correction must answer a real mistake in the line before it: lesson 95 had «банка» and «марка» bought correctly and then "corrected", and «поэтому мне показали туалет» although the doctor's room was the point. Tell the mistake in one line (he went to the bank for jam and a stamp), the correction in the next. «Бу́дьте добры́» and «разреши́те» are said by the one who asks, never by the one who answers; «Вы» to two people is "voi / siete" in Italian ("Siete arrivati"), not "lei".
- Keep the plan's twist wording when the plan gives it: lesson 97 ends «Дава́йте лу́чше обра́тно на вы: так быстре́е», not a new joke that needs words the plan does not bring (снача́ла, зако́нчу). A past blank in ex2 needs он / она́ or a name in the Russian («Ма́ша, ты не [могла́] бы»; «Он уже́ [дописа́л]»).
- Sound and particle notes say only what is true: final «д» of «ведь» is said t (viet'), not "v before д"; «-ка» makes an order lighter ("dai, dammi"), it is not "un attimo"; «ну» gets its own note when the plan names it. Every plan example of a case form (lesson 94 «на семи́») must stand in a dialogue line or be reported, never silently dropped.
- Facts: «журна́л» comes out weekly or monthly, not only monthly; «двух» is also the genitive, so the table row for «в двух шага́х» is prepositional; a revision table row must be a form that a dialogue holds (the nominative «семь» is in 94) and a note must not say "from today" for something taught in lesson 30.

## Rules added after week 15

- Advice lines must be real Russian, not a word-for-word Italian: «Ру́сские де́ти чита́ют про́сто» says that children read simply; the sense was "in children's books everything is simple" («В де́тских кни́гах всё про́сто»). «Мне прия́тно быть с тобо́й на э́тих уро́ках» becomes «Мне прия́тно занима́ться с тобо́й»; do not use «и э́то бу́дет хорошо́» as a filler ending.
- Keep every item the plan lists (lesson 99: podcasts; lesson 100: "each of its first lessons brings one of these back": «в ка́ждом из его́ пе́рвых уро́ков»), and a line must not repeat the same opening («Ты уже́» three times) or the same phrase («да́же когда́») in two lines.
- Cite a lesson only after first_seen on the exact form: «привы́к» is 57 (not 97), «смотрю́» is 19, and a note must not mention a form («дней») before the line that holds it. A late lesson still avoids new words the plan does not bring («сна́чала»: use a met word such as «лу́чше»).
- A last-lesson plan figure is checked by arithmetic (lessons 52–100 are 49), and run lengthen_check again after every rewrite: lesson 100 fell two words under the minimum.
