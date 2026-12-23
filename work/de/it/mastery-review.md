# Reviewing one week of the German Mastery for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of this course (new files in work/de/it/mastery/), following the brief work/de/it/mastery-writer.md and the plan work/de/it/mastery.md. You review and fix those lessons in place, to the standard of the two models, work/de/it/mastery/001.txt (a text) and 002.txt (a dialogue).

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's opening sections, its thread table, the week's blocks, the two models, and the last two lessons before the week once.

2. **First reading, German: the faults no tool sees.** check_de.py and LanguageTool let through «ich helfe die Frau», «weil ich habe keine Zeit», «wegen dem Regen», a report in the wrong Konjunktiv and an idiom that does not exist. So read every German line of the week, one by one, in the text, ex1, ex2 (with its blanks filled in), the task models and the German quoted in notes and tables, and ask of each:
   - **which case does the verb want?** (the list in "German to keep exact", point 1);
   - **where is the verb?** second in a statement with the subject behind it, last in a clause, before two infinitives, first in a condition without «wenn», right behind «als» in «als gingen wir», right after the comma when a clause comes first, but in its own order after «wer / was / wohin ... auch»;
   - then points 3 to 9: the genitive prepositions; Konjunktiv I, or II where it looks like the indicative, in every verb of a report, of minutes, of a court case; the order of pronouns; the dative that stays a dative in the passive; the long noun phrase, ending by ending; deren and dessen; the participle phrase about the subject of the main clause; the noun with its right verb.
   The report says so for each lesson: "003: N German lines read for case and verb place, M corrected", with each correction. N counts every line you read: items + 10 + task models. A lesson without that line in the report has not been reviewed.

3. **Second reading, sense: every line of every text, against the line before and the line after.** Ask of each: who says it, to whom, what does it answer, could a German say it here? Then:
   - no line stands between a question and its answer, a set-up and its reason, the last exchange and the finale: take it out or move it;
   - a line that only fills the count, a general remark with no object, a «trotzdem» or «deshalb» with nothing behind it: replace it with content from the block's English, or cut it;
   - two people mixed up, a «Sie», «er» or «dort» that points to the wrong one, a fact that another line denies, clock times and sums that do not add up: write the cast, the clock and the sums on a list and check them;
   - the finale: which word and which sense does it turn on? Search the file for them. No earlier item, no Italian line, no title.it, no note before the last one may say it or draw the conclusion; no helpful word points at it.
   The report says for each lesson: "003: read for sense, K lines changed or cut", and why.

4. **Third reading, the Italian alone**, from the first `it:` line to the last, without the German: natural, in the right register, tu to the learner, and the last line lands for a reader who knows no German. Where the words are translated and the joke or the idiom is lost, rewrite, or give the literal sense in a bracket.

5. For each lesson, read the whole file against its plan block and fix, directly in the file:
   - the block kept: the «» sentences in their order, every turn of the scene, every form the Language line *brings* in an item of the text, the last line word for word, the kind of text and its real form; verses exactly as the block has them;
   - the register of the block held from the first item to the last; particles that do some work; local, old, Berlin and youth words only where the block has them, each named in a note;
   - real people, places and works: only the block's facts, no more surely than the block states them. What the plan marks "to check with a source" is checked by the coordinator: leave it as the block has it, cut whatever the writer added to it, and name it in the report;
   - voices: as many letters as items, f and m in turn in a dialogue, one letter in a text, or the pattern of the block's Voices field; Sie / du steady and matched by lei / tu, voi;
   - notes: ten to twelve, fourteen at most, forty to ninety words each; in the order of the lines, each quoting its line as it stands now; the step explained whole; every claim true for the very forms quoted (when unsure, cut it); no invented origin of an idiom; new nouns with article and plural, new verbs with their forms; every "(Fondamenti, lezione N)", "(Perfezionamento, lezione N)", "(lezione N)", "(frase N)", "(nota N)" opened (`python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'`, and on the other two folders); the plan's labels nowhere;
   - ex1 and ex2: five + five, new sentences, words met, one right answer per blank, settled by the Italian, nothing copied from the text, the notes or the tasks; at least six of the ten practise the step the Language line brings: say for each lesson which six;
   - tasks: the instruction is the block's; the model does what the instruction says, agrees with the facts of the text, meets every point of its rubric (tick them one by one) and has the length asked, counted, within a fifth; the rubric has four or five points a learner can tick;
   - the revision lesson: one new scene with new people that can happen, a detail early that pays off in the last line; `refs:` on every item, to lessons of this week that really hold the word or device; the plan's sections in its order, every item in its table, every cell filled; **every example a whole sentence copied from the lesson cited as it stands after your corrections, never cut**; an empty line before section 1; "Completamento" only for what no text holds (grep first); no ex1, no ex2; one task;
   - no `pron.it:`, `numeral.pron.it:`, `sounds.it:` or `culture.it:` anywhere; `aside.it:` only in 25 and 49; Italian natural, German inside «», no «» in `it:` lines, never «» inside «»; no English; "Fondamenti", "Perfezionamento", never "Foundation", "Perfectionnement".

6. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/check_de.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_de.py --unknown FILE...`: read every line it prints; each is a name, a right word it does not know, a form the block wants (Berlin, the North), or a fault;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 de it mastery:<first>-<last>`: LanguageTool in de-DE and Italian. Read all its findings; some are false alarms (spoken forms, names, verse, a quoted word before a verb);
   - `python3 -I work/tools/lengthen_check.py work/de/it/mastery work/de/it/mastery <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/de/it/{foundation,perfectionnement,mastery}/*.txt | grep mastery/` prints nothing;
   - `python3 work/tools/voices.py work/de/it/mastery --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".
   Never run figure_de.py or progression.py for this course.

7. After the last tool run, read once more, for case, verb place and sense, every German line you changed, and check the notes, the revision table, its refs and the exercises that quote it.

8. Append to work/de/it/mastery-writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean): one line each, the general rule first, then the lesson and the words where it happened. Do not repeat a rule the brief already has: say instead in the report which one was broken. Do not edit any other section of the brief.

Write only the week's lesson files and that one section of the brief; no git, no cargo, no PDF, no other agents. Report in at most 20 lines: for each lesson the case and verb-place line and the sense line, what else you fixed, by lesson, the facts to check with a source as they now stand, and anything you could not settle.
