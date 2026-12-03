# Quality audit: Spanish for English speakers (es-en)

Sample read in full: Foundation 3, 9, 16, 24, 28, 33, 44, 52, 61, 70, 79, 88, 97; Perfectionnement 5, 22, 35, 47, 66; Mastery 10, 50, 90. Neighbouring lessons were opened where a point needed it (11, 13, 37, 40, 41, 59, 63, 72, 94; Perf. 29). Course-wide checks were run with grep and small scripts over content/es/*.txt; their numbers are given where used. Model: Spanish with Ease (work/analysis/spanish-ease-*.md), Espagnol perfectionnement (esp-perf-*.md), work/PATTERNS.md, METHOD.md.

## 1. Verdict

1. The course follows the method in its shape. Scenes stand alone, the jokes land, revision lessons are well built, the Perfectionnement rotation is faithful and Mastery has real open tasks.
2. Strengths: gentle twist endings from lesson 9 (9, 16, 24, 33, 44, 52, 61, 70). Back references are correct (18 of 18 checked). Culture notes come in 52 of 86 ordinary lessons. English-specific traps are well chosen where they appear (regular, constipado, embarazada, simpático, largo, recordar/grabar, pedir/preguntar, the missing "do"). Facts (San Fermín, Cervantes, the languages of Spain, the padrino) are accurate.
3. Main problems: the course contradicts itself on se habla / se venden. Plural "you" (vosotros, ustedes) and nuestro/vuestro are almost never met. From B1 the exercises copy the dialogue, and Mastery exercise 2 is detached from its lesson. A handful of notes are wrong or mistranslated.

## 2. Findings, most serious first

### 2.1 Impersonal and passive se are taught inconsistently, and the dialogues show the result. **Systematic**
- Lesson 59, note 1 calls Se habla inglés "the impersonal se: nobody is named, and the verb stays singular". Note 2 calls se vende un recuerdo "passive", although it is the same structure.
- The lesson 63 table repeats this split. By the table's own definition ("passive se has a noun as the subject, and the verb agrees with it"), se habla inglés is passive, and it sits beside Se ruega silencio, which the table does call passive.
- Lessons 88 (note 2), 94 (note 4) and 97 (note 5) call se habla / se canta impersonal "so each verb stays singular". Lesson 79 (note 1) and lesson 97 (note 4) call the same structure passive. Lesson 88 adds "the verb stays singular, even when the language is named afterwards".
- The dialogue of lesson 94 then has "Allí se baila sevillanas", where the course's own lesson 59 rule gives se bailan.
- Why it matters: the notes have to be true, and the revision lesson is where the learner trusts the table. An English speaker taught this way will say "se vende pisos".
- Fix: one rule everywhere. Se + verb + a noun is the passive se, and the verb agrees with the noun (se habla inglés, se hablan dos lenguas). Keep "impersonal" for se + verb with no noun (aquí se espera mucho, se vive bien) and for se + a personal object. Rewrite lesson 59 notes 1–2, the lesson 63 table, notes 79/1, 88/2, 94/4 and 97/4–5, and change lesson 94 to "se bailan sevillanas".

### 2.2 Plural "you" and nuestro/vuestro are almost never met. **Systematic**
- The introduction promises "vosotros for 'you all'", and revision lessons 7, 21, 28 and others table the vosotros forms. Yet the Foundation dialogues use vosotros only in lesson 37 (soléis, coméis) and lesson 83 (os voy a contar). Ustedes as a real address never occurs: it appears only as a topic in lessons 93 and 94.
- Nuestro and vuestro appear nowhere in Foundation: no dialogue, note, revision table or appendix entry (grep over the four files and appendix-foundation.en.txt). They are also absent from the Perfectionnement dialogues.
- The lesson 28 possessive table stops at mi/tu/su and mío/tuyo/suyo.
- Why it matters: in the method a form is met in a dialogue before it is tabled. Here forms are tabled that the learner never hears, and a core form is never taught at all, in a course that claims Madrid Spanish, where vosotros is everyday speech.
- Fix: put a group as addressee into several scenes from about lesson 10 (friends ordering at a bar, a parent with two children, a waiter to a table). Make one an ustedes scene with a stranger. Introduce nuestro in a dialogue around lessons 20–26 with a note. Complete the possessive table in the next revision lesson (mis, nuestro/-a/-os/-as, vuestro, plus the long forms) and add it to the appendix.

### 2.3 From B1 the exercises copy the dialogue instead of recombining it. **Systematic**
- Share of exercise 1 items that are a dialogue line or a piece of one, word for word:
  - lessons 1–25: 33 of 110;
  - lessons 26–50: 21 of 105;
  - lessons 51–75: 36 of 110;
  - lessons 76–100: 60 of 105.
- Exercise 2 sentences are dialogue lines in about 70% of items in every band.
- In the sample:
  - lessons 52, 61, 79, 88 and 97: exercise 1 is entirely or almost entirely lifted;
  - lesson 61: fragments such as "Nada más empezar.";
  - lesson 52: "Vale, papá." and "¿Para qué?".
- Exercise 1 items average 4.6 words in lessons 51–75 and 5.8 in lessons 76–100, against 5–12 in the book.
- Why it matters: the book's exercise 1 recombines the lesson's words with those of the previous two or three lessons, so the learner reads new sentences. A copied line tests recall of the translation, not understanding. The second wave already replays the dialogue.
- Fix: from lesson 26, at most one lifted item per exercise. Write the others as new sentences of 6–10 words (12 later) that join the lesson's note points with words from lessons n−1 to n−3. In exercise 2, blank the form a note just explained inside a new sentence.

### 2.4 Mastery exercise 2 is detached from the lesson and often trivial. **Systematic within Mastery**
- Lesson 10 (a restaurant review) blanks hacer caso, dar que pensar, dejar en paz and tirar la casa por la ventana. Lesson 50 (Andalusian speech) blanks hablar por los codos, sin blanca and dar pie. None of these is in either text or its notes.
- Lesson 90 blanks a number ("lleva [cuarenta] años") and a stock "el tiempo [vuela]".
- A word-match check finds the answers of 192 of 430 Mastery blanks absent from their own lesson's text and notes. This count is rough and overcounts inflected forms. The same stock idioms come back again and again (en las nubes in lessons 1, 8, 55, 99).
- Why it matters: METHOD gives Mastery exercise 2 as "collocations, idioms and connectors in context", and the method requires that nothing in an exercise be unmet. A multi-word idiom blank prompted only by "they spared no expense" has no single answer the lesson prepared.
- Fix: draw exercise 2 from the lesson's own collocations and connectors, for example in lesson 10: correcto sin más, o eso dice la carta, por eso mismo, vayamos a lo esencial, repetir. Reserve one item for an idiom from an earlier lesson, with a back reference in the corrections.

### 2.5 Grammar arrives in drill dialogues instead of being met first. **Systematic, lessons 44–86**
- From lesson 43, most titles name the structure of the day: If it's sunny, When you're older, I don't think they'll win, It's important you rest, If I won the lottery, As if nothing had happened, Even if it rains, If I'd known, Whose, However, Whatever happens. The dialogue repeats that structure in nearly every line.
- Lesson 81 is the weakest: además, sin embargo, por lo tanto, en cambio, a pesar de que and aun así in six consecutive lines, giving a stilted opener ("Además del alquiler, el ruido de la calle me cansa").
- The imperfect subjunctive first appears in lesson 71, its own drill, with no earlier sighting. Quisiera, the classic early fixed phrase, never occurs.
- Lesson 44's si-chain works as a joke. The pattern as a rule does not.
- Why it matters: PATTERNS says a form appears first in a dialogue, often as a fixed phrase, then gets a note, then a table. Spanish with Ease shows real forms one to four lessons before the tense note. Drill dialogues sound unnatural and turn the scene into an exercise.
- Fix: in lessons 40–70, seed the next structure as a fixed phrase two to five lessons ahead, for example quisiera un café about lesson 45 and como si nada about lesson 65. Let the main lesson carry it in three or four lines, not ten. Rewrite lesson 81 as a conversation that uses two or three connectors.

### 2.6 Late Foundation notes re-explain old grammar and miss the English reader's needs. **Systematic, lessons 76–100**
- Lesson 79 glosses the passive se again (and quotes "se celebra", which is not in the text). Lesson 88 explains que as a relative and the agreement of an adjective. Lesson 97 re-explains the imperfect against the preterite "as in lesson 36".
- At the same time, real gaps go unnoted:
  - lesson 97: hidalgo; and luchar contra molinos de viento, rendered "to fight windmills" when English has its own idiom, "tilting at windmills";
  - lesson 79: pañuelo against bufanda, both translated "scarf".
- Why it matters: PATTERNS says that from lesson 76 forms already met are no longer annotated, and the notes turn to vocabulary, set expressions and word contrasts.
- Fix: in lessons 76–100, replace back-glosses of old grammar with notes on words, idioms and English equivalents. For lesson 97: hidalgo; "tilting at windmills"; quijotesco against quixotic.

### 2.7 English-specific contrasts are thin outside lessons 96 and 98, and one promise is never kept. **Systematic**
- Explicit false-friend notes: lessons 3, 8, 10, 20, 38, 59 and 90, then the false-friends lesson 96 and its table in 98.
- Missed at first sighting:
  - colegio (lesson 16, never noted), against English "college";
  - tengo sueño (lesson 16), tengo sed (83) and tengo frío (96). Lesson 13, note 4 promised "the same tener is used for hunger and for cold, which we will meet later", and no note ever pays it off;
  - Es que in lesson 16 waits until lesson 24 for its note.
- Perfectionnement 22, exercise 2 translates "en [caso] de que haya tiempo" as "in case there is time". English "in case" means "as a precaution", the opposite trap; note 9 itself rightly says "in the event that".
- Fix: add a note on colegio in lesson 16. Add tener + noun ("to be sleepy, thirsty, cold") in lesson 16, referring back to lesson 13. In Perfectionnement 22, change the exercise translation to "if there is time".

### 2.8 Wrong or misleading statements. **Local, each one**
- **Lesson 28, section 7:** says "the infinitive then keeps its stress with an accent". This is true only with two pronouns (probármela). The table's own comprarla and gustarle have no accent.
- **Lesson 3, sound note 2:** "the stress on its first part" of ie in quieres. The stress is on the e. The pronunciation key itself says the i before the main vowel is a quick glide.
- **Lesson 44, note 1:** "Spanish never puts the future after si". This holds only for conditional si; si meaning "whether" takes it (no sé si vendrá).
- **Lesson 70, section 2:**
  - The row "pone que + perfect" is illustrated by "pone: usted está aquí", which is a present.
  - The heading of section 5 promises the conditional of probability, but there is no conditional row.
- **Lesson 61:** "nadie lo escuchó" is translated "nobody heard it"; escuchar is "to listen to".
- **Lesson 3, exercise 1:** "a big toast" should be "a large slice of toast".
- **Perfectionnement 35, section 1:** the usted-possessive row cites "Soy muy contento de estar aquí con su familia" as its model. In Perfectionnement 29 that line is Tom's mistake, which the next line corrects. Replace it with "Estoy muy contento de estar aquí con su familia".
- **Perfectionnement 22:**
  - Note 14: "not with a word for 'possible'" is wrong, since lo antes posible is everyday Spanish.
  - Line 8, "treinta días, no veintidós": in Spain the legal minimum is 30 calendar days, which is about 22 working days, so the demand is no demand at all. Make it "treinta días laborables".
- **Perfectionnement 5, note 2:** "In the imperfect it means 'knew', as in sabía" mixes in saber. Use conocía.
- **Mastery 90:**
  - Note 14 says the speech "asks for thanks"; the speech gives them.
  - Line 25: "Te deseo que lo hagas despacio" is translated "I wish you would do it slowly", which in English is a reproach. Use "I hope you take it slowly".
- **Mastery 50:**
  - Line 12 and note 9: "en la mayor parte de Andalucía, ustedes ocupa el lugar de vosotros". This is western Andalusia (Seville, Cádiz, Huelva) and the Canaries, not most of it.
  - Notes 11 and 16 present hablar fino as "regional, not social". The lesson's own ending ("no era un cumplido") shows the social edge of affectation. Soften the contrast with "talking posh".
  - "You speak very refined" is not English. Use "You talk very properly" or "very posh".
- **Lesson 79, note 1** cites "se celebra", but the text says "Pamplona celebra".

### 2.9 Revision lessons table less than they should, and some cite themselves. **Systematic, minor**
- Lesson 28, "Dates and numbers to 1,000", gives only 100, 101 and 1,000. No revision lesson tables the hundreds (doscientos, quinientos, setecientos, novecientos), which lessons 79, 82, 92 and 97 use; only the appendix has them.
- The possessive table is incomplete (see 2.2).
- Revision lessons 7, 21, 28, 63 and 77 cite their own number as a source, for example "¿Qué tiene para ella? (28)" for the para of a person, a use introduced by the revision dialogue itself.
- Fix: complete the tables (all hundreds, all possessives). Cite only the earlier lesson where the form was met, or mark it "new here".

### 2.10 English register labels inside Spanish exercise sentences. **Systematic in perfectionnement-c1.txt**
- 37 exercise items carry "(to a friend)" or "(formal)" on the Spanish line itself: 33 in perfectionnement-c1.txt, 3 in perfectionnement-b2.txt and 1 in mastery-c2.txt. Examples: Perfectionnement 66, exercise 1, items 3–4. Elsewhere the label sits correctly on the en: line.
- Why it matters: the app shows the Spanish line as Spanish, and the voice and the second wave use it.
- Fix: move each label to the en: line, as the rest of the course does.

### 2.11 Speaker gender against voice. **Local**
- Mastery 10 (the critic, "her distance") and Mastery 90 (the speaker, "her stop") are female in the notes, but every voices: letter is m.
- Fix: set the voices to f, or make the notes neutral.

### 2.12 Notes out of dialogue order. **Systematic, minor**
- Lesson 3: note 7 (muy, line 2) comes last.
- Lesson 61: note 5 (yo era el padrino, line 2) comes last.
- Lesson 97: note 4 (line 4) comes after the notes on lines 5–10.
- A rough script check flags about 35 ordinary lessons.
- Fix: renumber the notes in line order. The app lights the line a note is about, so the order matters.

### 2.13 Perfectionnement 5 lacks the culture its text calls for. **Local**
- The twelve grapes, the Puerta del Sol chimes on television and Nochevieja get no note.
- 11 of the 15 notes are on the preterite against the imperfect.
- Course-wide, grammar is about 23% of Perfectionnement notes, which matches the book, so this is one lesson.
- Fix: add culture notes on las uvas and the campanadas from the Puerta del Sol, and on propósitos (New Year's resolutions, beside "purpose"). Merge three of the preterite notes.

### 2.14 Mastery notes mix C2 pragmatics with B1 glosses and self-commentary. **Systematic, minor**
- Good notes: Mastery 10 notes 6 and 10 (o eso dice la carta; correcto as faint praise) and Mastery 90 notes 4 and 16.
- Beside them are B1 glosses:
  - Mastery 10: volver a, para que + subjunctive;
  - Mastery 50: consistir en, the preterite against the imperfect;
  - Mastery 90: tardar en, darse cuenta, the imperfect for a habit.
- And self-referential lines ("the note is there to keep them apart", Mastery 50 note 16; "The sentence says this plainly", Mastery 50 note 13).
- Fix: cut the B1 glosses and use the room for register, collocation and rhetoric. Write notes about the language, not about the note.

### 2.15 Smaller points
- Author asides grow sparse after lesson 66 (66, 75, 83, 95, 99: gaps of 8–12 lessons, against every 4–6 in the book). Add one around 71, 79 and 88, for example before a long lesson or after the hard run of lessons 71–76. **Systematic, minor.**
- Lesson 100's dialogue says "Lee la frase en inglés". If another base is ever added to these lessons, the kept dialogue will be wrong. **Local; it only matters if a base is added.**

## 3. What I could not judge

- Audio, pace and the app's rendering. For example, lesson 24 puts culture.en and aside.en before ex1, against the section order in FORMAT.md. I did not check whether the app minds.
- Lesson lengths and counts, which were measured separately.
- The figured pronunciation beyond spot checks against content/es/pronunciation.md.
- Lessons outside the sample, except through the course-wide grep checks named above. The Latin American lessons (Foundation 92–93; Perfectionnement 37, 43, 50, 55) were not read.
- How the app names the second-wave lesson each day. The course states it only in the asides of lessons 49 and 50.
- The model books themselves. Comparisons rest on the analysis notes, which come from OCR.
