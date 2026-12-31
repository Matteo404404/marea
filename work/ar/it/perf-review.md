# Reviewing one week of the Arabic Perfectionnement for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of this course (new files in work/ar/it/perfectionnement/), following the brief work/ar/it/perf-writer.md and the plan work/ar/it/perfectionnement.md. The texts are copied from the plan; the writer's own are the Italian, the notes, the exercises, the tables. You review and fix those lessons in place, to the standard of the model, work/ar/it/perfectionnement/001.txt.

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's opening sections ("How the Arabic is written here" is the rule for every ending), its grammar path table, the week's blocks, the model, and the last two lessons before the week once.

2. **The faults no tool sees.** Tested in the first course on 110 planted faults of 24 kinds.
   - *Seen for certain* by check_ar.py: an inner vowel that makes no word, a missing or wrong hamza, ى for ي, ه for ة; لَمْ with anything but the short form; أَنْ with an indicative; a plural in a note that is not the dictionaries'; a missing link before the article; هٰذَا before a feminine in ة; most wrong numbers.
   - *Only in its `--unknown` list*: an ending written where nothing links it (البَيْتُ كَبِير), the verb in the plural before its subject, the article on both nouns of a chain, a predicate of the other gender, زُجَاجَة مَاء without its link. Only LanguageTool: some numbers, some prepositions.
   - ***Seen by no tool***, so read every Arabic sentence of the week, one by one, in ex1, ex2 (with its blanks filled in), the examples of the notes, the tables, and once also the text, and ask of each, in this order:
     1. **another real word**: is each word the one meant, vowel by vowel (نَفْس or نَفَس, مُدَرِّسَة or مَدْرَسَة, عَلِمَ or عَلَّمَ, كَتَبَ or كُتِبَ, جَمَل or حَمَل)? Compare with the plan's Words, not with your ear;
     2. **-an**: on the object without article and its adjective, after كَانَ, لَيْسَ, on how, why and in what (أَكْثَر هُدُوءًا), and nowhere else;
     3. **the case written in a link**: who acts -u, the object and after أَنَّ, إِنَّ, لَعَلَّ, لَيْتَ, كَانَ -a, after a preposition and second in a chain -i; أَبُو, أَبَا, أَبِي; ذُو, ذَا, ذِي; -ūn or -īn;
     4. **agreement**: the adjective and the verb with a noun that stands before a word or two; things in the plural = one woman; women in the plural (يَعْرِفْنَ) only from 40; a feminine without ة;
     5. **the article in a chain**, also with an adjective first (طَوِيلُ القَامَة): only the last noun has it, or has the pronoun;
     6. **the preposition the verb wants**: compare with a text;
     7. **what the week's structure wants after it**: كَادَ and ظَلَّ a plain present, أَوْشَكَ أَنْ + form in -a, مَا إِنْ + past … حَتَّى, إِنْ and مَنْ two short forms or two pasts, فَـ before what is no such verb, سِوَى and إِلَّا after a negation, لَوْلَا + noun … لَـ, أَنَّ + noun, أَنْ + verb;
     8. **register**: a written word (بَيْدَ أَنَّ, يُرْجَى, تَمَّ + noun) in a sentence said at the table, or the other way round;
     9. **"essere" and "avere" put in**, an Italian order, an Italian idiom word for word;
     10. **is it Arabic?** Would somebody say or write this sentence, in this place, today? An exercise built from met words is often correct and never said. Replace it with one that people say, built from a line of a text.
   The report says so for each lesson: "003: N Arabic sentences read for word, -an, case, agreement, article, preposition, structure, register, naturalness, M corrected", with each correction. A lesson without that line in the report has not been reviewed.
   - **In a text said with all its endings** (17, 25, 32, 39, 46, 53, 60, 67) read each ending of the dialogue once against the plan, and in the notes that quote it; the exercises have the usual rule.

3. For each lesson of the week, read the whole file against its plan block and fix, directly in the file:
   - the text is the plan's, sign for sign (plan_ar.py). A line of the plan that is wrong or that nobody would say is corrected in the lesson **and** in the plan's block (Dialogue, Last line, header count), plan_ar.py and check_ar.py are run on both, and the report names it first. This is the only thing you may change in the plan;
   - the Italian natural and in the register of the Arabic, every word of the line rendered, nothing added; who does what; tu or Lei as the scene asks, the same through the lesson, title and notes too, with its capitals; gender, number and tense steady; literal brackets only where they teach, one pair a line; no Arabic and no «» in `it:` lines; no English; "Fondamenti", never "Foundation";
   - notes: six to eight, never more, under 90 words each (the list of a word lesson excepted), in the order of the lines, each quoting its line as it stands, with its transliteration and the right "(battuta N)"; what the block calls "explained" explained whole, clause by clause, tables of the Grammar field included; every claim on grammar, sense, register, root and fact true for the very form quoted (when unsure, cut it); new nouns with their plural, new verbs with both forms, the plan's or those of `check_ar.py --say`; every "(Fondamenti, lezione N)", "(lezione N)", "(battuta N)", "(nota N)" opened (`python3 -I work/tools/first_seen.py work/ar/it/foundation 'شُكْرًا'`, and on work/ar/it/perfectionnement), none that points forward; the plan's labels nowhere;
   - words without vowels only after "senza vocali:", and copied from the plan's "As printed" line or from the text; about one lesson out of two has such a note, every lesson whose Notes field asks for it;
   - terms: possessivo, pronome attaccato, desinenza, "la -u, la -a, la -i", catena, nome del verbo, plurale irregolare, battuta; never nominativo, masdar, iḍāfa, suffisso, frase N, riga N;
   - word lessons: the eighth note is the list, complete, with the right numbers;
   - the twist: no title, translation or note gives it away before the last line (lesson 69 looks back on purpose);
   - ex1 and ex2: five + five, new sentences of the length the brief asks (count them), at least three of each on this lesson's structure and three blanks on it, words met in a text (plan_ar.py lists the others), one right answer per blank, settled by the Italian, whole words in the brackets, no blank that turns on a vowel, a hamza, ة or ى, nothing copied from the text or the notes, no filler;
   - the revision: the plan's sections in its order, every item in its table, six columns at most, every cell filled, every example copied from the lesson cited as it stands after your corrections, `refs:` on every line, new words named in the opening lines, "Completamento" one short sentence and only for what no text holds (grep first), no exercises, no closing line;
   - real people, places and facts: only the block's. The coordinator has looked them up ("checked"): the note keeps the caution the block asks for ("molte", "si racconta", "probabilmente"), never names the source; cut whatever the writer added; nothing on politics, conflicts or religion;
   - no `sounds.it:` or `culture.it:` anywhere; `aside.it:` only where the block has it.

4. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/plan_ar.py work/ar/it/perfectionnement.md FILE...` must print nothing;
   - `python3 -I work/tools/check_ar.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_ar.py --unknown FILE...`: read every line it prints. "a rare reading" of a word that stands in the plan is right; "an ending that nothing asks for", "does the adjective speak of it?", "the verb before its subject", "two nouns with the article" are faults nine times in ten;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 ar it perfectionnement:<first>-<last>`: LanguageTool reads the text without vowels, and the Italian side. Read all it prints; many are false alarms (it wants every nominal sentence turned round);
   - `python3 -I work/tools/translit_ar.py FILE --write` after any change to an Arabic sentence: it only adds missing lines, so first delete the old `pron:` of what you changed;
   - `python3 -I work/tools/table_zh.py work/ar/it/perfectionnement <last> <last>` for the revision (it reads Arabic too): an example with a lesson number (`7`, or `Fondamenti 95`) stands in that lesson's text; only pieces of words may remain;
   - `python3 -I work/tools/lengthen_check.py work/ar/it/perfectionnement work/ar/it/perfectionnement <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/ar/it/perfectionnement/*.txt`: "0 problems"; the title of the revisions is the only one that may come back;
   - `python3 work/tools/voices.py work/ar/it/perfectionnement --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".
   Never run progression.py for this course: plan_ar.py reports the words not met.

5. After the last tool run, read once more, for the points of 2, every Arabic sentence you changed, and check the notes, the tables and the exercises that quote it.

6. Append to work/ar/it/perf-writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean): one line each, the general rule first, then the lesson and the words where it happened. Do not edit any other section of the brief.

Write only the week's lesson files, that one section of the brief, and a plan line you had to correct; no git, no cargo, no PDF, no other agents. Never open a file named pron-key*. Report in at most 15 lines: plan lines corrected, the reading line for each lesson, what else you fixed, by lesson, and anything you could not settle.
