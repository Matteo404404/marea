# Reviewing one week of the Chinese Perfectionnement for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of this course (new files in work/zh/it/perfectionnement/), following the brief work/zh/it/perf-writer.md and the plan work/zh/it/perfectionnement.md. The texts are copied from the plan; the writer's own are the Italian, the notes, the exercises, the tables. You review and fix those lessons in place, to the standard of the model, work/zh/it/perfectionnement/001.txt.

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's opening sections, its grammar path table, the week's blocks, the model, and the last two lessons before the week once.

2. **The faults no tool sees.** Tested on 41 planted faults: check_zh.py sees a reading no dictionary has; its `--unknown` list the commonest shapes of an Italian's Chinese (他是很高, 我没吃了, 我吃饭在家); LanguageTool 三个书, 他说的很好. **Nothing sees the rest**, so read every Chinese sentence of the week, one by one, in ex1, ex2 (with its blanks filled in), the examples of the notes, the tables, and once also the text, and ask of each:
   - **order**: does what describes stand before what it describes (mai 书我昨天买的), does the question word stand where the answer stands, do time, place, person and means stand before the verb in the longer sentences too; are 也, 都, 却, 则, 偏偏 after the subject; is something left after the verb of 把 and 被;
   - **the pair of halves**: 除非 …… 否则, 哪怕 …… 也, 固然 …… 可是, 之所以 …… 是因为, with the second half there and the right one; 以便 and 以免 in the second half;
   - **sound-alikes**: 他, 她 or 它 for this person; 在 or 再; 的, 得 or 地; 做 or 作; 那 or 哪;
   - **the reading** of a character with two: the pinyin is a possible one, is it the right one here? 还 hái or huán, 长 cháng or zhǎng, 得 de, děi or dé, 地 de or dì, 为 wèi or wéi, 着 zhe or zháo, 倒 dǎo or dào, 背 bēi or bèi, 数 shǔ or shù, 当 dāng or dàng, 转 zhuǎn or zhuàn, 重 zhòng or chóng, 好 hǎo or hào, 系 xì or jì, 降 jiàng, 率 lǜ or shuài; and where one word ends (人才能 is rén cái néng);
   - **the words that go together** and **the register**: does this verb take this noun (提高水平, 养成习惯), does a written word (予以, 则, 凡, 其) stand in a spoken sentence or a 呗 in a notice, does 进行 or 加以 carry a word of two syllables;
   - **is it Chinese?** Would a Chinese say or write this sentence, in this place, today? An exercise built from met words is often grammatical and never said. Replace it with one that people say.
   The report says so for each lesson: "003: N Chinese sentences read for order, sound-alikes, reading, collocation and naturalness, M corrected", with each correction. A lesson without that line in the report has not been reviewed.

3. For each lesson of the week, read the whole file against its plan block and fix, directly in the file:
   - the text is the plan's, character for character (plan_zh.py). A line of the plan that is wrong or that nobody would say is corrected in the lesson **and** in the plan's block (Dialogue, Last line, header count, Pinyin by hand), plan_zh.py is run on both, and the report names it first. This is the only thing you may change in the plan;
   - the Italian natural and in the register of the Chinese, every word of the line rendered, nothing added; who does what; 你 tu, 您 Lei, a change of form in its own line; gender, number and tense steady; literal brackets only where they teach, one pair a line; no Chinese and no «» in `it:` lines; no English; "Fondamenti", never "Foundation";
   - notes: six to eight, never more, under 90 words each (the list of a word lesson excepted), in the order of the lines, each quoting its line as it stands, with pinyin and the right "(frase N)"; what the block calls "explained" explained whole, with its place in the sentence and its sister of the other register; every claim on grammar, sense, register, character and fact true for the very form quoted (when unsure, cut it); new nouns with their measure word, the plan's or that of `check_zh.py --say`; every "(Fondamenti, lezione N)", "(lezione N)", "(frase N)", "(nota N)" opened (`python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'`, and on work/zh/it/perfectionnement); the plan's labels nowhere;
   - word lessons and lesson 41: the eighth note is the list, one line each, complete, with the right numbers;
   - the twist: no title, translation or note gives it away before the last line (lesson 12: the flatmate is a dog; lesson 69 looks back on purpose);
   - ex1 and ex2: five + five, new sentences of the length the brief asks, most of them on this lesson's structure, words met in a text, one right answer per blank, settled by the Italian, whole words in the brackets, nothing copied from the text or the notes;
   - the revision: the plan's sections in its order, every item in its table, every cell filled, every example copied from the lesson cited as it stands after your corrections, `refs:` on every line, new words named in the opening lines, "Completamento" only for what no text holds (grep first), no exercises, no closing line;
   - real people, places and facts: only the block's. What the plan marks "to check with a source" is checked by the coordinator: leave it as the block has it, cut whatever the writer added to it, and name it in the report; nothing on politics;
   - no `pron.it:`, `sounds.it:` or `culture.it:` anywhere; `aside.it:` only where the block has it.

4. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/plan_zh.py work/zh/it/perfectionnement.md FILE...` must print nothing;
   - `python3 -I work/tools/check_zh.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_zh.py --unknown FILE...`: read every line it prints; each is a right form it is not sure of, or a fault. The lines with a reason in words (了 is no past tense, the place stands before the verb ...) are faults nine times in ten;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 zh it perfectionnement:<first>-<last>`: LanguageTool, Chinese and Italian. Read all it prints; many are false alarms (wa5 on 一 + noun, 地 for a right 的);
   - `python3 -I work/tools/pinyin_zh.py FILE --write` after any change to a Chinese sentence: it only adds missing lines, so first delete the old `pron:` of what you changed; then read the pinyin of that line;
   - `python3 -I work/tools/quote_zh.py FILE --write`: adds the pinyin that a «...», a measure word in brackets or a table cell lacks; what it prints as "by hand" you complete;
   - `python3 -I work/tools/table_zh.py work/zh/it/perfectionnement <last> <last>` for the revision: an example with a lesson number (`7`, or `Fondamenti 95`) stands in that lesson's text; only components may remain;
   - `python3 -I work/tools/lengthen_check.py work/zh/it/perfectionnement work/zh/it/perfectionnement <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/zh/it/perfectionnement/*.txt`: "0 problems"; the title of the revisions is the only one that may come back;
   - `python3 -I work/tools/voices.py work/zh/it/perfectionnement --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".
   Never run progression.py for this course: plan_zh.py reports the words not met.

5. After the last tool run, read once more, for the points of 2, every Chinese sentence you changed, and check the notes, the tables and the exercises that quote it.

6. Append to work/zh/it/perf-writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean): one line each, the general rule first, then the lesson and the words where it happened. Do not edit any other section of the brief.

Write only the week's lesson files, that one section of the brief, and a plan line you had to correct; no git, no cargo, no PDF, no other agents. Never open a file named pron-key*. Report in at most 15 lines: plan lines corrected, the reading line for each lesson, what else you fixed, by lesson, the facts to check with a source as they now stand, and anything you could not settle.
