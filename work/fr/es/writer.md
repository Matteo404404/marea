# French for Spanish speakers, Foundation: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "How a Foundation lesson is
   built", "The revision lesson" and "Checks". Where it speaks of English and
   Italian, read French and Spanish: `es:`, `pron.es:`, `sounds.es`,
   `notes.es`, `culture.es`, `aside.es`; where it names figure_en.py and
   content/en/pronunciation.md, use the tool and key below.
2. METHOD.md section 1, content/FORMAT.md, work/PATTERNS.md.
3. The plan: work/fr/es/foundation.md (your lessons' blocks).
4. The pronunciation key: content/fr/pronunciation.md. Learn it: sounds
   lines and notes quote sounds with exactly its signs (*stress*, ë, è, O, ü,
   ø, œ, ⁿ, ‣, ‿, (ë), sh, ž, ñ, z, y, k, gu).
5. Every lesson already written in work/fr/es/foundation/ (all of them in
   the first weeks; later at least the two weeks before yours): reuse their
   words, point back to their notes, match their voice and format. Lessons
   001 and 002 are the model: same layout, same kind of notes, same
   Spanish.

Files: work/fr/es/foundation/NNN.txt, one lesson each, starting:

    course: fr
    stage: foundation
    bases: es

    == N A1
    numeral: Première leçon
    title: ...
    title.es: ...

## The lesson

- `numeral:` the French ordinal + leçon: Première leçon, Deuxième leçon,
  Troisième, Quatrième, Cinquième, Sixième, Septième, Huitième, Neuvième,
  Dixième, Onzième, Douzième, Treizième ... Dix-septième ... Vingtième
  leçon, Vingt et unième leçon, Vingt-deuxième ... Trentième, Trente et
  unième ... Quarantième, Cinquantième, Soixantième, Soixante-dixième,
  Soixante et onzième, Quatre-vingtième, Quatre-vingt-unième,
  Quatre-vingt-dixième, Quatre-vingt-onzième ... Centième leçon. The tool
  adds `numeral.pron.es:`.
- `title:` a short French title of the scene (the plan's); `title.es:` its
  Spanish. Revision lessons: title "Révision", title.es "Repaso".
- `dialogue:` one item per line of the plan's size, each with `es:`, a
  natural Spanish translation; where French builds the sentence
  differently, add the word-for-word sense in brackets, only where it
  teaches something: «Me llamo Claire.», «Yo soy Pablo (yo, es Pablo).»
- Address: vous (usted) to strangers, older people, in shops, offices and
  with most colleagues; tu among friends, family, young people, children.
  In Spanish use usted / tú to match, one form per speaker through the
  lesson; vous to several people is vosotros or ustedes as the situation
  asks.
- Numbers in dialogue lines of lessons 1–28 are written in words (vingt
  minutes, never 20 minutes): the tool does not figure digits.
- `pron.es:` never write it by hand. Run
  `python3 -I work/tools/figure_fr.py work/fr/es/foundation/NNN.txt --write`
  after the dialogue is final: it adds the numeral line and, in lessons
  1–28, the whole sentence; from lesson 29 only the new words. If it prints
  a "check" line, look at those words (plus, tous, vis, fils, est...): they
  are said two ways by meaning; correct that word in its pron line by hand
  only if the meaning in the line needs the other sound (ne ... plus → ply,
  plus = más alone → plüs; tous pronoun → tus, before a noun → tu), and list
  it in your report. Do not "correct" a figure only because it looks
  unusual: the tool follows the key (the e muet as ë or left out, no final
  consonants, liaison only where the key makes it).
- `sounds.es:` one to three points on a sound of this lesson compared with
  Spanish, quoting figured sounds with the key's signs (boⁿ*žu‣r*,
  vuz‿è‣t, fraⁿ*sè‣z*), in nearly every lesson of weeks 1–4, then when a
  sound is new or tricky. Copy a word's figure from its pron line, or run
  `python3 -I work/tools/figure_fr.py --say "word"`.
- `notes.es:` four to eight notes on words of the dialogue, in order, as
  BRIEF.md says. Explain ne ... pas, the partitive, c'est / il est, the
  passé composé and its auxiliary, y and en, the pronouns and the like
  simply and truly, compared with Spanish. Point back ("lo viste en la
  lección 3") and ahead ("lo verás en la lección de repaso").
- `ex1:` five items, `ex2:` five sentences (four in lessons 1–2) with
  [blanks], `culture.es:` and `aside.es:` as BRIEF.md and the plan say.
- Revision lessons: BRIEF.md "The revision lesson", in Spanish, with the
  plan's sections and full tables (verb tables, articles, pronouns,
  numbers...). The dialogue is a NEW little scene between two people about
  one situation, never a montage of the week's lines: no names or people
  from earlier lessons, one speaker per line, speakers alternate, the twist
  makes sense on its own and is the last line. Lessons 7, 14, 21 and 28 get
  pron.es on their dialogue too (the tool does it).

## Rules

- Standard French of France as people say it in Paris today, correct
  spelling with all its accents (s'il vous plaît, connaître, où, à, ça).
  French words: le portable, le petit-déjeuner / le déjeuner / le dîner,
  la voiture, le week-end, faire les courses, la fac; nothing Belgian,
  Swiss or Canadian unless a note names the country (septante, le dîner at
  noon). Every scene is set in France.
- The Spanish is the Spanish of Spain (castellano), natural and
  contemporary: tú / usted, vosotros, coche, ordenador, móvil, zumo,
  patata, coger, conducir, aparcar, piso, gafas. Tú to the learner
  ("recuerda", "fíjate"), never usted to the learner. No French words used
  as Spanish words in Spanish prose (quote them as examples: "ha cogido el
  metro", never "ha cogido le métro"); no English words where Spanish has
  one.
- Everything original. Never open the reference course books (they are kept
  outside the repository). Only well-established facts about France.
- Each lesson uses only words and forms met before plus the plan's new step.
  Check with `python3 -I work/tools/progression.py . fr/es foundation 1 N`
  and grep its output for "not met" (it never prints "unmet").
- Any count a note states is true; every "(lección N)" points to the lesson
  where the word first appears in a dialogue line; ex2 Spanish is a plain
  translation, never a riddle or a hint about the answer; no line
  contradicts another; one answer per blank (if tu and vous both fit, the
  Spanish must settle it with tú or usted, or the blank must avoid it).
- Names belong to one lesson; no continuing story, no recurring cast; never
  the same name for two people in one week.
- The punchline is the last line. Nothing comes after it, and no earlier
  line gives it away.
- Grammar truths to keep exact: the subject pronoun is never dropped
  (je suis, il pleut); être covers ser and estar (je suis fatigué, la gare
  est là-bas); ne ... pas around the verb, around the auxiliary in the
  passé composé (je n'ai pas vu), always written in dialogue lines (a note
  may say that everyday speech drops it); the partitive du, de
  la, de l', des where Spanish has no article, de after a negation (pas de
  lait) and after a quantity (beaucoup de); the article with general
  nouns (j'aime le café); no personal a (je vois Marie); à + le = au, à +
  les = aux, de + le = du, de + les = des; the passé composé for both
  Spanish comí and he comido, with être for the verbs of moving and
  becoming and all reflexive verbs, agreeing with the subject, and with
  avoir agreeing only with a direct object placed before; the imperfect
  for description and habit, as the Spanish imperfecto; si + present /
  imperfect, never si + future or conditional; quand + future where
  Spanish has the subjunctive; espérer que + indicative; depuis + present
  for what still goes on (j'habite ici depuis deux ans = vivo aquí desde
  hace dos años), il y a + time for hace; y and en, which Spanish lacks,
  only as the plan introduces them.
- Spanish traps to name when they come: attendre (esperar, never atender),
  quitter (dejar, irse de; quitar is enlever), rester (quedarse), sortir
  (salir) and salir (ensuciar), rentrer (volver a casa), la carte
  (tarjeta, mapa, carta del restaurante) against l'addition (la cuenta),
  embarrassé (incómodo; embarazada is enceinte), constipé (estreñido;
  constipado is enrhumé), large (ancho; largo is long), le bureau, le
  verre (vaso) against le vase, la journée, gentil (amable), le comédien,
  le magasin (tienda), le chef, ranger, demander (preguntar, pedir),
  déjeuner (almorzar), la fille. Sensible is not a trap: it means sensible.
  Genders that differ: le lait, le sel, le miel, le nez, le sang, la dent,
  la couleur, l'équipe (f.).
- Revision dialogues: a scene that makes sense line by line when read
  aloud, with a clear twist at the end. Never a string of the week's
  sentences.
- Revision tables: every example true and from the lesson cited.
- Spanish: "Francia", "París", "Lyon", "Burdeos", "Marsella", "Niza",
  "Estrasburgo", "Normandía", "Bretaña"; ex1 Spanish is plain and natural;
  ex1 French sentences natural.
- Facts in the plan are checked: if you change one, say so in the report
  with the reason; never replace a true fact with a guess, and never state
  a date, number or record you are not sure of: keep it general.
- Figured sounds quoted in notes follow the key exactly; copy a word's
  figure from its pron line.
- Free text is never hard-wrapped: each note, each sounds point, the
  culture paragraph and the aside are one line each.
- One speaker per dialogue line; tenses consistent inside a story told in
  the past. No Spanish or stage directions inside dialogue lines.

## Rules carried over from the Portuguese and Dutch weeks

These were learnt the hard way on earlier courses; they hold here.

- Revision scene: decide who the two people are and where, and keep it so
  for every line. A waiter who serves the coffee cannot then be a stranger
  who does not know the street: two customers at a counter, or two people
  in the street, keep it simple. Pick the place first, then use only what
  is in it.
- In a revision scene no speaker contradicts what they said earlier; read
  the scene once as each speaker. Each line answers the one before;
  nobody volunteers news out of nowhere; build the twist from questions and
  answers. The twist is not given away by an earlier line, it follows from
  what the scene set up with the same people, and nothing is impossible.
  If a line only fills time, cut it. Revision scenes stay short (8–16
  lines, as the plan gives): no line repeats a question already asked.
- Every example in a rule must obey the rule; check each example against
  its pron line before using it. A rule stated with examples holds for each
  example.
- Grammar notes say what the sentence really does. When unsure how to
  explain a form, say less, never something false. A note explains the
  construction as it is.
- Translations of one word stay the same in the dialogue, notes and
  exercises of a lesson.
- No guesses about people's habits in culture notes: say what is true of
  the thing itself. Describe a place only as far as you are sure.
- Do not hand-correct pron lines on a guess. If you think the tool is
  wrong, leave its line and name the word in your report. Never "fix" a
  pron line by dropping a word. From lesson 29 the pron lines give only new
  words: do not hand-edit them.
- Notes never invent a contrast that is not there. If a word means what it
  seems to mean, say so in a few words and move on. Never state that a
  French word means what the Spanish word means unless it does.
- Tables: every row has the same shape; never squeeze several numbers or
  forms into one cell. Never an exercise ("Completa: ...") inside a
  revision table.
- Possessives follow who is speaking: when B says "ta mère" to A, A answers
  about "ma mère". Check every mon / ton / son and leur against the speaker.
- Spanish translations read as natural Spanish, with the literal sense in
  brackets if it teaches something, never the literal sense as the
  translation itself. Translations of a tense match what the note teaches.
- ex1 items are five different sentences: never the same sentence twice
  with one word changed. An exercise sentence makes sense as a sentence. An
  exercise blank is a word, never a number or a date.
- Number notes 1, 2, 3 … with no gaps.
- A speaker never contradicts an earlier line of their own, never says
  "I don't know" and then reveals they knew. Answers fit their questions;
  answers and their questions belong to two different speakers.
- Place names keep the article the lesson gave them (au Havre, en
  Normandie, à Paris) in every later line.
- Notes say only true things about Spanish too.
- From lesson 50 the lessons are B1: longer lines, fewer notes on forms
  already met, more on expressions.
- Notes are about dialogue lines, in their order. Forms that only the
  exercises use go in one last note ("En los ejercicios encontrarás ...").
- A "(lección N)" is checked with
  `python3 -I work/tools/first_seen.py work/fr/es/foundation 'PATTERN'`
  before it is written; it names the lesson the quoted line is in.
- Never explain a word by a contrast with English.
- Never add a fact in a line only to explain the next line; let the speaker
  who realises it say it.
- Never put a Spanish word or a bracket inside a French line. A note never
  explains a phrase the text does not contain; after any change to a line,
  reread its note.
- Saints, records, "the first", "the only": only when certain. Origins and
  firsts are told as what is said (on dit que ...) unless certain.
- Text lessons (no speakers) keep to about 25 new words: cut names and
  details before adding them, and tell events in the order they happened.
- Tenses mean what they say: the plus-que-parfait is for something done
  before another past moment.
- A French idea compared with a Spanish one must match what Spanish
  speakers know (the French déjeuner is lunch, not breakfast; a French
  café is a solo).
- A learner meets a false friend only in a scene that can happen in order:
  nobody judges a dish before it is served.

## Commands you may run

- `python3 -I work/tools/figure_fr.py work/fr/es/foundation/NNN.txt --write`
  (and `--say "French words"` to see a figure)
- `target/release/marea --check work/fr/es/foundation/NNN.txt`
- `python3 -I work/tools/progression.py . fr/es foundation 1 N`
- `python3 -I work/tools/first_seen.py work/fr/es/foundation 'PATTERN'`

Strict limits: create or edit only your own lesson files. Never touch src/,
content/, work/tools/, the plan, this brief or any other file. Never run git
or cargo. Never open any PDF or reference course book.

## Checks before you finish

- Run figure_fr.py --write on each lesson (see above).
- `target/release/marea --check work/fr/es/foundation/NNN.txt` prints
  ok with no problem and no `gap:` line, for each file.
- `python3 -I work/tools/progression.py . fr/es foundation 1 N`: no "not
  met" exercise word, the new words within the plan's size.
- Reread each lesson: French natural and correct, the Spanish of Spain, the
  twist works, the notes true, one answer per blank, every reference right.

Report briefly: per lesson the lines and new words, the checker output, the
words the tool listed under "check" and what you did, the pron words you
think are wrong (not corrected), anything you were unsure of.

## Rules added after week 1

- French words quoted in Spanish keep their accents (à gauche, not "a gauche"); French place names inside Spanish sentences take their Spanish form (París, not Paris).
- Never promise a far-away lesson for a use ("llegará en la lección 50") unless the plan says so; cite only lessons that exist or the plan's explained step.

## Rules added after week 2

- Pronunciation claims in notes must match the key: grand graⁿ but grande graⁿd (the final consonant sounds in the feminine); j'ai is že, tu as is tü a.
- Spanish words for French dishes take their Spanish spelling in Spanish lines (crepes, cruasanes), and the Spanish grammar terms are Spanish ("el partitivo").
- No forward promise of a lesson for a sound or form unless the plan schedules it there.

## Rules added after week 3

- Never cite a future lesson number in a note unless the plan schedules that exact step there; "más adelante" is enough.
- Grammar tables show only forms met in lessons up to this one; leave out verbs that come later (week 3 put vendre, first met at 38).
- Natural spoken French: "je n'aime pas ça", not a bare "je n'aime pas"; "tu vas au cinéma quand ?" rather than "quand tu vas au cinéma ?".
- False friends are stated plainly and correctly: French salir means «ensuciar».
- A table example must exist in the lesson it cites (vingt ans is lesson 20, not deux ans).

## Rules added after week 4

- The plan's "seen" items are used in the dialogue as the plan writes them (lesquelles, elles vous plaisent, vous connaissez): a note says what it means and "lo veremos más adelante", without a lesson number. Do not replace them to avoid a form.
- Keep the plan's twist and its speaker: "Lui. Toujours." (the other player counts the points), not a new one.
- The revision revises the six lessons before it: its lines cite 22–27 in refs, use the week's grammar (on, -iss- verbs, vouloir/pouvoir/faire, qui/que, ce/celui), and never reuse the previous week's scene.
- Every point the plan lists under "Explained" gets its note (week 4 dropped the plural in -x in lesson 23).
- Spanish lines read as natural Spanish: "hay que vaciar las cajas", not "hay cajas que vaciar"; exercise sentences make sense on their own (not "Je dors ce soir").
- Cite the lesson where a word first appears (ce soir is lesson 8); check with first_seen.py.

## Rules added after week 5

- Grammar notes must be true French, not a Spanish mirror: the superlative article agrees (le plus petit, la plus petite); with aimer the person is the subject (papa aime les cadeaux), unlike «le gustan».
- Exercise sentences keep tu with tu and vous with vous: "Ne prends pas ça, papa", never "Ne prends pas ça, madame".
- The revision scene follows the plan's beats and its twist line; a "seen" form the plan puts in the twist (le vôtre) stays, with a note saying "lo veremos más adelante". The dialogue must hold together: no line that contradicts an earlier one.
- If figure_fr.py crashes on a word, report the word and go on with the next lesson; the reviewer fixes the tool.

## Rules added after week 6

- Read the whole dialogue as one scene before writing: times and facts must agree (she cannot wait twenty minutes and have arrived an hour ago), and each line answers the one before.
- Keep every plan line that carries the joke's logic ("Et vous avez mal où ?" "Nulle part."); a lesson may run one line over the plan's count rather than lose it.
- Notes never explain the joke ("la broma está en…"); they explain the French.
- Every "Explained" point of the plan gets its note, also when the form is not in the dialogue (the ne dropped in speech, the irregular participles pris, mis, bu, lu as a list).
- A word already met but said differently here (tous at the end, tus) gets a hand-written pron line with only that word: "pron.es: … tus".

## Rules added after week 7

- plus is said plü in "non plus" (tampoco) and in the negation (ne ... plus), plüs only when it means "más" at the end of a phrase (encore plus).
- No narrator lines in a dialogue ("Les volets s'ouvrent."): every line is spoken by one of the people.
- The Spanish line agrees with the French in gender and person (il doit être fatigué = debe de estar cansado).
- Check a meaning claim against earlier lessons before writing "no es…": le chef is also «el jefe» (lesson 33).
- The revision's lines move the scene forward: no line repeats what the line before just said.

## Rules added after week 8

- Sections come in this order in every lesson: dialogue, sounds.es, notes.es, ex1, ex2, culture.es, aside.es.
- Never copy pron lines by hand from a scratch run; if the tool crashes, report the word and leave the lesson without pron lines.
- Culture facts must be right: the traditional gratin dauphinois has no cheese. If unsure of a fact, leave it out.
- Spanish of Spain uses the standard object pronoun: «míralo», not «mírale», for a man as direct object.
- The app runs the second wave by itself (lesson n − 49 from lesson 50): lessons after 50 need no wave note.

## Rules added after week 9

- When the plan's lines contradict each other, keep its beats and twist and fix the facts so the scene holds (the night worker showers at 6:05 too, which is why "ça ne va pas marcher").
- Sound claims must be true: viennent (vyèn) and vient (vyèⁿ) do differ.
- parler à quelqu'un is «hablar con alguien» in Spanish lines: «¿has hablado con ella?», not «¿le has hablado?».
- Exercise sentences use only forms already met in a dialogue (te, me, not se before it is met).
- Spanish sounds are compared to Spain's Spanish only (no «ll porteña»).

## Rules added after week 10

- A text lesson keeps one tense frame: a past event is told in the passé composé or the imperfect, not in the present ("on a fêté", not "on fête").
- Spanish lines translate quoted French too («el 14 de julio», not «le 14 Juillet»).
- A revision runs to the plan's line count (13–15): add lines that use the week's forms (le mien, dont, the future, the imperfect) rather than stop at nine.
- If the figure tool reads a word wrong (Roman numerals, a silent final e), report it; the reviewer adds a FIX entry.

## Rules added after week 11

- Before writing a twist dialogue, mark each line A or B and check that the twist line falls to the right person (in 71 the lender says "je l'ai depuis des années", the borrower "Je sais"); add a short line ("Merci beaucoup !") to fix the turn order rather than give the twist to the wrong speaker.
- Stage directions ("She eats.") are not lines: the same speaker's words before and after go into one line.
- In a revision every line follows from the one before: a question like "Et il vous l'a rendue ?" needs the line that set it up ("Je la lui ai demandée hier").
- Spanish lines answer naturally: «Mucho», not «Muy», as a one-word answer to «¿Es cómodo?».
- Sound notes name the real cause: the s of Strasbourg sounds z before b, not between vowels.

## Rules added after week 12

- Exercise blanks keep French elision: "J'[y] pense", never "Je [y] pense".
- A revision twist must not be contradicted by an earlier line: if the cheeses are all gone, the speaker cannot say he will taste them later.
- en with a count noun is plural in Spanish: "j'en ai beaucoup" (cheeses) = «tengo muchos»; "vous en voulez un ?" = «¿quiere uno?».
- Never refer Spanish readers to Latin American sounds («la ll de Buenos Aires»): the French ž is the j of bonjour.

## Rules added after week 13

- A pron line belongs to the line above it: when you add or change a dialogue line, delete its old pron line and rerun the tool; never leave a pron line that does not match its words.
- Sound claims are checked against the key and the tool: plainte keeps its t (plèⁿt); concours keeps its r (only the s is silent).
- Natural French over a calque: "Il faut aussi que vous appeliez…", not "Je vous serais aussi reconnaissante que vous appeliez…".
- One speaker per line in turn: when the plan gives the same person two lines in a row, join them.
- The Spanish theatre wish is «¡mucha mierda!»; Spanish lines use the Spanish idiom, not a literal one.
