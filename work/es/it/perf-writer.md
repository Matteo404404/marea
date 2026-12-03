# Spanish for Italian speakers, Perfectionnement: adding the Italian side

The Perfectionnement (70 lessons, B2 → C1, Spanish of Spain) was written for English
speakers. You add the Italian side to the existing lessons, exactly as the Foundation writers
did: an adaptation for an Italian reader, made from the Spanish, not a translation of the
English side.

## Read first

1. work/es/it/writer.md, the Foundation brief: ALL of it applies (translations, register,
   notes rethought for Italians, the Italian contrasts and false friends, culture, the review
   checklist, and the rules carried over at its end), except what it says about pron.it,
   sounds and the figure tool.
2. content/FORMAT.md, the lesson format.
3. The model: work/es/it/perfectionnement/001.txt (the Italian side complete), and, once they
   exist, the finished Italian weeks before yours (at least the previous week).

## What you add, and where

- `title.it:` right after `title.en:`. Revision lessons: "Ripasso".
- `it:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `en:` (before
  `refs:`).
- `notes.it:` after the `notes.en` block, `aside.it:` after `aside.en` (lesson 49 only),
  each with a blank line before it.
- No `pron.it`, no `sounds.it`, no `culture.it`: this course has none. Never run
  figure_es.py with --write.
- Never touch the Spanish lines, `voices:`, `refs:`, `kind:` or any `en` line. Free text
  is never hard-wrapped.

## What is different in Perfectionnement

- Lessons are long (often 20+ lines) and notes are many (often 15–25). notes.it keeps the
  numbering of notes.en one to one, because notes cite each other ("come nella nota 7") and
  the expression list cites them. Each note starts with the same Spanish words and
  "(frase N)", and is rethought for an Italian reader, never translated from the English.
- References: "(Foundation, lesson 87)" becomes "(Fondamenti, lezione 87)", "(lesson 59,
  note 2)" becomes "(lezione 59, nota 2)". The course names in Italian are Fondamenti,
  Perfezionamento, Padronanza. "sentence N" is "frase N". Check that every cited lesson
  really has the cited words (grep the Foundation lesson in content/es/foundation-*.txt, the
  Perfectionnement one in work/es/it/perfectionnement/) and that "nota M" treats them.
- Word lessons end their notes with the expression list. In Italian its heading line is
  "Le espressioni di questa lezione, con il numero della frase e della nota:" and the list
  lines keep the Spanish expression with "(frase N, nota M)", the numbers unchanged.
- Idioms: where the English note says the image is the same or different in English, check
  Italian, which is often closer to Spanish than English is. The same image: no tener pelos
  en la lengua (non avere peli sulla lingua), estar en las nubes (avere la testa fra le
  nuvole), a caballo regalado no le mires el diente (a caval donato non si guarda in bocca),
  echar una mano (dare una mano), echar raíces (mettere radici), echar en cara
  (rinfacciare), sacar de quicio (far uscire dai gangheri). Nearly the same: costar un ojo
  de la cara (costare un occhio della testa). A different image: tomar el pelo (prendere in
  giro), meter la pata (fare una gaffe), ser pan comido (essere un gioco da ragazzi). Give
  the real Italian equivalent and say whether the image matches. Never invent an Italian
  idiom; when an Italian idiom matches word for word, say so: it is the easiest help for an
  Italian.
- Translations: the literal sense in brackets where the English line has one, in Italian, and
  only where Italian differs; never explanations or Spanish words in brackets.
- Registers: the B2–C1 texts include letters, articles, speeches, poems, a monologue. Translate
  in the same register (a formal letter is formal Italian, with its Italian formulas), and keep
  verse lines as lines.
- Lines about English or English people (lessons 6, 29, 37, 41, 50, 51, 55, 57, 67–69:
  English tourists, the joke of the Englishman, the Frenchman and the Spaniard, Borges,
  anglicisms in Spanish, Miami) are content: translate them as they stand («in inglese…»),
  and let the Italian note add how Italian behaves only where you are sure of it. A line that
  speaks to the reader as an English speaker (it takes for granted that the reader's own
  language is English): do not translate it as it stands; report it, and the reviewer makes
  the Spanish neutral for every reader.

## Points from the model lesson

- echar is the Spanish cousin of gettare, but most of its expressions use dare, fare, mettere
  in Italian (echar una mano = dare una mano, echar cuentas = fare i conti): translate by the
  Italian expression, and put the literal «getta…» in brackets only where the English line
  has a literal gloss.
- echar de menos turns the Italian mancare round: Te echo de menos = mi manchi.
- carta is the letter (and the menu), never paper (papel).
- Stories told in the present stay in the present; a story in the past keeps one past tense in
  the Italian (passato remoto for a narration in the preterite, passato prossimo for a recent
  event told in the perfect).
- The second wave is «la seconda onda» (the app's Italian word).
- In a story, «el viernes» means that Friday: Italian «venerdì» without the article, not the
  habitual «il venerdì».

## Commands you may run

target/release/marea --check work/es/it/perfectionnement/NNN.txt (must print only "ok, 1
lessons"); python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing
else.

## Report

Per lesson: notes rethought or replaced (and why), Italian idiom equivalents chosen, anything
wrong you found on the Spanish or English side (do not edit it), anything you were unsure of.

## Rules carried over from the French Perfectionnement for Italians (weeks 1–10)

- Italian quotation marks have no inner spaces: «È casa Sua?».
- Translate every part of the line: ¡Bienvenido! is «Benvenuto!», never dropped.
- Keep one Italian equivalent per expression across a lesson and its exercises.
- English and Spanish words slip into Italian notes (cuyo, sin embargo, also, the): read every
  note.it once only for them before finishing.
- Italian euphony: «ed è», «ad andare» before the same vowel; never «e è».
- A lesson reference in a note must point to the note that really treats the word (grep it);
  never attach a reference to a different word.
- A proverb is translated by its Italian proverb alone, when there is one (A caballo regalado
  no le mires el diente = A caval donato non si guarda in bocca); explain the Spanish wording
  in the note, correctly. Never glue pieces of the Spanish wording onto it.
- Check film and book titles in Italian (Mujeres al borde de un ataque de nervios = Donne
  sull'orlo di una crisi di nervi; Todo sobre mi madre = Tutto su mia madre; Cien años de
  soledad = Cent'anni di solitudine); if unsure, keep the Spanish title.
- If voices: contradicts the Spanish speaker's gender, report it.
- Italian «si dice che», «pare che», «penso che» take the congiuntivo in the translations.
- Check agreements and negations in translations, sentence by sentence.
- Notes never speak in the first person.
- After writing ex1 and ex2, read each Spanish sentence next to its it: line: a whole week of
  the French course had every exercise translation attached to the wrong sentence.
- Italian notes never contain English or Spanish glosses; Spanish examples inside Italian
  notes are copied exactly from the text.
- Prefer the real Italian idiom when one exists, and check that it means the same.
- Write «Attenzione:» in Italian notes, never a bare marker.
- When a joke or an error in the text comes from English (an English speaker's calque:
  aplicar para un trabajo, hacer sentido), the Italian note says so, and says whether an
  Italian would make the same mistake.
- Never invent an Italian word for a Spanish official term: say what Italians really use, or
  keep the Spanish term in the note and translate the line by its sense.
- Keep one tense for a historical narration: passato remoto throughout.
- The characters stay who they are: an English character's «en mi país» is Britain.
- Lines that quote a Spanish error and its correction keep both in Spanish.
- Before writing «in italiano non c'è», check.
- Never put stage hints such as «(a un amico)» in Italian translations where the Italian verb
  already shows tu or Lei.
- Name Spanish tenses by their Spanish names in notes where it helps (pretérito indefinido,
  pretérito perfecto, pluscuamperfecto), with the Italian tense beside them.
- Every note has a real example or none: never a placeholder sentence.
