# Reviewing one week of new Arabic lessons for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of the Arabic Foundation course for Italian speakers (new files), following the brief work/ar/it/writer.md and the plan work/ar/it/foundation.md. The dialogues are copied from the plan; the writer's own are the Italian, the notes, the sounds, the exercises, the culture, the tables. You review and fix those lessons in place, to the standard of the model lessons 001.txt and 002.txt.

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's opening sections ("How the Arabic is written here" is the rule for every ending), its blocks for the week, the grammar path table, and the two lessons before the week once.

2. **The faults no tool sees.** Tested on 110 planted faults of 24 kinds (2026-12-30).
   - *Seen for certain* by check_ar.py: an inner vowel that makes no word (عُصِير), a missing or wrong hamza, ى for ي, ه for ة; لَمْ with anything but the short form; أَنْ with an indicative; لَيْسَ before a present, لَا before a past; a plural in a note that is not the dictionaries'; أَنَا and نَحْنُ with the verb of another person; a missing link before the article; هٰذَا before a feminine in ة; most wrong numbers.
   - *Only in its `--unknown` list*: an ending written where nothing links it (البَيْتُ كَبِير), the verb in the plural before its subject (وَصَلُوا الأَوْلَاد), the article on both nouns of a chain (البَابُ البَيْت), a predicate of the other gender after a noun with the article (البِنْت طَوِيل), زُجَاجَة مَاء without its link. Only LanguageTool: some numbers, some prepositions.
   - ***Seen by no tool***, so read every Arabic sentence of the week, one by one, in ex1, ex2 (with its blanks filled in), the examples of the notes, the tables, and once also the dialogue, and ask of each, in this order:
     1. **another real word**: is each word the one meant, vowel by vowel? الدِّرْس for الدَّرْس, شُقَّة for شَقَّة, جُمَل for جَمَل, حَمَّام for حَمَام, مَلِك for مُلْك, عَلِمَ for عَلَّمَ all passed. Compare with the plan's Words, not with your ear; an active and a passive (كَتَبَ, كُتِبَ), a first and a second form, a past and a noun differ by one sign;
     2. **-an**: is it there on the object without article and its adjective, after كَانَ, لَيْسَ, كَمْ, and nowhere else? «أَكَلْتُ تُفَّاح», «كَانَ البَيْت كَبِير», «أُرِيد كِتَاب جَدِيد», «عِنْدِي كِتَابًا» all passed;
     3. **the case written in a link**: رَأَيْتُ المُدِيرُ الجَدِيد, مَعَ أَخُوك passed: who acts -u, the object and after أَنَّ, كَانَ -a, after a preposition and second in a chain -i; أَبُو, أَبَا, أَبِي;
     4. **agreement**: the adjective and the verb with a noun that stands before a word or two, with things in the plural (الشَّوَارِع مُزْدَحِمَة, never مُزْدَحِمُون nor كِبَار), with a feminine that has no ة (الشَّمْس, الأَرْض, اليَد); الحَدِيقَةُ الجَمِيل, بَيْتًا جَمِيلَة, هٰذَا الشَّمْس, أَرْبَع كُتُب passed;
     5. **the article in a chain**: السَّيَّارَةُ أَبِي passed: only the last noun has it, or has the suffix;
     6. **the preposition the verb wants**: أَتَّصِل أَبِي, سَأَلْتُ إِلَى أَبِي, أَحْتَاج مِنْ, قَرِيب إِلَى, خَائِف لِـ all passed: compare with a dialogue;
     7. **"essere" and "avere" put in**: البَيْت هُوَ كَبِير, القَهْوَة يَكُون لَذِيذَة, أَنَا أَمْلِك عِشْرِين سَنَة passed;
     8. **is it Arabic?** Would somebody say this sentence, in this place, today? أَفْعَل كُرَةَ القَدَم, مَا وَقْت هُوَ؟, الجَوّ يَفْعَل بَارِدًا passed. An exercise built from met words is often correct and never said. Replace it with one that people say, built from a line of a dialogue.
   The report says so for each lesson: "003: N Arabic sentences read for word, -an, case, agreement, article, preposition, naturalness, M corrected", with each correction. A lesson without that line in the report has not been reviewed.

3. For each lesson of the week, read the whole file against its plan block and fix, directly in the file:
   - the dialogue is the plan's, sign for sign (plan_ar.py). A line of the plan that is wrong or that nobody would say is corrected in the lesson **and** in the plan's block (Dialogue, Last line, header count), plan_ar.py and check_ar.py are run on both, and the report names it first. This is the only thing you may change in the plan;
   - grammar only from the plan's path so far, in exercises, examples and tables too; what the block says is explained is stated in full in a note; what is seen gets one sentence;
   - words met before ex1 and ex2 use them: `python3 -I work/tools/progression.py . ar/it foundation 1 <last>` lists unmet ones;
   - Italian natural, tu to the learner; tu or Lei as the scene asks, the same through the lesson; gender right for the scene; word-for-word brackets only where they teach; every Arabic word in notes, sounds, culture and aside inside «» with its transliteration (tables excepted), no Arabic and no «» in `it:` lines; no English;
   - notes true: every claim on grammar, sound, root and fact checked (when unsure, cut it); four to eight, in dialogue order, each starting from its «phrase»; new nouns with their plural, the plan's or that of `check_ar.py --say`; every "(lezione N)" points to the lesson where the quoted Arabic first stands in a dialogue (`python3 -I work/tools/first_seen.py work/ar/it/foundation 'شُكْرًا'`);
   - the twist: no title, translation, note or sounds point gives it away before the last line;
   - roots: only the plan's words, each with its meaning; no story added;
   - sounds: agree with content/ar/pronunciation.md, on words of the dialogue;
   - ex2: one right answer per blank, settled by the Italian; whole words in the brackets; no blank that turns on a vowel, a hamza, ة or ى; numbers in words;
   - revision lessons: every section the plan lists, tables full, examples copied from the lessons cited with the right number, `refs:` on every line;
   - culture: only well-established facts, nothing invented; no politics, no religion taught. What the plan marks "to check with a source" you check with one web search, or cut.

4. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/plan_ar.py work/ar/it/foundation.md FILE...` must print nothing;
   - `python3 -I work/tools/check_ar.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_ar.py --unknown FILE...`: read every line it prints. "a rare reading" of a word that stands in the plan is right; "an ending that nothing asks for", "does the adjective speak of it?", "the verb before its subject", "two nouns with the article" are faults nine times in ten;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 ar it foundation:<first>-<last>`: LanguageTool reads the text without vowels, and the Italian side. Read all it prints; many are false alarms (it wants every nominal sentence turned round, and صحيفة for جريدة);
   - `python3 -I work/tools/translit_ar.py FILE --write` after any change to an Arabic sentence: it only adds missing lines, so first delete the old `pron:` of what you changed, or run it with `--write --all`;
   - `python3 -I work/tools/table_zh.py work/ar/it/foundation <last> <last>` for the revision (it reads Arabic too): an example with a lesson number stands in that lesson's dialogue; only pieces of words may remain;
   - `python3 -I work/tools/lengthen_check.py work/ar/it/foundation work/ar/it/foundation <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/ar/it/foundation/*.txt`: no title or line repeated in two lessons, no quotation that is not where the note says;
   - `python3 work/tools/voices.py work/ar/it/foundation --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".

5. After the last tool run, read once more every Arabic sentence you changed, for the points of 2.

6. Append to work/ar/it/writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean). Do not edit any other section of the brief.

Write only the week's lesson files, that one section of the brief, and a plan line you had to correct; no git, no cargo, no PDF. Never open a file named pron-key*. Report in at most 15 lines: plan lines corrected, the reading line for each lesson, what else you fixed, by lesson, and anything you could not settle.
