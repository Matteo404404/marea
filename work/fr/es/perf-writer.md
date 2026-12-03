# French for Spanish speakers, Perfectionnement: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "Perfectionnement" and
   "Checks". Where it says Italian, `it:`, `notes.it`, read Spanish, `es:`,
   `notes.es`; where it says English, read French.
2. METHOD.md section 2, work/PATTERNS.md section "Perfectionnement",
   content/FORMAT.md.
3. The plan: work/fr/es/perfectionnement.md (rules at the top, then your
   lessons). A "(note to the writer: ...)" in a block is part of the plan:
   follow it.
4. The models of a Perfectionnement lesson, in the same format:
   - with Spanish notes: work/vi/es/perfectionnement/001.txt (a word
     lesson), 004.txt (a portrait), 005.txt (a story), 007.txt (a revision
     lesson);
   - with a Romance language set against the learner's Romance language:
     work/pt/it/perfectionnement/001.txt, 004.txt, 007.txt (notes in
     Italian, headed "(frase N)").
   Their texts are Vietnamese and Portuguese: copy their layout, length and
   note style, never their content, jokes or images.
5. The approved lessons of this course: work/fr/es/perfectionnement/ from
   001.txt to the last one written; read all lessons of the previous week.
   Once week 1 is approved, these are your first models.
6. Foundation is known to the learner: work/fr/es/foundation/*.txt (100
   lessons, standard French of France, notes in the Spanish of Spain), its
   plan work/fr/es/foundation.md, which names the lesson that explains each
   grammar point, and its book content/fr/appendix-foundation.es.txt (the
   grammar the learner has, with its tables and index). Never teach again
   what Foundation taught: point back to it and go further. Its voice
   (short, plain, practical, set against Spanish) is the voice of your
   notes. Its brief work/fr/es/writer.md holds the rules of French and
   Spanish that also bind you (the ones that apply here are copied below).
7. The pronunciation key content/fr/pronunciation.md (section for Spanish
   readers), for the rare note that quotes a sound.

Never open the reference course books (the Assimil PDFs in ~/Downloads or
anywhere else). Everything you write is original.

Work one week (seven lessons) at a time, in order, never in parallel.

Files: work/fr/es/perfectionnement/NNN.txt, one lesson each, starting:

    course: fr
    stage: perfectionnement
    bases: es

    == N B2      (C1 from lesson 46)
    numeral: Première leçon
    title: ...
    title.es: ...

## The lesson

- `numeral:` the French ordinal + leçon, exactly as Foundation's lesson of
  the same number writes it: copy it from work/fr/es/foundation/NNN.txt
  (Première, Deuxième ... Vingt et unième, Vingt-deuxième ... Soixante et
  unième ... Soixante-dixième leçon). No `numeral.pron.es:`.
- `title:` a short French title (the plan's, or better); `title.es:` its
  Spanish (the plan gives it in brackets). Revision lessons: `kind:
  revision`, title "Révision", title.es "Repaso", as in Foundation.
- `dialogue:` the text, one item per numbered sentence or dialogue line:
  14–25 items (the plan's heading gives the size), 150–400 words, of the
  kind and with the ending the plan gives. Each item has `es:` with a free,
  natural Spanish translation; for an idiom, the Spanish meaning first,
  then the literal sense in brackets: «estaba de morros (hacía la
  cabeza)». No literal gloss when it is the same as the translation. No
  [square brackets]: they belong to Foundation's first months.
- No `pron.es:` lines, no `sounds.es:`, no culture section: culture lives in
  the text and the notes.
- `notes.es:` 8–15 notes, in the order of the text. Word lessons 15–30,
  almost all idioms; their last note is the expression list, one line
  each: "faire la queue (frase 3, nota 2)", with the right sentence and
  note numbers. Each note: the headword (the words of the text, exactly as
  the text has them) and "(frase N)", the meaning, the literal sense of an
  idiom, one to three short examples with translation, a family of related
  words or senses when useful, a contrast with Spanish when it teaches
  something, "recuerda" back references. A note does not say the same thing
  twice in two sentences. Number the notes 1, 2, 3 … with no gaps.
- `ex1:` five NEW sentences of 5–20 words to translate (never copies of text
  lines), each with `es:`; five different sentences, never one sentence
  twice with a word changed. From lesson 50 the learner rebuilds them from
  the Spanish, so the Spanish must point to one natural French sentence:
  say "(a un amigo)" or "(formal)" when tu or vous would both fit.
- `ex2:` five sentences with one to three [blanks] of one or two words
  each, with `es:` the plain Spanish sentence (never a hint or a riddle).
  Each blank has only one right answer given the Spanish. Never blank a
  word the Spanish cannot tell from a near-synonym or a second correct
  form: tu / vous unless the Spanish settles it (tú / usted); bien que /
  quoique; parce que / car / puisque / comme; mais / pourtant / cependant /
  toutefois / néanmoins; donc / alors / par conséquent / c'est pourquoi;
  après / ensuite / puis; se rappeler / se souvenir de; on / nous; ça /
  cela; si / tellement; dont / duquel; lequel / qui after a preposition for
  a person; the passé simple and the passé composé (Spanish has one
  pretérito for both); aller + infinitive and the future; the ne explétif
  (it is optional: never blank it, never blank the word after it alone).
  Blank another word of the sentence instead. Blanks keep French elision:
  "J'[y] pense", never "Je [y] pense".
- Revision lessons (7, 14 ... 70): `kind: revision`, no `dialogue:`;
  `notes.es:` a few lines of encouragement, then the plan's numbered
  sections with tables (`| ... |` rows as in
  work/vi/es/perfectionnement/007.txt) and examples taken from the week's
  texts, copied from the final lesson files with their lesson and sentence
  numbers; every table row has the same shape, one form per cell, never an
  exercise inside a table; `ex1:` and `ex2:` hold the practice (five +
  five), plain natural sentences, not puzzles that cram two points
  together. Section titles and text in Spanish only.
- `aside.es:` only where the plan says (lesson 49).
- Every note starts on its own line ("1. ..."). Free text is never
  hard-wrapped: each note, each line of the revision introduction and the
  aside are one line each; only table rows and the expression list take one
  line per row.
- Sections in this order: dialogue, notes.es, ex1, ex2, aside.es.

## Pronunciation: figure_fr.py only through --say

Never run work/tools/figure_fr.py on a lesson file of this course (with or
without --write). It is written for Foundation: on a file it adds
`numeral.pron.es:` and pron lines to every B2 lesson and none to C1 ones,
and counts "new words" against the wrong lessons. If a `pron.es:` or
`numeral.pron.es:` line is in one of your files, delete it.

A note quotes a figured form only for a word that is new and hard (a name
the plan gives: Montaigne, Proust, Ajaccio, Gorée) or where the sound is the
point (the homophones of lesson 41, the syllables of the verse of lesson
34, a regional sound the plan names). Get it with
`python3 -I work/tools/figure_fr.py --say "word"` and copy its output
exactly, with the key's signs (the stressed syllable between asterisks, ë,
è, O, ü, ø, œ, ⁿ, ‣, ‿, sh, ž). A one-syllable word never carries
asterisks. If the output looks wrong (it reads the spelling, and a foreign
or regional name may not follow it), leave the figure out and list the word
in your report. Never figure a sound by hand, and never compare a French
sound with a Latin American one: only with the Spanish of Spain.

## Rules

Content and facts
- Everything original. Real places, people and history: only
  well-established facts; when unsure, leave it out. Legends are told as
  legends ("selon la légende", "on raconte que", "dit-on"; in Spanish
  "según la leyenda", "se cuenta"). Quote only titles or a few words of
  public-domain works, and only the quotations the plan gives (La Fontaine,
  Montaigne's "Que sais-je ?", Voltaire's "il faut cultiver notre jardin",
  Proust's first sentence, an old song title); never a line of Camus, of
  Piaf's, Brel's or any modern song, of Pagnol, Senghor or any author who
  died less than seventy years ago. Describe a real artwork, film or
  building only as it is.
- Never invent a legend, a tradition or an anecdote about a real place,
  person or work ("on raconte que Monet ..."). "Selon la légende", "on
  raconte que" and "dit-on" introduce only stories that really circulate;
  otherwise state a documented fact plainly or leave it out. Keep tradition
  and fact apart, and say it once.
- Facts in the plan were checked: keep them. If you change or drop one, say
  so in the report with the reason; never replace a true fact with a guess,
  and never add a date, number or name you are not sure of. A date you are
  not sure of to the year is given by decade ("dans les années soixante").
  Things that may change are written so they stay true ("depuis plus d'un
  siècle", "traditionnellement"); use the current name of a museum or
  institution. Saints, records, "the first", "the only": only when the plan
  gives them. Facts with dates must match the real gap ("des années plus
  tard").
- Politics only as institutions: no party, no real politician of today, no
  opinion on a policy. Satire may exaggerate habits, but never presents an
  illegal habit as normal, and never mocks a group unkindly (Parisians,
  Belgians, Marseillais are teased with affection).
- No guesses about people's habits ("muchos franceses lo hacen cada día"):
  say what is true of the thing itself. Customs are customs, not "all the
  French".

French
- Standard French of France as it is spoken and written today, correct
  spelling with all its accents (s'il vous plaît, connaître, où, à, ça,
  août), natural, nothing a French reader would find odd: "je n'aime pas
  ça", not a bare "je n'aime pas"; natural French over a calque ("Il faut
  aussi que vous appeliez ...", not "Je vous serais aussi reconnaissante
  que vous appeliez ..."). Every French sentence must make sense in
  context as a native reader would read it.
- Belgian, Swiss, Québec and African French only in the portraits about
  them (37, 50, 55, 64) and in notes that name them: there the narrator
  still writes the French of France, and each word of the variety is
  quoted, named ("en Bélgica se dice ...", "en Quebec ...", "en Senegal
  ..."), and given its French of France. A word of one country or region is
  presented as that, never as standard. Regional words of France
  (chocolatine, le mas) likewise.
- Registers: written lines keep ne in the negation (je ne sais pas),
  except where the plan makes the familiar register the point (26, 52):
  there the familiar forms (c'est pas, j'sais pas, verlan, slang) go only
  in the familiar part, and a note marks them as familiar. Mark familiar
  words as familiar ("familiar"); no swear words beyond those the plan
  names.
- Address: vous (usted) to strangers, older people, in shops and offices,
  to most colleagues and to a boss; tu among friends, family, young people,
  children. One form per speaker through the lesson, unless the plan makes
  the shift the point (lesson 17); the same between two people for the
  whole scene. In Spanish use usted / tú to match; vous to several people is
  vosotros or ustedes as the situation asks. Possessives follow who speaks:
  when B says "ta mère" to A, A answers about "ma mère"; check every mon /
  ton / son and leur against the speaker.
- Place names keep the article and the preposition the text gives them (en
  Bretagne, dans le Finistère, au Québec, en Corse, à Ajaccio, au Havre) in
  every line.
- The French lines never contain a Spanish or English word, not even in
  quotes: explain in French inside the text, and put the Spanish only in the
  `es:` line and the notes. The exceptions are the anglicisms of lesson 52,
  quoted and named as such, and loanwords that are standard French (le
  week-end, le parking, le football). Never a course reference such as
  "(leçon 1)" inside a French or Spanish text line: references go in the
  notes only.
- Idioms and fixed phrases: only ones you are sure exist in the French of
  France, in their real shape and with their own verb (faire la sourde
  oreille, mettre les petits plats dans les grands, poser un lapin; check
  every idiom's full form, not only its nouns), used in their real sense;
  explain the real sense first, then the literal image, and give a word's
  origin only if it is right. Reflexive idioms keep their pronoun (se
  casser la tête: il s'est cassé la tête). The plan's idioms are real
  unless you know otherwise: never drop one only because you cannot
  confirm it; keep it and say so in the report. If the scene does not fit
  the sense, change the scene. A note's examples must be idiomatic French:
  if unsure, use the lesson's own sentence.
- Grammar claims must be exact; do not overstate a rule ("siempre",
  "nunca") when usage varies: say what is usual and what is also heard; if
  a rule has exceptions or you are not sure, describe only the example in
  the text. A note explains the construction as it is, and every example in
  a rule must obey the rule. Grammar notes are true French, not a Spanish
  mirror. Keep the truths Foundation taught: the subject pronoun never
  dropped; être covers ser and estar; ne ... pas around the verb and around
  the auxiliary; the partitive and de after a negation or a quantity; the
  article with general nouns; no personal a; the passé composé for both
  comí and he comido, with être for the verbs of moving and becoming and
  all reflexive verbs, agreeing with the subject, and with avoir agreeing
  only with a direct object placed before; si + present or imperfect, never
  si + future or conditional; quand + future where Spanish has the
  subjunctive; espérer que and après que + indicative; depuis + present for
  what still goes on; il y a + time for hace.
- And the points of this course, exactly: the subjunctive after feelings,
  judgements, will, doubt, fear and the conjunctions the plan names; after
  a superlative or le seul often, the indicative when it states a plain
  fact; je pense que + indicative, je ne pense pas que + subjunctive;
  after a past main verb French keeps the present subjunctive (je voulais
  qu'il vienne), where Spanish uses the imperfect subjunctive (quería que
  viniera); au cas où + conditional, never the subjunctive; the ne
  explétif is optional, negates nothing and is never translated; the
  concordance of tenses in reported speech (il a dit qu'il viendrait, qu'il
  était venu); the gerund en + -ant has the subject of the main verb; the
  present participle is invariable, the verbal adjective agrees and may be
  spelt differently (fatiguant / fatigant); the passé simple, the passé
  antérieur and the imparfait and plus-que-parfait du subjonctif are
  tenses to recognise in writing, never to put in speech; with reciprocal
  and reflexive verbs the participle agrees with se only when se is the
  direct object (ils se sont embrassés, ils se sont serré la main).
- Tenses mean what they say: the plus-que-parfait is for something done
  before another past moment. Irregular forms you are not sure of: check
  them in Foundation or use another verb.

Spanish
- The Spanish of Spain (castellano), natural and contemporary: tú / usted,
  vosotros, coche, ordenador, móvil, zumo, patata, coger, conducir,
  aparcar, piso, gafas. Tú to the learner ("recuerda", "fíjate"), never
  usted to the learner. No English words. The standard object pronoun:
  «míralo», not «mírale», for a man as direct object. In a family, people
  use tú with each other.
- Spanish prose stays Spanish: quote a French word as an example, never use
  it as a Spanish word ("ha cogido el metro", never "ha cogido le métro");
  notes never contain a French sentence that explains. French words quoted
  in Spanish keep their accents (à gauche). French place names inside
  Spanish sentences take their Spanish form where there is one (París,
  Bretaña, Marsella, Burdeos, Córcega, Bélgica, Bruselas, Lieja, Suiza,
  Ginebra, Lausana, Quebec, Montreal, Aviñón, el Ródano, el Garona,
  Normandía, Provenza, Estrasburgo, Ruan, Orleans; Lyon, Lille, Ajaccio,
  Dakar keep theirs); people of history keep their Spanish name where
  there is one (Juana de Arco, Luis XIV, Carlos VII). Spanish titles of
  works only as the plan gives them. Spanish words for French dishes take
  their Spanish spelling (crepes, cruasanes); the Spanish grammar terms are
  Spanish ("el partitivo", "el subjuntivo", "el gerundio").
- Spanish lines translate the French line, nothing more and nothing less,
  as natural Spanish: «hay que vaciar las cajas», not «hay cajas que
  vaciar»; quoted French is translated too («el 14 de julio»). The
  Spanish agrees with the French in gender, number and person; en with a
  count noun is plural in Spanish (j'en ai beaucoup = tengo muchos).
  parler à quelqu'un is «hablar con alguien». Spanish idioms where Spanish
  has one («¡mucha mierda!», «costar un ojo de la cara»), never a literal
  one. Short answers answer naturally («Mucho», not «Muy»). The
  translation of one word stays the same in the text, notes and exercises
  of a lesson, and the translation of a tense matches what the note
  teaches.
- Spanish grammar in the Spanish lines: the subjunctive where Spanish wants
  it (quería que vinieras, cuando hayas terminado, aunque llueva, en caso
  de que); si + imperfect subjunctive + conditional (si tuviera tiempo,
  iría), never "si tendría".
- In Spanish text the earlier course is "Fundamentos", never
  "Foundation"; this course is "este curso" (its name is Perfeccionamiento,
  as Fundamentos 100 calls it). The active wave is "la segunda oleada", as
  Fundamentos calls it (lessons 49 and 50).
- Notes say only true things about Spanish too, and never explain a word
  by a contrast with English. A note never claims that Spanish lacks what
  it has (Spanish also moves adjectives: un gran hombre / un hombre
  grande; say so).

References
- Back references: "(Fundamentos, lección N)" or "(Fundamentos, lección N:
  word)" where N is the Foundation lesson whose DIALOGUE first has that
  word or form. Find it with
  `python3 -I work/tools/first_seen.py work/fr/es/foundation 'regex'`
  (a word only in notes or culture does not count). For a grammar point, N
  is the lesson whose note explains it: the Foundation plan names it;
  open the lesson and check the note says it (the written lessons sometimes
  differ from the plan: the lesson file wins).
- "(lección N)" alone means this course; use it for earlier lessons of this
  course (check with first_seen.py on work/fr/es/perfectionnement) and,
  sparingly, for later ones the plan names; otherwise "más adelante" is
  enough. A bracket names one course only: "(Fundamentos, lección 92)" and
  "(lección 3, nota 8)" go in separate brackets; references in brackets
  only. Every "frase N", "nota N" and "lección N, nota M" must point at the
  right sentence or note: open it and count. Never put a reference next to
  a word that note does not contain; if no earlier note says it, give no
  reference. Every reference to "ayer", "la semana que viene" or another
  lesson fits the course order: lesson N is read after lesson N − 1; no
  time span the course cannot keep.

Texts that hold together
- Read the whole text as one scene before writing the notes: times, facts,
  amounts and places must agree from line to line, and each line answers
  the one before. Dialogues: nobody asks what they have just said or been
  told, nobody repeats a question or a request already settled, and a
  speaker knows only what their role knows; a speaker never contradicts an
  earlier line of their own and never says "I don't know" and then shows
  they knew. One speaker per line; in a two-person dialogue the lines
  alternate (when the plan gives one person two lines in a row, join them);
  nobody asks and answers in the same line; answers and their questions
  belong to two different speakers. A short answer ("Je crois", "Bien
  sûr") answers a question, never a statement. No narrator lines in a
  dialogue, no dash at the start of a line, no stage directions ("Elle
  mange.") inside it: the same speaker's words before and after go into one
  line. Count the people in a scene and keep the count right. Read the
  dialogue aloud as its speakers before you write the notes.
- Before writing a twist dialogue, mark each line A or B and check that the
  twist line falls to the right person (the plan names the speaker of the
  last line); add a short line to fix the turn order rather than give the
  twist to the wrong speaker.
- A story keeps its own facts straight from line to line: one tense frame (a
  story in the past stays in the passé composé / imparfait, or in the
  passé simple where the plan asks for a literary text; a present-tense
  thought goes in quotes), the same person does the same thing, places,
  days, times, amounts and means of transport stay put and add up; who
  pays whom, who knows what, what is already true at the start. A history
  or biography keeps the past and the present only for what is still true
  today; never slip into the historical present halfway. Events go in the
  order they happen.
- A scene has one place, and every object in it belongs there. A scene's
  premise holds from the first line; a scene must work physically (who is
  speaking to whom, why a phone rings). Never add a fact in a line only to
  explain the next line; let the speaker who realises it say it.
- The twist must follow from the whole text and pay off its premise; the
  reader sees it at once, not a muddle of two readings. A first-person
  twist never contradicts what the narrator said earlier: plant the clue
  the plan names, never the secret itself. The plan's last line is the last
  line: nothing after it (no next day, no coda, no moral or summary line),
  and no earlier line gives it away. Keep the plan's twist and its speaker,
  and keep every plan line that carries the joke's logic. When the plan's
  lines contradict each other, keep its beats and twist and fix the facts
  so the scene holds, and say so in the report. "Mais" joins two things
  that really contrast; "donc", "c'est pourquoi", "autrement dit" follow
  from the line just before. A line does not say the same word twice for
  nothing; two lines never contradict each other.
- No recurring characters: a name used in an earlier lesson is another
  person; never write "ya lo conoces (lección N)" about a character; never
  the same name for two people in one week. Name characters so relations
  are clear.
- A word lesson may be a list of idioms told as one story, but each line
  still makes sense on its own, the story keeps one plot, and no line of
  explanation sits inside the story (the origin of an idiom goes in the
  notes). It uses every idiom the plan lists in its text, unless the plan
  says "back reference only".
- Every item of the plan's content list goes in, in the plan's order where
  it is chronological: a list of facts the plan names is a checklist, tick
  each one before you stop. Every word or form the plan's Focus names
  appears in a text line of the lesson in its real sense, not only in a
  note or an exercise, and gets its note. Write the plan's size: the
  heading's line count is the target (± 1); a lesson may run one line over
  rather than lose a line that carries the joke.
- Verse (lesson 34): write the lines in order and count each aloud the
  French way (the e muet counts before a consonant, is elided before a
  vowel, does not count at the end of the line; mind the liaison), eight
  syllables, every line; every line is grammatical before it is metrical;
  rhymes really rhyme (a rhyme word is changed, never the grammar); a
  capital letter only after a full stop.
- Jokes: each joke has a set-up and a punchline that turns on the focus
  word; read it aloud and check it is funny and makes sense in French. A
  joke on a word (mer / mère / maire) must be stated so that it works: a
  note says where the double meaning lies. A spelling joke cannot be heard:
  put it in a written message, never in speech.

Notes and exercises
- A note explains only what is in its own sentence: no stray words from
  elsewhere. It never claims something about another text without
  rereading it, never invents a contrast that is not there ("no lo
  confundas con ..." when nobody would), never states that a French word
  means what the Spanish word means unless it does, and explains the
  language of the line, never the joke ("la broma está en ..." is not a
  note). Any count a note states (siete expresiones, tres verbos) is true:
  count it. Check a meaning claim against earlier lessons before writing
  "no es ...". A note never contradicts itself or the facts, and never
  invents a false sense.
- False friends are stated plainly and correctly, in both directions: what
  the French word means, and how French says what the Spanish look-alike
  means (molester = maltratar; molestar = déranger). Sensible is not a
  trap: it means sensible.
- Notes never mention the plan, the brief or "el gag del plan", and make no
  remarks about the lesson itself or about writing it ("el foco C1",
  "dato de manual"): the learner never sees the plan. Write "la broma", "el
  final".
- Notes are Spanish: French appears only in quoted examples and in the
  names of tenses Fundamentos keeps in French (passé composé,
  plus-que-parfait, passé simple, futur antérieur; and ne explétif, passé
  antérieur); the others have their Spanish names, as in Fundamentos (el
  imperfecto, el futuro, el condicional, el subjuntivo, el gerundio).
  Never a French word used as a Spanish one ("la phrase", "ou", "avec").
- Exercise sentences are small scenes, logical on their own, things a
  person would say (never a reply with nothing before it), made of words
  and forms the learner has met in a dialogue (Foundation and this course
  so far, plus the lesson's own); they restate the lesson's facts exactly
  (the same person does the same thing; a claim about a group holds for
  every member); none copies a line whose joke needs the scene, or quotes a
  line that was later cut or changed. Exercise sentences keep tu with tu
  and vous with vous. A blank is a word, never a number or a date.
- After changing a line, grep the notes, the exercises and the revision
  tables for every fragment quoted from it.
- Never leave working notes to yourself in a lesson file ("(Note: ...)",
  "verificar", "fix", "?", an alternative in brackets). A lesson file
  contains only the lesson.
- From lesson 50 the course is C1 and the active wave runs: do not describe
  how the app shows it beyond what lesson 49's aside says. The app runs the
  wave by itself: no other lesson needs a wave note.

## Rules carried over from the French Foundation weeks

These are the errors the Foundation writer made and the reviewer fixed
(work/fr/es/writer.md, "Rules added after week N"); the ones that still
apply hold here.

- Never cite a future lesson number in a note unless the plan schedules
  that exact step there; "más adelante" is enough (weeks 1, 2, 3).
- Pronunciation claims in notes must match the key and the tool: grand
  graⁿ but grande graⁿd; plus is plü in ne ... plus and non plus, plüs only
  when it means "más" alone; plainte keeps its t; viennent (vyèn) and
  vient (vyèⁿ) differ; the s of Strasbourg sounds z before b. Name the
  real cause of a sound, and check it with figure_fr.py --say (weeks 2, 7,
  9, 11, 13).
- Revision tables show only forms met in the lessons they cite, and every
  example exists in the lesson it cites, with the right number (weeks 3,
  4).
- Natural spoken French: "je n'aime pas ça", "tu vas au cinéma quand ?";
  natural Spanish: «hay que vaciar las cajas» (weeks 3, 4).
- Keep the plan's twist and its speaker; every point the plan's Focus
  lists gets its note (weeks 4, 6).
- Grammar notes must be true French, not a Spanish mirror: the superlative
  article agrees (le plus petit, la plus petite); with aimer the person is
  the subject (week 5).
- Read the whole text as one scene before writing: times and facts must
  agree; keep every plan line that carries the joke's logic; notes never
  explain the joke (week 6).
- No narrator lines in a dialogue; the Spanish line agrees with the French
  in gender and person; check a meaning claim against earlier lessons
  (le chef is also «el jefe»); lines move the scene forward (week 7).
- Culture facts must be right (the traditional gratin dauphinois has no
  cheese); if unsure of a fact, leave it out; «míralo», not «mírale»; the
  app runs the second wave by itself (week 8).
- When the plan's lines contradict each other, keep its beats and twist and
  fix the facts so the scene holds; parler à = «hablar con»; exercises use
  only forms already met in a dialogue; Spanish sounds are Spain's only
  (week 9).
- A text without speakers keeps one tense frame (a past event in the passé
  composé or the imparfait, or in the passé simple where the plan asks for
  a literary text); Spanish lines translate quoted French too (week 10).
- Mark each line A or B before writing a twist dialogue; stage directions
  are not lines; every line follows from the one before; natural Spanish
  short answers (week 11).
- Blanks keep elision (J'[y] pense); a twist must not be contradicted by an
  earlier line; en with a count noun is plural in Spanish; never refer to
  Latin American sounds (week 12).
- Natural French over a calque; one speaker per line in turn (join two
  lines the plan gives one person); Spanish lines use the Spanish idiom
  («¡mucha mierda!»), never a literal one (week 13).
- And from Foundation's standing rules: a French idea compared with a
  Spanish one must match what Spanish speakers know (the French déjeuner
  is lunch, a French café is a solo); a learner meets a false friend only
  in a scene that can happen in order (nobody judges a dish before it is
  served); a text without speakers tells events in the order they
  happened.

Rules added after each reviewed week go at the end of this file, under
"Rules added after week N"; the newest are the ones most often broken.

## Checks before you finish

- `target/release/marea --check work/fr/es/perfectionnement/NNN.txt`
  prints ok with no problem for each file.
- `python3 -I work/tools/progression.py . fr/es perfectionnement 1 N` (N
  your last lesson), then grep its output for "not met" (it never prints
  "unmet"). The tool knows only this course's texts, so it also lists
  Foundation words: check each listed word with
  `python3 -I work/tools/first_seen.py work/fr/es/foundation '\bword\b'`
  (an inflected form of a verb Foundation has is met). A word found in
  neither course is replaced, unless it is in your lesson's own text.
- `python3 -I work/tools/extra_checks.py work/fr/es/perfectionnement/*.txt`
  reports no repeated title (the revision lessons' "Révision" excepted)
  and no dialogue line repeated in another lesson.
- No `pron.es:`, `numeral.pron.es:`, `sounds.es:` or `culture.es:` line in
  any file.
- Every "(Fundamentos, lección N)" verified with first_seen.py and by
  opening the lesson; every "(lección N, nota M)", "frase N" and "nota N"
  opened and counted.
- Search your files for "nota:", "note:", "actually", "fix", "TODO", for
  any English, for Spanish inside French lines and for Belgian, Swiss,
  Québec or familiar forms the lesson does not name, and remove them.
- Reread every lesson once against this brief: the text coherent line by
  line, the twist works and the notes explain its language correctly,
  natural French of France, natural Spanish of Spain (subjunctive,
  agreement, Spanish place names), one answer per blank, no variety's word
  unlabelled, no doubtful fact, every count true, notes not hard-wrapped.
- Touch nothing but your own lesson files. No git, no cargo. The commands
  you may run besides reading files and grep: the checker, progression.py,
  extra_checks.py, first_seen.py and figure_fr.py --say above.

Report briefly: per lesson items, words, notes; checker output; the "not
met" words and what you did; facts you were unsure of and what you did with
them; any word figure_fr.py --say figured wrongly; any choice the plan did
not settle; anything in the plan you think is wrong (quote it, do not
change it).

## Rules added after week 1

- The plan's joke is the lesson's spine: if the plan says the guest answers "Merci" each time and goes hungry, he never says "je veux bien" or "volontiers"; those go in a note.
- Every sentence is complete and true: no broken sentences ("Anne de Bretagne a été deux fois reine de France, et, en 1532, l'année où…"); a fact out of order in time is wrong (1532 is after Anne's death).
- Nothing Spanish inside a French line: speaker notes such as "(a un amigo)" go at the end of the es line.
- Spanish lines are natural Spanish of Spain: «se corta el pelo en la peluquería», not «se hace cortar el pelo»; dishes keep their Spanish spelling (crepes).
- se donner la main is «ir de la mano»; «darse la mano» is se serrer la main.
- When you change a text line, update every note, table row and exercise that quotes it.

## Rules added after week 2

- dit-on goes after a clause ("…, dit-on") or becomes "on dit que" at its start; a sentence never begins with "Dit-on que", and Spanish notes say «se dice que», never "dit-on".
- Spanish keeps the indicative where Spanish grammar wants it, even when French has a subjunctive: «el más luminoso que he visitado», «el único que queda libre».
- Every sentence has a main verb: "C'est en 1895, l'année où…" is not a sentence.
- Spanish prepositions follow the Spanish verb: «interesarse por», so «el barrio por el que se interesan».
- A table example quotes the text word for word, from the lesson and sentence it cites.

## Rules added after week 3

- Never put invented headlines or stories in the mouth of a real newspaper, person or organisation: give the paper a generic name ("le grand quotidien du soir", "un journal du Nord") and keep the real names for true facts in a note.
- A demonstrative needs its antecedent: "Ce chant, écrit à Strasbourg…" cannot open a sentence about a song not yet named.
- An answer fits its question: to "Ça te dérange que…?" the yes-go-ahead answer is "Non, vas-y".
- "Moi aussi" only when the other person said the same thing.

## Rules added after week 4

- The plan's last line is the punchline: nothing earlier may soften or contradict it (a couple who "no longer speak" cannot smile across the table two lines before).
- A pronoun agrees with what it stands for: "Vous les vendez souvent, les lampes anciennes ?".
- Give Spain's idiom when Spain has one: tenir la chandelle = «hacer de sujetavelas».
- Spanish lines translate meaning, not French syntax: «Nada más abrir el pico, el queso cayó», not «Apenas hubo abierto el pico, cuando…».

## Rules added after week 5

- Every line answers the one before with sense: "passer son tour" cannot be answered with "she wanted to go unnoticed in the queue".
- A verse is a sentence or a clear image with its verb: "Le café brille : sa lumière." is broken; count the syllables again after any change.
- Works keep their Spanish titles in Spanish lines (El mito de Sísifo, La peste); people keep the name Spanish readers know (Pasquale Paoli).

## Rules added after week 6

- A text keeps its tense frame: in a passé simple story, "eut lieu", never a stray present ("a lieu", "dure").
- A joke needs its setup in the text: the Térieur pun opens with "Le professeur fait l'appel".
- In a meeting or dialogue each reply answers the line before (a door colour, not hooks, before "nous parlerons de la porte à la fin").
- Literal glosses in Spanish lines are short and marked "(literal: …)"; give Spain's idiom first («tiene la cabeza bien amueblada»).

## Rules added after week 7

- A table example is copied from its sentence, never shortened inside the quote marks with words removed from the middle: quote a continuous piece.

## Rules added after week 8

- A regional usage is stated for the region that has it (huitante: some Swiss cantons, not all of Romandy).
- Inside a past narration, concessives keep the past: "Quel que fût le sujet, il écrivait…".
- Each note starts on its own line; check that no "N." note runs on after another note's full stop.

## Rules added after week 9

- A Spanish "twin" of a French saying must really exist in Spain: «Grano a grano llena la gallina el buche», «tener carraspera»; never invent one.
- Keep the author and the narrator apart: the madeleine happens to the narrator in the novel, not to Proust.
