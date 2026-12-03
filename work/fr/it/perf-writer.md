# French for Italian speakers, Perfectionnement: adding the Italian side

The Perfectionnement (70 lessons, B2 → C1) was written for Spanish speakers. You add the
Italian side to existing lessons, exactly as the Foundation writers did.

## Read first

1. work/fr/it/writer.md, the Foundation brief: ALL of it applies (translations, notes rethought
   for Italians, Italian contrasts and false friends, culture, the review checklist, and every
   section "Rules added after week N"), except what it says about pron.it, sounds and the
   figure tool.
2. content/FORMAT.md, the lesson format.
3. Two finished lessons of this course for the shape of a Perfectionnement lesson: the Spanish
   side of work/fr/it/perfectionnement/001.txt and 002.txt; and, once they exist, the finished
   Italian weeks before yours.

## What is different in Perfectionnement

- No figured pronunciation: never add pron.it lines, never run figure_fr.py with --write.
  Add sounds.it only where the lesson has sounds.es.
- Lessons are long (often 20+ lines) and notes are many (often 15–25). notes.it keeps the
  numbering of notes.es one to one, because notes cite each other ("come nella nota 7") and
  the expression list cites them. Each note is rethought for an Italian reader, never
  translated from the Spanish.
- References: the Spanish "(Fundamentos, lección 86: faire réparer)" becomes
  "(Fondamenti, lezione 86: faire réparer)". The course names in Italian are Fondamenti,
  Perfezionamento, Padronanza. "frase N" stays "frase N". Check that every cited lesson really
  has the cited words (grep the Foundation lesson in content/fr/foundation-*.txt).
- Word lessons end their notes with the expression list. In Italian its heading line is
  "Le espressioni di questa lezione, con il numero della frase e della nota:" and the list
  lines (French expression, frase N, nota M) are copied unchanged.
- Idioms: where the Spanish note says the image is the same in Spanish, check Italian: many
  are the same in Italian too (fare il ponte, fare la coda, fare finta), others are not
  (faire la grasse matinée = dormire fino a tardi; faire la tête = tenere il muso; faire la
  sourde oreille = fare orecchie da mercante). Give the real Italian equivalent and say whether
  the image matches. Never invent an Italian idiom.
- Translations: the literal sense in brackets where the Spanish has one, in Italian; never
  explanations or French words in brackets.
- Registers: the B2–C1 texts include letters, articles, speeches, poems. Translate in the same
  register (formal letter = formal Italian), and keep verse lines as lines.

## Points from the model lessons

- A French line that speaks to the Spanish reader (le lecteur espagnol, passer à l'espagnol pour
  t'aider): do not translate it as it stands; report it, and the reviewer will make the French
  neutral for every reader.
- The second wave is «la seconda onda» (the app's Italian word).
- In a story, «le vendredi» means that Friday: Italian «venerdì» without the article, not the
  habitual «il venerdì».

## Commands you may run

target/release/marea --check work/fr/it/perfectionnement/NNN.txt (must print only "ok, 1 lessons");
grep and reading files. Nothing else.

## Report

Per lesson: notes rethought or replaced (and why), Italian idiom equivalents chosen, anything
wrong you found on the Spanish side (do not edit it), anything you were unsure of.

## Rules added after week 1

- Italian quotation marks have no inner spaces: «È casa Sua?», never « È casa Sua? » (the French spacing stays only in French lines).
- Translate every part of the line: Bienvenue ! is «Benvenuto!» / «Benvenuti!», never dropped.
- Keep one Italian equivalent per expression across a lesson and its exercises (au bout de = dopo, not «dopo» in the notes and «in capo a» in ex2).

## Rules added after week 2

- Spanish words slip into Italian notes (cuyo, cinco): read every note.it once only for Spanish before finishing.
- Italian euphony: «Ed è», «ad andare» before the same vowel; never «E è».
- rêver de = sognare (no preposition in Italian): «la città che sogno», not «di cui sogno».

## Rules added after week 3

- A lesson reference in a note must point to the note that really treats the word (grep it); never attach a reference to a different word.
- Spanish words again (recurso, cuyo): scan notes.it for Spanish before finishing.

## Rules added after week 4

- A proverb is translated by its Italian proverb alone; do not glue pieces of the French wording onto it («...: lo avrai!»). Explain the French wording in the note, correctly.
- Check film and book titles in Italian (Bienvenue chez les Ch'tis = Giù al Nord, not Benvenuti al Nord): if unsure, keep the French title.
- If voices: contradicts the French speaker's gender (Je suis allé said by an f voice), report it.

## Rules added after week 5

- le café as a place is always «il bar» in Italian translations, also in poems and exercises.
- Pas du tout as an answer to «Ça pose un problème ?» is «Nessun problema», not «Affatto» (ambiguous in Italian).
- Before saying an image differs, check Italian: passer l'éponge has «un colpo di spugna», tenir la chandelle has «reggere il moccolo».

## Rules added after week 6

- Italian «si dice che», «pare che» take the congiuntivo in the translations (si dice che sia stato).
- Check agreements in translations: «Ceci n'est pas une conclusion» = «Questa non è una conclusione».
- Notes never speak in the first person («lo spiego»).

## Rules added after week 7

- After writing ex1/ex2, read each French sentence next to its it: line: in lesson 47 every exercise translation was attached to the wrong sentence.
- Italian notes never contain Spanish glosses («ya no»); French examples inside Italian notes are copied exactly (possible, not possibile).
- Prefer the real Italian idiom when one exists: faire les quatre cents coups = farne di tutti i colori.
- Write «Attenzione:» in Italian notes, never the Spanish side's «F:» marker.

## Rules added after week 8

- When a joke or an error in the dialogue comes from Spanish (a Spanish character's false friends: carrera, contestar, subir, embaucar), say so in the Italian note: the reader must understand why the line is corrected.
- Never invent an Italian word for a French official term (sessione di idee, cancelletto for hashtag): say what Italians really use (brainstorming, hashtag) and translate the line by its sense.
- Check that the Italian image really differs before saying so: gettare un'occhiata, avere gli occhi più grandi della pancia, vedere di cattivo occhio exist.
- Keep one tense for a historical narration: passato remoto throughout (Ne trasse un libro), not mixed with passato prossimo.

## Rules added after week 9

- The characters stay who they are: a Spanish student's «chez nous» is Spain, and her proverbs are Spanish; the Italian note names them and gives the Italian proverb.
- In lines that quote a French error and its correction, keep both in French (Raymond corrects «qui» to «que»): translating them makes the correction meaningless.
- Before writing «in italiano non c'è», check: a piè fermo, togliere il piede dall'acceleratore, fatto con i piedi, pied-à-terre (used in Italian), mettere i piedi nel piatto (exists, but means speaking bluntly).
- Translations add nothing: no proverb quoted after «Da noi è uguale», no explanation in an example's brackets.
- ancien before a noun is «ex» (mon ancien professeur = il mio ex professore), never «il mio antico professore».

## Rules added after week 10

- Never put stage hints such as «(a un amico)» in Italian translations: Italian verb forms already show tu or Lei.
- Name French tenses by their French names in notes (passé simple, passé antérieur), with the Italian tense beside them; never «passato semplice».
- Use the Italian congiuntivo where Italian requires it, also in exercises (penso che bisogni, vorrei che tu venissi).
- Every note has a real example or none: never a placeholder sentence.
