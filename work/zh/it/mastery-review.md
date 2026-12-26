# Reviewing one week of the Chinese Mastery for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of this course (new files in work/zh/it/mastery/), following the brief work/zh/it/mastery-writer.md and the plan work/zh/it/mastery.md. The texts and the model answers of the tasks are copied from the plan; the writer's own are the Italian, the notes, the exercises, the instructions and rubrics of the tasks, the tables. You review and fix those lessons in place, to the standard of the two models, work/zh/it/mastery/001.txt (an essay) and 002.txt (a dialogue).

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's opening sections, its thread table, the week's blocks, the two models, and the last two lessons before the week once.

2. **First reading, the Chinese: the faults no tool sees.** check_zh.py sees a reading no dictionary has; its `--unknown` list the commonest shapes of an Italian's Chinese (他是很高, 我没吃了, 我吃饭在家); LanguageTool 三个书, 他说的很好. **Nothing sees the rest**, so read every Chinese sentence of the week, one by one, in ex1, ex2 (with its blanks filled in), the examples of the notes, the rubrics, the tables, and once also the text and the models, and ask of each:
   - **order**: does what describes stand before what it describes, does the question word stand where the answer stands, do time, place, person and means stand before the verb in the longer sentences too; are 也, 都, 却, 则, 倒, 居然, 终于 after the subject; is something left after the verb of 把 and 被;
   - **the pair of halves**: 除非 …… 否则, 哪怕 …… 也, 固然 …… 可是, 与其 …… 不如, 之所以 …… 是因为, with the second half there and the right one; 以便 and 以免 in the second half;
   - **sound-alikes**: 他, 她 or 它 for this person; 在 or 再; 的, 得 or 地; 做 or 作; 那 or 哪; 启事 or 启示; 定金 or 订金;
   - **the reading** of a character with two: the pinyin is a possible one, is it the right one here? 还 hái or huán, 长 cháng or zhǎng, 得 de, děi or dé, 地 de or dì, 为 wèi or wéi, 着 zhe, zháo or zhāo, 倒 dǎo or dào, 背 bēi or bèi, 数 shǔ or shù, 当 dāng or dàng, 转 zhuǎn or zhuàn, 重 zhòng or chóng, 好 hǎo or hào, 行 xíng or háng, 了 le or liǎo, 率 lǜ or shuài, 空 kōng or kòng, 挑 tiāo or tiǎo; and where one word ends (人才能 is rén cái néng);
   - **the words that go together**: does this verb take this noun (养成习惯, 履行合同, 引起注意), is the idiom used in its own sense and with its own kind of object (差强人意 is no blame, 空穴来风 is no baseless rumour in the old sense: the block says which sense);
   - **the register**: does a written word (予以, 则, 凡, 其, 兹, 本人) stand in a spoken sentence, a 呗 in a notice, a word of the net in the mouth of a grandfather; does 进行 or 加以 carry a word of two syllables; does the exercise hold one register from its first word to its last;
   - **is it Chinese?** Would a Chinese say or write this sentence, in this place, today? An exercise built from met words is often grammatical and never said. Replace it with one that people say.
   The report says so for each lesson: "003: N Chinese sentences read for order, sound-alikes, reading, collocation, register and naturalness, M corrected", with each correction. N is a true count: ex1 5 + ex2 5 + the sentences and phrases in «» of the notes and rubrics + the cells of the tables. A lesson without that line in the report has not been reviewed.

3. **Second reading, the Italian of every line for its sense**, against its own Chinese, then alone.
   - Against the Chinese: every small word rendered (只是, 却, 居然, 又, 倒, 才, 还, 就), nothing added; who does what, to whom; 你 tu, 您 Lei, a change of form in its own line; gender, number, tense steady; the idiom's sense, not its words.
   - Alone, from the first `it:` line to the last, without looking at the Chinese: is it the register of the block, does it change where the Chinese changes, does the joke of every line that has one still work, does the last line land? A pun lost is a fault: find an Italian one, or show the pinyin word in "..." so that one sees it.
   - The end: which word does it turn on? Search the file for it. No title, no Italian line, no task and no note before the last one says it or draws the conclusion.
   The report says for each lesson: "003: Italian of N lines read for sense, K changed", and names the lines where a joke or an idiom had been lost.

4. For each lesson, read the whole file against its plan block and fix, directly in the file:
   - the text and the model answers are the plan's, character for character (plan_zh.py). A line of the plan that is wrong or that nobody would say is corrected in the lesson **and** in the plan's block (Dialogue, Last line, header count, Pinyin by hand, Model), plan_zh.py is run on both, and the report names it first. This is the only thing you may change in the plan;
   - literal brackets only where they teach, one pair a line; no Chinese and no «» in `it:` lines; no English; "Fondamenti", "Perfezionamento", never "Foundation", "Perfectionnement";
   - notes: ten to twelve, fourteen at most, 40 to 90 words each, in the order of the lines, each quoting its line as it stands, in one piece, with pinyin and the right "(frase N)"; the step of the block explained whole, with every clause of the Grammar field, its place in the sentence and its sister of the other register; every claim on grammar, sense, register, character and fact true for the very form quoted (when unsure, cut it); new nouns with their measure word, the plan's or that of `check_zh.py --say`; every "(Fondamenti, lezione N)", "(Perfezionamento, lezione N)", "(lezione N)", "(frase N)", "(nota N)" opened (`python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'`, and on the other two folders); the plan's labels nowhere;
   - culture and facts: only the block's, no more surely than the block states them ("si racconta", "di solito si spiega"). What the plan marks "to check with a source" is checked by the coordinator: leave it as the block has it, cut whatever the writer added to it, and name it in the report. Real people: no saying, date or anecdote that the block does not have. Nothing on politics;
   - ex1 and ex2: five + five, new sentences of 15 to 30 characters, words met, one right answer per blank, settled by the Italian, whole words in the brackets, nothing copied from the text, the notes or the tasks; at least six of the ten practise the lesson's step: say for each lesson which six;
   - tasks: those of the block, in its order; `task.it:` says for whom, in which register, how long; `rubric.it:` has four or five points one can tick, and the model meets every one; its `it:` renders the model;
   - the revision: the plan's sections in its order, every item in its table, headings, every cell filled, every example copied from the lesson cited as it stands after your corrections, `refs:` on every line, new words named in the opening lines, "Completamento" only for what no text holds (grep first), one task, no exercises, no closing line;
   - no `pron.it:`, `sounds.it:` or `culture.it:` anywhere; `aside.it:` only in 25 and 49.

5. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/plan_zh.py work/zh/it/mastery.md FILE...` must print nothing;
   - `python3 -I work/tools/check_zh.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_zh.py --unknown FILE...`: read every line it prints; each is a right form it is not sure of, or a fault. The lines with a reason in words (了 is no past tense, the place stands before the verb ...) are faults nine times in ten; classical, regional and comic forms that the block wants stand here too;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 zh it mastery:<first>-<last>`: LanguageTool, Chinese and Italian. Read all it prints; many are false alarms (wa5 on 一 + noun, 地 for a right 的, classical lines, verse);
   - `python3 -I work/tools/pinyin_zh.py FILE --write` after any change to a Chinese sentence: it only adds missing lines, so first delete the old `pron:` of what you changed; then read the pinyin of that line;
   - `python3 -I work/tools/quote_zh.py FILE --write`: adds the pinyin that a «...», a measure word in brackets or a table cell lacks; what it prints as "by hand" you complete;
   - `python3 -I work/tools/table_zh.py work/zh/it/mastery <last> <last>` for the revision: an example with a lesson number (`5`, `Perfezionamento 36`, `Fondamenti 95`) stands in that lesson's text; only components may remain;
   - `python3 -I work/tools/lengthen_check.py work/zh/it/mastery work/zh/it/mastery <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/zh/it/mastery/*.txt`: "0 problems"; the title of the revisions is the only one that may come back;
   - `python3 -I work/tools/voices.py work/zh/it/mastery --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".
   Never run progression.py for this course: plan_zh.py reports the words not met.

6. After the last tool run, read once more, for the points of 2, every Chinese sentence you changed, and check the notes, the tables and the exercises that quote it.

7. Append to work/zh/it/mastery-writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean): one line each, the general rule first, then the lesson and the words where it happened. Do not repeat a rule the brief already has: say instead in the report which one was broken. Do not edit any other section of the brief.

Write only the week's lesson files, that one section of the brief, and a plan line you had to correct; no git, no cargo, no PDF, no other agents. Never open a file named pron-key*. Report in at most 20 lines: plan lines corrected, for each lesson the line of the Chinese and the line of the Italian, what else you fixed, by lesson, the facts to check with a source as they now stand, and anything you could not settle.
