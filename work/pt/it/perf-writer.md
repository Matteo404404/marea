# Portuguese for Italian speakers, Perfectionnement: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "Perfectionnement" and
   "Checks" (where it says English, read Portuguese).
2. METHOD.md section 2, work/PATTERNS.md section "Perfectionnement",
   content/FORMAT.md.
3. The plan: work/pt/it/perfectionnement.md (rules at the top, then your
   lessons). A "(note to the writer: ...)" in a block is part of the plan:
   follow it.
4. The model of a Perfectionnement lesson, with Italian notes in the same
   format: work/nl/it/perfectionnement/001.txt (a word lesson), 004.txt (a
   portrait), 005.txt (a story), 007.txt (a revision lesson). Their text is
   Dutch: copy their layout, length and note style, never their content,
   jokes or images.
5. The approved lessons of this course: work/pt/it/perfectionnement/ from
   001.txt to the last one written; read all lessons of the previous week.
   Once week 1 is approved, these are your first models.
6. Foundation is known to the learner: work/pt/it/foundation/*.txt (100
   lessons, European Portuguese, notes in Italian) and its plan
   work/pt/it/foundation.md, which names the lesson that explains each
   grammar point. Never teach again what Foundation taught: point back to it
   and go further. Its voice (short, plain, practical, set against Italian)
   is the voice of your notes. Its brief work/pt/it/writer.md holds the
   rules of Portuguese and Italian that also bind you.
7. The pronunciation key content/pt/pronunciation.md, for the rare note
   that quotes a sound.

Never open the reference course books (the Assimil PDFs in ~/Downloads or
anywhere else). Everything you write is original.

Work one week (seven lessons) at a time, in order, never in parallel.

Files: work/pt/it/perfectionnement/NNN.txt, one lesson each, starting:

    course: pt
    stage: perfectionnement
    bases: it

    == N B2      (C1 from lesson 46)
    numeral: Primeira lição
    title: ...
    title.it: ...

## The lesson

- `numeral:` the Portuguese ordinal + lição, exactly as Foundation's lesson
  of the same number writes it: copy it from work/pt/it/foundation/NNN.txt.
  The pattern, feminine because of lição, a capital only on the first word:
  Primeira, Segunda, Terceira, Quarta, Quinta, Sexta, Sétima, Oitava, Nona,
  Décima lição; then the tens Décima, Vigésima, Trigésima, Quadragésima,
  Quinquagésima, Sexagésima, Septuagésima followed by the unit (Décima
  primeira lição, Vigésima segunda lição, Quadragésima nona lição,
  Septuagésima lição). No `numeral.pron.it:`.
- `title:` a short Portuguese title (the plan's, or better); `title.it:`
  its Italian (the plan gives it in brackets). Revision lessons: `kind:
  revision`, title "Revisão", title.it "Ripasso", as in Foundation.
- `dialogue:` the text, one item per numbered sentence or dialogue line:
  14–25 items (the plan's heading gives the size), 150–400 words, of the
  kind and with the ending the plan gives. Each item has `it:` with a free,
  natural Italian translation; for an idiom, the Italian meaning first,
  then the literal sense in brackets: «non ne azzecca una (non ne dà una
  per la cassa)». No literal gloss when it is the same as the translation.
  No [square brackets]: they belong to Foundation's first months.
- No `pron.it:` lines, no `sounds.it:`, no culture section: culture lives in
  the text and the notes.
- `notes.it:` 8–15 notes, in the order of the text. Word lessons 15–30,
  almost all idioms; their last note is the expression list, one line
  each: "dar com (frase 3, nota 2)", with the right sentence and note
  numbers. Each note: the headword (the words of the text, exactly as the
  text has them), the meaning, the literal sense of an idiom, one to three
  short examples with translation, a family of related words or senses
  when useful, a contrast with Italian when it teaches something, "ricorda"
  back references. A note does not say the same thing twice in two
  sentences. Number the notes 1, 2, 3 … with no gaps.
- `ex1:` five NEW sentences of 5–20 words to translate (never copies of text
  lines), each with `it:`; five different sentences, never one sentence
  twice with a word changed. From lesson 50 the learner rebuilds them from
  the Italian, so the Italian must point to one natural Portuguese
  sentence: say "(a un amico)" or "(formale)" when tu or o senhor would
  both fit.
- `ex2:` five sentences with one to three [blanks] of one or two words
  each, with `it:` the plain Italian sentence (never a hint or a riddle).
  Each blank has only one right answer given the Italian. Never blank a
  word the Italian cannot tell from a near-synonym or a second correct
  form: tu / você / o senhor unless the Italian settles it; embora / ainda
  que / se bem que; porque / pois / visto que / já que / uma vez que; mas /
  porém / contudo / no entanto / todavia; portanto / por isso / por
  conseguinte; talvez / se calhar (and their moods); ter de / ter que; o
  qual / que after a preposition; the conditional and the imperfect of
  speech (compraria / comprava); the mais-que-perfeito simples and composto
  (fizera / tinha feito); ir + infinitive and the future; a pronoun before
  or after the verb where both are heard. Blank another word of the
  sentence instead.
- Revision lessons (7, 14 ... 70): `kind: revision`, no `dialogue:`;
  `notes.it:` a few lines of encouragement, then the plan's numbered
  sections with tables (`| ... |` rows as in
  work/nl/it/perfectionnement/007.txt) and examples taken from the week's
  texts, copied from the final lesson files; every table row has the same
  shape, one form per cell; `ex1:` and `ex2:` hold the practice (five +
  five), plain natural sentences, not puzzles that cram two points
  together.
- `aside.it:` only where the plan says (lesson 49).
- Every note starts on its own line ("1. ..."). Free text is never
  hard-wrapped: each note, each line of the revision introduction and the
  aside are one line each; only table rows and the expression list take one
  line per row.

## Pronunciation: figure_pt.py only through --say

Never run work/tools/figure_pt.py on a lesson file of this course (with or
without --write). It is written for Foundation: on a file it adds
`numeral.pron.it:` and pron lines to every B2 lesson and none to C1 ones,
and counts "new words" against the wrong lessons. If a `pron.it:` or
`numeral.pron.it:` line is in one of your files, delete it.

A note quotes a figured form only for a word that is new and hard (a name,
a word of Mirandese or creole the plan names) or where the sound is the
point: a stress or vowel that decides the meaning (está / esta, pôde /
pode, falámos / falamos, the homophones of lesson 41), the elision of
lesson 34. Get it with
`python3 -I work/tools/figure_pt.py --say "word"` and copy its output
exactly, with the key's signs (the stressed syllable between asterisks, ë,
', ⁿ, sh, j, gli, gn). A one-syllable word never carries asterisks. If the
output looks wrong (it reads the spelling, not a foreign name's own
language), leave the figure out and list the word in your report. Never
figure a sound by hand. The sound of another variety (Brazil, the north)
is described in Italian words, never with an invented sign.

## Rules

Content and facts
- Everything original. Real places, people and history: only
  well-established facts; when unsure, leave it out. Legends are told as
  legends ("reza a lenda", "conta-se que", "segundo a tradição"; in the
  Italian "secondo la leggenda", "si racconta"). Quote only titles or a few
  words of public-domain works, and only the quotations the plan gives
  (Camões, Eça, Martim Codax, Pessoa's words on Vieira); never a line of
  Saramago, Sophia, Mia Couto or any author who died after 1955. Describe a
  real artwork or building only as it is.
- Facts in the plan were checked: keep them. If you change or drop one, say
  so in the report with the reason; never replace a true fact with a guess,
  and never add a date, number or name you are not sure of. A date you are
  not sure of to the year is given by decade ("nos anos sessenta"). Things
  that may change are written so they stay true ("há mais de um século",
  "tradicionalmente"); use the current name of a museum or institution.
  History and status facts need their exact stages (Madeira: an autonomous
  region since 1976; Cabo Verde: independent since 1975). Facts with dates
  must match the real gap ("anos depois").
- Satire may exaggerate habits, but never presents an illegal habit as
  normal today, and never mocks a group unkindly (the Alentejo jokes of
  lesson 41 are told with affection).
- No guesses about people's habits ("molti portoghesi lo fanno ogni
  giorno"): say what is true of the thing itself.

Portuguese
- European Portuguese as Lisbon speaks and writes it today, spelled by the
  1990 agreement as Portugal applies it (ação, ótimo, receção, elétrico,
  but facto, contacto; hei de without a hyphen; days and months in small
  letters). Natural Portuguese, nothing a Lisboeta would find odd or
  Brazilian. Ongoing action is estar a + infinitive, never the gerund
  (except where the plan names a Brazilian or southern form). European
  words: autocarro, comboio, telemóvel, pequeno-almoço, casa de banho,
  sumo, ecrã, rapariga, miúdo, fixe. Every Portuguese sentence must make
  sense in context as a native reader would read it.
- Pronouns: after the verb with a hyphen in plain affirmative sentences
  (chamo-me, dá-mo, vi-os); before the verb after não, nunca, já, também,
  só, ainda, sempre, que, quem, onde, porque, todos, alguém, ninguém, and in
  questions with a question word; the spelling changes (comprá-lo, fê-lo,
  dão-no). Mesoclisis (dir-lhe-ei) only in formal writing, where the plan
  asks. Possessives follow who speaks: when B says "a tua mãe" to A, A
  answers about "a minha mãe"; check every meu / teu / seu and dele / dela
  against the speaker.
- Place names keep the article the text gives them (o Porto, no Porto; a
  Madeira, na Madeira; à Nazaré; em Lisboa, em Braga, de Portugal) in every
  line.
- Other varieties only in the portraits about them (Trás-os-Montes 11,
  Cabo Verde 37, Porto 43, Brasil 50, Galiza 55) and in notes that name
  them: there the narrator still writes the Portuguese of Portugal, and
  each word or form of the variety is quoted, named ("in Brasile si dice
  ...", "a Porto ...", "in galiziano ...") and given its Lisbon equivalent.
  A word of one city or region is presented as that, never as "northern" or
  "Brazilian" in general, and never as standard. Mirandese, Cape Verdean
  creole and Galician are languages of their own, never "dialects of
  Portuguese"; spell their words correctly or leave them out.
- Address: o senhor / a senhora (with the verb in the third person) to
  strangers, older people, in shops and offices; the name or the title
  with the third person (a Dona Fernanda quer?); tu among friends, family,
  colleagues, young people; você only where the plan puts it, and never as
  the polite form. One form per speaker through the lesson, unless the plan
  makes the shift the point (lesson 29); keep it the same between two
  people for the whole scene. A note says which when Italian cannot show
  it. In Italian use lei / tu to match.
- The Portuguese lines never contain an Italian or English word, not even
  in quotes ("um palavrão é uma parolaccia" is wrong): explain in
  Portuguese inside the text, and put the Italian only in the `it:` line
  and the notes. The exceptions are the anglicisms of lesson 52, quoted and
  named as such, and loanwords that are standard Portuguese (pizza,
  futebol, golo, wi-fi).
- Idioms and fixed phrases: only ones you are sure exist in the Portuguese
  of Portugal, in their real shape and with their own verb (dar o braço a
  torcer, pôr os pontos nos ii, ficar em águas de bacalhau, cair que nem um
  patinho; check every idiom's full form, not only its nouns), used in
  their real sense; explain the real sense first (dar graxa = adulare),
  then the literal image, and give a word's origin only if it is right.
  Reflexive idioms keep their pronoun (meter-se em sarilhos: meteu-se em
  sarilhos; pôr-se a pau: põe-te a pau). If the scene does not fit the
  sense, change the scene; if you are not sure a phrase is said that way,
  write a plainer sentence. A note's examples must be idiomatic Portuguese:
  if unsure, use the lesson's own sentence. Mark familiar words as
  familiar; no swear words.
- Grammar claims must be exact; do not overstate a rule ("sempre", "mai")
  when usage varies: say what is usual and what is also heard; if a rule has
  exceptions or you are not sure, describe only the example in the text. A
  note explains the construction as it is, and every example in a rule must
  obey the rule. Keep the truths Foundation taught: ser for what something
  is, estar for how or where it is now, ficar for where a place is and for
  a change; de / em / a + article contract (do, na, ao, à, pelo, num), not
  before most city and country names; the perfeito simples for a finished
  action where Italian uses the passato prossimo (ontem comi), and tenho
  comido only for what has been going on lately ("ultimamente", never "ho
  mangiato": translate tens trabalhado muito? as "lavori molto,
  ultimamente?"); achar que + indicative; the future subjunctive after
  quando, se, enquanto, logo que, quem, o que for what may happen (quando
  chegares, se quiseres), never the future indicative; the personal
  infinitive (para fazermos, antes de eles chegarem); se + imperfect
  subjunctive with the conditional or, in speech, the imperfect (se
  tivesse tempo, ia); haver impersonal in the singular (havia muitas
  pessoas, houve problemas); a gente with the third person singular; cujo
  agrees with what follows (o senhor cujas filhas); the second person of
  the perfeito without -s (fizeste).
- Irregular forms you are not sure of: check them in Foundation or use
  another verb (pôr → pus, pôs, puseram; trazer → trouxe; caber → coube;
  requerer → requeiro; ver → viram, vir → vieram; haver de → hão de).
- "Não precisavas de ter + participio" and "escusavas de + infinito" are
  "non c'era bisogno che tu ...", never "non avresti dovuto" (that is
  devias ter + participle); "podias ter" is "avresti potuto".

Italian
- Natural Italian, tu to the learner ("ricorda", "nota", "fai
  attenzione"), never lei or voi to the learner. No English words in
  Italian text. Italian prose stays Italian: quote a Portuguese word as an
  example, never use it as an Italian word ("ha preso l'autobus", not "ha
  preso l'autocarro"); notes never contain a Portuguese sentence that
  explains ("lê em voz alta" is wrong).
- Italian lines translate the Portuguese line, nothing more and nothing
  less, as natural Italian ("Qual è il suo segreto?", never "il segreto di
  lui"); the translation of one word stays the same in the text, notes and
  exercises of a lesson.
- Italian grammar: the congiuntivo where Italian wants it (penso che sia,
  sebbene fosse, prima che arrivi, affinché tu possa, sembra che abbia, è
  possibile che venga); se + congiuntivo imperfetto + condizionale (se
  avessi tempo, verrei), never "se avrei". Gender and number agree with the
  Italian word, never with the Portuguese one (a ponte is "il ponte", o
  leite "il latte", a viagem "il viaggio").
- Names: "il Portogallo"; in Italian lines and notes the Italian name of a
  place where there is one (Lisbona, le Azzorre, Madera, Capo Verde, il
  Brasile, la Galizia, il Mozambico, Siviglia, il Tago), otherwise the
  Portuguese one (Porto, Braga, Coimbra, Guimarães, il Minho, il Douro,
  Trás-os-Montes, l'Algarve, l'Alentejo); in Portuguese lines the
  Portuguese name (Roma, Milão, Florença, Veneza).
- In Italian text the earlier course is "Fondamenti", never "Foundation";
  this course is "questo corso". The active wave is "il secondo giro", as
  Fondamenti calls it (lesson 49).

References
- Back references: "(Fondamenti, lezione N)" or "(Fondamenti, lezione N:
  word)" where N is the Foundation lesson whose DIALOGUE first has that
  word or form. Find it with
  `python3 -I work/tools/first_seen.py work/pt/it/foundation 'regex'`
  (a word only in notes or culture does not count). For a grammar point, N
  is the lesson whose note explains it: the Foundation plan names it;
  open the lesson and check the note says it. If the Foundation lesson the
  plan names is not written yet, give no number and say so in the report.
- "(lezione N)" alone means this course; use it for earlier lessons of this
  course (check with first_seen.py on work/pt/it/perfectionnement) and,
  sparingly, for later ones the plan names. A bracket names one course
  only: "(Fondamenti, lezione 72)" and "(lezione 3, nota 8)" go in separate
  brackets; references in brackets only. Every "frase N", "nota N" and
  "lezione N, nota M" must point at the right sentence or note: open it and
  count. Never put a reference next to a word that note does not contain;
  if no earlier note says it, give no reference. Every reference to "ieri",
  "la settimana prossima" or another lesson fits the course order: lesson N
  is read after lesson N − 1; no time span the course cannot keep.

Texts that hold together
- Dialogues hold together line by line: each line answers the one before
  it, nobody asks what they have just said or been told, nobody repeats a
  question or a request already settled, and a speaker knows only what
  their role knows. A speaker who has just given in does not argue again
  two lines later; nobody asks a question their next line makes pointless,
  or for something the scene has ruled out. One speaker per line; in a
  two-person dialogue the lines alternate (merge two lines of one speaker
  into one); nobody asks and answers in the same line. A short answer
  ("Acho que sim", "Pois") answers a question, never a statement. One
  speaker never repeats the other's last sentence as an answer, and never
  contradicts an earlier line of their own. No dash at the start of a
  dialogue line, no stage directions inside it. A sentence starting with
  "Isso", "Isto" or "O que" refers to the line just before: when you add a
  line, check the next one still points at the right thing. Read the
  dialogue aloud as two people before you write the notes.
- A story keeps its own facts straight from line to line: one tense frame
  (a story in the present stays in the present, one in the past in the
  past), the same person does the same thing, places, days, times, clocks,
  amounts and means of transport stay put and add up; who pays whom, who
  knows what, what is already true at the start (a phone on silent cannot
  ring). A history or biography keeps the past (perfeito for events,
  imperfeito for background) and the present only for what is still true
  today; never slip into the historical present halfway.
- A scene has one place, and every object in it belongs there.
- The twist must follow from the whole text and pay off its premise; the
  reader sees it at once, not a muddle of two readings. A first-person
  twist never contradicts what the narrator said earlier: plant the clue.
  The last line is the last line: nothing after it, and no earlier line
  gives it away. It states the twist cleanly, not a summary of what the
  reader knows. A satire's last line is literal enough to be understood. A
  comparison compares two different things; "outra obra de" only after the
  first work is named. "Mas" joins two things that really contrast;
  "portanto", "por isso", "ou seja" follow from the line just before. A
  line does not say the same word twice for nothing.
- No recurring characters: a name used in an earlier lesson is another
  person; never write "lo conosci già (lezione N)" about a character; never
  the same name for two people in one week.
- A word lesson may be a list of idioms, but each line still makes sense on
  its own.
- Verse (lesson 34): write the lines in order and count each aloud, the
  Portuguese way (up to the last stressed syllable, vowels joined across
  words); every line is a full sentence or a clean fragment, grammatical
  before it is metrical; rhymes really rhyme (a rhyme word is changed,
  never the grammar); a capital letter only after a full stop.

Notes and exercises
- A note explains only what is in its own sentence: no stray words from
  elsewhere. It never claims something about another text without
  rereading it, never invents a contrast that is not there ("non
  confonderlo con ..." when nobody would), and explains the language of the
  line, not the joke. Any count a note states (seven idioms, three verbs)
  is true: count it.
- Notes never mention the plan, the brief or "il gag del piano", and make
  no remarks about the lesson itself or about writing it: the learner never
  sees the plan. Write "la battuta", "il finale".
- Exercise sentences are small scenes, logical on their own, things a
  person would say (never a reply with nothing before it), made of words
  the learner has met (Foundation and this course so far, plus the lesson's
  own); they restate the lesson's facts exactly (the same person does the
  same thing; a claim about a group holds for every member); none copies a
  line whose joke needs the scene, or quotes a line that was later cut or
  changed.
- After changing a line, grep the notes, the exercises and the revision
  tables for every fragment quoted from it.
- Never leave working notes to yourself in a lesson file ("(Note: ...)",
  "verificare", "fix", "?", an alternative in brackets). A lesson file
  contains only the lesson.
- From lesson 50 the course is C1 and the active wave runs: do not describe
  how the app shows it beyond what lesson 49's aside says.

Rules added after each reviewed week go at the end of this file, under
"Rules added after week N"; the newest are the ones most often broken.

## Checks before you finish

- `target/release/marea --check work/pt/it/perfectionnement/NNN.txt`
  prints ok with no problem for each file.
- `python3 -I work/tools/progression.py . pt/it perfectionnement 1 N` (N
  your last lesson), then grep its output for "not met" (it never prints
  "unmet"). The tool knows only this course's texts, so it also lists
  Foundation words: check each listed word with
  `python3 -I work/tools/first_seen.py work/pt/it/foundation '\bword\b'`
  (an inflected form of a verb Foundation has is met). A word found in
  neither course is replaced, unless it is in your lesson's own text.
- `python3 -I work/tools/extra_checks.py work/pt/it/perfectionnement/*.txt`
  reports no repeated title (the revision lessons' "Revisão" excepted)
  and no dialogue line repeated in another lesson.
- No `pron.it:` or `numeral.pron.it:` line in any file.
- Every "(Fondamenti, lezione N)" verified with first_seen.py; every
  "(lezione N, nota M)", "frase N" and "nota N" opened and counted.
- Search your files for "nota:", "note:", "actually", "fix", "TODO", for
  any English, for Italian inside Portuguese lines and for Brazilian forms
  the lesson does not name, and remove them.
- Reread every lesson once against this brief: the text coherent line by
  line, the twist works and the notes explain its language correctly,
  natural European Portuguese, natural Italian (congiuntivo, agreement, "il
  Portogallo"), one answer per blank, no variety's word unlabelled, no
  doubtful fact, every count true, notes not hard-wrapped.
- Touch nothing but your own lesson files. No git, no cargo. The commands
  you may run besides reading files and grep: the checker, progression.py,
  extra_checks.py, first_seen.py and figure_pt.py --say above.

Report briefly: per lesson items, words, notes; checker output; the "not
met" words and what you did; facts you were unsure of and what you did with
them; any word figure_pt.py --say figured wrongly; any choice the plan did
not settle; anything in the plan you think is wrong (quote it, do not
change it).

## Rules added after week 1

- Notes go in the order of the text: note 1 explains the earliest sentence,
  the last note the latest one. Renumber after reordering, and recount every
  "frase N".
- Each Italian line translates its own Portuguese line: "Vais encontrar" is
  "troverai", not "imparerai"; "Vais passear" is "viaggerai", not "ti
  porterò". Literal glosses in brackets are Italian words only, never a
  Portuguese word ("le dava modo", not "le dava jeito").
- A word the plan's Focus names must appear in a text line of the lesson in
  its real sense, not only in a note or an exercise (há bocado, ainda
  agora). Ainda agora is "proprio poco fa", never "ancora adesso" (that is
  ainda hoje). Logo next to a verb is "subito" (fui logo, diz logo); in
  greetings and with parts of the day it is "più tardi, oggi stesso" (até
  logo, logo à noite): never "logo à tarde" inside a past story.
- A story's facts never undo each other: an object given up as lost is not
  printed, then found; a promise in lesson 2 ("quando chegares à lição 50,
  já terás passado por ...") names only places the course portrays before
  lesson 50.
- A dialogue twist stays hidden: never show the reader the secret actions
  (two payments) before the last line reveals them; plant only the clue
  (each speaker leaves the room once).
- Keep the plan's phrases when they are real European Portuguese (não há cá
  disso, dar o litro, dar barraca are all real); drop only what you cannot
  place, and say so.
- No Brazilian expressions in Lisbon text or notes: "dar um jeito" is
  Brazilian (European: arranjar maneira).
- Pronoun placement in exercises: a sentence-initial adverb such as ontem or
  ao sair does not pull the pronoun before the verb (ontem deixei-lho); an
  imperative takes it after (dá-lho, "daglielo", never "glielo darai").
- Never overstate a rule ("mai dar conta que"); say what is usual.
- The revision lesson copies its examples from the final text of lessons
  1–6, with the right sentence numbers; its section titles and text are in
  Italian only (no "Practice", no "blanks").

## Rules added after week 2

- Write the plan's size: the heading's line count is the target (± 2). A
  word lesson uses every idiom the plan lists in its text, unless the plan
  says "back reference only"; a short text that drops idioms is not done.
- One tense frame: a story told in the past stays in the past; put a
  present-tense thought in quotes ("o Duarte dizia: «Quando souber ...»").
  A past habit (costumava) needs a time anchor when the frame is the
  present ("já em novo costumava ...").
- Every sentence must make literal sense: "a cozinha e o quarto cabem numa
  só cadeira" does not; the last line must not repeat a question just
  asked; nobody answers a question with the same question.
- Pronoun placement: a sentence starting with its subject keeps the
  pronoun after the verb (uma lei de 1999 reconheceu-o; never "uma lei o
  reconheceu", which is Brazilian). Costumar + se: costuma comer-se.
- No Brazilian words in the Portuguese of Portugal: ruim (European: mau),
  garotada, "dar um jeito". A gente in Portugal means "noi" (a gente sabe
  = lo sappiamo), never "la gente" (as pessoas).
- A narrator keeps one form of address for the reader: tu (sabes) or the
  plural (sabem, precisarem), never both in one text.
- Grammar notes about a whole class must be true of the class: words in -ão
  are not "mostly masculine" (a lição, a estação, a mão); say "the
  augmentatives in -ão are masculine".
- A blank needs one answer: facílimo / facilíssimo, friíssimo / muito frio,
  nem / nem sequer all have two; blank another word.
- Facts about food and customs only as they really are (the alheira is
  made with bread and poultry; do not write "sem porco" as a rule).
- A joke on a word (Chaves / chaves) must be stated so that it works: say
  where the double meaning lies.

## Rules added after week 3

- Never invent a legend, a tradition or an anecdote about a real place or
  art ("reza a lenda que quem fotografa um azulejo volta a Lisboa", "conta-se
  que o pintor escondeu a assinatura"). "Reza a lenda", "conta-se que" and
  "consta que" introduce only stories that really circulate; otherwise
  state a documented fact plainly or leave it out.
- The plan's idioms are real unless you know otherwise: pôr-se a pau is
  European Portuguese ("stare in guardia"). Never drop an idiom only because
  you cannot confirm it; keep it and say so in the report.
- A story's timeline holds: a week of work does not start in March for a
  November party; a character cannot want to buy what another character has
  already ordered; a speaker who vouches for someone must not be vouching
  for the person who just broke the secret.
- Events in the order they happen: a neighbour cannot comment on socks
  before they appear.
- In a news bulletin, two items about sport must not contradict each other
  (a match won 2–1 is not also a draw); give each item its own match.
- Place names keep their article: a Régua, o Pinhão, o Porto.
- The subjunctive after a past main verb is imperfect: desmentiu que
  houvesse, never "desmentiu que haja".
- por + o = pelo, por + as = pelas: never write "per + o" in a note.
- When two verbs fit a blank with the same Italian (adianta / avança,
  começou / passou a), blank another word.
- A note explains the language of the line, never the joke itself ("la
  frase finale passa al tono ironico" is not a note).

## Rules added after week 4

- Labels in brackets are Italian and go only on the `it:` line or in a
  note: "(a un amico)", "(formale)". Never "(a um amigo)" or "(formale)"
  inside a Portuguese line.
- A scene's premise holds from the first line: a builder who has not yet
  seen the kitchen cannot quote a price; a couple who drive cannot take the
  bus to the airport two lines later; a customs question needs a border
  (a trip abroad).
- One speaker per dialogue item; in a narrated text, quotes from two people
  go in two items.
- Two lines must not contradict each other ("não pode ser só a luz" then
  "só pode ser o sol").
- Check the sense of a familiar idiom before glossing it: levar na cabeça
  is "rimetterci, pagarne le spese", not "una lavata di capo".
- A note never claims that Italian lacks what it has (Italian also moves
  adjectives: un grand'uomo / un uomo grande; say so).
- Keep the levar / trazer rule in every line of the lesson that teaches
  it: a customs officer in Lisbon asks "Traz alguma coisa a declarar?".
- Italian lines use Italian words: "il vestito", "l'ombrello", "città
  moresca", never vestido, ombrella, moura.
- The revision copies its examples from the final lessons, after every
  fix; it never quotes a line that was cut.

## Rules added after week 5

- Follow the plan's scene and its last line: when the plan says the twist
  comes from a character's mistake (Matteo says você by mistake), write
  that mistake; never move the twist earlier (Fernanda cannot offer the tu
  in line 7 if the last line is her offering it).
- The last line of the plan is the last line of the text: nothing after it
  (no next day, no extra coda).
- A poem in redondilha maior: count every line aloud up to its last
  stressed syllable, joining vowels across words, and write the count in
  your head before keeping the line; seven, every line. Rhymes must really
  rhyme (carro / autocarro, dizer / ver); dez / também does not.
- Lisbon usage first: pôr o despertador (not meter), o Funchal, no Porto
  Santo, a Régua. Never put a word of the course or of Italian (Fondamenti)
  inside a Portuguese line.
- Facts with institutions need the right one: in 1975 Sophia sat in the
  Assembleia Constituinte, not the Assembleia da República (from 1976).
- Italian: "la responsabile" or "il capo", never "la capo".


## Rules added after week 6

- Every item of the plan's content list goes in, in the plan's order where
  it is chronological, and the plan's last line is the last line. A list
  of facts the plan names (Padrão and Lagos museum, "Sodade", the
  candeias, a monte, anda lá) is a checklist: tick each one before you stop.
- Name the mais-que-perfeito correctly: metera, perdera are the simple
  form (mais-que-perfeito simples); tinha metido is the compound. Never
  write a hybrid such as "tinha metera".
- A note in Italian has no Portuguese grammar words (família, não, avere
  um papel, fuori da). Portuguese appears only as the quoted example.
- A note never contradicts itself or the facts: carregar does mean
  "caricare" too (carregar o telemóvel); say so instead of denying it.
  Don't invent false senses (escusar-se de is not "scusarsi"; logo depois
  is "subito dopo" for its own sake, not "because an adverb follows").
- A scene must work physically: who is speaking to whom, why a phone rings,
  which photo appears. Name characters so relations are clear (a grandson
  is not "o neto" of a woman called "a avó da Rita").
- Jokes: each joke has a set-up and a punchline that turns on the focus
  word; read it aloud and check it is funny and makes sense in Portuguese.
  Not one joke may depend on knowing the spelling in the narration only.
- Biographies: keep tradition and fact apart, but say it once; no
  moralising lines ("a história fica mais interessante quando...").
  Use the forms the Focus names (uma vez chegado, perdido o olho, tendo
  perdido, depois de + infinitive) in the text, not only in the notes.
- Os Lusíadas takes a plural verb (foram impressos). África has no article
  in Portugal (em África, de África). A Praia, the capital, has one.

## Rules added after week 7

- Count the characters in a scene and keep the count right ("os cinco", not
  "os quatro" with five speakers).
- Say nothing about a real book that you cannot check (no "everyone has
  similar names"); describe only what the plan states.
- Every discourse marker or connector the Focus names goes into the text
  (ou seja, ao contrário de, mas sim), used where it really fits; a note
  never claims a rule the text contradicts.
- A word lesson told as a story keeps one plot: one prankster, one victim,
  a clear sequence of days; no line of explanation inside the story (the
  origin of an idiom goes in the notes); the plan's last line ends it.
- Never "X é ilegal porque é clandestino": state the real cause.
- A back reference must point at the right course: lessons of this course
  are "lezione N"; only Foundation lessons are "Fondamenti, lezione N".
  Check that the Foundation lesson really contains what you cite.
- Italian notes: no Portuguese words outside quoted examples (ou, aqui,
  a frase, una coima): write "o", "qui", "la frase", "una coima".
- Fill the plan's length exactly; an 18-line plan is not 17 lines.

## Rules added after week 8

- The plan's last line is the last line of the dialogue, and the twist is
  not given away earlier (glasses "sem lentes" mentioned at line 9 kills a
  line-22 ending). No moralising or summary lines after it.
- Idioms in their real use: ver com bons olhos is "approve of", not "look
  kindly at an object"; fechar os olhos a is "turn a blind eye to". Write
  each idiom in a sentence a Lisbon speaker would really say.
- Never put a course reference such as "(lezione 1)" inside a Portuguese
  or Italian dialogue line; references go in the notes only.
- Grammar notes must match the text: if the text says "as cantam", the
  note may not explain "cantam-nas"; "podiam" is indicative imperfect, not
  subjunctive; não me dês is Portuguese, Brazil says não me dá.
- Reported speech and orders: use the forms the Focus names in the text
  (perguntou se eu sabia, disse que fosses, disse para ir, não sei porquê,
  o que in place of que in indirect questions).
- Lisbon: "Que palavra?" before a noun; anglicisms take the gender of the
  Portuguese word they replace (a call, like a chamada).
- In history, keep the Portuguese names in the Italian too (Pedro, Inês,
  Constança, Afonso IV), as with Cabral.

## Rules added after week 9

- A spelling error (à / há, hádem, há-de) cannot be heard: put it in a
  written message, never in speech; only spoken errors (fizestes,
  houveram, a gente vamos, menas) go in dialogue.
- Each connector with its real meaning: contudo, porém, todavia, no
  entanto oppose; portanto, por conseguinte conclude; isto é, ou seja
  explain; pois in writing gives a cause, after the clause. Never use
  contudo where nothing is contrasted.
- Short answers: pois não is "certo, prego" (and "mi dica" from a shop
  assistant), never "proprio no". Eu também answers an affirmative,
  nem eu a negative.
- One speaker per item, and every speaker named or clear; when two old men
  talk, alternate them and keep track of who says what.
- When the plan says "the colleagues describe her", they do, not she
  herself; the last line belongs to the plan.
- A proverb "of his own invention" must sound like a proverb: short,
  balanced, two halves (Avô com provérbio, neto sem exame).
- Back references the plan marks "only as a back reference" may appear,
  but the note must cite the Foundation lesson.
- Do not state pronunciation facts you are not sure of (open or closed e
  in a pair of words); leave them out.
