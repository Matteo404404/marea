# Reviewing one week of new German lessons for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of the German Foundation course for Italian speakers (new files, a new scene each), following the brief work/de/it/writer.md and the plan work/de/it/foundation.md. You review and fix those lessons in place, to the standard of the model lessons 001.txt and 002.txt.

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's blocks for the week, the plan's grammar path table, and the two lessons before the week once.

2. **The two faults no tool sees.** Tested on planted faults: check_de.py and LanguageTool both let through «ich helfe die Frau», «weil ich habe keine Zeit» and «heute ich gehe nach Hause». So read every German line of the week, one by one, in the dialogue, ex1, ex2 (with its blanks filled in) and the German quoted in notes, sounds, culture and tables, and ask two questions of each:
   - **which case does the verb want?** helfen, danken, gefallen, gehören, fehlen, passen, schmecken, gratulieren, antworten, folgen, zuhören, wehtun take the dative; fragen, anrufen, brauchen, treffen, es gibt the accusative; geben, schenken, zeigen, bringen, sagen a person in the dative and a thing in the accusative; a verb with a preposition the case of that verb (warten auf, denken an, sich freuen auf / über + accusative; träumen von, erzählen von + dative);
   - **where is the verb?** second in a statement, with the subject right behind it when something else comes first; first in a yes/no question and in an order; last in a clause with dass, weil, wenn, ob, als, damit, obwohl, bevor, nachdem, a relative pronoun or a question word inside a sentence; right after the comma when such a clause comes first; the infinitive, the participle and the separable prefix at the end.
   The report says so for each lesson: "003: N German lines read for case and verb place, M corrected", with each correction. A lesson without that line in the report has not been reviewed.

3. For each lesson of the week, read the whole file against its plan block and fix, directly in the file:
   - German correct and natural, as people in Germany say it today: gender, the articles and adjective endings, haben or sein, prepositions, commas, capitals (Sie, Ihnen, Ihr for lei), the little words in their place. No bookish or translated German. A regional second gender the dictionary allows (das Cola, der Butter) is not for this course;
   - grammar only from the plan's path so far: a form the plan explains later may appear only as the plan's "seen", with a note that says only what it is; nothing explained ahead of the plan, nothing the plan brings left out: every plan element stands in a dialogue line;
   - words met before ex1 and ex2 use them: `python3 -I work/tools/progression.py . de/it foundation 1 <last>` lists unmet exercise words; another form of a met word is fine only if that form was already taught;
   - the scene: the plan's last line kept, said by the plan's speaker, not given away earlier; each line answers the one before it; no contradiction between lines, with the exercises or with the clock; the revision dialogue a NEW scene between two people with its own twist, never a montage of the week's lines, every line with refs: to the lessons its words come from;
   - voices: one letter per line, matching the speaker (Herr / Frau, names, Lehrerin, Deutscher); du / Sie one per speaker;
   - Italian natural, tu to the learner, lei / tu / voi matching Sie / du / ihr, word-for-word brackets only where they teach; every German word, ending or letter in notes, sounds, culture and aside inside «» (revision tables excepted), no «» in `it:` lines; no English;
   - notes true: every grammar, false-friend, sound and fact claim checked (when unsure, cut the claim); notes in dialogue order, each starting from its «phrase»; new nouns with article and plural, verbs with the forms the brief gives for that lesson number; every "(lezione N)" points to the lesson where the quoted German first appears in a dialogue (`python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'`);
   - sounds quote the figures exactly as the lesson's pron lines give them, with the key's signs (content/de/pronunciation.md, Italian section);
   - ex2: one right answer per blank, settled by the Italian;
   - culture: only well-established facts, nothing invented about real people or places; no politics. What the plan marks "to check with a source" you check with one web search, or cut.

4. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/check_de.py FILE...` must print nothing: genders, plurals, cases after a preposition, endings, capitals, spelling, auxiliaries. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_de.py --unknown FILE...`: read every line it prints; each is a name, a right word it does not know, or a fault;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 de it foundation | grep -E 'words not in|/00[3-7]\.txt'` (the brackets for lessons 3–7: write your week's files there): LanguageTool in de-DE, for das / dass, a second regional gender («eine Foto», «das Butter»: check_de.py lets them pass), commas, spelling, and the Italian side. Read all its findings for the week; some are false alarms (spoken fragments, names);
   - `python3 -I work/tools/figure_de.py FILE --write` after any change to a German line. It only adds missing pron lines: if you changed a dialogue line of lessons 1–28 (or a new word of a later lesson), first delete that line's old `pron.it:` so that the tool writes it again. A word it refuses: a mistake to correct, or a figure to write by hand with the key's signs, named in the report;
   - `python3 -I work/tools/lengthen_check.py work/de/it/foundation work/de/it/foundation <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/de/it/foundation/*.txt`: no title or line repeated in two lessons, no quotation that is not where the note says;
   - `python3 work/tools/voices.py work/de/it/foundation --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".

5. After the last tool run, read once more, for case and verb place, every German line you changed.

6. Append to work/de/it/writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean). Do not edit any other section of the brief.

Write only the week's lesson files and that one section of the brief; no git, no cargo, no PDF. Report in at most 15 lines: the case and verb-place line for each lesson, what else you fixed, by lesson, and anything you could not settle.
