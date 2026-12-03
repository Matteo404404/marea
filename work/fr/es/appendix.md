You write the book around the French Foundation course for Spanish speakers (standard French of France; all Spanish text in the Spanish of Spain), in this repository. The 100 lessons are finished and approved: work/fr/es/foundation/001.txt to 100.txt (revision lessons 7, 14 ... 98; texts and farewell 50, 65, 69, 74, 80, 83, 88, 89, 95, 97, 99, 100).

Read first:
1. content/vi/appendix-foundation.es.txt in full: the model for every section (layout, tone, length, Spanish voice). It is the Vietnamese course for Spanish speakers; yours is the French course for Spanish speakers. Copy its format exactly; never copy its Vietnamese-specific content. content/pt/appendix-foundation.it.txt (Portuguese for Italian speakers) is a second model for a Romance language: look at its grammar sections for how a Romance language is set against the learner's own.
2. content/fr/pronunciation.md, section "Para hispanohablantes": the key (bold stress *…*, ë and (ë) for the e muet, è, O for the open o, ü ø œ, ‣ for a long vowel, the nasals aⁿ èⁿ oⁿ œⁿ, ‿ for liaison, ž, sh, y, ñ).
3. work/fr/es/writer.md (the course's rules, including every "Rules added after week N") and work/fr/es/foundation.md (the plan).
4. All fourteen revision lessons (007, 014, ..., 098) in full.
5. The raw skeleton: work/fr/es/appendix-foundation/forms.tsv (every word form of the dialogues with the lessons where it appears, first one first) and grammar.tsv. For the grammar, read the numbered sections of the revision lessons' notes.es directly.

Write content/fr/appendix-foundation.es.txt, starting:

    course: fr
    stage: foundation
    base: es

and then these sections, in Spanish (tú to the learner, Spanish of Spain, no English words):

== intro
As in the model: ## Bienvenido (what the course is: 100 lessons, one a day, the standard French of France; where Belgium, Switzerland or Québec differ the notes say so), ## Algunos consejos (the model's advice, adapted: half an hour a day, the first lessons are the strangest — the nasals, the ü, the silent letters —, don't learn by heart, speak aloud, go on when something is unclear, listen to French outside the course, enjoy the jokes, and the Spanish speaker's trap: French looks close to Spanish, and the false friends are many), ## Cómo se estudia una lección (the app's steps, as in the model, in Spanish), ## La pronunciación figurada (the 🔈 line: Spanish respelling of the whole sentence in lessons 1–28, then only the new words; the stressed syllable in bold, the e muet as ë, the open vowels, the nasals with ⁿ, the liaison with ‿; then the learner reads the French spelling; the key is the page "Pronunciación"), ## El repaso (every 7th lesson), ## Las dos olas (from lesson 50, one earlier lesson a day, as lesson 50's aside says), ## Al final del libro (grammar, index, words, expressions).

== grammar
14 to 18 sections `## N Title` (Spanish), grouping by theme what the revision lessons explain: être and avoir; articles, the partitive and de after a negation; gender, plural and agreement of adjectives (plurals in -x); the negations (ne … pas, jamais, plus, rien, personne, the ne dropped in speech); questions (three ways, inversion, quel, lequel, n'importe); pronouns (subject, tonic, object le la les lui leur, y, en, their order, the imperative); possessives and demonstratives (mon, ce, celui, le mien); the verbs in the present (-er, -ir with -iss-, -re, the irregular ones met) and reflexives; the passé composé with avoir and with être, the agreement of the participle; the imperfect against the passé composé; the future, aller + infinitive, the futur antérieur, quand + future; the conditional, si + imperfect, the conditional past; the subjunctive and what calls it; relatives (qui, que, dont, ce qui / ce que, lequel); time (depuis, il y a, the clock, dates, numbers); the passé simple to recognise and the passive; register and false friends. Each section: one paragraph that states the rule exactly as the lessons do (no new claims, no "siempre / nunca" the lessons do not make), ending with "(lecciones N, N, N)"; then a table `| Forma | Ejemplo | Lección |` whose examples are quoted exactly from the lessons' texts (dialogue or exercises) with the lesson where they appear. Every example must be findable in that lesson: grep it.

== index
One line per topic, `tema en español | lesson numbers`, sorted alphabetically as in the model, 80–140 lines. The numbers are the lessons that explain the point in their notes plus the revision lesson that sums it up. Every number must be a lesson that really treats the topic: check.

== words
`palabra francesa | traducción española | lessons`, sorted in French alphabetical order (accents ignored for the order, as a French dictionary does), 600–1000 lines, as in the model's `== words`. Use forms.tsv: one line per word in its dictionary form where the lessons show it (the infinitive for a verb met in several forms, the masculine singular for an adjective, the noun with its article: le, la, l' (m.) or l' (f.)), with the correct accents. The translation is the meaning the lessons give, short; mark the false friends the notes point out. The FIRST lesson number must be a lesson whose dialogue or exercises contain the word or one of its forms (the app's test checks this: grep the `- ` lines of that file). Later numbers: a few other lessons whose texts use it.

== phrases
`expresión francesa | sentido en español | lessons`, sorted the same way, 120–250 lines: fixed phrases, idioms, greetings and formulas the notes explain (s'il vous plaît, il y a, avoir faim, faire les courses, ça marche, il faut, n'importe quoi, je vous en prie…). Same rule for the first lesson number.

Rules: everything in Spanish except the French forms; French always with its correct accents; no fact or rule the lessons do not contain; no figured pronunciation in the tables.

Strict limits: create or edit only content/fr/appendix-foundation.es.txt. Never touch src/, work/, other content files. Never run git or cargo. You may run grep, python3 -I to check your own file against the lessons, and read files.

Before finishing: check every table example and every first lesson in `== words` and `== phrases` with grep against work/fr/es/foundation/NNN.txt. Report briefly: number of grammar sections, index lines, words, phrases; anything you were unsure of.
