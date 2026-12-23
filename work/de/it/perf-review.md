# Reviewing one week of the German Perfectionnement for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of this course (new files in work/de/it/perfectionnement/), following the brief work/de/it/perf-writer.md and the plan work/de/it/perfectionnement.md. You review and fix those lessons in place, to the standard of the model, work/de/it/perfectionnement/001.txt.

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's opening sections, its grammar path table, the week's blocks, the model, and the last two lessons before the week once.

2. **The faults no tool sees.** check_de.py and LanguageTool let through «ich helfe die Frau», «weil ich habe keine Zeit», «wegen dem Regen» and a report in the wrong Konjunktiv. So read every German line of the week, one by one, in the text, ex1, ex2 (with its blanks filled in) and the German quoted in notes and tables, and ask of each:
   - **which case does the verb want?** (the list in "German to keep exact", point 1);
   - **where is the verb?** second in a statement with the subject behind it, last in a clause, before two infinitives, right after the comma when a clause comes first, but in its own order after «wer / was / wohin ... auch»;
   - then the points of this stage: the genitive after wegen, trotz, während, statt, aufgrund, innerhalb, dank and the official ones; Konjunktiv I, or II where it looks like the indicative, in every verb of a report; the accusative pronoun before the dative one; the dative that stays a dative in the passive; the apposition and als + noun in the right case; deren and dessen with the adjective after them; the participle phrase about the subject of the main clause.
   The report says so for each lesson: "003: N German lines read for case and verb place, M corrected", with each correction. A lesson without that line in the report has not been reviewed.

3. For each lesson of the week, read the whole file against its plan block and fix, directly in the file:
   - the German natural, as people in Germany say or write it in that register; every sentence makes sense in its place; idioms in their real shape and sense; nothing translated from Italian; Austrian and Swiss words only in 25 and 47;
   - the block kept: the «» sentences of the scene, every form and word of Grammar and Words in a line of the text, the last line word for word and not given away earlier, the kind of text; no form that the path brings later unless the block has it;
   - the scene: facts, times and sums agree from line to line; each line answers the one before; no line that only fills the count; a story keeps its tense;
   - real people and places: only the block's facts. What the plan marks "to check with a source" is checked by the coordinator: leave it as the block has it, cut whatever the writer added to it, and name it in the report;
   - voices: as many letters as lines, f and m in turn in a dialogue, one letter in a text; Sie / du steady and matched by lei / tu, voi;
   - Italian natural, tu to the learner; it shows the grammar when Italian has it; literal brackets only where they teach; German inside «» in notes and asides, no «» in `it:` lines; no English; "Fondamenti", never "Foundation";
   - notes: six to eight, never more; in the order of the lines, each quoting its line as it stands now; what the block calls "explained" explained whole; every claim true for the very forms quoted (when unsure, cut it); new nouns with article and plural, new verbs with their forms; every "(Fondamenti, lezione N)", "(lezione N)", "(frase N)", "(nota N)" opened (`python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'`, and on work/de/it/perfectionnement); the plan's labels nowhere;
   - word lessons: the eighth note is the list, one line each, with the right numbers;
   - ex1 and ex2: five + five, new sentences, words met (first_seen.py on both folders), one right answer per blank, settled by the Italian, nothing copied from the text or the notes;
   - the revision lesson: the plan's sections in its order, every item in its table, every cell filled, every example copied from the lesson cited as it stands after your corrections; "Completamento" only for what no text holds (grep first); five + five; no dialogue, no voices line;
   - no `pron.it:`, `numeral.pron.it:`, `sounds.it:` or `culture.it:` anywhere; `aside.it:` only where the block has it.

4. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/check_de.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_de.py --unknown FILE...`: read every line it prints; each is a name, a right word it does not know, or a fault;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 de it perfectionnement:<first>-<last>`: LanguageTool in de-DE and Italian. Read all its findings; some are false alarms (spoken forms, names, a sentence that ends with a noun list);
   - `python3 -I work/tools/lengthen_check.py work/de/it/perfectionnement work/de/it/perfectionnement <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/de/it/perfectionnement/*.txt`: "0 problems"; the title of the revision lessons is the only one that may come back;
   - `python3 work/tools/voices.py work/de/it/perfectionnement --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".
   Never run figure_de.py or progression.py for this course.

5. After the last tool run, read once more, for case and verb place, every German line you changed, and check the notes, the revision table and the exercises that quote it.

6. Append to work/de/it/perf-writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean): one line each, the general rule first, then the lesson and the words where it happened. Do not edit any other section of the brief.

Write only the week's lesson files and that one section of the brief; no git, no cargo, no PDF, no other agents. Report in at most 15 lines: the case and verb-place line for each lesson, what else you fixed, by lesson, the facts to check with a source as they now stand, and anything you could not settle.
