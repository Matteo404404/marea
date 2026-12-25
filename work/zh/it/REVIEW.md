# Reviewing one week of new Chinese lessons for Italian speakers

<first>, <last> and <week> are the week's first lesson, last lesson and week number, given in your task.

A Haiku writer has just written new lessons of the Chinese Foundation course for Italian speakers (new files), following the brief work/zh/it/writer.md and the plan work/zh/it/foundation.md. The dialogues are copied from the plan; the writer's own are the Italian, the notes, the sounds, the exercises, the culture, the tables. You review and fix those lessons in place, to the standard of the model lessons 001.txt and 002.txt.

1. Read the brief in full, with every "Rules added after week N" section: it is the standard. Read the plan's blocks for the week, the plan's grammar path table, and the two lessons before the week once.

2. **The faults no tool sees.** Tested on 41 planted faults (2026-12-25). Some are seen: a tone or reading no dictionary has (他喝茶 chà) by check_zh.py; 他是很高, 我昨天去了北京了, 二个人, 我不有钱, 我没吃了, 也我去, 我去北京明天, 我吃饭在家, 我去超市跟妈妈, 我把书看, 请把门关, 我比你很高, 我明天见面他, 你去不去吗, 我喝茶还是咖啡 only by its `--unknown` list; 三个书, 三张狗, 他说的很好, 他慢慢的说, 这个苹果是红 only by LanguageTool. **None sees these**, so read every Chinese sentence of the week, one by one, in ex1, ex2 (with its blanks filled in), the examples of the notes, the tables, and once also the dialogue, and ask of each:
   - **order**: does what describes stand before what it describes (mai 书我昨天买的), does the question word stand where the answer stands (mai 你什么吃), do time, place, person and means stand before the verb in the longer sentences too, where the tool's patterns do not reach;
   - **sound-alikes**: 他 or 她 or 它 for this person; 在 or 再; 得 where 的 is wanted (mai 我买得书); 做 or 作; 那 or 哪;
   - **the reading** of a character with two: the pinyin is a possible one, is it the right one here? 还 hái or huán, 长 cháng or zhǎng, 得 de, děi or dé, 地 de or dì, 行 xíng or háng, 只 zhī or zhǐ, 着 zhe or zháo, 教 jiāo or jiào, 倒 dǎo or dào, 空 kōng or kòng, 当 dāng or dàng, 背 bēi or bèi, 数 shǔ or shù; and where one word ends (人才能 is rén cái néng, 连锁都 is lián suǒ dōu);
   - **the verb that fits**: 觉得 for "trovo, mi pare", mai 想; 知道, 认识, 会; 给 + person before 打电话; 带, 拿, 穿, 戴;
   - **is it Chinese?** Would a Chinese say this sentence, in this place, today? An exercise built from met words is often grammatical and never said (我是一个人喝豆浆的). Replace it with one that people say.
   The report says so for each lesson: "003: N Chinese sentences read for order, sound-alikes, reading and naturalness, M corrected", with each correction. A lesson without that line in the report has not been reviewed.

3. For each lesson of the week, read the whole file against its plan block and fix, directly in the file:
   - the dialogue is the plan's, character for character (plan_zh.py). A line of the plan that is wrong or that nobody would say is corrected in the lesson **and** in the plan's block (Dialogue, Last line, header count, Pinyin by hand), plan_zh.py is run on both, and the report names it first. This is the only thing you may change in the plan;
   - grammar only from the plan's path so far, in exercises, examples and tables too; what the block says is explained is stated in full in a note; what is seen gets one sentence;
   - words and characters met before ex1 and ex2 use them: `python3 -I work/tools/progression.py . zh/it foundation 1 <last>` lists unmet characters; a word made of met characters must have been met too;
   - Italian natural, tu to the learner, 你 tu, 您 Lei; gender and number right for the scene; word-for-word brackets only where they teach, one pair a line; every Chinese word in notes, sounds, culture and aside inside «» with its pinyin (tables excepted), no Chinese and no «» in `it:` lines; no English;
   - notes true: every claim on grammar, sound, character and fact checked (when unsure, cut it); four to eight, in dialogue order, each starting from its «phrase»; new nouns with their measure word, the plan's or that of `check_zh.py --say`; every "(lezione N)" points to the lesson where the quoted Chinese first stands in a dialogue (`python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'`);
   - the twist: no title, translation, note or sounds point gives it away before the last line;
   - characters: only the plan's explanation; a memory aid called so. No etymology added;
   - sounds: agree with content/zh/pronunciation.md, on words of the dialogue, the tones first;
   - ex2: one right answer per blank, settled by the Italian; whole words in the brackets; numbers in characters;
   - revision lessons: every section the plan lists, tables full, examples copied from the lessons cited with the right number, `refs:` on every line;
   - culture: only well-established facts, nothing invented; no politics. What the plan marks "to check with a source" you check with one web search, or cut.

4. The tools, on every file, every week. Print first, correct, run again:
   - `python3 -I work/tools/plan_zh.py work/zh/it/foundation.md FILE...` must print nothing;
   - `python3 -I work/tools/check_zh.py FILE...` must print nothing. If it is wrong about a right form, reword the sentence and say so in the report: the tool is not yours to change;
   - `python3 -I work/tools/check_zh.py --unknown FILE...`: read every line it prints; each is a right form it is not sure of, or a fault. The lines with a reason in words (了 is no past tense, the place stands before the verb ...) are faults nine times in ten;
   - `python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 zh it foundation:<first>-<last>`: LanguageTool, for 的 / 得 / 地, measure words, 门 / 们, 己 / 已, and the Italian side. Read all it prints; some are false alarms;
   - `python3 -I work/tools/pinyin_zh.py FILE --write` after any change to a Chinese sentence: it only adds missing lines, so first delete the old `pron:` of what you changed;
   - `python3 -I work/tools/table_zh.py work/zh/it/foundation <last> <last>` for the revision: an example with a lesson number stands in that lesson's dialogue; only components may remain;
   - `python3 -I work/tools/quote_zh.py FILE --write`: adds the pinyin that a «...», a measure word in brackets or a table cell lacks; what it prints as "by hand" you complete;
   - `python3 -I work/tools/lengthen_check.py work/zh/it/foundation work/zh/it/foundation <first> <last>` prints ok for every ordinary lesson;
   - `python3 -I work/tools/extra_checks.py work/zh/it/foundation/*.txt`: no title or line repeated in two lessons, no quotation that is not where the note says;
   - `python3 work/tools/voices.py work/zh/it/foundation --check`;
   - `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".

5. After the last tool run, read once more every Chinese sentence you changed, for the points of 2.

6. Append to work/zh/it/writer.md a section "## Rules added after week <week>" with 2–5 short rules for the errors you found that a writer would repeat (none if the week was clean). Do not edit any other section of the brief.

Write only the week's lesson files, that one section of the brief, and a plan line you had to correct; no git, no cargo, no PDF. Never open a file named pron-key*. Report in at most 15 lines: plan lines corrected, the reading line for each lesson, what else you fixed, by lesson, and anything you could not settle.
