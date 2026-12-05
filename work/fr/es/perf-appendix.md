You write the book of the French Perfectionnement course for Spanish speakers (standard French of France, B2 to C1; everything for the learner in the Spanish of Spain), in the repository /home/plugga404/Documents/VS_files/personal/projects/marea. The 70 lessons are finished and approved: work/fr/es/perfectionnement/001.txt to 070.txt (revision lessons 7, 14 ... 70; word lessons 1 faire, 9 prendre, 15 mettre, 25 tenir, 33 passer, 40 tête, 45 coup, 53 œil, 60 pied).

Read first:
1. content/vi/appendix-perfectionnement.es.txt in full: the model for every section (layout, tone, length, the Spanish voice). It is the Vietnamese course for Spanish speakers; copy its format, never its Vietnamese-specific content. content/pt/appendix-perfectionnement.it.txt (Portuguese for Italian speakers) is a second model, for how a Romance language is set against the learner's own.
2. content/fr/appendix-foundation.es.txt (the French Foundation book for Spanish speakers): what the learner already has, and the Spanish style of this pair.
3. work/fr/es/perf-writer.md (the course's rules) and work/fr/es/perfectionnement.md (the plan).
4. All ten revision lessons (007, 014, ..., 070) in full, and the nine word lessons with their expression lists at the end of the notes.
5. The raw skeleton in work/fr/es/appendix-perf/: grammar.tsv (revision section title, revision lesson, lessons it names) and forms.tsv.

Write content/fr/appendix-perfectionnement.es.txt, starting:

    course: fr
    stage: perfectionnement
    base: es

and then these sections, in Spanish (tú to the learner, Spanish of Spain, no English words, "Fundamentos" for the first course, "Perfeccionamiento" for this one):

== intro
As in the vi model's intro, adapted: what this course is (70 lessons from B2 to C1, each a text complete in itself, of many kinds: word lessons, portraits of regions and cities of France and of the French-speaking world, artists and history, dialogues, satire, jokes, letters, a poem); how to study a lesson; the second wave of Fundamentos that goes on, and this course's own wave from lesson 50; the revision lessons; the registers; the end of the book.

== grammar
14 to 18 sections `## N Title` (Spanish), grouping by theme what the revision lessons explain: faire and the causative; the subjunctive in full (feelings, judgement, will, after a superlative, after concessives, the past subjunctive, the imperfect and pluperfect subjunctive to recognise); the ne explétif; relatives after a preposition (lequel, auquel, duquel, dont, où); the tenses of narration and the literary tenses (passé simple in all persons, passé antérieur); reported speech and the concordance of tenses; conditions (à condition que, pourvu que, au cas où, à moins que); the conditional of hearsay; participle and gerund, the verbal adjective; nominalisation and headline French; the registers (familiar, standard, formal, written) and administrative French; letters; Belgian, Swiss, Québec and African French; false friends and anglicisms; proverbs and idioms with their Spanish twins; counting French verse; connectors of argument; the nine word families as one table pointing to the word lessons. Use only what the revision lessons and notes contain; drop a theme they do not treat. Each section: one paragraph that states the rule exactly as the lessons do (no new claims, no "siempre / nunca" the lessons do not make), ending with "(lecciones N, N, N)"; then a table `| Forma | Ejemplo | Lección |` whose examples are quoted exactly, as a continuous piece, from the lessons' texts (dialogue or exercises) with the lesson where they appear. Every example must be findable in that lesson: grep it.

== index
One line per topic, `tema en español | lesson numbers`, sorted alphabetically as in the models, 60–120 lines. The numbers are the lessons that explain the point in their notes plus the revision lesson that sums it up. Every number must be a lesson that exists (1–70) and really treats the topic: check.

== phrases
`expresión francesa | sentido en español | lessons`, sorted in French alphabetical order (accents ignored, as a dictionary does; a leading article or "se" ignored for the order only if the models do so), 150–300 lines: the expressions of the word lessons' lists, and the idioms, proverbs, fixed phrases and formulas explained in the other lessons' notes. The FIRST lesson number must be a lesson whose dialogue or exercises contain the expression exactly as written, or one of its forms written in brackets after it as the Foundation book does (the app's test checks this: grep the `- ` lines of that file, which include ex1/ex2 items). The Spanish is the meaning the notes give, short, the idiom in its real sense; give Spain's idiom where the notes give one. Later numbers: other lessons whose texts use it.

Rules: everything in Spanish except the French forms; French always with its correct accents; no fact or rule the lessons do not contain; no quotation of copyrighted text.

Strict limits: create or edit only content/fr/appendix-perfectionnement.es.txt. Never touch src/, work/, other content files. Never run git or cargo. You may run grep, python3 -I to check your own file against the lessons, and read files.

Before finishing: check every table example and every first lesson in `== phrases` against work/fr/es/perfectionnement/NNN.txt. Report briefly: number of grammar sections, index lines, phrases; anything you were unsure of.
