# Chinese for Italian speakers, Mastery: what every week must follow

This brief is complete: every rule of the course stands here. Read, in this order:

1. This file, whole, with every section "Rules added after week N" at its end.
2. The plan, work/zh/it/mastery.md: its opening sections, the thread table, then your lessons' blocks, twice.
3. The two models, work/zh/it/mastery/001.txt (an essay) and 002.txt (a dialogue): match their layout, the length and voice of their notes, their exercises, tasks and rubrics. For the layout of a revision only: work/zh/it/foundation/098.txt (never its content), with the task that a revision has here.
4. The lessons already written in work/zh/it/mastery/, all of the week before yours at least.
5. The learner knows the two courses before this one: work/zh/it/foundation/*.txt (100 lessons, "Fondamenti") and work/zh/it/perfectionnement/*.txt (70 lessons, "Perfezionamento"), with their plans foundation.md and perfectionnement.md, whose tables "The grammar path" name the lesson that explains each point. You open them to point back, not to read them through.

**The four things that come first**

- **The Chinese of the text is in the plan. Copy it, character for character**, with its punctuation. So are the model answers of the tasks. You write the rest: the Italian, the notes, the exercises, the instructions and rubrics of the tasks, the tables. A line that seems wrong to you is copied all the same and named in your report.
- **No tone, no character and no measure word from memory, ever.** The pinyin comes from `pinyin_zh.py` or from the plan's "Pinyin by hand"; the reading, the measure word and the level of a word from the plan's Words or from `check_zh.py --say`.
- **The end is not given away.** No title, no Italian line, no note, no task above the last line says what it reveals, draws its conclusion or uses its key word.
- **The Italian keeps the joke.** An Italian who reads only your `it:` lines must smile where a Chinese smiles.

Files: work/zh/it/mastery/NNN.txt, one lesson each, a new file you create, starting:

    course: zh
    stage: mastery
    bases: it

    == N C1
    numeral: 第三课
    title: ...
    title.it: ...

Levels: C1 1–25, C2 26–100.

## The lesson

- `numeral:` 第 + the number in characters + 课: 第三课, 第十课, 第十一课, 第二十课, 第二十一课 ... 第一百课. No pinyin line for it.
- `title:` the plan's Chinese title, `title.it:` its Italian, no Chinese in it. Revisions: `kind: revision` on the line after `== N C1`, 复习, "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per line of the text, f or m, from the plan's Voices field: two speakers alternate line by line; "one voice" is the same letter throughout, also where the text quotes other people; a list in [ ] is copied as it stands.
- `dialogue:` one item per line of the plan, in its order, each with `pron:` and `it:`.
- `pron:` first copy the lines of "Pinyin by hand" under their sentences, as `  pron: ...`; then run `pinyin_zh.py FILE --write`: it adds all the others. For a sentence of an exercise that it cannot settle, change the sentence; if you cannot, look each word up with `check_zh.py --say`, write the line, and name it in your report. If you change a Chinese sentence afterwards, delete its old pron line and run the tool again. Read the pinyin it gives to every sentence of your own: it can glue two words together or take the wrong one of two readings.
- `notes.it:` ten to twelve notes, fourteen at most, never more (see "Notes").
- `ex1:` five sentences, `ex2:` five with [blanks] (see "Exercises").
- `tasks:` the block's one or two open tasks (see "Open tasks").
- `aside.it:` only where the block has an Aside field (lessons 25 and 49), one line.
- No `sounds.it:`, no `culture.it:`, no `pron.it:`: this course has none. A cultural fact goes in a note on its own line of the text.
- The sections stand in this order: numeral, title, title.it, voices, dialogue, notes.it, ex1, ex2, tasks, aside.it. Free text is never hard-wrapped: each note, each row of a table, each task and rubric is one line.

## Register: the subject of this course

- Before you write a lesson, say to yourself what the register of its text is, and which shift is its joke. The Italian has the same register and shifts in the same line: office Chinese becomes real Italian office language ("si comunica che", "la S.V.", "il sottoscritto"), the net becomes the Italian of a chat, classical Chinese an Italian a little older and barer ("v'era", "disse"), a contract a contract, a costume drama a costume drama ("Maestà", "Noi"), a grandmother speaks like a grandmother.
- Irony here comes from a register kept with a straight face over an object that does not deserve it. So nobody winks and nobody explains: no exclamation mark that the Chinese lacks, no "ironicamente" in a translation.
- A note names the register of a word with the same terms through the course: parlato, della rete, scritto, d'ufficio, commerciale, letterario, classico, regionale (with the region); and it gives the word's sister in the register next to it: 用餐 / 吃饭, 之 / 的, 本人 / 我.
- Words of the North-East, of Sichuan, Shanghai, Guangdong, Taiwan are usages of one language: named with their region and with the word of the common language beside them, never "sbagliato", never "dialetto rozzo", no joke on an accent. The mainland and Taiwan are never "due paesi".
- Words of the net age: say so, with the year the block gives.

## The Italian

- Each `it:` line is first of all what an Italian would say or write there. Where the Chinese image or construction teaches something, its literal sense follows in brackets, lower case: "Torno a mani vuote (con la mano vuota)". One pair of brackets a line at most, three or four in a lesson.
- **Every word of the Chinese line has its share in the Italian**: 只是 (soltanto), 却 (invece, eppure), 居然 (addirittura, nientemeno), 又 (di nuovo, e per giunta), 倒 (semmai, in compenso), 才 (solo allora), 就 of time, 还 (perfino, ancora). In every course before this one half of the lost jokes were a lost small word. And nothing is added that the Chinese lacks.
- **Do not translate the words and lose the sense.** An idiom takes an Italian idiom of the same sense when there is one; otherwise its sense in plain words, and its own image in the note. A saying of four characters is not four Italian words in a row.
- When a line plays on a sound or on a character, the Italian finds a play of its own, or shows the word in pinyin in "..." and lets one see why it is funny: "«qilin»" never, "qilin" yes. When the lesson is about a word, the Italian line shows that word in pinyin, once with its sense in brackets.
- Who does what: read each Italian line once more against its own Chinese. Two people are never mixed up; the subject that Chinese leaves out is the right one.
- 你 = tu, 您 = Lei with a capital (Suo, La, Le), 你们, 各位 = voi. An essay that speaks to its reader with 你 stays with tu: a 您 inside it is somebody's voice. One form for each pair of speakers through the lesson, fixed phrases too (请坐 is "accomodati" or "si accomodi"). When a character passes from 您 to 你, the Italian passes in that very line and a note says why.
- Gender and number: from the scene and from `voices:`, and kept. 他 lui, 她 lei, 它 a thing or an animal. The pronoun agrees with the Italian noun of its line.
- Tenses: a tale in passato remoto and imperfetto, a story of yesterday in passato prossimo, one choice through the text; 差点儿 + verb is "per poco non" + imperfetto, but 差点儿没 + something wanted did happen: "quasi non" (差点儿没赶上 = l'ho preso per un pelo); what is not real takes congiuntivo and condizionale.
- One thing keeps one Italian name in the three courses: 火锅 = fonduta cinese, 面条 = spaghetti (a dish of 面 = noodles in brodo), 饺子 = ravioli, 包子 = panini al vapore (baozi in lesson 5, whose title has it), 粽子 = involtini di riso; 斤 is mezzo chilo. 阿姨 and 奶奶 to a stranger are "signora", 大爷 "signore", all with Lei; 师傅 and 老板 to who sells or drives are "scusi" or nothing, 老板 of an office "il capo". 老吴 is one name through the lesson: "il vecchio Wu", not also "Lao Wu".
- Verse: the sense line by line, in good Italian prose cut like the verse; a rhyme only if it comes by itself; the note says what is lost.
- In `it:` lines there is no «» and no Chinese character; quoted speech takes "...", a quotation inside it '...'. Real quotation marks and apostrophes are straight.

## Notes

- Ten to twelve, fourteen at most, in the order of the lines. Each starts with the words it explains, **quoted from the line exactly as they stand there**, with their pinyin, then the line's number: «肃然起敬 sùránqǐjìng» (frase 2), .... A few words, not the whole line. Never two pieces of a line joined.
- Each says one or two things, in 40 to 90 words. More is two notes, or has something to cut. Two points on the same line are one note, unless one of them is the lesson's step.
- **The step the block calls "explained" is explained whole**, in as many notes as its parts need: what it does to the sentence and to the reader, where it stands, its sister in another register, what an Italian would say wrongly, the example of the text. Not "lo vedremo". What is "recalled" gets one sentence with its lesson.
- Then the rest: register and its shift; what is meant and not said; the word against its near-synonyms, with the difference said in one line; collocations (which noun this verb takes); an idiom with its real sense first and its image after; irony, and how it is made; the family of a character. New nouns that a note names have their measure word after them in round brackets with pinyin: «食堂 shítáng» (个 ge); when the plan gives none, write none.
- One note at most on characters, from the plan's Characters field: which part stands where, what it says. A part is claimed only if it is really there in the simplified form. A memory aid begins with "Per ricordarlo:". No etymology of your own. A traditional form only where the plan shows one, in a line that contains the word "tradizionale".
- Culture and facts: **only what the block has**, no more surely than the block says it. "To check with a source" is the coordinator's: write it as the block has it, add nothing, name it in the report; "checked" with a date is confirmed. Tales and origins are told as such ("si racconta che", "di solito si spiega così"). No statistics, dates, legends, quotations or anecdotes of your own; no subject of culture that the block does not have.
- **The last line has its note last**, and it alone may speak of the end: what turns, on which word, why it is funny or why it touches, in two or three sentences, without explaining the joke to death.
- Every claim is true for the very form quoted: when unsure, cut it. No "sempre", "mai", "non si dice" where people also say it otherwise. A reason is given only if it is the real one. "Il contrario di" only of a real opposite. A count is a true count.
- References: "(Fondamenti, lezione N)", "(Perfezionamento, lezione N)", "(lezione N)" for this course, "(frase N)" and "(nota N)" inside the lesson. N is the lesson where that very form, in that sense, first stands in a text: `first_seen.py` finds it. Never write a number from memory.
- Say what a word does in this sentence, not in general, and in the right direction (都 in 脸都红了 is "perfino"; "cade" is what is left out, not what is moved); do not explain a form by a sense it has not. A note says nothing twice only to be longer.
- The learner never reads how the course was made or checked: no "nessuna riga dei corsi lo contiene", no "una riga ciascuno".
- No label of the plan ("explained", "Notes", "false friend", the letter F), no word on the making of the course, no praise, no closing line.

## Exercises

- `ex1` five sentences to translate, `ex2` five with [blanks]: new sentences. **At least six of the ten practise the step the lesson brings**: tick them. No line of the text, not even with one word changed; no example of a note.
- Real length: 15–30 characters, with two clauses or more; one of the five may be a short passage of 35. Count them.
- Each is something a Chinese would say or write today in that register, with a point: read it aloud. A sentence that quotes an office notice is a whole notice sentence; a spoken one has its particle.
- Words met only: `plan_zh.py` reports a word that no text had. A word made of two known characters may still be unknown to the learner: check it (`first_seen.py`).
- **One right answer for each blank, settled by the Italian.** The brackets stand round whole words, never half a word: a verb of a fixed pair ([养成]习惯), a connector, a particle, a piece of an idiom. Beware of the pairs that both fit: 能 and 可以, 也许 and 可能, 但是 and 可是, 不管 and 无论, 即使 and 就算 and 哪怕, 由于 and 因为, 不少 and 很多, 由 and 用, 更 and 还, 也 and 都, 正在 and 在, 完 and 好, 次 and 遍, 恐怕 and 也许, 仅 and 只, 以便 and 为了, 居然 and 竟然, 终于 and 总算, 倒 and 却, 忽然 and 突然, 嘛 and 呗. If two are right, blank another word or make the Italian decide.
- A sentence with a reason to be said: not two opposites forced into a frame, no cause that happens in the wrong place, no situation that does not hold together. Two exercises of one lesson never share a frame, and at least three blanks of ex2 are the lesson's own step.
- A blank gives itself away when its word is printed again in the same sentence: blank the word only one can fill.
- The Italian of an exercise is a plain translation, no riddle and no hint; it says what the blank says and nothing the Chinese lacks.
- Numbers in characters. No names of persons, but for those of the text.

## Open tasks

- One or two a lesson, those of the block, in its order. Each is an item of `tasks:`: the model answer in Chinese, **copied from the block character for character** ("Model"), on one line; under it `it:` its Italian, `task.it:` the instruction, `rubric.it:` the check list. No `pron:` under a task.
- `task.it:` tells the learner (tu) what to write, for whom, in which register and how long, in one to three sentences: "Riscrivi ..., in circa 80 caratteri". Lengths are counted in characters. It never shows the solution.
- `rubric.it:` four or five points separated by `;`, each a thing the learner can tick by looking at his own text: a fact kept, a register, a form used, a length, an effect. They come from the block's rubric, made clear; the Chinese in them stands in «» with its pinyin. The model answer meets every one of them: check it.
- A rubric never asks for a word that the lesson has not explained.

## Revisions (7, 14 ... 98)

- The text of the plan with `refs:` on every line: the lessons of this course, earlier than this one, whose words, forms or devices it uses. No exercises. One task.
- `notes.it:` opens with one or two lines on what this week taught, in words of their own (never the opening of an earlier revision), then a line with the new words of the text with pinyin and Italian (the plan's Notes field). An empty line, then the numbered sections of the plan, in its order, all of them, with every item they name.
- A table: a row of headings first, no `|---|` row, no «», every cell filled, the pinyin beside every Chinese example, the lesson in the last cell: `5` for this course, `Perfezionamento 36`, `Fondamenti 95`.
- **An example is copied from the text of the lesson cited, in that very form**, a whole line or a piece of one, never two pieces joined, never from its exercises, tasks or notes, never made up. A form that no text holds goes in a line "Completamento: ..." under the table with its pinyin and its meaning, after a grep that shows there is none.
- A table holds only what its title says, and each row belongs to its row's class. The Italian heading of a column is true of every cell under it.
- Where the plan says "no table", the section is two or three sentences or a short list.
- It ends with its last table or line: no closing remark.

## Conventions

- Chinese stands in «» with its pinyin inside, after a space: «学生 xuésheng», «你吃什么？ Nǐ chī shénme?»: a word or phrase with a small letter and no full stop, a whole sentence with its capital and its final mark. Italian words and glosses are in "..." or plain, never in «». The second time in the same note the pinyin may stay out if the first is near.
- 不 and 一 with the tone they are said with (bú shì, yí ge, yì bēi), two third tones as they are (nǐ hǎo), the neutral tone without a mark, 儿 as r (yìdiǎnr). 里 after a noun is li, 上 is shang; 个 is ge; 过 after a verb is guo. V + 得 / 不 + result is one word: chībuwán, kàndejiàn, tīngdechūlai; but kàn bu qīngchu. A verb said twice has its second syllable neutral: kànkan. A measure word stands apart: yí zhèn dàyǔ. **One word keeps one pinyin through the whole course**: grep the earlier lessons before you join or part it.
- After a name and a colon (二叔：……) the pinyin goes on with a small letter, as the tool writes it. After "……" it goes on with a small letter when the sentence goes on, with a capital when a new one begins. A piece of a sentence, in a note or in a table, begins with a small letter.
- A verb with 上 as its result is one word (chuānshàng, dàishàng, gǎnshàng, héshàng; but 关上 guānshang); so are 好 + verb of the senses (hǎohē, hǎotīng) and the verbs of 走, 掉, 完, 到, 成 as a result (názǒu, cādiào, shuōwán). 地 after an adverb is de, on the ground dì. The pinyin of a quote keeps the joins of the line it comes from: duànle, diàole inside a sentence, never "duàn le".
- A wrong form is shown only right after "non" or "mai": non «他是很高 tā shì hěn gāo». Anywhere else the checker and the learner take it for a mistake.
- One Italian term for each thing: carattere (never ideogramma or segno), parola di misura (never classificatore), particella, tono, sillaba, verbo, aggettivo, soggetto, oggetto, risultato and direzione after a verb, tema (what stands at the head), registro. A structure is named by its characters: «把 bǎ», «是……的 shì…… de». Chinese words and particles are masculine: il «了», un «的».
- The first course is "Fondamenti", the second "Perfezionamento", this one "questo corso"; "Padronanza" only in lessons 25, 49 and 99.
- Chinese punctuation is full-width (，。？！：；、“”《》……——), the pinyin's is ours, with no space before it. No English word where Italian has one.

## Chinese to keep exact

No tool is sure of these: read every Chinese sentence you wrote yourself (exercises, examples in notes) once for each point.

1. **Order.** Subject, time, place or person or means, verb, object: 我明天跟朋友在家吃饭. After the verb stand only the object, how long, how many times, the result.
2. **是** only between two nouns, or with 的: 他很高, mai 他是很高.
3. **了** is no past tense. After the verb: one fact done; at the end: something is new. None with 没, with habits, with 是, 在, 有, 想, 喜欢, 知道, with an adjective in the past (昨天很冷).
4. **没** for what did not happen, and with 有; **不** for the rest.
5. A **measure word** between a number or 这, 那, 哪, 每, 几 and the noun; only in notices and lists the number may follow the noun (饼干六盒). **两** before it, **二** in counting, in 十二, 二十, 第二.
6. **的** before a noun, **得** after a verb, **地** before a verb. **在** and **再**, **他** and **她** and **它**, **做** and **作**, **那** and **哪**: the ear does not hear the difference.
7. **把** wants a known thing before the verb and something after it (a result, a place, a person, 了). The negation and 请 stand before 把. **被** wants something after the verb too.
8. **比** with a bare adjective, no 很: 比我高, 比我高多了.
9. **也, 都, 就, 才, 还, 却, 则, 倒, 偏偏, 明明, 居然, 终于** after the subject and before the verb; 毕竟, 反正, 恐怕, 幸亏 may stand first.
10. What describes stands before what is described, whole sentences too, with 的: 我昨天买的书.
11. **见面, 结婚, 帮忙, 聊天, 睡觉, 生气, 吵架, 道歉** take no object: 跟他见面, 帮他的忙, 向他道歉; number and time go in the middle: 吵了一架.
12. The two halves of a sentence keep their pair: 尽管 / 固然 …… 可是; 除非 …… 否则 / 才; 哪怕 / 即使 / 就算 …… 也; 只要 …… 就; 只有 …… 才; 与其 …… 不如; 宁可 …… 也不; 不但 …… 而且; 之所以 …… 是因为. 以便 and 以免 open the second half.
13. **Register does not mix**, unless the mixing is the joke of the sentence: 予以, 加以, 即可, 凡, 须, 之, 其, 则, 故, 兹, 本人 live on the page, 呗, 嘛, 啦, 来着, 着呢 in the mouth. A written verb of two syllables takes a noun or verb of two: 进行调查, mai 进行查; 加以检查, mai 加以查.
14. 会 (have learnt, will), 能 (be able), 可以 (be allowed); 想, 要, 觉得; 知道, 认识, 会; 带, 拿, 送, 穿, 戴; 问, 请, 要.
15. **The verb and noun that go together**: 提高水平, 解决问题, 改变主意, 养成习惯, 打破纪录, 发表文章, 履行合同, 承担责任, 引起注意, 发挥作用. When unsure that people join two words, take a plainer pair.
16. **An idiom of four characters** has its own grammar and its own objects: use one only as the text or the plan uses it. Never an idiom because it "sounds right".
17. Natural first: the subject left out when it is clear, no 我 in every clause, no 的 where Chinese drops it, few connectives in speech, the little words where people put them, nothing translated word for word from Italian (no 在……的时候 for every "quando", no 一个 for every "un", no 被 for every passive).

## Content

- Everyday modern life, gently humorous, mainland China first. No politics of today, war, religion as a topic, no jokes about nations, regions, bodies or accents. Real people only where the block names them, with the block's facts; never an invented saying. Everything original. Never open the reference course books (they are kept outside the repository), a PDF, an audio file; work/zh/old-drafts/, work/zh/lessons/ and work/zh/syllabus.md are early drafts: never copy from them. Never open a file named pron-key*.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- The app's voice cannot say xiong, qiong, jiong: none of those characters in an exercise (兄, 雄, 胸, 熊, 穷 ...).

## Commands you may run

Besides reading files and grep, only these:

- `python3 -I work/tools/pinyin_zh.py work/zh/it/mastery/NNN.txt --write` (adds the missing pinyin, prints what it cannot settle)
- `python3 -I work/tools/pinyin_zh.py --say "我昨天买的书"` (the pinyin of a phrase, to quote in a note: read it, the tool can be wrong)
- `python3 -I work/tools/quote_zh.py work/zh/it/mastery/NNN.txt --write` (adds the pinyin that a «...», a measure word in brackets or a table cell lacks, in the instructions and rubrics of the tasks too)
- `python3 -I work/tools/plan_zh.py work/zh/it/mastery.md work/zh/it/mastery/NNN.txt` (text, title, voices, pinyin by hand and model answers as in the plan; in the exercises a form used too early or a word not met; it must print nothing)
- `python3 -I work/tools/check_zh.py work/zh/it/mastery/NNN.txt` (what is certainly wrong; it must print nothing)
- `python3 -I work/tools/check_zh.py --unknown work/zh/it/mastery/NNN.txt` (what is doubtful: read each line, correct or keep)
- `python3 -I work/tools/check_zh.py --say 银行 书` (a word's readings, measure words, level, meaning)
- `python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'` and the same with `work/zh/it/perfectionnement` and `work/zh/it/mastery`
- `python3 -I work/tools/table_zh.py work/zh/it/mastery N N` (a revision: every example stands in the lesson cited; only components of characters may remain)
- `python3 -I work/tools/extra_checks.py work/zh/it/mastery/NNN.txt`
- `python3 -I work/tools/lengthen_check.py work/zh/it/mastery work/zh/it/mastery N N`
- `target/release/marea --check work/zh/it/mastery/NNN.txt`

No git, no cargo, nothing outside your own lesson files. Characters are searched with `LC_ALL=C.UTF-8 grep`.

## Review checklist, for each lesson before you finish

1. The block ticked off item by item: text, title, voices and model answers as they stand (plan_zh.py prints nothing); every "explained" clause of Grammar; the Notes and Characters subjects, in line order; Culture only as the block has it; Aside where there is one. In every course before this one, half of the faults were items of the block left out.
2. **Every Chinese sentence you wrote yourself, one by one**: would a Chinese say it, in this place, in this register, today? where do time and place stand? is there a 是, a 了, a 的, a 很 too many? is there a measure word? do verb and object go together?
3. The Italian, line by line against the Chinese: every small word rendered, who does what, tu / Lei, gender, number, tense, the register; no English. Then the Italian alone, from the first line to the last: does the end land?
4. Notes: ten to twelve, each starting from its «phrase» as it stands in the line named, under 90 words, every claim true, every reference opened, every «...» with its pinyin; the end only in the last one.
5. ex1 five, ex2 five; the step in at least six; the length counted; one answer for each blank.
6. Tasks: model copied, `it:`, `task.it:`, `rubric.it:` with four or five points; the model ticks them all.
7. A revision: every section and row of the plan, headings in every table, every cell filled, every example found in the lesson cited (table_zh.py).
8. `pinyin_zh.py --write` run last on the final text and its pinyin read; check_zh.py prints nothing, its `--unknown` list read; then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the checker output, the pinyin lines you wrote by hand in the exercises, which six exercises practise the step, the facts marked "to check with a source", any line of the plan that seems wrong or unnatural to you.

## Rules carried over from the second course (its weeks 4–10)

The faults that came back there week after week. Tick each one before you finish a lesson.

**The Italian of the lines**
- Say to yourself what the line means, then write it: 多了一个跟我一起洗碗的人 is "ho una persona in più che lava i piatti con me" (the son-in-law), never "ne ho guadagnata una"; 唯独不会说假话 is "una cosa sola non sapeva fare", never "soltanto lui non sapeva"; 你问她，是什么意思 is "tu che chiedi di lei, che vuol dire?"; 遛狗呢，您这是？ asks the other person.
- Hear the Italian as an Italian does: "pensaci tu" is "take care of it"; "ieri sera" is not the night one slept ("stanotte"); "mi ha tolto cinquecento yuan" is a theft ("mi ha fatto ... di sconto"); 想多了 is "farsi troppe idee"; 后果自负 "a suo rischio e pericolo".
- Compute numbers and tenses: 六百八 is 680; 车刚开 in a tale is "era appena partito"; a story of the past stays in the past in the exercises too.
- One subject for each Italian sentence; after "dovunque" and "tanto vale che" a subjunctive with its subject. A comic notice is written as a real one is: "Esaminato il caso, l'azienda decide".
- Classical verse: first say who does what (言师采药去: "dice che il maestro è andato").
- 小何 is Xiao He, never "He" alone; 王姐, 谭姐 are "signora", explained once in a note; 老师 follows `voices:` (f: "professoressa", "maestra"). Who says 您 keeps Lei to the end, also when he is surprised.
- A noun that comes back as 那本书 is one from its first line; one thing has one Italian name through title, lines and notes.

**The exercises**
- Read each for its sense and its reason: 别把困难放在眼里 does not mean "non sottovalutare"; 何况 adds a further reason to a first one, 也就是说 draws what follows, 却 stands in the half that goes against expectation; 把 wants something after the verb.
- Before keeping a blank try its sisters: 都 / 一律, 一顿 / 一通, 即使 / 哪怕, 但是 / 然而, 然后 / 随后, 巴不得 / 恨不得, 看 / 靠, 是 / 而是. If one fits the Italian, blank another word.
- 一个字也没错, not 不错 ("not bad"). 故 never before 意大利人 (the eye reads 故意). A saying keeps its usual grammar: 一五一十地讲, 心里七上八下.
- Not the same sentence or frame twice in a lesson; a word made of met characters can be unmet (香味, 俩, 回国): run plan_zh.py before finishing.

**The notes and the tables**
- Tick every item of the block's Grammar, Notes and Characters: each reaches a note or a table, also those the text lacks.
- Notes in line order; look in `voices:` who speaks before you name the speaker; a claim only as the block has it, a part of a character only where the simplified form has it (线 has 纟, 瓷 has 瓦 below).
- "Fondamenti, lezione N" means that word in that sense (粉丝 in 90 is vermicelli, 至于 in 8 is "quanto a").
- «» hold Chinese only, an Italian gloss stands in "..."; also in the opening lines and headings of a revision a Chinese word has «» and pinyin. An `it:` line holds no Chinese character: pinyin in quotation marks.
- `refs:` are grepped, never guessed.

**The pinyin joined as in the other two courses**: yuè lái yuè, měi tiān, yì zhěngtiān, zhèzhǒng, nàzhǒng, zhèwèi, nàwèi, gèwèi, bù néng, guì gōngsī, huí jiā, pá shān, shàngchuáng, yí bù, wǎng qián, hǎo jǐ, 没过几天 méi guò jǐ tiān. The check over all three: `python3 -I work/tools/joins_zh.py work/zh/it/foundation work/zh/it/perfectionnement work/zh/it/mastery | grep M` (many rows are two different words: read the lines, look only at yours).

## Rules added after week 1

- Read each exercise as a small story and ask whether it can happen: no thought arrives after its own proof (3: «只回了“收到”，我还以为他没看»), no time the app forbids (3: a message withdrawn after three minutes), no cause that does not cause (4: not trading, so the price stands still), and the verb of the thing (5: a football is 踢, not 打).
- The court, classical and office forms keep their own speaker and company: «儿臣» is only what a child calls himself, never what the father calls the child (6); «乃是» goes with «今日», not «今天» (6); «和面» is huó, so keep a two-reading verb out of an exercise (3).
- A task that asks to rewrite or answer gives in task.it what is to be rewritten, and its rubric asks only for what the plan's model does (6: five breakfast sentences that the task never showed).
- A revision table has a real row or no row: no «(sotto)» in a cell, no example moved to another column or register to fill it, no «Completamento» in another sense (7: «从今天起» as net speech, «用餐» as classical, «掉坑里» for "cadere").
- The court register is kept in Italian through every line that has it: 父皇 is "Maestà padre" each time, 儿臣 "la Sua umile figlia", never dropped (lesson 6).
- Italian to check aloud: "all'una", not "alle una"; 周六 of one story is "sabato", not "il sabato"; 请 on a child's notice is "per favore" (lessons 4, 7).
- 第五天 is dì wǔ tiān; V+出去 / 下来 is fā chūqu, tíng xiàlai; 忍不住 rěnbuzhù; 谁也不见 bú jiàn is two words (不见 bújiàn is "sparito") (lessons 3, 4, 6, 7).
- In a rubric each point is one plain sentence: read it as the learner who ticks it (lesson 3).

## Rules added after week 2

- A word or particle that a later line takes up again gets one Italian word that works in every place, chosen before the first line: 好啊 glad and angry is "ah, bene" three times, never "ci sto" and then "lo stesso «ah, sì»"; a note on «吧» needs something of it to be seen in the line (lesson 9).
- Before the Italian or a note of a punchline or a flattering answer, work out who speaks to whom and who gains: who lends what to whom (11, last line), 我还以为没完呢 "I thought there was more" (14), 老同学 said to a woman (11).
- The word of a blank stands nowhere else in the exercises of the lesson, in ex1 or ex2: not 不赖 or 凑合 translated in ex1 and blanked in ex2 (12), not 创造力 or 随时 (13).
- A scale of judgements needs Italian words that Italians use as judgements: 凑合 "così così", not "va così"; 不赖 "mica male" or "non è mica male"; one character more in Chinese is one word more in Italian (还真行: "davvero passabile") (lesson 12).
- Who says what, by `voices:`, before a note says "lei" or "lui": the car sold long ago is his (lesson 11).
- The why of a character's part is given only when it is true: 冫 in 凑 says nothing (lesson 11). No claim about "un cinese": say who, in this scene.
- Pinyin: 上大学 shàng dàxué, 还给 huán gěi, 直说 zhí shuō, 追加 zhuījiā, 仅供参考 jǐn gōng cānkǎo, 嘴里 zuǐ li, 销售部 xiāoshòubù (lessons 9–14).
- A schema in a note has its pinyin too: «没……没…… méi…… méi……», not «没A没B» (lesson 9).

## Rules added after week 3

- An exercise for a figure, a fallacy or a euphemism is a real instance of it, used in its own sense: a house filling up with shopping is no 滑坡谬误 (17), and «公司刚刚调整结构，没有人离开» turns the euphemism against itself (18).
- Every item of the Grammar field is written somewhere, the short ones too: the name 反问 (15), 零A (16), who a euphemism protects and 谁都……谁也不 (18), the refutation by a plain fact and 不管……都 (19).
- A rubric asks only for the form the model answer has: not «将永远» when the model says 将不再, 将第一次 (15).
- 咬 of a mosquito is "pungere" in Italian, never "mordere" (20); 让你穿条裤子都不行 is "non posso nemmeno farti mettere", not "non riesci nemmeno a mettere" (17).
- Pinyin: 一大束 is read as a name (write 一束很大的花); 这么直的话 is zhí de huà; 过 after a verb is guo, fànguo cuò, méi shàngguo dàxué (17, 18, 20).
- An Italian gloss in a note stands in "...", never in '...' (lessons 15–20): single quotes are only for a quotation inside a quotation.
- In a table "che cosa si dice / che cosa si intende" the second cell is the naked word (è vecchio, è morto, licenzia), never the euphemism again (lesson 21).
- 到大街上去 is 大街上 + 去: dào dàjiē shang qù, not shàngqu; 穿上去 is chuān shàngqu; 上了年纪 shàngle niánjì; 一楼 yī lóu; 最好的 "the best" zuì hǎo de (最好 zuìhǎo is "had better") (lessons 15, 16, 18, 21).
- 师傅 said to a driver is "Scusi" when one calls him; inside 您说得对 it falls: "Ha ragione Lei" (lesson 19).
- The brackets of a blank hold the whole word: [受得了], not 受得[了] (lesson 18).
- "Di' a un amico", with the apostrophe, is the imperative (lesson 16).

## Rules added after week 4

- No note before the last hands the reader what the end withholds, not even in passing: that the director does not remember a name (23, note on «加油啊»), the question «谁包的» (24, note 1).
- A gloss that sounds clever is checked like a fact: two «谁…… 谁……» of a rule are one person (24), «两位» does count two (22), it is the reflected moon that breaks, not the well (27).
- Blank words are counted over both exercises before finishing: «又», «总有», «没», «不», «更» stood elsewhere or twice in the same sentence (22, 23, 26).
- A tale keeps passato remoto and imperfetto to its last line, the tasks' too (27); a girl detective is "la sottoscritta" (24).
- A rubric point that the plan's model does not meet is a fault of the plan: correct the model there and in the lesson (25: praise with «好» was missing).
- 铺 as a bed or a berth is pù: 下铺 xiàpù, 上铺 shàngpù (lesson 28). 只见 zhǐjiàn, 天上 tiān shang, 往前 wǎng qián, 四十年里 nián li (lessons 22, 25, 27).
- The dots of a schema are always six: «既然……，那就……», in the pinyin too; 过 in 曾经……过 is guo (lesson 24).
- "Per poco non" takes the imperfetto: "per poco non urlavo" (lesson 24). An hour in the voice of a police report is "ore ventidue e otto minuti".
- "One after the other" agrees with its noun: "si accese una lampada dopo l'altra" (lesson 27).

## Rules added after week 5

- The line that plants the end shows in Italian the thing the end takes up: «一张爸爸» is "un foglio di papà", not "un papà" (29); 终于 of a death is "finalmente", not "alla fine" (30).
- A lesson on characters or words practises them in the exercises too, naming the parts or the word meant (“从”字是两个“人”), not with everyday sentences (33: no sentence of ex1 had the step).
- 落 has two readings that matter: 落在办公室 "left behind" is là, 落在手里 "ends up" is luò; keep the first out of an exercise (33).
- A verb-and-noun table of a revision holds every pair the week's lesson teaches, the unprinted ones under "Completamento" (35: 养成习惯, 履行合同 and 引起注意 were missing).
- 字 counted or changed is "carattere" in every line, not "parola" (34, 35); a 搭配 is "accoppiata", never "collocamento", which is finding someone a job (31).
- "Per ricordarlo" must be true and make sense as Italian: read it alone (lessons 32, 33).
- Who speaks: in a two-voice dialogue the odd lines are one person's and the even lines the other's; check it before "la smentita del figlio" (lesson 33).
- 呛人 is qiàng rén (smoke that stings); 坐下来 zuò xiàlai; 就算……了 "it already counts as" is jiù suàn, 就算 "even if" jiùsuàn (lessons 29, 32, 33).
- A character is masculine in Italian: "lo shì di shìqing", "è lo zài di xiànzài" (lesson 34).
- One gloss for a new word in the lesson and in the revision: 团建 "gita aziendale", 订金 "acconto" (lessons 32, 34, 35).

## Rules added after week 6

- Count every exercise before finishing, office sentences too: at least fifteen characters ("对此，我们高度重视。" is ten; lessons 36–42), and a word of a later lesson is not met (视为 in 36, a lesson before 38 brings it).
- A claim that a word "already stood in lesson N", or what a title or a word plays on, is checked in that very text: 视为 is not in 36, 认为 starts in Fondamenti 89, 一声 in Perfezionamento 10, the title of 40 has no 告 (lessons 38, 40, 41).
- "本台", "我方" are the speaker's own ("questo ufficio", "la scrivente"); "codesto" is only the addressee's (贵台) (lesson 40).
- A reporter, a teacher or a lawyer keeps the gender of `voices:` in the task's Italian too: "la giornalista" (lesson 37).
- A note says nothing that sounds like an explanation and is none ("la frase arriva a un punto, e lì si ferma"): say what the word does, or cut (lessons 36, 38, 39, 40).
- 归个人所有 gèrén suǒyǒu, 大笑 dàxiào, 洗车费 xǐchē fèi, 从……上看 cóng…… shang kàn, 这条路上 zhè tiáo lù shang (lessons 36, 37, 40, 41).
- 过年再说 is "se ne riparla a Capodanno", never "dopo" (lesson 39). 面条 is "noodles" everywhere, never "spaghetti" (lesson 42).
- 老 + surname is "il vecchio Hao", "il vecchio Yin", never "Lao Hao" (lessons 35, 42).
- A clause of a contract or of a ruling must be true to what the Chinese measures: 以……为准 names the thing that decides (lesson 38).

## Rules added after week 7

- Before the first `it:` line or note, fix each speaker's gender from `voices:`, a title and a surname too: 翁教授 who speaks as f is "la professoressa Weng" everywhere (lesson 46).
- A sentence with 连……也 / 都 比不上 or 为……所 is turned round before it is translated: 连松烟墨也比不上 says that the famous ink is the one beaten, and 为广大顾客所熟悉 does say by whom (lessons 44, 47).
- A character memory aid is checked part by part: 瓜 has the hook inside and 爪 has not; 玫瑰 have 王, not 木; 把 puts the object, not the subject, before the verb (lessons 45, 47, 48).
- No note repeats the plan's instruction to the writer ("Cultura:", "non ha fonte", "si dice che lui la usa, mai che l'ha inventata"): write the fact itself, only as sure as the block has it (lessons 45, 47, 48).
- The column "Nel parlato" or "forma parlata" of a revision table holds Chinese, the Italian sense has its own column; and a table has a row for every item of its section, one from each lesson (49: no example row, no title and no thanks of a paper).
- The checker's last list of wk.sh ("line of N") shows pinyin that a note writes otherwise than the line it quotes: make the note follow the line (lessons 22, 30, 38, 47, 48).
- An answer after a silence is written "...Sono io": no space after the three dots (lessons 43, 46).
- A memory aid or a list of characters uses only characters of this lesson (lesson 44).
- The person of a lesson keeps the same sex in the lines and in the notes: 翁教授 is la professoressa (lesson 46).

## Rules added after week 8

- A regional or running word needs one odd Italian word that works in every line that takes it up (整 "combinare", 埋汰 "zozzo", 唠嗑 "ciacolare"), and a mixed-dialect last line keeps the plan's mixed Italian; a pun on sound is shown in pinyin, 歌 "gē" / 鸽 "gēzi" (lessons 50, 56).
- Every clause of Grammar and every subject of Notes is ticked off one by one: the dialect's words were quoted and half of them never explained (啥, 老, 吃咖啡, 侬, 跟你看我不一样, 凤爪; lessons 50, 52, 53).
- A note says who speaks and what happens only after counting the lines: the zoo joke is Lin's, not Zhang's; the tea goes into the wife's bowl; a table that 果然 stops wobbling was never "feared" (lessons 51, 53, 54).
- An idiom or a verb in an exercise keeps its own object and a possible situation: 一丝不乱 is hair, not chopsticks; nobody leans on a stick with strong legs or orders "a seat" (lessons 52, 53, 54).
- 上大学 is shàng dàxué (上 is the verb); 坐到晚上 zuò dào wǎnshang (lessons 50, 51).
- When the Italian line keeps a Chinese word in pinyin, its sense stands beside it in brackets the first time; the last word of a joke is given in Italian (lesson 54, "Tiramisù").
- Title and first line say the same thing in the same person: tu with tu (lesson 50).

## Rules added after week 9

- A line whose joke is a sound shows the pinyin word in the Italian itself, with its sense in brackets, in every line that turns on it: "ciao" alone loses 吵, "quattordici" loses 四 / 十, "Il fratello" loses 哥拉 (lessons 57, 60, 61).
- 您 in Chinese is Lei in every Italian line of that speaker, short ones too, and a sudden 你 is tu: "Sei ingrassato" and "Ma va'" were said to a 您; 谢谢你 to the clerk was made Lei (lessons 57, 62).
- Read the two exercises for cause and sound before anything: 蓝 for 兰 is no mistake one can hear, a washed car answers no 有道理, a small room makes nobody bend, a boss does not 独当一面 (lessons 57, 58, 60, 61).
- Every note ends on its own line and says a thing that is true of the line: two notes glued as "esce.3.", a source's three books given to one author, and filler such as "la frase è la sua prima battuta da trovatore" were all there (lessons 58, 59, 61, 62).
- V + 成 + 了 is V chéngle: 听成了 tīng chéngle, 念成了 niàn chéngle; V + 坏, 光 are one word: 洗坏了 xǐhuàile, 丢光了 diūguāng le (lessons 60, 61, 62).
- 见一面 jiàn yí miàn, 从头到尾 cóngtóudàowěi, 这回 zhè huí (lessons 58, 60, 62).
- Verses in the Italian line are separated by " / ", all of them in the lesson the same way (lesson 58).
- A book title inside a note stands in «» with its pinyin, or is left out; never bare 《》 (lesson 58).
- `refs:` separates the numbers with spaces, no commas (lesson 63).

## Rules added after week 10

- An exercise on an idiom keeps the idiom's own sense and object, and the sentence must hold together: 狼吞虎咽 is only for food, 差强人意 does not go with «不算满意», nobody sends an incurable patient to another doctor, hearing a door is no «说走就走» (lessons 65, 66, 67).
- Translated idiom is a blanked idiom given away: a word in [ ] of ex2 is not used or translated in ex1, so share the six idioms of a lesson between the two (lesson 66: four of five were in both).
- A chain or a pun on sound shows the pinyin in every Italian line of the chain, and in the Italian of the model: translating the senses alone leaves nothing chained (lesson 70).
- Who is the subject of a report in code is checked: «刚接完一个电话» is the boss, not the speaker, and «自己开个小店» is the grandson's own shop (lessons 65, 69).
- A note on a character says where the part really is (the dot of «兔» is at the bottom right) and one «Per ricordarlo» makes sense alone; one character note a lesson, not two or three (lessons 64, 65, 67, 68).
- 街上 jiē shang, 这条路上 zhè tiáo lù shang, “……”里的话 li de huà: the place word after a noun is apart and without a tone (lessons 66, 68).
- 闷热 mēnrè, 火上加油 huǒshàngjiāyóu, 记得住 jìdezhù also when it is the blank; 不管 "not to care" is bù guǎn, "no matter" bùguǎn (lessons 65, 68, 69, 70).
- One character keeps one form of address through a scene: the doctor says 您 to every patient (lesson 66).
- The animal of a fable has in Italian the gender of its Italian name: il corvo, lui, also when the Chinese writes 她 (lesson 64).
- Quotes inside an Italian quote are single: "mi chiamo 'míngrìhuánghuā'" (lesson 66).

## Rules added after week 11

- A word of a [blank] stands nowhere else in ex1 or ex2, not even as a small word: 唯独, 样样, 因为 were printed in ex1 and blanked in ex2, and 把 stood in three sentences (lessons 73, 75).
- task.it keeps the time, the length and the secret of the plan: it does not say who the culprit is, and a model that contradicts its task is corrected (lesson 73 "chi ha messo il caffè", 71 五十分钟 against "cinque minuti").
- A tale keeps one tense from the first Italian line to the last, and 人家, 他 are traced to their person before they are translated: 人家女儿 is the seller's daughter (lessons 72, 74, 76).
- A note counts what it says it counts and says only what the block's step needs: three «把», not four; 限购 is the verb "limitare"; a memory aid uses the parts that the simplified character has (lessons 71, 73, 74, 75).
- Tick Grammar and Notes item by item before finishing: «流水句», quotation marks as distance, the subjects of the train and of 就着, the grandmother's hen as a hen (lessons 72, 74).
- Read the characters before the pinyin: 来稿中选出来的 is láigǎo zhōng xuǎn chūlai de ("chosen among"), not zhòngxuǎn (lesson 75).
- 开门 kāi mén, 台上 tái shang, 系好了 jìhǎo le, 想好了 xiǎnghǎole, 订好了 dìnghǎole, 坐下了 zuòxia le, 亲口 qīnkǒu, 看一看 kàn yi kàn; 再说 "then say" is zài shuō, "besides, later" zàishuō; V + 到 + place or limit is apart: 过到一块儿 guò dào yíkuàir (lessons 71–76).
- A note that counts ("in six characters") is counted again after every change (lesson 74).

## Rules added after week 12

- Picture what a note or an Italian line claims before writing it: walking to a lamp the shadow shortens, it does not first lengthen; 三个不少 is "tre non sono poche", never "tre non bastano" (lessons 80, 81).
- A fact in a note is true of the very thing: 苏轼 is a Song poet, not Tang; 骂 has two 口 on top, not 罒; 小鲁 is 小 + surname, not a whole name; 凉 is not "tiepido e freddo insieme" (lessons 82, 83, 84).
- The narrative of a text keeps the tense of the plan's Italian last line from the first line on: "disse" at the end means passato remoto and imperfetto everywhere (lesson 84).
- 她 and 他 are read in the Chinese before the noun is translated: 一个背着书包的孩子，她 is "una bambina" (lesson 80).
- 一千 yìqiān, 一万 yíwàn are one word before a measure word; "only want" is zhǐ yào, "as long as" zhǐyào; 慢慢 mànmàn, 刚刚 gānggāng, 道理 dàoli, 楼下 lóu xià (lessons 78, 80, 81, 84).
- V + 好 "ready, well" is one word: 抄好 chāohǎo, 想好 xiǎnghǎo, 包好 bāohǎo (lessons 79, 83).
- 字 is "carattere" in Italian, never "parola", above all where one reads the first of every verse (lessons 83, 84).
- When the Chinese rhymes to make one laugh, the Italian rhymes too, and says the same thing (lesson 84).

## Rules added after week 13

- A classical word is practised inside a whole classical sentence or quoted in a modern one ("取之" 就是 …), never dropped into modern speech: «他遂把鞋子放回原处», «夜已经深矣», «天亮时则停了» (lessons 85, 86).
- The Italian of a classical-plus-modern line renders both halves, and names no one the Chinese does not: «吾妻死之年所手植也» does not say the wife planted the tree (lessons 85, 88).
- A note never repeats the plan's instruction or the making of the course ("si dice una volta sola", "tre esempi bastano", "è un fatto sicuro", "verificato il …"), and checks who says a polite word: «光临» is the host's, the last line of 89 is the mother's (lessons 86, 87, 88, 89).
- A pun carried by the Italian stays whole through the lesson: "umile" in the quotation, "umido" in the last line; 犬子 keeps a dog in every line that leads to 真犬 (lessons 89, 90).
- A table column headed "nel parlato" holds the spoken equivalent of that row, not a nearby line of the text: «别推门» is not «请勿倚靠车门» (lesson 91).
- After correcting the Italian of a dialogue, read every pair again, Chinese and Italian side by side: in lesson 87 eight lines had slipped down by one, two were printed twice and the last joke was lost.
- 试一试 shì yi shì; 一刻钟 yí kè zhōng; 坐下 zuòxia; 穿不进去 chuānbujìnqu; 上大学 shàng dàxué (lessons 85, 86, 87, 88).
- A high-school 老师 is "il professore", a primary-school one "il maestro" (lesson 88).
- When a task's model has a pun, the Italian needs one that works too: 长生……虫 "avrà per sempre..." / "... i vermi" (lesson 91).

## Rules added after week 14

- A note on a character, a structure or a fact is checked against the very form: 琴 is a given name, not a surname; 夸 has 大 on top and no 口, 辞 has 辛 on the right; a glass pane is replaced while the window stays (lessons 92, 93, 94, 97).
- An exercise has fifteen characters counted and one answer: 带着 and 怀着, 没有吵架 and 没有吵成, 注意身体 and 保重身体 all fit their Italian, so blank another word (lessons 92, 93, 95, 97).
- The Italian takes the right person and sense of a line: 你又辣又苦了 is said to the boy ("amaro"), 跑得远 is far off key, not "from far away", 第一个音 is a sound, not a syllable, 有点儿甜 is not "troppo dolce" (lessons 92–95).
- Every subject of Grammar and Notes of the block reaches a note, the revision's too: the diary by the hour, the hot tea, 够了，够了 twice, the daughter at the door (lessons 92, 94, 98).
- A polite refusal is not glossed by its words: the «够了，够了» that loses the plate is "insist a little", not "I want no more" (lesson 98).
- 过 "past, across, too far" keeps its tone (走过沙漠 zǒuguò shāmò, 煮过了头 zhǔguòle tóu); only 过 of experience is guo (lessons 95, 97).
- 每当 měidāng, 初二 chū'èr, 飞快 fēikuài, 坐下 zuòxia, 看不懂 kànbudǒng, 洗碗 xǐ wǎn (lessons 92, 93, 96, 97, 98).
- What an Italian cooks in Italy is pasta in the Italian line, also when the Chinese says 面条 (lesson 95).

## Rules added after week 15

- 把A说成B means that B came out instead of A: the Italian says which word was meant and which was said (99: «把“卖”说成“买”» is "volendo dire mài, ha detto mǎi").
- In a list of the holder's abilities, check whose action each clause is: in 能听懂“我马上就到” the one who has not left is the speaker heard, not the holder (99).
- Block items that are easy to drop are the ones after the last semicolon: the seal and "every sentence true" (99), the one closing line of the last note and why an essay ends on another's words (100).
- An exercise is read for its logic before its step: «下雨的时候，屋顶是去年才换的» holds nothing together (99).
- 说成 shuōchéng, 心里 xīnli, 愣住了 lèngzhù le at the end of a sentence (lessons 99, 100).
