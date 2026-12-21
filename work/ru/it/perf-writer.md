# Russian for Italian speakers, Perfectionnement: what every week must follow

Read first, in this order:
1. work/ru/it/writer.md, the Foundation brief, whole: its sections "Stress
   and script" and "Rules" and every "Rules added after week N" apply here
   too (stress marks on every Russian word of two or more syllables, ё
   always written and never marked, Cyrillic only in Russian lines, every
   Russian word of Italian free text inside «», no «» in `it:` lines, no
   English, ты / вы matched by tu / lei, the voices letters, facts checked,
   one speaker per line, the twist kept for the last line). What does not
   apply in this course: pron.it lines, figure_ru.py --write, sounds,
   culture sections, progression.py and Foundation's line counts.
2. work/BRIEF.md: the sections "The learner", "Perfectionnement" and
   "Checks" (read Russian where it says English, perfectionnement where it
   says foundation).
3. METHOD.md section 2, work/PATTERNS.md section "Perfectionnement",
   content/FORMAT.md with its section "Russian".
4. The plan: work/ru/it/perfectionnement.md (its opening sections and
   thread table, then your lessons' blocks).
5. The model: work/ru/it/perfectionnement/001.txt (a word lesson). For the
   layout of the other kinds, with Italian notes, look at the Dutch course
   for Italians: work/nl/it/perfectionnement/004.txt (a portrait), 005.txt
   (a story), 007.txt (a revision lesson). Copy their layout, length and
   note style, never their content.
6. The approved lessons of this course: work/ru/it/perfectionnement/ from
   001.txt to the last one written; read all lessons of the previous week.
7. Foundation is known to the learner: work/ru/it/foundation/*.txt (100
   lessons, notes in Italian) and its plan work/ru/it/foundation.md, whose
   grammar path table names the lesson that explains each point. Never
   teach again what Foundation taught: point back to it and go further.

Files: work/ru/it/perfectionnement/NNN.txt, one lesson each, a new file you
create, starting:

    course: ru
    stage: perfectionnement
    bases: it

    == N B2      (C1 from lesson 46)
    numeral: ...
    title: ...
    title.it: ...

## The lesson

- `numeral:` the Russian ordinal + уро́к, stressed, exactly as Foundation's
  lesson of the same number writes it (Пе́рвый уро́к, Второ́й уро́к ...
  Семидеся́тый уро́к): copy it from work/ru/it/foundation/NNN.txt. No
  `numeral.pron.it:`.
- `title:` a short Russian title (the plan's, or better), stressed;
  `title.it:` its Italian, no Cyrillic. Revision lessons: `kind: revision`,
  title «Повторе́ние», title.it "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter (f or m) per
  item. In a dialogue each letter matches its speaker's gender in every
  past, short adjective and noun for people, as writer.md says. A text with
  one narrator repeats one letter, matching the narrator's own past forms
  (я пошёл: m); a third-person text takes one letter of your choice.
- `dialogue:` the text, one item per numbered sentence or dialogue line,
  of the kind, size and ending the plan gives: within the curve, so that
  `python3 -I work/tools/lengthen_check.py work/ru/it/perfectionnement
  work/ru/it/perfectionnement N N` prints ok (it counts the Russian words;
  the plan's block gives the aim). Reach it with natural sentences, never
  with padding. Each item has `it:`, a free, natural Italian translation;
  for an idiom, the Italian meaning first, then the literal sense in
  brackets: «Piove (va la pioggia).» A Russian quotation inside the
  Italian takes plain "...".
- No `pron.it:` lines, no `sounds.it:`, no `culture.it:`: culture lives in
  the text and the notes.
- `notes.it:` 10–14 notes, in the order of the text (word lessons 15–25,
  almost all idioms). Each note starts from the words of the text, exactly
  as the text has them, in «», with the sentence number: «речь идёт о»
  (frase 4): ... Then the meaning, the literal sense of an idiom in "...",
  one to three short examples in «» with their Italian, a family of related
  words or senses when useful, a contrast with Italian when it teaches
  something, "ricorda" back references. A word lesson's last note is the
  expression list, one line each: «идти́ навстре́чу» (frase 9, nota 12),
  with the right sentence and note numbers.
- `ex1:` five NEW sentences of 5–20 words to translate (never copies of
  text lines), each with `it:`. From lesson 50 the learner rebuilds them
  from the Italian, so the Italian must point to one natural Russian
  sentence.
- `ex2:` five sentences with one to three [blanks] of one or two words
  each, stressed inside the brackets too, with `it:` the plain Italian
  sentence (never a hint or a riddle). Each blank has only one right
  answer given the Italian: settle the gender of a past (lui / lei), the
  aspect (finirò / finirei / finivo), ты or вы (tu / lei). Never blank a
  word the Italian cannot tell from a near-synonym: потому́ что / так как,
  но / а / одна́ко, е́сли / когда́, хотя́ / несмотря́ на то что, мо́жно /
  разреши́те, сейча́с / тепе́рь, о́чень / весьма́.
- Revision lessons (7, 14 ... 70): `kind: revision`, no `dialogue:` and no
  voices line; `notes.it:` a few lines of encouragement, then the plan's
  numbered sections with tables (`| ... |` rows as in
  work/nl/it/perfectionnement/007.txt) and examples taken from the week's
  texts, each cited with its lesson and stressed; forms no text holds go
  in a "Completamento" line, never in an example column. `ex1:` and `ex2:`
  hold the practice (five + five): plain natural sentences, not puzzles
  that cram two points together.
- `aside.it:` only where the plan says (lessons 35 and 49).
- Every note starts on its own line ("1. ..."). Free text is never
  hard-wrapped: each note, each line of the revision introduction and the
  aside are one line each; only table rows and the expression list take one
  line per row.

## Rules

- Everything original. Never open the reference course books (kept outside
  the repository) or any PDF. Real places, people and history: only
  well-established facts; when unsure, leave it out. Never invent an
  anecdote, a saying or a quotation about a real person or place. Legends,
  superstitions and folklore are told as such ("secondo la credenza
  popolare", «по пове́рью»). Quote only titles or a few words of
  public-domain works (Pushkin, Chekhov). Describe a real artwork only as
  it is.
- Facts in the plan were checked: keep them. If you change or drop one, say
  so in the report with the reason; never replace a true fact with a guess,
  and never add a date, number or name you are not sure of. Things that may
  change (a museum's name, a record) are written so they stay true.
- Standard Russian as people in Moscow say and write it today, correct
  spelling and punctuation (commas before что, кото́рый, когда́, a gerund
  or participle phrase after its noun, the parenthetical words; the dash
  between two nouns and in direct speech: «...», — говори́т она́). Natural
  Russian, nothing a Russian speaker would find odd. The written register
  only where the plan asks for it (letters, notices, news, the figure
  lessons); spoken forms (щас, мол, небо́сь) only where the plan names
  them, and each is named as spoken in a note.
- Address: вы to strangers, customers, older people, officials, a boss; ты
  among friends, family, children, colleagues of the same age. The Italian
  matches (lei / tu), one form per speaker through the lesson; вы to two
  or more people is voi. The author speaks to the learner with ты (as in
  Fondamenti 99) and the Italian with tu.
- Italian: natural, tu to the learner ("ricorda", "nota", "fai
  attenzione"), never lei or voi to the learner. No English words in
  Italian text. Italian prose stays Italian: quote a Russian word as an
  example, never use it as an Italian word. Italian grammar: the
  congiuntivo where Italian wants it (penso che sia, sebbene fosse, prima
  che arrivi); se + congiuntivo imperfetto + condizionale, never "se
  avrei". Gender in Italian follows the Italian word, never the Russian one.
- In Italian text the earlier course is "Fondamenti", never "Foundation";
  this course is "questo corso".
- Back references: "(Fondamenti, lezione N)" or "(Fondamenti, lezione N:
  «word»)" where N is the Foundation lesson whose DIALOGUE first has that
  very form or phrase. Find it with
  `python3 -I work/tools/first_seen.py work/ru/it/foundation 'regex'`
  (stress marks are ignored; it also matches inside longer words, so read
  the line it prints; a word only in notes or culture does not count). For
  a grammar point, N is the lesson whose note explains it: the Foundation
  plan's grammar path table names it; open the lesson and check the note
  says it.
- "(lezione N)" alone means this course; use it for earlier lessons of this
  course (check with first_seen.py on work/ru/it/perfectionnement) and,
  sparingly, for later ones the plan names. A bracket names one course
  only. Every "frase N", "nota N" and "lezione N, nota M" must point at the
  right sentence or note: open it and count. Never put a reference next to
  a word that note does not contain; if no earlier note says it, give no
  reference.
- Dialogues must hold together line by line: each line answers the one
  before it, nobody asks what they have just said or been told, nobody
  repeats a question already answered, and a speaker knows what their role
  knows. Write the voices line first and count: with two voices
  alternating, an odd count ends with whoever opened. Read the dialogue
  aloud as two people before you write the notes.
- A story keeps its own facts straight from line to line (tenses
  consistent: a story in the past stays in the past; the same person does
  the same thing; places and times stay put; times, amounts and clocks add
  up). The twist must follow from the text, stay in the last line or two,
  and never be given away earlier; the note must explain the joke the text
  really tells.
- No recurring characters: a name used in an earlier lesson of either
  course is another person; never write "lo conosci già" about a character.
  Never reuse a Foundation dialogue line or its punchline.
- Idioms and proverbs in their real shape and real sense: explain the sense
  first (как воды́ в рот набра́л = tacere ostinatamente), then the literal
  image. Use an idiom only where the scene fits its sense; if you are not
  sure a phrase is said that way, write a plainer sentence. An Italian
  counterpart only when it really exists and means the same.
- Grammar claims must be exact; do not overstate a rule ("sempre", "mai")
  when usage varies: say what is usual and what is also heard. Keep the
  truths Foundation taught (writer.md, "Rules"). Name the true class of
  every form a note quotes (participle, gerund, short adjective, adverb);
  check the case of every form you name.
- Stress: the dictionary's, checked word by word (writer.md "Stress and
  script" and the stress slips its weekly rules list). When you are not
  sure of a form's stress, use another word. A note discusses stress only
  where it decides the meaning or moves in a way to learn (сто́ит / стои́т,
  до́ма / дома́, за́ руку). Never figure a sound by hand; if a sound is the
  point, copy its figure from a Foundation pron line.
- A note explains only what is in its own sentence. It never claims
  something about another text without rereading it. Any count a note
  states (seven idioms, three verbs) is true: count it.
- Notes never mention the plan, the brief or "il gag del piano", and make no
  remarks about writing the lesson: the learner never sees the plan. Write
  "la battuta", "il finale".
- Exercise sentences are small scenes, logical on their own, made of words
  the learner has met (Foundation and this course so far, plus the lesson's
  own); they restate the lesson's facts exactly and never contradict the
  text.
- Every reference to "ieri", "la settimana prossima" or another lesson
  fits the course order: lesson N is read after lesson N − 1.
- From lesson 50 the course is C1 and the active wave runs: do not describe
  how the app shows it beyond what lesson 49's aside says.
- Never put an Italian word in a Russian line, not even in quotes: explain
  in Russian inside the text, and put the Italian only in `it:` lines and
  notes. Never leave a note to yourself in a lesson file.

## Commands you may run

Besides reading files and grep, only these:

- `target/release/marea --check work/ru/it/perfectionnement/NNN.txt`
- `python3 -I work/tools/lengthen_check.py work/ru/it/perfectionnement work/ru/it/perfectionnement N N`
- `python3 -I work/tools/extra_checks.py work/ru/it/perfectionnement/*.txt`
- `python3 -I work/tools/first_seen.py work/ru/it/foundation 'word'` (and
  the same on work/ru/it/perfectionnement)
- `grep -nP '[а-яёА-ЯЁ]\x{301}?[a-zA-Z]|[a-zA-Z][а-яёА-ЯЁ]' FILE` (Latin
  letters inside Russian words: must print nothing)
- the stress check, which lists Russian words of two or more vowels with
  no mark, words with two marks or with ё and a mark, and one-vowel words
  with a mark:

      python3 -I -c "import re,sys;[print(f'{p}:{i}: {w}') for p in sys.argv[1:] for i,l in enumerate(open(p,encoding='utf-8'),1) for w in re.findall(r'[А-Яа-яЁё\u0301]+',l) if (len(re.findall('[аеиоуыэюяё]',w.lower()))>1 and '\u0301' not in w and 'ё' not in w.lower()) or w.count('\u0301')>1 or ('ё' in w.lower() and '\u0301' in w) or (len(re.findall('[аеиоуыэюяё]',w.lower()))==1 and '\u0301' in w)]" FILE

  The only hits allowed: a preposition or не that takes the stress (на́
  пол, за́ руку, не́ было) and the word after it, the unstressed half of a
  hyphenated word (кто́-нибудь, я́-то, всё-таки), prepositions written
  with a hyphen (из-за), and a quoted ending or suffix («-у́», «-нибудь»).

No git, no cargo, nothing outside your own lesson files.

## Checks before you finish

- `marea --check` prints "ok, 1 lessons" for each file; lengthen_check
  prints ok for each ordinary lesson.
- `extra_checks.py` on all the course's files reports no repeated title
  (the revision lessons' «Повторе́ние» excepted) and no dialogue line
  repeated in another lesson.
- The stress check and the Latin-letter grep: nothing but the allowed hits.
- Every "(Fondamenti, lezione N)" verified with first_seen.py; every
  "(lezione N, nota M)", "frase N" and "nota N" opened and counted.
- Reread every lesson once against this brief: the plan's block kept
  (facts, idioms, Language step in text lines, ending); the dialogue
  coherent line by line and the voices letters right; the joke works and
  the notes explain it correctly; natural Russian with the right stress;
  natural Italian; one answer per blank; no doubtful fact; every count
  true; notes not hard-wrapped; no English and no Cyrillic outside «» in
  Italian text (revision tables excepted).

Report briefly: per lesson items, words, notes; checker output; facts and
stresses you were unsure of and what you did with them; any choice the plan
did not settle; anything in the plan you think is wrong (quote it, do not
change it).

## For the reviewer

Follow work/ru/it/REVIEW.md, with these changes for this course:
- The files are work/ru/it/perfectionnement/NNN.txt; the plan is
  work/ru/it/perfectionnement.md; the standard is this brief, writer.md's
  shared rules, and the model 001.txt.
- There are no pron.it lines and no sounds: skip REVIEW.md step 3 and the
  sounds point; never run figure_ru.py --write. Skip progression.py:
  instead check that exercise words are met in Foundation or in this
  course (first_seen.py on both directories) or explained in the lesson.
- Length: `python3 -I work/tools/lengthen_check.py
  work/ru/it/perfectionnement work/ru/it/perfectionnement <first> <last>`.
- Check also: the plan's facts, idioms and Language forms are in text
  lines; each idiom is real and used in its real sense; the expression
  list matches its sentences and notes; the revision tables cite lines that
  exist; the stress check and the Latin-letter grep give only allowed hits.
- Append your rules to this file (work/ru/it/perf-writer.md), not to
  writer.md, as a section "## Rules added after week <week>" at its end.

Rules added after a week go below this line.

## Rules added after week 1

- Make every scene's facts and times add up, and keep the last line a real surprise: lesson 5 had Natasha walk away from the entrance while her husband waited at that entrance (she must come out and meet the car), and "two hours, then one more hour" did not reach midnight from seven o'clock. Write the clock first (7, +5 hours = midnight; he waits two hours before she leaves), then the lines.
- Check the logic of each reply before the notes: lesson 3 had «Тогда́ тем бо́лее не сверли́те» after "I am hurrying to finish", «Како́й ремо́нт?» after "I will finish the renovation", and the same question asked twice («Ну а что тако́е?» then «А вам како́е де́ло»). One question, one answer, and a reproach that follows from the line before.
- Grammar and stress slips: «Каза́нь» is feminine («сама́», not «сам»); «ве́чера» is the genitive, the plural is «вечера́»; «два сви́тера» (singular stress, not «свитера́»); «оде́ть / надеть»: «оде́ла», «наде́ла» in the feminine; «в дверя́х» (not «двера́х»); «по» takes the dative («по ней», «по у́лице»), never the prepositional; «учи́ть» is also "imparare a memoria", not only "insegnare". Name the real case of every form a note quotes.
- Back references: cite the lesson that really teaches the point (comparatives are Fondamenti 59, not 57; «неё» is 30; «дома́» has no note in 43, so give no number). In `it:` lines and Italian free text never put «» around an Italian word or a quotation, and never leave an English word ("blanks", "Practice"): write "spazi da riempire", "Pratica".
- The plan's Language forms must stand in text lines, not only in notes (lesson 4: «каза́нец / казаня́нка / каза́нцы» needed «Каза́нцы» in a line); a speaker's «ты» or «вы» fits the relation (a guest and his friend: «Тебе́ не жа́рко?»), and every line's voice letter matches who speaks it. Exercises use words met in a dialogue or the lesson's notes: no «кран», «течёт», «заво́д», «по́чта» out of nowhere, and ex2 never blanks a word where two verbs fit the Italian equally.

## Rules added after week 2

- Every form the plan's Language line names stands in a text line, not only in a note or table: lesson 8 lacked «о́бе / обе́их» and «вдвоём / втроём», lesson 11 lacked «туля́к / туля́чка / туляки́», «москви́ч», «петербу́ржец», the «-ск-» adjectives and a «-щик» noun, lesson 12 lacked «его́» against «свой». Tick the Language line off against the dialogue before writing the notes.
- A scene's facts must agree line by line and with the twist: in lesson 12 the brother "put the charger back" and two lines later "took yours" (use «брал» twice), in lesson 13 the plumber's missing day was told in line 15 and again in the last line, in lesson 10 the neighbours left for the city on Friday (they go to the dacha), in lesson 8 the line «три раза» told the number before the twist. Keep one tense for the story (past for one weekend, present for habit) and say what the last line reveals only in the last line.
- Stress slips of this week: «пове́сить / пове́шу» (not повеси́ть), «бага́жник», «кори́чневый», «Леско́в», «ука́з», «сла́виться / сла́вились», «хо́лмик», «ма́стер / ма́стера», «носки́», «прихо́дят», «в шкафу́», «на стене́» (the accusative is «сте́ну»). When the stress of a plain noun is doubtful, check the plural and the locative too.
- Italian text and `it:` lines contain no transliterated Russian: not «Sejčas», «pryanik», «sotki», «Levša» (write "adesso", "pan di spezie", "seicento metri quadrati", "Il mancino"); a place or person has its Italian name («Jasnaja Poljana», «Lev Tolstoj» are the usual spellings). A "(lezione N)" or "(Fondamenti, lezione N)" bracket names one course only, so write "vedi Fondamenti, lezione 33" after a "(nota 14)".
- ex2 has one right answer: «приходи́л» against «пришёл» in "è venuto un amico" and «ждал» against «подожда́л» fit the same Italian, so choose blanks the Italian settles («че́рез», «на», «за», «о́бе», «закры́ла» with a name); a present «нас тро́е» does not translate "eravamo" (use «нас бы́ло тро́е»); ex1 words must be met (no «роман», «концерт», «зевает» out of nowhere).

## Rules added after week 3

- Stress slips of this week: «вися́т» (not «виса́т»: виси́т, вися́т), «спро́сите» (future) against «спроси́те» (imperative), «скаме́йках»: look up each new verb's present-tense and plural stress, not only the infinitive's. A pronoun that could point at two nouns («его́» after «стекло́» and «портре́т») is replaced by the noun.
- Every "because / so / and therefore" must follow: «смотрю́ вперёд, потому́ что пассажи́ры фотографи́руют», «хра́мы бе́лые, поэ́тому го́род ти́хий», «по слова́м враче́й» for a weather forecast are non sequiturs. The source of a news item fits what it says (doctors speak about health, the forecast about weather), and a word like «в э́том го́роде» needs a city named before it.
- Scenes must not contradict themselves or the notes: the captain «never sailed on such a ship» and then takes a ticket for her holiday, the goal came when everyone was going home and «nobody leaves», snow on Saturday in a heatwave week, a game postponed «for bad weather» to a snowy day. Write the facts as a list first and check the last line against it. Never state a superlative about a real place you cannot verify («Суздаль ста́рше всех»: Rostov is older): use «пожа́луй» or drop it.
- Idioms keep their real sense: «на го́лову вы́ше» is "much better than" (never "too difficult"), «с больно́й головы́ на здоро́вую» is shifting blame or burden to another, «моро́чить го́лову» is to confuse with talk. If the scene needs another meaning, choose a plainer sentence. Language forms must be in text lines in the form the plan names (nominative plural «века́», «берега́»; «прожи́ть всю жизнь», a distance with «про-»): the case of a quoted form in a note must be the case in the text («На берега́х» is not the nominative).
- Notes and tables cite what exists: every «(lezione N)» opened (no «о́коло часа́» in lesson 13; «мне нра́вится» is not in Foundation 18), no transliteration in Italian text («medovukha»: write "una bevanda di miele"), notes in the order of the sentences, and a revision table quotes the text line as it now stands (open the lesson, copy the words). Exercise words must be met: «хозя́йка», «отда́л», «заво́д», «труди́ть» were not.

## Rules added after week 4

- Stress slips of this week: «зара́нее» (not заране́е), «разрешено́» (short neuter, like запрещено́), «занима́ет», «бока́лами», «садя́тся», «ухо́дит», «спря́тались» (feminine спря́талась): look up the present, the short forms and the plural of every verb and participle, not only the infinitive. Case slips: «во двор» (where to) against «во дворе́» (where); a quoted linking vowel is «-о-» only where it is: «пешехо́д» has «-е-», «Владивосто́к» has «-и-».
- Use an idiom in the setting where it is said: «взять в долг» is for money (not a pen), «брать нача́ло» for a river, a custom or an idea (not a moral maxim in a director's mouth). A line that is only there to carry an idiom («Все больши́е дела́ беру́т нача́ло в ма́леньких») is a non sequitur: build the scene first.
- Facts and the twist must agree: lesson 25 had Kolya "arrive before everyone" and later "arrive late"; lesson 27 had a tree 2.5 m taller than the speaker and a cake "nobody wants to eat first or second"; lesson 26's notice banned the courtyard while the next line said parking was banned "at the entrance"; lesson 22's P.S. said the ice "is already there" before winter. Lesson 26's narrator line before the last answer named the management company and gave the twist away: keep the last line's author unnamed until the last line. In a first-person story keep one voice letter and put the neighbour's words inside «...» with «— сказа́ла она́»; a letter or essay takes one letter.
- Notes say exactly what the lesson shows: whose joke it is («нае́лся» is the hunter, not the neighbour), the real Foundation lesson (dates: lezioni 58 and 67, years 75; not «75» for «на да́че»: 31; «потому́ что»: 6), "(lezione N, frase M)" opened and counted («За э́ти два́дцать лет» is 17, frase 11; «не разбе́йте стекло́» is 16, frase 12). The stress of «отку́да» and «отту́да» is the same (on «у»).
- Exercises are 5–20 words and use met words only (no «вдруг», «ни́же», «гора́здо», «гро́мко», «дописа́ть»); Italian `it:` lines are grammatical ("mi sono passeggiata" is not Italian) and ambiguous ones are rewritten ("più basso di due metri" can mean two metres shorter).

## Rules added after week 5

- A story keeps one tense: lessons 29, 30 and 33 mixed present and past («подхо́дит ... чихну́л ... верну́лся»). Write the whole story in the past (habit and general truth may stay present), and check every verb of a line against the one before.
- A scene that breaks its own logic is rewritten, not annotated: lesson 30 had the grandson work badly, then stand idle, then hold a hammer with no cause; lesson 33 had «ту́т тепло» and «до́ма о́чень хо́лодно» in one reply; lesson 34 let the hero read the note two lines before the last line gave its text and mentioned a spare key that explained everything. Write the order of events first, hide the answer until the last line, and make each reply follow the line before it.
- Facts of a portrait are checked name by name: Svetlogorsk (not «Све́тлый», an industrial town) is the second resort of the coast; lindens do not bloom after the snow melts; claims about markets and factories are dropped when unsure; a count of years («во́семьдесят лет») becomes false, so write «бо́льше семи́десяти лет».
- Stress and form slips of this week: «концо́м», «сквозняке́», «оборо́т / два оборо́та», «веду́т», «беру́т», «при́нято» (neuter, not «принято́»), «полны́», «две руки́» (genitive singular after две; the plural is «ру́ки»), «уго́дно», «кри́во» (adverb), «замо́к» (lock) against «за́мок». «Гвозди́» is «гво́зди»; avoid a plural you cannot check.
- Gerunds and conjunctions: «до того́ как» takes a finite verb, «пре́жде чем» / «пе́ред тем как» the infinitive with the same subject (never «до того́ как прийти́»); «войдя́ в ку́хню», not «на ку́хню»; «в ко́мнатах», not «кома́тах». ex2 never blanks a word two synonyms fit («пре́жде чем / перед тем как», «руко́й пода́ть / ря́дом»): blank «по́сле того́ как», «все ру́ки», «чихну́л» instead; no word in ex1 or ex2 that no text or note has met («я́ркий», «заду́мался», «поу́жинал»).

## Rules added after week 6

- Check each scene's logic and cast before writing the notes: lesson 36 had a woman with no parcel who "had the price named", a stopped clock "right for the first time" (a stopped clock is right twice a day: make it show the very hour the window closes), lesson 38 had "mamma" meaning two people and a wife asking why he travels, lesson 40 had a silence "for a week" that the last line (a lost voice since last night) could not explain, and a neighbour knocking because it was quiet, lesson 41 a man of 45 married for 33 years. Name every person once with their relation, keep one ordering of events, and do the arithmetic of ages and times.
- Every fact in a portrait or life must agree with itself and with the plan: lesson 39 said the polar night ends in mid-January and then the sun returned "at the end of January"; a note must not claim a place ("Здесь живут саамы" for the city) or a habit ("in Italia lo mettono in scena spesso") nobody checked. The Italian line must say what the Russian line says (a "Klin" or "oltre il Circolo Polare" only in the Italian is an error): put the fact in the Russian text.
- Stress and form slips of this week: «рыбаки́ / рыбако́в» (not рыба́ки), «треску́» (accusative of треска́), «зимо́й», «на стене́» (locative) against «на сте́ну», «како́й-нибудь / что́-нибудь» (the hyphenated half is unmarked), «люде́й», «иду́т / идёт» (ё, not е with a mark), «коро́ткие» as a plural predicate, «каку́ю» (not «како́ю»), «присмотре́ть за» (not «посмотре́ть за»), «на + accusative» after «произвести́ впечатле́ние». A note names the real case of «не стоит благодарности», the real preposition frame of «стоять над душой у», and never calls a single «вы» "plural".
- Every Russian word, ending or letter in a note goes inside «»: «учи́ться + dativo», «(стои́т)», «увлека́ться "essere appassionato di"» had bare Cyrillic. Wrap each word, also inside brackets. Back references name the lesson that really has the word in a dialogue («станови́ться» is not in Fondamenti 47, only «стать»; a table citation like "(lezione 39, esercizio 2)" is not a line).
- ex2 blanks are one or two words, with a single right answer for the Italian, and the sentences are new, not the text's or the earlier lesson's (037 ex2 and 042 ex2 were the same five sentences). ex1 does not reuse a note's example: a lesson that teaches "стоять горой за" gives the note one example and the exercise another.

## Rules added after week 7

- Years in text lines are words, and only the last element is an ordinal: «в ты́сяча две́сти два́дцать пе́рвом году́» (never «двухсо́т»), «в ты́сяча восемьсо́т шестидеся́том году́»; no digits in Russian lines. Stress and form slips of this week: «из кирпича́» (genitive end-stressed), «сажа́л» (not «сади́л»), «всё-та́ки», «оберну́лась», «зубно́й врач», «ги́д»; a plural you cannot check («те́сты / тесты́») is replaced by another word. Never say «официальное название длинное» of two words: check that a sentence is true before writing its note.
- Write the order of events and the clock before the lines: lesson 44 had Andrej put the box away and take it out with no line between, bridges raised at nine in the evening while the walk was only starting (they meet at nine, eat, walk, and the bridges go up past one in the morning: «шёл второ́й час но́чи»), and the street lamps lighting "when the bridge rises". Lesson 45 had a man who promised to say only kind things start a quarrel with no cause, praise the supper in the middle of his silent evening, and write «ве́чер удала́сь».
- A twist must not contradict the setup: lesson 47 said the hero "answers to any name, even «эй, ты!»" and then did not stand up for «Алекса́ндр Серге́евич» (setup: he hears the full name so rarely that it sounds like someone else's); a digression («Нет, Са́шенька, э́то не доми́шко...» and «зато́ у сосе́да пять котя́т») that follows from nothing is rewritten as a scene with its own speaker. Every form the plan's Language line lists (here «медвежо́нок») stands in a text line.
- In a proverb lesson keep the proverb's real form and give each answer a cause: «Без труда́ не вы́тащишь и ры́бку из пруда́» (the plan's «вы́ловишь» is not the saying); the grandson names the misfortune before «Не́ было бы сча́стья» uses it; «Цыпля́т по о́сени счита́ют» answers a boast, not «Сде́лай всё снова». Dialogue lines are plain speech: no «— ... — отве́тил он», no dashes, as in lesson 38; narration lines of a story take voice m, a quoted line the speaker's letter.
- Biographies: a «снача́ла» that reverses the order («Чайка» failed in Petersburg before Moscow), a «его́ отпра́вили» for «он пое́хал», a claim about today's repertoire, and a «Sasha» / «Saša» mix in the Italian are errors; keep dates in the order they happened and write one Italian spelling per name. Exercises: 5–20 words (not «Он [сдержа́л] сло́во»), never a note's example or a text line (lesson 43 ex1 and lesson 44 ex1 and ex2 repeated them), blanks where one form fits the Italian (not «едва́ не» against «чуть не»), and a «(Fondamenti, lezione N)» only after first_seen.py shows the form there (not «осно́ванный» in 85).

## Rules added after week 8

- A story or interview must make sense for the people in it: lesson 54 had a Russian interviewer say «я думал, что бокал...» as if he were the Italian, and lesson 53 had the neighbours criticise the customer «за глаза» in a shop where nobody had met him. Decide who knows what, then write the lines; the interviewer asks, the expert explains the Italians' mistakes. Every anecdote must really show the false friend it carries (an Italian saying «аккуратность» is not misread as punctuality by Russians).
- Facts of a portrait or a scientist are checked line by line and an unverifiable claim is cut: lesson 50 said there are more bears than cars on Kamchatka (false), lesson 51 gave Mendeleev an invented opinion («По его мнению, химик должен...»), a 1955 year for the naming of mendelevium, and a «связь между номером и свойствами» (he ordered by atomic weight). Keep only what the plan names; never invent a quotation or opinion of a real person.
- A twist word is not repeated before the last line, and every «because / then» must follow: in lesson 53 the plain price worry came before the price gag and two lines contradicted (a rare model «в глаза не видел», then «давно положил глаз»; «ещё не видел себя» after the salesman's praise). In lesson 52 «вро́де бы за́втра» contradicted «за час почи́нят».
- Language forms in the plan must stand as the plan names them: «осуществле́ние» was missing from lesson 55, «ни в одном глазу» from 53, «бы́ли предска́заны» from 51. An idiom needs a grammatical sentence of its own («В одном глазу попала соринка» is not Russian: «Ему в глаз попала соринка»). Tick the plan's list off against the text lines before the notes.
- Stress and form slips of this week: «канцеляри́т» (stress on «и», also in the title and in «канцеляри́том»), «сам» takes no mark, «пока́жет», «докуме́нт» (every word marked), «стучи́т / чи́нит / почи́нят». Never put an Italian word inside a Russian line («италья́нское «аккура́тный»»): describe it in Russian. ex1 sentences have at least five words and use only met words (no «дя́дя», «уче́бник»); a past in ex2 must not fit two verbs («пришла́ / верну́лась»).

## Rules added after week 9

- Write the facts and the clock of a scene before the lines, then check each reply against them: lesson 57 had the son promise to phone and the mother phone him, and a first-time rule answered by «Ты уже́ де́сять раз э́то сказа́ла»; lesson 61 had «весь ве́чер у Ди́мы» against «обеща́л быть до́ма к семи́», «почти́ на ме́сте» with five stops to go, and «Сказа́л же» about something never said; lesson 62 had «хотя́ он и съел три по́рции» as the reason against being content; lesson 59 had «лить во́ду» answering a plain remark. A "although / even if" must really contrast, and a joke idiom needs the situation it is said in.
- Idioms and their grammar as people use them: «лить во́ду» is long empty talk, «как с гу́ся вода́» takes no verb of its own («де́йствует как...» is wrong), «деся́тая вода́ на киселе́» is said with «приходи́ться» + dative («приходи́лся ему́ деся́той водо́й»), «де́нег куры́ не клюю́т» means "a great deal of money" (the revision table said "no money"), «попада́ть в но́ты» is "hit the notes". Never quote a folk explanation of an idiom you cannot verify; and an Italian counterpart goes in "..." without «».
- Stress and form slips of this week: «ма́монт / ма́монтов», «яку́тский», «мехово́й», «громкоговори́тель», «родня́ / родни́», «ци́фры», «ника́к», «удался́» (удала́сь), «спорь» (one vowel, no mark), «десяти́» (genitive), «ро́дственник», «вокза́л»; a quoted lesson-reference must show «пала́та» as it stands in the old lesson only after checking it. Look up genitive and plural stress of every noun, not only the nominative.
- A revision table quotes lines that exist, as they stand now: lesson 63 cited «Спс. Пжл, хлеб не забу́дь» (frase 20), «Норм всё» (frase 19), «Ты уже́ до́ма?» (frase 22) and «Домо́й. Ну, почти́», none of them in lesson 61, and said «ско́лько бы ни» is not in the week's texts when 57 frase 11 has it. Open the lesson and copy the words and the frase number; the Completamento line holds only what no text has.
- Length and exercises: lessons 59, 61 and 62 came 20–40 words short (check lengthen_check before the notes, and add story, not padding); ex1 and ex2 never repeat a text line («Ключ у тебя́?», «Кто бы ни пришёл»), a note's example or an idiom sentence of the same lesson; words like «футбо́л», «се́вер», «ле́кция», «шу́ба» were unmet, so write with words the learner has.

## Rules added after week 10

- Write the order of events and who knows what before the lines, and keep the twist hidden: lesson 65 had the father buy the robot himself and still be frightened by it, a line spoken in a corridor by someone who was not there, and a description («круглое тихое устройство подъехало к розетке») that named the answer before the last line; lesson 66 mixed present and past in one story and put the start of the race after kilometre 20; lesson 67 listed Ruslan after Onegin with «потом» and had its four wishes spoken by unrelated people. A portrait that ends in a gag needs a new scene with its own two people, and each wish or conditional comes from the person who wants it.
- Check every «потому что / следовательно / однако» and the plan's idioms in their real shape: lesson 68 had «Да, но это не всё. Следовательно», «однако» with nothing to contrast, «оплата будет дорогой» (feminine: «дорогая»), «детям» written «детим»; lesson 66 used «дать фору» (not in the plan), «гнаться» with a doubtful past stress (replace the word) and «дало́» (the past is дал, дала́, да́ло, да́ли); lesson 69 said «дошёл до семидесятого урока» in lesson 69, «не брось» for «не бросай», «носители языка», not «говорящие». The negative imperative takes the imperfective.
- Facts and claims: «в любой час» is false for the metro (it closes at night); «обогнать» comes from «гнать», not «бежать»; «следить за» takes the instrumental; a note never explains a form («кольцами») that is not in its own sentence; years are cited to lesson 43 frase 6, «однако» first stands in lesson 43 (never "Fondamenti"), «в метро́» in Fondamenti 4, «вместе с» in lesson 5. «Ни пуха ни пера» is "né piume né penne", not "nessuna piuma e nessun pelo"; the Italian name of the next course is Padronanza.
- Exercises: one-vowel words carry no stress mark («старт», «внук»); ex1 sentences have five words or more (not «Такси дорогое, зато быстро»); ex2 never copies a text line (064 and 068 did) or a note example, and «вот бы» against «хоть бы» needs different Italian ("magari" / "se almeno"); a table row quotes the line as it stands after the review (run a check of every «...» (lezione N, frase M) against the file).
