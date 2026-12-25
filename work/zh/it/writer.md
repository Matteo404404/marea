# Chinese for Italian speakers, Foundation: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "How a Foundation lesson is built", "The revision lesson" and "Checks". Where it speaks of English, read Chinese; where it speaks of a figured pronunciation, read pinyin: Chinese has a `pron:` line (pinyin) under every sentence and never a `pron.it:`.
2. METHOD.md section 1, content/FORMAT.md (with its section "Chinese"), work/PATTERNS.md.
3. The plan: work/zh/it/foundation.md: its opening sections, the grammar path table, and your lessons' blocks.
4. The pronunciation key: content/zh/pronunciation.md. Your sounds points and notes say nothing that contradicts it.
5. Every lesson already written in work/zh/it/foundation/ (all of them in the first weeks; later at least the two weeks before yours): point back to their notes, match their voice and format. 001.txt and 002.txt are the models.

**The three things that come first**

- **The Chinese of the dialogue is in the plan. Copy it, character for character**, with its punctuation. You write the rest: the Italian, the notes, the sounds, the exercises, the culture. A line that seems wrong to you is copied all the same and named in your report.
- **No tone, no character and no measure word from memory, ever.** The pinyin comes from `pinyin_zh.py` or from the plan's "Pinyin by hand"; the reading, the measure word and the level of a word from `check_zh.py --say`.
- **Nothing before its lesson.** Exercises, examples in notes and tables use only words met in a dialogue up to this lesson and only structures the plan has brought.

Files: work/zh/it/foundation/NNN.txt, one lesson each, a new file you create, starting:

    course: zh
    stage: foundation
    bases: it

    == N A1
    numeral: 第三课
    title: ...
    title.it: ...

Levels: A1 1–25, A2 26–50, B1 51–75, B2 76–100.

## The lesson

- `numeral:` 第 + the number in characters + 课: 第三课, 第十课, 第十一课, 第二十课, 第二十一课 ... 第九十九课, 第一百课. No pinyin line for it.
- `title:` the plan's Chinese title, `title.it:` its Italian. Revision lessons: 复习, "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per dialogue line (f or m), from the plan's Voices field: who is named first opens, speakers alternate. A text with one voice repeats one letter. (The app has one Chinese voice, a woman's: write the real letters all the same.)
- `dialogue:` one item per line of the plan, in its order, each with `it:`, and `pron:` from the tool.
- `it:` a natural Italian translation, what an Italian would say there. Where Chinese builds the sentence differently, add the word-for-word sense in brackets, lower case, only where it teaches something: `Cosa mangi (tu mangi che cosa)?`, `Fuori piove (cade pioggia, ora)!`. Often in weeks 1–6, then only for the new structure of the lesson. Never two sets of brackets in a line.
- Address: 你 = tu, 您 = Lei (with a capital), 你们 = voi; one form per speaker through the lesson. Chinese does not say the gender of the speaker nor the number of the noun: take them from the scene and from `voices:` ("sono stanca" for an f), and keep them through the lesson. 他 is lui, 她 lei, 它 a thing or an animal.
- `pron:` never write it by hand but for the lines the plan lists under "Pinyin by hand": copy those first, as `  pron: ...` under their sentence. Then run `python3 -I work/tools/pinyin_zh.py work/zh/it/foundation/NNN.txt --write`: it adds the missing ones and prints the sentences it cannot settle. For a sentence of an exercise that it cannot settle, change the sentence; if you cannot, look each word up with `check_zh.py --say`, write the line, and name it in your report. If you change a Chinese sentence afterwards, delete its old pron line and run the tool again.
- `sounds.it:` one to three points on a sound or a tone of this lesson compared with Italian, from the plan's Sounds field, on words of the dialogue. In every lesson of weeks 1–4, in most of weeks 5–10, then when the plan has one. The tones first: an Italian loses them when the sentence is a question, an exclamation or a list.
- `notes.it:` four to eight notes, never more, on words of the dialogue, in the order of the lines. Each starts with the Chinese word or phrase with its pinyin in «» and a colon: «我很忙 wǒ hěn máng»: ... Explain the plan's grammar step fully and nothing beyond it, simply and truly, compared with Italian. Point back ("l'abbiamo visto nella lezione 3") and ahead ("lo vedremo più avanti").
- The plan's **Characters** point is one of the notes: it starts with the character, «好 hǎo»: ..., and stands where the word stands. Take apart one or two characters at most. What the plan calls a "memory aid" is given as such: "per ricordarlo", never as the history of the character. Add no etymology of your own.
- `ex1:` five sentences, new combinations of met words, each with `it:`; `ex2:` five sentences (four in lessons 1–2) with [blanks]. The brackets stand round whole words, the ones this lesson brings: `我[跟]妈妈去。`. The learner may type characters or pinyin. Numbers in characters, never in figures. One right answer for each blank, settled by the Italian: beware of pairs with the same Italian (他 and 她, 二 and 两, 不要 and 别, 能 and 可以, 也许 and 可能, 但是 and 可是, 的 left out). If two answers are right, blank another word.
- `culture.it:` a paragraph of 60 to 110 words on the plan's subject, `aside.it:` when the plan has one, as BRIEF.md says. A lesson whose block has no Culture has none.
- Revision lessons (7, 14 ... 98): BRIEF.md "The revision lesson", in Italian, with the plan's Sections and full tables, `kind: revision`, `refs:` on every dialogue line (the lessons its words and forms come from), no exercises. The new words of its dialogue are named with pinyin and Italian in the opening lines of the notes, from the plan's Notes field.

## Conventions

- Chinese stands in «» with its pinyin inside, after a space: «学生 xuésheng», «你吃什么？ Nǐ chī shénme?»: a word or phrase with a small letter and no full stop, a whole sentence with its capital and its final mark. Italian glosses and literal senses are in "..." or plain. A single character of a word: «见 jiàn». In a table no «»: `| 银行 | yínháng | banca |`. In `it:` lines there is no «» and no Chinese at all. Chinese speech inside a Chinese line takes “ and ”.
- The second time a word is quoted in the same note its pinyin may stay out if the first is near; in doubt, put it.
- A **new noun** has its measure word after it in round brackets, the first the plan gives (two when both are common): «书 shū» (本 běn), «狗 gǒu» (只 zhī). Before lesson 10 it is only shown. When the plan gives none, write none.
- 不 and 一 with the tone they are said with (bú shì, yí ge, yì bēi), two third tones as they are (nǐ hǎo), the neutral tone without a mark, 儿 as r (yìdiǎnr): this is what the tools write. When a note speaks of the tone change itself, say it in words.
- A wrong form is shown only right after "non" or "mai": non «他是很高 tā shì hěn gāo», mai «三书 sān shū». Anywhere else check_zh.py and the learner take it for a mistake.
- A traditional character only where the plan asks for one, in a line that contains the word "tradizionale".
- One Italian term for each thing in the whole course: carattere (never ideogramma or segno), tono, sillaba, pinyin, parola di misura (never classificatore), particella (了, 吗, 吧, 呢, 着, 过), verbo, aggettivo, risultato and direzione after a verb. A structure is named by its characters: «把 bǎ», «是……的 shì …… de».
- Italian prose stays Italian: no English words where Italian has one, no grammar of European languages forced on Chinese ("congiuntivo", "participio" only to say that Chinese has none).
- Free text is never hard-wrapped: each note, each sounds point, the culture paragraph and the aside are one line each, as in 001.txt.
- Apostrophes are straight ('), in Italian and in pinyin (nǚ'ér). Chinese punctuation is full-width (，。？！：；“”《》……), the pinyin's is ours.

## Chinese to keep exact

These are the faults an Italian makes, and a writer too. No tool is sure of them: read every Chinese sentence you wrote yourself (exercises, examples in notes, tables) once for each point.

1. **Order.** Subject, time, place or person or means, verb, object: 我明天跟朋友在家吃饭. Nothing of this kind after the verb: mai 我吃饭在家, mai 我去北京明天. After the verb stand only the object, how long, how many times, the result.
2. **是** only between two nouns, or with 的: 他很高, mai 他是很高; 这是红的.
3. **了** is no past tense. After the verb: one fact done; at the end: something is new. None with 没, with habits, with 是, 在, 有, 想, 喜欢, 知道, with an adjective in the past (昨天很冷).
4. **没** for what did not happen, and with 有; **不** for the rest.
5. A **measure word** between a number or 这, 那, 哪, 每, 几 and the noun; **两** before it, **二** in counting, in 十二, 二十, 第二.
6. **的** before a noun, **得** after a verb, **地** before a verb.
7. **在** (be in, be doing) and **再** (again); **他**, **她**, **它**: the ear does not hear the difference.
8. **把** wants a known thing before the verb and something after it (a result, a place, a person, 了): 把门关上, mai 把门关.
9. **比** with a bare adjective, no 很.
10. **也, 都, 就, 才, 还** after the subject and before the verb.
11. What describes stands before what is described, whole sentences too, with 的: 我昨天买的书.
12. **见面, 结婚, 帮忙, 聊天, 睡觉, 生气** take no object: 跟他见面, 帮他的忙.
13. **还是** in a question, **或者** in a statement; **和** only between nouns.
14. 会 (have learnt, will), 能 (be able), 可以 (be allowed); 想 (would like, think of), 要 (want, will), 觉得 (find, think).
15. Natural first: short sentences, the subject left out when it is clear, the little words (吧, 呢, 啊) where people put them. Nothing translated word for word from Italian.

## What an Italian gets wrong (name it when it comes)

- He hears the tone as the melody of the sentence: a question lifts it, a full stop drops it.
- He looks for plural, gender, article, tense, "che", "di", "a", and for a word for sì and no.
- He says p, t, k without breath, and a Chinese hears b, d, g; he reads c, z, q, x, zh, r, e, h as Italian letters.
- One "essere" that splits (是, 在, 有, nothing), one "due" (二, 两), one "non" (不, 没), one "sapere" (知道, 会, 认识 for conoscere), one "potere" (能, 可以, 会), one "volere" (想, 要), one "ancora" (还, 再, 又), one "prendere", one "portare" (带, 拿, 送, 穿, 戴), one "chiedere" (问, 请, 要), one "di", one "o" (还是, 或者), one "ma" (可是, 不过, 而是).
- He puts time and place after the verb, the relative clause after the noun, the "se" clause last.
- What is easier than in Italian: say so, it is good news.

## Rules

- Everyday modern life, gently humorous: no politics, war, religion as a topic, or jokes about nations. Everything original. Never open the reference course books (they are kept outside the repository), a PDF, an audio file. work/zh/old-drafts/, work/zh/lessons/ and work/zh/syllabus.md are early drafts: never copy from them. Only well-established facts; a fact the plan marks "to check with a source" is written only as far as you are sure, and named in the report; never invent legends, sayings, statistics or anecdotes.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- Every element of the plan's Grammar field that is "explained" is stated in full in a note, not put off to the revision; what is "seen" gets one sentence.
- A note explains only words that stand in the dialogue, and its claim is true for the very forms quoted; when unsure, cut the claim. No "always" where there are exceptions.
- Any count a note states is true; every "(lezione N)" points to the lesson where that very form first stands in a dialogue line: `python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'` finds it.
- `python3 -I work/tools/progression.py . zh/it foundation 1 N` lists the new characters of each lesson and the exercise characters not met yet: there must be none. A met character may still make a word that nobody has met (学 and 生 do not give 学生): check the word too.
- ex2 Italian is a plain translation, never a riddle or a hint. An exercise never contradicts the dialogue and repeats none of its lines.
- Names belong to one lesson; exercises use no names but those of their own dialogue.
- ex1 and ex2 grow with the lessons: 3–8 characters a sentence in week 1, 8–15 in week 7, 12–22 from week 11.

## Faults that came back in every course before this one

- **Tick off the block** element by element before finishing: grammar, every listed word that a note should explain, sounds, characters, culture, aside.
- **The last line is not given away**: no title, translation, note or sounds point above it says what it reveals. The note on the last line comes last.
- A translation is what an Italian would say there ("Come mai così tardi?", not "Tu come solo ora vieni?"); courtesy goes where an Italian puts it; the Italian agrees with the Italian noun; a saying is translated with an Italian saying, its literal words go in the note. When the scene plays on a word (土豆 in Taipei), the Italian shows it.
- An exercise's Italian must force the blank: "Sono occupato" does not ask for 很, "Sono molto occupato" does.
- Notes follow the order of the lines; no more than eight: join two points on the same line in one note. No words about the course's own making ("una riga per chiudere la settimana"), no label of the plan ("Seen", "Sounds").
- A note gives a reason only if it is the real one. No comparison with an Italian word before checking the Italian side; no comparison with an Italian sound that is not really the same.
- A note quotes the line as it stands in the dialogue, every word and mark of it.
- Revision: the dialogue of the plan, `refs:` on every line; every section the plan lists, every item it names, every row of a table filled; examples are lines or words of the lessons cited, in that very form, with the lesson number in brackets; a form no dialogue holds goes in a "Completamento" line, after a grep that shows that there is none. The number in brackets is always a lesson, never a line. Headings and examples name the right class.
- A table holds only what its title says.
- No filler, no line of praise for the learner's Chinese.

## Commands you may run

Besides reading files and grep, only these:

- `python3 -I work/tools/pinyin_zh.py work/zh/it/foundation/NNN.txt --write` (adds the missing pinyin, prints what it cannot settle)
- `python3 -I work/tools/pinyin_zh.py --say "我昨天买的书"` (prints the pinyin of a phrase, to quote in a note: read it, the tool can be wrong)
- `python3 -I work/tools/plan_zh.py work/zh/it/foundation.md work/zh/it/foundation/NNN.txt` (dialogue, title, voices, pinyin by hand as in the plan; forms used too early in the exercises; it must print nothing)
- `python3 -I work/tools/check_zh.py work/zh/it/foundation/NNN.txt` (what is certainly wrong: readings, tones, spelling, characters, a measure word; it must print nothing)
- `python3 -I work/tools/check_zh.py --unknown work/zh/it/foundation/NNN.txt` (what is doubtful, and the shapes of an Italian's Chinese: read each line, correct or keep)
- `python3 -I work/tools/check_zh.py --say 银行 书` (a word's readings, measure words, level, meaning)
- `python3 -I work/tools/progression.py . zh/it foundation 1 N`
- `python3 -I work/tools/first_seen.py work/zh/it/foundation '什么'`
- `python3 -I work/tools/lengthen_check.py work/zh/it/foundation work/zh/it/foundation N N`
- `target/release/marea --check work/zh/it/foundation/NNN.txt`

No git, no cargo, nothing outside your own lesson files. Characters are searched with `LC_ALL=C.UTF-8 grep`.

## Review checklist, for each lesson before you finish

1. The plan's block: dialogue, title and voices as they stand (plan_zh.py prints nothing), grammar step, sounds, characters, culture, aside.
2. **Every Chinese sentence you wrote yourself, one by one: would a Chinese say it? where do time and place stand? is there a 是, a 了, a 很 too many? is there a measure word?** ("Chinese to keep exact").
3. Italian natural, no English; 你 tu, 您 Lei; gender and number the same through the lesson; Chinese in «» with its pinyin everywhere in free text, none in `it:` lines.
4. Notes in dialogue order, four to eight, each starting from its «phrase»; every claim true and within the plan's path; new nouns with their measure word; every "(lezione N)" right; the last line not given away.
5. ex1 five items, ex2 five (four in lessons 1–2), one answer per blank, no unmet character or word (progression.py), no structure the plan brings later.
6. pinyin_zh.py --write run last on the final text, check_zh.py prints nothing, its --unknown list read, then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the checker output, the pinyin lines you wrote by hand in the exercises, any fact you were not sure of, any line of the plan that seems wrong or unnatural to you.

## Rules added after week 1

- ex1 and ex2 never repeat a whole line of the dialogue, not even with a blank in it: change the subject, the object or the kind of sentence.
- Before closing a lesson, tick the block's Grammar and Characters fields element by element: what is "explained" is said now (a negation, the three "essere", 他们), never "lo vedremo più avanti", and the plan's character note is there, with every new noun's measure word.
- A revision table that teaches pronunciation says how the letter is said, not only where it occurs; each example is one line or word of the lesson cited, never two lines joined.
- A culture paragraph says something the reader did not know and that is certain (how relatives are named, what is on the table), never a general remark on family or respect.
- A glossed word has the Italian an Italian says (好吃 = buono, saporito), then the literal sense; "scusa" for 你, "scusi" for 您, in notes and exercises too.

## Rules added after week 2

- One form per speaker reaches fixed phrases too: between two who say 你, «请坐» is "siediti, prego" or "accomodati", never "si accomodi".
- Read each ex Chinese as something said aloud: not 咖啡太热 for a drink to refuse, not 这儿有一个人吗 for "is anyone here?", not a bare 请吃. An exercise that differs from a dialogue line only by 他/她 or one name is a repeat.
- A note says nothing about a word's history, sound or "Pisa"-like likeness that you cannot state as fact; a culture paragraph has no "the most common", "nobody minds", "more than".
- Tables have no `|---|` row (see 007). The Grammar field's extra points (languages with 文/语, «呢» for "where is") are in a note too.
- Week 2 onwards keeps a few word-for-word brackets, one per new structure, not none.
- Every Chinese example in a revision table has its pinyin beside it. Each revision opens with words of its own on what that week taught, never the opening of an earlier revision.
- Sounds are described with the words of the key: -ng is the n of "banco" with the tongue back, a third tone goes low (it does not "fall", which is the fourth), 二 èr has the vowel of the English "the".
- A thing keeps one Italian name in the whole course: 火锅 = fonduta cinese, 面条 = spaghetti, 饺子 = ravioli, 老板 = titolare.

## Rules added after week 3

- A character note states the plan's explanation as it is (which part is above, which below; 您 is 你 with 心 under it); a traditional form stands in the line with the word "tradizionale".
- Tick the "explained" Grammar of the block clause by clause (minutes with 分, no 了 with 是, 在, 有 and adjectives in the past), and the plan's Notes pairs (老王, 楼上, 女儿).
- "Lo abbiamo visto nella lezione N" only for a form that first_seen.py finds there; never "mai", "senza" or "vuole" as an absolute when people also say it otherwise.
- The Italian of Lei has a capital everywhere (Lei, Suo); nothing above the last line's note says what the twist reveals (that 豆豆 is the dog).
- A note starts from the few words it explains, not from the whole line with its translation, and says one or two things: a note of more than about 90 words is two notes, or has something to cut.
- Every «...» of characters has its pinyin, the measure words in brackets too: «电影 diànyǐng» (部 bù).
- No comparison between two different 了: 太小了 is "troppo", not a change.
- A form is named by what it does ("si usa con", "si dice a"), in Italian that an Italian would write; Italian words stand in "...", never in «».

## Rules added after week 4

- Tick the block's Notes, Words and Characters too: every listed pair or word (再见, 小路, 周, 找), every component (钅, 间, 辶), every "explained" item in full (all five 边 words, the other measure words, the 了 against 过 contrast), and the measure word of each new noun.
- A culture paragraph never mentions the scene or its characters: it gives the twist away or invents.
- ex2 blanks the new word or structure of the lesson (极了, 的 of 是……的, 得, 过), not an old 很 or 不.
- Read each ex Chinese aloud: not 请你坐 (请坐), not a sentence nobody asks (我们认识路吗).
- A sounds point compares only what is the same: the i of 医 is the i of 你; 吧 does not "mean allora".
- 个 is «个 ge» everywhere, in the brackets too; 过 after a verb is «过 guo», «过 guò» only when it is a verb (attraversare).
- A revision ends with its last table: no closing line that sums up the week ("Questa settimana hai imparato a ...").
- Before writing "non si dice", ask whether the form exists with another meaning (很好唱 = facile da cantare): then say so.

## Rules added after week 5

- Before closing, tick the block's Grammar, Notes, Sounds and Characters items one by one: each was missed somewhere (the meals and the moments of the day, «听说», the adjective after «一样», the two readings of 行 and 乐, the other words for "nonna").
- A character note starts with the character and states the plan's explanation; «耳», 氵 and the like are claimed only where the form quoted really has them (traditional forms in a line with "tradizionale").
- ex2 blanks only a word the Italian forces: «非常» against «很», or «在» against «正在», leave two right answers.
- Keep a word-for-word bracket for each new structure of the lesson.
- A sound compared with Italian must really be in the Italian word: -iao is the end of "miao", not of "ciao".
- A culture subject used once is not used again (the New Year's ravioli are in 6, the parks in 8, the KTV in 27): look at the earlier lessons' culture before writing.
- "Come nella lezione N" only when the word has the same meaning there; when the meaning changes, say so ("nella lezione 15 era in che modo").
- An Italian word quoted ("che", "e", "a") stands in "...", never in «».

## Rules added after week 6

- Tick the block's Words for measure words too: every new noun that has one in the plan gets it in a note, with pinyin (嘴, 药, 问题, 超市, 锁, 电视 ...).
- A revision table has every row the plan lists (105, 250, 1000 ...): a form no dialogue holds goes in the "Completamento" line with its value; a row's class is true (穿红大衣的 is a whole phrase, not an adjective).
- ex1 and ex2 practise the lesson's new grammar (要是, 什么都), and each blank has one answer a Chinese would accept: 能 also fits where 可以 is blanked, 好 where 完 follows 吃.
- A culture paragraph is checked against every earlier one: hot water on trains (11), neighbours in lifts and WeChat at work (34) are used.
- A tone or a structure claim holds for the word as it is said there: 北口 is said béikǒu; 在我家喝茶呢 has 在 of place, not of "stare facendo".
- An example in a table belongs to the row's class: 我给你买的 is 是……的 without 是 ("te l'ho comprato io"), not a noun left out.
- The title's Italian uses the same form of address as the dialogue (你 = tu).
- No exercise with 我来 + verb, or with any use of a known word that no lesson has explained yet.

## Rules added after week 7

- ex1 and ex2 keep to 8–15 characters in week 7 (from week 11, 12–22): not 你弟弟在哪儿 or 服务员来了.
- The culture paragraph is on the plan's subject (queues, the courtyard neighbours, the soup, ordering for the table), not on another one the writer finds easier.
- Tick the plan's Grammar, Characters and Notes to the end: each negation, both word orders, the food family 饣 and the vessel 皿, the sum of the bill.
- Every measure word and component in brackets has its pinyin too: (个 ge), (位 wèi), (块 kuài); a note starts from a word of the dialogue (大哥, not 哥哥).
- 太……了 is one structure, "troppo": its 了 never "says that something has changed" (said wrongly in weeks 3 and 7).
- 三斤 is "un chilo e mezzo" in the Italian, never "tre mezzi chili"; the note says what a 斤 is.
- Quotation marks in an `it:` line are "...", never “...”.
- The pinyin of 得 / 不 + result is one word: chīdewán, chībuwán, tīngbujiàn, xiǎngbuqǐlai; but kàn bu qīngchu.

## Rules added after week 8

- A revision row or an exercise never gets a made-up "quotation": an example under a lesson number is copied from that lesson's file (grep it first).
- A culture paragraph takes the angle no earlier one has used, even when the plan's subject was touched before (heating in 29, station checks in 37).
- A character note checks every component claimed against the simplified form itself (炼 has 火, not 钅).
- "Il contrario di" is said only of a real opposite: 不比 negates 比, it is not its contrary; 早 before a verb and after it are different things.
- An exercise is a sentence someone would say, 8–16 characters in week 8, with each blank forced: not where 更 and 还 both fit.
- Table examples come from the dialogue of the lesson cited, not from its exercises: `python3 -I work/tools/table_zh.py work/zh/it/foundation N N` must list only components.
- A verb said twice has its second syllable neutral: bǐbi, kànkan, wènwen.

## Rules added after week 9

- The culture paragraph is on the plan's subject, never a neighbouring one (relatives' names for three generations, toilet paper for 11 November); if an earlier lesson used the subject, take another angle of the same subject.
- Before closing, tick the plan's Notes item by item (马上, 打八折, 算, 认真, 说一句话, «把门关上», the family words were all missing).
- A radical or grammar claim is checked on the form itself: 忘 has 心 below, not 忄; 的, 得, 地 sound alike but are written differently; 就 never stands before the subject in 一……就……; 又……又…… is not "again".
- 除了 means "oltre a" or "tranne" by what follows (也/还 or 都), not by the presence of 以外.
- A revision row shows its word in the position the section is about (给 and 对 before the verb, not as the main verb).
- 阿姨 said to a stranger is "signora" and 叔叔 "signore" in the Italian (the note explains the literal word); 师傅 is never "maestro" as a call: leave it out or use "scusi", with the literal word in brackets.
- Read each Italian line against its own Chinese once more for who does what: 不让她听见 is "così non mi sente", 最后这个 is "quest'ultimo", 最大的 is "la più grande", not "grandissima".
- An Italian pronoun agrees with the noun of its own line (饺子 = ravioli: "mangiarli"; 台阶 = gradini: "li ho contati").

## Rules added after week 10

- A table or note never says a form "stands in no dialogue" without a grep over every lesson, the revision's own dialogue included (下去 stands in 70), and never says "at the head of the sentence" of 突然 or 终于.
- The culture paragraph is still on the plan's subject (the shared telephone, the rented partner, checks and mothers' parcels, taxis, the class chat): week 10 replaced five of them with neighbouring ones.
- Tick the plan's Notes and Characters again: 当, 天天, 初一, 老头子, 大哥大, 占线, 打给, 怎么行, 光 before the verb and the 街, 推, 桶, 脑 group were missing.
- In the Italian of a scene, fix who says tu or Lei to whom once and keep it for every line (a customer and a waitress say Lei: "mi porta", not "portami").
- An exercise blank has no second answer a Chinese would take: 读 / 上 (大学), 光 / 完 (花), 也许 / 可能.
- 差点儿 + verb is "per poco non" + imperfect in Italian: "per poco non dimenticavo".
- Every word of the dialogue has its share in the Italian line: 只是 (soltanto), 突然 (all'improvviso), 还 (perfino) were lost; and 姐姐, 爸爸 belong to the person who speaks (mia sorella).
- Words in brackets of a Completamento have pinyin and meaning like any other quotation.

## Rules added after week 11

- ex1 and ex2 are 12–22 characters each, counted, and practise the lesson's new structure: most of week 11's were 5–10 and had to be rewritten.
- A character note and every "explained" sense of the block are all there (宀, 母, 地书; 起来 cominciare, 下去 continuare, 听得出来), and no note uses a word met only later (停下来 in 75).
- An Italian line of the dialogue never says "another word" for the word itself without sense, and keeps the pun ("patate" for 土豆); a grandson who says 您 in Chinese says Lei in every Italian line.
- Read the tool's pinyin of every new exercise: it glued 的话 into dehuà and 坐电梯 into one word, and gave 背着 "bèi" for bēi (carry on the back).
- A quoted line in a note is copied from the dialogue (也不用吃饭, not 也不用睡觉), and "come nella lezione N" only for the same sense (行吗 is not 你真行).
- When a line is about a word (chuzuche / jichengche), the Italian shows the word itself, in pinyin without tones and in quotation marks.
- Nothing in a lesson takes a side on politics: mainland China and Taiwan are two usages of one language, never "un paese".
- V得 + direction is one word too: tīngdechūlai, kàndechūlai; and V满 is one word: zhànmǎnle, zuòmǎnle.
- When a character says 您 where an Italian would say tu (a grandson to his grandmother), the Italian keeps Lei and a note says why, once.

## Rules added after week 12

- ex2 blanks the lesson's new structure in at least two sentences, one answer only: never 不管 against 无论, 即使 against 就算, 华语 against 中文, 都 where 也 fits too.
- A comment on the plan's Notes and Characters is ticked to the end: 众, 够花了, the sum of 快六百块, 让人羡慕, the 火 and 王 families, 巾, 没有人不 were all missing.
- Family words are counted: 奶奶的奶奶 is the trisnonna, not the bisnonna; a character's parts are checked in their place (驾 has 马 below, not on the left).
- An exercise with a 既然 or a 即使 still has to be something people say (not 他买了一张门票，太不便宜了), and its Italian must not add a sense the Chinese lacks.
- 里 after a noun is li, without a tone, in sentences and tables alike: yí jù huà li.
- A possible or unreal 即使 / 就算 is "anche se" + subjunctive in the Italian ("anche se venissi..., non te lo direi").
- 也 belongs to the word it touches: 去年夏天，你奶奶不是也病了吗 is "anche l'estate scorsa", not "anche tua nonna".

## Rules added after week 13

- A note's grammar and character claims are checked against the line and the form: 只要两三天 is not the 只要……就 of lesson 72, a two-syllable verb said twice keeps its tones (pīpíng pīpíng), simplified 内 holds 人.
- Every item of Grammar, Notes and Characters is ticked: 竟然, 或者 against 还是, 左右, 谁不, 墨, the notices, the 走 and 虫 groups were all missing.
- ex1 is a sentence with a point someone would make, not the new word forced in (其中的故事甚至很有名).
- ex2 does not blank 由 where 用 fits, 摘 where 拿 fits, or 应聘 where 面试 fits.
- The culture paragraph is on the plan's subject (the building's chat, not the property company).
- When a character passes from 您 to 你 the Italian passes from Lei to tu in that very line, and a note says why: it is part of the scene (lesson 87).
- A word keeps one pinyin through the whole course: grep the earlier lessons before writing it (母亲 mǔqīn, 好记 hǎo jì, 只有 zhǐyǒu, 十几 shíjǐ).
- "Per ricordarlo:" opens its sentence, it is never hung at the end.

## Rules added after week 14

- A claim about a part of a character is checked side by side: 曷 is on the left in 歇 and on the right in 喝, not "on the right in both".
- Tick the block's Characters, Notes, Grammar and Culture once more: 由/油, 雪, 信, 甜, 咸, 枣, 层, 小心, the gifts and the lifts were missing or replaced.
- ex2 never blanks 由于 (因为 fits) or 不少 (很多 fits), covers each new structure it can, and never blanks half a word (the 公 of 公鸡).
- ex1 and ex2 use only words met: 生活, 钱包, 办公室 are unmet even if their characters are known, and 意见 comes first in 95.
- An Italian line says what joins two halves: 直到上星期 + an event is "così fino alla settimana scorsa, quando ...", never "fino alla settimana scorsa ha inventato".
- Every table of a revision has its row of headings first.

## Rules added after week 15

- Read the Italian of every "X instead of Y" line against the Chinese: 把睡觉说成水饺 is "dici ravioli al posto di dormire", never the reverse (wrong twice in lesson 100).
- ex2 blanks the lesson's own structure (首先……其次, 把……改成), not an old 比 or 最; nobody says 首先……其次 for two errands.
- Tick the plan's Notes to the end also in the last lessons: the proverb, what to read next, 提笔忘字, the second wave and the level were missing.
- Chinese particles and words are masculine in the Italian of the notes: il «是», il «的», il «了».
