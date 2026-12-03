# French for Italian speakers, Foundation: adding the Italian side

The French Foundation course (100 lessons) was written for Spanish speakers.
Your job is to ADD the Italian side to existing lessons, so that an Italian
learner gets a course made for them. It is an adaptation, not a translation
of the Spanish: every note, sound point and culture paragraph is rethought
for an Italian reader. The French and the Spanish stay exactly as they are.

## Read first, in this order

1. content/FORMAT.md (the lesson format).
2. The key content/fr/pronunciation.md, section "## Per chi parla italiano
   (Italian readers)". Learn its signs: sounds lines and notes quote sounds
   with exactly these (*stress*, ë, e, è, O, ü, ø, œ, ⁿ, ‣, ‿, (ë), sc / sci
   / sc', ž, gn, gh, ss, z, y, k).
3. The models: work/fr/it/foundation/001.txt and 002.txt. Same layout, same
   kind of notes, same Italian.
4. Every lesson already finished in work/fr/it/foundation/ (at least the two
   weeks before yours): reuse their Italian words for the same French words,
   point back to their notes, match their voice.

Each file work/fr/it/foundation/NNN.txt already holds the whole lesson with
`bases: es it`; `target/release/marea --check FILE` lists what the Italian
side still lacks.

## What you add, and where

- `title.it:` right after `title.es:`. Revision lessons: "Ripasso".
- `it:` under every item of `dialogue:`, `ex1:` and `ex2:`, as the last
  line of the item (after `es:`, `pron.es:`, `refs:`).
- `sounds.it:` right after the `sounds.es:` block, `notes.it:` after
  `notes.es:`, `culture.it:` after `culture.es:`, `aside.it:` after
  `aside.es:`, each with a blank line before it. Add each one exactly when
  the Spanish has it.
- `pron.it:` and `numeral.pron.it:`: never by hand; the tool adds them
  (see "Figured pronunciation" for the one exception).
- Never touch `voices:`, `refs:`, `kind:`, the French lines, the
  `[blanks]` or any `es` line. Free text is never hard-wrapped: each
  note, sounds point, culture paragraph and aside is one line.

## Translations (`it:`)

- Made from the French, not from the Spanish. Natural, contemporary Italian
  of Italy, in the register of the French: tu → tu; vous to one person →
  Lei (È spagnolo? / Lei è spagnolo?, E Lei?); vous to several → voi. One
  form per speaker through the lesson.
- The word-for-word sense goes in brackets at most where the Spanish side
  has one, and only if Italian differs from the French: "Io sono Pablo (io,
  è Pablo)", "Lei è spagnolo (voi siete spagnolo)?"; bonjour needs none
  (buongiorno is bon + jour).
- Place names in their Italian form: Parigi, Lione, Marsiglia, Bordeaux,
  Nizza, Strasburgo, Tolosa, Normandia, Bretagna, Francia. Personal names
  stay as they are.
- A word keeps one translation in the dialogue, notes and exercises of a
  lesson (if the dialogue says "Lei è spagnolo?", so does ex2).
- `ex2` `it:` is the full Italian sentence, a plain translation. It must
  settle the one answer of each blank. Italian hides things French shows:
  adjectives in -e do not change (francese, inglese, grande), and the
  subject pronoun is usually left out. Then add the hint in brackets:
  "Sono francese (lo dice una donna)."
- No French words used as Italian words in Italian prose: "ha preso la
  metro", never "ha preso le métro"; quoted French words are examples and
  keep their accents.

## `sounds.it`

One to three points, the same French sounds as `sounds.es` and in the same
order, written for Italian ears and quoting figures with the key's Italian
signs (copy a word's figure from its `pron.it` line, or run
`python3 -I work/tools/figure_fr.py --base it --say "word"`). Compare with
Italian words, never Spanish ones. What Italians need:

- the stress on the last syllable, against the Italian penultimate (madame
  ma*dam*, not «màdame»); written accents (é, è, à) do not mark the stress;
- the letters not pronounced, and the consonant said clean at the end of a
  word, without the Italian support vowel (avec a*vèk*, not «avècche»);
  double letters said single (appelle a*pèl*, pomme pOm);
- u (ü, the u of Lombard and Piedmontese), eu (ø, œ), the e muet (ë), the
  nasal vowels (the n vanishes inside the vowel, unlike canto);
- e / è and o / O kept apart (les le, lait lè), even if the reader's own
  Italian does not separate them;
- ch (sc / sci / sc' as in scena, sciarpa) and j, ge (ž, the g of garage,
  never the g of giorno); the s between vowels as z (s sonora as in
  sbaglio, never the z of zio) against ss;
- the r in the throat ("r moscia"); liaison (‿) and elision (obligatory,
  wider than the Italian l').

## `notes.it`

Keep the French points of `notes.es`, in the same order and with the same
numbering where that makes sense, but rethink each note for an Italian:

- Drop or replace what is only about Spanish: ser / estar, Spanish false
  friends (embarazada, constipado, largo...), "como en español", personal
  a, Spanish usted, comparisons with Spanish words. Do not translate them.
- Spain and Spanish in a note become Italy and Italian only when the point
  still holds for Italian; otherwise rewrite the note. A dropped note
  leaves no gap: renumber 1, 2, 3...
- Where French and Italian agree, say so in a few words, so the learner
  trusts the likeness: "Qui francese e italiano vanno d'accordo". Never
  invent a contrast; never state an Italian fact you are not sure of.
- Add what Italians really get wrong, when the lesson's French shows it
  (list below).
- "(lezione N)" names the lesson where the quoted French first appears in a
  dialogue line: check it with grep on work/fr/it/foundation/*.txt before
  writing it. Keep the Spanish note's lesson numbers when the reference is
  the same.
- Grammar terms in Italian: il partitivo, il passé composé, l'ausiliare, il
  congiuntivo, la liaison, l'elisione.

### Italian contrasts to use (when the lesson reaches them)

- Subject pronoun always said (je suis, il pleut), unlike Italian.
- Lei vs vous: Italian courtesy uses the 3rd person singular, French the
  2nd plural (vous êtes = «voi siete», like the old courtesy voi of the
  South); votre = il Suo.
- ne ... pas: two words around the verb, around the auxiliary in the passé
  composé (je n'ai pas vu); ne pas together before an infinitive; speech
  drops the ne. Italian has only non.
- Partitive: du, de la, des = del, della, dei, but required where Italian
  can leave it out (je bois du café = bevo caffè / del caffè); de after a
  negation (pas de lait) and after a quantity (beaucoup de pain = molto
  pane).
- en and y work like ne and ci: j'en veux deux = ne voglio due, j'y vais =
  ci vado. But il y a (c'è, ci sono) is built with avoir.
- Possessives: mon livre = il mio libro (French never puts an article
  before the possessive); with a singular relative Italian also drops it
  (mon frère = mio fratello), with a plural it does not (mes frères = i
  miei fratelli). son / sa agree with the thing owned, like suo / sua;
  leur = loro.
- Passé composé: avoir and être as in Italian for most verbs, but être only
  with the verbs of moving and becoming (aller, venir, arriver, partir,
  entrer, sortir, monter, descendre, rester, tomber, naître, mourir,
  devenir, revenir, retourner) and all reflexive verbs. Avoir where Italian
  has essere: j'ai été (sono stato), ça m'a plu (mi è piaciuto), ça a coûté
  (è costato), ça a duré (è durato), il a plu (è piovuto). With avoir the
  participle agrees with a direct object placed before, as with Italian
  lo / la (je les ai vues = le ho viste), and also after que, where
  Italian does not (les photos que j'ai prises).
- Subjunctive: French uses it less. After je pense que, je crois que,
  j'espère que the indicative (penso che sia = je pense qu'il est); si +
  imparfait where Italian has se + congiuntivo (si j'avais = se avessi);
  il faut que, je veux que, bien que take the subjunctive as in Italian.
- c'est / il est: c'est + a noun with its article (c'est un ami), il est +
  an adjective or a bare job (il est médecin = è medico, as in Italian).
- il faut = bisogna, ci vuole (il faut du pain = ci vuole del pane).
- depuis + present = da + present (j'habite ici depuis deux ans = abito qui
  da due anni): they agree. il y a + time = fa.
- Genders that differ: the abstract nouns in -eur are feminine (la
  couleur, la fleur, la douleur, la chaleur, l'erreur) where Italian -ore is
  masculine (but le bonheur, le malheur, l'honneur; people in -eur, le
  vendeur, are masculine); la mer (il mare), la dent (il dente), le printemps (la
  primavera), l'été (m., l'estate f.), le dos (la schiena), le sable (la
  sabbia), le nuage (la nuvola), la cuillère (il cucchiaio).

### False friends for Italians (checked; use them when the word comes)

| French | means | not |
|---|---|---|
| la gare | la stazione | la gara (la course, la compétition) |
| le magasin | il negozio | il magazzino (l'entrepôt) |
| la cave | la cantina | la cava (la carrière) |
| la cantine | la mensa | la cantina (la cave) |
| la tasse | la tazza | la tassa (la taxe, l'impôt) |
| la bougie | la candela | la bugia (le mensonge) |
| le crayon | la matita | il pastello a cera |
| la tante | la zia | tante (beaucoup de) |
| les parents | i genitori (also i parenti) | only i parenti |
| la chambre | la camera da letto | any room (la pièce) |
| l'addition | il conto | l'addizione |
| la firme | la ditta | la firma (la signature) |
| fermer | chiudere | fermare (arrêter) |
| salir | sporcare | salire (monter) |
| entendre | sentire (udire) | intendere (vouloir dire, comprendre) |
| prétendre | sostenere, affermare | pretendere (exiger) |
| mais | ma | il mais (le maïs) |
| un coup de main | un aiuto, una mano | un colpo di mano |
| attendre | aspettare, the everyday verb | (attendere exists, but is formal) |

Agree, not false friends: la journée (la giornata, as jour / journée =
giorno / giornata), la caserne (la caserma), la confiture (la confettura, la
marmellata), rester (restare, rimanere), la salle (la sala; but la salle de
bains = il bagno). Say so briefly when they come. Any other false friend you
cite: be sure of both meanings, or leave it out.

## `culture.it` and `aside.it`

Adapted for an Italian reader, not word for word: the same facts about
France, compared with Italy where the comparison is true and useful (the
coffee at the counter costs less, as in Italy). Drop remarks centred on
Spain. Never invent a fact, a habit or a figure about France or Italy; when
unsure, leave the comparison out.

## Revision lessons (7, 14, 21 ...)

`notes.it` is the Italian version of the Spanish recap: same sections, same
tables with the same examples, Italian headings and an Italian meaning
column; figures in the tables with the key's Italian signs (aⁿsciaⁿ*te*,
o*ssi*), copied from `pron.it` lines or from `--say`. Spanish-only remarks
(ser / estar...) become the Italian point or go.

## Figured pronunciation (`pron.it`)

Run `python3 -I work/tools/figure_fr.py --base it work/fr/it/foundation/NNN.txt --write`
after the Italian side is in. It adds `numeral.pron.it` and, in lessons
1–28, the whole line; from lesson 29 only the new words. Then compare each
`pron.it` with the `pron.es` above it: they differ only by the Italian
signs (sh → sc / sci / sc', ñ → gn, gu → gh before e and i, a single s
between vowels → ss). Where `pron.es` holds a hand correction, copy it
into `pron.it` by hand with the Italian signs (the only hand-written pron
lines): tus for tous (lesson 16, 40), plü / plüs for plus (43, 45, 46, 78,
79, 83, 85, 87, 89, 100), other words changed by hand (58, 62, 86, 99). If the
tool and `pron.es` differ in any other way, leave the tool's line and name
the word in the report.

## Commands you may run

- `target/release/marea --check work/fr/it/foundation/NNN.txt`: it must
  print only "ok, 1 lessons" (no problem, no `gap:` line).
- `python3 -I work/tools/figure_fr.py --base it work/fr/it/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_fr.py --base it --say "French words"`
- grep and reading files.

Strict limits: edit only your own lesson files, and in them only the
Italian lines. Never touch src/, content/, work/tools/, this brief or any
other file. Never run git or cargo. Never open any PDF or reference course
book.

## Review checklist (writer before finishing; reviewer after)

1. The French, `voices:`, `refs:` and every `es` line are unchanged.
2. No Spanish left in any Italian line (no ¿ ¡, usted, vosotros, «como en
   español», Spanish words, Spanish city names).
3. Every note was rethought for an Italian: no Spanish-only contrast left;
   no "come in spagnolo".
4. Every false-friend claim is true in both languages; every "agree" claim
   too.
5. Every "(lezione N)" is true: the quoted French is in a dialogue line of
   lesson N, and not earlier.
6. Every figure quoted in sounds.it, notes.it and tables is in the Italian
   signs (no sh, ñ, gu before e / i) and matches the `pron.it` lines.
7. tu / Lei / voi as the French gives them, the same through the lesson;
   ex2 Italian settles each blank.
8. Italian natural and correct: accents (è, perché, più), apostrophes, no
   calques from the Spanish.
9. Culture and aside: no invented facts; comparisons with Italy true.
10. `--check` prints only "ok, 1 lessons"; the hand corrections of
    `pron.es` are mirrored.

## Report

Briefly, per lesson: the checker output; the notes you dropped, replaced or
added against `notes.es` (one line each, with the reason); the false
friends and Italian contrasts you used; the pron lines you corrected by
hand; anything you were unsure of (a fact, a translation, a figure).

## Rules added after week 1

- Say "Qui francese e italiano vanno d'accordo" only where a learner would expect a difference; never as a filler after every note.
- Spanish gustar notes become Italian piacere notes, not plain points: in Italian the thing liked is the subject (mi piace la Francia), in French the person is (j'aime la France). Same idea for other Spanish contrasts that Italian shares (seguir + gerund ≈ continuare a, etc.): keep the contrast when Italian has it too.
- Every grammar claim is checked against the French: cette is the feminine of ce, not "the feminine of questa"; never write impossible forms like "ne est pas" as if they were French.
- Do not carry over a Spanish ser/estar remark in disguise ("one verb also for the state of the moment"): Italian uses essere the same way, so just say it works as in Italian, or drop it.

## Rules added after week 2

- French names of places stay French inside Italian prose: place du Tertre, never "piazza du Tertre". Headings and labels inside notes are Italian ("I verbi in -er"), even where the Spanish side kept a French heading.
- Comparisons with Italy must be true for Italy: do not inherit the Spanish side's contrast (Spanish meal times are late; Italian ones are close to French). If Italy does the same, say so or drop the comparison.
- In revision tables of possessives, articles and the like, always state where French differs from Italian (mes neveux = i miei nipoti: no article in French).

## Rules added after week 3

- le café as a place is "il bar" in Italian (aller au café = andare al bar); un café as a drink is "un caffè".
- Do not invent false friends that no Italian would confuse (regarder/regalare): a false-friend note needs a real Italian word that looks the same and means something else (salir/salire, attendre/attendere, parents/parenti).
- Aller + infinitive is the near future (je vais manger = sto per mangiare / mangio tra poco), with no preposition: never equate it with Italian "andare a + infinito".
- French place names that are common nouns get their Italian meaning in translations (aux Puces = al mercato delle pulci), not "ai Puces".
- If the Spanish side states something false about the French (e.g. a sound), write the Italian side correctly and say so in your report.

## Rules added after week 4

- Translations (it: lines) never carry notes or French words in brackets ("(qu'on: che si)", "(ceux: maschile)"): explanations go in the notes. Brackets in it: lines hold only a literal sense in Italian, where the Spanish side has one.
- A sounds note describes only letters that are in the word (difficile has no s: the c before i is the s sound).
- When a French word looks like an Italian one, check the Italian gender and use: le métro vs la metro; croissant stays croissant (not cornetto).
- Every contrast must be a real difference: do not say French "has no preposition" where Italian has none either (vedere qualcuno); find the real point (aller voir = andare a trovare).

## Rules added after week 5

- Spanish "a personal" notes (no preposition before a person) have no Italian counterpart: do not write "neither French nor Italian has a preposition"; replace them with a real point of the same line (e.g. madame Leroy has no article, la signora Leroy has one).
- Watch for Italian typos with Spanish/French spelling: coniugato (not conjugato), and never mix French words into Italian grammar phrases ("essere en vacances").
- When a note says "con l'articolo" or similar, make clear which language has it (Italian il mio, French mon without article).

## Rules added after week 6

- Spanish preterite/perfect contrasts (comí vs he comido) do not exist for Italians in the same form: never keep a table "ieri ho mangiato / oggi ho mangiato". The Italian points are the auxiliary (avoir where Italian has essere) and passé composé covering the passato remoto in speech.
- French place names: check what the speaker means. Valence said by a Spaniard is Valencia (Spain), Londres is Londra; translate the place, don't swap it for a homonym.
- French contractions are only au, aux, du, des: sur le, dans le, pour le never contract; Italian sul, nel, per il are where Italian differs.
- Before saying a French word does NOT mean something, check it (enfin also means "insomma").

## Rules added after week 7

- Drop Spanish-only sound points that are no problem for Italians (b and v sound the same in Spanish): do not keep them as filler.
- Professions: Italian usually keeps the masculine for medico, capo, sindaco when speaking of a woman; prefer the common usage (È medico?) over rare feminines (medica, capa).
- False friends with Italian expressions: d'occasion = di seconda mano (Italian «d'occasione» = a prezzo di favore). Check Italian phrases that look like the French.
- A note only comments on words that are in its lesson; do not paste a false-friend remark (attendre) into a lesson that does not use the word.

## Rules added after week 9

- If a Spanish note comments on a form that is not in the dialogue (On se lève where the line says Tu te lèves), write the Italian note on the real line, and say so in your report.
- Typos in French forms quoted in notes are errors too: copy them from the dialogue (jouait, not joueait).

## Rules added after week 10

- Spanish words left in Italian notes are the most common slip (aquí, sin, como): read every note.it once only for Spanish before finishing.

## Rules added after week 11

- Never put explanations in brackets after ex1/ex2 translations ((la: gli + la...), (te: riflessivo...)): the it: line is only the Italian sentence.
- Pronoun order: me/te/nous/vous come before le/la/les, but le/la/les come BEFORE lui/leur (je la lui prête): never say the order is the same with lui.
- Italian allows the future after se (se finirai); do not claim Italian forbids it. French si (if) never takes the future.
- Check the French gender before saying it matches Italian: un agenda is masculine.

## Rules added after week 12

- If the voices line says a speaker is a woman but the French uses masculine forms for her (Tout seul, je suis allé), do not change the Italian alone: keep Italian consistent with the French and report the mismatch, so the reviewer fixes the voices line.
- In Italian, 'ne' is required with a bare number (ne ho tre): never claim Italian can say «ho tre».
- Drop Spanish-only false-friend warnings (verre/vaso): the Italian note keeps only traps Italians have.
