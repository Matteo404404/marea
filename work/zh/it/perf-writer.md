# Chinese for Italian speakers, Perfectionnement: what every week must follow

This brief is complete: every rule of the course stands here. Read, in this order:

1. This file, whole, with every section "Rules added after week N" at its end.
2. The plan, work/zh/it/perfectionnement.md: its opening sections, the grammar path table, then your lessons' blocks, twice.
3. The model, work/zh/it/perfectionnement/001.txt (a word lesson): match its layout, the length of its notes and its voice. For the layout of a revision only: work/zh/it/foundation/098.txt (never its content).
4. The lessons already written in work/zh/it/perfectionnement/, all of the week before yours at least.
5. Foundation is known to the learner: work/zh/it/foundation/*.txt (100 lessons) and its plan work/zh/it/foundation.md, whose grammar path table names the lesson that explains each point. You open them to point back, not to read them through.

**The three things that come first**

- **The Chinese of the text is in the plan. Copy it, character for character**, with its punctuation. You write the rest: the Italian, the notes, the exercises, the tables. A line that seems wrong to you is copied all the same and named in your report.
- **No tone, no character and no measure word from memory, ever.** The pinyin comes from `pinyin_zh.py` or from the plan's "Pinyin by hand"; the reading, the measure word and the level of a word from the plan's Words or from `check_zh.py --say`.
- **Nothing before its lesson.** Exercises, examples in notes and tables use only words met in a text of Foundation or of this course up to this lesson, and only structures the path has brought.

Files: work/zh/it/perfectionnement/NNN.txt, one lesson each, a new file you create, starting:

    course: zh
    stage: perfectionnement
    bases: it

    == N B2
    numeral: 第二课
    title: ...
    title.it: ...

Levels: B2 1–45, C1 46–70.

## The lesson

- `numeral:` 第 + the number in characters + 课: 第二课, 第十课, 第十一课, 第二十课, 第二十一课 ... 第七十课. No pinyin line for it.
- `title:` the plan's Chinese title, `title.it:` its Italian, no Chinese in it. Revisions: `kind: revision` on the line after `== N B2`, 复习, "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per line of the text, f or m, from the plan's Voices field: two speakers alternate line by line; "one voice" is the same letter throughout, also where the text quotes other people; a list in [ ] is copied as it stands.
- `dialogue:` one item per line of the plan, in its order, each with `pron:` and `it:`.
- `pron:` first copy the lines of "Pinyin by hand" under their sentences, as `  pron: ...`; then run `pinyin_zh.py FILE --write`: it adds all the others. For a sentence of an exercise that it cannot settle, change the sentence; if you cannot, look each word up with `check_zh.py --say`, write the line, and name it in your report. If you change a Chinese sentence afterwards, delete its old pron line and run the tool again. Read the pinyin it gives to every sentence of your own: it can glue two words together or take the wrong one of two readings.
- `notes.it:` six to eight notes, never more (see "Notes").
- `ex1:` five sentences, `ex2:` five with [blanks] (see "Exercises").
- `aside.it:` only where the block has an Aside field (lessons 1, 35, 49).
- No `sounds.it:`, no `culture.it:`, no `pron.it:`: this course has none. A cultural fact goes in the text's own note.
- Free text is never hard-wrapped: each note, each row of a table and the aside are one line each.

## The Italian

- Each `it:` line is first of all what an Italian would say or write there, in the register of the Chinese: an office notice sounds like an office notice ("si comunica che"), a boy like a boy, a verse like a verse. Where the Chinese image or construction teaches something, its literal sense follows in brackets, lower case: "Eccomi a mani vuote (con la mano vuota)". One pair of brackets a line at most, two or three in a lesson, for the lesson's own structure first.
- **Every word of the Chinese line has its share in the Italian**: 只是 (soltanto), 还 (perfino, ancora), 又 (di nuovo), 居然 (addirittura), 却 (invece), 就 of time, the kind of measure word. And nothing is added that the Chinese lacks. Read each Italian line once more against its own Chinese for who does what: 不让她听见 is "così non mi sente", 最后这个 is "quest'ultimo"; 直到昨天 + a fact is "così fino a ieri, quando ...".
- 你 = tu, 您 = Lei with a capital (Suo, La, Le), 你们 = voi. One form for each pair of speakers through the lesson, fixed phrases too (请坐 is "accomodati" or "si accomodi"). When a character passes from 您 to 你, the Italian passes in that very line and a note says why. When someone says 您 where an Italian would say tu (a child to a grandfather), the Italian keeps Lei only if the note explains it once; a dialogue between grandchild and grandfather may use tu, with that note.
- Chinese does not say gender or number: take them from the scene and from `voices:`, and keep them. 他 lui, 她 lei, 它 a thing or an animal. The pronoun agrees with the Italian noun of its line (饺子 = ravioli: "mangiarli"). 姐姐, 爸爸 belong to who speaks: "mia sorella".
- Tenses: a tale in passato remoto and imperfetto, a story of yesterday in passato prossimo, one choice through the text. 差点儿 + verb is "per poco non" + imperfetto; 即使, 就算, 哪怕 for what is not real take "anche se" + congiuntivo.
- 阿姨 to a stranger is "signora", 叔叔 "signore", 师傅 "scusi" or nothing, 老板 "titolare" or "capo" by the scene; the literal word goes in a note. One thing keeps one Italian name in the whole course: 火锅 = fonduta cinese, 面条 = spaghetti, 饺子 = ravioli; 三斤 is "un chilo e mezzo".
- A saying is translated with an Italian saying when there is one of the same sense; its own words go in the note. When a line plays on a word, the Italian keeps the play, or shows the word in pinyin in quotation marks.
- In `it:` lines there is no «» and no Chinese character; quoted speech takes "...". Real quotation marks are straight, so are apostrophes.

## Notes

- Six to eight, in the order of the lines. Each starts with the words it explains, **quoted from the line exactly as they stand there**, with their pinyin, then the line's number: «打起瞌睡来 dǎ qǐ kēshuì lái» (frase 9), .... A few words, not the whole line.
- Each says one or two things, in 40 to 90 words. More is two notes, or has something to cut. Two points on the same line are one note.
- **The step the block calls "explained" is explained whole**: what it means, where it stands in the sentence, how it is denied, its everyday or written sister, what an Italian would say wrongly, one example from the text. Not "lo vedremo", not left for the revision. What is "recalled" gets one sentence with its lesson.
- Then the words: a family built on the same character, the other senses of a known word, an idiom with its real sense first and its image after, the register (parlato, scritto, d'ufficio, classico), false friends. New nouns that a note names have their measure word after them in round brackets with pinyin: «驾照 jiàzhào» (本 běn), «任务 rènwu» (个 ge); when the plan gives none, write none.
- One note at most on characters, from the plan's Characters field: which part stands where, what it says. A part is claimed only if it is really there in the simplified form (忘 has 心 below, not 忄; 炼 has 火, not 钅). A memory aid begins with "Per ricordarlo:". No etymology of your own. A traditional form only where the plan shows one, in a line that contains the word "tradizionale".
- Culture and facts: only what the block has. "To check with a source" is the coordinator's: write it as the block has it, add nothing, name it in the report. Tales and sayings are told as such ("si racconta che"). No statistics, legends, quotations or anecdotes of your own.
- **The last line is not given away**: no title, translation or note above it says what it reveals. Its note, if any, comes last (in a word lesson, last before the list).
- Word lessons (1, 9, 16, 23, 30, 37, 45, 52, 59, 66) and lesson 41: the eighth note is the list of the expressions of the text, one a line, with "(frase N, nota M)", as in the model.
- Every claim is true for the very form quoted: when unsure, cut it. No "sempre", "mai", "non si dice" where people also say it otherwise, or where the form exists with another sense. A reason is given only if it is the real one. "Il contrario di" only of a real opposite. A count is a true count.
- References: "(Fondamenti, lezione N)" for the first course, "(lezione N)" for this one, "(frase N)" and "(nota N)" inside the lesson. N is the lesson where that very form, in that sense, first stands in a text: `first_seen.py` finds it. Never write a number from memory.
- No label of the plan ("explained", "Notes", "false friend"), no word on the making of the course, no praise, no closing line.

## Exercises

- `ex1` five sentences to translate, `ex2` five with [blanks]: new sentences that practise **this lesson's structure and words**: at least three of each five. No line of the text, not even with one word changed; no example of a note.
- Real length: 10–20 characters in weeks 1–3, 12–24 after, with one or two clauses. Count them.
- Each is something a Chinese would say or write today, with a point: read it aloud. Not a new word forced into an old frame, not a sentence nobody asks.
- Words met only: `plan_zh.py` reports a word that no text had. A word made of two known characters may still be unknown to the learner: check it (`first_seen.py`).
- **One right answer for each blank, settled by the Italian.** The brackets stand round whole words, never half a word. Beware of the pairs that both fit: 能 and 可以, 也许 and 可能, 但是 and 可是, 不管 and 无论, 即使 and 就算 and 哪怕, 由于 and 因为, 不少 and 很多, 由 and 用, 更 and 还, 也 and 都, 正在 and 在, 完 and 好, 次 and 遍, 恐怕 and 也许, 仅 and 只, 以便 and 为了. If two are right, blank another word or make the Italian decide.
- The Italian of an exercise is a plain translation, no riddle and no hint; it says what the blank says and nothing the Chinese lacks.
- Numbers in characters. No names of persons, but for those of the text.

## Revisions (7, 14 ... 70)

- The dialogue of the plan with `refs:` on every line: the earlier lessons of this course (never this one or a later one) whose words or forms it uses. No exercises.
- `notes.it:` opens with one or two lines on what this week taught, in words of their own (never the opening of an earlier revision), then a line with the new words of the dialogue with pinyin and Italian (the plan's Notes field). Then the numbered sections of the plan, in its order, all of them, with every item they name.
- A table: a row of headings first, no `|---|` row, no «», every cell filled, the pinyin beside every Chinese example, the lesson in the last cell: `7` for this course, `Fondamenti 95` for the first one.
- **An example is copied from the text of the lesson cited, in that very form**, a whole line or a piece of one, never two pieces joined, never from its exercises, never made up. A form that no text holds goes in a line "Completamento: ..." under the table with its pinyin and its meaning, after a grep that shows there is none.
- A table holds only what its title says, and each row belongs to its row's class: 给 before the verb where the section is about 给 before the verb.
- Where the plan asks for a sentence taken apart: the Chinese, then line by line the verb, who does it, what stands before 的, with the Italian.
- It ends with its last table: no closing line. Only lesson 70 names the third course, "Padronanza".

## Conventions

- Chinese stands in «» with its pinyin inside, after a space: «学生 xuésheng», «你吃什么？ Nǐ chī shénme?»: a word or phrase with a small letter and no full stop, a whole sentence with its capital and its final mark. Italian words and glosses are in "..." or plain, never in «». The second time in the same note the pinyin may stay out if the first is near.
- 不 and 一 with the tone they are said with (bú shì, yí ge, yì bēi), two third tones as they are (nǐ hǎo), the neutral tone without a mark, 儿 as r (yìdiǎnr). 里 after a noun is li, 上 is shang; 个 is ge; 过 after a verb is guo. V + 得 / 不 + result is one word: chībuwán, kàndejiàn, tīngdechūlai; but kàn bu qīngchu. A verb said twice has its second syllable neutral: kànkan. A measure word stands apart: yí zhèn dàyǔ. One word keeps one pinyin through the whole course: grep the earlier lessons.
- A wrong form is shown only right after "non" or "mai": non «他是很高 tā shì hěn gāo». Anywhere else the checker and the learner take it for a mistake.
- One Italian term for each thing: carattere (never ideogramma or segno), parola di misura (never classificatore), particella, tono, sillaba, verbo, aggettivo, soggetto, oggetto, risultato and direzione after a verb. A structure is named by its characters: «把 bǎ», «是……的 shì…… de». Chinese words and particles are masculine: il «了», un «的».
- The first course is "Fondamenti", never "Foundation"; this one is "questo corso"; the third is "Padronanza".
- Chinese punctuation is full-width (，。？！：；、“”《》……——), the pinyin's is ours, with no space before it. No English word where Italian has one.

## Chinese to keep exact

No tool is sure of these: read every Chinese sentence you wrote yourself (exercises, examples in notes) once for each point.

1. **Order.** Subject, time, place or person or means, verb, object: 我明天跟朋友在家吃饭. After the verb stand only the object, how long, how many times, the result. The tail behind (热死了都) belongs to lesson 58 alone.
2. **是** only between two nouns, or with 的: 他很高, mai 他是很高.
3. **了** is no past tense. After the verb: one fact done; at the end: something is new. None with 没, with habits, with 是, 在, 有, 想, 喜欢, 知道, with an adjective in the past (昨天很冷).
4. **没** for what did not happen, and with 有; **不** for the rest.
5. A **measure word** between a number or 这, 那, 哪, 每, 几 and the noun; only in notices and lists the number may follow the noun (饼干六盒). **两** before it, **二** in counting, in 十二, 二十, 第二.
6. **的** before a noun, **得** after a verb, **地** before a verb. **在** and **再**, **他** and **她** and **它**, **做** and **作**: the ear does not hear the difference.
7. **把** wants a known thing before the verb and something after it (a result, a place, a person, 了): 把门关上. The negation and 请 stand before 把. **被** wants something after the verb too: 被他吃光了.
8. **比** with a bare adjective, no 很: 比我高, 比我高多了.
9. **也, 都, 就, 才, 还, 却, 则, 偏偏, 明明** after the subject and before the verb; 毕竟, 反正, 恐怕, 幸亏 may stand first.
10. What describes stands before what is described, whole sentences too, with 的: 我昨天买的书.
11. **见面, 结婚, 帮忙, 聊天, 睡觉, 生气, 吵架, 道歉** take no object: 跟他见面, 帮他的忙, 向他道歉; number and time go in the middle: 吵了一架.
12. The two halves of a sentence keep their pair: 尽管 / 固然 …… 可是; 除非 …… 否则 / 才; 哪怕 / 即使 …… 也; 只要 …… 就; 只有 …… 才; 既 …… 又; 不但 …… 而且; 之所以 …… 是因为. 以便 and 以免 open the second half.
13. **Register does not mix**: 予以, 加以, 即可, 凡, 须, 之, 其, 则, 故 live on the page, 呗, 嘛, 啦, 来着, 着呢 in the mouth. A written verb of two syllables takes a noun or verb of two: 进行调查, mai 进行查; 加以检查, mai 加以查.
14. 会 (have learnt, will), 能 (be able), 可以 (be allowed); 想 (would like, think of), 要 (want, will), 觉得 (find, think); 知道, 认识 (conoscere), 会; 带, 拿, 送, 穿, 戴; 问, 请, 要.
15. **The verb and noun that go together**: 提高水平, 解决问题, 改变主意, 养成习惯, 打破纪录, 发表文章. When unsure that people join two words, take a plainer pair.
16. Natural first: the subject left out when it is clear, no 我 in every clause, no 的 where Chinese drops it (我妈妈, 中国菜), the little words where people put them, nothing translated word for word from Italian.

## Content

- Everyday modern life, gently humorous, mainland China first. No politics, war, religion as a topic, no jokes about nations; Taiwan and the mainland are two usages of one language, never "un paese". Everything original. Never open the reference course books (they are kept outside the repository), a PDF, an audio file; work/zh/old-drafts/, work/zh/lessons/ and work/zh/syllabus.md are early drafts: never copy from them.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- The app's voice cannot say xiong, qiong, jiong: none of those characters in an exercise (兄, 熊, 穷 ...).

## Commands you may run

Besides reading files and grep, only these:

- `python3 -I work/tools/pinyin_zh.py work/zh/it/perfectionnement/NNN.txt --write` (adds the missing pinyin, prints what it cannot settle)
- `python3 -I work/tools/pinyin_zh.py --say "我昨天买的书"` (the pinyin of a phrase, to quote in a note: read it, the tool can be wrong)
- `python3 -I work/tools/quote_zh.py work/zh/it/perfectionnement/NNN.txt --write` (adds the pinyin that a «...», a measure word in brackets or a table cell lacks)
- `python3 -I work/tools/plan_zh.py work/zh/it/perfectionnement.md work/zh/it/perfectionnement/NNN.txt` (dialogue, title, voices, pinyin by hand as in the plan; in the exercises a form used too early or a word not met; it must print nothing)
- `python3 -I work/tools/check_zh.py work/zh/it/perfectionnement/NNN.txt` (what is certainly wrong; it must print nothing)
- `python3 -I work/tools/check_zh.py --unknown work/zh/it/perfectionnement/NNN.txt` (what is doubtful: read each line, correct or keep)
- `python3 -I work/tools/check_zh.py --say 银行 书` (a word's readings, measure words, level, meaning)
- `python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'` and the same with `work/zh/it/perfectionnement`
- `python3 -I work/tools/table_zh.py work/zh/it/perfectionnement N N` (a revision: every example stands in the lesson cited; only components of characters may remain)
- `python3 -I work/tools/extra_checks.py work/zh/it/perfectionnement/NNN.txt`
- `python3 -I work/tools/lengthen_check.py work/zh/it/perfectionnement work/zh/it/perfectionnement N N`
- `target/release/marea --check work/zh/it/perfectionnement/NNN.txt`

No git, no cargo, nothing outside your own lesson files. Characters are searched with `LC_ALL=C.UTF-8 grep`.

## Review checklist, for each lesson before you finish

1. The block ticked off item by item: dialogue, title and voices as they stand (plan_zh.py prints nothing); every "explained" clause of Grammar; the Notes and Characters subjects you chose, in line order; Culture only as the block has it; Aside where there is one. In every course before this one, half of the faults were items of the block left out.
2. **Every Chinese sentence you wrote yourself, one by one**: would a Chinese say it, in this place, today? where do time and place stand? is there a 是, a 了, a 的, a 很 too many? is there a measure word? do verb and object go together?
3. The Italian, line by line against the Chinese: every word rendered, who does what, tu / Lei, gender, number, tense; no English.
4. Notes: six to eight, each starting from its «phrase» as it stands in the line named, under 90 words, every claim true, every reference opened, every «...» with its pinyin; the last line not given away.
5. ex1 five, ex2 five; the lesson's structure in most; the length counted; one answer for each blank.
6. A revision: every section and row of the plan, every cell filled, every example found in the lesson cited (table_zh.py).
7. `pinyin_zh.py --write` run last on the final text and its pinyin read; check_zh.py prints nothing, its `--unknown` list read; then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the checker output, the pinyin lines you wrote by hand in the exercises, the facts marked "to check with a source", any line of the plan that seems wrong or unnatural to you.

## Rules added after week 1

- Say a particle, result or 差点儿 the way the plan's Grammar says it, then check the direction: with a wanted thing 差点儿没 + verb means it did happen, barely or "quasi non" (lesson 6, 认出); "il 一 cade" means it is left out, not that it stands before the measure word (lesson 5, 是件好事).
- In an example of a structure the complement is what you say it is: «在两千五百多年以前建的» shows a time, not a place (lesson 4).
- An exercise is a sentence with a reason to be said: not two opposites forced into the frame (lesson 2, 既不难也不简单), not a cause that happens in the wrong place (lesson 5, 从楼梯上摔断了腿: 从楼梯上摔下来).
- A blank with 到期 also takes 过期, and with 有时 printed again in the other half it gives itself away: blank the word only one can fill (lesson 6).
- Notes follow the order of the lines, and a note on the last line comes last (lessons 2, 4, 5: a note on frase 13 stood first).
- Italian "per poco non" says that a thing did not happen (per poco non cadevo). For 差点儿没 + something wanted write "quasi non": «差点儿没认出自己来» is "quasi non mi riconoscevo", never "per poco non mi riconoscevo" (lesson 6).
- 呗 is not always "e basta": «猜就猜呗» is "e va bene, giochiamo", «马呗» "il cavallo, no?" (lessons 3, 7). The people of a town are "gli abitanti di ...", no invented name (lesson 4: "suzhouesi").
- In a table the pinyin of a piece of a sentence begins with a small letter (lesson 7). A verb with 上 as its result is one word: «穿上 chuānshàng», «戴上 dàishàng» («关上 guānshang» as the dictionaries); 好 + verb of the senses too: «好喝 hǎohē».

## Rules added after week 2

- An exercise is never a text line with a word changed, and two exercises of one lesson never share a frame (lesson 8, 这个垃圾要在晚上八点以前扔; lesson 11, 作为普通的使用者; lesson 10, two 明白过来 after 半天).
- Verb and subject or object must be ones people join: 吃香 is said of people, trades and goods, not of a restaurant's dishes in a vague "这种" (lesson 9); 相信 takes a claim, not a cheap thing (lesson 13, 相信这么便宜的东西).
- Do not explain a form by a sense it has not: 一路 is not "di corsa", 吃不消 is the negative of 吃得消, the thing between 过 and 来 is an object, not a complement (lessons 9, 10).
- Never "non si dice" of a form people do say: 也别 is everyday Chinese (lesson 12).
- A story keeps one past in Italian from the first line to the last, passato remoto or passato prossimo, narrator's sentences included (lessons 10, 11).
- 奶奶, 阿姨, 大爷 said to a stranger are "signora", "signore" with Lei, never "nonna" (lesson 14); 老板 to a seller is "scusi" (lesson 13, "titolare"). 老吴 is one name through the lesson: "il vecchio Wu", not also "Lao Wu" (lesson 9).
- No sentence on how the lesson is made ("una riga ciascuno", "non stanno in nessuna battuta"): a section is headed by its forms (lesson 14). A note says nothing twice only to be longer (lesson 11: "è il frigo che manda il messaggio").
- At least three blanks of ex2 are the lesson's own step: a [没] of the first course is not (lesson 8).

## Rules added after week 3

- A blank of ex2 is the lesson's own form and only it fits: not 而是 where 是 also works, not 一向 where 一直 does, never a word printed again in the same sentence (lessons 15, 20, 钓 …… 钓到); a lesson on prepositions blanks its prepositions (lesson 18 had 香 and 人口 and none of 靠着, 朝着).
- An exercise needs a situation that holds together: not words forced into the frame (lesson 19, 早点儿回家，以便先做晚饭; 以免下雨的时候屋里湿了; lesson 17, 担心万一).
- Say what a word does in this sentence, not in general: 据 stands before the source (lesson 15), 都 in 脸都红了 is "perfino", not "tutto" (lesson 16), 连牛都拉得起来 is what the rope can lift, not the rope (lesson 17).
- 您 in the text is "Lei" with a capital in every Italian line, pronouns too (La tiriamo, non Le ho): lesson 17.
- Every "explained" clause and every chosen subject of the block reaches a note; merge two points on neighbouring lines to make room (lessons 17, 19, 20: 到底, 为此, 可是).
- The learner never reads how the course was checked: no "nessuna riga dei due corsi lo contiene", no "ricerca su foundation" (lesson 21). A "Completamento" gives the form, its use, one example with its Italian, and stops.
- The pinyin of a quote keeps the joins of the line it comes from: duànle, diàole, kèqile inside a sentence, never "duàn le" (lessons 16, 17, 21).
- An essay that speaks to the reader with 你 stays with tu: a 您 inside it is somebody's voice and stands in quotation marks (lesson 18, the navigator).

## Rules added after week 4

- Read the Italian of an exercise against its Chinese word by word before keeping it: it must say the same thing and be something that happens (lesson 26, 音量太小 rendered "parla troppo forte"; lesson 25, «直到现在» glued in pinyin and «一本一本地» as "běndì"; lesson 24, goods that 延期).
- A blank of ex2 is the step of this lesson and no printed word gives it away: not 加班 before 加, and never a word used in its mainland sense in a lesson on another usage (lesson 22, [加班]加到; lesson 27, 不会啊 as "I can't").
- Every item of the block's "explained" list reaches a note or a table, also those the text lacks (lessons 22, 24, 25: 高铁, 空调, 可, 令人, 然后).
- A claim on characters is checked on the simplified form and on the two words compared: 线 has 纟, not 糸; 秤 and 称 are two characters (lessons 22, 25).
- The learner never reads how a fact was checked: no "Controllato il ...", no "compare solo nella nota" (lessons 27, 28).
- Who says Lei goes on with Lei when he is surprised too: 让我看看 to a teacher is "Mi faccia vedere", not "Fammi" (lesson 28).
- Read the Italian phrase for what an Italian hears: "pensaci tu" is "take care of it", not 你自己想想; "ieri sera" is not when one slept, that is "stanotte" (lessons 22, 27).
- 小何, 小宝 keep "Xiao" in Italian (Xiao He), never the surname alone: "He" (lesson 24). 贵公司 is two words, guì gōngsī.

## Rules added after week 5

- Say every exercise aloud before keeping it: 把 needs something after the verb, 决定 takes no 吧, 就有打折 is not said (lessons 31, 33: 他把这首诗倒着背, 我决定从头学起吧).
- In a blank no sister form of the course also fits: not 而是 where 是 works, not 不见得 where 未必 works; and three of the five are this lesson's grammar, not names of places or met words (lessons 29, 31, 32).
- A part of a character is where the simplified form has it, and a claim about who is subject is checked on the line: 瓦 is under 瓷, 今天 is not the subject of 我不是少了一个女儿 (lessons 29, 32).
- A column or item the block's Sections name is in the table: "place in the sentence", 三来, «那顶谁也不敢再提的帽子» (lessons 34, 35).
- One Italian name for one thing through title, lines and notes (帽子 "cappello", not also "berretto"), and 字 is "carattere", never "lettera" (lessons 32, 34).
- After the Italian of a joke, ask who it is about: 多了一个跟我一起洗碗的人 is the son-in-law, "una persona in più", never "ne ho guadagnata una", a daughter (lesson 29).
- 不错 búcuò is "not bad"; "without a mistake" is 一个字也没错 (lesson 33).
- A noun that comes back as 那本书 is one book from its first line: "un libro", not "i libri" (lesson 33); dates in a note go in order of time.

## Rules added after week 6

- Read each Italian line for what the Chinese means, not word by word: 你问她，是什么意思 is "tu che chiedi di lei, che cosa vuol dire?", not "chiedilo a lei"; 下个星期一定还 is "la settimana prossima, di sicuro", not "lunedì"; a narrator of voice f is "una principiante" (lessons 37, 38, 41).
- An exercise is used once: not the same sentence in ex1 and in ex2, not two with one frame, not a text line with its object changed (lesson 38, 这算什么 and 她那是随便说说 twice; lessons 36, 37, 经研究 and 这双旧鞋穿了十年).
- A note claims only what the block or the line shows: no rule of use of your own, and a point the block states is not turned into its opposite (lesson 38, "il detto viene sempre prima di una domanda"; lesson 37, «二手» is "the ordinal", not "non è un numero d'ordine").
- Count the block's items against the notes before finishing: every saying, the name of its kind and every "explained" structure (lesson 38, «千里送鹅毛» and «歇后语» were in no note; lesson 39, «既……也……»).
- «» hold Chinese only; an Italian gloss stands in "..." (lessons 36–41: «non darle retta»). A Chinese word in the opening lines or in a heading of a revision has its «» and its pinyin (lesson 42: (之, 其, 所)).
- 王姐 is "signora Wang", explained once in a note; no "Wang jie" in an Italian line (lesson 41). Check in `voices:` who says the line before naming the speaker in a note (lesson 41: 别的意思 is the young man's).
- The Italian of a comic notice is the Italian of a real one: "Esaminato il caso, l'azienda decide", not "Dopo esame" (lessons 36, 42).

## Rules added after week 7

- Read an exercise for its sense, not its frame: the blank's sentence must mean what the Italian says (lesson 43, 别把这点儿困难放在眼里 for "non sottovalutare" says the opposite; 这道题越来越难了 of one exercise).
- Before keeping a blank, try the everyday sister of the written word and the other words of time: if it fits, blank something else (lesson 46, 随后/然后, 即可/就可以, 各有各的 with 各 printed; lesson 48, 哪怕/即使).
- The Italian of a line about "those who like it" adds no noun the Chinese lacks, and 来了客人 before 说着说着…一说就是半天 is a habit, not one visit (lesson 44).
- Every "refs:" of a revision is grepped in that lesson's text, never guessed (lesson 49: 21 for 越……越 and 办公室).
- Every chosen subject of the block's Notes reaches a note (lessons 43, 46, 47: 这就对了, 多大年纪, 从早喝到晚, 上班); a field "five lines" of an aside is its length, not an instruction to print.
- An exercise in the past of the story stays in the past in Italian: 正要出门，忽然响了起来 is "Stava per uscire, quando ... ha squillato" (lesson 44).
- An Italian sentence has one subject: not "Con un paziente come Lei, se non gli si scrive ..., non si dà pace" (lesson 45), not "Chiacchierando, fuori è calato il buio" (lesson 44).
- 故 never stands before 意大利人: the eye reads 故意 (lesson 46, now 故多数意大利人).

## Rules added after week 8

- Before keeping a blank, try 都, 一顿 / 一通, 一丝 / 一线, 满脸 / 一脸, 但是: if one fits, the Italian cannot settle it and the sentence changes (lessons 50, 51, 55: [一律]八块钱, 骂了一[顿], [一丝]希望, [却]没有考上).
- Compute every number and tense of the Italian from its line: 六百八 is 680, not 608, and 车刚开 in a tale is "era appena partito" (lessons 51, 52).
- An exercise word must have stood in a text up to that very lesson: run plan_zh.py on the exercises, never borrow from a later lesson (lesson 50: 公共汽车 is first in lesson 53).
- Every item of the block's Grammar and every subject of its Notes and Characters is ticked against the notes (lessons 50–54: 凡……者, 只 «一», 变回, 从A讲到B, 还得, 老伴儿, 榴莲, 门, 就差, «发»).
- Notes go in line order, and each gloss is checked word by word: 于 is not "ieri", 啦 is not "esatto" (lessons 50, 52, 53).
- 不能 is two words, bù néng; 没过几天 is méi guò jǐ tiān, 过 is the verb there (lessons 50, 55, 56).
- 后果自负 in a comic rule is "a suo rischio e pericolo"; 想多了 is "farsi troppe idee", not "pensarci troppo" (lessons 50, 55).

## Rules added after week 9

- Read each question and tail of spoken Chinese for who is asked: 遛狗呢，您这是？ is "Lei porta fuori il cane?", not "porto fuori il cane, Lei dove va?" (lesson 58).
- An exercise needs a reason for both halves: not 这篇文章写得不错，可惜作者灰心了, not 听了三遍，白听了 with nothing missed, not 老板说了很多好话 (lesson 59).
- "Fondamenti, lezione N" means that sense too: 粉丝 in lesson 90 is vermicelli, 通过 in 94 is "per mezzo di", 至于 in lesson 8 is "quanto a", 把 is explained from 61 (lessons 58–61).
- A word of an exercise made of met characters can still be unmet (香味, 俩, 回国): run plan_zh.py before finishing (week 9).
- 唯独 leaves out one thing, not one person: "una cosa sola non sapeva fare", never "soltanto lui non sapeva" (lesson 57).
- 越来越 is yuè lái yuè, 每天 měi tiān, 一整天 yì zhěngtiān, everywhere (lessons 41, 57, 62).
- After "dovunque" and "tanto vale che" the Italian verb is a subjunctive with its subject: "dovunque tu vada", "che tu la dica" (lessons 60, 61).

## Rules added after week 10

- A connective needs the logic it states in an exercise: 何况 adds a further reason to a first one, 也就是说 draws what follows from a premise, 却 stands in the half that goes against expectation (lessons 64, 65, 67: 这家店的饺子好吃，何况它很便宜; 明天不去了，也就是说，周末你自己去).
- A blank fails when an everyday sister fits the Italian: 哪怕 (即使), 然而 (但是), 靠 (看), 恨不得 (巴不得) (lessons 65, 68, 69).
- A four-character saying keeps its usual grammar: 一五一十地 stands before the verb, not 讲得一五一十; 心里七上八下 takes 心里 (lesson 66).
- An «it:» line holds no Chinese character, also where the text speaks of a word: the word goes in pinyin in quotation marks; a string without punctuation is rendered, not left out (lessons 67, 68, 69).
- What a note says of a structure is checked on its line: in 是他让孩子这么说的, 是 puts 他 in relief, it does not move a long subject after the verb (lesson 67).
- In a line of classical verse say who does what before translating: 言师采药去 is "dice che il maestro è andato", not "il maestro dice" (lesson 67).
- 老师 in an Italian line follows `voices:`: an f voice is "professoressa" or "maestra" (lesson 70).
