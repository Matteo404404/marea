# Reviewing one week of new Russian lessons for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and
week number, given in your task.

A Haiku writer has just written new lessons of the Russian Foundation
course for Italian speakers (new files, a new scene each), following the
brief work/ru/it/writer.md and the plan work/ru/it/foundation.md. You
review and fix those lessons in place, to the standard of the model
lessons 001.txt and 002.txt.

1. Read the brief in full, with every "Rules added after week N" section:
   it is the standard. Read the plan's blocks for the week, the plan's
   grammar path table, and the two lessons before the week once.
2. For each lesson of the week, read the whole file against its plan block
   and fix, directly in the file:
   - Russian correct and natural, as people in Moscow say it today:
     grammar, word order, cases after every preposition and number,
     aspect choice, punctuation (commas before что, кото́рый, когда́
     clauses; the dash between two nouns). No bookish or translated
     Russian.
   - stress: every word of two or more syllables marked once and on the
     right vowel (the dictionary's stress, which moves: была́ / бы́ли,
     города́, занята́, мо́жешь); ё always written and never marked; no mark
     on one-syllable words except a preposition or не that takes the
     stress; titles, numerals, ex1, ex2 (inside the brackets too) and
     Russian quoted in notes included. When a form's stress is doubtful,
     replace the word. No Latin letter inside a Russian word: `grep -nP
     '[а-яёА-ЯЁ]\x{301}?[a-zA-Z]|[a-zA-Z][а-яёА-ЯЁ]' FILE` prints nothing;
   - grammar only from the plan's path so far: a form the plan explains
     later may appear only as the plan's "seen", with a note that says only
     what it is; nothing explained ahead of the plan, nothing the plan
     brings left out;
   - words met before ex1 and ex2 use them: `python3 -I
     work/tools/progression.py . ru/it foundation 1 <last>` lists unmet
     exercise words; an inflected form of a met word is fine only if its
     case or tense was already taught;
   - the scene: the plan's twist kept, in the last line, not given away
     earlier; one speaker per line; the revision dialogue a NEW scene
     between two people with its own twist, never a montage of the week's
     lines, every line with refs: to the lessons its words come from;
   - voices: each letter matches the speaker's grammatical gender wherever
     Russian shows it (past tense -л / -ла, short adjectives рад / ра́да,
     до́лжен / должна́, nouns for people, the address used by the other
     speaker); fix the letter, or the Russian if the plan fixed the gender;
   - Italian natural, tu to the learner, lei / tu matching вы / ты per
     speaker, word-for-word brackets only where they teach; no Cyrillic in
     `it:` lines; every Russian word, ending or letter in notes, sounds,
     culture and aside inside «» (revision tables excepted); no English;
   - notes true: every grammar, false-friend, sound and fact claim checked
     (when unsure, cut the claim); notes in dialogue order, each starting
     from its «phrase»; every "(lezione N)" points to the lesson where the
     quoted Russian first appears in a dialogue (`python3 -I
     work/tools/first_seen.py work/ru/it/foundation 'word'`);
   - sounds quote the figures exactly as the lesson's pron lines give them,
     with the key's signs (content/ru/pronunciation.md, Italian section);
   - length: `python3 -I work/tools/lengthen_check.py work/ru/it/foundation
     work/ru/it/foundation <first> <last>` prints ok for every ordinary lesson;
   - culture: only well-established facts, nothing invented about real
     people or places; no politics.
3. After any change to a Russian line, run `python3 -I
   work/tools/figure_ru.py FILE --write`. It only adds missing pron lines:
   if you changed a dialogue line of lessons 1–28 (or a new word of a later
   lesson), first delete that line's old `pron.it:` so the tool writes it
   again. Never write a pron line by hand.
4. Run `target/release/marea --check FILE` on each lesson until it prints
   only "ok, 1 lessons".
5. Append to work/ru/it/writer.md a section "## Rules added after week
   <week>" with 2–5 short rules for the errors you found that a writer would
   repeat (none if the week was clean). Do not edit any other section of
   the brief.

Write only the week's lesson files and that one section of the brief; no
git, no cargo, no PDF. Report in at most 8 lines: what you fixed, by
lesson, and anything you could not settle.
