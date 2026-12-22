# Russian for Italian speakers, Mastery: what every week must follow

Read first, in this order:
1. work/ru/it/writer.md, the Foundation brief, whole: its sections "Stress
   and script" and "Rules" and every "Rules added after week N" apply here
   too (stress marks on every Russian word of two or more syllables, ё
   always written and never marked, Cyrillic only in Russian lines, every
   Russian word of Italian free text inside «», no «» in `it:` lines, no
   English, ты / вы matched by tu / lei, the voices letters, facts checked,
   one speaker per line, the twist kept for the last line).
2. work/ru/it/perf-writer.md, the Perfezionamento brief, whole: its
   sections "The lesson" and "Rules" and every "Rules added after week N"
   apply here too (the note format «...» (frase N):, Moscow Russian and its
   punctuation, years in words, back references checked with first_seen.py,
   one answer per blank, scenes that add up, idioms in their real shape and
   sense, the stress slips its weeks list). Where this brief says otherwise,
   this brief wins.
3. work/BRIEF.md: the sections "The learner", "Mastery" and "Checks" (read
   Russian where it says English, mastery where it says foundation).
4. METHOD.md section 3; content/FORMAT.md (`tasks:`, `task.it:`,
   `rubric.it:`, `refs:`, `kind: revision`, and the section "Russian").
5. The plan: work/ru/it/mastery.md (its opening sections and thread table,
   then your lessons' blocks).
6. The models: work/ru/it/mastery/001.txt (an essay) and 002.txt (two texts,
   a chat and a letter): their layout, note style, exercises, tasks and
   rubrics. For a Mastery revision lesson's layout (revision text with
   `refs:`, sections with tables, one task, no exercises) look at
   work/nl/it/mastery/007.txt; copy its layout only, never its content.
7. The approved lessons of this course: work/ru/it/mastery/ from 001.txt
   to the last one written; read all lessons of the previous week.
8. Foundation and Perfezionamento are known to the learner:
   work/ru/it/foundation/*.txt and work/ru/it/perfectionnement/*.txt (merged
   later in content/ru/), with their plans work/ru/it/foundation.md (the
   grammar path table) and work/ru/it/perfectionnement.md (the thread
   table), which name the lesson that explains each point. Never teach again
   what they taught: point back to it and go further.

What does not apply in this course: pron.it lines, figure_ru.py --write,
sounds, culture sections, progression.py, Foundation's line counts,
Perfezionamento's word-lesson expression list and its length curve.

Files: work/ru/it/mastery/NNN.txt, one lesson each, a new file you create,
starting:

    course: ru
    stage: mastery
    bases: it

    == N C1      (C2 from lesson 26)
    kind: revision    (only on revision lessons)
    numeral: ...
    title: ...
    title.it: ...

## What Mastery adds

- `numeral:` the Russian ordinal + уро́к, stressed, exactly as Foundation's
  lesson of the same number writes it (Пе́рвый уро́к ... Со́тый уро́к): copy
  it from work/ru/it/foundation/NNN.txt. No `numeral.pron.it:`.
- `title:` the plan's Russian title (or better), stressed; `title.it:` its
  Italian. Revision lessons: «Повторе́ние», "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per item,
  matching the speaker's gender in every past, short adjective and noun for
  people (writer.md). An essay, letter or column takes the author's letter
  throughout (her own pasts decide it); a chat or a dialogue changes letter
  with the speaker.
- `dialogue:` the text, one item per numbered sentence, of the kind, size
  and ending the plan's block gives, within the Mastery curve: `python3 -I
  work/tools/lengthen_check.py work/ru/it/mastery work/ru/it/mastery N N`
  prints ok (it counts the Russian words: about 340 in lesson 1, 400 by 14,
  450 from 26; at most 40 items). Reach it with real content (an argument,
  a scene, a detail), never with padding. Each item has `it:`, a free,
  natural Italian translation that renders tone and register, not only
  sense; for an idiom, the Italian meaning first, then the literal sense in
  brackets only where it teaches something.
- `notes.it:` 12–16 notes (the block gives the number), in the order of the
  text, in the format of perf-writer.md: «words of the text» (frase N): ...
  They cover the block's Language step in depth and what Mastery is about:
  register and its shifts, what is meant but not said, irony, cultural and
  historical references, idioms and collocations, the precise word against
  its near-synonyms (with examples), rhetoric, word order and emphasis;
  contrasts with Italian. A note is at most about 120 words; a note that
  needs more is two notes. The last note says what the ending does, briefly,
  and never retells the text.
- `ex1:` five NEW demanding sentences or short passages (8–35 words) to
  translate, where the nuance matters (register, aspect, a particle, an
  idiom, word order), each with `it:`. From lesson 50 the learner rebuilds
  them from the Italian, so the Italian must point to one natural Russian
  text.
- `ex2:` five NEW sentences, each with one or two [blanks] of one or two
  words, stressed inside the brackets too: collocations, idioms, connectors,
  particles, prefixes, the lesson's forms. `it:` the plain Italian sentence,
  never a hint or a riddle. Each blank has one right answer given the
  Italian (perf-writer.md's list of near-synonyms never blanked applies;
  add: одна́ко / тем не ме́нее, сле́довательно / зна́чит, по-ви́димому /
  ка́жется, заяви́ть / сообщи́ть unless the Italian settles it).
- Exercise words: those of the lesson's text and notes and those met in
  Foundation, Perfezionamento and this course so far (first_seen.py on the
  three folders). A word met nowhere is replaced.
- `tasks:` the block's one or two tasks. Each item:
  - the item's text: the model answer in Russian, stressed like every other
    Russian line, of the length and register the task asks, good natural
    Russian that does what the task says and meets its own rubric (if the
    rubric asks for вы, the model has вы); never a copy of the text;
  - `task.it:` the instruction in Italian (tu to the learner), with the
    length ("in circa 80 parole") and what to include; Russian words in «»;
  - `rubric.it:` four or five self-check points separated by `;` (meaning;
    register; structure; idiom; effect, adapted to the task, from the
    block's rubric idea), each a short Italian sentence with no `;` inside.
  The model needs no `it:`.
- Revision lessons (7, 14 ... 98): `kind: revision`; a `voices:` line;
  `dialogue:` the revision text, 20–30 items, a NEW scene with new people
  that happens in time and uses the week's devices and words (never a
  string of the week's lines handed to new speakers), each item with
  `refs:` to the week's lessons it draws on; `notes.it:` a few lines of
  encouragement, then the block's four to six numbered sections, each with
  a table (`| ... |` rows) and examples quoted exactly from the week's texts
  with their lesson; forms no text holds go in a "Completamento" line; no
  ex1, no ex2; one task.
- `aside.it:` only where the plan says (lessons 25 and 49), one line.
- Every note starts on its own line ("1. ..."). Free text is never
  hard-wrapped: each note, each line of a revision introduction, each task
  and rubric line and the aside are one line each; only table rows take one
  line per row.

## Rules

- Everything original. Never open the reference course books (kept outside
  the repository) or any PDF. Literary pieces are "in the manner of" an era
  or genre, never imitating a living author's text and never retelling the
  premise or structure of a famous story, sketch, song or poem. Quote only
  titles or a few words of public-domain works (the plan names them); later
  authors appear by name and title only. Invented books, studies, papers,
  companies, towns and clubs have invented names, never a real publisher,
  paper, bank or institution.
- Real people, places and history: only the facts the plan gives (they were
  checked: keep them) and other well-established ones; when unsure, leave it
  out. Never invent a quotation, opinion, anecdote or saying of a real
  person, and never tell a legend as fact. "(note to the writer: ...)" in a
  block means: keep that fact as general as the note says. If you change or
  drop a fact, say so in the report with the reason; never add a date,
  number or name you are not sure of. Things that may change (a law, a
  price, an institution's name) are written so they stay true, or left out.
  Legal and official texts follow Russian practice in general terms; when
  unsure of a rule, keep the document generic and lawful (an association's
  own rules, not a law).
- Standard Moscow Russian as people say and write it today, in the register
  the block asks for, nothing a Russian speaker would find odd. Spoken
  reductions (щас, чё, ты́ща, ваще́), slang, dialect, old forms and wrong
  forms quoted as wrong (зво́нит, сде́лать душ) appear only where the block
  names them, and each is named in a note as what it is (разгово́рное,
  просторе́чное, сленг, диале́ктное, устаре́вшее, оши́бка). A dialect speaker's
  lines keep standard spelling; the narrator and the notes say how she
  speaks. A wrong stress quoted as wrong keeps its mark on the wrong vowel
  and the note says so.
- Address: вы and ты as writer.md says; the switch, where the block makes it
  the point, is visible and the Italian follows it (lei / tu; voi for вы to
  several people). Вы and Ваш take a capital only in a letter to one person.
  The author speaks to the learner with ты and the Italian with tu.
- Italian: natural, tu to the learner, never lei or voi to the learner. No
  English words in Italian text (write attenuazione, tempi comici, battuta
  finale, gergo aziendale, not "hedging", "timing", "punchline", "jargon";
  the automatic gate rejects common English words in Italian lines).
  Italian prose stays Italian: quote a Russian word as an example, never use
  it as an Italian word; no transliteration in Italian text and `it:` lines
  (a name has its usual Italian spelling, one spelling per name). Italian
  grammar: the congiuntivo where Italian wants it; se + congiuntivo
  imperfetto + condizionale; gender follows the Italian word.
- In Italian text the earlier courses are "Fondamenti" and
  "Perfezionamento", never "Foundation" or "Perfectionnement"; this course
  is "questo corso" (or "Padronanza").
- References, in brackets only and one course per bracket: "(lezione N)" is
  this course; "(Perfezionamento, lezione N)" and "(Fondamenti, lezione
  N)" the earlier ones. N is the lesson whose DIALOGUE first has that very
  form, found with `python3 -I work/tools/first_seen.py
  work/ru/it/foundation 'regex'` (or .../perfectionnement, .../mastery); for
  a grammar point, the lesson whose note explains it (the plans name it):
  open the lesson and check the note says it. Every "frase N", "nota N" and
  "lezione N, nota M" opened and counted. If no earlier lesson says it, give
  no reference.
- No recurring characters: a name used in an earlier lesson of any of the
  three courses is another person; never "lo conosci già". One name, one
  person, and a surname belongs to one family, within a week. Never reuse a
  line or a punchline of an earlier lesson.
- Dialogues and stories hold together line by line: each line answers the
  one before it, nobody asks what they have just been told, a speaker knows
  only what their role knows; facts, places, times, clocks, amounts and
  counts stay put and add up; tenses consistent (a story in the past stays
  in the past; a story in the present, lesson 22, stays in the present;
  people of another century stay in it, with nothing anachronistic). The
  twist follows from the whole text and is kept for the last line or two;
  the note explains the joke the text really tells. Write the facts and the
  clock first, then the lines.
- Idioms, proverbs, catchphrases and fixed formulas: only ones you are sure
  exist, in their real shape and sense, said in the setting where Russians
  say them; quote a catchphrase exactly with its source (the plan gives it);
  if you are not sure, write a plainer sentence. An Italian counterpart only
  when it really exists and means the same.
- Grammar and usage claims exact and true in general: no "sempre", "mai"
  where usage varies; say what is usual and what is also heard; name the
  true class and case of every form a note quotes. Keep the truths writer.md
  lists.
- Verse (lessons 59, 64–70 and any poem in a task): every line a full
  Russian sentence or a clean fragment; the stress marks make the metre:
  count the syllables and the beats of every line before you claim a metre;
  rhymes really rhyme (a near rhyme is named as such); counts of stanzas,
  lines and feet match the text; facts about real poems exact.
- Sounds: a note discusses a sound only where it is the point (lessons 51,
  52, 54). Never figure a sound by hand: copy the figure from a Foundation
  pron line or run `python3 -I work/tools/figure_ru.py --say "фра́за"` and
  copy its output.
- A note explains only what is in its own sentence and never claims
  something about another text without rereading it. A table's columns hold
  what their headers say. Notes never mention the plan, the brief, the
  writer or originality, and make no remarks about writing the lesson: the
  learner never sees the plan.
- Never put an Italian word in a Russian line, not even in quotes or in
  Cyrillic letters: describe it in Russian, and put the Italian in `it:`
  lines and notes (lessons 33, 55, 94–96 too). Loanwords that are Russian
  words (капучи́но, либре́тто, па́ста) are Russian. Never leave a note to
  yourself in a lesson file.

## Commands you may run

Besides reading files and grep, only these:

- `target/release/marea --check work/ru/it/mastery/NNN.txt`
- `python3 -I work/tools/lengthen_check.py work/ru/it/mastery work/ru/it/mastery N N`
- `python3 -I work/tools/extra_checks.py work/ru/it/{foundation,perfectionnement,mastery}/*.txt | grep mastery/`:
  "is not in" means that a note or table quotes words the named line does not have: correct the quotation or the number
- `python3 -I work/tools/first_seen.py work/ru/it/foundation 'word'` (and
  the same on work/ru/it/perfectionnement and work/ru/it/mastery)
- `python3 -I work/tools/figure_ru.py --say "фра́за"` (lessons 51, 52, 54
  only)
- the Latin-letter grep and the stress check of perf-writer.md, "Commands
  you may run", with the same allowed hits (and a compound with ё stressed
  elsewhere: трёхсо́т, трёхэта́жный).
- `python3 -I work/tools/stress_ru.py work/ru/it/mastery/NNN.txt`, the
  stress dictionary, with `--fix`, `--unknown` or `--say 'сло́во'` (section
  "The stress dictionary").

No git, no cargo, nothing outside your own lesson files.

## The stress dictionary

Lessons 1–49 had more than 700 wrong stresses that neither the writers nor
the reviewers saw (быва́ло, снача́ла, се́мьдесят, напи́сано, томо́в, Михаи́л),
so never mark a word from memory when in doubt.

- `--say 'написано'` gives the stress of one form. After writing a lesson
  run `--fix` on it: it corrects every word that has only one right stress.
  Then run the command without options and settle what it prints; only a
  stress quoted as wrong beside the right one may stay («звони́т», а не
  «зво́нит»).
- `--unknown` lists the words the dictionary lacks (names, diminutives,
  compounds, misspelt words): check each one by its parts, or replace it.
- The dictionary accepts both words of a homograph pair. Decide by grammar:
  - genitive singular or plural: after два, три, четы́ре, о́ба, о́бе the
    genitive singular (четы́ре сло́ва, четы́ре строфы́, о́бе реки́), то́чной
    цены́ нет; in the plural ли́ца, места́, слова́, све́чи, со́сны, тру́бы,
    чи́сла, це́ны, пироги́;
  - the locative in -у́ stands only after в and на (в лесу́, на берегу́, на
    полу́, в шкафу́); the dative does not have it (по ле́су, по бе́регу, по
    по́лу, к шка́фу);
  - сто́ит (is worth) / стои́т (stands); до́ма (at home) / дома́ (houses); в
    душе́ (in the soul) / в ду́ше (in the shower); о́тзыв (review), о́рган
    (body), мо́лча, ко́ротко, часы́ ти́кают, от ча́са до двух;
  - present or imperative: вы отно́ситесь, вы смо́трите / относи́тесь!,
    смотри́те!

## Checks before you finish

- `marea --check` prints "ok, 1 lessons" for each file (no `gap:`: every
  lesson has its tasks); lengthen_check prints ok for each ordinary lesson.
- `extra_checks.py` on all the course's files reports no repeated title
  (the revision lessons' «Повторе́ние» excepted) and no dialogue line
  repeated in another lesson.
- The stress dictionary prints nothing, and you checked its `--unknown` words.
- The stress check and the Latin-letter grep: nothing but the allowed hits,
  in the text, exercises, task models and Russian quoted in notes and
  tables.
- Every reference verified with first_seen.py or by opening the note;
  every "frase N" and "nota N" counted.
- Reread every lesson once against this brief and the block: the facts,
  forms and ending of the block kept; the text coherent line by line and
  the voices right; the joke works and the notes explain it; natural Russian
  in the asked register with the right stress; natural Italian; one answer
  per blank; each task's model does what its instruction asks and meets its
  rubric; no doubtful fact; every count true; no English and no Cyrillic
  outside «» in Italian text (revision tables excepted); no «» inside «»
  in Italian text (the gate reads «по́лное «здра́вствуйте»» as Cyrillic
  outside quotes: quote the words separately); nothing hard-wrapped.

Report briefly: per lesson items, words, notes, tasks; checker output; facts
and stresses you were unsure of and what you did with them; any choice the
plan did not settle; anything in the plan you think is wrong (quote it, do
not change it).

## For the reviewer

Follow work/ru/it/REVIEW.md, with these changes for this course:
- The files are work/ru/it/mastery/NNN.txt; the plan is
  work/ru/it/mastery.md; the standard is this brief with writer.md's and
  perf-writer.md's shared rules and weekly rules, and the models 001.txt and
  002.txt.
- There are no pron.it lines and no sounds: skip REVIEW.md step 3 and the
  sounds point; never run figure_ru.py --write. Skip progression.py:
  instead check that exercise words are met in the lesson or in the three
  courses (first_seen.py on the three folders).
- Length: `python3 -I work/tools/lengthen_check.py work/ru/it/mastery
  work/ru/it/mastery <first> <last>`.
- Check also: the block's facts, forms and ending are in text lines; every
  idiom, proverb and catchphrase is real, exact and used in its sense; the
  register is the one the block asks for, and every spoken, slang, dialect,
  old or wrong form is named in a note; notes 12–16, each at most about 120
  words; ex1 and ex2 new sentences with one answer per blank; each task has
  a stressed Russian model that does what the instruction says and meets its
  4–5 point rubric; the revision text is a new scene whose `refs:` point to
  lessons that really hold its words or devices, and its tables quote lines
  as they stand; verse counts and metres hold; no Italian word in a Russian
  line; the stress check and the Latin-letter grep give only allowed hits;
  the stress dictionary prints nothing, its `--unknown` words are checked and
  every homograph is the right one of the two (section "The stress
  dictionary").
- Append your rules to this file (work/ru/it/mastery-writer.md), not to
  writer.md or perf-writer.md, as a section "## Rules added after week
  <week>" at its end.

Rules added after a week go below this line.

## Rules added after week 1

- Every reason and every act belongs to the speaker and the moment: no «а то» before a consequence that is not bad, no handwriting as the reason for handing a gift over, nobody who arrives twice, no toast that ends complete and then starts again. If a speaker loses the thread of the closing formula, that formula appears once, broken off, in the last line; the full «что́бы» + past stands earlier in a plain line («Я хочу́, что́бы ...»).
- Numbers and forms: пя́теро / тро́е only with men or mixed groups (пять подру́г); stress the short passives (ска́зано) and the past of деться (не де́лись); never mark a one-vowel word (вальс); a name in a note is a name the text gives (name her in a line, or say "la collega").
- A task model has the length the task says (count its words: no more than about a fifth over) and does every point of its own rubric: each fact the rubric names, the register, the joke or ending it asks for, ты or вы as asked (ты with a name and patronymic is odd: use вы).
- Ex2 blanks: the Italian must leave one answer (от всей души́ / от всего́ се́рдца, вообще́-то / на са́мом де́ле, «юбиле́й» all fit a loose translation); blank the lesson's own forms, not easy words like вчера́ or сказа́л. Every exercise word is met in the three courses or the lesson (принима́ть, жа́ловаться were not).
- Italian text: Cyrillic only inside «» (not и for "e", not a bare -ся or a name: Serëža); no nested «»; Russian has no vocative (друзья́ is a plural nominative); «юбиле́й» is not "giubileo" (say compleanno o anniversario tondo); never point to a later lesson of this course; revision tables pair true equivalents (диагноз ↔ the plain sentence that says the same), and every «(frase N)» is counted again after any edit.

## Rules added after week 2

- Voices in a story, feuilleton or scene: a narration line takes the narrator's letter (m) even when it is about a woman («Она́ посмотре́ла ...»), a line of pure speech the speaker's letter, and no line mixes both («Докуме́нты, — объясни́ла она́, — ...»): write the speech as its own line. A scene's facts and replies are written as a list first: lesson 11 had a candle "not now" and then "light it before my mother", a hostess asking the guest how many roses she had brought, and «в э́том вся моя́ ста́рая привы́чка» as a reply to nothing; lesson 13 said «на э́том всё» and went on for eight lines; lesson 10 gave the kettle a life of twenty minutes against a boiling time of forty; lesson 9 told the tiles' colour twice and ended in the present after a past story. A twist needs clues that fit the text (the candle was found "somewhere", the colour was "familiar") and the last line.
- Every form the plan's Language line names stands in a text line, in its own lesson: lesson 9 lacked «зако́нчим / зака́нчиваем», lesson 10 «потряса́ющий», lesson 13 the percentage. A line is never a copy of an earlier lesson's line (lesson 9's «По телефо́ну ... Мину́точку» was Perfezionamento 13) and a lesson never points to its own course as another one («Пустя́к» of lesson 9 is "(lezione 9)", not Perfezionamento).
- Exercises are new: ex2 of lesson 13 was five text lines, and every sentence of lesson 12's ex2 was a note's or a line's. Blank forms the Italian settles (не гля́дя, на, дурака́ми), never «вообще́-то / на са́мом де́ле», «заяви́л / сказа́л», «ввиду́ / в связи́ с / из-за». ex1 sentences have eight words or more and use met words only (no «безопа́сность», «собира́ться», «меня́ть», «ка́чество», «зажгу́»). A sentence must not contradict the text (a kettle that "could speak" in a lesson where it speaks).
- Task models have the length the task says, counted: lesson 12's letter had 140 words for "circa 100", lesson 13's reply 113 for "circa 80", lesson 11's two versions 68 and 62 for "circa 50"; and each model does what its rubric names (lesson 10's review had no ironic sentence, lesson 9's list used the present «снима́ем, де́лаем» where the rubric asks for perfective futures).
- Stress and forms: «постуча́л» (not по́стукал), «в ви́де» (not виде́), «по́зднего» (not по́здного), «идёт» (ё), «к ча́ю», «сме́йся», «Ставь» (one vowel, no mark), «ко́ротко» (adverb; коротко́ is the neuter short adjective), «Двадца́тое», «ноября́», «дли́лась»; a short participle you cannot check («пройден», «вдавлено») is replaced by another verb. Italian text names people and things in Italian, never in transliterated Russian («il prorab» is "il capocantiere"), and a revision table quotes the line as it stands, with no «» inside «».

## Rules added after week 3

- A wrong stress quoted as wrong is typed as the Cyrillic letter plus the combining acute (U+0301), never a precomposed Latin «ó»: lesson 19 had «звóнит» with U+00F3, which the Latin-letter grep does not catch. Scan for it: any character from U+00C0 to U+024F inside a Russian line is an error. Keep the plan's names and titles (ЖК «Сосно́вый бор», «Три шти́ля», «Да нет, наве́рное» in a text line), and keep a plan's phrase only where you can say its stress (a hyphenated «ка́к-нибудь» is looked up, not guessed).
- Every reply follows the line before it and every fact is told once: lesson 19 had «Как вы сказали?» about a surname nobody had said, «Не начина́йте опя́ть» before anything began, a «вопро́с» answered by a non sequitur («Поэ́тому звони́ть сто́ит»), and an ending with «споко́йной но́чи» in a daytime call; lesson 21 had the chair ask who would give up «ме́сто у окна́» in a car-park hearing, and a «Коллега» for a stranger. Write the cast, the facts and the order of lines first; give the glosses of an advert what the claim hides (the free thing is the call, the contract waits in the office), not a verdict.
- Tasks have the length the task says, counted: 101 words for «circa 150» (lesson 15), 90 for 120 (17), 66 for 80 (18), 52 for 60 (19). Three refusals «dello stesso invito» refuse one invitation (the same Friday), not Friday and Saturday. A rhetorical question in a model must make sense («чтобы двор стал тише только для машин» did not).
- A revision table copies the words of the lesson as they stand: lesson 21 quoted a middle style «для науки и хорошей прозы» (the text says «для писем, сатир и учебных сочинений»), a low style «где говорят ба́тя, а не оте́ц», and a «Пусть на у́лице бу́дет поря́док» that no line has. Open the lesson and copy; a form no text holds goes in the Completamento line.
- Claims about usage are cut when you cannot verify them: «ЕГЭ» "read letter by letter", the stress of «Да нет» "turns it into a joke", «Да ну» "also means va bene", an invented proverb presented as a school saying (use the real «Поспеши́шь — люде́й насмеши́шь»). `it:` lines never transliterate a Russian word («da net» → "sì no"); a short passive participle whose stress you cannot check («обе́щана», «про́даны») becomes another verb; «аккура́тность» is "ordine, pulizia", not "precisione".
- Exercises: ex1 must not contradict the text (the judge «вы́слушал о́бе кома́нды» when he arrives after the debate), and an ex1 or ex2 sentence is not a note's example or a text line with one word blanked (lesson 16 «Ку́хня и гости́ная сли́лись в одну́ ко́мнату»). Near-synonyms are never the blank: «хотя́ / несмотря́ на то что» for "anche se", «пусть / пуска́й», «обеща́л / пообеща́л», «пое́ду / е́ду» for "andrò domani".

## Rules added after week 4

- Stress and spelling slips of week 4, all wrong: «вста́ли / вста́ла» (not встали́), «ста́рт», «гля́дя», «у́лицей», «ли́шнего», «усну́ла», «кало́ш», «платке́», «сту́кнул», «сда́ли», «вы́делен» (not выделён), «изво́лите», «подоко́ннике» (two н), «давно́»; «ни ра́зу» (not ни ра́за); a perfective future after «все», never an infinitive («все разбегу́тся»). A Russian word you cannot stress with certainty is replaced. A word you quote needs its mark in every place (text, notes, tables, ex, task model).
- A story keeps one clock and one cast: lesson 22 had the woman «наконе́ц начина́ет говори́ть» after she had already spoken, and a conductor asking the wrong person «А вы до конца́?»; lesson 23 unscrewed a bulb that had burnt out; lesson 26 had a first-person hunter thinking about «он» and knowing the place «наизу́сть» after being told where the well was; lesson 27 had the grandmother "at home" and "beside" him in the same replies. Write who is where, what each one knows and the order of the lines first. A free indirect thought in a first-person text has no «я поду́мал, что»: it is a plain sentence, a rhetorical question or a «-то / пожа́луй» thought, and the note says so.
- Notes explain only what the text does, and a claim is checked against the line: «main verb after the subordinates» for a sentence that opens with the main verb, «шест» as a well sweep (it is a pole), «рука́ не дро́гнула» as an inverted order (subject first is the neutral order), «на полусло́ве» as "a metà frase" (it is "a metà parola"), «не дожда́вшись» as "nobody waited" (they did not wait until it came). Never address the learner with lei («Si ricordi»). Notes follow the order of the lines and every «frase N» is counted again after any edit.
- Exercises: a model sentence, an ex1 or ex2 line is never a copy of an earlier lesson's (lesson 27's ex1 repeated lesson 22's first two), and ex1 and ex2 test the lesson (aspect, a gerund, a hedge, «так и не», the correction), not easy words («сиде́ть», «уже́»). Blanks with near-synonyms are never used («закончив / окончив», «лежа́л / стоя́л» for fog, «выйдет / сойдёт»). Every exercise word is met in the three courses or the lesson (уверя́ть, проспа́ть, трибу́на, концо́вка were not).
- Task models do what their rubric says, at the length counted: lesson 26's model had no long periods and 145 words for 120, lesson 24's 80 for 150, lesson 22's 76 for 100; a "story" is an event, not a description (a bridge «никого́ не пуска́ет»); a revision text is a new scene with a prepared last line (a detail given early, noticed at the end), never the week's lines under new speakers, and its tables copy the lesson's words.

## Rules added after week 5

- Every `it:` line is Italian, with no «» and no Cyrillic: lesson 31 had English `it:` lines from line 5 on, and lessons 30 and 33 put «себе́» and «аудито́рия» in an `it:` line. Never translate a Russian word with an Italian word that means something else («репети́тор» is not "ripetitore": say "insegnante privato"). A Russian term of the lesson is described in Italian in `it:` lines, and quoted in «» only in notes.
- Check each claim about a word against what you are sure of, and cut the rest: «недое́сть» is "mangiare meno del necessario" (not "leave part on the plate"); «предоста́вить отчёт» is the classic mistake for «предста́вить отчёт»; «Казни́ть, нельзя́ поми́ловать» means "giustiziare, non si può perdonare" (not an invented «без поща́ды»); «-ент / -емент» is not a general rule («докуме́нт» is a thing); «надеть ребёнку шапку» also exists; «процеди́ть» is "filtrare"; «конфе́та» is a cioccolatino or a caramella, not "any sweet"; «дека́да» as "pay week" was an unchecked claim. Stresses: «бурча́т» (not бу́рчат), «вы́черкнула» (perfective, stress on вы-) and «вычёркивала», «запяты́ми», «на запято́й», «выпускнике́».
- A story has the plan's last line as its last item and no more than 40 items: lesson 34 had 42 items, went on for 14 lines after the ending, gave Oksana's narration the letter f, and counted «четыре слова» for five. Write the cast, the clock, the money and the list of words left after each crossing first; narration lines take the narrator's letter (m), every pure speech line its speaker's letter. A revision text has no speaker labels inside a line («Вади́м: — ...»), its `refs:` point to lessons that really hold the line's words (not 22, 24 for a smell of coffee) and every character is a new person.
- Exercises: an ex1 or ex2 sentence is never a lesson line with one word changed or blanked (lesson 31's «Дом, [постро́енный] в про́шлом ве́ке» and «Мы вошли́ мо́лча, [не зна́я]» were text and task lines), never a copy of the task's paragraph, and ex1 has eight words or more. Blanks with near-synonyms are out («адреса́нт / отправи́тель», «по-мо́ему / на мой взгляд», «сказа́л» for «сказа́л / сообщи́л»). Every exercise word is met in the three courses or the lesson (конфере́нция, фру́кты, ию́ля, ряд, отпра́вленное were not).
- Task models are counted and checked line by line: lesson 29 had 61 words for «circa 80», lesson 32 147 for «circa 100», lesson 34's letter 57 for «circa ottanta»; lesson 30's correction left «абоне́нт» uncorrected and its text made no sense («фильм эффективный, зато абонент в бассейн дешевле»); lesson 31 explained commas "around" a phrase that has one comma. The model corrects every error, each explanation is true of the text it explains, and the Italian instruction names the number of errors only if the model fixes exactly that many.

## Rules added after week 6

- Stress slips of week 6, all wrong: «согласова́ние» (not согласо́вание), «по́дпись / по́дписью» (not подпи́сь), «ме́неджер», «указа́ние» (the noun) against «ука́зано», «зака́зчик», «при́няли», «огонь» → «ого́нь», «ука́з», «ты́сячи», «и́ми», «барда́к», «проте́чь»; a one-vowel word takes no mark (взнос, внук, спорт). Every Russian word in a note, table and task model is checked like a text line: the stress check is run on all of them, not only on the dialogue.
- Facts about a real person are only the plan's facts and well-known dates. Lesson 41 gave Speranskij habits and opinions nobody can source (he "read every document twice", "wanted laws clear to all", "disliked careless papers"), defined «изда́ние» as a multi-volume book, and said «Свод» and «По́лное собрание» were both "systematisation". Fill a portrait with checked context (what was codified, what each edition contains, why it mattered), never with character. A statement of law or procedure is true in general or cut: a Soviet passport is not valid today, a power of attorney is not "always" for one affair.
- A dialogue answers the line before it and adds up: lesson 38's manager defined «фидбэк» before anyone had said the word, lesson 39 had a quorum of 12 flats out of 36, an estimate «we do not know what it costs» after the minutes had quoted it, and the last line was said by a speaker who had just left; lesson 40's grandfather asked the notary whether she was the notary. Write the cast, the numbers and who speaks last before the lines. A revision text is one new scene with a prepared last line (042 had to be rewritten: it was minutes quoted by new speakers), and every `refs:` is a lesson that holds the line's words or device.
- Notes follow the order of the lines (lesson 40 had frase 8 after frase 27), each «frase N» is counted again after any edit, and a claim about a word is cut if unsure: «спорт» as a joke, «фокус» as "trick" when the line uses the optical sense, "locativo" (the case is the prepositional), the present of -и́ровать verbs with the stress on the ending (it stays on и́: синхронизи́рую). `it:` lines carry no «» and no transliterated invented name: translate it («Ромашка» is "Camomilla", «Лесная поляна» "Radura del Bosco", «Рассвет» "Alba"); the Italian for «фидбэк» is "riscontro", not "giudizio".
- Exercises and tasks: an ex2 blank is never an easy word or a near-synonym pair («должна́ / обя́зана», «заве́рили / удостове́рили», «обеща́ли / пообеща́ли»); ex1 and ex2 do not share their subject with the task (шлагба́ум was in ex1 and in the task) and do not copy a text line with one word changed. A task model keeps the facts its own Italian instruction gives (lesson 39's model said nine and three voted and then "nine voted, three kept silent"), translates every jargon word its rubric names (lesson 38's model left the zone of comfort and the key indicators untranslated) and has one request only (lesson 37's leave application also promised to hand over the work). Count the words of every model.

## Rules added after week 7

- Stress is checked word by word against the dictionary, and a mark copied through a whole lesson is still wrong. Week 7: «реце́нзия», «рецензе́нт», «моногра́фия», «сы́рники», «коми́ссия», «свиде́тельствуют», «соде́ржатся», «позволя́ют», «снача́ла», «физио́лог», «ве́жливость», «просты́м», «сме́лость», «прихо́дит», «вы́глядит», «о́бществе», «приме́р», «два́дцать часо́в ве́чера», «во́семь часо́в утра́», «очередна́я», «пояса́» (time zones), «со́рок подъе́здов», «в сорока́ подъе́здах», «домо́в», «во́зраст до́ма».
- A lesson keeps the voice and form of its text: a lecture has no narrator («Почти все руки взлетели»), a dialogue has a fixed cast written down first with each speaker's gender on the voices line, and a name in a note is a name in the text. Each line follows the one before; the block's last line stands last and is not said earlier (047 gave «одиннадцать раз» away seven lines before the end).
- No invented explanations: «ка́ша» is not named for being cooked long, «ВАК» and «вуз» are read as words, not letter by letter, «вы́шедшая» is an active participle, «проти́вный» is not "voting against".
- 12–16 notes means 16 at most (047 had 28). Each note explains something (register, idiom, grammar, nuance); a note that only restates the line is cut.
- Reach the length with new facts and replies, not with a closing paragraph that repeats the text in other words; run lengthen_check before the notes. A task model is counted: it has the length its instruction says.

## Rules added after week 8

- Check the fact the lesson teaches before you write it: lesson 54 gave «торты́» as the norm (it is «то́рты»), lesson 52 said «коне́чно» with «ч» is today's norm (it is «шн», as in «ску́чно»; only «бу́лочная» moved to «чн»), lesson 50 said the text does not tell which word belongs to which city. If the plan's fact and your draft disagree, the plan wins.
- Keep the plan's cast, direction and list whole: 055 swapped the sisters, so the last line lost its sense, and dropped «де́лать за́втрак»; 050 dropped «ку́рица / ку́ра», 053 «а́гриться». Tick every listed word against the dialogue, not the notes.
- A scene must be possible as told: a speaker does not answer a request that is only read from a letter, narration lines take the narrator's letter, a caller cannot be answered by the host in the expert's voice. After writing, list line number, speaker and voice letter; count voices against lines.
- A revision text uses new people (056 reused Ро́ма, Ле́ра, Мари́я Ива́новна and Ри́та), and its table cells hold the word as it stands in the quoted line, in the same case.
- Run lengthen_check before writing notes (all of week 8's first fixes fell under 405 once incoherent sentences were cut) and the stress dictionary after every edit: «урони́л», «состави́тели», «сдаду́тся», «подпёрла», «передала́», «снача́ла», «страда́ю».
- From the coordinator's reading of week 8: a claim about the norm gives the strict form and says when a dictionary admits the other («вклю́чит» is admitted by a recent one: never call such a form simply an error); a joke on a stress uses a form people really get wrong (зво́нит, not the past «звони́ли»); «всё равно́» takes the dative (ба́бушке всё равно́); "aggettivo breve" in a note means only the short form (хоро́ш), never хоро́ший; the narrator of a scene between two women is still m; reread each reply as an answer to the line before (a grandson told his grandmother to ask her own friends what they think of grandmothers).

## Rules added after week 9

- Verse is counted syllable by syllable before it is kept: in a chastushka the stress of every word of two or more syllables falls on an odd syllable, lines 2 and 4 really rhyme, and each quatrain is one small story with its joke last. Week 9's six (and the task model) had no rhyme, no trochee and no sense; the essay called the third line the shortest (it is usually the fourth).
- A joke must work as a story: a watch cannot praise a morning's steps in the morning with the day's total, a "no fried food" rule cannot lead to frying as health, a counter is not empty while a girl sits behind it, a tile laid last year is not walked on "for twenty years". A pun needs two real senses in one natural sentence («покупа́ю мука́» is neither grammar nor a pun).
- A revision text is one scene that can happen (057–063's was a heap of quoted lines): each line answers the one before, a detail given early pays off in the last line, and every `refs:` and table cell is checked against the rewritten lessons.
- A sketch with a repeated reply needs the requests the plan names (here also a rude imperfective imperative) and no invented phrase («без поме́т»). Stresses and forms: «с утра́», «к Но́вому го́ду», «иденти́чна», «к се́ти», «та же» (no mark), «откро́ю», «пе́рвые две строки́».
- Keep the plan's item range and title (061 had 23 items for 26–34, 059 had "Le canzonette popolari" for "Le častuški"); exercise words are met in the three courses or the lesson (дво́рник, батаре́я, ю́бка were not).

## Rules added after week 10

- Verse first, on paper: write each line as numbered syllables and put every stressed syllable of a word of two or more on an even one (iamb); rhyme the line ends (masculine or feminine, say which). Week 10's poem, song and radio poem had 7 to 10 syllables a line and no rhyme, and the notes claimed metre and rhyme anyway. A quoted line in a table or note is copied from the lesson, not improved.
- Every line must be Russian someone would say: not «коньки́ ... звони́т», «и мо́лча дво́рник», «пришла́ от вас», «не вспо́мни» as a prohibition (a plan's «Не вспомина́й» stays imperfective), «лица́» as a plural (it is ли́ца; лица́ is the genitive singular), «чита́ли вслух» as "listened", «семидеся́т уро́к» (the numeral is Семидеся́тый: copy it from Foundation).
- The stress dictionary is run before anything else is claimed, and its hits are read: «брато́в» was also the wrong word (бра́тьев), «верлибр» had no mark, «е́дешь», «вы́шла». Never type a Latin á é ý inside a Russian word.
- ex2 `it:` translates its own sentence (week 10's 068 had "senza biglietto" for «ра́но» and two other unrelated sentences); ex1 `it:` too («стоя́т» is not "sta zitta").
- A revision text is a scene where something is at stake between the speakers and a detail from the first lines pays off at the end; a quiz (question, definition, question) is not a scene.

## Rules added after week 11

- A text of argument or a scene is written as a chain first: who says what, to whom, and why it answers the line before. Week 11 had to be rewritten: a "circle" fallacy that was no circle, an interview whose replies matched no question, an attack on someone who had not spoken, a revision that was a heap of the week's words. Every count the text states («тре́тий хоро́ший вопро́с») is counted.
- A literary reference is checked before it is explained: the fable is «Ле́бедь, Щу́ка и Рак» (the plan writes another order), «Слона́-то я и не приме́тил» is a line of «Любопы́тный», not a fable's title, Тришка mends his own caftan (he is not a tailor), «а Ва́ська слу́шает да ест» is about ignoring a reproach.
- Exercises are new sentences, never a text line with a blank, and a preposition alone («в», «на») is not worth a blank. A task model has the length asked and is itself correct, sensible Russian.
- Stresses and forms of week 11: «го́лоса» is the genitive singular and «голоса́» the plural; «я сужу́» (never «судию́»), «завёрнутый», «заве́домо», «паркова́ться», «зану́да», «класси́ческий», «очередно́е», «молчи́т», «течёт». One mark per word: «рукава́», not «ру́кава́».

## What the final reading keeps finding (lessons 1–70, about 1,000 corrections)

Look for these before you finish; they passed the writer and the reviewer.

- «зато́», «а», «но», «хотя́», «поэ́тому», «то́же» that join nothing: say aloud what is opposed, compensated, explained or repeated. If there is no answer, the line is wrong.
- «он», «его́», «их», «за ним», «э́то» with no noun near it, or with the wrong one; a reply to something nobody said; a fact (day, number, who has the object) that another line denies.
- The last line given away a few lines earlier.
- Italian turned into Russian words: «ли́ния» of a poem (строка́), «ра́зницы» (разли́чия), «поста́вить пли́тку» (положи́ть), «по шкале́ из десяти́ пу́нктов» (по десятиба́лльной шкале́), «смотре́ть за шокола́дом», «запи́сывать в те́ксте».
- Aspect after «мо́жно не», «нельзя́», «не на́до», «впра́ве не»: the imperfective. A result already there: the perfective.
- Set phrases without a comma: «и то и друго́е», «то есть», «ну что», «говори́л как все».
- Notes that give a false reason (a genitive "because of на", "a short adjective" for «впра́ве»): name the word that governs, or give only the form.
- Homographs: «звоно́к», «звонки́» (nouns), «те́сно», «погоди́те», «самого́ ожида́ния», «по среда́м».
- A blank whose verb is past: name the person, or the Italian leaves man or woman open. One blank, one answer: try «согла́сно» for «по», «зате́м» for «пото́м».
- Russian floors count the ground floor: «пя́тый эта́ж» is "quarto piano", «пе́рвый эта́ж» "pianterreno".

## Rules added after week 12

- Spoken texts are still one conversation: write who knows what and each speaker's gender first, then check every reply against the line before. Week 12's seven lessons had to be rewritten: the neighbour praised his own singing as a stranger's, the voice messages did not grow, a passenger called a driver's «команди́р» was the passenger herself, the revision dinner was a heap of replies. A header line ("first voice message") takes the narrator's letter m.
- A clue may come early, the answer only in the last line, and it must answer the question by its grammar («у кого́ хвати́ло сме́лости?» — «У меня́.»).
- Slang, fillers and address forms are said by the people who really say them: passengers call a taxi driver «шеф», «команди́р»; a trader needs a named fruit before «сла́дкая».
- The essay on swearing never hints at мат by letters or sounds («начина́ется так же, как друго́е», «пе́рвый звук»). `it:` lines quote no Russian word in «»: render it with an Italian equivalent.
- Stress slips of week 12: «ся́ду», «плаще́», «тишине́», «ноча́м», «на́чали», «дви́гать», «барито́н», «буква́льно», «се́рдится», «констру́ктор», «целико́м», «тро́гал», «продаве́ц», «су́дарь», «про́ще», «боя́лись», «аппендици́том», «прибью́»; one-vowel words take no mark («шеф», «ты», «касс»). Never type á é ó ý or ѝ inside a Russian word.
- Count words before finishing: 079, 082 and 083 were 20–140 words under the minimum after their broken lines were fixed, and every task model is counted against its instruction.

## Rules added after week 13

- Write the cast, the calendar and the facts before the lines, then reread each line as an answer to the one before: week 13 had to be largely rewritten (tea "in a cup" served in a small cup, a non-apology from a woman with no reason to write, a revision whose speakers swapped roles, "since Luka was tiny" for a 16-year-old cat). A task model uses the lesson's names, and a portrait or card scene keeps one cast.
- Two lessons never share exercises: 089 and 090 had the same ex1 and half of ex2. ex1 and ex2 test their own lesson's words.
- Stress and homographs of week 13: «по́двиг», «по́мнит», «ждала́», «вечера́м», «вы ухо́дите» (уходи́те is the imperative), «узнаю́т» (present; узна́ют is future), «про́воды» (send-off; the tool only knows прово́ды, so avoid it), «до́ску» (accusative), «Кузьмича́», «Лука́»; one-vowel words take no mark («страх», «боль», «мой», «ним», «луг», «цифр»). Run `--context` too: it finds these.
- Forms that are not Russian: «го́стей» as a vocative (го́сти), «претену́ет» (претенду́ет), «мы провалю́», «услы́шали Вас все» for "everybody heard it", a Ukrainian «Оле́на» for a Russian aunt.

## Rules added after week 14

- A fact about language is checked before it is written: «ё» was not removed and "reinvented" in 1917–1918; «пальто́» does not decline because its «о» is not a Russian ending, not because it is neuter; Italian "maestro" also names a craftsman; the passato remoto is not the pluperfect («давнопроше́дшее»); an aunt does not say "lei" to a nephew; a Pavia station sign is not an Italian word "where nobody expects it". The plan's details stay (Princess Dashkova by name, «і», the Italian dishes, the infinitive of instructions).
- Exercises are new and test nuance. All seven lessons of week 14 blanked text lines or wrote riddles in place of translations («la seconda della coppia»). An `it:` line that must name a Russian word renders its meaning in Italian and stays a natural sentence.
- A revision lesson is a scene with a rule or a stake in the first line and its payoff in the last (here: whoever drops the dots of «ё» brings the cake), not a quiz of questions and definitions.
- Never write Italian in Cyrillic («фи́льи»), and no note remarks on what the text "does not name" or invents.
- Stress slips of week 14: «письме́», «голова́», «ошиби́ться», «до́роги» (short plural of «дорого́й») against «дороги́х», «двумя́», «конча́ется», «су́ффикс», «тяну́ть», «перепи́сывала», «поже́ртвовать», «слышна́», «жи́вы», «виси́т», «молчали́вый», «моро́женое», «парике́», «покупа́ет», «сие́ста», «Рода́ри»; no mark on «шрифт», «верфь», «лайк», «вещь», «дед».

## Rules added after week 15

- A letter or an essay is still a chain: each line follows from the one before and is true. Week 15 had to be rewritten: an answer "shorter than the question" that was longer, a "we" from the letter writer in advice for the learner and a partner, "the other goes back to Russian" followed by "let the other speak Italian", an invented image for each thread («ключи́ от мно́гих двере́й», «пряма́я речь ста́ла про́сто ре́чью»). Say what the learner can now do, in words a Russian would use.
- Tick every item of the block's Text line against the dialogue: 099 had no dictionary with stress marks, no radio or podcasts, no «попро́буй» or «не бо́йся», and a wave that did not stop at lesson 100.
- Exercises of the last lessons are not beginner sentences («Мне нра́вится ру́сская му́зыка», «Лу́чше по́здно, чем никогда́»): ex1 has eight words or more, ex2 blanks an expression of the lesson.
- A task model never takes its sentences from the lesson's text (100 reused the road, the map, the stress and the jokes).
- Stress and usage: «пи́сьма» (plural; письма́ is the genitive singular), «со зла» (not «из зло́сти»), «не со зла», «у языка́ нет фи́ниша»; no mark on «спорь».
