# French for English speakers, Perfectionnement: adding the English side

The Perfectionnement (70 lessons, B2 → C1) was written for Spanish speakers and has an Italian
side. You add the English side to existing lessons, exactly as the Foundation writers do.

## Read first

1. work/fr/en/writer.md, the Foundation brief: ALL of it applies (translations, notes rethought
   for English speakers, English contrasts and false friends, culture, the review checklist,
   the carried-over rules and every section "Rules added after week N"), except what it says
   about pron.en, sounds and the figure tool.
2. content/FORMAT.md, the lesson format.
3. The model: work/fr/en/perfectionnement/001.txt (the English side complete), and the
   finished English weeks before yours.
4. work/fr/en/shared.md: the shared lines already made neutral (lessons 13 and 69 here).

## What is different in Perfectionnement

- No figured pronunciation: never add pron.en lines, never run figure_fr.py with --write. Add
  sounds.en only where the lesson has sounds.es.
- Lessons are long (often 20+ lines) and notes are many (often 15–25). notes.en keeps the
  numbering of notes.es one to one, because notes cite each other ("as in note 7") and the
  expression list cites them. Each note starts with the same French words and "(sentence N)",
  "(sentences 11 and 17)", "(title)", and is rethought for an English reader, never translated
  from the Spanish or the Italian.
- References: "(Fundamentos, lección 86: faire réparer)" becomes "(Foundation, lesson 86: faire
  réparer)"; "(lección N, nota M)" becomes "(lesson N, note M)". The course names in English
  are Foundation, Perfectionnement, Mastery. Check that every cited lesson really has the cited
  words (`python3 -I work/tools/first_seen.py work/fr/en/foundation 'words'`, or grep the
  lesson).
- Word lessons end their notes with the expression list. In English its heading line is
  "Expressions of this lesson, with the sentence and the note:" and each list line keeps the
  French expression with "(sentence N, note M)".
- Idioms: where the Spanish or Italian note says the image is the same, check English: some
  are the same in English too (faire la sourde oreille = to turn a deaf ear; tirer les ficelles
  = to pull the strings), others are not (faire la grasse matinée = to have a lie-in; faire la
  tête = to sulk; faire le pont has no set English phrase). Give the real English equivalent
  and say whether the image matches. Never invent an English idiom.
- Faire + infinitive is English "have / get something done", with the object in another place
  (elle fait réparer son vélo = she has her bike repaired): say so where it comes.
- Registers: the B2–C1 texts include letters, articles, speeches, poems. Translate in the same
  register (a formal letter is formal English), and keep verse lines as lines.

## Commands you may run

target/release/marea --check work/fr/en/perfectionnement/NNN.txt (must print only "ok, 1
lessons"); python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing
else.

## Report

Per lesson: notes rethought or replaced (and why), English idiom equivalents chosen, anything
wrong you found on the Spanish or Italian side (do not edit it), anything you were unsure of.

## Rules carried over from the Italian weeks (fr/it Perfectionnement, 2026-12-01)

- Translate every part of the line: Bienvenue ! is "Welcome!", never dropped. Translations add
  nothing: no proverb after "It's the same here", no explanation, no stage hint such as "(to a
  friend)" in the dialogue (English cannot show tu or vous; ex2 hints follow writer.md).
- Keep one English equivalent per expression across a lesson and its exercises.
- After writing ex1 and ex2, read each French sentence next to its en: line: in one Italian
  week every exercise translation was attached to the wrong sentence.
- A lesson reference must point to the note that really treats the word (open it); never
  attach a reference to a different word, and never add facts the cited note does not contain.
- A proverb is translated by its English proverb alone, if one exists; explain the French
  wording in the note. Check film and book titles in English; if unsure, keep the French title.
- Never invent an English word for a French official term: say what English speakers use and
  translate the line by its sense.
- Before saying the English image differs, check English: avoir les yeux plus gros que le
  ventre is "your eyes are bigger than your stomach", the same image; passer l'éponge has
  another image, "to wipe the slate clean". Prefer the real English idiom when one exists.
- When a joke or an error in the dialogue comes from Spanish (a Spanish character's false
  friends: carrera, contestar, subir), the English note says so: the reader must understand
  why the line is corrected. The characters stay who they are: a Spanish student's «chez nous»
  is Spain.
- Lines that quote a French error and its correction keep both in French in the translation
  (Raymond corrects «qui» to «que»).
- ancien before a noun is "former" (mon ancien professeur = my former teacher).
- Name French tenses by their French names in notes (passé simple, passé antérieur), with the
  English tense beside them.
- One tense for a historical narration: English simple past throughout.
- In a story, «le vendredi» is that Friday, "on Friday"; out of a story, "on Fridays".
- Every note has a real example or none: never a placeholder sentence.
- If voices: contradicts the French speaker's gender (Je suis allé said by an f voice), report
  it on the first line.

## Continuity with the English Foundation (user, 2026-12-06)

The learner arrives here from the English Foundation just finished (work/fr/en/foundation/, book
content/fr/appendix-foundation.en.txt): one course, not two, as Assimil's Perfectionnement follows
its "with Ease" book.
- Use the same English names for grammar points and the same translations of recurring words and
  formulas as the Foundation English side (grep work/fr/en/foundation/ before naming a point).
- Do not explain again what Foundation taught: point back to it, "(Foundation, lesson N)", and go
  one step further (the nuance, the register, the exception, the written form).
- Grow gradually: the first ten lessons bridge from the end of Foundation (B2), with short
  reminders of what is known; from there notes get denser and finer (register, style, idiom,
  word choice) up to C1. The English of translations and notes follows the French in register.

## Rules added after week 1 (lessons 2–7, 2026-12-06)

- Translate a bare merci as "Thank you", never "No, thank you": the refusal is the French meaning, and the note explains it. Use the English phrase that exists: garder de la place is "save room", not "keep room"; do not claim an English idiom is the same without checking.
- Never use an English idiom with another sense ("round the bend" is "mad"); au tournant is "round the corner". Keep relative clauses in place ("Jacques Cartier, who went as far as Canada, was born"), and one verb per French verb (répondre "answered", répliquer "replied").
- Cite the sentence that really holds the word (embrasser is only in sentence 16 of lesson 6), keep a Spanish title out of the English notes (never "La segunda oleada"), and make no promise ("lesson 3 comes back to it").
- An ex2 blank that depends on the gender of a plural subject (Elles se sont [rencontrées]) needs "(women)" after the English; a quoted "tu" goes in quotation marks.
- A false-friend word in the dialogue (demander) and a si answering a negative question get a line in the note of their sentence, with the Foundation lesson (21 for si); do not contradict the Foundation (embrasser is "kiss" and "hug" in lesson 50).

## Rules added after week 2 (lessons 8–14, 2026-12-06)

- A "(Foundation, lesson N)" must hold the exact form named: prendre le train is in no Foundation dialogue (lesson 16 has prendre le bus, 17 prendre un café), and the rester note is in lesson 38, not 19, where it first appears without a note.
- No leftover from the Spanish or Italian notes: "nothing to do with drinking", "the Spanish idiom is different", "not a place to study", "English takes no of either" explain nothing to an English reader; cut them, and add no "English does the same" where English has nothing to compare (c'est pour, craindre que).
- Translate the verb the French has and add nothing: regarde le ciel is "looks at the sky", sans tout dire "without saying everything", craint que nous ne soyons en retard "fears we are late" (no "may"), and a passive with se stays passive ("Thank you" is said, not "You say").
- One English word per French word through the lesson, adverts included (annonce is "advert" in every line), and an ex2 line must match the blank: au bord duquel is "beside which", never a "whose" that points to dont.
- Check a grammar remark against the exact sentence: in n'ayons pas plus travaillé, plus follows pas and does not go round the auxiliary; vivaient says a situation lasted, not "what the hill was like".

## Rules added after week 3 (lessons 15–21, 2026-12-06)

- A conditional of hearsay (coûterait, aurait reçu) is "reportedly" or "apparently", never a literal "would", also inside a quoted headline; à en croire is "if X is to be believed". A headline translates the French noun it has (Ouverture de la piscine is "Opening of the ...", not "... to open").
- One English word per French word through the lesson: port is "port" everywhere (not "harbour" in one line), bassin "pool" and étang "pond", la météo "weather report" and les prévisions "forecasts", rouler "on the road" and conduire "driving"; content is "pleased", merci "Thank you", Excusez-moi "Excuse me". Il for a union or other thing is "It", never "He".
- Do not state an English contrast you cannot check ("English makes the time the subject, not the person": "I took an hour" exists), do not quote a French noun's source wrongly (hausse is not from augmenter), and keep inherited Spanish claims out of revision tables.
- A note's example is a French sentence with its English, never an English-only sentence; a note talks about words of its own lesson, and "the same word as in English" needs a check (ambiance is "ambience").
- In a revision table the English column must give the meaning of every row (the passé simple table too), and the text under the table says once where French differs from English.

## Rules added after week 4 (lessons 22–28, 2026-12-06)

- A lesson reference must point to where the form really appears: passé simple of prendre is not in lesson 9, and depuis with the present first appears in Foundation lesson 16, not 40. Check with first_seen.py before writing "(lesson N)".
- Use the English word when one exists: beffrois are "belfries", terrils "spoil tips" (slag heaps), le welsh "welsh rarebit"; do not say "English has no word" without checking. Tiens as surprise is "well" or "oh", not "look".
- Check every claim about English and about French spelling of a tense: English does have inversion ("said the fox"), and "have" does not cover "hold"; ne goes before the reflexive pronoun and pas after the auxiliary (ne me suis pas), not "around" both.
- Do not copy a wrong claim from the Spanish or Italian notes: relou is verlan of lourd. A note's English example must not add words ("what the date was", "should state", "so distinctive").
- Vague filler sentences ("so the pavement of Belleville", "Nicknames stay as they are", "set phrase in English too") explain nothing: cut them.

## Rules added after week 5 (lessons 29–35, 2026-12-06)

- Count syllables as the French sounds them, and check each listed syllable: s'ouvrent en grand is s'ou-vren-grand (the -ent is silent), never a list that skips a syllable. Do not copy a claim the line cannot show (an indicative "after l'un des plus" with no verb).
- A note quotes the form that is in the dialogue: faute de sa signature has a possessive, so "no article" needs "usually"; en Sardaigne is not in lesson 30, en Corse is (sentence 18). Check the sentence number of every form.
- The ex2 line follows the French tense and the note: "in case it rains" (not "were to rain") when the note says English has no conditional there; n'a pas pu venir is "couldn't come", not "hasn't been able to". A blank that depends on tu takes "(to a friend)".
- No Spanish or Italian word in a revision paragraph ("where Spanish needs ..."): cut it. In a revision table, give the English meaning in the cells that quote French (direct and reported forms too), and one English word per French word (passer l'éponge is "overlook" in the dialogue, the note and the table).
- Translate the French noun and add nothing: proof of address (uncountable), la remise du prix "presentation", toute blanche "completely white" (no added simile), raconte-t-elle "she relates" (no "me"); a lycée is "upper secondary school" in the translation, with the French word kept in the note.

## Rules added after week 6 (lessons 36–42, 2026-12-06)

- A pronoun in the French has a referent: puisqu'il est là (le devis) is "since it's here", not "he"; check who or what il, elle, le refer to before choosing the English pronoun. Saints and other names take their English form (Saint Michael, Saint Margaret), and a film title is translated only when you are sure of the English title, otherwise kept in French with the English given once in the note.
- Do not call a French form "the same word in English" when it is not (ordre du jour is "agenda", while French un agenda is a diary), and do not claim "English has no subjunctive": English keeps it in formal writing ("I ask that the decision be postponed"). A note on a French adverb position must check the sentence (beaucoup stands between a and pleuré, not after the participle).
- Only claim an English idiom matches when the sense matches: derrière la tête (a hidden purpose) is "to have something in mind", not "at the back of one's mind". Give the real English phrase when one exists ("take the mickey", a "headache" for a problem), and never a literal "would have said" for a hearsay conditional (table cells too).
- One English word per French word through a lesson and its table: livrer / remettre are "hand over" / "turn over", cours is "lesson" in every line (not "class" in one, "lessons" in another), salle is "auditorium", répondre "answer". Do not add "for one" to Moi, je, and quote the Foundation note a reference points to (Foundation lesson 89 holds syndic, lesson 30 holds the agenda note).
- A revision table needs the English difference said once under it (Belgian words, subjunctive); keep every note's lesson and sentence numbers complete (que l'on occurs in sentences 5, 13, 15 and 16 of lesson 38).

## Rules added after week 7 (lessons 43–49, 2026-12-06)

- Do not invent a Foundation quotation: «Il avait pris le train de midi» is in no lesson (lesson 76 has «J'avais tout prévu»); check with first_seen.py, and cite the lesson that holds the note (attendre is explained in Foundation lesson 16, not only 76). A back-reference points to a lesson whose English note says what you claim.
- A false friend or a word from the table in the dialogue (demander, attendre, supporter) goes into the note of its own sentence, not into a new final note, so notes.en keeps the numbering of notes.es; leave out words nobody confuses (biscuits).
- Do not copy a Spanish claim you cannot check: "je vous demande que" is possible French, English "sow one's wild oats" has another sense, "commune" is not the same word in English; say what the French means and stop. No meta remarks ("the translation gives the sense").
- Translate the French as English says it in a letter or a speech: "or my peace" (not "nor"), "I am not getting used to it", "from dawn" for dès l'aube, "Awaiting your answer" for the literal dans l'attente; a ritual formula (A voté !) is translated as said ("has voted"), not as a sentence to the voter. One word per French word: horaire is "schedule" in every line.
- Revision tables: cite the real sentence numbers of the English lesson, and a remark under a table must be true of every row ("English has one -ing form" for fatigant and en fatiguant, not "one word").

## Rules added after week 8 (lessons 50–56, 2026-12-06)

- Never write "English has no eye / no word / no image here" without checking: English has "cast an eye over", "referendum", "molest". Say what English says and stop. When a French idiom is figurative, give the English idiom for that sense ("bite off more than one can chew"), and the same-image English phrase only for its literal use ("your eyes are bigger than your stomach", about food).
- When a lesson's joke is a Spanish speaker's false friends (lesson 54), each English note says it: "the candidate is a Spanish speaker, and Spanish molestar means to bother". Never call the English look-alike a false friend without checking its sense ("contest" is the same; "molest" is mainly sexual abuse; carpette is a small rug or doormat).
- One English word per French word and no added words: défaut is "flaw" in every line, "answer" for réponse, no "so" before a French sentence that has none, no "a stern look, and she..." for a relative clause (qui). Do not turn la phrase into "quotation" (it is "sentence"), nor délicat said of a person into "delicate" (it is "sensitive").
- A note on a false friend from the table (attendre) goes into the note of its own sentence, with its Foundation lesson. A revision table gets one true line under it saying where English differs (regional words, -er verbs, shared eye images), and its meaning column translates the row ("feedback", not "a reply").
- Give the American word once in brackets for a British one in a note (number plates, covering letter), and drop a claim you cannot check (English "device" has a heraldic sense).

## Rules added after week 9 (lessons 57–63, 2026-12-06)

- A proverb has one English form through the lesson, its exercises and the revision table, and the proverb must carry the same sense: "Birds of a feather flock together" for qui se ressemble s'assemble, "After a storm comes a calm" (not "Every cloud has a silver lining") for après la pluie, le beau temps. The text under a table must agree with its rows.
- Check an English remark about an idiom before writing "no foot / no image / the same image": English has "two left feet", "to the letter" is said after "follow", "firmly planted" is no set phrase for de pied ferme, and "like a fish out of water" is the opposite of comme un poisson dans l'eau. Say what English says and stop.
- Do not state a claim about an English word you cannot check ("commune" as a community, "witness" in court, crèche in British and American English, "habit never a suit"): say what the French word means and stop.
- The sentence numbers of a note list every sentence that holds the expression (danser comme un pied: 4 and 7; le narrateur: 11, 17 and 18); the Spanish number can be wrong, so count the French lines.
- Translate what the French says and no more: "carry everything" (no "up"), pays and région get two words, "C'est une poule mouillée" has no "you", and a comment on a revision table gets a true sentence about English (say "the plain form", not "English has none of these traps").

## Rules added after week 10 (lessons 64–70, 2026-12-06)

- Attach each ex1 en: line to its own French sentence: in lesson 64 two neighbouring lines were swapped. Reread every ex1 and ex2 pair after writing.
- A note names a word the lesson has (not a "dissertation" the dialogue lacks) and cites every sentence that holds it (tellement in 7 and 13, quant à in 15 and 16, plan in 7 and 11). Do not call an English word "masculine" or "the same word" without checking (critic has no gender, réalisateur is not "director" word for word).
- en revanche is "by contrast" or "on the other hand", never forbidden as "on the other hand"; keep one English word per French word and say how it differs from d'autre part. A French present narration (a film history) stays in the English present throughout.
- A "(Foundation, lesson N)" must hold the exact form: il y eut is in no lesson (il y a eu is lesson 81), depuis with a negative passé composé is not lesson 38. A dialogue false friend (sympathique, journée, monnaie, supporter) gets a line in its own sentence's note.
- In a revision table the meaning column translates each row, the passé simple one included ("we decided"), and a remark under it is true of every row (conseiller de takes an infinitive, not the subjunctive).
