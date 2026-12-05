You write the book of the French Mastery course for Spanish speakers (standard French of France, C1 to C2; everything for the learner in the Spanish of Spain), in the repository /home/plugga404/Documents/VS_files/personal/projects/marea. The 100 lessons are finished and approved: work/fr/es/mastery/001.txt to 100.txt (revision lessons 7, 14 ... 98; closing letter 99 and essay 100). The same lessons are merged in content/fr/mastery-c1.txt and content/fr/mastery-c2.txt.

Read first:
1. content/vi/appendix-mastery.es.txt in full: the model for every section (layout, tone, length, the Spanish voice). It is the Vietnamese course for Spanish speakers; copy its format, never its Vietnamese-specific content. content/pt/appendix-mastery.it.txt (Portuguese for Italian speakers) is a second model, for how a Romance language is set against the learner's own.
2. content/fr/appendix-perfectionnement.es.txt (the French Perfectionnement book for Spanish speakers): what the learner already has, and the Spanish style of this pair ("Fundamentos", "Perfeccionamiento", "Maestría", "la oleada").
3. work/fr/es/mastery-writer.md (the course's rules) and work/fr/es/mastery.md (the plan: the week titles and the revision sections).
4. All fourteen revision lessons (007, 014, ..., 098) in full: their numbered sections and tables are the backbone of the grammar. Then the notes of the other lessons where a section needs them.
5. The raw skeleton in work/fr/es/appendix-mastery/: grammar.tsv (revision section title, revision lesson, lessons it names) and forms.tsv.

Write content/fr/appendix-mastery.es.txt, starting:

    course: fr
    stage: mastery
    base: es

and then these sections, in Spanish (tú to the learner, Spanish of Spain, no English words):

== intro
As in the vi model's intro, adapted: what Mastery is (100 lessons from C1 to C2, each a text complete in itself: speeches, letters, the press, essays, poems and songs, transcripts, satire), whom it is for, how it is presented (the open tasks with their rubric, the revisions every seventh lesson), how to use it (the Mastery wave from lesson 50, lesson n − 49 comes back: read the Spanish and rewrite the French with the same sense, tone and effect, then compare; the Perfeccionamiento wave goes on meanwhile if the learner came from there), and the end of the book.

== grammar
14 to 18 sections `## N Title` (Spanish), grouping by theme what the revision lessons explain (one or two sections per week is the natural shape: register and understatement; tenses of narration and the literary tenses; the press and reporting verbs; cause and consequence; typography; periphrasis and false friends; administrative and legal French; the language of knowledge and hedging; the French of Belgium, Switzerland, Québec and Africa; humour, homophones and wordplay; verse, song and free verse; the editorial, headlines and the fait divers; spoken French, dislocation, markers, texting; tact: condolences, apologies, speeches; the history of the language, the Académie and spelling). Use only what the revision lessons and notes contain; drop a theme they do not treat. Each section: one paragraph that states the rule exactly as the lessons do (no new claims, no "siempre / nunca" the lessons do not make), ending with "(lecciones N, N, N)"; then a table `| Forma | Ejemplo | Lección |` whose examples are quoted exactly, as a continuous piece of one `- ` line (dialogue or exercises, brackets removed), with the lesson where they appear. Never cut words out of the middle of a quote. Every example must be findable in that lesson: grep it.

== index
One line per topic, `tema en español | lesson numbers`, sorted alphabetically as in the models, 80–130 lines. The numbers are the lessons that explain the point in their notes plus the revision lesson that sums it up. Every number must be a lesson that exists (1–100) and really treats the topic: check.

== phrases
`expresión francesa | sentido en español | lessons`, sorted in French alphabetical order (accents ignored, as a dictionary does; follow the models for a leading article or "se"), 150–300 lines: idioms, fixed phrases, formulas (of letters, condolences, speeches, administration, the press, parliament), connectors and the familiar and regional expressions the notes explain (marked: familiar, Bélgica, Suiza, Quebec, África, as the lessons mark them). The FIRST lesson number must be a lesson whose `- ` lines (dialogue or exercises, brackets removed) contain the expression exactly as written, or one of its forms written in brackets after it as the earlier books do (the app's test checks this). The Spanish is the meaning the notes give, short, the idiom in its real sense; give Spain's idiom where the notes give one, and only idioms that really exist. Later numbers: other lessons whose texts use it.

Rules: everything in Spanish except the French forms; French always with its correct accents; no fact or rule the lessons do not contain; no quotation of copyrighted text; no real person, paper or organisation given words the lessons do not give them.

Strict limits: create or edit only content/fr/appendix-mastery.es.txt. Never touch src/, work/, other content files. Never run git or cargo. You may run grep, python3 -I to check your own file against the lessons, and read files.

Before finishing: check every table example and every first lesson in `== phrases` against work/fr/es/mastery/NNN.txt with a script (substring of a `- ` line, brackets removed, case-insensitive), and fix every miss. Report briefly: number of grammar sections, table rows, index lines, phrases; anything you were unsure of.
