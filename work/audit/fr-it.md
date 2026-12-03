# Quality audit: French for Italian speakers (fr, base it)

Sample read in full (Italian base only): Foundation 3, 9, 16, 24, 28, 33, 44, 52, 61, 70, 79, 88, 97;
Perfectionnement 5, 22, 35, 47, 66; Mastery 10, 50, 90. Neighbouring lessons opened where a point
needed it (Foundation 14, 17, 18, 21, 32, 76, 77, 99, 100; Perfectionnement 8, 20, 37; Mastery 98).
A few course-wide greps back up the points marked systematic. Model: Il Francese senza sforzo and
Perfezionamento del Francese (notes in work/analysis/).

## 1. Verdict

1. The course follows the method: self-contained scenes with a twist from lesson 6, grammar met in a dialogue first, then a note, then tabled in the revision lesson, the second wave from 50, informative texts from about 65 and a farewell in 99–100; Perfectionnement rotates its text kinds as the books do.
2. Strengths: the Italian notes are genuinely rewritten for Italians (gare/gara, salir/salire, magasin, costipato/constipé, addition, cantine/cantina, passer un examen, -iss-/-isc-, Lei vs vous in the imperative, the article before the possessive, «temo che non»), the revision lessons have full tables with lesson references, and the facts in the culture notes and texts are right.
3. Main problems: three culture notes are lost to a format error; the shared texts, written first for Spanish speakers, carry Spanish-only material (and a few untranslated Spanish-base notes) into the Italian base; the word-for-word glosses in brackets have almost vanished from the translations; the Mastery notes and exercise 1 sit well below C1–C2; there are a handful of wrong claims about sounds and words.

## 2. Findings (most serious first)

### 2.1 Three Italian culture notes never reach the learner (local, but it is a defect)
- Lessons: Foundation 78, 79, 80 (content/fr/foundation-b2.txt lines 489, 635, 768).
- What: the text is written on the key line (`culture.it: La Provenza è famosa…`). In src/format.rs a section header must end with the colon (`section_of` uses `strip_suffix(':')`), so this line does not open a new section. It is appended to the `culture.es` text just above it. Italian learners get no cultural note in these three lessons, and Spanish learners see an Italian paragraph after theirs.
- Why it matters: the culture note is part of the lesson (METHOD §1.8), and the Spanish course shows text in the wrong language.
- Fix: move each paragraph to the line under `culture.it:`. Have `--check` reject a section key followed by text on the same line.

### 2.2 Spanish-base material carried into the Italian base (systematic)
- Lessons: Foundation 2 (Madrid), 41 (Valence), 96 (embarrassée/enceinte), 97 (the Pyrenees and Spanish loanwords); Perfectionnement 37, 54 (a candidate from Madrid: carrera, contestar, subir, embaucar), 57 (Spanish proverbs); Mastery 17, 31, 33, 34, 35, 37 (Spanish calques in a cover letter), 96 (Spanish-to-French translation traps: soler, echar de menos, llevar), 97, and revision 98, section 5 «Dallo spagnolo al francese: le trappole».
- What: the dialogues are shared and were written for Spanish speakers, so a run of texts is about the mistakes Spanish speakers make in French. The Italian notes often adapt well: Mastery 33 swaps in Italian traps (collège/collegio, robe/roba, borsa), Foundation 96 n.5 says «qui non c'è trappola», Mastery 96 n.8 says «qui l'italiano sta con il francese». Some notes were translated without being adapted:
  - Perfectionnement 37 n.11: «drache … Non è «doccia», che in francese è douche». This is the Spanish «ducha» trap, and no Italian confuses drache with doccia.
  - Mastery 90 n.2: «témoin vuol dire testimone, non padrino». This is the Spanish wedding «padrino»; for an Italian the testimone is the natural word.
  - Foundation 97 n.6 is built around menú/garaje/chófer. Mastery 98 §5 tables Spanish equivalents (soler) as the traps an Italian has to learn.
- Why it matters: checklist point 7 and the new-base rule (dialogues kept, everything else written for the new reader). These lessons spend an Italian learner's day on another learner's errors.
- Fix: keep the texts and point every note, exercise, task and revision section at the Italian side. Mastery 98 §5 becomes «Dall'italiano al francese» (manquer à vs mancare, depuis/cela fait… que vs «da», avoir l'habitude de, or the Italian traps of Mastery 33). Rewrite P37 n.11 and M90 n.2 (an Italian contrast for témoin is «témoin» as «spettatore/testimone oculare» or «passer le témoin», the relay baton). Rewrite F97 n.6 around Italian loans from French (menù, garage, chauffeur, «autista»). In P54 and M37, give each Spanish error the Italian error that matches it (Mastery 37 n.6 already does: «senza altro da aggiungere»).

### 2.3 The word-for-word glosses in brackets are almost gone (systematic)
- Lessons: all of them. In Foundation dialogues, 6 of the 189 Italian lines in lessons 1–25 carry a literal gloss, all six in lessons 1–2; lessons 26–100 have 4 in 936 lines (25, 43, 53, 97, two of which are not literal glosses). The Spanish base has 17/7/4/3.
- What: lines whose structure differs get only the idiomatic rendering: «Il y a beaucoup de monde» → «C'è molta gente» (F24), «Il est neuf heures du soir» → «Sono le nove di sera» (F9), «Qu'est-ce que vous prenez ?» → «Cosa prendete?» (F17), «Il en reste un morceau», «Ça va ?». The notes sometimes give the literal sense («letteralmente "questo va"», F3), but most such lines have no gloss anywhere.
- Why it matters: METHOD §1.2 and checklist point 4 ask for the literal sense in brackets wherever the languages differ, and the model book does it on nearly every page in lessons 1–50. It is how the learner sees the French structure without a grammar rule.
- Fix: add the round-bracket literal gloss to Italian dialogue lines whose structure differs, at least in lessons 1–50 (il y a, il est … heures, ça va, qu'est-ce que, est-ce que, on, en/y, avoir faim/besoin, ne … pas/plus/jamais), and keep it lighter afterwards.

### 2.4 Mastery notes and exercise 1 are below the level (systematic in the three sampled)
- Lessons: Mastery 10, 50, 90.
- What: about a third of the notes are cognate glosses or A2–B1 grammar. M10: n.4 «émulsion è emulsione», n.13 «accompagné è accompagnato», n.14 «Lui aussi è anche lui». M50: n.14 «peux è la forma di pouvoir», n.15 where ne … rien goes in the passé composé, n.7 «ce garçon». M90: n.5 «voulait dire si rende con voleva dire», n.6 tomber takes être, n.10, n.11. Exercise 1 is five short B1 sentences, often unrelated to the text (M50: bien que, ça te dérangerait, a si clause, none about Belgian French).
- Why it matters: METHOD §3 promises notes on register, pragmatics, irony, rhetoric and precise word choice, and an exercise 1 of «demanding passages … where the exact nuance matters». At C2 these notes waste the learner's attention, and the exercise tests nothing the text taught.
- Fix: cut the gloss notes. Use the room for what the text actually does (M10: the ironic praise vocabulary and the antiphrasis of the closing «sincère» bill; M90: the register of the wedding toast and the comic «rule of three» endings). Build exercise 1 from 2–3 sentence passages of the text or close paraphrases where tone has to survive translation. The tasks with their model answers and Italian-specific rubrics («je vous augure», «faire une question») are good and can stay as they are.

### 2.5 Wrong or misleading statements about sounds (local)
- F24 sounds.it 1: «On y va si dice oⁿ‿i va: la o è nasale e la n non si sente». The pronunciation key says ‿ after a nasal means the n is heard, and the liaison is compulsory (ɔ̃.ni.va). The Spanish note is right («la n de on se une a la y»). Fix: «la n di on si sente e si lega alla y: on‿y va».
- F97 sounds.it 3 (and the Spanish note): «Bidassoa si dice bidaso*a*: la ss doppia si dice una sola s, sorda». Under the Italian key a single s between vowels reads as z, and the dialogue's pron line writes bidasso*a*. Fix the note to bidasso*a*, following the key (ss is voiceless s, not a long consonant).
- Figured numerals: neuvième is nœ*vyèm* in lesson 9 but nø*vyèm* in 19, 29, 39, 49… The vowel is the open œ, as in neuf → nœf. Fix the compound numerals.

### 2.6 «Qui francese e italiano vanno d'accordo» used as a filler, sometimes against the note (systematic)
- Count: 172 notes (Foundation 49, Perfectionnement 72, Mastery 51).
- What: the sentence closes notes where there is nothing to contrast («Il est d'usage de … Qui francese e italiano vanno d'accordo», P13). Three times it contradicts the note it ends:
  - Perfectionnement 35 §2 says the tense sequence «va d'accordo», then two lines later shows French keeping the present subjunctive where Italian says «venissi».
  - Mastery 50 n.9 says French si after a negative question works like Italian sì. The point an Italian needs is the opposite: French must say si, not oui, after a negative question, while Italian has one word for both.
  - Mastery 43 n.3 puts the sentence right after a false friend (sans doute ≠ senza dubbio).
- Why it matters: the contrast notes are the course's strongest asset for this base (checklist 6–7). A stock sentence dilutes them, and in these three places it teaches the wrong thing.
- Fix: delete the sentence where the note shows no real contrast, and rewrite P35 §2, M50 n.9 and M43 n.3.

### 2.7 Errors in the French text or in its translation (local)
- F97: «la rivière Bidassoa». The Bidassoa flows into the sea, so by note 4 of the same lesson («un fleuve è un fiume che arriva al mare») it is a fleuve, and French sources call it «fleuve côtier». Either change the text to «le fleuve Bidassoa» (it is shared with the es base) or soften note 4.
- M50 line 17 «Il demande toujours quelque chose, alors ?» is translated «Allora gli chiede sempre qualcosa?»: the «gli» makes Florian the one asked. It should be «Allora chiede sempre qualcosa?».
- M50 n.11 presents «s'il te plaît» said when handing something over as Arnaud's own habit, «non … una regola di tutto il paese». It is a common Belgian usage, worth a line in the task's glossary.
- M90 line 1 «chers parents» is translated «cari genitori». In a wedding toast it means relatives: «cari parenti». This is also a missed Italian false friend (parents = genitori and parenti); add a note.
- P47 line 10 «Je vous demande que la commune prenne position» is not idiomatic (demander à quelqu'un que + subjunctive). Natural options: «Je demande que la commune prenne position» or «Je vous demande de bien vouloir prendre position». Note 10 has to follow the change.
- F61 n.2: «dopo una preposizione il francese usa le forme forti, elle e non il». The contrast makes no sense for a feminine referent; it is carried over from the es note. Make it «lui e non il; elle resta elle».
- Translations that copy French word order where Italian has its own: F61 «Ti sei innamorato di lei quando?» and ex1 «Penso a te tutto il tempo» (the dialogue itself says «Penso sempre a lei»); M50 and its ex2 «Alla fine di due settimane» («Dopo due settimane»); M90 «Non ho l'abitudine dei discorsi» («Non sono abituato a fare discorsi»); P47 «Non si zittisce che dopo le nove» («Tace solo dopo le nove»), «Insediata da tre mesi» («Da tre mesi abito nel comune»). The literal sense belongs in brackets (2.3), not in the idiomatic line.

### 2.8 References that point to the wrong place (local)
- F16 n.5: «la tabella completa arriva nella lezione 17». Lesson 17 has no table; prendre is tabled in revision 21, §2. Change 17 to 21.
- F100 n.2: «dalla 52 in poi, ogni giorno si ripassa la lezione n − 49; la 52 torna alla 3, e la 100 alla 51». This describes the wave inside the course, while the line is about the 49 days after lesson 100, when lessons 52–100 come back one a day. Rewrite: «da domani torna una lezione al giorno, dalla 52 alla 100».
- The other references I checked are right (lessons 2, 3, 6, 8, 10, 11, 13, 14, 15, 18, 29, 30, 31, 40, 43, 44, 53, 59, 60; Perfectionnement 8 n.5, 20 n.14, 37 n.12–13; Fondamenti 33, 47, 76, 89).

### 2.9 Notes out of dialogue order (systematic, low)
- F52: note 6 (les devoirs, line 1) comes after note 5 (line 11), and note 8 (line 10) after note 7 (line 12). P22: note 9 (sentences 2 and 6) comes after notes on sentences 8–11, and note 12 (sentence 14) after 19. P66: note 12 (sentence 12) is last.
- A check on the «(frase N)» tags finds disorder in 20 Perfectionnement lessons (3, 6, 8, 22, 23, 24, 26, 36, 39, 40, 41, 43, 46, 57, 59, 65, 66, 67, 68, 69) and 17 Mastery lessons (2, 3, 5, 6, 22, 23, 31, 34, 37, 38, 39, 44, 45, 46, 51, 79, 94). Some of these come from notes on several sentences; P22 and P66 are real cases.
- Fix: reorder by first sentence cited (checklist 6). A `--check` warning on decreasing «frase» numbers would catch the rest.

### 2.10 Format and voice slips (local)
- Two notes are merged onto one line, so the second number never starts a note: F44 «…seguire» il cliente.4. Le voici» and M16 «…ha lo stesso scopo.2. Découvrez…». Add the line break.
- F9: `voices: f m f m f m f` gives Léa (line 2, the person called «Allô, Léa ?») a male voice. Use m f m f m f m. This is shared with the es base.

### 2.11 French words in Foundation and Perfectionnement notes are not set off (systematic, low)
- What: French words stand bare inside Italian sentences, and they collide with Italian homographs: «Quelqu'un è «qualcuno», e qui è il relativo di soggetto» (F33 n.2, read as «and here it is…»); «con qui dopo la preposizione» (F61 n.1). Mastery already puts French words in «»; the model book uses italics.
- Fix: quote French words in «» or bold them in notes, at least the homographs (qui, la, le, a, ne, si, de).

### 2.12 Minor consistency points (local)
- The second wave is «seconda ondata» in Foundation (the Assimil term), but «seconda onda» in the Perfectionnement 49 aside and «l'onda della Padronanza» in Mastery 49. Use «ondata» throughout.
- F97 n.2 says «il passato semplice». F88 says «passé simple, il passato remoto»; keep that wording.
- F99–100: the titles use vous («Gardez le contact», «À vous de jouer !») while the texts and title.it use tu.
- Author's asides: Foundation has 13 (none between 62 and 75, and none from 90). Perfectionnement and Mastery have one each (lesson 49). The model Perfezionamento has a short one every 4–6 lessons; one or two more per course would match it.

## 3. What I could not judge

- Audio, voice pacing and whether the recordings match the figured lines; I read the voices lines only.
- Lesson lengths and counts (measured separately). The short Foundation lines against the model book's 110–150 words are already an open question with the user.
- The full grammar route: I checked the route through the sampled lessons and their references, not every first appearance across 100 lessons. For example, I did not verify that every form used in exercises 1–2 had been met.
- The figured pronunciation line by line beyond the sample (lessons 3, 9, 16, 24, 28 checked against the key; later lessons give new words only).
- The Spanish base, except where comparing it showed an Italian note had been carried over.
- Whether the Mastery C2 lessons outside the three sampled have the same note-level problem; the pattern held in all three.
