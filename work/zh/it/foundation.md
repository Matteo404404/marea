# Chinese for Italian speakers · Foundation plan (100 lessons)

Mandarin (普通话) in simplified characters with pinyin, as people speak and write it in China today, with one lesson in Taiwan (71) and one in Singapore (81), where the words that differ are named as such, and traditional characters shown only as what they are. Everyday modern life: breakfast stalls, phones, parcels, lifts, trains, parents who ask questions. Nothing on politics. Translations, notes and everything else in Italian; the only base is Italian. Levels: A1 1–25, A2 26–50, B1 51–75, B2 76–100.

This plan applies `work/PATTERNS.md` (how Assimil builds a course, measured in the books) to Chinese for Italians. Read it first, then `work/BRIEF.md` and `work/zh/it/writer.md`. The order of the grammar follows our notes on the Assimil Chinese book of 105 lessons (`work/analysis/chinese-ease-01-49.md`, `chinese-ease-50-105.md`; the book itself is never opened) up to about lesson 65, and is completed to B2 after it: only the order, the sizes and the kinds of notes come from it, no scene, joke or sentence. What we moved for an Italian is listed under the table. Pronunciation key: `content/zh/pronunciation.md`. How Chinese is written in a lesson: `content/FORMAT.md`, "Chinese".

In this file every bullet is one line, never wrapped, so that `python3 -I work/tools/check_zh.py work/zh/it/foundation.md` reads every «...» with its pinyin, and `python3 -I work/tools/plan_zh.py work/zh/it/foundation.md` every dialogue. Keep it so, and run both after any change.

## How to read a lesson block

- Header: `### N · level · lines · ~characters · Chinese title pinyin (Italian title)`. Characters = Chinese characters in the dialogue; the curve is that of `python3 -I work/tools/lengthen_check.py --target foundation N zh`.
- **Scene**: place, people, what happens. A small scene complete in itself: no continuing story, no recurring cast. Lessons 1–5 end plainly, humour starts at 6. The names (王大明, 豆豆, 乐乐, 小王, 小白 ...) belong to one lesson each; the full ones are in NAMES of `check_zh.py`.
- **Voices**: who opens and who ends, f or m, for the line `voices:`. One line each in turn; the texts (57, 64, 76, 85, 88, 90, 92–95, 99, 100) have one voice.
- **Dialogue**: the whole dialogue, a «...» for each line. **It is copied, character for character**: it has been checked for length, new characters, grammar not yet met and readings, and a changed word may bring a character or a structure from lessons ahead. Whoever finds a line that is wrong, or that nobody would say, corrects it here and in the lesson, runs `plan_zh.py`, and says so in the report.
- **Last line**: the twist, with pinyin and our Italian. No translation or note above it gives it away.
- **Pinyin by hand**: the lines `pinyin_zh.py` gets wrong or cannot settle, with the pinyin to copy. All other lines have the pinyin of the tool.
- **Grammar**: *seen* = in the dialogue for the first time as a fixed phrase; its note says only what it is and that it will come back ("lo vedremo più avanti"). *Explained* = a note explains it properly. Before its lesson a structure is not used, in the exercises either. A revision lesson has **Sections** instead: there stand the full tables.
- **Words**: new words with pinyin, the measure words of a noun in brackets (as the dictionaries give them, the commonest first), and the Italian. They are all in the dialogue, but for a few in a note.
- **Notes**: subjects for the notes besides the grammar. Four to eight notes in all, in the order of the dialogue: choose, never list them all.
- **Sounds**: pronunciation points (`sounds.it`). **Characters**: one or two characters of the lesson taken apart, one note; "memory aid" means that the explanation helps to remember and is not the history of the character: say so. **Culture**: subject of the cultural note, or none; "to check with a source" means that the reviewer checks it before it is published, or cuts it. **Aside**: the author's words (`aside.it`), when there are some.
- **Refs**: the earlier lessons the notes point back to; in a revision lesson, the lessons it draws on (each dialogue line has its own `refs:`).

Throughout: «你 nǐ» = tu, «您 nín» = Lei, and Italian Lei in the translations; one form per speaker through the lesson. A «...» gives a word with its pinyin; a wrong form only after "non" or "mai". The traps that come back in the notes again and again ("ricorda: ...", "come nella lezione N"): the tone, which belongs to the word and is not the melody of the sentence; no «是 shì» before an adjective; «了 le» which is no past tense; time, place, person and means before the verb; a measure word between number and noun; «两 liǎng» and «二 èr»; «不 bù» and «没 méi»; «的 de», «得 de», «地 de»; «会 huì», «能 néng», «可以 kěyǐ»; «想 xiǎng», «要 yào», «觉得 juéde»; «还是 háishi» and «或者 huòzhě»; «和 hé» only between nouns; yes and no said with the verb. Chinese has no plural, gender, article, conjugation: the notes say it once, then only where it helps. From lesson 76 forms already met are no longer annotated; each lesson adds one to three constructions and many expressions.

Characters: about 1,060 different ones in the dialogues, four to twelve a lesson in the first two weeks, then ten to eighteen, the frequent ones first (HSK 1–3, later 4–5). The one Chinese voice of the app cannot say xiong, qiong, jiong: those syllables are kept out of all dialogues, and stay out of the exercises.

## The grammar path at a glance

*Seen*: in a dialogue as a fixed phrase. *Brings*: the lesson that explains it. *Completes*: later lessons that add to it. *Reviews*: the revision lessons with its tables. The same path in a form a tool reads is GRAMMAR in `work/tools/plan_zh.py`.

| Topic | Seen | Brings | Completes | Reviews |
|---|---|---|---|---|
| Adjective as a verb, «很 hěn»; «不 bù»; «吗 ma» | – | 1 | 4 (no «是 shì»), 8 («太 tài»), 22 («极了 jí le») | 7 |
| Question word in the place of the answer | – | 2 («什么 shénme») | 4 («谁 shéi»), 6 («哪儿 nǎr»), 10 («几 jǐ»), 15 («怎么 zěnme»), 18 («什么时候 shénme shíhou»), 31 («为什么 wèi shénme») | 7, 21 |
| Verb-不-verb; yes and no with the verb | – | 2 | 5 («有没有 yǒu méiyǒu»), 9 (two syllables), 48 (potential) | 7 |
| «也 yě», «都 dōu» before the verb | – | 3, 11 | 39 («什么都 shénme dōu»), 67 («连……都 lián…… dōu») | 14 |
| «是 shì», «有 yǒu», «在 zài»: three times "essere", "avere", "esserci" | – | 4, 5, 6 | 9 («有人 yǒu rén»), 25 (place + «有 yǒu») | 7 |
| «想 xiǎng», «要 yào», «爱 ài», «会 huì» + verb | 2 | 8, 9, 13 | 31 («会 huì», what will happen), 32 («喜欢 xǐhuan», «打算 dǎsuàn») | 14, 42 |
| Numbers | – | 10 | 20 («两 liǎng», «二 èr», to 99), 22, 33, 38 (百, 千, 万), 88 (亿, %) | 14, 21, 42, 91 |
| Measure words | – | 10 («个 ge»), 12 («双 shuāng») | 23 (杯, 张), 29 (件), 44 (斤), then with each noun | 14, 28 |
| «的 de» | – | 12 | 22 («是……的 shì…… de»), 37 (a whole sentence before the noun), 58 (the three de) | 14, 42, 63 |
| «吧 ba», «呢 ne» at the end | 6 | 12, 13 | 17 (dai), 34 («正在……呢 zhèngzài…… ne») | 14 |
| Time before the verb | – | 15 | 16 (clock), 24 (days), 40 («的时候 de shíhou»), 50 (刻, 差) | 21, 28, 56 |
| Place, person, means before the verb | 8 | 8 («在 zài»), 23 («用 yòng»), 24 («跟 gēn»), 25 («从 cóng», «往 wǎng»), 29 («给 gěi») | 40, 52 («对 duì»), 59 («离 lí») | 21, 28, 63 |
| «了 le» | 12, 13 | 16, 17 (at the end), 19 (after the verb) | 43 (with a duration), 62 (with «把 bǎ») | 21, 28, 35 |
| «没 méi», «不 bù» | 5 | 19 | 30 («还没 hái méi»), 67 («从来不 cónglái bù», «从来没 cónglái méi») | 21, 35 |
| «过 guo» | – | 26 | 67 | 28, 35 |
| «得 de» after a verb: how | – | 27 | 45, 54, 76 | 28, 63 |
| «在 zài», «正在 zhèngzài» + verb | – | 34 | 47 (against «着 zhe») | 35, 49 |
| Clause after «觉得 juéde», «知道 zhīdào», «说 shuō», without "che" | 26 | 32 | 89 («以为 yǐwéi», «认为 rènwéi») | 35, 91 |
| "Dovere", "potere": «应该 yīnggāi», «得 děi», «能 néng», «可以 kěyǐ», «别 bié» | 24 | 24, 36 | 83 («不得不 bùdébù», «非……不可 fēi…… bùkě») | 42, 84 |
| "Se": «要是 yàoshi», «如果 rúguǒ» | – | 38 | 72 («只要 zhǐyào»), 73 («只有 zhǐyǒu»), 79 («即使 jíshǐ») | 42, 77, 84 |
| Result after the verb | 16 («听见 tīngjiàn») | 41 | 48 (potential), 51 («睡着 shuìzháo»), 62 (with «把 bǎ»), 68 («掉 diào») | 42, 49, 63 |
| Duration, number of times after the verb | 16, 26 | 43 | 65 (split verbs) | 49 |
| «来 lái», «去 qù» after a verb; double directions | – | 45 | 66, 74 («起来 qǐlai»), 75 («下去 xiàqu», «下来 xiàlai», «出来 chūlai») | 49, 70, 77 |
| «让 ràng», «叫 jiào» = far fare | 43 | 46 | 69 (passive in speech) | 49, 70 |
| «着 zhe» | – | 47 | 76 (describing a place) | 49, 77 |
| «就 jiù», «才 cái» | 24 | 50 | 38, 51, 72, 73 | 56, 77 |
| Two halves of a sentence: «因为……所以 yīnwèi…… suǒyǐ», «虽然……但是 suīrán…… dànshì» | – | 31, 53 | 71 («不但……而且 búdàn…… érqiě»), 80 («既然 jìrán»), 78 («不管 bùguǎn», «无论 wúlùn»), 92 («由于 yóuyú») | 56, 84, 98 |
| Comparison | 33 | 33, 54, 55 | 52 («更 gèng»), 57 («最 zuì»), 60 («越……越 yuè…… yuè»), 76 («像……似的 xiàng…… shìde») | 56, 63 |
| Doubled words | 24 (verbs) | 58 (adjectives) | 55 (ABAB), 65 («聊聊天 liáoliao tiān») | 63 |
| «把 bǎ» | – | 61 | 62 (result), 66 (direction), 99 («改成 gǎichéng») | 63 |
| Split verbs («见面 jiànmiàn», «帮忙 bāngmáng») | 24 | 65 | – | 70 |
| Telling a story: «后来 hòulái», «然后 ránhòu», «突然 tūrán» | – | 64 | 85 («本来 běnlái», «结果 jiéguǒ»), 93 («于是 yúshì») | 70, 91 |
| Passive: «被 bèi», no mark, «让 ràng», «叫 jiào» | – | 68, 69 | 80, 90 («由 yóu») | 70 |
| «对……来说 duì…… lái shuō», «关于 guānyú», «根据 gēnjù» | 40, 52 | 81, 94 | – | 84, 98 |
| Question words that do not ask | 39 | 39, 82 | 87 (rhetorical questions) | 42, 84, 91 |
| «不是……就是 bú shì…… jiù shì», «不是……而是 bú shì…… ér shì», «要么 yàome», «或者 huòzhě» | 20 («还是 háishi») | 86, 90 | 96 («与其 yǔqí», «宁可 nìngkě») | 91, 98 |
| The written language | 57 (first text) | 88, 90, 92–95 | 99, 100 | 91, 98 |

Moved for an Italian, against the book: «很 hěn» before an adjective in the very first lesson, without a word for "essere"; the measure words as early as 10; «了 le» in three steps (at the end, after the verb, with a duration) and always beside the Italian tenses; the clause before the noun («的 de») already in 37, because Italian puts it after; «把 bǎ» only in 61, when results, directions and «给 gěi» after the verb are known. After 65 the order is ours.

## Week 1

### 1 · A1 · 7 lines · ~23 characters · 你好！ Nǐ hǎo! (Ciao!)
- Scene: The lift of a block of flats, evening: a woman with bags and a neighbour meet between the ground floor and the tenth. They say hello, ask each other if they are busy, say goodbye. Written: the model 001.txt.
- Voices: f (a woman with bags) and m (a neighbour): f ends.
- Dialogue: «你好！» «你好！» «你忙吗？» «我不忙。你忙吗？» «我很忙。我很累！» «再见！» «再见！»
- Last line: «再见！ Zàijiàn!» = Arrivederci!
- Grammar: explained: an adjective is a verb: «我很忙 wǒ hěn máng» = sono occupato, with no "essere" («是 shì» comes in 4) and with «很 hěn», often weak; «吗 ma» at the end makes a question, the order of the words does not move; «不 bù» before the verb or the adjective; no conjugation, no gender: «忙 máng» is occupato, occupata, occupati.
- Words: 你 nǐ = tu; 好 hǎo = buono, bene; 我 wǒ = io; 忙 máng = occupato, indaffarato; 累 lèi = stanco; 很 hěn = molto (often weaker); 不 bù = non; 再见 zàijiàn = arrivederci.
- Notes: «你好 nǐ hǎo» literally "tu bene", said at any hour to anyone, once per meeting; «你好吗？ Nǐ hǎo ma?» exists, but only between people who know each other and have not met for a while; «再见 zàijiàn» = "di nuovo vedersi"; «我很忙 wǒ hěn máng» answers with the whole sentence, «很忙 hěn máng» alone is as good.
- Sounds: the four tones and the neutral one on words of the lesson: mǎ-like low third in «我 wǒ», rising «忙 máng», falling «不 bù», «累 lèi», «再见 zàijiàn», neutral «吗 ma»; two thirds together in «你好 nǐ hǎo»: the first is said as a second, and pinyin does not write it; h is a real breath (hǎo, hěn).
- Characters: every sign is one syllable and the characters of a word are not separated; «好 hǎo» = 女 donna + 子 bambino; the sign 女 comes back all through the course.
- Culture: how neighbours greet each other: a nod or a short «你好 nǐ hǎo»; what the first question often is (busy? eaten?), and that it wants no report.
- Aside: welcome: three lines under every sentence: characters, pinyin, Italian; nothing to learn by heart, no character to write.
- Refs: none.

### 2 · A1 · 8 lines · ~27 characters · 你吃什么？ Nǐ chī shénme? (Cosa mangi?)
- Scene: A breakfast stall on a pavement, seven in the morning: a seller and a customer: steamed buns, soy milk, sugar or no sugar. Written: the model 002.txt.
- Voices: f (the seller) and m (a customer): m ends.
- Dialogue: «你好！你吃什么？» «我吃包子。» «你喝不喝豆浆？» «喝。» «要不要糖？» «不要糖。» «好！» «谢谢！»
- Last line: «谢谢！ Xièxie!» = Grazie!
- Grammar: explained: subject, verb, object as in Italian («我吃包子 wǒ chī bāozi»), and the verb never changes; «什么 shénme» stands where the answer will stand («你吃什么？ Nǐ chī shénme?» «我吃包子 wǒ chī bāozi»), nothing moves to the front; the question verb-不-verb («喝不喝？ Hē bu hē?», «要不要？ Yào bu yào?»), the same as «吗 ma», never both; yes and no are said with the verb: «喝 hē», «不喝 bù hē»; «不 bù» is said bú before a fourth tone («不要 bú yào»). The subject falls when it is clear.
- Words: 吃 chī = mangiare; 什么 shénme = che cosa; 包子 bāozi (个) = panino di pasta lievitata, ripieno, cotto al vapore; 喝 hē = bere; 豆浆 dòujiāng (杯、碗) = latte di soia; 要 yào = volere, prendere; 糖 táng = zucchero (and caramella); 谢谢 xièxie = grazie.
- Notes: «好！ Hǎo!» = va bene; «喝 hē» alone = sì; «包子 bāozi» is singular and plural: Chinese has no plural ending, no article; «糖 táng» without "di" or "lo"; «谢谢 xièxie» once is enough.
- Sounds: b and d have no voice (bāozi, dòujiāng): p and t of "spazio", "stanco", without breath; ch in «吃 chī» with the tongue pulled back, and its i is no Italian i; «不 bù» written bú in «不要 bú yào», bu in «喝不喝 hē bu hē».
- Characters: 口 (bocca) on the left of «吃 chī», «喝 hē», «吗 ma»: what the mouth does.
- Culture: breakfast is bought in the street or downstairs: 包子, 豆浆 (sweet in many places, salty in Shanghai: to check with a source), 油条 the fried stick; it is eaten walking to work.
- Refs: 1 («不 bù», «吗 ma», «好 hǎo»).

### 3 · A1 · 6 lines · ~29 characters · 我也买！ Wǒ yě mǎi! (Lo compro anch'io!)
- Scene: The fruit shelf of a supermarket: two friends, and one does everything the other does.
- Voices: m (who decides) and f (who copies): f ends.
- Dialogue: «我买苹果。你买什么？» «我也买苹果。» «我不买牛奶。» «那我也不买。» «好，我走！» «我也走！»
- Last line: «我也走！ Wǒ yě zǒu!» = Vado anch'io!
- Grammar: explained: «也 yě» = anche: always before the verb, never before the noun or at the end («我也买 wǒ yě mǎi», never «也我买»), and before «不 bù»: «我也不买 wǒ yě bù mǎi» = neanch'io; «那 nà» at the start = allora, in that case; the bare verb for what one is about to do («我走 wǒ zǒu» = vado, me ne vado).
- Words: 买 mǎi = comprare; 苹果 píngguǒ (个) = mela; 也 yě = anche; 牛奶 niúnǎi (杯、瓶) = latte; 那 nà = allora; 走 zǒu = andare via, camminare.
- Notes: «我不买牛奶 wǒ bù mǎi niúnǎi»: no article, no "del"; «牛奶 niúnǎi» = "mucca" + "latte"; «走 zǒu» is to leave, not to go to a place («去 qù», lesson 8); «也 yě» twice in a row is normal in Chinese, "anche ... anche".
- Sounds: p in «苹果 píngguǒ» with a strong breath against b of «包子 bāozi»: a sheet of paper before the lips moves for the first only; «买 mǎi» low third; uo in «果 guǒ»; «也 yě» = ie with an open e.
- Characters: «买 mǎi» and its twin 卖 (vendere, with a cross on top): they come together later; the grass sign on top of «苹 píng».
- Culture: none.
- Refs: 1 («不 bù»), 2 («什么 shénme», the order of the words).

### 4 · A1 · 8 lines · ~36 characters · 这是谁？ Zhè shì shéi? (Chi è questa?)
- Scene: On a sofa: a colleague looks at the photos on a woman's phone: mother, father, and a small child in the last picture.
- Voices: m (the colleague) and f (the owner of the phone): f ends.
- Dialogue: «这是谁？» «这是我妈妈。» «她很漂亮！» «谢谢。这是我爸爸。» «他是不是老师？» «是，他很忙。» «那这是谁？» «这是我！»
- Last line: «这是我！ Zhè shì wǒ!» = Sono io!
- Grammar: explained: «是 shì» = essere, only between two nouns or pronouns («这是我妈妈 zhè shì wǒ māma», «他是老师 tā shì lǎoshī»), never before an adjective: «她很漂亮 tā hěn piàoliang», never «她是漂亮»; its negation is «不是 bú shì», said bú shì; «是 shì» alone = sì; «谁 shéi» stands where the answer stands; possession with people of the family by simple nearness: «我妈妈 wǒ māma», «我爸爸 wǒ bàba», no word for "di"; «他 tā» and «她 tā» sound the same.
- Words: 这 zhè = questo, questa, ciò; 是 shì = essere; 谁 shéi = chi; 妈妈 māma = mamma; 她 tā = lei; 漂亮 piàoliang = bello (persons, things); 爸爸 bàba = papà; 他 tā = lui; 老师 lǎoshī = insegnante.
- Notes: «这是我 zhè shì wǒ» = sono io (in a photo, Chinese says "questo è io"); a compliment and its answer «谢谢 xièxie»; «老师 lǎoshī» for man and woman, and no article before a job; «那 nà» again.
- Sounds: zh and sh, tongue pulled back (zhè, shì, shéi), and the i of «是 shì» and «师 shī»: no Italian i, the voice goes on where the tongue is; «妈妈 māma», «爸爸 bàba»: the second syllable is neutral, short.
- Characters: «妈 mā» = 女 + 马 (cavallo), which gives only the sound; «他 tā» with 亻 (persona) and «她 tā» with 女: one sound, two characters.
- Culture: photos on the phone are shown at once, also at work; family first.
- Refs: 1 («很 hěn»), 2 («不 bù» before a fourth tone), 3 («那 nà»).

### 5 · A1 · 7 lines · ~44 characters · 你有笔吗？ Nǐ yǒu bǐ ma? (Hai una penna?)
- Scene: The reception desk of a hotel: a guest must fill in the form and looks for a pen; the receptionist has none, but there is a code on the desk to frame with the phone.
- Voices: m (a guest) and f (the receptionist): m ends.
- Dialogue: «你好！你有笔吗？» «对不起，我没有笔。» «你们没有笔吗？» «没有。你有没有手机？» «有，我有手机。» «那不用笔，用手机！» «好！我用手机。»
- Last line: «好！我用手机。 Hǎo! Wǒ yòng shǒujī.» = Va bene! Uso il telefono.
- Grammar: explained: «有 yǒu» = avere; it is the only verb denied with «没 méi», never with «不 bù»: «没有 méiyǒu»; the question «有没有？ Yǒu méiyǒu?»; the answers «有 yǒu» and «没有 méiyǒu» = sì, no; «们 men» makes the plural of pronouns: «我们 wǒmen», «你们 nǐmen», «他们 tāmen»; «不用 búyòng» = non serve, non c'è bisogno.
- Words: 有 yǒu = avere; 笔 bǐ (支、枝) = penna, whatever writes; 对不起 duìbuqǐ = mi dispiace, scusi; 没有 méiyǒu = non avere; 我们 wǒmen = noi; 你们 nǐmen = voi; 手机 shǒujī (个、部) = telefono cellulare; 用 yòng = usare.
- Notes: «对不起 duìbuqǐ» for a fault, a small no, a bump in the crowd; «手机 shǒujī» = "mano" + "macchina"; «你们 nǐmen» for the hotel, as "voi" to a shop; the polite «您 nín» comes in 18: many people start with «你 nǐ».
- Sounds: j and q: the tongue flat behind the lower teeth, a smile (jī, qǐ), q with breath; «有 yǒu» = iou; «用 yòng» = iong.
- Characters: «笔 bǐ» = bamboo on top (⺮) and 毛 (pelo) below: the old brush; 手 is a hand.
- Culture: the code to frame (二维码) for menus, forms, payments: paper and pen are asked for less and less.
- Refs: 2 (yes and no with the verb), 4 («是 shì» and its answers).

### 6 · A1 · 9 lines · ~45 characters · 在吗？ Zài ma? (Ci sei?)
- Scene: Messages on two phones, noon: a friend writes the opening everybody writes, «在吗？ Zài ma?»; the other one is at the office. Where are your parents? At home. And you?
- Voices: m (a hungry friend) and f (at the office): m ends.
- Dialogue: «在吗？» «在！» «你在哪儿？» «我在公司。» «你爸爸妈妈在家吗？» «在。你也在公司吗？» «我不在公司。» «那你在哪儿？» «我在你家。饺子很好吃！»
- Last line: «我在你家。饺子很好吃！ Wǒ zài nǐ jiā. Jiǎozi hěn hǎochī!» = Sono a casa tua. I ravioli sono buonissimi!
- Grammar: explained: «在 zài» = essere in un posto, trovarsi: a verb by itself, no "essere", no preposition: «我在公司 wǒ zài gōngsī» = sono in ufficio; three Italian "essere": «是 shì» (who, what), «在 zài» (where), and nothing with an adjective; «哪儿 nǎr» = dove, in the place of the answer; «在 zài» alone = ci sono; «你家 nǐ jiā» = casa tua, near as with the family.
- Words: 在 zài = essere, trovarsi (in un posto); 哪儿 nǎr = dove; 公司 gōngsī (家) = azienda, ufficio; 家 jiā = casa, famiglia; 饺子 jiǎozi (个) = ravioli cinesi; 好吃 hǎochī = buono (da mangiare).
- Notes: «在吗？ Zài ma?» as a first message, and why some people find it annoying: it does not say what one wants; «好吃 hǎochī» = "bello da mangiare"; «爸爸妈妈 bàba māma» in this order or the other, no "e"; «家 jiā» is house and family.
- Sounds: the i of «公司 gōngsī» after s: a z that goes on; «哪儿 nǎr» one syllable, nǎr, the tongue curls at the end; z in «在 zài» = ts without breath.
- Characters: «家 jiā» = 宀 (tetto) and 豕 (maiale): why a pig is still debated; the roof comes back in 安, 字.
- Culture: dumplings (饺子) at a friend's: parents who feed whoever comes in.
- Aside: tomorrow the first revision lesson: nothing new, everything in order.
- Refs: 4 («是 shì»), 5 («有 yǒu», «没有 méiyǒu»), 2 («吃 chī»).

### 7 · A1 · revision · 10 lines · ~62 characters · 复习 Fùxí (Ripasso)
- Scene: A phone call: a woman, tired, talks to her son at home; he answers politely, eats, drinks, his father is at work. Something does not fit.
- Voices: f (a mother) and m (a boy): m ends.
- Dialogue: «你好！你在哪儿？» «我在家。» «你吃什么？» «我吃饺子，喝豆浆。» «你爸爸在家吗？» «他不在。他在公司，很忙。» «我也很忙，很累！» «对不起，你是谁？» «我是谁？我是你妈妈！» «不是！我妈妈在家！»
- Last line: «不是！我妈妈在家！ Bú shì! Wǒ māma zài jiā!» = No! La mia mamma è a casa!
- Sections: 1 the four tones and the neutral one, with a met word each (table), and two thirds together; 2 how pinyin deceives an Italian: h, zh, ch, sh, z, c, j, q, the three i (table with met words); 3 no conjugation, no plural, no article, no gender: «我吃 wǒ chī», «他吃 tā chī», «我们吃 wǒmen chī»; 4 the three questions: «吗 ma», verb-不-verb, «什么 shénme» and «谁 shéi» and «哪儿 nǎr» in the place of the answer; 5 yes and no with the verb; 6 «不 bù» and «没有 méiyǒu»; the tone of «不 bù» before a fourth tone (table: 不忙, 不买, 不要, 不是); 7 the three "essere": «是 shì», «在 zài», the adjective with «很 hěn» (table); 8 the pronouns with «们 men» (table); «也 yě» before the verb.
- Notes: Dal prossimo gruppo di lezioni si parla di più: the closing line says that a hundred syllables are already in the ear only if it is true (count them with progression.py), otherwise it only encourages.
- Refs: 1–6.

## Week 2

### 8 · A1 · 8 lines · ~48 characters · 太热！ Tài rè! (Troppo caldo!)
- Scene: A flat on a July Sunday: he wants to go out, she lies on the sofa. Every idea has a fault.
- Voices: m (who wants to go out) and f (on the sofa): f ends.
- Dialogue: «我们去打球，好不好？» «不好，我很累。» «那我们去公园。» «不去，太热！» «那你想去哪儿？» «我不想走。» «你想不想喝咖啡？» «想！你去买，我在家喝！»
- Last line: «想！你去买，我在家喝！ Xiǎng! Nǐ qù mǎi, wǒ zài jiā hē!» = Sì! Tu vai a comprarlo, io lo bevo a casa!
- Grammar: explained: «去 qù» = andare a, with the place or the verb right after it, no "a": «去公园 qù gōngyuán», «去打球 qù dǎ qiú», «去买 qù mǎi»; «想 xiǎng» + verb = aver voglia di, vorrei (softer than «要 yào»); «太 tài» + adjective = troppo; «……好不好？ …… hǎo bu hǎo?» at the end = che ne dici?; the place goes before the verb: «我在家喝 wǒ zài jiā hē», never «我喝在家» (first look, more in 16).
- Words: 去 qù = andare (a); 打球 dǎ qiú = giocare a palla; 公园 gōngyuán (个、座) = parco; 太 tài = troppo; 热 rè = caldo; 想 xiǎng = aver voglia di, pensare; 咖啡 kāfēi (杯) = caffè.
- Notes: «打球 dǎ qiú» for any game with a ball hit by hand: which one, the scene says; «热 rè» of the weather needs no subject: "fa caldo"; «走 zǒu» (3) and «去 qù»: «我走 wǒ zǒu» = me ne vado, «我去公园 wǒ qù gōngyuán» = vado al parco; the answer «想 xiǎng» = sì, ne ho voglia.
- Sounds: r in «热 rè»: tongue pulled back as for sh, with the voice, no rolling; e of «热 rè» is not our e: lips open as for a smile, back of the tongue high; k and t with breath (kāfēi, tài).
- Characters: «热 rè» has four dots below (灬), which are fire; «球 qiú» and «园 yuán» to recognise as wholes; 囗 the fence around «园 yuán».
- Culture: Chinese parks: early in the morning people do gymnastics, sing, play cards and table tennis.
- Refs: 3 («走 zǒu», «那 nà»), 6 («在 zài»), 2 (verb-不-verb).

### 9 · A1 · 9 lines · ~52 characters · 这儿很安静 Zhèr hěn ānjìng (Qui è tranquillo)
- Scene: The courtyard of a new building: a man and a woman who live there talk about the noise.
- Voices: m (a tenant who has just moved in) and f (a neighbour): m ends.
- Dialogue: «你住哪儿？» «我住这儿。你也住这儿吗？» «是。这儿很安静。» «不安静！有人唱歌。» «好听不好听？» «很难听！» «你认识他吗？» «不认识。他是谁？» «是我。我爱唱歌！»
- Last line: «是我。我爱唱歌！ Shì wǒ. Wǒ ài chànggē!» = Sono io. Mi piace cantare!
- Grammar: explained: «住 zhù» + place = abitare a, no preposition («住在 zhù zài» as good); «这儿 zhèr» = qui; «有人 yǒu rén» + verb = c'è qualcuno che, qualcuno: «有 yǒu» also means "c'è"; with a word of two syllables the question repeats the whole or its first half: «好听不好听？ Hǎotīng bu hǎotīng?», «好不好听？ Hǎo bu hǎo tīng?»; «爱 ài» + verb = amare, avere l'abitudine di.
- Words: 住 zhù = abitare; 这儿 zhèr = qui; 安静 ānjìng = tranquillo, silenzioso; 人 rén (个) = persona; 唱歌 chànggē = cantare; 好听 hǎotīng = bello da sentire; 难听 nántīng = brutto da sentire; 认识 rènshi = conoscere (una persona); 爱 ài = amare.
- Notes: «好听 hǎotīng», «好吃 hǎochī» and «难听 nántīng»: 好 or 难 + verb = bello, brutto da; «唱歌 chànggē» = "cantare" + "canzone": the object is part of the verb; «是我 shì wǒ» = sono io; «你住哪儿？ Nǐ zhù nǎr?» is a normal question among neighbours.
- Sounds: -n against -ng: ān and jìng, the first closes with the tip of the tongue, the second stays open at the back; «人 rén», «认 rèn»: r and the weak e; «识 shí» neutral.
- Characters: «安 ān» = donna (女) under a tetto (宀): quiet; «听 tīng» has the 口 again, though one hears with the ears: the forma tradizionale 聽 had the ear.
- Culture: singing in parks, corridors and KTV rooms; nobody minds a wrong note.
- Refs: 6 («哪儿 nǎr», «在 zài»), 6 («好吃 hǎochī»), 5 («有 yǒu»).
- Pinyin by hand: «好听不好听？ Hǎotīng bu hǎotīng?»

### 10 · A1 · 9 lines · ~54 characters · 几个人？ Jǐ ge rén? (Quante persone?)
- Scene: The door of a hotpot restaurant on a Saturday evening: the hostess counts the group behind the man; the count never comes out right.
- Voices: f (the hostess) and m (who has booked): f ends.
- Dialogue: «你们好！几个人？» «八个人。» «一、二、三、四、五、六、七。七个人！» «不对，我们是八个人！» «谁不在？» «一、二、三、四、五、六、七……谁不在？» «你也吃火锅吗？» «我也吃！» «那是八个人！»
- Last line: «那是八个人！ Nà shì bā ge rén!» = Allora siete otto!
- Grammar: explained: the numbers 1–8 here, 0, 9 and 10 in the note; between a number and a noun there is always a measure word, and «个 ge» is the one for people and for a great many things: «八个人 bā ge rén», never «八人» in speech; «几 jǐ» = quanti (up to about ten), with its measure word too: «几个人？ Jǐ ge rén?»; the noun has no plural: the number says it.
- Words: 一 yī = uno; 二 èr = due; 三 sān = tre; 四 sì = quattro; 五 wǔ = cinque; 六 liù = sei; 七 qī = sette; 八 bā = otto; 几 jǐ = quanti, alcuni; 个 ge = the general measure word; 火锅 huǒguō = pentola di brodo in cui ognuno cuoce il suo cibo; 不对 bú duì = non è così.
- Notes: «零 líng», «九 jiǔ», «十 shí» complete the ten: they come soon in a dialogue; "due persone" is «两个人 liǎng ge rén» (lesson 20: two words for two); «你们好 nǐmen hǎo» to several people; «不对 bú duì» against «不是 bú shì».
- Sounds: sì with s and the i of «公司 gōngsī»; «一 yī», «七 qī», «八 bā» first tone, high and flat; «六 liù» = liou; «二 èr» = er with the tongue curled.
- Characters: «一 yī», «二 èr», «三 sān» are the strokes themselves; «人 rén», «个 ge», «八 bā» and 入 look alike: a memory aid only.
- Culture: hotpot: a pot in the middle, for groups; the numbers on the fingers of one hand, from six to ten with their own signs.
- Refs: 9 («人 rén»), 5 («你们 nǐmen»), 2 (the question word stays where the answer goes).

### 11 · A1 · 8 lines · ~57 characters · 谁是意大利人？ Shéi shì Yìdàlìrén? (Chi è italiano?)
- Scene: A pizzeria in a Chinese city, red and white tablecloths: an Italian customer looks for an Italian.
- Voices: m (an Italian customer) and f (the waitress): f ends.
- Dialogue: «你好！你们是意大利人吗？» «不是，我们都是中国人。» «老板也是中国人吗？» «是，老板是我爸爸。» «那谁做比萨？» «我们都会做。» «没有意大利人吗？» «有一个！他洗碗！»
- Last line: «有一个！他洗碗！ Yǒu yí ge! Tā xǐ wǎn!» = Uno c'è! Lava i piatti!
- Grammar: explained: country + «人 rén» = the inhabitant: «中国人 Zhōngguórén», «意大利人 Yìdàlìrén», never a new ending, and the same for he, she, they; «都 dōu» = tutti, always before the verb and after the people it counts: «我们都是中国人 wǒmen dōu shì Zhōngguórén», never «都我们»; «不都是 bù dōu shì» (not all) against «都不是 dōu bú shì» (none); «有一个 yǒu yí ge» = ce n'è uno: the noun falls, the measure word stays. Seen: «会 huì» = saper fare (lesson 13).
- Words: 意大利 Yìdàlì = Italia; 中国 Zhōngguó = Cina; 都 dōu = tutti; 老板 lǎobǎn (个、位) = padrone, titolare; 做 zuò = fare, preparare; 比萨 bǐsà (个、块) = pizza; 会 huì = saper fare; 洗 xǐ = lavare; 碗 wǎn (个、只) = ciotola.
- Notes: «老板 lǎobǎn» for the owner of a shop, and to call him; «洗碗 xǐ wǎn» = lavare i piatti, for Chinese "lavare le ciotole"; «国 guó» = paese: «中国 Zhōngguó» = "paese di mezzo"; «美国 Měiguó», «英国 Yīngguó», «法国 Fǎguó» = Stati Uniti, Gran Bretagna, Francia; languages in 13.
- Sounds: x of «洗 xǐ»: tongue flat as for j and q, a thin s that smiles; ong in «中 zhōng»; two thirds in «老板 lǎobǎn»; «都 dōu» = dou.
- Characters: «国 guó»: the jade (玉) inside the border (囗); «洗 xǐ» with three drops of water (氵).
- Culture: pizza in China: chains, durian and sweetcorn among the toppings; real Neapolitan ovens in the big cities.
- Refs: 9 («人 rén», «有 yǒu»), 10 («个 ge»), 4 («是 shì»).

### 12 · A1 · 10 lines · ~64 characters · 这双鞋是谁的？ Zhè shuāng xié shì shéi de? (Di chi sono queste scarpe?)
- Scene: The door of a flat at the end of a dinner: a row of shoes on the floor; the hostess helps a guest find his.
- Voices: f (the hostess) and m (the last guest): m ends.
- Dialogue: «这双鞋是你的吗？» «不是，我的是黑的。» «这双黑的是不是你的？» «不是，太小了。» «那双很大，是你的吧？» «也不是，太大了。» «那你的鞋在哪儿？» «这双新的是谁的？» «不知道。» «那是我的吧！»
- Last line: «那是我的吧！ Nà shì wǒ de ba!» = Allora saranno le mie!
- Grammar: explained: «的 de» links owner and thing, in the opposite order of "di": «你的鞋 nǐ de xié» = le tue scarpe, «谁的鞋 shéi de xié» = le scarpe di chi; the noun can fall: «我的 wǒ de» = il mio, le mie, «黑的 hēi de» = quello nero, quelle nere: the adjective with «的 de» does the work of a noun, and after «是 shì» a colour always has it; «这 zhè» and «那 nà» + measure word + noun: «这双鞋 zhè shuāng xié», never «这鞋双»; «吧 ba» at the end: a guess that waits for a yes, «是你的吧？ Shì nǐ de ba?» = sono tue, no?. Seen: «太……了 tài…… le» = davvero troppo (the «了 le» in 16 and 17).
- Words: 双 shuāng = paio (measure word of what goes in twos); 鞋 xié (双、只) = scarpe; 的 de = di (reversed); 黑 hēi = nero; 小 xiǎo = piccolo; 大 dà = grande; 新 xīn = nuovo; 知道 zhīdào = sapere.
- Notes: with the family no «的 de» («我妈妈 wǒ māma»), with things yes («我的鞋 wǒ de xié»); «那双 nà shuāng» = quel paio, «那 nà» at the start = allora: the same character; «不知道 bù zhīdào» (a fact) and «不认识 bú rènshi» (a person: 9); white and red: «白的 bái de», «红的 hóng de».
- Sounds: «鞋 xié» = ie with x; «双 shuāng» = shuang in one breath; «知 zhī» i after zh; «的 de» very short.
- Characters: «小 xiǎo» and «大 dà» are drawings: a man with open arms is big; «鞋 xié» has the leather (革) on the left.
- Culture: shoes stay at the door: slippers for guests, or socks; in many homes a cupboard full of slippers.
- Refs: 4 («我妈妈 wǒ māma»), 3 («那 nà»), 10 (measure word).

### 13 · A1 · 10 lines · ~61 characters · 你会做饭吗？ Nǐ huì zuòfàn ma? (Sai cucinare?)
- Scene: A kitchen, early evening: he has invited her to dinner; she sits at the table and asks questions; the last thing she sees is the packet.
- Voices: f (the guest) and m (the cook): m ends.
- Dialogue: «你会做饭吗？» «会一点儿。你呢？» «我不会，我会吃！» «那你爱不爱吃面条？» «太好了！我爱吃面条！» «你吃不吃牛肉？» «吃！牛肉面很好吃！» «好，请坐，请坐！» «这是什么？» «方便面！牛肉的！»
- Last line: «方便面！牛肉的！ Fāngbiànmiàn! Niúròu de!» = Spaghetti istantanei! Al manzo!
- Grammar: explained: «会 huì» + verb = saper fare, because one has learnt it («会做饭 huì zuòfàn», «会唱歌 huì chànggē», «会说中文 huì shuō Zhōngwén»); «一点儿 yìdiǎnr» after the verb = un po' («会一点儿 huì yìdiǎnr»); «呢 ne» after a word turns the question round: «你呢？ Nǐ ne?» = e tu?, or asks where a thing is; languages: country + 文 or 语: «中文 Zhōngwén», «意大利文 Yìdàlìwén», «英语 Yīngyǔ» in the note.
- Words: 做饭 zuòfàn = cucinare; 饭 fàn (碗、顿) = pasto, riso cotto; 会 huì = saper fare; 一点儿 yìdiǎnr = un po'; 呢 ne = e...?; 面条 miàntiáo = spaghetti, tagliatelle cinesi; 牛肉 niúròu (块、斤) = manzo; 请 qǐng = prego, per favore (first in the sentence); 坐 zuò = sedersi; 方便面 fāngbiànmiàn = spaghetti istantanei.
- Notes: «请坐 qǐng zuò» = si accomodi: «请 qǐng» comes before what one asks for, never at the end as "per favore"; «方便 fāngbiàn» = comodo, pratico; «饭 fàn» is cooked rice and any meal; «太好了 tài hǎo le» = che bello!; «牛肉的 niúròu de» = quelli al manzo: the noun fell (12).
- Sounds: «会 huì» = hu-ei, one syllable; -ian in «面 miàn», «点 diǎn», «便 biàn»: said ien, never ian as in "Diana"; «一 yī» is yì before the third tone of «点 diǎn»; «肉 ròu» with r.
- Characters: «坐 zuò»: two people (人) on the earth (土); «饭 fàn» with the food sign 饣, like «饺 jiǎo».
- Culture: instant noodles, on trains and at night; hot water for them is everywhere, in stations and on trains.
- Aside: tomorrow you revise: two weeks, and you have already understood a dinner.
- Refs: 11 («会 huì»), 12 («的 de» without its noun), 2 («吃 chī», «喝 hē»).

### 14 · A1 · revision · 9 lines · ~68 characters · 复习 Fùxí (Ripasso)
- Scene: A café, a first meeting arranged by two families: he orders, she asks if he cooks; at the next table a quiet lady with a coffee never looks away.
- Voices: m (he) and f (she): m ends.
- Dialogue: «你好！请坐。你喝什么？» «咖啡，谢谢。你会做饭吗？» «会一点儿。你会不会？» «我不会做，我爱吃！» «你爱吃什么？» «火锅、面条、饺子，我都爱吃。» «你认识那个人吗？» «不认识。她是谁？» «对不起，她是我妈妈！»
- Last line: «对不起，她是我妈妈！ Duìbuqǐ, tā shì wǒ māma!» = Scusami, è mia madre!
- Sections: 1 the numbers 0–10 (table) and «几 jǐ»; 2 the measure word: number + «个 ge» + noun, «这 zhè», «那 nà» + measure word (table: 个, 双); 3 «的 de»: owner before thing, without its noun, and when it falls (table); 4 the little words at the end: «吗 ma», «呢 ne», «吧 ba» (table: what each does); 5 the words that stand before the verb: «也 yě», «都 dōu», «不 bù», and their order; 6 «想 xiǎng», «要 yào», «会 huì», «爱 ài» + verb; 7 countries, people (table); 8 the sound of -n and -ng, of -ian, -ui, -iu, -un; b/p, d/t, g/k with the sheet of paper.
- Refs: 8–13, 6, 2.

## Week 3

### 15 · A1 · 9 lines · ~66 characters · 你每天怎么上班？ Nǐ měi tiān zěnme shàngbān? (Come vai al lavoro?)
- Scene: The coffee corner of an office, nine in the morning: two colleagues compare their journeys and envy a third.
- Voices: f (who drives) and m (who takes the metro): f ends.
- Dialogue: «你每天怎么上班？» «我坐地铁。你呢？» «我开车。» «开车快吗？» «不快，路上车太多！明天我也坐地铁。» «小王呢？他怎么上班？» «他走路。公司在他家楼下。» «真好！那他不迟到吧？» «他每天都迟到！»
- Last line: «他每天都迟到！ Tā měi tiān dōu chídào!» = Arriva in ritardo tutti i giorni!
- Grammar: explained: the time word stands before the verb, right after or before the subject, never at the end: «我明天坐地铁 wǒ míngtiān zuò dìtiě», «明天我坐地铁 míngtiān wǒ zuò dìtiě», never «我坐地铁明天»; it is the time word that makes the future, the verb stays the same; «怎么 zěnme» + verb = come (in che modo); «每天 měi tiān» wants «都 dōu» before the verb: «每天都迟到 měi tiān dōu chídào»; «坐 zuò», «开 kāi» + vehicle: no "in", no "con"; «小 xiǎo» + surname for a colleague of the same age or younger.
- Words: 每天 měi tiān = ogni giorno; 怎么 zěnme = come; 上班 shàngbān = andare al lavoro, lavorare; 地铁 dìtiě = metropolitana; 开车 kāichē = guidare; 车 chē (辆) = veicolo, auto; 快 kuài = veloce; 路 lù (条) = strada; 多 duō = molto, tanto; 明天 míngtiān = domani; 走路 zǒulù = andare a piedi; 楼 lóu (座、层) = palazzo, piano; 下 xià = sotto; 真 zhēn = davvero; 迟到 chídào = arrivare in ritardo.
- Notes: «上班 shàngbān» and «下班 xiàbān» = entrare al lavoro, uscire; «太多 tài duō» = troppi, after its noun: «车太多 chē tài duō»; «小王 Xiǎo Wáng» and «老王 Lǎo Wáng» with the surname; «楼下 lóu xià» = sotto casa, «楼上 lóu shàng» = al piano di sopra; the place word comes after the thing: "palazzo-sotto".
- Sounds: t with breath against d: «地铁 dìtiě» has both; ch in «车 chē», «迟 chí»; «路上 lùshang», neutral «上 shàng».
- Characters: «车 chē» was the drawing of a cart seen from above (forma tradizionale 車); «明 míng» = 日 sole + 月 luna: light.
- Culture: the metro in big cities: bags through a scanner at the entrance, the phone as a ticket, a few yuan a trip (to check with a source).
- Refs: 13 («坐 zuò», «呢 ne»), 11 («都 dōu»), 12 («吧 ba»).

### 16 · A1 · 11 lines · ~63 characters · 我在路上！ Wǒ zài lùshang! (Sono per strada!)
- Scene: A phone call at half past six: she waits at the cinema, he says he is on his way.
- Voices: f (at the cinema) and m (on his way?): f ends.
- Dialogue: «喂，你在哪儿？» «我在路上！» «现在几点了？» «六点半。» «电影几点开始？» «七点。你在电影院吗？» «在。你怎么来？» «坐出租车，很快，十分钟！» «我听见你家的狗了。» «什么？» «你的狗也在路上吗？»
- Last line: «你的狗也在路上吗？ Nǐ de gǒu yě zài lùshang ma?» = Anche il tuo cane è per strada?
- Grammar: explained: the clock: number + «点 diǎn», «半 bàn» = e mezza («六点半 liù diǎn bàn»), «分 fēn» = minuti; «几点 jǐ diǎn» = che ora, a che ora, and it stands before the verb: «电影七点开始 diànyǐng qī diǎn kāishǐ»; «了 le» at the end of the sentence, first step: something is new now: «现在几点了？ Xiànzài jǐ diǎn le?» = che ore si sono fatte?, «我听见……了 wǒ tīngjiàn…… le» = ho sentito, eccolo; «来 lái» towards the speaker, «去 qù» away from him; «十分钟 shí fēnzhōng» = ten minutes long, against «十分 shífēn» on the clock.
- Words: 喂 wèi = pronto?; 现在 xiànzài = adesso; 点 diǎn = ora (dell'orologio); 半 bàn = mezzo, e mezza; 电影 diànyǐng (部) = film; 开始 kāishǐ = cominciare; 电影院 diànyǐngyuàn (家、座) = cinema; 来 lái = venire; 出租车 chūzūchē (辆) = taxi; 十 shí = dieci; 分钟 fēnzhōng = minuto; 听见 tīngjiàn = sentire; 狗 gǒu (只、条) = cane.
- Notes: «喂 wèi» on the phone is said wéi, rising, though the dictionary has a fourth tone: the pinyin gives the dictionary's; «我在路上 wǒ zài lùshang» = sto arrivando, the most famous white lie; «电影 diànyǐng» = "ombre elettriche"; two o'clock is «两点 liǎng diǎn» (lesson 20).
- Sounds: «点 diǎn» again -ian; ch, z, ch in «出租车 chūzūchē», three syllables, one breath and one not; «影 yǐng», «钟 zhōng» -ng.
- Characters: «电 diàn» was a flash of lightning under the rain (forma tradizionale 電): from there everything electric: «电影 diànyǐng», 电视, 电话.
- Culture: China has one official time for the whole country; the evening film is watched after dinner, and dinner is early, about six.
- Refs: 15 («怎么 zěnme», «路 lù»), 6 («在 zài»), 13 (-ian).

### 17 · A1 · 10 lines · ~67 characters · 下雨了！ Xià yǔ le! (Piove!)
- Scene: The entrance of an office block, evening, a sudden shower: he has an umbrella; the only question is where.
- Voices: f (without an umbrella) and m (well equipped): m ends.
- Dialogue: «外边下雨了！真冷！» «没关系，我有伞，很大！» «太好了！你的伞在哪儿？» «在我的包里。» «那你的包在哪儿？» «包在车里。» «车呢？» «我今天坐地铁，车在家。» «那我们没有伞。» «你看，不下了！我们回家吧！»
- Last line: «你看，不下了！我们回家吧！ Nǐ kàn, bú xià le! Wǒmen huí jiā ba!» = Guarda, ha smesso! Andiamo a casa!
- Grammar: explained: «了 le» at the end = the situation has changed: «下雨了 xià yǔ le» = piove (prima no), «不下了 bú xià le» = non piove più, «没有了 méiyǒu le» = non ce n'è più; it is no past tense: «下雨了 xià yǔ le» is now; «吧 ba» after what we could do together = dai, su: «回家吧！ Huí jiā ba!»; place words after the noun: «包里 bāo li», «车里 chē li» = nella borsa, in macchina, with «在 zài» before; «回 huí» = tornare a.
- Words: 外边 wàibian = fuori; 下雨 xià yǔ = piovere; 雨 yǔ = pioggia; 冷 lěng = freddo; 没关系 méi guānxi = non fa niente; 伞 sǎn (把) = ombrello; 包 bāo (个) = borsa; 里 lǐ = dentro; 今天 jīntiān = oggi; 看 kàn = guardare, leggere; 回家 huí jiā = tornare a casa.
- Notes: «下雨 xià yǔ» = "scende pioggia": the rain comes after the verb; «没关系 méi guānxi» answers «对不起 duìbuqǐ» and calms; «包 bāo» the bag and the «包 bāo» of «包子 bāozi»: to wrap; «太……了 tài…… le» again.
- Sounds: ü in «雨 yǔ», written u after y: lips round, tongue as for i; the second ü of the course comes in 20 with its dots; «伞 sǎn» sǎn against «三 sān» sān: only the tone.
- Characters: «雨 yǔ» is a drawing: sky and drops; «伞 sǎn» too; «冷 lěng» has two drops of ice (冫), «洗 xǐ» three of water (氵).
- Culture: none.
- Refs: 16 («了 le»), 6 («在 zài»), 15 («明天 míngtiān» before the verb).

### 18 · A1 · 10 lines · ~71 characters · 您贵姓？ Nín guìxìng? (Come si chiama, scusi?)
- Scene: The phone of a hairdresser's: a girl takes bookings; the customer does not want a haircut.
- Voices: f (at the reception) and m (a gentleman): m ends.
- Dialogue: «您好！您贵姓？» «我姓王。» «王先生，您叫什么名字？» «王大明。» «您什么时候来？» «我不来。我找一个人，她也姓王。» «我们有三个小王。您找哪个？» «请告诉她，今天是她妈妈的生日。» «……爸爸？» «你什么时候回家？»
- Last line: «你什么时候回家？ Nǐ shénme shíhou huí jiā?» = Quand'è che torni a casa?
- Grammar: explained: «您 nín», the polite tu, for one person: the verb is the same; Italian Lei; «您贵姓？ Nín guìxìng?» asks for the surname, «叫什么名字？ Jiào shénme míngzi?» for the name: «姓 xìng» and «叫 jiào» are verbs, with no «是 shì»; surname first, then the name, then the title: «王先生 Wáng xiānsheng»; «什么时候 shénme shíhou» = quando, before the verb; «哪个 nǎge» = quale; «告诉 gàosu» + person + thing said, with no "a" and no "che".
- Words: 您 nín = Lei (cortesia); 贵姓 guìxìng = cognome (nella domanda); 姓 xìng = chiamarsi di cognome; 先生 xiānsheng (位) = signore; 叫 jiào = chiamarsi; 名字 míngzi (个) = nome; 什么时候 shénme shíhou = quando; 找 zhǎo = cercare; 哪 nǎ = quale; 告诉 gàosu = dire a, informare; 生日 shēngrì (个) = compleanno.
- Notes: «贵 guì» = prezioso, caro: "il Suo prezioso cognome"; the answer never has it: «我姓王 wǒ xìng Wáng»; «先生 xiānsheng» is also marito in polite speech; about a hundred surnames cover most of the Chinese (to check with a source), 王, 李, 张 first; «你 nǐ» of the father after the «您 nín» of the daughter.
- Sounds: -ing of «姓 xìng», «名 míng», «明 míng» against -in; zh and sh with ao, ei, i; «告诉 gàosu», «名字 míngzi»: neutral ends.
- Characters: «您 nín» = «你 nǐ» on a heart (心); «姓 xìng» = 女 + 生: born of a woman, in the old explanation; «找 zhǎo» and «我 wǒ» look alike, one stroke apart (a memory aid).
- Culture: the name: one syllable of surname, one or two of name; why there are three 小王 in a shop; «先生 xiānsheng» and «女士 nǚshì» in shops and offices.
- Refs: 15 («小王 Xiǎo Wáng»), 12 («的 de»), 1 («你好 nǐ hǎo» beside «您好 nín hǎo»).

### 19 · A1 · 12 lines · ~82 characters · 谁吃了我的蛋糕？ Shéi chīle wǒ de dàngāo? (Chi ha mangiato la mia torta?)
- Scene: The kitchen of an office, a fridge, an empty box: an inquiry between colleagues.
- Voices: f (the owner of the cake) and m (a colleague): m ends.
- Dialogue: «谁吃了我的蛋糕？» «什么蛋糕？» «我昨天买了一个蛋糕，在冰箱里。» «我没看见。» «你没吃吗？» «没吃。你问小李吧。» «他也没吃。他昨天没来。» «真奇怪！» «我的牛奶也没有了！» «我不知道。对不起。» «没关系。你喝咖啡吗？» «喝！那个蛋糕太甜了！»
- Last line: «喝！那个蛋糕太甜了！ Hē! Nàge dàngāo tài tián le!» = Sì! Quella torta era troppo dolce!
- Grammar: explained: «了 le» right after the verb = the action is done: «我买了一个蛋糕 wǒ mǎile yí ge dàngāo» = ho comprato una torta; its negation is «没 méi» + verb and no «了 le»: «我没吃 wǒ méi chī», never «我没吃了», never «我不吃了» (= I will not eat any more); «不 bù» denies now, habit and will, «没 méi» denies what happened; the question «你吃了吗？ Nǐ chī le ma?», «你没吃吗？ Nǐ méi chī ma?»; with «是 shì», «在 zài», «有 yǒu», «想 xiǎng» and the adjectives no «了 le» for the past: «昨天很冷 zuótiān hěn lěng» = ieri faceva freddo: «了 le» is no past tense.
- Words: 蛋糕 dàngāo (个、块) = torta; 昨天 zuótiān = ieri; 冰箱 bīngxiāng (个、台) = frigorifero; 看见 kànjiàn = vedere; 问 wèn = chiedere a; 奇怪 qíguài = strano; 甜 tián = dolce.
- Notes: «也没有了 yě méiyǒu le» = è finito anche quello: the «了 le» of 17; «什么蛋糕？ Shénme dàngāo?» = che torta?; «你问小李吧 nǐ wèn Xiǎo Lǐ ba»: «问 wèn» takes the person without "a"; «真奇怪 zhēn qíguài»; the slip: nobody had told him it was sweet.
- Sounds: «昨 zuó» z-uo, «奇 qí» q-i, «怪 guài» guai; «箱 xiāng» = xiang, i-a-ng, against -ian of «面 miàn».
- Characters: «问 wèn» = a mouth (口) in a door (门), which gives the sound; «甜 tián» = lingua (舌) + dolce (甘); «冰 bīng», «冷 lěng» with the ice.
- Culture: cakes with cream and fruit from bakeries on every corner; "not too sweet" (不太甜) is the highest praise for a dessert.
- Refs: 17 («了 le» at the end), 5 («没有 méiyǒu»), 12 («太……了 tài…… le»).

### 20 · A1 · 10 lines · ~86 characters · 男孩儿还是女孩儿？ Nánháir háishi nǚháir? (Maschio o femmina?)
- Scene: A park path: an elderly lady without her glasses bends over a pushchair with its hood down.
- Voices: f (an elderly lady) and m (the young man with the pushchair): m ends.
- Dialogue: «真可爱！是男孩儿还是女孩儿？» «女孩儿。» «她几岁了？» «两岁。您也有孩子吗？» «我有两个儿子，一个二十五岁，一个二十二岁。» «他们都工作了吗？» «大的工作了，小的上大学。她叫什么名字？» «她叫豆豆。» «豆豆，你好！她会说话吗？» «不会。她是狗！»
- Last line: «不会。她是狗！ Bú huì. Tā shì gǒu!» = No. È un cane!
- Grammar: explained: «……还是……？ …… háishi……?» = ... o ...?, in a question; the two words for due: «两 liǎng» before a measure word («两个 liǎng ge», «两岁 liǎng suì», «两点 liǎng diǎn»), «二 èr» when counting and in bigger numbers («二十二 èrshí'èr»); the numbers 11–99: «十五 shíwǔ», «二十 èrshí», «二十五 èrshíwǔ» = "due dieci cinque"; age: number + «岁 suì», no "avere" and no «是 shì», and «了 le» because one gets there: «她几岁了？ Tā jǐ suì le?»; «男 nán», «女 nǚ» before a noun.
- Words: 可爱 kě'ài = carino, adorabile; 他们 tāmen = loro; 男孩儿 nánháir (个) = bambino, ragazzo; 女孩儿 nǚháir (个) = bambina, ragazza; 还是 háishi = o, oppure; 岁 suì = anni (di età); 两 liǎng = due; 孩子 háizi (个) = figlio, bambino; 儿子 érzi (个) = figlio maschio; 工作 gōngzuò (个、份) = lavorare, lavoro; 大学 dàxué (所、个) = università; 上大学 shàng dàxué = fare l'università; 说话 shuōhuà = parlare.
- Notes: «几岁 jǐ suì» for a small child; for an adult «多大 duō dà» (later); «大的 dà de», «小的 xiǎo de» = il grande, il piccolo: «的 de» without its noun; «儿子 érzi» and «女儿 nǚ'ér» = figlio, figlia; dogs with a child's name and a pushchair are an everyday sight.
- Sounds: ü with its dots in «女 nǚ»; after j, q, x, y the dots fall: «学 xué» = xüe; «岁 suì» = su-ei; «孩儿 háir» becomes háir, one syllable.
- Characters: «男 nán» = 田 campo + 力 forza; «孩 hái», «学 xué», «子 zi»: the child in three words.
- Culture: pets in China: pushchairs, clothes, birthday cakes for dogs; more pets than small children in the cities, some forecasts say (to check with a source, or leave out).
- Refs: 10 (measure word), 16 (the clock), 13 («会 huì»).

### 21 · A1 · revision · 10 lines · ~79 characters · 复习 Fùxí (Ripasso)
- Scene: The meeting point of a railway station: he has come to pick up a professor he has never seen; she carries a big bag and a small dog.
- Voices: m (with a sign in his hand) and f (a lady with a dog): f ends.
- Dialogue: «您好！您是王老师吗？» «我姓王。您找我吗？» «太好了！我姓李。我开车来了。» «谢谢！你的车在哪儿？» «在外边。外边下雨了，您有伞吗？» «没有。» «没关系，我有。您喝不喝咖啡？» «不喝了，我很累。大学在哪儿？» «大学？» «你不是出租车吗？»
- Last line: «你不是出租车吗？ Nǐ bú shì chūzūchē ma?» = Ma Lei non è un taxi?
- Sections: 1 «了 le» in two places: at the end (something changes) and after the verb (something is done), with «没 méi» and «不 bù» (table with the Italian passato prossimo, imperfetto and presente); 2 where the time and the place stand: subject, time, place, verb, object (table of positions, against the Italian order); 3 the numbers to 99, «两 liǎng» and «二 èr» (table); 4 the clock (table: 点, 半, 分, 分钟); 5 today, yesterday, tomorrow, every day; 6 the question words met, all in the place of the answer: 什么, 谁, 哪儿, 哪个, 几, 怎么, 什么时候 (table); 7 surname, name, title, «您 nín»; 8 sounds: ü and u, the i of zh, ch, sh, r, z, c, s, the -r at the end.
- Refs: 15–20, 6, 12.
- Pinyin by hand: «太好了！我姓李。我开车来了。 Tài hǎo le! Wǒ xìng Lǐ. Wǒ kāichē lái le.»

## Week 4

### 22 · A1 · 13 lines · ~84 characters · 是在网上买的 Shì zài wǎng shang mǎi de (L'ho comprato su internet)
- Scene: A tram stop: two people discover that they carry the same black bag.
- Voices: f (who asks) and m (proud of his bag): f ends.
- Dialogue: «你的包好看极了！» «谢谢！是新的。» «是在哪儿买的？» «在网上买的。» «什么时候买的？» «上个星期买的，昨天刚到。» «多少钱？» «八百块。很便宜吧？» «真巧！我上个月也买了一个！» «什么颜色的？» «也是黑的，也是在网上买的。» «你的多少钱？» «八十块！»
- Last line: «八十块！ Bāshí kuài!» = Ottanta yuan!
- Grammar: explained: «是……的 shì…… de» around when, where, how, with whom of a thing already done: «是在哪儿买的？ Shì zài nǎr mǎi de?» = dov'è che l'hai comprato?; «是 shì» may fall, «的 de» not; it is not «了»: «我买了一个包 wǒ mǎile yí ge bāo» tells the fact, «是昨天买的 shì zuótiān mǎi de» asks or tells its circumstances; «极了 jí le» after an adjective = -issimo; «上个星期 shàng ge xīngqī», «上个月 shàng ge yuè» = the last one ("sopra"), «下个 xià ge» = the next one ("sotto"); hundreds: «八百 bābǎi»; «刚 gāng» = appena, before the verb.
- Words: 极了 jí le = estremamente (after the adjective); 网上 wǎng shang = su internet; 买 mǎi = comprare; 星期 xīngqī (个) = settimana; 刚 gāng = appena; 到 dào = arrivare; 多少 duōshao = quanto (over ten); 钱 qián = denaro; 百 bǎi = cento; 块 kuài = yuan (parlato); 便宜 piányi = a buon mercato; 巧 qiǎo = che coincidenza; 月 yuè (个) = mese; 颜色 yánsè (种、个) = colore.
- Notes: «多少钱？ Duōshao qián?» = quanto costa?, no verb; «块 kuài» in speech, 元 on labels; «到 dào» = arrivare: «昨天刚到 zuótiān gāng dào»; «几 jǐ» up to ten or so, «多少 duōshao» for the rest; «真巧！ Zhēn qiǎo!»; numbers of price: «八十 bāshí», «八百 bābǎi».
- Sounds: «便宜 piányi» is piányi, while «方便 fāngbiàn» (13) is fāngbiàn: one character, two readings; q in «钱 qián», «期 qī», «巧 qiǎo»; the third tone low in «买 mǎi», «百 bǎi».
- Characters: «网 wǎng» is a net, drawn with its knots; «钱 qián» has the metal sign 钅.
- Culture: shopping by phone, and the great discount days (11 November, 18 June): to check with a source.
- Refs: 19 («了 le» after the verb), 12 («黑的 hēi de»), 6 («在 zài» + place).

### 23 · A1 · 12 lines · ~93 characters · 手机没电了 Shǒujī méi diàn le (Il telefono è scarico)
- Scene: A stall of savoury pancakes at a street corner: an Italian tourist on his last morning has no battery and only a big note.
- Voices: f (the stallholder) and m (an Italian): m ends.
- Dialogue: «早！您要几个煎饼？» «两个煎饼，一杯豆浆。» «好，十八块。用手机付吧。» «手机没电了。我用现金付，行吗？» «行。您有零钱吗？» «没有，我只有一张一百的。» «一百？我没有零钱给您。» «那怎么办？» «没关系，您先吃。明天给我钱。» «您人真好！可是……» «可是什么？» «我明天回意大利！»
- Last line: «我明天回意大利！ Wǒ míngtiān huí Yìdàlì!» = Domani torno in Italia!
- Grammar: explained: more measure words: «杯 bēi» for what is drunk, «张 zhāng» for flat things (banknote, ticket, table), «把 bǎ», «件 jiàn», «本 běn», «条 tiáo» in the note; «用 yòng» + thing + verb = con: the means comes before the action: «用手机付 yòng shǒujī fù», never «付用手机»; «给 gěi» = dare, person first, then the thing: «给我钱 gěi wǒ qián»; «没……了 méi…… le» = non ... più («没电了 méi diàn le»); «只 zhǐ» = soltanto, before the verb.
- Words: 早 zǎo = buongiorno (al mattino), presto; 煎饼 jiānbǐng (个、张) = crêpe salata; 杯 bēi = bicchiere, tazza (measure word); 付 fù = pagare; 电 diàn = elettricità, batteria; 现金 xiànjīn = contanti; 行 xíng = va bene; 零钱 língqián = spiccioli; 只 zhǐ = soltanto; 张 zhāng = measure word of flat things; 给 gěi = dare; 怎么办 zěnme bàn = come si fa?; 先 xiān = prima; 可是 kěshì = ma.
- Notes: «行吗？ Xíng ma?» «行 xíng» = va bene?, va bene; «一张一百的 yì zhāng yìbǎi de» = un biglietto da cento: the noun has fallen; «您人真好！ Nín rén zhēn hǎo!»; «煎饼 jiānbǐng» with egg, spring onion and sauce, folded; «找 zhǎo» also means to give change (in 18: cercare).
- Sounds: j of «煎 jiān», «金 jīn» against q of «钱 qián»; «只 zhǐ» here low third (soltanto), while «只 zhǐ» first tone is a measure word (animals): say it with the lesson's own word.
- Characters: «早 zǎo» is the sun (日) over a cross (a memory aid); «给 gěi», «现 xiàn»: as wholes; «煎 jiān» has fire below (灬), like «热 rè».
- Culture: street sellers with two printed codes, WeChat and Alipay; cash is legal and must be taken, but few people carry it; visitors can link a foreign card to the apps (to check with a source).
- Refs: 10 (measure word), 17 («了 le» of change), 5 («用 yòng», «手机 shǒujī»).

### 24 · A1 · 12 lines · ~102 characters · 你星期几有时间？ Nǐ xīngqījǐ yǒu shíjiān? (Che giorno sei libero?)
- Scene: A café: two old friends who never find a day.
- Voices: f and m (two friends): m ends.
- Dialogue: «好久不见！我们一起吃饭吧！» «好！你星期几有时间？» «星期一可以吗？» «星期一我加班。星期三呢？» «星期三我跟妈妈去看医生。» «周末呢？» «周末我跟朋友去看房子。» «房子？你要搬家吗？» «不搬，只是看看。» «那我们什么时候可以见面？» «我想想……今天呢？» «今天？我们现在就在一起喝咖啡！»
- Last line: «今天？我们现在就在一起喝咖啡！ Jīntiān? Wǒmen xiànzài jiù zài yìqǐ hē kāfēi!» = Oggi? Ma il caffè insieme lo stiamo già prendendo adesso!
- Grammar: explained: the days: «星期 xīngqī» + number («星期一 xīngqīyī» = lunedì, «星期六 xīngqīliù» = sabato), Sunday «星期天 xīngqītiān», «星期日 xīngqīrì»; «跟 gēn» + person (+ «一起 yìqǐ») before the verb = con: «我跟妈妈去 wǒ gēn māma qù», never «我去跟妈妈»; «可以 kěyǐ» = si può, va bene; the verb said twice, «看看 kànkan», «想想 xiǎngxiǎng» = dare un'occhiata, pensarci un attimo: short and light, the second one neutral; «就 jiù» = proprio.
- Words: 好久 hǎojiǔ = tanto tempo; 见面 jiànmiàn = vedersi; 一起 yìqǐ = insieme; 星期一 xīngqīyī = lunedì; 时间 shíjiān = tempo; 可以 kěyǐ = potere, essere permesso; 加班 jiābān = fare gli straordinari; 跟 gēn = con; 看医生 kàn yīshēng = andare dal medico; 医生 yīshēng (个、位) = medico; 周末 zhōumò (个) = fine settimana; 朋友 péngyou (个、位) = amico, amica; 房子 fángzi (套、个) = casa, appartamento; 搬家 bānjiā = traslocare; 就 jiù = proprio.
- Notes: «好久不见！ Hǎojiǔ bújiàn!» = da quanto tempo!; "lunedì" without "di" or "il"; «要 yào» here = stare per, avere intenzione; «看房子 kàn fángzi»; «只是 zhǐshì» = solo; «周一 zhōuyī», «周末 zhōumò»: «周 zhōu» = week in writing and in speech.
- Sounds: neutral tones: «朋友 péngyou», «房子 fángzi», «看看 kànkan»; «间 jiān» = jian, -ian again; «医 yī» = i, first tone, high.
- Characters: «朋 péng» is two 月 side by side, as two friends (a memory aid); «间 jiān»: the sun (日) that comes in through the door (门), beside «问 wèn» (19).
- Culture: work on Saturdays, and the habit of moving one long working week next to a long holiday (调休): to check with a source.
- Refs: 16 (the hour before the verb), 18 («什么时候 shénme shíhou»), 17 («……吧！ …… ba!»).

### 25 · A1 · 11 lines · ~103 characters · 往左还是往右？ Wǎng zuǒ háishi wǎng yòu? (A sinistra o a destra?)
- Scene: A taxi in Beijing: the passenger trusts the phone, the driver trusts himself.
- Voices: m (the driver) and f (the passenger): m ends.
- Dialogue: «您好！您去哪儿？» «去火车站。从这儿到火车站远吗？» «不远，二十分钟。» «手机说，先往右拐，再过一座桥。» «不用看手机。我是北京人，我认识路。» «可是前边很堵……» «没关系，先往左拐，再往右拐，从小路走。» «前边好像没有路了。» «前边有一座桥。» «桥？我只看见水，没看见桥。» «真奇怪！去年还有！»
- Last line: «真奇怪！去年还有！ Zhēn qíguài! Qùnián hái yǒu!» = Strano! L'anno scorso c'era ancora!
- Grammar: explained: «从……到…… cóng…… dào……» = da ... a ..., for places and hours: «从这儿到火车站 cóng zhèr dào huǒchēzhàn»; «往 wǎng» + direction + verb = verso: «往左拐 wǎng zuǒ guǎi»; «先……再…… xiān…… zài……» = prima ... poi ..., both before their verbs; the place words with «边 biān»: «前边 qiánbian», «后边 hòubian», «左边 zuǒbian», «右边 yòubian», «旁边 pángbiān»; «有 yǒu» with a place in front = c'è: «前边有一座桥 qiánbian yǒu yí zuò qiáo»; «还 hái» = ancora.
- Words: 火车站 huǒchēzhàn (个、座) = stazione; 说 shuō = dire; 从 cóng = da; 到 dào = a, fino a; 远 yuǎn = lontano; 往 wǎng = verso; 右 yòu = destra; 拐 guǎi = girare; 再 zài = poi, di nuovo; 过 guò = passare; 座 zuò = measure word of bridges, hills, big buildings; 桥 qiáo (座) = ponte; 北京 Běijīng = Pechino; 前边 qiánbian = davanti; 堵 dǔ = intasato; 左 zuǒ = sinistra; 好像 hǎoxiàng = sembra che; 水 shuǐ = acqua; 去年 qùnián = l'anno scorso; 还 hái = ancora.
- Notes: «不用看手机 búyòng kàn shǒujī»: «不用 búyòng» + verb = non serve; «我认识路 wǒ rènshi lù» = la strada la so: «认识 rènshi» also for roads; «堵 dǔ» alone = c'è traffico; «再见 zàijiàn» explained at last: "di nuovo" + "vedersi"; «小路 xiǎolù» = stradina.
- Sounds: zuǒ and yòu, «左 zuǒ» with z = ts without breath; «远 yuǎn» = yuan, said üen; «水 shuǐ», «堵 dǔ» low.
- Characters: «左 zuǒ» and «右 yòu» share the hand on top: one holds a tool (工), the other goes with the mouth (口); «过 guò», «远 yuǎn», «这 zhè» have the walking sign 辶.
- Culture: taxis and cars called by phone (the app shows plate, colour, price): most people call them so.
- Refs: 15 («坐 zuò», «路 lù»), 16 («分钟 fēnzhōng»), 20 («还是 háishi»).

### 26 · A2 · 13 lines · ~102 characters · 你吃过臭豆腐吗？ Nǐ chīguo chòudòufu ma? (Hai mai mangiato il tofu puzzolente?)
- Scene: A night market in Changsha: a visitor stands before a black, smoking pan; his friend pushes him forward.
- Voices: f (who recommends) and m (a visitor): f ends.
- Dialogue: «你闻，这是什么？» «真臭！是什么？» «这是臭豆腐，长沙人都爱吃。你吃过吗？» «没吃过。我第一次来长沙。» «那你一定要尝尝！好吃极了！» «这么臭，怎么吃？» «很臭，可是很香！» «你常常吃吗？» «快关门了，快去买吧！» «好，我买一块。你也要一块吗？» «不，你先吃。» «你不吃？你吃过几次？» «我没吃过。你先吃！»
- Last line: «我没吃过。你先吃！ Wǒ méi chīguo. Nǐ xiān chī!» = Io non l'ho mai mangiato. Prima tu!
- Grammar: explained: «过 guò» right after the verb = l'ho già fatto almeno una volta nella vita: «吃过 chīguo», «去过 qùguo»; negation «没……过 méi…… guò» = mai; no Italian tense: «你去过中国吗？ Nǐ qùguo Zhōngguó ma?» = sei mai stato in Cina?, against «你去中国了吗？ Nǐ qù Zhōngguó le ma?»; «次 cì» = volta, with the number after the verb: «吃过几次 chīguo jǐ cì»; «第 dì» + number = primo, secondo: «第一次 dì yī cì»; «快……了 kuài…… le» = sta per: «快关门了 kuài guānmén le»; «这么 zhème» + adjective = così.
- Words: 闻 wén = annusare; 臭 chòu = puzzolente; 长沙 Chángshā = Changsha; 豆腐 dòufu (块) = tofu; 过 guò = (experience); 第一 dì yī = primo; 次 cì = volta; 一定 yídìng = di sicuro; 尝 cháng = assaggiare; 这么 zhème = così; 香 xiāng = profumato, saporito; 常常 chángcháng = spesso; 关门 guānmén = chiudere.
- Notes: «尝尝 chángchang», «看看 kànkan»: light doubling (24); «香 xiāng» for smells and tastes; «怎么吃？ Zěnme chī?» = come si fa a mangiarlo?; «快 kuài» twice: "presto!" and "sta per"; «要 yào» = devi.
- Sounds: «臭 chòu» chòu, «尝 cháng» cháng, «常 cháng» cháng: ch with breath against zh; «长 cháng» is cháng (long) in the town's name, and will be zhǎng in another word.
- Characters: «臭 chòu» = 自, the old drawing of a nose, over a dog (犬): the dog's nose; «闻 wén» = an ear (耳) in a door (门), which gives the sound: first to hear, then to smell.
- Culture: 臭豆腐: tofu kept in brine, fried; black in Changsha, golden elsewhere (to check with a source); night markets.
- Aside: a quarter of the course done: from here you enter level A2.
- Refs: 19 («没 méi»), 17 («了 le»), 24 («看看 kànkan»).

### 27 · A2 · 12 lines · ~107 characters · 你唱得真好！ Nǐ chàng de zhēn hǎo! (Canti proprio bene!)
- Scene: A karaoke room: she comes back from the corridor and hears a wonderful voice; he has a microphone in his hand.
- Voices: f and m (colleagues): m ends.
- Dialogue: «你的声音真好听，唱得真好！» «哪里哪里，唱得不好。» «你常常练习吧？» «没有时间，我工作太忙。» «你的英语也说得很好，像美国人！» «你太客气了。» «你是在哪儿学的英语？» «在大学学的，可是忘了很多。» «这首歌这么快，你怎么唱得这么好？» «对不起，我没唱。» «那是谁唱的？唱得真好！» «是原唱！我没关！»
- Last line: «是原唱！我没关！ Shì yuánchàng! Wǒ méi guān!» = È la voce del disco! Non l'ho spenta!
- Grammar: explained: verb + «得 de» + how: «唱得很好 chàng de hěn hǎo» = canta bene, for the way a thing is done or how it turns out; the «得 de» is neutral and glued to the verb, the judgement comes last, with «很 hěn», «真 zhēn», «不 bù»: «唱得不好 chàng de bù hǎo»; with an object the verb is said twice or the object goes first: «他说英语说得很好 tā shuō Yīngyǔ shuō de hěn hǎo», «英语说得很好 Yīngyǔ shuō de hěn hǎo»; never «很好唱» for "canta bene".
- Words: 首 shǒu = measure word of songs and poems; 声音 shēngyīn (个) = voce, suono; 得 de = (links a verb to how it is done); 练习 liànxí = esercitarsi; 英语 Yīngyǔ = lingua inglese; 像 xiàng = assomigliare a; 美国 Měiguó = Stati Uniti; 客气 kèqi = cerimonioso, gentile; 忘 wàng = dimenticare; 原唱 yuánchàng = la voce originale della canzone; 关 guān = spegnere, chiudere; 哪里 nǎlǐ = ma no!, dove.
- Notes: «哪里哪里 nǎli nǎli» = ma no, si figuri: the classic modest answer, today often just «谢谢 xièxie»; «不客气 bú kèqi» = di niente; «你是在哪儿学的英语？ Nǐ shì zài nǎr xué de Yīngyǔ?»: the object after «的 de» (22); «忘了 wàng le»; the original voice of the song can be switched off in the menu.
- Sounds: «声 shēng» sheng, «唱 chàng» chang, «像 xiàng» xiang: three open -ng; «得 de» said de.
- Characters: «忘 wàng» and «忙 máng» are the same two parts, 亡 and the heart, one below (心), one at the side (忄).
- Culture: KTV: a private room by the hour, fruit, friends; nobody listens too hard.
- Refs: 9 («唱歌 chànggē»), 22 («是……的 shì…… de»), 26 («常常 chángcháng»).

### 28 · A2 · revision · 12 lines · ~104 characters · 复习 Fùxí (Ripasso)
- Scene: A shiny new car on the way to the station: she admires, he drives.
- Voices: f (the passenger) and m (the driver): m ends.
- Dialogue: «你的车真漂亮！是新的吧？» «是，上个星期刚买的。便宜极了！» «你开得真快……» «谢谢！我们先往左拐，再往右拐，很快就到。» «可是手机说先往右拐。» «你看手机，我看路！» «前边有人！你没看见吗？» «看见了，看见了！» «你是在哪儿学的开车？» «在网上学的。» «在网上？那你开过几次车？» «今天是第一次！»
- Last line: «今天是第一次！ Jīntiān shì dì yī cì!» = Oggi è la prima!
- Sections: 1 the past in Chinese, four tools: «了 le», «过 guò», «是……的 shì…… de», a time word alone (table with the Italian for each); 2 their negations: «没买 méi mǎi», «没买过 méi mǎiguo», «不是昨天买的 bú shì zuótiān mǎi de»; 3 «得 de» after the verb, with and without an object (table); 4 before the verb: «从 cóng», «往 wǎng», «到 dào», «跟 gēn», «用 yòng», «在 zài» + word (table with the Italian prepositions: they never go to the end); 5 the week and «上个 shàng ge», «下个 xià ge» (table); 6 the measure words met: 个, 双, 杯, 张, 块, 座 (table, with a noun each); 7 «先……再…… xiān…… zài……», «快……了 kuài…… le», «刚 gāng»; 8 money: 块 and 元, how a price is said; «开 kāi» = guidare; 9 the tone of «一 yī» and «不 bù» in one table.
- Refs: 22–27, 19.

## Week 5

### 29 · A2 · 12 lines · ~108 characters · 有点儿大 Yǒudiǎnr dà (Un po' grande)
- Scene: A video call from a department store: a mother holds up a coat for her son.
- Voices: f (the mother) and m (the son): m ends.
- Dialogue: «儿子，妈妈给你买了一件大衣！» «妈，我的衣服太多了。» «冬天快到了。你那儿冷不冷？» «有点儿冷。» «你看，蓝的，又轻又暖和！你穿一定好看！» «颜色不错，可是有点儿大。» «那我给你换一件小一点儿的。» «小的有点儿短吧？» «那就买大的。大一点儿好。» «为什么？» «你明年还要长高！» «妈！我今年三十五岁了！»
- Last line: «妈！我今年三十五岁了！ Mā! Wǒ jīnnián sānshíwǔ suì le!» = Mamma! Quest'anno ho compiuto trentacinque anni!
- Grammar: explained: «给 gěi» + person before the verb = a, per: «给你买 gěi nǐ mǎi» = ti compro, compro per te; "un po'" in two ways: «有点儿 yǒudiǎnr» before an adjective, and it is a complaint («有点儿大 yǒudiǎnr dà» = un po' troppo grande), «一点儿 yìdiǎnr» after it, and it compares or asks («小一点儿 xiǎo yìdiǎnr» = un po' più piccolo); «又……又…… yòu…… yòu……» = sia ... sia ..., two adjectives on the same thing; «件 jiàn» for clothes and matters. Seen: «长高 zhǎng gāo» = crescere (zhǎng, not cháng).
- Words: 件 jiàn = measure word of clothes and matters; 大衣 dàyī (件) = cappotto; 衣服 yīfu (件) = vestito; 冬天 dōngtiān (个) = inverno; 蓝 lán = blu; 又 yòu = e anche, di nuovo; 轻 qīng = leggero; 暖和 nuǎnhuo = caldo, che tiene caldo; 穿 chuān = indossare; 不错 búcuò = niente male; 换 huàn = cambiare; 短 duǎn = corto; 为什么 wèi shénme = perché; 明年 míngnián = l'anno prossimo; 长高 zhǎnggāo = crescere in altezza; 今年 jīnnián = quest'anno; 高 gāo = alto.
- Notes: «你那儿 nǐ nàr» = lì da te: «那儿 nàr» after a person makes a place; «不错 búcuò» = "non sbagliato": high praise; «妈 mā» alone for a grown-up son; «冬天 dōngtiān», and the other three seasons in the note; «冷 lěng» of weather (17) against «凉 liáng».
- Sounds: «长 zhǎng» here is no cháng; «穿 chuān» = chuan, «短 duǎn» duan, «换 huàn», «暖 nuǎn»: -uan with an open a; «件 jiàn» falling.
- Characters: «衣 yī» and its form at the side 衤: two dots, against 礻 with one.
- Culture: winter: the padded coat (羽绒服), long underwear (秋裤) and the mothers who ask about it: a standing joke.
- Refs: 13 («一点儿 yìdiǎnr»), 20 («岁 suì»), 23 («给 gěi»).

### 30 · A2 · 12 lines · ~109 characters · 作业写了吗？ Zuòyè xiě le ma? (Hai fatto i compiti?)
- Scene: A phone call at nine in the evening: a mother still at the office and her small son at home.
- Voices: f (the mother) and m (the child): m ends.
- Dialogue: «喂，宝宝！妈妈还在公司。晚饭吃了吗？» «吃了，爸爸做的，不好吃。» «作业写了吗？» «语文已经写了，数学还没写。» «钢琴练了吗？老师说你要每天练。» «练了，练得很好！» «牙刷了吗？» «我刷了，可是爸爸还没刷。» «这么晚了，爸爸还没睡觉吗？» «没有，他在我的房间里。» «他在你的房间里做什么？» «做我的数学作业！»
- Last line: «做我的数学作业！ Zuò wǒ de shùxué zuòyè!» = I miei compiti di matematica!
- Grammar: explained: the thing one talks about goes first, then the question: «作业写了吗？ Zuòyè xiě le ma?» = i compiti, li hai fatti?, as Italian does in speech, but with no "li"; «还没 hái méi» + verb (+ «呢 ne») = non ancora; «已经……了 yǐjīng…… le» = già; «还在 hái zài» = è ancora a; the days of a small life: morning, noon, evening: «早上 zǎoshang», «中午 zhōngwǔ», «晚上 wǎnshang»; «晚饭 wǎnfàn» and the other meals.
- Words: 宝宝 bǎobao (个) = tesoro, bimbo; 晚饭 wǎnfàn (顿) = cena; 作业 zuòyè (份、个) = compiti; 语文 yǔwén = lingua cinese (materia); 已经 yǐjīng = già; 数学 shùxué = matematica; 还没 hái méi = non ancora; 钢琴 gāngqín (架) = pianoforte; 牙 yá (颗) = dente; 刷 shuā = spazzolare; 晚 wǎn = tardi; 睡觉 shuìjiào = dormire; 房间 fángjiān (个、间) = stanza.
- Notes: «老师说你要每天练 lǎoshī shuō nǐ yào měi tiān liàn» = la maestra dice che devi: no "che"; «爸爸做的 bàba zuò de» = l'ha fatta papà («是……的 shì…… de» without «是 shì»); «这么晚了 zhème wǎn le» = è tardissimo ormai; «写作业 xiě zuòyè» against «做作业 zuò zuòyè»: both.
- Sounds: «觉 jiào» is jiào in «睡觉 shuìjiào», and will be jué in another word (32); «数 shù», «刷 shuā», «睡 shuì» sh; «琴 qín» qín, -in.
- Characters: «琴 qín» and «业 yè»: as wholes; «睡 shuì» has the eye (目) that closes; «晚 wǎn» the sun (日).
- Culture: homework, piano, evening lessons; parents who sit beside the child until late; since 2021 the state has cut homework and private lessons (to check with a source).
- Refs: 19 («了 le», «没 méi»), 26 («过 guò» and «了 le»), 27 («得 de»).
- Pinyin by hand: «牙刷了吗？ Yá shuā le ma?»

### 31 · A2 · 12 lines · ~117 characters · 奶奶的腿 Nǎinai de tuǐ (La gamba della nonna)
- Scene: A kitchen, an evening in autumn: a brother and a sister plan a walk in the hills; two forecasts do not agree.
- Voices: m (the brother) and f (the sister): f ends.
- Dialogue: «秋天到了！明天我们去爬山吧！» «明天会下雨吗？» «不会。天气预报说是晴天，二十五度。» «可是奶奶说会下雨。» «奶奶看天气预报了吗？» «没看。因为她腿疼，所以她知道会下雨。» «我听手机的，不听奶奶的腿。» «上个月你也是听手机的。» «上个月怎么了？» «我们都感冒了！» «好吧，那我们听谁的？» «听奶奶的腿！明天在家包饺子！»
- Last line: «听奶奶的腿！明天在家包饺子！ Tīng nǎinai de tuǐ! Míngtiān zài jiā bāo jiǎozi!» = Alla gamba della nonna! Domani a casa a fare i ravioli!
- Grammar: explained: «会 huì» a second time: what will probably happen («会下雨 huì xià yǔ» = pioverà), «不会 bú huì» = no, non succederà; «因为……所以…… yīnwèi…… suǒyǐ……» = siccome ... (allora): both words may stand, the reason comes first; «因为 yīnwèi» alone answers «为什么 wèi shénme»; «听 tīng» + person + «的 de» = dar retta a; body part + «疼 téng» = fa male: «她腿疼 tā tuǐ téng» = le fa male la gamba.
- Words: 秋天 qiūtiān (个) = autunno; 爬山 pá shān = andare in montagna, salire a piedi; 会 huì = succederà che; 天气 tiānqì = tempo (atmosferico); 预报 yùbào = previsione; 晴天 qíngtiān (个) = giornata serena; 度 dù = grado; 奶奶 nǎinai (个、位) = nonna (paterna); 因为 yīnwèi = perché, siccome; 腿 tuǐ (条) = gamba; 疼 téng = far male; 所以 suǒyǐ = quindi; 感冒 gǎnmào = prendere il raffreddore; 包 bāo = avvolgere, fare i ravioli.
- Notes: «是晴天 shì qíngtiān»; «听 tīng» = ascoltare and dar retta; «奶奶 nǎinai» is the father's mother, the mother's is «姥姥 lǎolao» in the north, «外婆 wàipó» in the south; «怎么了？ Zěnme le?» = che è successo?; «包饺子 bāo jiǎozi» = "avvolgere i ravioli".
- Sounds: «晴 qíng» qíng, «请 qǐng» qǐng, «清 qīng» qīng: one family, one sound, four tones; «腿 tuǐ» = tu-ei.
- Characters: the family of 青: «晴 qíng» with the sun, «请 qǐng» with the word (讠), «清 qīng» with water: the left tells the sense, the right the sound.
- Culture: the family makes dumplings together, everybody a task; the forecast of the joints is known in China as in Italy.
- Refs: 13 and 11 («会 huì»), 29 («为什么 wèi shénme»), 17 («下雨 xià yǔ»).

### 32 · A2 · 10 lines · ~114 characters · 他们不知道 Tāmen bù zhīdào (Loro non lo sanno)
- Scene: A corner of a park in Shanghai on a Sunday: parents with sheets of paper look for a wife or a husband for their children.
- Voices: f (the mother of a son) and m (the father of a daughter): m ends.
- Dialogue: «您好！这是您女儿的照片吗？» «对。她二十九岁，在银行工作。» «真漂亮！我儿子是医生，一米八，身体很好。» «太好了！他有房子吗？» «他打算明年买。您觉得怎么样？» «我觉得很合适！他喜欢什么？» «他喜欢做饭，也喜欢弹钢琴。» «好极了！您儿子知道您在这儿吗？» «不知道。我跟他说，我去买菜。» «我跟我女儿说，我去钓鱼！»
- Last line: «我跟我女儿说，我去钓鱼！ Wǒ gēn wǒ nǚ'ér shuō, wǒ qù diàoyú!» = E io a mia figlia ho detto che andavo a pescare!
- Grammar: explained: a whole sentence after «觉得 juéde», «知道 zhīdào», «说 shuō», «听说 tīngshuō», «打算 dǎsuàn», with nothing in between: no "che", no "di", no congiuntivo: «我觉得很合适 wǒ juéde hěn héshì», «您儿子知道您在这儿吗？ Nín érzi zhīdào nín zài zhèr ma?»; «跟……说 gēn…… shuō» = dire a, with the person before the verb and the words as they were said: «我跟他说，我去买菜 wǒ gēn tā shuō, wǒ qù mǎi cài»; «不 bù» goes before «觉得 juéde»: «我不觉得贵 wǒ bù juéde guì» = non mi pare caro; «觉得 juéde» = mi pare, trovo; «喜欢 xǐhuan» + thing or verb.
- Words: 女儿 nǚ'ér (个) = figlia; 照片 zhàopiàn (张) = fotografia; 银行 yínháng (家) = banca; 米 mǐ = metro; 身体 shēntǐ = corpo, salute; 打算 dǎsuàn = avere in programma; 觉得 juéde = trovare, parere; 怎么样 zěnmeyàng = com'è?, che ne dice?; 合适 héshì = adatto; 喜欢 xǐhuan = piacere, amare; 弹 tán = suonare (uno strumento a tasti o a corde); 菜 cài (个、道) = verdura, piatto; 钓鱼 diàoyú = pescare; 鱼 yú (条) = pesce.
- Notes: «一米八 yì mǐ bā» = uno e ottanta; «他有房子吗？ Tā yǒu fángzi ma?»: the question of the flat; «买菜 mǎi cài» = fare la spesa; «喜欢 xǐhuan» takes the person who likes as subject, not like "piacere": «我喜欢做饭 wǒ xǐhuan zuòfàn»; «行 xíng» is háng in «银行 yínháng», xíng in 23.
- Sounds: «觉 jué» here, jiào in 30; «银 yín» yín against «英 yīng» yīng; «鱼 yú» with ü.
- Characters: «鱼 yú» was a drawing: head, scales, tail; «喜 xǐ»; «银 yín» with the metal of «钱 qián».
- Culture: the marriage corner (相亲角) of People's Park in Shanghai: at weekends parents hang up sheets with age, height, job, flat (to check with a source); the children often do not know.
- Refs: 20 (age), 31 («会 huì»), 23 («行 xíng»).

### 33 · A2 · 12 lines · ~118 characters · 一样不一样？ Yíyàng bu yíyàng? (Uguali o diversi?)
- Scene: A phone shop: a customer with an old phone in his hand and an honest saleswoman.
- Voices: m (the customer) and f (the saleswoman): f ends.
- Dialogue: «请问，这个新手机跟旧的有什么不一样？» «新的拍照拍得比较清楚，晚上也行。» «我的也很清楚，我每天拍我的猫。大小呢？» «大小一样。» «重量呢？旧的太重了。» «新的也差不多一样重。» «那快不快？» «跟旧的一样快。» «颜色呢？旧的有蓝的、黑的和白的。» «颜色也一样，可是名字不一样！» «那还有什么不一样？» «价钱！新的贵三千块！»
- Last line: «价钱！新的贵三千块！ Jiàqian! Xīn de guì sānqiān kuài!» = Il prezzo! Quello nuovo costa tremila yuan in più!
- Grammar: explained: «A跟B一样 A gēn B yíyàng» = A è uguale a B, «不一样 bù yíyàng» = diverso; with an adjective «一样 yíyàng» comes before it: «跟旧的一样快 gēn jiù de yíyàng kuài» = veloce come il vecchio; «比较 bǐjiào» + adjective = piuttosto, abbastanza (and it hides a comparison); two adjectives make a noun: «大小 dàxiǎo» = grandezza; «和 hé» = e, only between nouns: never between two sentences or two verbs in a row; thousands: «三千 sānqiān».
- Words: 请问 qǐngwèn = scusi (prima di una domanda); 旧 jiù = vecchio (di cose); 一样 yíyàng = uguale; 拍照 pāizhào = fotografare; 比较 bǐjiào = piuttosto; 清楚 qīngchu = chiaro, nitido; 猫 māo (只) = gatto; 大小 dàxiǎo = grandezza; 重量 zhòngliàng = peso; 重 zhòng = pesante; 差不多 chàbuduō = più o meno; 和 hé = e (fra nomi); 白 bái = bianco; 价钱 jiàqian = prezzo; 千 qiān = mille.
- Notes: «旧 jiù» for things, «老 lǎo» for persons; «差不多 chàbuduō» = "manca non molto": the most useful word in the country; «贵三千块 guì sānqiān kuài» = costa 3000 di più; «请问 qǐngwèn» opens a question to a stranger.
- Sounds: «旧 jiù» = j-iou, «九 jiǔ», «酒 jiǔ», «就 jiù»: one syllable, four tones; «量 liàng» falling here.
- Characters: «旧 jiù» = one stroke and the sun (日), a memory aid; «白 bái» and «百 bǎi» differ by one stroke, like their sounds.
- Culture: none.
- Refs: 24 («跟 gēn»), 22 (money), 27 («得 de»).
- Pinyin by hand: «新的也差不多一样重。 Xīn de yě chàbuduō yíyàng zhòng.»

### 34 · A2 · 11 lines · ~115 characters · 你在听吗？ Nǐ zài tīng ma? (Mi stai ascoltando?)
- Scene: An online meeting on a Friday afternoon: the boss, eleven black squares, and Zhang with his camera off.
- Voices: f (the boss) and m (Zhang): f ends.
- Dialogue: «大家好，我们开会吧。小张，你在听吗？» «在听，在听！» «你怎么没开视频？» «对不起，我家的网络不太好。» «什么声音？你在吃东西吗？» «没有！我在喝水。» «那是什么音乐？» «是邻居，他们正在跳舞呢。» «好。大家觉得这个办法怎么样？小张，你同意吗？» «同意！我觉得这个办法非常好！» «太好了！我们正在说谁星期天加班。谢谢你！»
- Last line: «太好了！我们正在说谁星期天加班。谢谢你！ Tài hǎo le! Wǒmen zhèngzài shuō shéi xīngqītiān jiābān. Xièxie nǐ!» = Benissimo! Stavamo dicendo chi lavora domenica. Grazie!
- Grammar: explained: «在 zài» + verb = stare facendo: «我在喝水 wǒ zài hē shuǐ»; «正在 zhèngzài» = proprio adesso; «呢 ne» at the end adds "ecco, in questo momento"; the negation is «没在 méi zài» or a plain «没有 méiyǒu»; three «在 zài»: essere in, in (a place), stare (facendo); it is of any time: «昨天八点我在开会 zuótiān bā diǎn wǒ zài kāihuì» = ieri alle otto ero in riunione.
- Words: 大家 dàjiā = tutti quanti; 开会 kāihuì = fare una riunione; 视频 shìpín (个、段) = video; 网络 wǎngluò (个) = rete; 不太 bú tài = non molto; 东西 dōngxi (个、件) = cosa, roba; 音乐 yīnyuè = musica; 邻居 línjū (个、位) = vicino di casa; 正在 zhèngzài = stare (facendo); 跳舞 tiàowǔ = ballare; 办法 bànfǎ (个) = metodo, soluzione; 同意 tóngyì = essere d'accordo; 非常 fēicháng = estremamente.
- Notes: «开 kāi» again: open the video, hold a meeting, drive a car; «东西 dōngxi» = cosa, "est-ovest"; «乐 lè» is yuè in «音乐 yīnyuè», lè elsewhere; «你怎么没开视频？ Nǐ zěnme méi kāi shìpín?» = com'è che non hai acceso il video?: «怎么 zěnme» = come mai.
- Sounds: «东西 dōngxi»: dōngxi, neutral xi; «正 zhèng», «听 tīng», «同 tóng» -ng; «视 shì», «是 shì», «十 shí», «事 shì»: one syllable, four words.
- Characters: «听 tīng», «问 wèn», «说 shuō»: ear, mouth, word: what is left of them in the characters; «舞 wǔ» as a whole.
- Culture: 开会: meetings, more meetings, and the voice messages of the boss; «收到 shōudào» = ricevuto, the answer everybody types.
- Refs: 6 («在 zài»), 16 («开始 kāishǐ»), 30 («还在 hái zài»), 24 («加班 jiābān»).

### 35 · A2 · revision · 11 lines · ~105 characters · 复习 Fùxí (Ripasso)
- Scene: The dining car of a train: she is on the phone, he sits down opposite with a big bag and cannot help listening.
- Voices: f (on the phone) and m (a stranger, who thinks she is speaking to him): f ends.
- Dialogue: «喂，你在做什么？» «我？我在看书。» «吃晚饭了吗？» «还没吃，有点儿累。今天开了三个会。» «我觉得你工作太多了！你要早点儿睡觉。» «是啊，可是明天还要加班。» «天气冷了，你要穿那件蓝大衣。» «蓝大衣？您怎么知道我有一件蓝大衣？» «我给你买的啊！» «您是谁？» «对不起，我在跟我儿子打电话呢！»
- Last line: «对不起，我在跟我儿子打电话呢！ Duìbuqǐ, wǒ zài gēn wǒ érzi dǎ diànhuà ne!» = Mi scusi, sto parlando al telefono con mio figlio!
- Sections: 1 «了 le», «过 guò», «着 zhe» not yet, «在 zài»: what is finished, what one has lived, what is going on (table with Italian); 2 «还没 hái méi», «已经 yǐjīng», «刚 gāng», «快……了 kuài…… le» on one line of time (table); 3 «有点儿 yǒudiǎnr» and «一点儿 yìdiǎnr» (table); 4 «会 huì»: know how, will; 5 a sentence inside a sentence without "che" (table: 觉得, 知道, 说, 打算, 喜欢); 6 «给 gěi», «跟 gēn» before the verb; «跟……一样 gēn…… yíyàng»; 7 two readings, two words: 觉, 行, 乐, 长, 便, 得 (table with the lesson of each); 8 the families of characters: 青, and what stands at the left: 讠, 口, 日, 目, 心 and 忄, 钅, 氵, 冫 (table).
- Notes: new words in the dialogue, to name in the opening lines: «看书 kàn shū» = leggere, «书 shū» (measure word «本 běn») = libro, «打电话 dǎ diànhuà» = telefonare, «啊 a» = eh, già.
- Refs: 29–34, 17, 13.

## Week 6

### 36 · A2 · 13 lines · ~115 characters · 多喝热水 Duō hē rèshuǐ (Bevi tanta acqua calda)
- Scene: A doctor's surgery: a patient wants medicine and gets the national remedy.
- Voices: m (the patient) and f (the doctor): m ends.
- Dialogue: «医生，我头疼，嗓子也疼。» «发烧吗？» «昨天晚上三十八度，今天好一点儿了。» «张嘴，我看看。……是感冒，没什么大问题。» «我应该吃什么药？» «不用吃药。你得多休息，多喝热水。» «能喝酒吗？» «当然不能！也不能抽烟。» «那咖啡可以喝吗？» «最好别喝。喝热水！» «我妈妈也这么说：多喝热水！» «你妈妈也是医生吗？» «不是。可是她不要钱！»
- Last line: «不是。可是她不要钱！ Bú shì. Kěshì tā bú yào qián!» = No. Però lei non si fa pagare!
- Grammar: explained: "dovere": «应该 yīnggāi» = sarebbe giusto, dovresti; «得 de» said děi = bisogna, tocca (never denied: the contrary is «不用 búyòng»); "potere": «能 néng» = essere in condizione di, «可以 kěyǐ» = è permesso, «会 huì» = saper fare: «不能 bù néng» forbids; «多 duō» + verb = fare di più: «多喝 duō hē», «多休息 duō xiūxi», and «少 shǎo» the contrary; «最好 zuìhǎo» = è meglio che; «别 bié» + verb = non (fare): «别喝 bié hē».
- Words: 头 tóu = testa; 嗓子 sǎngzi = gola; 发烧 fāshāo = avere la febbre; 晚上 wǎnshang (个) = sera; 张 zhāng = aprire; 嘴 zuǐ (张) = bocca; 问题 wèntí (个) = problema, domanda; 应该 yīnggāi = dovere, essere giusto; 药 yào (种、盒) = medicina; 得 děi = dovere, bisognare; 休息 xiūxi = riposare; 能 néng = potere, essere in grado; 酒 jiǔ (瓶、杯) = alcolico, vino; 当然 dāngrán = certo; 抽烟 chōuyān = fumare; 最好 zuìhǎo = è meglio; 别 bié = non (con un ordine).
- Notes: «多喝热水 duō hē rèshuǐ»: said by mothers, doctors, boyfriends, and laughed at online; «没什么大问题 méi shénme dà wèntí» = niente di grave; «张 zhāng» is the measure word of 23 and here the verb "to open"; «不要钱 bú yào qián» = è gratis.
- Sounds: «得 de» with three readings: de (27), děi here, dé later; «能 néng» néng; «嗓 sǎng», «烧 shāo», «抽 chōu».
- Characters: «休 xiū» = a person (亻) against a tree (木): rest; «疼 téng», «病 bìng»: the sign of illness 疒.
- Culture: hot water: thermos flasks, dispensers in stations, offices and trains; why cold water is thought bad for a sick stomach; at the hospital one registers by phone and pays first (to check with a source).
- Aside: from here the notes on sounds grow rare: your ear works alone.
- Refs: 31 («感冒 gǎnmào», «疼 téng»), 24 («可以 kěyǐ»), 5 («不用 búyòng»), 27 («得 de» de).

### 37 · A2 · 10 lines · ~119 characters · 穿红衣服的人 Chuān hóng yīfu de rén (Quella vestita di rosso)
- Scene: Two phones in a crowded railway station: he has to find someone he has never seen.
- Voices: m (who has come to fetch her) and f (who is waiting): f ends.
- Dialogue: «喂，我到火车站了。你在哪儿？» «我在北口，在一家咖啡店旁边等你呢。» «那儿人太多了，都在等人！你是哪个？» «我是穿红大衣的那个人。» «穿红大衣的有三个！» «我是戴白帽子、背黑包的。» «戴白帽子的也有两个，都背黑包，都在打电话！» «好，那你等一下，看这边。» «我看见一个人正在跳，是小孩儿吗？» «不是！跳的那个人就是我！»
- Last line: «不是！跳的那个人就是我！ Bú shì! Tiào de nàge rén jiù shì wǒ!» = No! Quella che salta sono io!
- Grammar: explained: everything that describes a noun stands before it, with «的 de» in between, also a whole sentence: «穿红大衣的人 chuān hóng dàyī de rén» = la persona che porta un cappotto rosso, «我昨天买的书 wǒ zuótiān mǎi de shū» = il libro che ho comprato ieri: there is no "che", and the order is the mirror of the Italian one; the noun can fall: «穿红大衣的 chuān hóng dàyī de» = quella col cappotto rosso; «那个 nàge» may stand before or after the description; «一下 yíxià» after the verb: a moment, a light request.
- Words: 北 běi = nord; 口 kǒu = uscita, bocca; 店 diàn (家) = negozio; 旁边 pángbiān = accanto; 红 hóng = rosso; 戴 dài = portare (cappello, occhiali); 帽子 màozi (顶) = cappello; 背 bēi = portare sulle spalle; 打电话 dǎ diànhuà = telefonare; 电话 diànhuà (个) = telefonata; 等 děng = aspettare; 一下 yíxià = un momento; 跳 tiào = saltare; 小孩儿 xiǎoháir (个) = bambino.
- Notes: «穿 chuān» for what one gets into (clothes, shoes), «戴 dài» for what one puts on top or around (hat, glasses, watch); «这边 zhèbiān» = da questa parte; «北口 Běikǒu»: the exits of stations go by compass points or letters; «就是我 jiù shì wǒ».
- Sounds: «北 běi», «背 bēi»: bei in two tones (běi, bēi); «店 diàn», «电 diàn»: the same syllable, the same tone.
- Characters: «北 běi»: two people back to back: the first sense was "back", which today is «背 bèi», with the body sign below.
- Culture: the great stations: like airports, two hours of crowd at holidays; people find each other by sharing the position on the phone.
- Refs: 22 («是……的 shì…… de»), 29 («大衣 dàyī»), 34 («正在 zhèngzài»).
- Pinyin by hand: «我在北口，在一家咖啡店旁边等你呢。 Wǒ zài běikǒu, zài yì jiā kāfēidiàn pángbiān děng nǐ ne.» «我是戴白帽子、背黑包的。 Wǒ shì dài bái màozi, bēi hēi bāo de.» «戴白帽子的也有两个，都背黑包，都在打电话！ Dài bái màozi de yě yǒu liǎng ge, dōu bēi hēi bāo, dōu zài dǎ diànhuà!»

### 38 · A2 · 12 lines · ~130 characters · 要是我有一百万 Yàoshi wǒ yǒu yìbǎi wàn (Se avessi un milione)
- Scene: A lottery kiosk: she has a ticket and a plan, he has a calculator.
- Voices: m (a colleague) and f (with the ticket): f ends.
- Dialogue: «你买彩票了吗？» «买了。要是我有一百万，我就买房子。» «在哪儿买？» «在上海，在市中心。» «一百万？一百万只能买一个厨房，没有客厅，也没有卧室！» «真的吗？一个厨房这么贵？» «上海市中心的房子，一平米十万块。» «要是在小城市买呢？» «如果在小城市，就能买一套大的。» «可是我的工作和朋友都在上海。» «那怎么办？» «没问题！我就买那个厨房，我喜欢做饭！»
- Last line: «没问题！我就买那个厨房，我喜欢做饭！ Méi wèntí! Wǒ jiù mǎi nàge chúfáng, wǒ xǐhuan zuòfàn!» = Nessun problema! Compro quella cucina: mi piace cucinare!
- Grammar: explained: «要是……就…… yàoshi…… jiù……» = se ..., (allora) ...: «就 jiù» stands after the subject and before the verb, never at the head; «如果 rúguǒ» = the same, a little more written; no congiuntivo, no condizionale: «要是我有一百万 yàoshi wǒ yǒu yìbǎi wàn» is "se ho" and "se avessi": the sense decides; «的话 dehuà» at the end in the note; big numbers go by ten thousand: «万 wàn»: «十万 shíwàn» = centomila, «一百万 yìbǎi wàn» = un milione.
- Words: 要是 yàoshi = se; 彩票 cǎipiào (张) = biglietto della lotteria; 万 wàn = diecimila; 上海 Shànghǎi = Shanghai; 市中心 shìzhōngxīn (个) = centro città; 厨房 chúfáng (个、间) = cucina; 客厅 kètīng (个、间) = soggiorno; 卧室 wòshì (间、个) = camera da letto; 平米 píngmǐ = metro quadro; 城市 chéngshì (座、个) = città; 如果 rúguǒ = se; 套 tào = measure word of flats and sets.
- Notes: how to read big numbers: count the zeros by four; «没问题 méi wèntí» = nessun problema; «真的吗？ Zhēn de ma?»; «一套房子 yí tào fángzi»: a flat is counted as a set of rooms.
- Sounds: «万 wàn» uan, falling, against «晚 wǎn» wǎn; «厨 chú», «出 chū»: ch.
- Characters: «房 fáng», «厨 chú», «厅 tīng»: the shapes that cover: 户, 厂; «城 chéng» = earth (土) + 成 for the sound.
- Culture: prices: in the centre of Shanghai a square metre costs well over a hundred thousand yuan (to check with a source); a flat before a wedding.
- Refs: 24 («就 jiù»), 20 (numbers), 33 («千 qiān»).
- Pinyin by hand: «上海市中心的房子，一平米十万块。 Shànghǎi shìzhōngxīn de fángzi, yì píngmǐ shíwàn kuài.»

### 39 · A2 · 12 lines · ~130 characters · 随便 Suíbiàn (Come vuoi tu)
- Scene: A pavement at half past six: a hungry couple, a man of good will, and the most dangerous word in the language.
- Voices: m (who proposes) and f (who does not mind anything): f ends.
- Dialogue: «晚饭想吃什么？» «随便，什么都可以，你说吧。» «那吃四川火锅吧。» «太辣了，我最近嗓子不舒服。» «日本菜呢？附近有一家新饭馆，很有名。» «生的东西我一点儿也不想吃。» «饺子呢？你每次都说好吃。» «中午刚吃过，晚上不想再吃了。» «那我们去超市买点儿菜，我给你做。» «太麻烦了，今天谁都不做饭。» «那你说，去哪儿？吃什么？我都听你的！» «我不是说了吗？随便！»
- Last line: «我不是说了吗？随便！ Wǒ bú shì shuō le ma? Suíbiàn!» = Ma non te l'ho detto? Come vuoi tu!
- Grammar: explained: the question word + «都 dōu» = tutto, qualunque: «什么都可以 shénme dōu kěyǐ» = va bene tutto, «谁都…… shéi dōu……», «哪儿都…… nǎr dōu……»; with «不 bù» or «没 méi» = niente, nessuno: «谁都不做饭 shéi dōu bú zuòfàn»; «一点儿也不 yìdiǎnr yě bù» = per niente («一……也不 yī…… yě bù», «一……都没 yī…… dōu méi»); «不是……吗？ Bú shì…… ma?» a question that wants a yes: «我不是说了吗？ Wǒ bú shì shuō le ma?» = non l'ho forse detto?; «每次都 měi cì dōu», «再 zài» = ancora una volta (to come), «又 yòu» for what has happened again.
- Words: 随便 suíbiàn = come vuoi, a caso; 四川 Sìchuān = Sichuan; 辣 là = piccante; 最近 zuìjìn = ultimamente; 舒服 shūfu = comodo, che sta bene; 日本 Rìběn = Giappone; 附近 fùjìn = nei dintorni; 有名 yǒumíng = famoso; 饭馆 fànguǎn (家、个) = ristorante, trattoria; 生 shēng = crudo; 每次 měi cì = ogni volta; 中午 zhōngwǔ (个) = mezzogiorno; 超市 chāoshì (家、个) = supermercato; 麻烦 máfan = scomodo, che dà fastidio.
- Notes: «随便 suíbiàn» = "seguendo il comodo": polite from a guest, a trap from a wife; «家 jiā» is the measure word of shops and firms; «买点儿菜 mǎi diǎnr cài» = «买一点儿菜 mǎi yìdiǎnr cài»; «不舒服 bù shūfu» = stare poco bene; «我听你的 wǒ tīng nǐ de» (31).
- Sounds: «辣 là» là, «麻 má» má: the two words of Sichuan food; «随 suí» suí, «岁 suì» suì.
- Characters: «麻 má»: hemp plants under a roof; «辣 là» = 辛 (piccante) + 束.
- Culture: the cuisines: Sichuan hot and numbing, Guangdong light, the north with flour; food is chosen for the company.
- Refs: 26 («这么 zhème»), 31 («听……的 tīng…… de»), 13 («一点儿 yìdiǎnr»), 23 («只 zhǐ»).

### 40 · A2 · 10 lines · ~133 characters · 吃饭的时候别看手机！ Chī fàn de shíhou bié kàn shǒujī! (A tavola niente telefono!)
- Scene: A dinner table: a father with principles, a daughter with a phone, an empty chair.
- Voices: m (the father) and f (the daughter): f ends.
- Dialogue: «吃饭的时候别看手机！» «等一下，我正在回一个重要的消息。» «你们年轻人，一边吃饭，一边看手机，对眼睛不好！» «那你小时候呢？» «我小时候，吃饭的时候大家都聊天，没人看手机。» «你小时候没有手机！» «没有手机，可是我们有电视！» «一边吃饭，一边看电视，也一样啊！» «好了好了，快吃吧，菜凉了。奶奶怎么还没来？» «我给她发微信了。她说：“等一下，我在看手机！”»
- Last line: «我给她发微信了。她说：“等一下，我在看手机！” Wǒ gěi tā fā wēixìn le. Tā shuō: “Děng yíxià, wǒ zài kàn shǒujī!”» = Le ho scritto. Ha detto: "Un momento, sto guardando il telefono!"
- Grammar: explained: «……的时候 …de shíhou» = quando, mentre: at the end of its clause, never at the beginning: «吃饭的时候 chī fàn de shíhou» = quando si mangia; «什么时候 shénme shíhou» only asks; «小时候 xiǎoshíhou» = da piccolo; «一边……一边…… yìbiān…… yìbiān……» + two verbs = mentre: one person, two things together; «别 bié» again; «对……不好 duì…… bù hǎo» = fa male a.
- Words: 时候 shíhou = momento; 重要 zhòngyào = importante; 消息 xiāoxi (条、个) = messaggio, notizia; 年轻 niánqīng = giovane; 一边 yìbiān = da un lato, mentre; 对 duì = per, verso; 眼睛 yǎnjing (双、只) = occhio; 小时候 xiǎoshíhou = da piccolo; 聊天 liáo tiān = chiacchierare; 电视 diànshì (台、个) = televisione; 凉 liáng = freddo, tiepido; 发 fā = mandare; 微信 wēixìn = WeChat.
- Notes: «回 huí» = tornare and rispondere; «没人 méi rén» = «没有人 méiyǒu rén» = nessuno; «凉 liáng» for food gone cold and cool weather, «冷 lěng» for cold; «微信 wēixìn» = "piccolo messaggio"; how to report words: colon and quotation marks “ ”.
- Sounds: «聊 liáo», «凉 liáng», «练 liàn»: l with i; «微 wēi» uei, first tone.
- Characters: «睛 jing» has 青 once more, with the eye (目): beside «晴 qíng» (31), «请 qǐng» (13), «清 qīng» (33).
- Culture: WeChat: messages, payments, tickets, work: one application for everything; grandparents who write with voice messages.
- Refs: 18 («什么时候 shénme shíhou»), 36 («别 bié»), 34 («在 zài» + verb).
- Pinyin by hand: «好了好了，快吃吧，菜凉了。奶奶怎么还没来？ Hǎo le hǎo le, kuài chī ba, cài liáng le. Nǎinai zěnme hái méi lái?»

### 41 · A2 · 11 lines · ~129 characters · 走错门了 Zǒucuò mén le (Ho sbagliato porta)
- Scene: The landing of a high-rise at eight in the evening: a woman opens her door; a man with a briefcase is turning a key in the lock.
- Voices: f (at home) and m (just back from work): f ends.
- Dialogue: «你是谁？为什么开我家的门？» «这是我家啊！八零二！» «你看错了，这是七零二。» «哎呀，我走错楼层了！真不好意思！» «没事。你没弄坏我的锁吧？» «没有没有。我刚下班，太累了，没看清楚。» «我听见有人开门，还想报警呢！» «对不起，对不起！我现在就上楼。» «没关系。你吃完饭了吗？» «还没有。我太太做好饭了，正在家里等我。» «你太太？她也走错了，在我家喝茶呢！»
- Last line: «你太太？她也走错了，在我家喝茶呢！ Nǐ tàitai? Tā yě zǒucuò le, zài wǒ jiā hē chá ne!» = Sua moglie? Ha sbagliato anche lei: è da me che prende il tè!
- Grammar: explained: a second word glued to the verb says how the action ended: «完 wán» finished, «到 dào» reached, got, «错 cuò» wrong, «好 hǎo» done and ready, «见 jiàn» perceived, «懂 dǒng» understood, «清楚 qīngchu» clearly, «坏 huài» broken: «吃完 chīwán», «找到 zhǎodào», «走错 zǒucuò», «做好 zuòhǎo», «看见 kànjiàn», «听懂 tīngdǒng», «弄坏 nònghuài»; nothing comes between the two but «了 le» comes after both: «走错了 zǒucuò le»; negation «没 méi»: «没看清楚 méi kàn qīngchu» = non ho visto bene; the action and its result are two things: «找 zhǎo» = cercare, «找到 zhǎodào» = trovare.
- Words: 零 líng = zero; 错 cuò = sbagliato; 哎呀 āiyā = accidenti; 楼层 lóucéng (个) = piano; 不好意思 bù hǎoyìsi = che imbarazzo, scusi; 没事 méi shì = non fa niente; 弄 nòng = fare, maneggiare; 坏 huài = rotto, cattivo; 锁 suǒ (把) = serratura; 下班 xiàbān = uscire dal lavoro; 完 wán = finire; 门 mén (个) = porta; 开门 kāi mén = aprire la porta; 报警 bàojǐng = chiamare la polizia; 太太 tàitai (位、个) = moglie, signora; 茶 chá (杯、壶) = tè.
- Notes: the number of a flat is read digit by digit: «八零二 bā líng èr»; «不好意思 bù hǎoyìsi» for small faults, «对不起 duìbuqǐ» for bigger ones; «哎呀！ Āiyā!»; «还想……呢 hái xiǎng…… ne» = stavo già per; «上楼 shàng lóu» = salire.
- Sounds: «错 cuò» cuò, «坐 zuò» zuò: c with breath, z without; «层 céng» céng, c again: ts with breath, never the c of "cena".
- Characters: «错 cuò» with the metal 钅, «锁 suǒ» too: gold and locks; «坏 huài» = earth (土) + 不.
- Culture: high-rise blocks with identical floors; doors with a code or a fingerprint instead of keys.
- Refs: 16 («听见 tīngjiàn»), 19 («看见 kànjiàn»), 17 («了 le»), 30 («还没 hái méi»).

### 42 · A2 · revision · 12 lines · ~127 characters · 复习 Fùxí (Ripasso)
- Scene: The reception of a small hotel at midnight: a guest comes down in slippers with a complaint.
- Voices: m (the guest) and f (the receptionist): f ends.
- Dialogue: «你好！我房间里的电视坏了。» «对不起，先生。您住哪个房间？» «五零六。刚才还好好的，现在一点儿声音也没有了！» «您看的是什么节目？» «一个外国电影。一个女人在唱歌，可是我什么都没听见！» «您先关电视，再开。» «我关了三次，没用！» «奇怪。您听我说话，声音小不小？» «有点儿小。» «那不是电视的问题，是耳机的问题。» «什么耳机？» «您现在戴的那个！»
- Last line: «您现在戴的那个！ Nín xiànzài dài de nàge!» = Quelle che ha addosso adesso!
- Sections: 1 the result after the verb (table: verb + 完, 到, 错, 好, 见, 懂, 清楚, 坏, with «没 méi»); 2 what describes stands before: adjective, owner, whole sentence + «的 de» (table beside the Italian relative clause); 3 "potere", "dovere", "sapere": 能, 可以, 会, 应该, 得, 不用, 别 (table with an example each); 4 "quando": «什么时候 shénme shíhou», «……的时候 …de shíhou»; "mentre": «一边……一边…… yìbiān…… yìbiān……»; 5 "se": «要是 yàoshi», «如果 rúguǒ» + «就 jiù»; 6 question word + «都 dōu», «一点儿也不 yìdiǎnr yě bù»; 7 the numbers beyond a hundred: 百, 千, 万 (table: 105, 250, 1000, 10 000, 100 000, 1 000 000); 8 «再 zài» and «又 yòu», «还 hái».
- Notes: new words in the dialogue, to name in the opening lines: «节目 jiémù» = programma, «女人 nǚrén» = donna, «刚才 gāngcái» = poco fa, «好好的 hǎohǎo de» = in ordine, «外国 wàiguó» = straniero, «耳机 ěrjī» = cuffie, «没用 méiyòng» = non serve a niente.
- Refs: 36–41, 17, 28.

## Week 7

### 43 · A2 · 12 lines · ~133 characters · 排队 Páiduì (In coda)
- Scene: A pavement on a Saturday: a queue round the corner; a passer-by asks the last girl in it.
- Voices: m (a passer-by) and f (in the queue): f ends.
- Dialogue: «请问，你排了多久了？» «排了一个小时了。» «一个小时？腿不疼吗？» «有点儿疼。我已经喝了两瓶水了，还是很渴。» «这么长的队，他们卖什么？» «卖奶茶吧，也可能免费送面包。» «你不知道？» «我问了前边的大哥，他也不清楚。» «那你为什么在这儿站一个小时？» «这么多人排队，东西一定很好！» «有道理！我给我弟弟打电话，让他也来！» «叫他快点儿，后边已经有十个人了！»
- Last line: «叫他快点儿，后边已经有十个人了！ Jiào tā kuài diǎnr, hòubian yǐjīng yǒu shí ge rén le!» = Digli di sbrigarsi: dietro ci sono già dieci persone!
- Grammar: explained: how long an action lasts comes after the verb: «排了一个小时 páile yí ge xiǎoshí», «站一个小时 zhàn yí ge xiǎoshí» (when it happens comes before: «三点排队 sān diǎn páiduì»); with «了 le» after the verb and again at the end it still goes on: «排了一个小时了 páile yí ge xiǎoshí le» = sto in coda da un'ora, without it is over: «排了一个小时 páile yí ge xiǎoshí»; with an object: «排了一个小时队 páile yí ge xiǎoshí duì», «学了两年汉语 xuéle liǎng nián Hànyǔ»; «多久 duōjiǔ» = quanto tempo. Seen: «让他来 ràng tā lái» (46).
- Words: 排队 páiduì = fare la coda; 队 duì (个) = coda, squadra; 多久 duōjiǔ = quanto tempo; 小时 xiǎoshí (个) = ora (di durata); 瓶 píng = bottiglia (measure word); 渴 kě = assetato; 长 cháng = lungo; 卖 mài = vendere; 奶茶 nǎichá (杯) = tè al latte; 可能 kěnéng = forse, possibile; 免费 miǎnfèi = gratis; 送 sòng = regalare; 面包 miànbāo (个、块) = pane; 哥哥 gēge (个) = fratello maggiore; 站 zhàn = stare in piedi; 道理 dàoli = ragione, logica; 弟弟 dìdi (个) = fratello minore; 后边 hòubian = dietro.
- Notes: «点 diǎn» (hour of the clock) and «小时 xiǎoshí» (hour of sixty minutes); «大哥 dàgē» = amico!, to a man a little older; «有道理 yǒu dàoli» = giusto, ha senso; «还是 háishi» = lo stesso, ancora; «快点儿 kuài diǎnr» = «快一点儿 kuài yìdiǎnr».
- Characters: «买 mǎi» and «卖 mài»: the twin has a cross on top; «渴 kě» with water (氵) and «喝 hē» with the mouth (口): one is thirst, one is drinking.
- Culture: famous shops and their queues; people who queue for others for money (代购, 跑腿): to check with a source, or leave out.
- Refs: 19 («了 le»), 17 («了 le» at the end), 15 (time before the verb), 40 («小时候 xiǎoshíhou»).

### 44 · A2 · 13 lines · ~130 characters · 多少钱一斤？ Duōshao qián yì jīn? (Quanto al mezzo chilo?)
- Scene: A fruit stall under a tree: a seller with a slogan and a customer who takes him at his word.
- Voices: f (the customer) and m (the fruit seller): f ends.
- Dialogue: «老板，西瓜怎么卖？» «一斤两块五。又大又甜，不甜不要钱！» «香蕉多少钱一斤？» «四块。昨天刚从海南飞来的！» «太贵了，便宜一点儿吧。» «行，三块五。您是我今天的第一个客人。» «好，来三斤。苹果新鲜吗？» «您看，早上刚从树上摘的！» «来四个。再来一盒草莓。» «一共四十二块。西瓜不要吗？» «要啊。您不是说，不甜不要钱吗？» «对啊，我说话算话！» «那给我来一个不甜的！»
- Last line: «那给我来一个不甜的！ Nà gěi wǒ lái yí ge bù tián de!» = Allora me ne dia uno non dolce!
- Grammar: explained: price and measure: «多少钱一斤？ Duōshao qián yì jīn?», «三块一斤 sān kuài yì jīn» or «一斤三块 yì jīn sān kuài»: price and unit side by side, no "al"; the decimal: «两块五 liǎng kuài wǔ» = 2,50, «三毛 sān máo» = 30 centesimi in speech, 元 and 角 in writing; «斤 jīn» = half a kilo, «公斤 gōngjīn» = a kilo; «来 lái» = give me, when ordering or shopping («来三斤 lái sān jīn»); a condition without "if": «不甜不要钱 bù tián bú yào qián» = se non è dolce non si paga; «怎么卖？ Zěnme mài?» = a quanto le fa?
- Words: 西瓜 xīguā (个、块) = anguria; 斤 jīn = mezzo chilo; 香蕉 xiāngjiāo (根、斤) = banana; 海南 Hǎinán = Hainan; 飞 fēi = volare; 客人 kèrén (个、位) = cliente, ospite; 新鲜 xīnxiān = fresco; 树 shù (棵) = albero; 摘 zhāi = cogliere; 盒 hé = scatola, vaschetta; 草莓 cǎoméi (个、颗) = fragola; 一共 yígòng = in tutto; 算话 suàn huà = mantenere la parola.
- Notes: «老板 lǎobǎn» to call the seller (11); bargaining: at a stall yes, in a supermarket no; «说话算话 shuōhuà suàn huà»; «便宜一点儿吧 piányi yìdiǎnr ba»; the sum in the note: 3 × 3,50 + the rest = 42.
- Characters: «果 guǒ» = a tree (木) with its fruit; «鲜 xiān» = fish (鱼) + sheep (羊): what must be fresh.
- Culture: fruit is sold by the 斤, and one is invited to taste; a melon is chosen by knocking on it.
- Refs: 22 («块 kuài»), 19 («甜 tián»), 39 («不是……吗？ Bú shì…… ma?»).

### 45 · A2 · 12 lines · ~131 characters · 下来吧！ Xiàlai ba! (Scendi!)
- Scene: The courtyard of a housing block: a girl of ten, a tree, a cat called Tiger, and a kind neighbour.
- Voices: f (the girl) and m (the neighbour): m ends.
- Dialogue: «叔叔，帮帮忙！我的猫上去了，不下来！» «在哪儿？是那棵大树吗？» «对。它看见一只小鸟，就上去了。» «别急。它叫什么名字？» «叫老虎。可是它很怕高。» «老虎，快下来！你看，有鱼！» «没用，它已经吃饱了。» «那我上去吧。你进去拿一把椅子。» «慢慢来，小心点儿！» «没问题！小时候我爬树爬得像猴子一样快。» «哎呀，它自己下来了！你也下来吧！» «我……我不敢下来！你快去叫人吧！»
- Last line: «我……我不敢下来！你快去叫人吧！ Wǒ…… Wǒ bù gǎn xiàlai! Nǐ kuài qù jiào rén ba!» = Io... io non ho il coraggio di scendere! Corri a chiamare qualcuno!
- Grammar: explained: «来 lái» and «去 qù» after a verb of movement: towards the speaker, away from the speaker: «上来 shànglai» (vieni su), «上去 shàngqu» (va' su), «下来 xiàlai», «下去 xiàqu», «进来 jìnlai», «进去 jìnqu», «出来 chūlai», «出去 chūqu», «回来 huílai», «回去 huíqu», «过来 guòlai», «过去 guòqu»: the same stairs change word with where one stands; the place goes in the middle: «进厨房去 jìn chúfáng qù», «上楼来 shàng lóu lái»; «敢 gǎn» + verb = osare; «它 tā» = the pronoun of animals and things.
- Words: 叔叔 shūshu (个、位) = zio, signore; 帮忙 bāngmáng = aiutare; 上去 shàngqu = salire (lontano da chi parla); 下来 xiàlai = scendere (verso chi parla); 棵 kē = measure word of trees; 它 tā = esso, essa; 只 zhī = measure word of animals; 鸟 niǎo (只) = uccello; 急 jí = agitato, di fretta; 老虎 lǎohǔ (只) = tigre; 怕 pà = aver paura di; 饱 bǎo = sazio; 进去 jìnqu = entrare; 拿 ná = prendere; 把 bǎ = measure word of what has a handle; 椅子 yǐzi (把) = sedia; 慢 màn = lento; 小心 xiǎoxīn = attento; 爬树 pá shù = arrampicarsi sugli alberi; 猴子 hóuzi (只) = scimmia; 自己 zìjǐ = da solo; 敢 gǎn = osare.
- Notes: «只 zhǐ» again: zhī counts animals, zhǐ is soltanto (23); «叔叔 shūshu», «阿姨 āyí»: how a young person calls an adult; «慢慢来 mànmàn lái» = con calma; «像……一样快 xiàng…… yíyàng kuài»; «叫 jiào» = chiamare.
- Characters: «鸟 niǎo» with its eye, and 乌 (crow) without it: too black to see it (a memory aid); «怕 pà», «慢 màn», «忙 máng»: the heart at the side.
- Culture: calling strangers uncle, aunt, elder brother, elder sister: a polite habit, not a mistake.
- Refs: 16 («来 lái»), 33 («一样 yíyàng»), 27 («得 de»).
- Pinyin by hand: «叔叔，帮帮忙！我的猫上去了，不下来！ Shūshu, bāngbang máng! Wǒ de māo shàngqu le, bú xiàlai!»

### 46 · A2 · 11 lines · ~135 characters · 借一点儿盐 Jiè yìdiǎnr yán (Un po' di sale in prestito)
- Scene: The door of a flat, five in the afternoon: the little boy from next door with an endless list.
- Voices: m (the boy) and f (the neighbour): m ends.
- Dialogue: «阿姨好！我妈妈让我来借一点儿盐。» «好，给你。» «谢谢阿姨！她还让我借两个鸡蛋，明天还给您。» «没问题，冰箱里有。还要什么？» «还要一点儿油、一瓶酱油和两根葱。» «你妈妈要做什么好吃的？» «她不让我说。对了，还要一张桌子。» «桌子？你们家没有桌子吗？» «有，可是太小了。今天有一位重要的客人，椅子也不够。» «是谁啊？我认识吗？» «认识，就是您！妈妈请您六点来吃饭！»
- Last line: «认识，就是您！妈妈请您六点来吃饭！ Rènshi, jiù shì nín! Māma qǐng nín liù diǎn lái chī fàn!» = La conosce, è proprio Lei! Mamma La aspetta a cena alle sei!
- Grammar: explained: «让 ràng» + person + verb = far fare, lasciar fare, dire di: «妈妈让我来 māma ràng wǒ lái» = mi manda la mamma, «她不让我说 tā bú ràng wǒ shuō» = non vuole che lo dica; «叫 jiào» does the same in speech; «借 jiè» = both prendere in prestito and prestare: the words around tell («跟你借 gēn nǐ jiè», «借给你 jiègěi nǐ»); «还 hái» read huán = restituire, «还 hái» read hái = ancora: one character, two verbs; «V给 V gěi» + person: «还给您 huán gěi nín», «借给我 jiègěi wǒ».
- Words: 阿姨 āyí (个、位) = zia, signora; 让 ràng = far fare, lasciare; 借 jiè = prendere in prestito, prestare; 盐 yán (袋) = sale; 鸡蛋 jīdàn (个) = uovo; 还 huán = restituire; 油 yóu (瓶、桶) = olio; 酱油 jiàngyóu (瓶) = salsa di soia; 根 gēn = measure word of long thin things; 葱 cōng (根) = cipollotto; 桌子 zhuōzi (张) = tavolo; 够 gòu = bastare.
- Notes: «还要什么？ Hái yào shénme?» = che altro?; «对了 duì le» = ah, a proposito; «好吃的 hǎochī de» = qualcosa di buono; «一位客人 yí wèi kèrén»: «位 wèi» is the polite «个 ge»; «请 qǐng» + person + verb = invitare a: said of a guest, where «让 ràng» would be an order; «够 gòu» stands after what is enough: «椅子不够 yǐzi búgòu».
- Characters: «借 jiè» and «错 cuò»: look at the left side; «鸡 jī» = bird (鸟) once more.
- Culture: neighbours in the old courtyards knew everything of each other; in the towers they meet in the lift, or in the building's chat group.
- Refs: 29 («给 gěi»), 25 («还 hái»), 18 («告诉 gàosu»), 38 («就 jiù»).
- Pinyin by hand: «谢谢阿姨！她还让我借两个鸡蛋，明天还给您。 Xièxie āyí! Tā hái ràng wǒ jiè liǎng ge jīdàn, míngtiān huán gěi nín.»

### 47 · A2 · 12 lines · ~142 characters · 门开着 Mén kāizhe (La porta è aperta)
- Scene: A couple comes back from a journey, at night: the door of the flat is open, and there is light.
- Voices: f (the wife) and m (the husband): m ends.
- Dialogue: «奇怪，咱们家的门开着！» «别怕，我先看看。客厅的灯也亮着……» «是小偷吗？快报警！» «等等。沙发上放着一件大衣，地上放着三个箱子。» «小偷带着箱子来的？真奇怪！» «墙上挂着一张照片。上个星期还没有呢！» «谁的照片？» «是你小时候的。厨房里还有声音，火上煮着汤……» «什么汤？香不香？» «排骨汤，香极了！桌子上摆着五个菜，还有一张纸条。» «上面写着什么？» «“你们太瘦了，我要住三个月。妈妈。”»
- Last line: «“你们太瘦了，我要住三个月。妈妈。” “Nǐmen tài shòu le, wǒ yào zhù sān ge yuè. Māma.”» = "Siete troppo magri, mi fermo tre mesi. Mamma."
- Grammar: explained: «着 zhe» right after the verb = the state that remains after the action: «门开着 mén kāizhe» = la porta è aperta, «灯亮着 dēng liàngzhe» = la luce è accesa; place + verb + «着 zhe» + thing: «墙上挂着一张照片 qiáng shang guàzhe yì zhāng zhàopiàn» = alla parete è appesa una foto: the place goes first, with no «在 zài»; «着 zhe» against «在 zài»: «他在穿鞋 tā zài chuān xié» = si sta mettendo, «他穿着鞋 tā chuānzhe xié» = ha addosso; its negation, with «没 méi», in the note only.
- Words: 咱们 zánmen = noi (io e te); 开着 kāizhe = aperto; 灯 dēng (盏) = lampada; 亮 liàng = acceso, luminoso; 小偷 xiǎotōu (个) = ladro; 沙发 shāfā (个) = divano; 放 fàng = mettere, posare; 地上 dìshang = per terra; 箱子 xiāngzi (个) = valigia, scatola; 带 dài = portare con sé; 墙 qiáng (面) = muro; 挂 guà = appendere; 火 huǒ = fuoco; 煮 zhǔ = bollire; 汤 tāng (碗、锅) = zuppa; 排骨 páigǔ (块) = costine di maiale; 摆 bǎi = disporre; 纸条 zhǐtiáo (张) = biglietto; 纸 zhǐ (张) = carta; 上面 shàngmiàn = sopra; 瘦 shòu = magro.
- Notes: «咱们 zánmen» includes the person one talks to, «我们 wǒmen» may leave them out; «地上 dìshang», «墙上 qiáng shang», «桌子上 zhuōzi shang»: place words; «你们太瘦了 nǐmen tài shòu le»: what every Chinese mother says; «上个星期还没有呢 shàng ge xīngqī hái méiyǒu ne»: last week, when they left, it was not there.
- Characters: «灯 dēng», «煮 zhǔ», «火 huǒ»: the fire at the side and below; «纸 zhǐ» has the silk sign (纟): before paper one wrote on silk.
- Culture: soup simmered for hours is the affection of the house; relatives who arrive and stay.
- Refs: 34 («在 zài»), 37 («戴 dài»), 30 («还没 hái méi»), 10 («火 huǒ» in «火锅 huǒguō»).
- Pinyin by hand: «“你们太瘦了，我要住三个月。妈妈。” “Nǐmen tài shòu le, wǒ yào zhù sān ge yuè. Māma.”»

### 48 · A2 · 14 lines · ~145 characters · 吃得完吗？ Chīdewán ma? (Riusciamo a finirlo?)
- Scene: A crowded restaurant: a hungry couple, seven dishes, then an eighth and a cake.
- Voices: m and f (a couple): f ends.
- Dialogue: «我饿极了，点了七个菜。咱们吃得完吗？» «吃不完就打包带走。» «这盘羊肉太辣了，我吃不了。» «好。这个真好吃！菜单上叫什么？» «字太小，我没戴眼镜，看不清楚。» «问问服务员吧。……他太忙，听不见。» «哎，这只龙虾真大！咱们点龙虾了吗？» «是饭店送的吧。» «这儿的人真客气！还送了一个蛋糕！» «蛋糕上写着什么？» «“祝奶奶生日快乐”。» «奶奶？谁的奶奶？» «旁边那桌都在看咱们呢……» «那怎么办？龙虾已经吃完了！»
- Last line: «那怎么办？龙虾已经吃完了！ Nà zěnme bàn? Lóngxiā yǐjīng chīwán le!» = E adesso che si fa? L'aragosta l'abbiamo già finita!
- Grammar: explained: «得 de» or «不 bù» between the verb and its result = riuscire, non riuscire: «吃得完 chīdewán», «吃不完 chībuwán»; «看得清楚 kàn de qīngchu», «看不清楚 kàn bu qīngchu»; «听得见 tīngdejiàn», «听不见 tīngbujiàn»; «吃得了 chīdeliǎo», «吃不了 chībuliǎo» = farcela, non farcela; it is not «不能»: «不能吃 bù néng chī» = is not allowed, not good to eat, «吃不完 chībuwán» = I cannot finish it; the question: «吃得完吃不完？ Chīdewán chībuwán?», «吃得完吗？ Chīdewán ma?»; most frequent in the negative.
- Words: 饿 è = affamato; 哎 āi = ehi, oh; 点 diǎn = ordinare; 龙虾 lóngxiā (只) = aragosta; 盘 pán = piatto (measure word); 羊肉 yángròu (块、斤) = carne di montone; 菜单 càidān (份、个) = menù; 字 zì (个) = carattere, scrittura; 眼镜 yǎnjìng (副) = occhiali; 服务员 fúwùyuán (个、位) = cameriere; 饭店 fàndiàn (家) = ristorante, albergo; 送 sòng = regalare, portare; 祝 zhù = augurare; 生日快乐 shēngrì kuàilè = buon compleanno; 打包 dǎbāo = farsi incartare; 带走 dàizǒu = portare via; 吃不了 chībuliǎo = non riuscire a mangiare.
- Notes: «点 diǎn» now is ordinare: hours, points, orders; «打包 dǎbāo» is normal and well seen; «一桌 yì zhuō» = a whole table of people; «龙虾 lóngxiā» = "drago" + "gambero": the dearest thing on the menu; «祝 zhù» + person + wish; «我吃不了 wǒ chībuliǎo» = troppo, or too hot, for me.
- Characters: «饿 è», «饱 bǎo», «饭 fàn», «饺 jiǎo»: the food family 饣; «盘 pán», «盒 hé»: the vessel (皿) below.
- Culture: ordering for the table, dishes in the middle; one more dish than the guests, so that nobody thinks the host is mean; today many places ask not to waste.
- Refs: 41 (results), 36 («能 néng»), 47 («着 zhe»), 17 («包 bāo»).
- Pinyin by hand: «字太小，我没戴眼镜，看不清楚。 Zì tài xiǎo, wǒ méi dài yǎnjìng, kàn bu qīngchu.» «哎，这只龙虾真大！咱们点龙虾了吗？ Āi, zhè zhī lóngxiā zhēn dà! Zánmen diǎn lóngxiā le ma?»

### 49 · A2 · revision · 13 lines · ~143 characters · 复习 Fùxí (Ripasso)
- Scene: The desk of a university library: a man gives back a book.
- Voices: m (the reader) and f (the librarian): m ends.
- Dialogue: «您好，我来还一本书。» «好。这本书是什么时候借的？» «上大学的时候。» «那您今年多大了？» «四十五。书在箱子里放着，我搬了五次家都没看见。» «那您借了二十三年了！» «真不好意思！要付钱吗？» «一天两毛钱，一共一千六百七十九块。» «这么多！一本新的只要三十块啊！» «您看完了吗？有意思吗？» «没看完。字太小，也太难，看不懂。» «那您还要借别的书吗？» «就借这本！再借两个星期，我快看完了！»
- Last line: «就借这本！再借两个星期，我快看完了！ Jiù jiè zhè běn! Zài jiè liǎng ge xīngqī, wǒ kuài kànwán le!» = Prendo proprio questo! Me lo dia altre due settimane, l'ho quasi finito!
- Sections: 1 what follows the verb: result (看完), possibility (看得完, 看不完), direction (上来, 上去), duration (看了一年), times (看了三次): one table, a column each, with the negation of each; 2 «了 le» after the verb, at the end, and both; 3 «着 zhe», «在 zài», «了 le», «过 guò»: four sisters (table); 4 «来 lái» and «去 qù» (table of the twelve pairs); 5 «让 ràng», «借 jiè», «还 hái», «给 gěi» and the two people; 6 prices and weights (table); 7 where a word stands in the sentence: subject, time, place, manner, verb, result, object: the great scheme of the first half of the course; 8 characters with two readings met so far (table with the lesson of each: 还, 长, 觉, 得, 只, 行, 乐, 重, 便, 着).
- Notes: new words in the dialogue, to name in the opening lines: «本 běn» for books, «毛 máo» = ten cents, «多大 duō dà» = quanti anni (to an adult), «别的 biéde» = altro, «有意思 yǒu yìsi» = interessante, «难 nán» = difficile, «看不懂 kànbudǒng» = non si capisce, «一天 yì tiān» = al giorno.
- Aside: tomorrow the second wave begins: from lesson 50 on, after the new lesson, one old lesson is taken up again, from Italian into Chinese; how, lesson 50 says.
- Refs: 43–48, 33, 40.
- Pinyin by hand: «您好，我来还一本书。 Nín hǎo, wǒ lái huán yì běn shū.»

## Week 8

### 50 · A2 · 13 lines · ~146 characters · 你怎么才来？ Nǐ zěnme cái lái? (Sei arrivato solo adesso?)
- Scene: The square in front of a railway station, early morning: two students and a weekend in Tianjin.
- Voices: f (who has been waiting) and m (who arrives): f ends.
- Dialogue: «你怎么才来？我八点就到了！» «咱们说的是九点。现在差一刻九点，我还早到了呢。» «那我来早了一个小时！» «你几点起的床？» «五点！闹钟还没响，我就醒了。» «我八点才起床，连脸都没洗。» «身份证带了吗？» «带了，护照也带了。票在手机里。» «你的行李呢？怎么只有一个小包？» «去两天，够了。星期一早上还有课呢。» «等一下！票上写的是哪个站？» «北京南站。» «这儿是北京站！咱们来早了，可是来错地方了！»
- Last line: «这儿是北京站！咱们来早了，可是来错地方了！ Zhèr shì Běijīng zhàn! Zánmen lái zǎo le, kěshì láicuò dìfang le!» = Questa è la stazione di Pechino! Siamo arrivati presto, ma nel posto sbagliato!
- Grammar: explained: «就 jiù» and «才 cái» after a time: «八点就到了 bā diǎn jiù dào le» = alle otto ero già qui (earlier than expected, with «了 le»), «八点才起床 bā diǎn cái qǐchuáng» = mi sono alzato solo alle otto (later than expected, without «了 le»); the same with quantities: «一天就学会了 yì tiān jiù xuéhuì le», «学了三年才学会 xuéle sān nián cái xuéhuì»; the clock with «刻 kè» and «差 chà»: «差一刻九点 chà yí kè jiǔ diǎn» = le nove meno un quarto; «早 zǎo», «晚 wǎn» after the verb: «来早了 lái zǎo le», «来晚了 lái wǎn le». Seen: «连……都 lián…… dōu» (67).
- Words: 才 cái = solo allora, appena; 就 jiù = già; 刻 kè = quarto d'ora; 差 chà = mancare; 起床 qǐchuáng = alzarsi; 闹钟 nàozhōng (个) = sveglia; 响 xiǎng = suonare; 醒 xǐng = svegliarsi; 脸 liǎn (张) = faccia; 身份证 shēnfènzhèng (张) = carta d'identità; 护照 hùzhào (本、个) = passaporto; 票 piào (张) = biglietto; 行李 xíngli (件) = bagaglio; 课 kè (节、门) = lezione; 南站 nán zhàn = stazione sud; 地方 dìfang (个) = posto.
- Notes: «才 cái» with impatience: «你怎么才来？ Nǐ zěnme cái lái?»; big cities have a station for each side: «北京南站 Běijīng nán zhàn», «北京西站 Běijīng xī zhàn»; the plain name is a station too; «起床 qǐchuáng» splits: «几点起的床？ Jǐ diǎn qǐ de chuáng?» (65); «早到 zǎo dào» and «到早了 dào zǎo le».
- Characters: «醒 xǐng» and «酒 jiǔ»: the wine jar (酉), on the left in the first, on the right in the second; «床 chuáng» with the wood (木).
- Culture: look at the name of the station twice: Beijing, Beijing South and Beijing West are far from one another; trains are booked with the identity card, the ticket is in the card: one passes the gate with card or passport; stations close the gates a few minutes before departure (to check with a source).
- Aside: the second wave: after this lesson take lesson 1, cover the Chinese, read the Italian and say the Chinese aloud; then compare. Tomorrow 51 and 2, and so on.
- Refs: 24 («就 jiù»), 16 (clock), 22 («是……的 shì…… de»), 30 («还没 hái méi»).
- Pinyin by hand: «我八点才起床，连脸都没洗。 Wǒ bā diǎn cái qǐchuáng, lián liǎn dōu méi xǐ.»

### 51 · B1 · 12 lines · ~146 characters · 一上车就睡 Yí shàng chē jiù shuì (Sale in treno e dorme)
- Scene: A high-speed train in the afternoon: a sleepy man and the lady in the next seat, who is never sleepy.
- Voices: m (the sleepy traveller) and f (the lady): f ends.
- Dialogue: «您好，我一上车就想睡觉。到了南京，您能叫我一下吗？» «行，没问题。您从哪儿来？» «从北京来，昨天晚上失眠了。您呢？» «我从天津来，去上海看孙女，她刚出生。» «那太好了！您看，窗外的风景真美，可是我先睡一会儿。» «放心睡吧，我不困。» «……哎呀，几点了？咱们到哪儿了？» «我看看表……六点二十。» «外边怎么这么黑？南京到了吗？» «南京？真对不起，我一坐下就睡着了。» «那这是什么地方？» «上海。欢迎您来上海！»
- Last line: «上海。欢迎您来上海！ Shànghǎi. Huānyíng nín lái Shànghǎi!» = Shanghai. Benvenuto a Shanghai!
- Grammar: explained: «一……就…… yī…… jiù……» = appena ... (subito): «一上车就想睡觉 yí shàng chē jiù xiǎng shuìjiào», «一坐下就睡着了 yí zuò xia jiù shuìzháo le»: both before their verbs, one subject or two; «从……来 cóng…… lái» = venire da: «您从哪儿来？ Nín cóng nǎr lái?»; «一会儿 yíhuìr» = un po' di tempo, after the verb: «睡一会儿 shuì yíhuìr»; «睡着 shuìzháo» with zháo: falling asleep is a result («着 zhe» of 47 is another one).
- Words: 南京 Nánjīng = Nanchino; 天津 Tiānjīn = Tianjin; 失眠 shīmián = soffrire d'insonnia; 孙女 sūnnǚ (个) = nipotina (di nonni); 出生 chūshēng = nascere; 窗 chuāng = finestra, finestrino; 风景 fēngjǐng = paesaggio; 美 měi = bello; 一会儿 yíhuìr = un momento; 放心 fàngxīn = stare tranquillo; 困 kùn = aver sonno; 地方 dìfang (个) = posto; 表 biǎo (块) = orologio; 睡着 shuìzháo = addormentarsi; 欢迎 huānyíng = dare il benvenuto.
- Notes: «放心 fàngxīn» = "posa il cuore"; «孙女 sūnnǚ», «孙子 sūnzi» on the son's side; «外边怎么这么黑？ Wàibian zěnme zhème hēi?»: «怎么 zěnme» = come mai; how to tell «困 kùn» from «累 lèi».
- Characters: «困 kùn» = a tree (木) in a box (囗); «国 guó», «回 huí», «园 yuán», «图 tú»: the fence.
- Culture: high-speed trains: up to 350 km/h, quiet carriages, meals ordered by phone from the stations along the way (to check with a source); Canton–Shanghai in seven hours or so.
- Refs: 25 («从 cóng»), 41 (results), 50 («就 jiù»), 43 («叫 jiào»).
- Pinyin by hand: «南京？真对不起，我一坐下就睡着了。 Nánjīng? Zhēn duìbuqǐ, wǒ yí zuòxià jiù shuìzháo le.»

### 52 · B1 · 12 lines · ~147 characters · 广场舞 Guǎngchǎngwǔ (Il ballo in piazza)
- Scene: A square between tower blocks at eight in the evening: forty ladies, a loudspeaker, and a young man in slippers.
- Voices: f (who leads the dance) and m (a young neighbour): m ends.
- Dialogue: «小伙子，你也来跳舞吗？» «不是。你们每天都跳吗？» «每天七点到九点。跳舞对身体好！» «你们的音乐声音很大……» «你对什么音乐感兴趣？» «我对安静的音乐更感兴趣。» «年轻人应该多参加活动！那位奶奶八十二岁了，还每天来。» «真了不起！不过，我住二楼，窗户对着广场。» «那多方便！一下楼就能跳！» «我正在准备考试，要复习。» «考试更要锻炼身体！来，学学！» «阿姨，我对跳舞不感兴趣。我对睡觉感兴趣！»
- Last line: «阿姨，我对跳舞不感兴趣。我对睡觉感兴趣！ Āyí, wǒ duì tiàowǔ bù gǎn xìngqù. Wǒ duì shuìjiào gǎn xìngqù!» = Signora, il ballo non mi interessa. A me interessa dormire!
- Grammar: explained: «对……感兴趣 duì…… gǎn xìngqù» = interessarsi di: the thing comes before, with «对 duì»: «我对音乐感兴趣 wǒ duì yīnyuè gǎn xìngqù», negation «不感兴趣 bù gǎn xìngqù» or «没兴趣 méi xìngqù»; «对 duì» + person or thing = verso, per, a: «对身体好 duì shēntǐ hǎo», «对人很客气 duì rén hěn kèqi»; «更 gèng» + adjective or verb = ancora di più; «不过 búguò» = però, lighter than «但是 dànshì»; «多 duō» + adjective, exclamation: «多方便！ Duō fāngbiàn!» = che comodo!
- Words: 广场 guǎngchǎng (个) = piazza; 小伙子 xiǎohuǒzi (个) = giovanotto; 对 duì = verso, per; 感兴趣 gǎn xìngqù = essere interessato; 更 gèng = ancora più; 参加 cānjiā = partecipare a; 活动 huódòng (个、项) = attività; 了不起 liǎobuqǐ = straordinario; 不过 búguò = però; 窗户 chuānghu (扇) = finestra; 准备 zhǔnbèi = preparare; 考试 kǎoshì (场、次) = esame; 复习 fùxí = ripassare; 锻炼 duànliàn = allenarsi.
- Notes: «兴 xìng» is xìng here and xīng in other words; «小伙子 xiǎohuǒzi» from an elder; «对着 duìzhe» = di fronte a; «一……就…… yī…… jiù……» again; the title of every seventh lesson, «复习 fùxí», explained at last.
- Characters: «趣 qù» = correre (走) + prendere (取); «炼 liàn» and «练 liàn»: fire and silk, metal and exercise.
- Culture: square dancing (广场舞): since the years 2000 the evening exercise of millions of retired women; the quarrels about noise, and the wireless headphones as a truce (to check with a source).
- Refs: 34 («跳舞 tiàowǔ», «邻居 línjū»), 40 («对……不好 duì…… bù hǎo»), 36 («应该 yīnggāi», «多 duō»).
- Pinyin by hand: «年轻人应该多参加活动！那位奶奶八十二岁了，还每天来。 Niánqīngrén yīnggāi duō cānjiā huódòng! Nà wèi nǎinai bāshí'èr suì le, hái měi tiān lái.»

### 53 · B1 · 17 lines · ~153 characters · 没有“但是” Méiyǒu “dànshì” (Senza "però")
- Scene: A flat to let: an estate agent with one kind of sentence and a patient student.
- Voices: f (the agent) and m (the student): f ends.
- Dialogue: «您看，这套房子虽然小，但是很干净，家具也是新的。» «怎么没有窗户？» «虽然没有窗户，但是冬天很暖和。» «厨房呢？» «虽然没有厨房，但是附近饭馆很多。» «洗手间呢？» «在楼下。虽然远一点儿，但是很新。» «楼上的邻居在跳舞吗？» «虽然有点儿吵，但是很热闹！» «电梯坏了吗？» «虽然没有电梯，但是交通方便，楼下就是汽车站。» «那这样的房子，房租一个月多少钱？» «六千五。» «六千五？！» «虽然贵，但是……» «但是什么？» «没有“但是”，就是贵！»
- Last line: «没有“但是”，就是贵！ Méiyǒu “dànshì”, jiù shì guì!» = Nessun "però": è caro e basta!
- Grammar: explained: «虽然……，但是…… suīrán……, dànshì……» = benché ..., ...: Chinese says both words, Italian only one; «虽然 suīrán» before or after the subject, «但是 dànshì», «可是 kěshì», «不过 búguò» at the head of the second half; the indicative always; «就是 jiù shì» = proprio, e basta; «这样的 zhèyàng de» + noun = un ... del genere, «那样的 nàyàng de».
- Words: 虽然 suīrán = benché; 但是 dànshì = però; 干净 gānjìng = pulito; 家具 jiājù (件) = mobili; 洗手间 xǐshǒujiān (个、间) = bagno; 吵 chǎo = rumoroso; 热闹 rènao = animato; 电梯 diàntī (部、个) = ascensore; 交通 jiāotōng = trasporti, traffico; 汽车 qìchē (辆) = automobile, autobus; 这样 zhèyàng = così, di questo tipo; 房租 fángzū = affitto.
- Notes: «热闹 rènao» is praise (life, people), «吵 chǎo» is a complaint: the same noise; «六千五 liùqiān wǔ» = 6500; what words agents love: «方便 fāngbiàn», «安静 ānjìng», «干净 gānjìng»; «洗手间 xǐshǒujiān» and 厕所.
- Characters: «净 jìng», «冷 lěng», «冰 bīng» with two drops; «吵 chǎo» with the mouth.
- Culture: renting in the big cities: a deposit and three months in advance (押一付三), flats shared by strangers with a lock on every door (to check with a source).
- Refs: 38 («一套 yí tào»), 40 («可是 kěshì»), 47 («着 zhe»).

### 54 · B1 · 13 lines · ~149 characters · 我比你走得多！ Wǒ bǐ nǐ zǒu de duō! (Cammino più di te!)
- Scene: A sofa, Sunday evening: a couple compare the steps counted by their phones.
- Voices: m (the husband) and f (the wife): m ends.
- Dialogue: «你昨天走了多少步？» «八千步。你呢？» «我比你多得多！一万六千步，第一名！» «真厉害！你开始运动了？» «当然！医生说我的心脏比去年健康。» «你比去年瘦了吗？» «没有，比去年重了两公斤。» «奇怪，你走得比我多，鞋怎么一点儿也不脏？» «我……我走得很小心，不走脏的地方。» «那咱们比比！现在就去公园走一万步！» «现在？我刚回来，累死了！» «你一直在沙发上看电视啊！» «好吧，不是我走的。是狗带着我的手机走的！»
- Last line: «好吧，不是我走的。是狗带着我的手机走的！ Hǎo ba, bú shì wǒ zǒu de. Shì gǒu dàizhe wǒ de shǒujī zǒu de!» = E va bene, non li ho fatti io. Li ha fatti il cane, con il mio telefono!
- Grammar: explained: «A比B A bǐ B» + adjective = A è più ... di B: «我比你高 wǒ bǐ nǐ gāo», with no "più" and never with «很 hěn» before the adjective («我比你很高 wǒ bǐ nǐ hěn gāo» is wrong); how much more: after the adjective: «比去年重两公斤 bǐ qùnián zhòng liǎng gōngjīn», «多得多 duō de duō», «多了 duō le», «一点儿 yìdiǎnr»; with a verb: «你走得比我多 nǐ zǒu de bǐ wǒ duō» or «你比我走得多 nǐ bǐ wǒ zǒu de duō»; «不比 bù bǐ» = non più di (55 for "meno di"); «……死了 …sǐ le» = da morire.
- Words: 步 bù = passo; 比 bǐ = più di; 名 míng = posto in classifica (measure word); 厉害 lìhai = bravissimo, tremendo; 运动 yùndòng = sport, muoversi; 健康 jiànkāng = sano; 公斤 gōngjīn = chilo; 脏 zāng = sporco; 心脏 xīnzàng (颗) = cuore; 死 sǐ = morire, (adj + 死了) da morire; 一直 yìzhí = tutto il tempo.
- Notes: «脏 zāng» is zāng (sporco) and zàng («心脏 xīnzàng»); «第一名 dì yī míng»; «比比 bǐbǐ» = confrontiamo, gareggiamo; «一直 yìzhí» for time (sempre, senza smettere) and for the road (dritto); «累死了 lèi sǐ le» is no insult to anyone.
- Characters: «比 bǐ»: two people side by side, facing the same way, and «北 běi» (37): two people back to back.
- Culture: the daily chart of steps among friends in WeChat, and the tricks to climb it.
- Refs: 33 («跟……一样 gēn…… yíyàng»), 27 («得 de»), 52 («更 gèng»), 22 («是……的 shì…… de»).
- Pinyin by hand: «那咱们比比！现在就去公园走一万步！ Nà zánmen bǐbi! Xiànzài jiù qù gōngyuán zǒu yíwàn bù!» «我比你多得多！一万六千步，第一名！ Wǒ bǐ nǐ duō de duō! Yíwàn liùqiān bù, dì yī míng!» «没有，比去年重了两公斤。 Méiyǒu, bǐ qùnián zhòngle liǎng gōngjīn.» «好吧，不是我走的。是狗带着我的手机走的！ Hǎo ba, bú shì wǒ zǒu de. Shì gǒu dàizhe wǒ de shǒujī zǒu de!»

### 55 · B1 · 13 lines · ~152 characters · 南方比北方冷？ Nánfāng bǐ běifāng lěng? (Al sud fa più freddo che al nord?)
- Scene: A January evening in a flat south of the great river: a girl from Harbin sits on the sofa in her coat.
- Voices: f (from Harbin) and m (her host): f ends.
- Dialogue: «你们南方比北方还冷！» «不会吧？哈尔滨零下二十五度，这儿五度！» «外边是哈尔滨冷得多，可是家里没有这儿这么冷。» «你们家里多少度？» «二十四度。我们有暖气，在家穿短袖。» «短袖？冬天？» «对，还吃冰棍儿呢！» «我们这儿没有暖气，只能多穿一点儿。» «昨天晚上我穿着羽绒服睡觉，盖了三条被子！» «你开空调了吗？» «开了，可是没有暖气那么舒服。» «那你想回哈尔滨吗？» «想！这儿太冷了，我要回哈尔滨暖和暖和！»
- Last line: «想！这儿太冷了，我要回哈尔滨暖和暖和！ Xiǎng! Zhèr tài lěng le, wǒ yào huí Hā'ěrbīn nuǎnhuo nuǎnhuo!» = Sì! Qui fa troppo freddo, torno a Harbin a scaldarmi un po'!
- Grammar: explained: «没有……这么 méiyǒu…… zhème», «没有……那么 méiyǒu…… nàme» + adjective = A è meno ... di B, non è ... come B: the negative of «比 bǐ»: «家里没有这儿冷 jiā li méiyǒu zhèr lěng»; «还 hái» in a comparison = perfino: «比北方还冷 bǐ běifāng hái lěng»; how much: «冷得多 lěng de duō»; below zero: «零下二十五度 líng xià èrshíwǔ dù»; «暖和暖和 nuǎnhuo nuǎnhuo» = scaldarsi un po': an adjective doubled as a verb (ABAB).
- Words: 南方 nánfāng = il sud; 北方 běifāng = il nord; 哈尔滨 Hā'ěrbīn = Harbin; 零下 líng xià = sotto zero; 暖气 nuǎnqì = riscaldamento; 短袖 duǎnxiù (件) = maglietta a maniche corte; 冰棍儿 bīnggùnr (根) = ghiacciolo; 羽绒服 yǔróngfú (件) = piumino; 盖 gài = coprire; 被子 bèizi (条、床) = coperta imbottita; 空调 kōngtiáo (台) = condizionatore.
- Notes: «不会吧？ Bú huì ba?» = ma no, davvero?; «只能 zhǐ néng» = non resta che; «没有……那么…… méiyǒu…… nàme……» against «没有 méiyǒu» = non avere; «条 tiáo» for long things: trousers, fish, roads, quilts.
- Characters: «被 bèi» and «袖 xiù», «裤 kù» have the clothes sign 衤 (two dots at the right of the stroke): beside 礻 of «祝 zhù».
- Culture: heating by the city in the north (from the middle of November to the middle of March in Beijing), none south of the line of the Qinling mountains and the river Huai (to check with a source); Harbin and its ice lanterns.
- Refs: 54 («比 bǐ»), 31 («度 dù»), 29 («暖和 nuǎnhuo»), 47 («着 zhe»).

### 56 · B1 · revision · 14 lines · ~156 characters · 复习 Fùxí (Ripasso)
- Scene: A bench in the park: two retired people, each with a child to be proud of.
- Voices: f (mother of a son) and m (father of a daughter): m ends.
- Dialogue: «你女儿工作了吗？» «工作了，在银行，比我还忙。» «我儿子是医生。虽然很忙，但是很健康。» «他有女朋友吗？» «刚有一个！他一下班就去找她。» «我女儿也有男朋友了。» «怎么样？你觉得合适吗？» «人不错，就是太爱吃了。昨天来我家，一个人吃了三十个饺子！» «年轻人都这样。我儿子昨天也没在家吃饭。» «他去哪儿了？» «去女朋友家了。他说那儿的饺子比我包的好吃多了！» «你儿子……戴眼镜吗？» «戴。你怎么知道？» «因为饺子是我包的！»
- Last line: «因为饺子是我包的！ Yīnwèi jiǎozi shì wǒ bāo de!» = Perché i ravioli li ho fatti io!
- Sections: 1 comparisons in one table: «比 bǐ», «比……得多 bǐ … de duō», «比……一点儿 bǐ…… yìdiǎnr», «没有……那么 méiyǒu…… nàme», «跟……一样 gēn…… yíyàng», «更 gèng», «还 hái»; the errors «比……很 bǐ…… hěn» and "più" at the wrong place; 2 «就 jiù» and «才 cái» (table: early, late, few, many); 3 pairs of words that hold two halves: «虽然……但是 suīrán…… dànshì», «因为……所以 yīnwèi…… suǒyǐ», «一……就 yī…… jiù», «要是……就 yàoshi…… jiù», «又……又 yòu…… yòu» (table: where each stands, before or after the subject); 4 «对 duì»: right, towards, per (table); 5 the clock and the date in full: 刻, 差, 年月日 (table); 6 «会 huì», «能 néng», «可以 kěyǐ» once more, with «吃不完 chībuwán»; 7 «还 hái» in five senses; 8 the measure words up to now (table: 个 位 双 杯 瓶 碗 盘 张 块 座 件 只 条 把 棵 套 家 本 次 步).
- Notes: new word in the dialogue: «男朋友 nánpéngyou» = ragazzo, fidanzato, «女朋友 nǚpéngyou» = ragazza, fidanzata; «一下班就 yí xià bān jiù» as in 51.
- Refs: 50–55, 32, 39.

## Week 9

### 57 · B1 · 11 lines · ~155 characters · 我家谁最厉害？ Wǒ jiā shéi zuì lìhai? (Chi comanda in casa mia?)
- Scene: Text: the composition of a girl of nine, read aloud in class.
- Voices: f, one voice.
- Dialogue: «我作文的题目是《我家谁最厉害》。» «我家有六口人：爷爷、奶奶、爸爸、妈妈、弟弟和我。» «爸爸是警察，很多人都怕他。» «可是爸爸最怕妈妈。妈妈一说话，他就去洗碗。» «除了爸爸以外，我也怕妈妈。» «那妈妈怕谁呢？怕奶奶。» «奶奶说菜太咸了，妈妈马上再做一个。» «奶奶怕爷爷吗？不怕。除了下棋，爷爷什么都不管。» «奶奶只怕弟弟哭。» «弟弟才八个月，他一哭，全家人都来了。» «所以，我家最厉害的人是弟弟，他还不会说话呢！»
- Last line: «所以，我家最厉害的人是弟弟，他还不会说话呢！ Suǒyǐ, wǒ jiā zuì lìhai de rén shì dìdi, tā hái bú huì shuōhuà ne!» = Perciò in casa mia chi comanda è il mio fratellino, e non sa ancora parlare!
- Grammar: explained: «最 zuì» + adjective or verb = il più: «最高 zuì gāo», «最怕 zuì pà», «最喜欢 zuì xǐhuan»; "the most of" with «的 de»: «我家最厉害的人 wǒ jiā zuì lìhai de rén»; «除了……以外 chúle…… yǐwài», with «也 yě», «还 hái» = oltre a, with «都 dōu» = tranne: «除了爸爸以外，我也怕 chúle bàba yǐwài, wǒ yě pà» against «除了弟弟以外，我们都工作 chúle dìdi yǐwài, wǒmen dōu gōngzuò»; the family counted with «口 kǒu»: «六口人 liù kǒu rén»; titles stand in 《 》.
- Words: 作文 zuòwén (篇) = tema, composizione; 题目 tímù (个、道) = titolo; 最 zuì = il più; 口 kǒu = measure word of family members; 爷爷 yéye (个、位) = nonno (paterno); 警察 jǐngchá (个、位) = poliziotto; 除了 chúle = oltre a, tranne; 以外 yǐwài = eccetto, oltre; 咸 xián = salato; 马上 mǎshàng = subito; 下棋 xiàqí = giocare a scacchi; 管 guǎn = occuparsi di; 哭 kū = piangere; 全 quán = tutto, intero.
- Notes: «厉害 lìhai» of a person who is feared and of one who is good at something; «马上 mǎshàng» = "a cavallo"; «那妈妈怕谁呢？ Nà māma pà shéi ne?»: «呢 ne» in a question one asks oneself; «再做一个 zài zuò yí ge»; the words for the family (table in the note: 爷爷 奶奶 哥哥 姐姐 弟弟 妹妹).
- Characters: «哭 kū» = two mouths and a dog (犬); «咸 xián», «感 gǎn», «喊 hǎn»: the same part inside.
- Culture: three generations in one flat; grandparents who bring up the grandchildren are the rule in many families.
- Refs: 45 («怕 pà»), 51 («一……就 yī…… jiù»), 54 («厉害 lìhai»), 23 («只 zhǐ»).
- Pinyin by hand: «奶奶怕爷爷吗？不怕。除了下棋，爷爷什么都不管。 Nǎinai pà yéye ma? Bú pà. Chúle xiàqí, yéye shénme dōu bù guǎn.»

### 58 · B1 · 13 lines · ~155 characters · 我妈妈丢了！ Wǒ māma diū le! (Ho perso la mamma!)
- Scene: The information desk of a department store: a boy of six, very calm.
- Voices: m (the boy) and f (the lady at the desk): m ends.
- Dialogue: «阿姨，我妈妈丢了！» «别着急，慢慢地说。你叫什么名字？» «我叫乐乐，今年六岁半。» «乐乐，你妈妈长什么样？» «高高的，瘦瘦的，头发长长的，脸圆圆的，鼻子小小的。» «她穿着什么颜色的衣服？» «绿裙子。她说话声音也大大的！» «“各位顾客请注意：请乐乐的妈妈马上到一楼服务台来！”» «阿姨，您要大声地说，她听不见。» «为什么听不见？» «她买鞋的时候特别认真！» «你看，一个穿绿裙子的阿姨正着急地跑来。» «妈妈！你怎么又丢了？»
- Last line: «妈妈！你怎么又丢了？ Māma! Nǐ zěnme yòu diū le?» = Mamma! Ma come, ti sei persa di nuovo?
- Grammar: explained: adjectives doubled: «高高的 gāo gāo de», «长长的 chángcháng de» = bello alto, lungo lungo: they paint, and take no «很 hěn»; two syllables AABB: «高高兴兴 gāogāoxìngxìng», «干干净净 gāngānjìngjìng»; «地 de» after a description and before the verb = -mente: «慢慢地说 mànmàn de shuō», «着急地跑来 zháojí de pǎo lái»: the three de: «的 de» before a noun, «得 de» after a verb, «地 de» before a verb; «又 yòu» = di nuovo, for what has already happened, «再 zài» for what is to come.
- Words: 丢 diū = perdere, perdersi; 着急 zháojí = agitarsi; 乐乐 Lèle = Lele (nome); 正 zhèng = proprio adesso; 地 de = (makes an adverb); 长 zhǎng = crescere, avere un aspetto; 样 yàng = aspetto; 头发 tóufa (根) = capelli; 圆 yuán = rotondo; 鼻子 bízi (个) = naso; 绿 lǜ = verde; 裙子 qúnzi (条) = gonna; 各位 gèwèi = signori, tutti; 顾客 gùkè (个、位) = cliente; 注意 zhùyì = fare attenzione; 服务台 fúwùtái (个) = banco informazioni; 大声 dà shēng = a voce alta; 特别 tèbié = particolarmente; 认真 rènzhēn = con impegno, serio; 跑 pǎo = correre; 又 yòu = di nuovo.
- Notes: «丢 diū» for a thing and for a child; «长什么样？ Zhǎng shénmeyàng?» = che aspetto ha?; «各位 gèwèi» in announcements; the child's point of view: never he is lost; «认真 rènzhēn» = fare sul serio, a school virtue.
- Characters: «跑 pǎo», «跳 tiào», «路 lù», «跟 gēn»: the foot sign ⻊; «绿 lǜ», «红 hóng», «给 gěi»: the silk thread 纟.
- Culture: loudspeakers in shops and stations; bracelets and leashes for small children in the crowd.
- Refs: 36 («发烧 fāshāo»), 27 («得 de»), 29 («长高 zhǎng gāo»), 39 («再 zài»).
- Pinyin by hand: «乐乐，你妈妈长什么样？ Lèle, nǐ māma zhǎng shénmeyàng?» «高高的，瘦瘦的，头发长长的，脸圆圆的，鼻子小小的。 Gāogāo de, shòushòu de, tóufa chángcháng de, liǎn yuányuán de, bízi xiǎoxiǎo de.»

### 59 · B1 · 12 lines · ~154 characters · 快到了！ Kuài dào le! (Ci siamo quasi!)
- Scene: The endless stone steps of a famous mountain: a woman on her way up, a man sitting on a rock.
- Voices: f (climbing) and m (sitting): m ends.
- Dialogue: «请问，这儿离山顶还有多远？» «快到了！再走十分钟！» «太好了！可是一个小时以前，别人也说十分钟。» «他们是年轻人，走得比你快。» «我数了，已经爬了三千级台阶，脚疼死了，腰也疼！» «我这儿还有一瓶矿泉水，给你。加油！» «谢谢！上面有卖水和面包的吗？» «有，不过二十块一瓶，比山下贵得多。» «山顶漂亮吗？» «听说漂亮极了，能看日出，还能看云海。» «好，那我继续爬。您爬了多久？» «我？我爬到这儿就不想爬了。快到了，加油！»
- Last line: «我？我爬到这儿就不想爬了。快到了，加油！ Wǒ? Wǒ pá dào zhèr jiù bù xiǎng pá le. Kuài dào le, jiāyóu!» = Io? Io sono arrivato fin qui e mi è passata la voglia. Ci siamo quasi, forza!
- Grammar: explained: «A离B A lí B» + «远 yuǎn», «近 jìn» = A è lontano da B, vicino a B: no «从 cóng», no «是 shì»: «我家离公司很近 wǒ jiā lí gōngsī hěn jìn», «离山顶还有两公里 lí shāndǐng hái yǒu liǎng gōnglǐ», also for time: «离春节还有十天 lí Chūnjié hái yǒu shí tiān»; «以前 yǐqián» after a length of time = fa: «一个小时以前 yí ge xiǎoshí yǐqián»; «V到 V dào» + place = fino a: «爬到这儿 pá dào zhèr»; «级 jí», «公里 gōnglǐ».
- Words: 离 lí = distare da; 山顶 shāndǐng (个) = cima; 以前 yǐqián = prima, fa; 数 shǔ = contare; 级 jí = gradino (measure word); 台阶 táijiē (级、个) = gradino, scalinata; 脚 jiǎo (只、双) = piede; 腰 yāo = vita, reni; 矿泉水 kuàngquánshuǐ (瓶) = acqua minerale; 加油 jiāyóu = forza!, fare benzina; 听说 tīngshuō = si dice; 日出 rìchū = alba; 云海 yúnhǎi = mare di nuvole; 继续 jìxù = continuare.
- Notes: «快到了 kuài dào le» = the lie of all mountains; «加油 jiāyóu» = "metti olio": at the stadium, before an exam, at the petrol station; «听说 tīngshuō» gives him away; «卖水的 mài shuǐ de» = chi vende acqua (37).
- Characters: «顶 dǐng», «题 tí», «顾 gù», «颜 yán»: the head (页) on the right; «脚 jiǎo», «腿 tuǐ», «脸 liǎn»: the body (月).
- Culture: the five great mountains, Tai Shan with its six or seven thousand steps (to check with a source); people climb at night to see the sun rise; the price of water goes up with the altitude, because porters carry it.
- Refs: 31 («爬山 pá shān»), 54 («比 bǐ»), 43 (duration), 25 («从 cóng»).
- Pinyin by hand: «我数了，已经爬了三千级台阶，脚疼死了，腰也疼！ Wǒ shǔ le, yǐjīng pále sānqiān jí táijiē, jiǎo téngsǐ le, yāo yě téng!» «有，不过二十块一瓶，比山下贵得多。 Yǒu, búguò èrshí kuài yì píng, bǐ shān xià guì de duō.»

### 60 · B1 · 16 lines · ~158 characters · 越买越省钱？ Yuè mǎi yuè shěngqián? (Più compri, più risparmi?)
- Scene: A living room full of boxes, the day after the great sales.
- Voices: m (the husband) and f (the wife): f ends.
- Dialogue: «又来了六个快递？咱们家越来越小了！» «打折啊！越便宜越要买！» «这一箱是什么？这么轻！» «毛巾，二十条，买十条送十条。» «咱们只有两个人啊！这个呢？» «袜子和牙膏，够用三年。» «这么重的是什么？» «卫生纸，一百卷，比超市便宜得多！» «那你一共省了多少钱？» «省了八百多！我越算越高兴！» «花了多少？» «花了……两千三。» «要是不买，咱们能省两千三！» «你不懂，买得越多，省得越多。» «最后这个大箱子里是什么？» «柜子。这么多东西，没地方放啊！»
- Last line: «柜子。这么多东西，没地方放啊！ Guìzi. Zhème duō dōngxi, méi dìfang fàng a!» = Un armadio. Tutta questa roba, non c'è posto dove metterla!
- Grammar: explained: «越来越 yuè lái yuè» + adjective = sempre più: «越来越小 yuè lái yuè xiǎo»; «越……越…… yuè…… yuè……» = più ... più ...: each «越 yuè» right before its verb or adjective, after the subject: «越买越便宜 yuè mǎi yuè piányi», «买得越多，省得越多 mǎi de yuè duō, shěng de yuè duō»; no «很 hěn» with them; «够 gòu» + verb: «够用三年 gòu yòng sān nián»; «买十送十 mǎi shí sòng shí»: how offers are written.
- Words: 快递 kuàidì (个、件) = pacco, corriere; 越来越 yuè lái yuè = sempre più; 越 yuè = più; 打折 dǎzhé = fare sconti; 毛巾 máojīn (条) = asciugamano; 袜子 wàzi (双) = calze; 牙膏 yágāo (管) = dentifricio; 卫生纸 wèishēngzhǐ (卷、包) = carta igienica; 箱 xiāng = scatola, cartone (measure word); 卷 juǎn = rotolo; 省 shěng = risparmiare; 高兴 gāoxìng = contento; 花 huā = spendere, fiore; 懂 dǒng = capire; 最后 zuìhòu = ultimo, alla fine; 柜子 guìzi (个) = armadio.
- Notes: «打八折 dǎ bā zhé» = 20 % di sconto (one pays eight tenths): the opposite of the Italian way; «算 suàn» = calcolare; «花 huā» flower and to spend; «没地方放 méi dìfang fàng» = non c'è posto dove mettere; «多 duō» after a number = e passa: «八百多 bābǎi duō».
- Characters: «省 shěng» = 少 + 目; «懂 dǒng» with the heart (忄); «柜 guì», «椅 yǐ», «桌 zhuō», «床 chuáng»: wood.
- Culture: the eleventh of November, "singles' day": from the four ones (11.11) to the greatest shopping day; in the weeks after, mountains of boxes.
- Refs: 22 («网上 wǎng shang»), 48 («送 sòng»), 38 («要是 yàoshi»), 54 («比……得多 bǐ … de duō»).
- Pinyin by hand: «卫生纸，一百卷，比超市便宜得多！ Wèishēngzhǐ, yìbǎi juǎn, bǐ chāoshì piányi de duō!»

### 61 · B1 · 13 lines · ~159 characters · 把沙发放在哪儿？ Bǎ shāfā fàng zài nǎr? (Dove lo metto il divano?)
- Scene: An empty flat, a removal man with a belt, a sofa three metres long.
- Voices: m (the removal man) and f (the new tenant): m ends.
- Dialogue: «女士，把沙发放在哪儿？它真宽啊！» «把它放在窗户旁边吧，那儿阳光好。书架呢，放在左边。» «一、二、三，抬！……好了。» «不行，挡住窗户了。请把沙发搬到门口。» «门口？那您怎么进来？» «对啊。那把它放在墙角，把桌子放在中间，把灯挂在上面。» «这样，冰箱的门就打不开了。» «那把冰箱搬到厨房去。» «厨房的门太窄，进不去。» «那……把沙发放在卧室，把床放在客厅？» «女士，我能不能说一句话？» «师傅，您经验多，您说吧。» «把沙发送给我吧，我家放得下！»
- Last line: «把沙发送给我吧，我家放得下！ Bǎ shāfā sòng gěi wǒ ba, wǒ jiā fàngdexià!» = Il divano lo regali a me: a casa mia ci sta!
- Grammar: explained: «把 bǎ» + thing + verb + something: what one does to a definite thing: «把沙发放在窗户旁边 bǎ shāfā fàng zài chuānghu pángbiān» = il divano, mettilo accanto alla finestra; needed when the thing changes place («放在 fàng zài», «搬到 bān dào», «送给 sòng gěi»); three conditions: the thing is known (never «把一个沙发» for just any), the verb never stands bare after it (place, person, result or «了 le» must follow), «不 bù», «没 méi», «别 bié», «能 néng» stand before «把 bǎ»; Italian does it with "lo": il divano lo metto qui.
- Words: 女士 nǚshì (位) = signora; 把 bǎ = (brings the object before the verb); 阳光 yángguāng = luce del sole; 书架 shūjià (个) = libreria; 宽 kuān = largo; 抬 tái = sollevare in due; 挡住 dǎngzhù = coprire, sbarrare; 门口 ménkǒu (个) = ingresso; 角 jiǎo (个) = angolo; 中间 zhōngjiān = in mezzo; 窄 zhǎi = stretto; 句 jù = measure word of sentences; 师傅 shīfu (位、个) = maestro (to a workman, a driver); 经验 jīngyàn = esperienza; 进来 jìnlai = entrare; 放得下 fàngdexià = starci (di spazio).
- Notes: «师傅 shīfu» for taxi drivers, workmen, cooks; «您说吧 nín shuō ba» = dica; «放得下 fàngdexià» = c'è posto (48); «说一句话 shuō yí jù huà» = dire una parola; two verbs in the same breath: «搬到……去 bān dào…… qù».
- Characters: «抬 tái», «挡 dǎng», «把 bǎ», «打 dǎ», «拿 ná», «找 zhǎo», «换 huàn»: the hand 扌: what hands do.
- Culture: removals: priced by the flight of stairs, by the lorry; the first thing carried into a new home is lucky, in some places rice, oil or the stove (to check with a source).
- Refs: 45 (direction), 48 (possibility), 46 («给 gěi»), 24 («搬家 bānjiā»).
- Pinyin by hand: «厨房的门太窄，进不去。 Chúfáng de mén tài zhǎi, jìn bu qù.»

### 62 · B1 · 14 lines · ~156 characters · 洗小了 Xǐ xiǎo le (Si è ristretto)
- Scene: Six in the evening: she comes home; he has spent the day being perfect.
- Voices: f (the wife) and m (the husband): m ends.
- Dialogue: «我回来了！你今天做什么了？» «我把家收拾好了！你看，我把地板擦干净了，把被子也叠好了。» «真了不起！垃圾呢？» «我把垃圾扔了，把花也浇了，还把灯修好了。» «碗呢？» «洗了！我还把脏衣服都洗了。» «都洗了？我的白毛衣呢？» «也洗了，用六十度的水洗的，特别干净。» «六十度？！你把它放在哪儿了？» «在这儿。很软，就是有一点儿……» «天啊！你把我的毛衣洗小了！» «别生气，我有一个好办法！» «什么办法？» «你看，把它给咱们的狗穿，正合适！»
- Last line: «你看，把它给咱们的狗穿，正合适！ Nǐ kàn, bǎ tā gěi zánmen de gǒu chuān, zhèng héshì!» = Guarda: mettiamolo al nostro cane, gli sta a pennello!
- Grammar: explained: «把 bǎ» with a result: «把地板擦干净 bǎ dìbǎn cā gānjìng» = pulire il pavimento finché è pulito, «把毛衣洗小了 bǎ máoyī xǐ xiǎo le»: the verb says the action, the word after it what became of the thing; «把…… bǎ……» + verb + «了 le» when it is gone: «把垃圾扔了 bǎ lājī rēng le»; the verbs that never take «把 bǎ»: «有 yǒu», «是 shì», «在 zài», «喜欢 xǐhuan», «知道 zhīdào», «觉得 juéde», «来 lái», «去 qù»; short questions and orders: «把门关上！ Bǎ mén guānshang!».
- Words: 收拾 shōushi = mettere in ordine; 地板 dìbǎn (块) = pavimento; 擦 cā = strofinare; 垃圾 lājī (袋) = spazzatura; 扔 rēng = gettare; 浇 jiāo = annaffiare; 叠 dié = piegare; 修 xiū = riparare; 毛衣 máoyī (件) = maglione; 软 ruǎn = morbido; 生气 shēngqì = arrabbiarsi; 正 zhèng = proprio.
- Notes: «天啊！ Tiān a!» = oddio!; «别生气 bié shēngqì» = non arrabbiarti; «正合适 zhèng héshì» = proprio della misura giusta; «擦 cā» for floor, table, glasses, nose; what the label says: washing at 30 degrees.
- Characters: «垃 lā», «圾 jī», «地 de», «坏 huài», «城 chéng», «墙 qiáng»: the earth (土) on the left; «洗 xǐ», «浇 jiāo», «汤 tāng», «海 hǎi»: water.
- Culture: who does the housework: he and she, in the big cities; the sorting of rubbish in four bins, first of all in Shanghai since 2019 (to check with a source).
- Refs: 61 («把 bǎ»), 41 (results), 34 («办法 bànfǎ»), 19 («谁 shéi»).
- Pinyin by hand: «我把家收拾好了！你看，我把地板擦干净了，把被子也叠好了。 Wǒ bǎ jiā shōushi hǎo le! Nǐ kàn, wǒ bǎ dìbǎn cā gānjìng le, bǎ bèizi yě diéhǎo le.»

### 63 · B1 · revision · 14 lines · ~157 characters · 复习 Fùxí (Ripasso)
- Scene: A kitchen, half past eleven at night: a grandfather and his granddaughter, a birthday cake for tomorrow.
- Voices: f (the girl) and m (the grandfather): m ends.
- Dialogue: «爷爷，你怎么还没睡？» «我越来越睡不着。你呢？» «我饿了。冰箱里有什么？» «除了你奶奶的生日蛋糕，什么都没有。» «那个最大的蛋糕？我能吃一点儿吗？» «不行！离她的生日还有半个小时呢！» «就一小块！我慢慢地吃，不让她听见。» «好吧。来，把灯关了，把盘子给我。» «爷爷，你切得比我的大！» «我是大人啊。……真甜！» «完了，咱们把蛋糕吃了一半！奶奶看见了怎么办？» «没关系，我有办法。把蜡烛都拿来！» «为什么？» «蜡烛越多，她越看不见蛋糕！»
- Last line: «蜡烛越多，她越看不见蛋糕！ Làzhú yuè duō, tā yuè kànbujiàn dàngāo!» = Più candeline ci sono, meno vede la torta!
- Sections: 1 «把 bǎ»: when it is needed, when it may be used, when it is impossible (table: with place, person, result, «了 le»); 2 the three «de» (table: 的, 得, 地, where each stands, an example each); 3 «最 zuì», «更 gèng», «越来越 yuè lái yuè», «越……越 yuè…… yuè» (table); 4 «除了……以外 chúle…… yǐwài» with «也 yě» and with «都 dōu»; 5 «又 yòu» and «再 zài», «还 hái»; 6 «离 lí», «从 cóng», «到 dào», «往 wǎng», «对 duì», «跟 gēn», «给 gěi», «用 yòng», «把 bǎ»: everything that stands before the verb (table); 7 doubling: verbs (看看), adjectives (高高的, 高高兴兴), measure words (天天); 8 the families of characters: 扌, 木, 纟, ⻊, 月, 土, 饣 (table with met words).
- Notes: new words in the dialogue, to name in the opening lines: «切 qiē» = tagliare, «蜡烛 làzhú» = candela, «盘子 pánzi» = piatto, «大人 dàren» = adulto.
- Refs: 57–62, 40, 46.

## Week 10

### 64 · B1 · 9 lines · ~163 characters · 爷爷的电话 Yéye de diànhuà (Il telefono del nonno)
- Scene: Text: a young man tells the story of the telephones of his grandfather, from the only one in the street to the one in his pocket.
- Voices: m, one voice.
- Dialogue: «爷爷给我讲过电话的故事。» «四十年以前，他们那条街只有一部电话，在小商店里。» «有人来电话，店里的阿姨就在楼下喊：“三楼老王，电话！”» «爷爷赶快跑下楼去接。» «后来，家里终于装了电话。爷爷舍不得打，只是每天擦它。» «然后有了手机，又大又重，像一块石头。» «最后，爷爷也学会了用微信，还跟北京的姐姐视频。» «可是昨天傍晚，奶奶做好了饭，他在院子里下棋，没接电话。» «奶奶怎么办呢？她推开窗户，大声喊：“老头子，回家吃饭！”»
- Last line: «奶奶怎么办呢？她推开窗户，大声喊：“老头子，回家吃饭！” Nǎinai zěnme bàn ne? Tā tuīkāi chuānghu, dà shēng hǎn: “Lǎotóuzi, huí jiā chī fàn!”» = E la nonna che ha fatto? Ha aperto la finestra e ha gridato: "Vecchio mio, a casa, si mangia!"
- Grammar: explained: how a story hangs together: «以前 yǐqián», «后来 hòulái», «然后 ránhòu», «最后 zuìhòu», «那时候 nà shíhou» (allora): at the head of the sentence, the verbs unchanged; «后来 hòulái» only for the past, «以后 yǐhòu» also for the future; past habits have no form of their own: Italian imperfetto and passato remoto are the same bare verb: «爷爷每天擦它 yéye měi tiān cā tā»; «了 le» only where one fact closes and the next one follows: too many «了 le» in a story are an Italian mistake.
- Words: 讲 jiǎng = raccontare; 故事 gùshi (个) = storia; 街 jiē (条) = via; 部 bù = measure word of phones, films, machines; 商店 shāngdiàn (家) = negozio; 喊 hǎn = gridare; 赶快 gǎnkuài = in fretta; 接 jiē = rispondere (al telefono), andare a prendere; 后来 hòulái = in seguito; 终于 zhōngyú = finalmente; 装 zhuāng = installare; 舍不得 shěbude = non aver cuore di; 然后 ránhòu = poi; 石头 shítou (块) = pietra; 姐姐 jiějie (个) = sorella maggiore; 傍晚 bàngwǎn = verso sera; 院子 yuànzi (个) = cortile; 推 tuī = spingere; 老头子 lǎotóuzi = vecchio mio (detto al marito).
- Notes: «来电话 lái diànhuà» = arriva una telefonata; «舍不得 shěbude» = dispiace, non si vuole spendere o lasciare; «老头子 lǎotóuzi» between husband and wife, affectionate; «大 dà» of the brick-like first mobiles, called 大哥大; the numbers of years: «四十年以前 sìshí nián yǐqián» = quarant'anni fa.
- Characters: «街 jiē» and «行 xíng»: the crossroads split in two, with something in the middle; «推 tuī», «接 jiē», «把 bǎ»: the hand.
- Culture: the shared telephone of the lane (传呼电话), with an old lady who called people down: real, up to the nineties (to check with a source).
- Refs: 59 («以前 yǐqián»), 57 (a text), 19 («了 le»).
- Pinyin by hand: «然后有了手机，又大又重，像一块石头。 Ránhòu yǒule shǒujī, yòu dà yòu zhòng, xiàng yí kuài shítou.» «最后，爷爷也学会了用微信，还跟北京的姐姐视频。 Zuìhòu, yéye yě xuéhuìle yòng wēixìn, hái gēn Běijīng de jiějie shìpín.»

### 65 · B1 · 12 lines · ~160 characters · 帮我一个忙 Bāng wǒ yí ge máng (Fammi un favore)
- Scene: The canteen of an office in January: she needs a boyfriend for three days.
- Voices: f (who asks) and m (a colleague): m ends.
- Dialogue: «你能帮我一个忙吗？» «当然。什么忙？» «春节快到了，我父母每天问我什么时候结婚。» «他们没给你介绍男朋友吗？» «介绍了六个！我跟他们都见了面，吃了饭，没有一个合适的。» «那我能帮什么忙？» «请你当我的男朋友，陪我回家过年，就三天。» «假的？» «对！你只要笑一笑，陪我爸爸聊聊天，喝喝酒。» «要是他们问，咱们打算什么时候结婚呢？» «你就说：先努力工作，明年再说。礼物我来买！» «行。不过，初四你也得跟我回家，我妈也天天问我！»
- Last line: «行。不过，初四你也得跟我回家，我妈也天天问我！ Xíng. Búguò, chūsì nǐ yě děi gēn wǒ huí jiā, wǒ mā yě tiāntiān wèn wǒ!» = Va bene. Però il quarto giorno vieni anche tu a casa mia: anche mia madre me lo chiede tutti i giorni!
- Grammar: explained: verbs made of verb + object, which split: «见面 jiànmiàn», «帮忙 bāngmáng», «结婚 jiéhūn», «聊天 liáo tiān», «吃饭 chī fàn», «睡觉 shuìjiào», «生气 shēngqì», «请假 qǐngjià»: what counts, measures or finishes goes in the middle: «帮我一个忙 bāng wǒ yí ge máng», «见了面 jiànle miàn», «见过两次面 jiànguo liǎng cì miàn», «聊聊天 liáoliao tiān»; the person never comes after them: «跟他见面 gēn tā jiànmiàn», never «见面他», «跟她结婚 gēn tā jiéhūn», never «结婚她»; «没有一个……的 méiyǒu yí ge…… de» = nemmeno uno.
- Words: 春节 Chūnjié = Capodanno cinese; 父母 fùmǔ = genitori; 结婚 jiéhūn = sposarsi; 介绍 jièshào = presentare; 当 dāng = fare da; 陪 péi = accompagnare, tenere compagnia; 过年 guònián = festeggiare il Capodanno; 假 jiǎ = finto; 笑 xiào = ridere, sorridere; 努力 nǔlì = con impegno; 礼物 lǐwù (份、件) = regalo; 初四 chūsì = il quattro (del primo mese lunare); 天天 tiāntiān = tutti i giorni.
- Notes: «当 dāng» + job or role; «明年再说 míngnián zàishuō» = se ne riparla l'anno prossimo; «礼物我来买 lǐwù wǒ lái mǎi» = al regalo ci penso io; «初一 chūyī», «初二 chū'èr»: the first ten days of a lunar month; «天天 tiāntiān» = «每天 měi tiān».
- Characters: «婚 hūn» = woman (女) + evening (昏): weddings used to be at dusk; «笑 xiào» with the bamboo.
- Culture: the questions at the New Year table; renting a partner for the holidays is a real trade, with prices online (to check with a source).
- Refs: 24 («见面 jiànmiàn»), 45 («帮忙 bāngmáng»), 40 («聊天 liáo tiān»), 26 («过 guò»).
- Pinyin by hand: «假的？ Jiǎ de?» «行。不过，初四你也得跟我回家，我妈也天天问我！ Xíng. Búguò, chūsì nǐ yě děi gēn wǒ huí jiā, wǒ mā yě tiāntiān wèn wǒ!»

### 66 · B1 · 14 lines · ~166 characters · 妈妈的箱子 Māma de xiāngzi (La valigia della mamma)
- Scene: The security check of a railway station in September: an official, a student, a suitcase that weighs more than he does.
- Voices: f (the official) and m (the student): m ends.
- Dialogue: «请把包里的电脑拿出来，检查一下。» «好。手机也要拿出来吗？» «不用。这个大箱子是谁的？» «我的。小心，特别沉！» «里面是什么？机器上看不清楚。» «是我妈妈放进去的，我不知道。» «那请打开，把东西拿出来。» «好吧……三十个鸡蛋，两只鸡，五斤辣椒，一桶油，一袋米……» «还有一把剪刀！剪刀太长，不能带上车。» «那是剪辣椒用的。» «带这么多东西，你要去开饭馆吗？» «不是，我去读大学，第一次离开家乡。» «……都放回去吧。你妈妈真好。» «您看，她还写了纸条：“北京没有鸡。”»
- Last line: «您看，她还写了纸条：“北京没有鸡。” Nín kàn, tā hái xiěle zhǐtiáo: “Běijīng méiyǒu jī.”» = Guardi, ha scritto anche un biglietto: "A Pechino non ci sono polli."
- Grammar: explained: two directions together: verb + where + «来 lái» or «去 qù»: «拿出来 ná chūlai» = tirare fuori (verso chi parla), «放进去 fàng jìnqu» = mettere dentro, «放回去 fàng huíqu» = rimettere a posto, «搬上来 bān shànglai», «跑下去 pǎo xiàqu»; with a place, the place stands before «来 lái», «去 qù»: «跑下楼去 pǎo xià lóu qù», «走进房间来 zǒujìn fángjiān lái»; with «把 bǎ» the object goes before: «把电脑拿出来 bǎ diànnǎo ná chūlai»; «……用的 …yòng de» = che serve per.
- Words: 电脑 diànnǎo (台) = computer; 检查 jiǎnchá = controllare; 沉 chén = pesante; 机器 jīqì (台) = macchina; 打开 dǎkāi = aprire; 辣椒 làjiāo (个、斤) = peperoncino; 桶 tǒng = tanica, secchio (measure word); 袋 dài = sacco (measure word); 米 mǐ = riso crudo, metro; 剪刀 jiǎndāo (把) = forbici; 剪 jiǎn = tagliare con le forbici; 读 dú = leggere, studiare a; 离开 líkāi = lasciare; 家乡 jiāxiāng (个) = paese natale.
- Notes: «读大学 dú dàxué» = fare l'università, beside «上大学 shàng dàxué»; «沉 chén» and «重 zhòng»; «带上车 dài shàng chē» = portare a bordo; «开饭馆 kāi fànguǎn» = aprire un ristorante: one more «开 kāi».
- Characters: «剪 jiǎn» = 前 over a knife (刀); «脑 nǎo» with the body (月); «桶 tǒng» with the wood, though today it is plastic.
- Culture: security checks at every railway and metro station: bags on the belt, knives over a certain length not allowed (to check with a source); the parcels of the mothers.
- Refs: 45 («来 lái», «去 qù»), 61 («把 bǎ»), 64 («跑下楼去 pǎo xià lóu qù»), 41 («看清楚 kàn qīngchu»).
- Pinyin by hand: «里面是什么？机器上看不清楚。 Lǐmiàn shì shénme? Jīqì shang kàn bu qīngchu.»

### 67 · B1 · 15 lines · ~168 characters · 一个号码也不记得 Yí ge hàomǎ yě bú jìde (Non ricordo nemmeno un numero)
- Scene: A pavement in the evening: a man in despair asks a lady for her phone.
- Voices: m (without his phone) and f (a lady): m ends.
- Dialogue: «对不起，能借一下您的手机吗？我的丢了。» «行。您要联系谁？» «我太太……我不记得她的号码！» «连太太的号码都不记得？» «以前我能背二十多个，现在连一个也背不出来。» «那您父母的呢？» «也不记得。都存在手机里，我从来不看。» «公司的呢？» «我连公司在几楼都差点儿忘了！今天真倒霉！» «别紧张，总有一个您记得的吧？» «有！我自己的！» «那就打您自己的，也许有人接。» «通了！……喂？是您拿着我的手机吗？» «是谁？在哪儿？» «是出租车司机。他说，我连包都忘在车上了！»
- Last line: «是出租车司机。他说，我连包都忘在车上了！ Shì chūzūchē sījī. Tā shuō, wǒ lián bāo dōu wàng zài chē shang le!» = È il tassista. Dice che in macchina ho dimenticato perfino la borsa!
- Grammar: explained: «连……都…… lián…… dōu……», «连……也…… lián…… yě……» = perfino, nemmeno: the word one is surprised at stands between the two, whatever its role: subject («连孩子都知道 lián háizi dōu zhīdào»), object («连太太的号码都不记得 lián tàitai de hàomǎ dōu bú jìde»), verb («连看都没看 lián kàn dōu méi kàn»); «都 dōu» or «也 yě» can never be left out; «一……也不 yī…… yě bù» of 39 is the same thought without «连 lián»; «从来不 cónglái bù» = mai (habit), «从来没……过 cónglái méi…… guò» = mai (in life); «差点儿 chàdiǎnr» = quasi, per poco.
- Words: 号码 hàomǎ (个) = numero (di telefono); 联系 liánxì = contattare; 记得 jìde = ricordare; 背 bèi = imparare a memoria; 存 cún = salvare, depositare; 从来 cónglái = da sempre (con «不», mai); 差点儿 chàdiǎnr = per poco; 倒霉 dǎoméi = sfortunato; 紧张 jǐnzhāng = teso, nervoso; 总 zǒng = pure, sempre; 也许 yěxǔ = forse; 通 tōng = dare libero, essere aperto; 司机 sījī (位、个) = autista.
- Notes: «打给 dǎ gěi» + person = chiamare qualcuno; «连公司在几楼都忘了 lián gōngsī zài jǐ lóu dōu wàng le»: a whole clause between the two; «通了 tōng le» = suona, è libero; «占线 zhàn xiàn» = occupato; «倒霉 dǎoméi» of a bad day.
- Characters: «记 jì», «读 dú», «讲 jiǎng», «请 qǐng», «谁 shéi»: the word sign 讠; «码 mǎ» has the horse again for its sound, as «妈 mā» and «吗 ma».
- Culture: what one leaves in taxis: with the car booked by phone, the driver can be reached with a touch; lost property comes back more often than one thinks.
- Refs: 50 («连 lián»), 39 («一……也不 yī…… yě bù»), 46 («借 jiè»), 66 («出来 chūlai»).
- Pinyin by hand: «以前我能背二十多个，现在连一个也背不出来。 Yǐqián wǒ néng bèi èrshí duō ge, xiànzài lián yí ge yě bèibuchūlai.» «也不记得。都存在手机里，我从来不看。 Yě bú jìde. Dōu cún zài shǒujī li, wǒ cónglái bú kàn.»

### 68 · B1 · 14 lines · ~170 characters · 被狗吃了 Bèi gǒu chī le (Se l'è mangiato il cane)
- Scene: A classroom, first hour: a teacher collects the exercise books and gets a story.
- Voices: f (the teacher) and m (a pupil): m ends.
- Dialogue: «上课了，把作业交上来。……你的呢？» «老师，我的作业被狗吃了。» «你们家不是没有狗吗？» «是邻居的狗。它突然跑进来，把本子咬坏了！» «我不太相信。你把咬坏的本子拿来给我看看。» «本子被雨淋湿了，后来被妈妈扔掉了。» «昨天是晴天啊。» «是被楼上浇花的水淋湿的。» «上个星期你说，作业被风吹走了。» «对，那天风特别大，我追了两条街也没追上！» «可是昨天的作业是在网上做的，根本不用本子！» «老师，我还没讲完呢。» «好，你讲。» «狗吃完本子，又把网线咬断了！»
- Last line: «狗吃完本子，又把网线咬断了！ Gǒu chīwán běnzi, yòu bǎ wǎngxiàn yǎoduàn le!» = Il cane, finito il quaderno, ha morso anche il cavo di internet e l'ha tagliato!
- Grammar: explained: «被 bèi» = da, the passive: thing + «被 bèi» + who did it + verb + what became of it: «作业被狗吃了 zuòyè bèi gǒu chī le»; the doer may be left out: «本子被扔掉了 běnzi bèi rēngdiào le»; as with «把 bǎ» the verb does not stand bare; «不 bù», «没 méi» stand before «被 bèi»: «没被偷 méi bèi tōu»; mostly for things that turn out badly, far rarer than the Italian passive; «把 bǎ» and «被 bèi» are the two faces of one fact: «狗把作业吃了 gǒu bǎ zuòyè chī le», «作业被狗吃了 zuòyè bèi gǒu chī le».
- Words: 上课 shàngkè = fare lezione, inizia la lezione; 交 jiāo = consegnare; 被 bèi = da (passive); 突然 tūrán = all'improvviso; 本子 běnzi (个) = quaderno; 咬 yǎo = mordere; 相信 xiāngxìn = credere; 淋 lín = bagnare (la pioggia); 湿 shī = bagnato; 掉 diào = (after a verb) via; 风 fēng = vento; 吹 chuī = soffiare; 追 zhuī = rincorrere; 根本 gēnběn = affatto; 网线 wǎngxiàn (根) = cavo di rete; 断 duàn = spezzarsi.
- Notes: «扔掉 rēngdiào», «吃掉 chīdiào», «忘掉 wàngdiào»: «掉 diào» = via, del tutto; «追上 zhuīshàng» = raggiungere; «根本不 gēnběn bù» = per niente; «你们家不是没有狗吗？ Nǐmen jiā bú shì méiyǒu gǒu ma?» = ma voi non avete un cane!
- Characters: «湿 shī», «淋 lín», «浇 jiāo» with water; «咬 yǎo», «吹 chuī», «喊 hǎn» with the mouth; «被 bèi» with the clothes 衤, because it was a quilt first (55).
- Culture: homework sent by phone and corrected online; the class chat where the teacher writes to the parents every evening.
- Refs: 61, 62 («把 bǎ»), 30 («作业 zuòyè»), 66 (directions).
- Pinyin by hand: «上个星期你说，作业被风吹走了。 Shàng ge xīngqī nǐ shuō, zuòyè bèi fēng chuīzǒu le.» «狗吃完本子，又把网线咬断了！ Gǒu chīwán běnzi, yòu bǎ wǎngxiàn yǎoduàn le!»

### 69 · B1 · 14 lines · ~172 characters · 都卖完了 Dōu màiwán le (È finito tutto)
- Scene: A restaurant with two hundred dishes on the menu, half past eight in the evening.
- Voices: m (a hungry customer) and f (the waitress): f ends.
- Dialogue: «服务员，来一条清蒸鱼，两双筷子。» «对不起，鱼卖完了。» «那来一盘土豆牛肉。» «牛肉叫刚才那个旅行团点完了。» «饺子总有吧？墙上写着“本店的饺子最有名”。» «饺子包好了，可是让老板的孩子们吃光了。» «西红柿炒鸡蛋呢？» «鸡蛋中午就用完了，还没送来。» «菜单上写着两百个菜，你们到底有什么？» «有啤酒，有茶。茶叶是新到的，已经泡好了。» «光喝茶怎么行？你们的厨师呢？» «叫对面的饭店请走了，上星期走的。» «那我也去对面！» «等等，带上我吧！我也还没吃晚饭呢！»
- Last line: «等等，带上我吧！我也还没吃晚饭呢！ Děngděng, dàishàng wǒ ba! Wǒ yě hái méi chī wǎnfàn ne!» = Aspetti, mi porti con Lei! Neanch'io ho ancora cenato!
- Grammar: explained: the passive without any mark, the most frequent of all: thing + verb + result: «鱼卖完了 yú màiwán le» = il pesce è finito, «茶泡好了 chápào hǎo le» = il tè è pronto, «作业写完了 zuòyè xiěwán le»: nobody asks who did it, and «被 bèi» would sound wrong; in speech «叫 jiào» and «让 ràng» may stand for «被 bèi», with the doer always named: «饺子让孩子们吃光了 jiǎozi ràng háizimen chī guāng le»; «到底 dàodǐ» in a question = insomma, alla fin fine; «光 guāng» after a verb = fino all'ultimo, before a verb = soltanto.
- Words: 筷子 kuàizi (双) = bacchette; 清蒸 qīng zhēng = al vapore, senza salse; 土豆 tǔdòu (个) = patata; 刚才 gāngcái = poco fa; 旅行团 lǚxíngtuán (个) = comitiva; 总有 zǒng yǒu = ci sarà pure; 本店 běn diàn = il nostro locale; 光 guāng = del tutto, soltanto; 西红柿 xīhóngshì (个) = pomodoro; 炒 chǎo = saltare in padella; 啤酒 píjiǔ (瓶、杯) = birra; 到底 dàodǐ = insomma; 茶叶 cháyè (盒、斤) = tè in foglie; 泡 pào = mettere in infusione; 厨师 chúshī (个、位) = cuoco; 对面 duìmiàn = di fronte.
- Notes: «西红柿炒鸡蛋 xīhóngshì chǎojīdàn»: the first dish every Chinese learns to cook; «带上我 dàishàng wǒ»; «叫 jiào», «让 ràng», «被 bèi»: three words, one passive; «怎么行？ Zěnme xíng?» = non si può mica.
- Characters: «炒 chǎo», «烧 shāo», «烤 kǎo», «灯 dēng» with the fire at the side; «泡 pào» = water + 包.
- Culture: names of the ways of cooking on the menu: 炒, 红烧, 清蒸, 凉拌: knowing four of them one can read half a menu.
- Refs: 68 («被 bèi»), 41 (results), 46 («让 ràng»), 48 («点 diǎn», «菜单 càidān»).
- Pinyin by hand: «服务员，来一条清蒸鱼，两双筷子。 Fúwùyuán, lái yì tiáo qīngzhēng yú, liǎng shuāng kuàizi.» «饺子包好了，可是让老板的孩子们吃光了。 Jiǎozi bāohǎo le, kěshì ràng lǎobǎn de háizimen chīguāng le.» «西红柿炒鸡蛋呢？ Xīhóngshì chǎo jīdàn ne?» «光喝茶怎么行？你们的厨师呢？ Guāng hē chá zěnme xíng? Nǐmen de chúshī ne?»

### 70 · B1 · revision · 12 lines · ~165 characters · 复习 Fùxí (Ripasso)
- Scene: A police station, nine in the morning: a tall man with a cap and a grievance.
- Voices: m (who reports a theft) and f (a policewoman): f ends.
- Dialogue: «您好！我的自行车被偷了！» «别着急，慢慢说。什么时候丢的？» «昨天夜里。我把它放在楼下，锁得好好的。» «早上呢？» «早上下去一看，车不见了，连那把锁都没有了！» «有没有人看见？» «我问了邻居。有人说，车被一个高高的、戴帽子的人骑走了。» «您记得车是什么颜色的吗？» «当然！是黄的，后来让我女儿画了一只猫。» «黄的，有一只猫……您往窗外看，是不是门口那辆？» «对，就是它！你们真厉害，这么快就找到了！» «先生，我们什么都没找。您是骑着它来的！»
- Last line: «先生，我们什么都没找。您是骑着它来的！ Xiānsheng, wǒmen shénme dōu méi zhǎo. Nín shì qízhe tā lái de!» = Signore, noi non abbiamo cercato niente. Lei è arrivato in sella a quella!
- Sections: 1 the three ways to say a passive: no mark, «被 bèi», «叫 jiào», «让 ràng», beside «把 bǎ» (table: one fact in four sentences); 2 the double directions (table: 上, 下, 进, 出, 回, 过, 起 with 来 and 去, and where the object stands); 3 the verbs that split (table: verb, literal sense, with «了 le», with «过 guò», with a number); 4 «连……都 lián…… dōu», «一……也不 yī…… yě bù», question word + «都 dōu»; 5 words that tell a story: 以前, 后来, 然后, 最后, 突然, 终于 (table); 6 «从来不 cónglái bù» and «从来没……过 cónglái méi…… guò»; 7 two readings: 假, 背, 当, 数, 脏, 还, 重, 长, 觉, 得 (table with the lessons).
- Notes: new words in the dialogue, to name in the opening lines: «自行车 zìxíngchē» = bicicletta, «偷 tōu» = rubare, «夜里 yèli» = di notte, «骑 qí» = andare in bici, a cavallo, «黄 huáng» = giallo, «画 huà» = disegnare, «辆 liàng» = measure word of vehicles.
- Refs: 64–69, 58, 47.
- Pinyin by hand: «早上下去一看，车不见了，连那把锁都没有了！ Zǎoshang xiàqu yí kàn, chē bújiàn le, lián nà bǎ suǒ dōu méiyǒu le!» «我问了邻居。有人说，车被一个高高的、戴帽子的人骑走了。 Wǒ wènle línjū. Yǒu rén shuō, chē bèi yí ge gāogāo de, dài màozi de rén qí zǒu le.»

## Week 11

### 71 · B1 · 13 lines · ~168 characters · 土豆是什么？ Tǔdòu shì shénme? (Che cos'è il tudou?)
- Scene: A night market in Taipei: an Italian who has studied in Beijing buys what he thinks is a portion of potatoes.
- Voices: m (the Italian) and f (the stallholder): m ends.
- Dialogue: «你好！请问，地铁站在哪儿？» «你是说捷运站吧？过了这个路口，右边就是。» «谢谢！你们的夜市不但热闹，而且真香！» «你的中文说得很标准！在哪里学的？» «在北京。所以我会说“出租车”，可是你们叫“计程车”。» «对啊。还有“自行车”，我们叫“脚踏车”。» «真有意思。给我来一份土豆，要大份的。» «好，趁热吃！» «这不是土豆，这是花生啊！» «在台湾，“土豆”就是花生！» «那北京的土豆，你们叫什么？» «叫“马铃薯”。我这儿不卖，隔壁有炸的。» «那我一边吃土豆，一边坐捷运去找马铃薯！»
- Last line: «那我一边吃土豆，一边坐捷运去找马铃薯！ Nà wǒ yìbiān chī tǔdòu, yìbiān zuò jiéyùn qù zhǎo mǎlíngshǔ!» = Allora, mangiando tudou, prendo il metrò e vado in cerca di patate!
- Grammar: explained: «不但……而且…… búdàn…… érqiě……» = non solo ... ma anche: the two halves about the same thing: «不但热闹，而且香 búdàn rènao, érqiě xiāng»; with two subjects «不但 búdàn» stands before the first: «不但我喜欢，而且孩子也喜欢 búdàn wǒ xǐhuan, érqiě háizi yě xǐhuan»; often «还 hái», «也 yě» in the second half; one language, two usages: mainland and Taiwan, both right.
- Words: 捷运 jiéyùn = metropolitana (a Taiwan); 路口 lùkǒu (个) = incrocio; 夜市 yèshì (个) = mercato notturno; 不但 búdàn = non solo; 而且 érqiě = ma anche, inoltre; 中文 Zhōngwén = lingua cinese; 标准 biāozhǔn = corretto, da manuale; 哪里 nǎlǐ = dove (più usato al sud); 计程车 jìchéngchē (辆) = taxi (a Taiwan); 脚踏车 jiǎotàchē (辆) = bicicletta (a Taiwan); 份 fèn = porzione (measure word); 趁热 chèn rè = finché è caldo; 花生 huāshēng (颗、粒) = arachide; 台湾 Táiwān = Taiwan; 马铃薯 mǎlíngshǔ (个) = patata; 隔壁 gébì = porta accanto; 炸 zhá = friggere.
- Notes: «哪里 nǎlǐ» and «哪儿 nǎr»: in the south and in Taiwan without the -r; other pairs in the note: 菠萝 and 凤梨 (ananas), 西红柿 and 番茄 (pomodoro); «标准 biāozhǔn» = like the radio; «趁热 chèn rè»; «我一边……一边…… wǒ yìbiān…… yìbiān……» (40).
- Characters: Taiwan and Hong Kong write the traditional characters: 們 for «们 men», 國 for «国 guó», 車 for «车 chē» (forma tradizionale): one learns to recognise them quickly, as print and handwriting.
- Culture: night markets: stalls until midnight, stinky tofu, oyster omelette; the Taipei metro where one may not eat or drink (to check with a source: then the last line is the joke of an ignorant).
- Aside: three quarters of the way are near: from 76 on you enter B2.
- Refs: 15 («地铁 dìtiě»), 40 («一边 yìbiān»), 69 («土豆 tǔdòu»), 70 («自行车 zìxíngchē»).

### 72 · B1 · 15 lines · ~169 characters · 机器人送饭 Jīqìrén sòng fàn (La cena la porta il robot)
- Scene: The corridor of a hotel, nine in the evening: a robot as tall as a child stands before the door of room 1206.
- Voices: f (the robot) and m (the guest): f ends.
- Dialogue: «您好！我是机器人小白。您的外卖到了，请开门。» «谢谢！怎么拿呢？» «只要输入房间号，我的盖子就会打开。» «一二零六。……开了！» «请把东西取出来，然后按绿色的键。» «你真行！不用睡觉，也不用吃饭。» «只要有电，我就能工作二十个小时。» «你会累吗？会难过吗？» «对不起，我不明白这个问题。» «没关系。再见，小白！» «请等一下。您对我的服务满意吗？» «满意，满意！» «您还没评价呢。请用手指按屏幕上的星星。» «我的面都凉了，等一会儿再说吧！» «只要您给我五颗星，我就走！»
- Last line: «只要您给我五颗星，我就走！ Zhǐyào nín gěi wǒ wǔ kē xīng, wǒ jiù zǒu!» = Basta che mi dia cinque stelle e me ne vado!
- Grammar: explained: «只要……就…… zhǐyào…… jiù……» = basta che: one condition is enough: «只要有电，我就能工作 zhǐyào yǒu diàn, wǒ jiù néng gōngzuò»; «就 jiù» before the verb, after the subject; against «只有……才 zhǐyǒu…… cái» (73), which is the only condition; «会 huì» for what surely follows; «只要 zhǐyào» + price = costa solo («只要三十块 zhǐyào sānshí kuài»: 49).
- Words: 机器人 jīqìrén (个) = robot; 外卖 wàimài (份) = cibo a domicilio; 只要 zhǐyào = basta che; 输入 shūrù = digitare; 盖子 gàizi (个) = coperchio; 取 qǔ = prendere, ritirare (取出来); 绿色 lǜsè = verde; 按 àn = premere; 键 jiàn (个) = tasto; 难过 nánguò = triste; 明白 míngbai = capire; 服务 fúwù = servizio; 满意 mǎnyì = soddisfatto; 评价 píngjià = valutare, recensione; 手指 shǒuzhǐ (根) = dito; 屏幕 píngmù (块、个) = schermo; 星星 xīngxing (颗) = stella; 颗 kē = measure word of small round things.
- Notes: «小白 Xiǎo Bái»: a name for dogs and robots; «你真行！ Nǐ zhēn xíng!» = sei forte!; «对不起，我不明白这个问题 duìbuqǐ, wǒ bù míngbai zhège wèntí»: what machines say; «等一会儿再说 děng yíhuìr zàishuō» = ne riparliamo dopo; «好评 hǎopíng» = recensione positiva.
- Characters: «按 àn», «指 zhǐ», «推 tuī», «提 tí»: the hand; «键 jiàn», «钱 qián», «钟 zhōng»: the metal.
- Culture: delivery robots in hotels: they take the lift by themselves; the reviews with stars, and riders who beg for five of them.
- Refs: 66 («打开 dǎkāi»), 34 («视频 shìpín»), 52 («对 duì»), 41 (results).
- Pinyin by hand: «请把东西取出来，然后按绿色的键。 Qǐng bǎ dōngxi qǔ chūlai, ránhòu àn lǜsè de jiàn.»

### 73 · B1 · 14 lines · ~178 characters · 奶奶家的密码 Nǎinai jiā de mìmǎ (La password della nonna)
- Scene: A village house, a holiday, a grandson who looks only for a signal.
- Voices: m (the grandson) and f (the grandmother): f ends.
- Dialogue: «奶奶，你们农村终于有无线网了！密码是多少？» «先吃面。只有把面吃完，我才告诉你。» «我吃饱了！» «只有把碗洗了，我才说。» «洗好了！快说吧，我同学都在等我呢。» «密码是八位数字，跟一个日子有关系。你猜！» «春节？国庆节？您结婚那天？» «都不对。只有关心我的人才知道。» «再给我一点儿提示吧！» «那天，我从早上忙到晚上，杀了一只鸡，等着全家人回来。» «啊，是您的生日！可是……是几月几号呢？» «只有记得的人才能上网。» «奶奶，您别生气……是下个月吗？» «是今天！你刚才吃的就是长寿面！»
- Last line: «是今天！你刚才吃的就是长寿面！ Shì jīntiān! Nǐ gāngcái chī de jiù shì chángshòumiàn!» = È oggi! Quelli che hai appena mangiato erano gli spaghetti della lunga vita!
- Grammar: explained: «只有……才…… zhǐyǒu…… cái……» = solo se, solo quando: there is no other way: «只有把碗洗了，我才说 zhǐyǒu bǎ wǎn xǐ le, wǒ cái shuō»; «才 cái» is needed, before the verb; compare: «只要你来，我就高兴 zhǐyào nǐ lái, wǒ jiù gāoxìng» (basta che), «只有你来，我才高兴 zhǐyǒu nǐ lái, wǒ cái gāoxìng» (solo se); «V到 V dào» for time: «从早上忙到晚上 cóng zǎoshang máng dào wǎnshang»; «跟……有关系 gēn…… yǒu guānxi» = avere a che fare con.
- Words: 农村 nóngcūn (个) = campagna; 村 cūn = villaggio; 无线网 wúxiàn wǎng (个) = rete senza fili; 密码 mìmǎ (个) = password; 只有 zhǐyǒu = solo se; 同学 tóngxué (个、位) = compagno di classe; 数字 shùzì (个) = cifra; 日子 rìzi (个) = giorno; 有关系 yǒu guānxi = avere a che fare; 猜 cāi = indovinare; 国庆节 Guóqìngjié = festa nazionale (1° ottobre); 杀 shā = uccidere; 关心 guānxīn = voler bene, preoccuparsi per; 提示 tíshì = indizio; 上网 shàngwǎng = andare in internet; 长寿面 chángshòumiàn (碗) = spaghetti della lunga vita.
- Notes: «八位数字 bā wèi shùzì» = otto cifre; why birthdays have noodles: long as the life one wishes; «忙到晚上 máng dào wǎnshang»; the date as a password: eight figures, year, month, day.
- Characters: «密 mì», «安 ān», «家 jiā», «字 zì»: the roof; «村 cūn», «桥 qiáo», «树 shù»: the wood.
- Culture: birthdays: noodles for the old, cake for the young; the lunar birthday of grandparents falls on another day every year.
- Refs: 50 («才 cái»), 72 («只要 zhǐyào»), 18 («生日 shēngrì»), 67 («记得 jìde»).
- Pinyin by hand: «都不对。只有关心我的人才知道。 Dōu bú duì. Zhǐyǒu guānxīn wǒ de rén cái zhīdào.» «啊，是您的生日！可是……是几月几号呢？ Ā, shì nín de shēngrì! Kěshì…… shì jǐ yuè jǐ hào ne?»

### 74 · B1 · 15 lines · ~175 characters · 想不起来 Xiǎngbuqǐlai (Non mi viene in mente)
- Scene: The foyer of a conference centre: a man with a wide smile stops a woman who cannot place him.
- Voices: m (who greets) and f (who does not remember): m ends.
- Dialogue: «好久不见！你看起来一点儿也没变！» «是啊，好久不见！你也……越来越帅了！» «你还在那家大公司上班吗？» «对，还在那儿。你呢？还做……原来的工作？» «还做。对了，你母亲的腿好起来了吗？» «好多了！你……你太太好吗？» «我还没结婚呢。» «说起来真不好意思，我想不起来你的名字了。» «没关系，你猜！» «你姓陈！咱们是中学同学！» «不是，不是。» «那是……旅行的时候认识的？» «也不是。其实咱们没见过面。» «没见过？那你怎么知道我母亲腿疼？» «谁的母亲腿不疼？我是卖保险的，这样聊起来容易得多！»
- Last line: «谁的母亲腿不疼？我是卖保险的，这样聊起来容易得多！ Shéi de mǔqīn tuǐ bù téng? Wǒ shì mài bǎoxiǎn de, zhèyàng liáo qǐlai róngyì de duō!» = Quale madre non ha male alle gambe? Io vendo assicurazioni: così si attacca discorso molto più facilmente!
- Grammar: explained: «起来 qǐlai» beyond "su": to begin and go on («笑起来 xiào qǐlai» = mettersi a ridere, «好起来 hǎo qǐlai» = cominciare a star meglio), to seem when one tries («看起来 kàn qǐlai» = a vederlo, «听起来 tīng qǐlai», «说起来 shuō qǐlai», «吃起来 chī qǐlai»), to come back to mind («想起来 xiǎng qǐlai» = ricordarsi, «想不起来 xiǎngbuqǐlai» = non viene in mente); «想起来 xiǎng qǐlai» (the name comes) against «想出来 xiǎng chūlai» (one invents it: 75). Seen: «其实 qíshí» = in realtà (85).
- Words: 看起来 kàn qǐlai = sembrare (a vedersi); 变 biàn = cambiare; 帅 shuài = bello (di un uomo); 原来 yuánlái = di prima; 母亲 mǔqīn (位) = madre; 说起来 shuō qǐlai = a dirla tutta; 想起来 xiǎng qǐlai = venire in mente; 陈 Chén = Chen (cognome); 中学 zhōngxué (所、个) = scuola media e superiore; 旅行 lǚxíng = viaggiare; 其实 qíshí = in realtà; 保险 bǎoxiǎn (份) = assicurazione; 聊起来 liáo qǐlai = mettersi a chiacchierare; 容易 róngyì = facile.
- Notes: «母亲 mǔqīn» in writing and with respect, «妈妈 māma» in speech; rhetorical: «谁的母亲腿不疼？ Shéi de mǔqīn tuǐ bù téng?» = a chi non fa male?; «好多了 hǎoduō le» = va molto meglio; «帅 shuài» for men, «漂亮 piàoliang» for women and things.
- Characters: «母 mǔ» was a drawing of a woman (女) with two dots for the breasts; «旅 lǚ», «陈 Chén» as wholes.
- Culture: how one covers a forgotten name: with a title (老师, 经理 jīnglǐ), with «您贵姓 nín guìxìng» never; exchanging contacts by scanning a code instead of cards.
- Refs: 24 («好久不见 hǎojiǔ bújiàn»), 41 («想 xiǎng»: 8), 66 («出来 chūlai»), 67 («记得 jìde»).
- Pinyin by hand: «你姓陈！咱们是中学同学！ Nǐ xìng Chén! Zánmen shì zhōngxué tóngxué!»

### 75 · B1 · 14 lines · ~177 characters · 你猜我是谁 Nǐ cāi wǒ shì shéi (Indovina chi sono)
- Scene: A phone call to a woman on a sofa, a cat on her knees: an old trick.
- Voices: m (the caller) and f (at home): f ends.
- Dialogue: «喂，你猜我是谁？» «我听不出来。您是……？» «你连老朋友的声音都听不出来了？» «是小刘吗？» «对对对，我就是小刘！» «小刘啊！你最近怎么样？» «不好！我开车撞了墙，受伤了，在医院里。做手术要先交五千块！» «天啊！你慢慢讲，讲下去。» «我的银行卡也丢了。咱们是老朋友，求求你，借我一点儿！» «行。你把账号告诉我，我记下来。» «六二二二，零八……记下来了吗？快一点儿！» «记下来了。不过，你的声音听起来跟平时不一样。» «我……我嗓子疼，可能感冒了。» «怪不得！骗子，小刘是我家的猫，平时只会说“喵”！»
- Last line: «怪不得！骗子，小刘是我家的猫，平时只会说“喵”！ Guàibude! Piànzi, Xiǎo Liú shì wǒ jiā de māo, píngshí zhǐ huì shuō “miāo”!» = Ecco perché! Truffatore, Xiao Liu è il mio gatto, e di solito dice solo "miao"!
- Grammar: explained: «出来 chūlai» = to make out, to bring forth: «听出来 tīng chūlai» = riconoscere dalla voce, «看出来 kàn chūlai», «想出来 xiǎng chūlai» = inventare; «下去 xiàqu» = to go on: «讲下去 jiǎng xiàqu» = continua, «坚持下去 jiānchíxiàqù»; «下来 xiàlai» = to stay fixed, to calm down: «记下来 jì xiàlai» = annotare, «停下来 tíng xiàlai» = fermarsi, «留下来 liúxia lái» = restare; with «得 de», «不 bù» in the middle: «听得出来 tīng de chūlai», «听不出来 tīngbuchūlai», «讲不下去 jiǎngbuxiàqu».
- Words: 听出来 tīng chūlai = riconoscere (dalla voce); 刘 Liú = Liu (cognome); 受伤 shòushāng = ferirsi; 撞 zhuàng = andare a sbattere; 医院 yīyuàn (家、所) = ospedale; 手术 shǒushù (个、次) = operazione; 讲下去 jiǎng xiàqu = continuare a raccontare; 银行卡 yínhángkǎ (张) = carta di banca; 求 qiú = supplicare; 账号 zhànghào (个) = numero di conto; 记下来 jì xiàlai = annotare; 平时 píngshí = di solito; 老朋友 lǎo péngyou = vecchio amico; 怪不得 guàibude = ecco perché; 骗子 piànzi (个) = truffatore; 喵 miāo = miao.
- Notes: «你猜我是谁 nǐ cāi wǒ shì shéi»: the opening of a famous fraud; the family name given by the victim; «求求你 qiúqiu nǐ»; «怪不得 guàibude» = "non c'è da stupirsi"; «做手术 zuò shǒushù».
- Characters: «账 zhàng», «贵 guì», «费 fèi», «货 huò»: the shell (贝), the money of old; «求 qiú» and «球 qiú».
- Culture: telephone frauds and the campaigns against them: posters in lifts, a police app, the number 96110 (to check with a source).
- Refs: 74 («起来 qǐlai»), 66, 27 («声音 shēngyīn»), 36 («嗓子 sǎngzi»).

### 76 · B2 · 9 lines · ~175 characters · 公园的早上 Gōngyuán de zǎoshang (Il parco al mattino)
- Scene: Text: six in the morning in a city park, a walk with open eyes.
- Voices: f, one voice.
- Dialogue: «早上六点，公园里已经站满了人。» «湖边，几十位老人正在打太极拳，动作慢得像水在流一样。» «树上挂着鸟笼。鸟儿唱着歌，主人坐在下面喝茶。» «一位老先生拿着一支大毛笔，用水在地上写诗。» «太阳一出来，字就不见了。有人说可惜，他笑着回答：“明天再写嘛。”» «最热闹的是合唱队，声音大得像打雷似的。» «八点，老人们提着菜，高高兴兴地回家去了。» «这时候，年轻人才背着电脑，打着哈欠，从地铁站里走出来。» «一位奶奶摇摇头：“年纪轻轻的，怎么不锻炼身体！”»
- Last line: «一位奶奶摇摇头：“年纪轻轻的，怎么不锻炼身体！” Yí wèi nǎinai yáoyao tóu: “Niánjì qīngqīng de, zěnme bú duànliàn shēntǐ!”» = Una nonna scuote la testa: "Così giovani, e non fanno mai ginnastica!"
- Grammar: explained: describing a place: place + verb + «着 zhe» + thing, one sentence after the other, with no «在 zài» and no «有 yǒu» («树上挂着鸟笼 shù shàng guàzhe niǎolóng»); verb + «满了 mǎn le» = pieno di; two actions at once, the first with «着 zhe»: «笑着回答 xiàozhe huídá» = risponde sorridendo, «背着电脑走出来 bèizhe diànnǎo zǒu chūlai» (the Italian gerundio); comparisons by image: «像……一样 xiàng…… yíyàng», «像……似的 xiàng…… shìde»; «得像 de xiàng» after a verb = così ... che sembra.
- Words: 站满 zhàn mǎn = riempirsi (di gente in piedi); 湖 hú (个) = lago; 湖边 húbiān = riva del lago; 老人 lǎorén (个、位) = anziano; 太极拳 tàijíquán = taijiquan; 动作 dòngzuò (个) = movimento; 流 liú = scorrere; 鸟笼 niǎolóng (个) = gabbia per uccelli; 主人 zhǔrén (个、位) = padrone; 支 zhī = measure word of thin things; 毛笔 máobǐ (枝) = pennello da scrittura; 诗 shī (首) = poesia; 太阳 tàiyang (个) = sole; 可惜 kěxī = peccato; 回答 huídá = rispondere; 合唱队 héchàng duì (个、支) = coro; 打雷 dǎléi = tuonare; 似的 shìde = come se; 提 tí = portare in mano; 哈欠 hāqian (个) = sbadiglio; 摇头 yáotóu = scuotere la testa; 年纪 niánjì = età.
- Notes: «嘛 ma» = dai, è ovvio; «年纪轻轻的 niánjìqīngqīng de» = così giovane, with reproach; «打 dǎ» in «打拳 dǎ quán», «打雷 dǎléi», «打哈欠 dǎ hāqian», «打电话 dǎ diànhuà», «打折 dǎzhé»; «可惜 kěxī» = che peccato, against «舍不得 shěbude» (64).
- Characters: writing with water on the ground (地书): the characters live as long as they are wet; «湖 hú», «流 liú» with water.
- Culture: the park at dawn: tai chi, choirs, birds in cages brought out for air; for many retired people a daily appointment.
- Refs: 47 («着 zhe»), 58 («高高兴兴 gāogāoxìngxìng»), 33 («一样 yíyàng»), 8 («公园 gōngyuán»).
- Pinyin by hand: «这时候，年轻人才背着电脑，打着哈欠，从地铁站里走出来。 Zhè shíhou, niánqīngrén cái bēizhe diànnǎo, dǎzhe hāqian, cóng dìtiězhàn li zǒu chūlai.» «早上六点，公园里已经站满了人。 Zǎoshang liù diǎn, gōngyuán li yǐjīng zhànmǎnle rén.» «树上挂着鸟笼。鸟儿唱着歌，主人坐在下面喝茶。 Shù shang guàzhe niǎolóng. Niǎor chàngzhe gē, zhǔrén zuò zài xiàmian hē chá.» «一位老先生拿着一支大毛笔，用水在地上写诗。 Yí wèi lǎo xiānsheng názhe yì zhī dà máobǐ, yòng shuǐ zài dìshang xiě shī.» «八点，老人们提着菜，高高兴兴地回家去了。 Bā diǎn, lǎorénmen tízhe cài, gāogāoxìngxìng de huí jiā qù le.» «一位奶奶摇摇头：“年纪轻轻的，怎么不锻炼身体！” Yí wèi nǎinai yáoyao tóu: “Niánjì qīngqīng de, zěnme bú duànliàn shēntǐ!”»

### 77 · B2 · revision · 13 lines · ~189 characters · 复习 Fùxí (Ripasso)
- Scene: The entrance of a gym in a shopping street: a very thin salesman with leaflets in his hand.
- Voices: m (the salesman) and f (a passer-by): m ends.
- Dialogue: «女士，只要办一张卡，三个月您就能瘦下来！» «真的吗？每天要练多长时间？» «一个小时。只要坚持下去，谁都看得出来！» «可是我一跑起来，就想停下来。» «没关系！我们的健身房不但有跑步机，而且有游泳池，练起来一点儿也不累。» «你看起来很瘦，你每天都练吗？» «当然！只有每天锻炼，身体才能健康！» «那这张照片上的胖子是谁？» «是我，两年以前的我！» «变化真大！你是怎么瘦下来的？跑步还是游泳？» «说起来不好意思……都不是。» «那你是怎么做到的？» «我每天从早到晚站在这儿卖卡，连吃饭的时间都没有！»
- Last line: «我每天从早到晚站在这儿卖卡，连吃饭的时间都没有！ Wǒ měi tiān cóngzǎo-dàowǎn zhàn zài zhèr mài kǎ, lián chī fàn de shíjiān dōu méiyǒu!» = Sto qui in piedi a vendere tessere dalla mattina alla sera: non ho nemmeno il tempo di mangiare!
- Sections: 1 conditions: «只要……就 zhǐyào…… jiù», «只有……才 zhǐyǒu…… cái», «要是……就 yàoshi…… jiù» (table: enough, necessary, possible); 2 «起来 qǐlai», «下来 xiàlai», «下去 xiàqu», «出来 chūlai»: up and down, and what they become (table: direction, extended sense, with «不 bù» in the middle); 3 «不但……而且 búdàn…… érqiě», «除了……以外 chúle…… yǐwài», «又……又 yòu…… yòu»; 4 describing a place: «着 zhe», «满 mǎn», «像……似的 xiàng…… shìde»; 5 «就 jiù» and «才 cái» once more; 6 how the mainland and Taiwan name the same things (table: 地铁 and 捷运, 出租车 and 计程车, 自行车 and 脚踏车, 土豆 and 马铃薯); 7 rhetorical questions: «不是……吗？ Bú shì…… ma?», «谁……不……？ Shéi…… bù……?», «怎么行？ Zěnme xíng?».
- Notes: new words in the dialogue, to name in the opening lines: «办卡 bàn kǎ» = fare la tessera, «坚持 jiānchí» = tener duro, «停 tíng» = fermarsi, «健身房 jiànshēnfáng» = palestra, «游泳池 yóuyǒngchí» = piscina, «胖子 pàngzi» = ciccione, «跑步机 pǎobùjī» = tapis roulant, «变化 biànhuà» = cambiamento.
- Refs: 71–76, 54, 67.
- Pinyin by hand: «真的吗？每天要练多长时间？ Zhēn de ma? Měi tiān yào liàn duō cháng shíjiān?» «一个小时。只要坚持下去，谁都看得出来！ Yí ge xiǎoshí. Zhǐyào jiānchí xiàqu, shéi dōu kàndechūlai!»

## Week 12

### 78 · B2 · 15 lines · ~176 characters · 过年的问题 Guònián de wèntí (Le domande di Capodanno)
- Scene: The table of the New Year's dinner: an uncle with many questions, a niece with a good memory.
- Voices: m (the uncle) and f (the niece): m ends.
- Dialogue: «一年没见，有对象了吗？» «恭喜发财！还没有呢。» «都二十九岁了，要求别太高。你不急，你父母急啊！» «叔叔，您吃点儿水果。» «工资呢？一个月挣多少？» «够花了。» «够花是多少？老张的女儿去年就买房了！» «她真了不起。» «你打算什么时候回来？大城市压力大！» «不管在哪儿，工作都一样忙。» «我是关心你！无论谁问你，都是为你好。» «我也很关心您。今年体检了吗？» «还没有……我一般不去。» «血压还高吗？还抽烟吗？您说要减肥，瘦了几斤？» «吃菜，吃菜！过年的时候，不管什么问题，都明天再说！»
- Last line: «吃菜，吃菜！过年的时候，不管什么问题，都明天再说！ Chī cài, chī cài! Guònián de shíhou, bùguǎn shénme wèntí, dōu míngtiān zàishuō!» = Mangia, mangia! A Capodanno qualunque problema si rimanda a domani!
- Grammar: explained: «不管……都…… bùguǎn…… dōu……», «无论……都…… wúlùn…… dōu……» = qualunque, comunque, che ... o no: after them there must be a question word («不管谁 bùguǎn shéi», «无论怎么说 wúlùn zěnme shuō»), a choice («不管你来不来 bùguǎn nǐ lái bu lái», «不管贵还是便宜 bùguǎn guì háishi piányi») or «多 duō» + adjective («不管多忙 bùguǎn duō máng»); «都 dōu» or «也 yě» in the second half cannot be left out; no congiuntivo; «不管 bùguǎn» in speech, «无论 wúlùn» also in writing; «为你好 wèi nǐ hǎo» = per il tuo bene.
- Words: 对象 duìxiàng (个) = fidanzato, fidanzata; 恭喜发财 gōngxǐ fācái = auguri di prosperità; 要求 yāoqiú (个) = pretesa, esigenza; 水果 shuǐguǒ (个、种) = frutta; 买房 mǎifáng = comprare casa; 工资 gōngzī (份) = stipendio; 挣 zhèng = guadagnare; 压力 yālì = pressione, stress; 不管 bùguǎn = non importa, qualunque; 无论 wúlùn = qualunque; 为 wèi = per; 体检 tǐjiǎn = fare un controllo medico; 一般 yìbān = di solito; 血压 xuèyā = pressione del sangue; 减肥 jiǎnféi = dimagrire.
- Notes: «都二十九岁了 dōu èrshíjiǔ suì le» = hai già ventinove anni: «都 dōu» = già; «要求别太高 yāoqiú bié tài gāo»; the turn: she answers care with care; «够花了 gòu huā le» as a wall; «老张的女儿 lǎo zhāng de nǚ'ér»: the daughter of the others, a legend of every family.
- Characters: «急 jí», «意 yì», «想 xiǎng», «忘 wàng», «您 nín»: the heart below; «财 cái», «贵 guì», «账 zhàng»: the shell.
- Culture: the dinner of New Year's Eve (年夜饭), the red envelopes (红包), the question about marriage: every year the same articles in the papers.
- Refs: 57 («都不管 dōu bùguǎn»), 65 («过年 guònián»), 54 («厉害 lìhai»), 36 («抽烟 chōuyān»).
- Pinyin by hand: «够花是多少？老张的女儿去年就买房了！ Gòu huā shì duōshao? Lǎo Zhāng de nǚ'ér qùnián jiù mǎi fáng le!»

### 79 · B2 · 13 lines · ~174 characters · 秘密 Mìmì (Il segreto)
- Scene: A noodle shop with six stools: a young journalist, an old cook, a pot that has never been cold.
- Voices: m (the journalist) and f (the cook): m ends.
- Dialogue: «大妈，您做的面太香了！汤里放了什么料？» «这是秘密，从我奶奶的奶奶那儿传下来的。» «能告诉我一点儿吗？我是记者，想写一篇文章。» «不行。即使你天天来采访，我也不说。» «要是有人给您十万块呢？» «就算给我一百万，我也不卖！» «您儿子总知道吧？» «我去年才教他。我说，即使是老婆，也不能告诉！» «他也在店里吗？» «在后边厨房，正对着手机说话呢。» «在给朋友打电话？» «不是，他说叫什么……“直播”。直播是什么？» «大妈，就是现在有三万个观众，正在看您家的汤放什么料！»
- Last line: «大妈，就是现在有三万个观众，正在看您家的汤放什么料！ Dàmā, jiù shì xiànzài yǒu sānwàn ge guānzhòng, zhèngzài kàn nín jiā de tāng fàng shénme liào!» = Signora, vuol dire che in questo momento trentamila spettatori guardano che cosa mette nel Suo brodo!
- Grammar: explained: «即使……也…… jíshǐ…… yě……» = anche se, neanche se: a supposition pushed to the limit: «即使你天天来，我也不说 jíshǐ nǐ tiāntiān lái, wǒ yě bù shuō»; «就算……也…… jiùsuàn…… yě……» the same in speech; compare with «虽然……但是…… suīrán…… dànshì……» (a fact: benché) and «不管……都…… bùguǎn…… dōu……» (any case); «传下来 chuán xiàlai» = tramandare (75).
- Words: 料 liào = ingrediente; 秘密 mìmì (个) = segreto; 传 chuán = trasmettere; 记者 jìzhě (个、位) = giornalista; 篇 piān = measure word of texts; 文章 wénzhāng (篇) = articolo; 即使 jíshǐ = anche se; 采访 cǎifǎng = intervistare; 就算 jiùsuàn = anche se, mettiamo pure che; 教 jiāo = insegnare; 老婆 lǎopo (个) = moglie (parlato); 直播 zhíbō = diretta (in rete); 观众 guānzhòng (个、位) = spettatore.
- Notes: «大妈 dàmā» for a woman of one's mother's age, in the north; «老婆 lǎopo», «太太 tàitai», «妻子 qīzi»: three wives, three registers; «奶奶的奶奶 nǎinai de nǎinai»; «叫什么…… jiào shénme……» = come si chiama ...
- Characters: «众 zhòng» = three people (人); «从 cóng», «人 rén»: one, two, three; «料 liào» with the rice (米).
- Culture: small places with one dish and a queue; young people who film everything that is cooked.
- Refs: 42 («节目 jiémù»), 50 («才 cái»), 75 («下来 xiàlai»).

### 80 · B2 · 14 lines · ~180 characters · 来都来了 Lái dōu lái le (Già che ci siamo)
- Scene: The gate of a famous pagoda, after four hours of motorway: a couple and a sheet of green cloth thirty metres high.
- Voices: f (the wife) and m (the husband): m ends.
- Dialogue: «到了！……怎么牌子上写着“正在维修”？» «塔被布盖着，什么都看不见。» «那怎么办？开了四个小时的车呢！» «来都来了。既然到了门口，就进去看看吧。» «门票两百，真不便宜。» «既然买了票，就听听导游的介绍吧。» «他说这座塔很古老，有一千三百年的历史。» «既然看不见塔，就跟布照一张相吧！» «笑一笑！一、二、三！……下雨了。» «既然下雨了，就去商店买点儿纪念品吧。» «这个小塔要一百二十块！» «买吧，来都来了！» «今天花了快六百块，到底看见了什么？» «看见了小塔啊！跟真的一模一样，而且没有布！»
- Last line: «看见了小塔啊！跟真的一模一样，而且没有布！ Kànjiànle xiǎo tǎ a! Gēn zhēn de yìmú-yíyàng, érqiě méiyǒu bù!» = Abbiamo visto la pagoda piccola! È identica a quella vera, e senza telo!
- Grammar: explained: «既然……就…… jìrán…… jiù……» = visto che, dato che, già che: the first half is a fact both know, the second a conclusion or an invitation; compare «因为……所以…… yīnwèi…… suǒyǐ……» (it explains why) and «既然……就…… jìrán…… jiù……» (it draws the consequence); «V都V了 V dōu V le» = ormai: «来都来了 lái dōu lái le» = ormai siamo qui, «买都买了 mǎi dōu mǎi le» = ormai l'ho comprato.
- Words: 牌子 páizi (块) = cartello; 维修 wéixiū = riparare, manutenzione; 塔 tǎ (座) = pagoda, torre; 布 bù (块) = stoffa; 既然 jìrán = visto che; 门票 ménpiào (张) = biglietto d'ingresso; 导游 dǎoyóu (个、位) = guida turistica; 古老 gǔlǎo = antico; 历史 lìshǐ (段) = storia; 照相 zhàoxiàng = fare una foto; 纪念品 jìniànpǐn (个、件) = ricordo; 一模一样 yìmú-yíyàng = identico.
- Notes: «来都来了 lái dōu lái le»: the most famous four syllables of Chinese tourism, half wisdom, half surrender; «真不便宜 zhēn bù piányi»; «一模一样 yìmú-yíyàng»; «快六百块 kuài liùbǎi kuài» = quasi 600: 400 + 120 + ...: the sum in the note must be true: two tickets 400, the little pagoda 120, 60 for the car park, not told.
- Characters: «塔 tǎ» = earth (土) with a right half that gives the sound; «布 bù», «帽 mào», «带 dài»: the cloth (巾).
- Culture: famous sites under repair, copies in the shop, crowds on national holidays; what one must have seen to be "arrived".
- Refs: 26 («快 kuài»), 47 («着 zhe»), 68 («被 bèi»), 69 («到底 dàodǐ»).
- Pinyin by hand: «既然看不见塔，就跟布照一张相吧！ Jìrán kànbujiàn tǎ, jiù gēn bù zhào yì zhāng xiàng ba!»

### 81 · B2 · 12 lines · ~177 characters · 一包纸巾 Yì bāo zhǐjīn (Un pacchetto di fazzoletti)
- Scene: A hawker centre in Singapore at noon: a visitor finds the only empty table.
- Voices: m (the visitor) and f (a local office worker): f ends.
- Dialogue: «太好了，这儿有一张空桌子！» «先生，对不起，这个座位已经有人了。» «有人？我只看见一包纸巾。» «对啊！在新加坡，纸巾就等于人。» «这是什么规矩？» «买饭以前，先用纸巾占座位。对我们来说，这很普通。» «对我来说，纸巾是擦嘴的！» «您是第一次来小贩中心吗？» «对。这儿有中国菜、印度菜、马来菜，还能听见各种语言！» «对我们来说，一句话里有华语、英语和马来语，也不奇怪。» «太有意思了！不过……我刚才把咖啡碰倒了，用了几张纸巾。» «那可不是我的。您看，它的主人端着饭回来了！»
- Last line: «那可不是我的。您看，它的主人端着饭回来了！ Nà kě bú shì wǒ de. Nín kàn, tā de zhǔrén duānzhe fàn huílai le!» = Mica sono miei. Guardi, il padrone sta tornando con il suo vassoio!
- Grammar: explained: «对……来说 duì…… lái shuō» = per, dal punto di vista di: at the head, before the opinion; compare «对 duì» + person + verb (52) and «关于 guānyú» (94); «等于 děngyú» = equivale a; «可 kě» before «不 bù», «是 shì» = mica, davvero (speech); «碰倒 pèngdǎo» = rovesciare.
- Words: 空 kōng = vuoto; 座位 zuòwèi (个) = posto a sedere; 包 bāo = pacchetto (measure word); 纸巾 zhǐjīn (张、包) = fazzoletto di carta; 新加坡 Xīnjiāpō = Singapore; 等于 děngyú = equivalere a; 规矩 guīju (个) = regola, usanza; 占 zhàn = occupare; 对……来说 duì…… lái shuō = per, secondo; 普通 pǔtōng = normale, comune; 小贩 xiǎofàn (个) = venditore ambulante; 中心 zhōngxīn (个) = centro; 印度 Yìndù = India; 马来 Mǎlái = malese; 各种 gèzhǒng = di ogni tipo; 语言 yǔyán (种、门) = lingua; 华语 Huáyǔ = cinese mandarino (a Singapore); 碰倒 pèngdǎo = rovesciare urtando; 端 duān = reggere con le mani.
- Notes: «华语 Huáyǔ» in Singapore and Malaysia, «普通话 pǔtōnghuà» on the mainland, «国语 Guóyǔ» in Taiwan, «中文 Zhōngwén» everywhere: one language, four names; taxis there are «德士 déshì», the market «巴刹 bāshā»: words that came from Malay; «先生，对不起 xiānsheng, duìbuqǐ»; «可 kě» colours the sentence.
- Characters: Singapore writes the simplified characters, as the mainland does.
- Culture: hawker centres, on the list of the intangible heritage of humanity since 2020 (to check with a source); to keep a place with a packet of tissues is called "chope" in the English of the island.
- Refs: 71 (one language, more usages), 52 («对 duì»), 61 («把 bǎ»), 19 («奇怪 qíguài»).
- Pinyin by hand: «太好了，这儿有一张空桌子！ Tài hǎo le, zhèr yǒu yì zhāng kōng zhuōzi!» «太有意思了！不过……我刚才把咖啡碰倒了，用了几张纸巾。 Tài yǒu yìsi le! Búguò…… wǒ gāngcái bǎ kāfēi pèngdǎo le, yòngle jǐ zhāng zhǐjīn.»

### 82 · B2 · 16 lines · ~178 characters · 想吃什么就吃什么 Xiǎng chī shénme jiù chī shénme (Mangio quello che voglio)
- Scene: A living room, the first evening of a man's retirement; his wife packs something in the next room.
- Voices: m (the husband) and f (the wife): f ends.
- Dialogue: «老伴，从今天起，我退休了！自由了！» «恭喜恭喜！你有什么计划？» «没有计划！想几点起，就几点起！» «真让人羡慕。那明天早上呢？» «我要睡到十点，谁也别叫我。» «好。午饭想吃什么？» «想吃什么就吃什么！鱼、排骨、烤鸭，都行！» «那谁做呢？» «这个……谁会做谁做！» «会做的人明天没空儿。» «没空儿？你去哪儿？» «我三年以前就退休了，想跟谁去玩儿，就跟谁去玩儿。» «你要出门？去几天？» «跟楼下的姐妹们去云南旅游，十天，机票都订好了。» «十天？！那我吃什么？» «你不是自由了吗？冰箱里有什么，就吃什么！»
- Last line: «你不是自由了吗？冰箱里有什么，就吃什么！ Nǐ bú shì zìyóu le ma? Bīngxiāng li yǒu shénme, jiù chī shénme!» = Non eri libero? Mangi quello che c'è in frigo!
- Grammar: explained: the same question word twice = quello che, chi, dove, come (uno vuole): «想吃什么就吃什么 xiǎng chī shénme jiù chī shénme» = mangio quello che voglio, «谁会做谁做 shéi huì zuò shéi zuò» = cucina chi sa farlo, «你去哪儿，我就去哪儿 nǐ qù nǎr, wǒ jiù qù nǎr»: the second points to the first; «就 jiù» often between; «从……起 cóng…… qǐ» = a partire da; «都 dōu» = già: «机票都订好了 jīpiào dōu dìng hǎo le».
- Words: 老伴 lǎobàn (个) = compagno, compagna di una vita; 恭喜 gōngxǐ = congratulazioni; 午饭 wǔfàn (顿) = pranzo; 退休 tuìxiū = andare in pensione; 自由 zìyóu = libero; 计划 jìhuà (个) = programma, piano; 羡慕 xiànmù = invidiare (con simpatia); 烤鸭 kǎoyā (只) = anatra arrosto; 空儿 kòngr = tempo libero; 玩儿 wánr = divertirsi, giocare; 出门 chūmén = uscire, partire; 妹妹 mèimei (个) = sorella minore; 姐妹 jiěmèi (个) = sorelle, amiche; 云南 Yúnnán = Yunnan; 旅游 lǚyóu = viaggiare per turismo; 机票 jīpiào (张) = biglietto aereo; 订 dìng = prenotare.
- Notes: two tones of one character: «空儿 kòngr» = tempo libero, «空 kōng» of 81 = vuoto; «让人羡慕 ràngrénxiànmù» = fa invidia; «老伴 lǎobàn», «老头子 lǎotóuzi»; retirement at sixty or before: from 2025 the age rises step by step (to check with a source).
- Characters: «烤 kǎo», «烧 shāo», «炒 chǎo» once more; «玩 wán», «理 lǐ», «球 qiú»: the jade 王 on the left.
- Culture: groups of retired women who travel, dance and take photographs with scarves in the wind; Yunnan and its flowers.
- Refs: 39 («什么都 shénme dōu»), 63 («睡不着 shuìbuzháo»), 81 («空 kōng»), 80 («都 dōu»).
- Pinyin by hand: «老伴，从今天起，我退休了！自由了！ Lǎobàn, cóng jīntiān qǐ, wǒ tuìxiū le! Zìyóu le!» «没有计划！想几点起，就几点起！ Méiyǒu jìhuà! Xiǎng jǐ diǎn qǐ, jiù jǐ diǎn qǐ!» «真让人羡慕。那明天早上呢？ Zhēn ràng rén xiànmù. Nà míngtiān zǎoshang ne?» «会做的人明天没空儿。 Huì zuò de rén míngtiān méi kòngr.» «没空儿？你去哪儿？ Méi kòngr? Nǐ qù nǎr?»

### 83 · B2 · 15 lines · ~185 characters · 我非学会不可！ Wǒ fēi xuéhuì bùkě! (Devo imparare a tutti i costi!)
- Scene: The training ground of a driving school: a lady of seventy-two at the wheel, an instructor who holds on to the door.
- Voices: f (the pupil) and m (the instructor): f ends.
- Dialogue: «教练，今天我非学会倒车不可！» «大妈，别急，先系好安全带。» «系好了。我学了八个月，同学们都毕业了。» «慢慢往后倒……转弯……踩刹车！停！» «又怎么了？» «差点儿撞到树。咱们不得不再练一次。» «那就再来！我不怕失败！» «您为什么非拿驾照不可呢？您儿子不是会开吗？» «他不能不上班啊。我得自己会开，否则哪儿也去不了。» «您想去哪儿？» «去看美丽的大草原！年轻的时候，我老伴说要开车带我去。» «那怎么不让他开？» «他考了九次，还没考上呢！» «那您呢？考过几次了？» «也是九次。这次我非比他先考上不可！»
- Last line: «也是九次。这次我非比他先考上不可！ Yě shì jiǔ cì. Zhè cì wǒ fēi bǐ tā xiān kǎoshàng bùkě!» = Nove anch'io. Questa volta devo passare prima di lui a tutti i costi!
- Grammar: explained: two negations that make a strong yes: «非……不可 fēi…… bùkě» = bisogna assolutamente, a tutti i costi; «不得不 bùdébù» = essere costretto a; «不能不 bù néng bù» = non poter non; «没有人不…… méiyǒu rén bù……» = tutti; «否则 fǒuzé» = altrimenti, at the head of the second half; «考上 kǎoshàng» = superare l'esame, essere ammesso.
- Words: 教练 jiàoliàn (个、位) = allenatore, istruttore; 非……不可 fēi…… bùkě = a tutti i costi; 倒车 dàochē = fare retromarcia; 系 jì = allacciare; 安全带 ānquándài (条) = cintura di sicurezza; 毕业 bìyè = diplomarsi, finire la scuola; 转弯 zhuǎnwān = girare, svoltare; 踩 cǎi = pestare; 刹车 shāchē = freno, frenare; 不得不 bùdébù = essere costretto a; 失败 shībài = fallire, fallimento; 驾照 jiàzhào (本、个) = patente; 否则 fǒuzé = altrimenti; 美丽 měilì = bello (scritto e solenne); 草原 cǎoyuán (个、片) = prateria; 考上 kǎoshàng = superare (un esame).
- Notes: «系 jì» is jì here, xì in other words; «倒 dào» (to reverse, to pour), dǎo (to fall: 81); «大妈 dàmā»; «又怎么了？ Yòu zěnme le?»; «拿驾照 ná jiàzhào» = prendere la patente.
- Characters: «驾 jià» with the horse (马) below: one used to drive horses; «踩 cǎi» with the foot.
- Culture: driving licences and the great number of pupils over sixty since the age limit was lifted in 2020 (to check with a source); four exams.
- Refs: 51 («会 huì»), 67 («差点儿 chàdiǎnr»), 38 («要是 yàoshi»), 82 («老伴 lǎobàn»).
- Pinyin by hand: «教练，今天我非学会倒车不可！ Jiàoliàn, jīntiān wǒ fēi xuéhuì dàochē bùkě!» «大妈，别急，先系好安全带。 Dàmā, bié jí, xiān jìhǎo ānquándài.» «系好了。我学了八个月，同学们都毕业了。 Jìhǎo le. Wǒ xuéle bā ge yuè, tóngxuémen dōu bìyè le.» «慢慢往后倒……转弯……踩刹车！停！ Mànmàn wǎng hòu dào…… zhuǎnwān…… cǎi shāchē! Tíng!» «他不能不上班啊。我得自己会开，否则哪儿也去不了。 Tā bù néng bú shàngbān a. Wǒ děi zìjǐ huì kāi, fǒuzé nǎr yě qùbuliǎo.» «去看美丽的大草原！年轻的时候，我老伴说要开车带我去。 Qù kàn měilì de dà cǎoyuán! Niánqīng de shíhou, wǒ lǎobàn shuō yào kāichē dài wǒ qù.» «那您呢？考过几次了？ Nà nín ne? Kǎoguo jǐ cì le?»

### 84 · B2 · revision · 16 lines · ~178 characters · 复习 Fùxí (Ripasso)
- Scene: The office of a manager, a Thursday in July: an employee with a sad face and a very big bag.
- Voices: m (the employee) and f (the manager): f ends.
- Dialogue: «经理，我想请三天假。» «为什么？» «我奶奶病了，我非回去看她不可。» «去年夏天，你奶奶不是也病了吗？» «对我来说，奶奶最重要。即使没有工资，我也得去。» «既然这样，就去吧。什么时候走？» «下午就走。票都买好了。» «你奶奶住在哪儿？» «在海南，离海边不远。» «包里怎么有泳衣和太阳镜？» «这个……奶奶让我带的。无论我什么时候去，她都让我陪她去海边。» «病人还能游泳？» «医生说，海水对腿有好处。» «真巧，你奶奶早上给公司打电话了。» «……她说什么？» «她说，不管多忙，你今年也得去看她一次！»
- Last line: «她说，不管多忙，你今年也得去看她一次！ Tā shuō, bùguǎn duō máng, nǐ jīnnián yě děi qù kàn tā yí cì!» = Ha detto che, per quanto tu sia occupato, almeno una volta quest'anno devi andare a trovarla!
- Sections: 1 "anche se" in five ways: «虽然 suīrán», «即使 jíshǐ», «就算 jiùsuàn», «不管 bùguǎn», «无论 wúlùn» (table: a fact, a supposition, any case; what follows; the word that answers in the second half); 2 the causes: «因为 yīnwèi», «既然 jìrán», «所以 suǒyǐ» (table); 3 conditions and necessity: «只要 zhǐyào», «只有 zhǐyǒu», «非……不可 fēi…… bùkě», «不得不 bùdébù», «否则 fǒuzé» (table); 4 the question words that do not ask: with «都 dōu», with «也 yě», twice (table); 5 «对 duì» in six uses; 6 the names of Chinese: 中文, 汉语, 普通话, 国语, 华语 (table: where and when); 7 two readings: 空, 倒, 系, 教, 为 (table).
- Notes: new words in the dialogue, to name in the opening lines: «请假 qǐngjià» = chiedere un permesso, «夏天 xiàtiān» = estate, «经理 jīnglǐ» = direttore, «下午 xiàwǔ» = pomeriggio, «海边 hǎi biān» = riva del mare, «泳衣 yǒngyī» = costume da bagno, «太阳镜 tàiyángjìng» = occhiali da sole, «好处 hǎochù» = beneficio, «病人 bìngrén» = malato.
- Refs: 78–83, 65, 75.
- Pinyin by hand: «经理，我想请三天假。 Jīnglǐ, wǒ xiǎng qǐng sān tiān jià.»

## Week 13

### 85 · B2 · 11 lines · ~186 characters · 惊喜 Jīngxǐ (La sorpresa)
- Scene: Text: a husband tells of the surprise party he had prepared for his wife's birthday.
- Voices: m, one voice.
- Dialogue: «上个星期六是我太太的生日。» «我本来想给她一个惊喜：请十几个朋友来，关上灯，等她下班。» «六点，大家带着彩色的气球都到了。» «我们躲在沙发后面，谁都不敢呼吸。» «七点，她没回来。八点，还没回来。» «有人小声问：“厕所在哪儿？”» «九点，门口终于有了动静，大家跳出来喊：“生日快乐！”» «门开了，外面站着的居然是两个严肃的警察！» «他们说：“邻居报警了，说你们家黑着灯，里面却全是人。”» «结果，我只好请警察也吃蛋糕。» «其实，那天晚上我太太也准备了一个惊喜：她在饭馆里等了我三个小时！»
- Last line: «其实，那天晚上我太太也准备了一个惊喜：她在饭馆里等了我三个小时！ Qíshí, nà tiān wǎnshang wǒ tàitai yě zhǔnbèile yí ge jīngxǐ: tā zài fànguǎn li děngle wǒ sān ge xiǎoshí!» = E in realtà quella sera anche mia moglie aveva preparato una sorpresa: mi ha aspettato tre ore al ristorante!
- Grammar: explained: words that turn a story: «本来 běnlái» = all'inizio, in teoria (and then it went otherwise), «结果 jiéguǒ» = e così, e va a finire che, «其实 qíshí» = in realtà, «居然 jūrán», «竟然 jìngrán» = nientemeno, chi l'avrebbe detto, «却 què» = invece, after the subject and never before it; «只好 zhǐhǎo» = non resta che; they stand at the head or right after the subject; the verbs stay as they are.
- Words: 本来 běnlái = in origine, in teoria; 惊喜 jīngxǐ (个) = sorpresa (bella); 彩色 cǎisè = colorato; 气球 qìqiú (个) = palloncino; 躲 duǒ = nascondersi; 后面 hòumiàn = dietro; 呼吸 hūxī = respirare; 外面 wàimiàn = fuori; 严肃 yánsù = serio; 小声 xiǎo shēng = a bassa voce; 厕所 cèsuǒ (个、间) = gabinetto; 动静 dòngjing = rumore, movimento; 居然 jūrán = nientemeno; 却 què = invece; 结果 jiéguǒ = e così; 只好 zhǐhǎo = non restare che.
- Notes: «十几个 shí jǐ ge» = una decina abbondante; «黑着灯 hēizhe dēng» = a luci spente; «厕所 cèsuǒ» plain, «洗手间 xǐshǒujiān» polite; «生日快乐 shēngrì kuàilè».
- Characters: «惊 jīng» = heart + 京 for the sound; «躲 duǒ», «身 shēn»: the body (身) on the left.
- Culture: birthdays among adults: noodles, cake, a song in two languages; the surprise party came from films.
- Refs: 74 («其实 qíshí»), 48 («生日快乐 shēngrì kuàilè»), 47 («着 zhe»), 68 («突然 tūrán»).
- Pinyin by hand: «上个星期六是我太太的生日。 Shàng ge xīngqīliù shì wǒ tàitai de shēngrì.» «我本来想给她一个惊喜：请十几个朋友来，关上灯，等她下班。 Wǒ běnlái xiǎng gěi tā yí ge jīngxǐ: qǐng shíjǐ ge péngyou lái, guānshang dēng, děng tā xiàbān.»

### 86 · B2 · 13 lines · ~184 characters · 楼上的邻居 Lóu shàng de línjū (Il vicino di sopra)
- Scene: The landing of the eighteenth floor, ten at night: a lady from the seventeenth, a man in slippers, a noise that belongs to nobody.
- Voices: f (from the floor below) and m (from the eighteenth): f ends.
- Dialogue: «你好，我住十七楼。你们家晚上太吵了！不是跳舞，就是搬桌子！» «真对不起。不过，那不是我们，而是我们楼上的人。» «楼上？你也听见了？» «每天夜里都听见！要么敲墙，要么跑来跑去，我都快疯了。» «那你怎么不上去跟他们谈谈？» «我敲过两次门，没人理我。» «现在就一起去！我非批评批评他们不可。» «好。……奇怪，电梯里没有十九楼的按钮。» «那就走楼梯。……这儿又黑又窄，只有一个小铁门。» «门上贴着一张纸，写的是什么？» «“屋顶，请勿入内。”» «那……上面住的是谁呢？» «嘘，你听！……上面住的不是人，而是一群野猫！»
- Last line: «嘘，你听！……上面住的不是人，而是一群野猫！ Xū, nǐ tīng! …… Shàngmiàn zhù de bú shì rén, ér shì yì qún yěmāo!» = Sst, senti! Lì sopra non abitano persone, ma un branco di gatti randagi!
- Grammar: explained: «不是A，就是B bú shì A, jiù shì B» = o A o B, one of the two for sure; «不是A，而是B bú shì A, ér shì B» = non A ma B: it corrects; «要么……要么…… yàome…… yàome……» = o ... o ...: a choice; «或者 huòzhě» = o, in a statement, against «还是 háishi» in a question (20); «V来V去 V lái V qù» = avanti e indietro, senza fine: «跑来跑去 pǎo lái pǎo qù», «想来想去 xiǎng lái xiǎng qù»; «请勿 qǐng wù» = si prega di non: the language of signs.
- Words: 而是 ér shì = ma, bensì; 要么 yàome = o; 敲 qiāo = bussare; 疯 fēng = matto; 谈 tán = discutere; 理 lǐ = dare retta; 批评 pīpíng = criticare, sgridare; 按钮 ànniǔ (个) = pulsante; 楼梯 lóutī (个) = scale; 铁 tiě = ferro; 贴 tiē = incollare; 屋顶 wūdǐng (个) = tetto; 请勿 qǐng wù = si prega di non; 入内 rù nèi = entrare; 嘘 xū = sst; 野猫 yěmāo (只) = gatto randagio; 群 qún = gruppo, branco (measure word).
- Notes: «快疯了 kuài fēng le» = sto per impazzire; «没人理我 méi rén lǐ wǒ»; notices: «请勿吸烟 qǐngwùxīyān», «请勿拍照 qǐng wù pāizhào», «闲人免进 xiánrén miǎn jìn»; «群 qún» for people, sheep, and the groups of WeChat.
- Characters: «内 nèi»: what goes in; «肉 ròu» looks like it, but was the drawing of a piece of meat; «铁 tiě», «钮 niǔ», «锁 suǒ»: metal; «疯 fēng» = illness (疒) + wind (风).
- Culture: quarrels about noise in the towers are settled in the chat of the building; upstairs is always guilty.
- Refs: 53 («吵 chǎo»), 20 («还是 háishi»), 83 («非……不可 fēi…… bùkě»), 47 («着 zhe»).
- Pinyin by hand: «嘘，你听！……上面住的不是人，而是一群野猫！ Xū, nǐ tīng! …… Shàngmiàn zhù de bú shì rén, ér shì yì qún yěmāo!»

### 87 · B2 · 16 lines · ~189 characters · 你难道不认识我？ Nǐ nándào bú rènshi wǒ? (Possibile che non mi riconosca?)
- Scene: A steamed-bun shop at seven: a man in dark glasses walks past the queue.
- Voices: m (a famous actor) and f (who sells the buns): f ends.
- Dialogue: «来四个包子！能不能快一点儿？» «请排队，一个一个来。» «我时间很紧，飞机可不等我！» «大家的时间都很宝贵。» «你难道不认识我？» «不认识。您是哪位？» «难道你从来不看电影？《最后一班火车》就是我演的！» «我每天四点就起来做包子，哪儿有时间看电影？» «那电视剧呢？我演过警察、医生、皇帝……» «一个人做三份工作？真辛苦！» «我是演员！去年还得了大奖！» «得奖了？那可得请大家吃包子。» «你终于认出我来了！要不要签名？» «您摘下墨镜，让我看看。» «怎么样，有印象了吧？» «想起来了！上个星期你吃了六个包子，没付钱！»
- Last line: «想起来了！上个星期你吃了六个包子，没付钱！ Xiǎng qǐlai le! Shàng ge xīngqī nǐ chīle liù ge bāozi, méi fù qián!» = Adesso mi ricordo! La settimana scorsa ha mangiato sei panini e non ha pagato!
- Grammar: explained: questions that ask nothing: «难道……吗？ Nándào…… ma?» = possibile che, non dirmi che; «哪儿有时间……？ Nǎr yǒu shíjiān……?» = ma quando mai ho tempo; «怎么会……？ Zěnme huì……?» = come può essere; «谁不……？ Shéi bù……?», «不是……吗？ Bú shì…… ma?»: a positive question means no, a negative one means yes; «可 kě» before a verb = guarda che; «认出来 rènchū lái» with the person in the middle: «认出我来 rènchū wǒ lái».
- Words: 紧 jǐn = stretto; 宝贵 bǎoguì = prezioso; 飞机 fēijī (架) = aereo; 班 bān = corsa (measure word di treni e aerei); 可 kě = proprio, mica; 难道 nándào = possibile che; 演 yǎn = recitare; 电视剧 diànshìjù (部) = serie televisiva; 皇帝 huángdì (个、位) = imperatore; 辛苦 xīnkǔ = faticoso, che fatica!; 演员 yǎnyuán (个、位) = attore, attrice; 得奖 déjiǎng = vincere un premio; 认出 rènchū = riconoscere; 签名 qiānmíng (个) = autografo, firmare; 摘 zhāi = togliersi (occhiali, cappello); 墨镜 mòjìng (副) = occhiali da sole; 印象 yìnxiàng (个) = ricordo, impressione.
- Notes: «您是哪位？ Nín shì nǎ wèi?» = chi parla, chi è Lei?; «一个一个来 yí ge yi ge lái» = uno alla volta; «真辛苦！ Zhēn xīnkǔ!» praises who works hard; «得 de» is dé in «得奖 déjiǎng», děi in «可得请 kě děi qǐng»: in two neighbouring lines; «摘 zhāi» flowers and fruit (44), glasses and hats.
- Characters: «奖 jiǎng», «签 qiān», «演 yǎn» as wholes; «墨 mò» = black (黑) over earth (土).
- Culture: costume series on television: more emperors than any history had; fans who wait at airports.
- Refs: 58 («认真 rènzhēn»), 74 («想起来 xiǎng qǐlai»), 48 («眼镜 yǎnjìng»).
- Pinyin by hand: «请排队，一个一个来。 Qǐng páiduì, yí ge yí ge lái.» «不认识。您是哪位？ Bú rènshi. Nín shì nǎ wèi?» «我是演员！去年还得了大奖！ Wǒ shì yǎnyuán! Qùnián hái déle dà jiǎng!» «得奖了？那可得请大家吃包子。 Déjiǎng le? Nà kě děi qǐng dàjiā chī bāozi.»

### 88 · B2 · 10 lines · ~190 characters · 一千亿个包裹 Yìqiān yì ge bāoguǒ (Cento miliardi di pacchi)
- Scene: Text: a radio programme about parcels, read by a presenter in a studio where something is missing.
- Voices: f, one voice.
- Dialogue: «二零二四年，中国的快递超过了一千七百亿件。» «平均每个人一年收到一百多件。» «这个数字大约是十年以前的十二倍。» «其中有衣服、手机、水果，甚至还有活的螃蟹。» «一件快递从广州到哈尔滨，三千多公里，只要两三天。» «机器负责分类，飞机和高铁负责运输，快递员负责最后一公里。» «一位快递员告诉记者，他每天走三万步，送两百多件。» «他说：“百分之九十的客人都很客气，剩下的百分之十不在家。”» «今天，我们自己也在等一件快递。» «所以，请大家原谅今天的声音：我们的新话筒还在路上！»
- Last line: «所以，请大家原谅今天的声音：我们的新话筒还在路上！ Suǒyǐ, qǐng dàjiā yuánliàng jīntiān de shēngyīn: wǒmen de xīn huàtǒng hái zài lùshang!» = Perciò scusateci per l'audio di oggi: il nostro microfono nuovo è ancora per strada!
- Grammar: explained: figures in a sentence: «超过 chāoguò» = superare, «大约 dàyuē», «左右 zuǒyòu» = circa (before, after the number), «平均 píngjūn» = in media, «A是B的十二倍 A shì B de shí'èr bèi» = dodici volte B, «百分之九十 bǎifēnzhī jiǔshí» = 90 % (first the hundred, then the part), «其中 qízhōng» = fra cui, «亿 yì» = cento milioni: «一千亿 yìqiān yì» = cento miliardi; «甚至 shènzhì» = perfino.
- Words: 广州 Guǎngzhōu = Canton; 包裹 bāoguǒ (个) = pacco; 超过 chāoguò = superare; 亿 yì = cento milioni; 每个人 měi ge rén = ognuno; 公里 gōnglǐ (个) = chilometro; 平均 píngjūn = in media; 收到 shōudào = ricevere; 大约 dàyuē = circa; 倍 bèi = volte (moltiplicazione); 其中 qízhōng = fra questi; 甚至 shènzhì = perfino; 活 huó = vivo; 螃蟹 pángxiè (只) = granchio; 高铁 gāotiě = alta velocità; 负责 fùzé = occuparsi di, essere responsabile; 分类 fēnlèi = smistare; 运输 yùnshū = trasporto; 员 yuán = addetto (快递员, 服务员); 百分之 bǎifēnzhī = per cento; 剩下 shèngxia = restante; 原谅 yuánliàng = perdonare; 话筒 huàtǒng (个) = microfono.
- Notes: how to read the big figures: count by four: 万, 亿; «两三天 liǎng sān tiān» = due o tre giorni: two numbers side by side; «剩下 shèngxia» for food too: «剩菜 shèngcài» = avanzi.
- Characters: «倍 bèi», «陪 péi», «部 bù»: one phonetic, three words; «超 chāo», «赶 gǎn», «起 qǐ», «趣 qù»: the running sign 走.
- Culture: over 170 billion parcels in 2024, by the figures of the State Post Bureau (to check with a source); boxes, wardrobes with codes at the foot of the building.
- Refs: 60 («快递 kuàidì»), 38 («万 wàn»), 33 («千 qiān»), 79 («记者 jìzhě»).
- Pinyin by hand: «二零二四年，中国的快递超过了一千七百亿件。 Èr líng èr sì nián, Zhōngguó de kuàidì chāoguòle yìqiān qībǎi yì jiàn.»

### 89 · B2 · 16 lines · ~192 characters · 我以为您是经理 Wǒ yǐwéi nín shì jīnglǐ (Credevo fosse Lei il direttore)
- Scene: The meeting room of a firm: two people in dark suits rise together and shake hands.
- Voices: f (a candidate) and m (another one): m ends.
- Dialogue: «您好！我看到了招聘广告，是来面试的。我姓林。» «您好，您好！请坐，请坐。» «这是我的简历。» «给我？写得真好！您的经验很丰富。» «我认为，做翻译，最重要的是态度认真。» «我也这么认为！您了解这家公司吗？» «听说经理很严格，不过我不怕。» «严格？那我怎么办……» «您……不是经理吗？» «我以为您是经理！我也是来应聘的。» «我还以为您在考我呢！» «那真正的经理在哪儿？已经十点半了。» «刚才只有一位倒茶的大爷进来过。» «他倒很热情，还问我紧不紧张。» «对，他还问我为什么换工作……» «等一下。您看墙上那张照片：“经理”下面，就是他！»
- Last line: «等一下。您看墙上那张照片：“经理”下面，就是他！ Děng yíxià. Nín kàn qiáng shang nà zhāng zhàopiàn: “Jīnglǐ” xiàmiàn, jiù shì tā!» = Un momento. Guardi quella foto alla parete: sotto "direttore" c'è proprio lui!
- Grammar: explained: «以为 yǐwéi» = credevo (e mi sbagliavo), «认为 rènwéi» = ritengo (opinion that one defends), «觉得 juéde» = mi pare: three verbs for one Italian "credere, pensare"; «以为 yǐwéi» needs no «了 le»; «倒 dào» = invece, a dire il vero: it takes the edge off; «了解 liǎojiě» = conoscere bene; «真正的 zhēnzhèng de» = vero, autentico.
- Words: 招聘 zhāopìn = cercare personale; 广告 guǎnggào (个、条) = annuncio, pubblicità; 面试 miànshì = colloquio di lavoro; 林 Lín = Lin (cognome), bosco; 简历 jiǎnlì (份) = curriculum; 丰富 fēngfù = ricco; 认为 rènwéi = ritenere; 翻译 fānyì (个、位) = traduttore, tradurre; 态度 tàidu = atteggiamento; 了解 liǎojiě = conoscere bene; 严格 yángé = severo; 以为 yǐwéi = credere (a torto); 应聘 yìngpìn = candidarsi; 真正 zhēnzhèng = vero; 大爷 dàye (个、位) = signore anziano; 倒 dào = versare, invece; 热情 rèqíng = caloroso.
- Notes: «倒茶 dào chá» and «倒很热情 dào hěn rèqíng»: the same character, the same tone, a verb and an adverb; «大爷 dàye» for an elderly man, in the north; how one gives a document: with both hands.
- Characters: «林 lín» = two trees, «森 sēn» three; «简 jiǎn» with the bamboo: the first books were strips of bamboo.
- Culture: job interviews: the paper with two hands, the small tests before the interview begins.
- Refs: 32 («觉得 juéde»), 81 («碰倒 pèngdǎo»), 53 («虽然 suīrán»), 40 («年轻人 niánqīngrén»: 52).
- Pinyin by hand: «您好！我看到了招聘广告，是来面试的。我姓林。 Nín hǎo! Wǒ kàndàole zhāopìn guǎnggào, shì lái miànshì de. Wǒ xìng Lín.» «给我？写得真好！您的经验很丰富。 Gěi wǒ? Xiě de zhēn hǎo! Nín de jīngyàn hěn fēngfù.» «刚才只有一位倒茶的大爷进来过。 Gāngcái zhǐ yǒu yí wèi dào chá de dàye jìnlaiguo.» «他倒很热情，还问我紧不紧张。 Tā dào hěn rèqíng, hái wèn wǒ jǐn bu jǐnzhāng.»

### 90 · B2 · 9 lines · ~191 characters · 鱼香肉丝里没有鱼 Yúxiāngròusī li méiyǒu yú (Nel "maiale al profumo di pesce" non c'è pesce)
- Scene: Text: a short article on the names of dishes, with a true menu and an invented guest.
- Voices: m, one voice.
- Dialogue: «第一次看中文菜单的外国人，常常会吓一跳。» «“老婆饼”里没有老婆，“蚂蚁上树”里也没有蚂蚁。» «“蚂蚁上树”是由粉丝和肉末做成的，做法很简单：肉末像蚂蚁，粉丝像树枝。» «为了好听或者好记，厨师们给菜起了各种各样的名字。» «最有名的是“鱼香肉丝”：有肉，有辣椒，有糖和醋，就是没有鱼。» «四川人做鱼的时候常用这些调料，因此叫“鱼香”。» «有一次，一位意大利朋友吃完以后很失望：“鱼在哪儿？”» «服务员指着菜单说：“先生，鱼在名字里。”» «朋友想了想，在纸上写了一个大大的“钱”字，递给他：“给您，不用找了！”»
- Last line: «朋友想了想，在纸上写了一个大大的“钱”字，递给他：“给您，不用找了！” Péngyou xiǎngle xiǎng, zài zhǐ shang xiěle yí ge dàdà de “qián” zì, dì gěi tā: “Gěi nín, búyòng zhǎo le!”» = L'amico ci pensa un po', scrive su un foglio un grande carattere "denaro" e glielo porge: "Ecco a Lei, tenga pure il resto!"
- Grammar: explained: «由……做成 yóu…… zuòchéng», «由……组成 yóu…… zǔchéng» = fatto di, composto da; «由 yóu» = da, in writing, for who has the task; «为了 wèile» = per, allo scopo di: at the head, before the reason why («为了好听 wèile hǎotīng»), against «因为 yīnwèi» (cause); «因此 yīncǐ» = perciò, written; «或者 huòzhě» = o; «起名字 qǐ míngzi» = dare un nome; «各种各样 gèzhǒnggèyàng» = di ogni sorta.
- Words: 吓一跳 xià yí tiào = fare un salto dallo spavento; 饼 bǐng (个、张) = focaccia, dolce piatto; 蚂蚁 mǎyǐ (只) = formica; 做法 zuòfǎ (种) = modo di fare; 由 yóu = da, di; 粉丝 fěnsī = spaghettini di fecola; 肉末 ròumò = carne tritata; 树枝 shùzhī (根) = ramo; 为了 wèile = per, allo scopo di; 或者 huòzhě = o, oppure; 起名字 qǐ míngzi = dare un nome; 肉丝 ròusī = striscioline di maiale; 醋 cù = aceto; 调料 tiáoliào = condimento; 常用 cháng yòng = usare di solito; 这些 zhèxiē = questi; 因此 yīncǐ = perciò; 简单 jiǎndān = semplice; 失望 shīwàng = deluso; 指 zhǐ = indicare; 递 dì = porgere.
- Notes: «粉丝 fěnsī» also means fan, for its sound in English; «不用找了 búyòngzhǎo le» = tenga il resto (23); «老婆饼 lǎopobǐng», «狮子头 shīzitóu», «夫妻肺片 fūqīfèipiàn»: other names that promise too much; «V一V V yī V» in a story: «想了想 xiǎngle xiǎng» = ci pensò un attimo.
- Characters: «蚂 mǎ», «蚁 yǐ», «虾 xiā», «蛋 dàn», «蛇 shé»: the insect sign 虫; «粉 fěn», «糖 táng», «料 liào»: the rice 米.
- Culture: the dishes and their flavour names; 鱼香, the seasoning of fish in Sichuan: pickled chilli, ginger, garlic, sugar and vinegar (to check with a source).
- Refs: 60 («省 shěng»: none), 39 («四川 Sìchuān»), 48 («菜单 càidān»), 2 («包子 bāozi»).
- Pinyin by hand: «“老婆饼”里没有老婆，“蚂蚁上树”里也没有蚂蚁。 “Lǎopobǐng” li méiyǒu lǎopo, “mǎyǐ shàng shù” li yě méiyǒu mǎyǐ.» «“蚂蚁上树”是由粉丝和肉末做成的，做法很简单：肉末像蚂蚁，粉丝像树枝。 “Mǎyǐ shàng shù” shì yóu fěnsī hé ròumò zuòchéng de, zuòfǎ hěn jiǎndān: ròumò xiàng mǎyǐ, fěnsī xiàng shùzhī.» «最有名的是“鱼香肉丝”：有肉，有辣椒，有糖和醋，就是没有鱼。 Zuì yǒumíng de shì “yúxiāng ròusī”: yǒu ròu, yǒu làjiāo, yǒu táng hé cù, jiù shì méiyǒu yú.» «朋友想了想，在纸上写了一个大大的“钱”字，递给他：“给您，不用找了！” Péngyou xiǎngle xiǎng, zài zhǐ shang xiěle yí ge dàdà de “qián” zì, dì gěi tā: “Gěi nín, búyòng zhǎo le!”»

### 91 · B2 · revision · 15 lines · ~191 characters · 复习 Fùxí (Ripasso)
- Scene: The reception desk of a big hotel, a Saturday at noon: a man in a brand-new suit, flowers in his hand, out of breath.
- Voices: m (the man with the flowers) and f (the receptionist): m ends.
- Dialogue: «您好！请问，今天的婚礼在几楼？» «今天？对不起，今天没有婚礼。» «怎么会呢？我看，不是电脑坏了，就是你们弄错了！» «先生，电脑没坏。您知道新娘姓什么吗？» «当然知道，她姓林。» «我查一下……找到了。不过，那是十八号，星期五。» «对啊！难道今天不是星期五吗？» «其实，十八号是昨天。» «什么？！我本来以为是今天，结果记错了日子！» «别着急。昨天的菜很丰富，百分之九十的客人都来了。» «难怪她不接我的电话！昨天她居然打了三十多个，可是我在加班，手机没电了。» «您是新娘的同学还是同事？» «都不是。» «那您是……？» «我是新郎！»
- Last line: «我是新郎！ Wǒ shì xīnláng!» = Sono lo sposo!
- Sections: 1 words that turn the sentence: «本来 běnlái», «结果 jiéguǒ», «其实 qíshí», «居然 jūrán», «却 què», «倒 dào», «可 kě» (table: what each adds, an example); 2 «不是……就是 bú shì…… jiù shì», «不是……而是 bú shì…… ér shì», «要么……要么 yàome…… yàome», «或者 huòzhě», «还是 háishi» (table of the Italian "o" and "ma"); 3 questions that do not ask (table: what is said, what is meant); 4 figures: «百分之 bǎifēnzhī», «倍 bèi», «超过 chāoguò», «大约 dàyuē», «左右 zuǒyòu», «平均 píngjūn» (table); 5 "credere, pensare": «觉得 juéde», «以为 yǐwéi», «认为 rènwéi», «想 xiǎng», «相信 xiāngxìn» (table); 6 purpose and cause: «为了 wèile», «因为 yīnwèi», «由于 yóuyú» not yet, «因此 yīncǐ», «所以 suǒyǐ»; 7 written and spoken pairs so far (table: 因此 and 所以, 或者 and 还是, 母亲 and 妈妈, 厕所 and 洗手间, 即使 and 就算, 无论 and 不管).
- Notes: new words in the dialogue, to name in the opening lines: «婚礼 hūnlǐ» = matrimonio (la festa), «新娘 xīnniáng» = sposa, «新郎 xīnláng» = sposo, «查 chá» = controllare, «难怪 nánguài» = ecco perché, «加班 jiābān» = fare gli straordinari, «同事 tóngshì» = collega.
- Refs: 85–90, 78, 80.

## Week 14

### 92 · B2 · 10 lines · ~191 characters · 修鞋的老赵 Xiū xié de Lǎo Zhào (Zhao il ciabattino)
- Scene: Text: a portrait of a man who has mended shoes at the same gate for thirty years.
- Voices: m, one voice.
- Dialogue: «老赵在我们小区门口修鞋，已经三十年了。» «随着城市的发展，旁边的小店都关了门，只有他还留在那儿。» «由于技术好，价格低，居民都愿意找他。» «他不但修鞋，还修伞、修包、配钥匙，甚至修过篮球。» «随着手机支付的普及，他也在箱子上贴了一张二维码。» «下雪的早晨，他戴着手套，一边干活，一边听京剧。» «有人建议他退休，他摇摇头：“习惯了，在家反而睡不着。”» «昨天我去取鞋，忽然发现他自己的鞋破了一个洞。» «我问：“赵师傅，您的鞋怎么不修一修？”» «他抬起头，笑了：“我认识一个修鞋的，可惜他太忙了！”»
- Last line: «他抬起头，笑了：“我认识一个修鞋的，可惜他太忙了！” Tā táiqǐ tóu, xiào le: “Wǒ rènshi yí ge xiū xié de, kěxī tā tài máng le!”» = Ha alzato la testa e ha riso: "Un ciabattino lo conosco, ma purtroppo ha troppo da fare!"
- Grammar: explained: two connectives of the written page: «随着 suízhe» + noun + «的 de» + change = con il passare di, man mano che («随着城市的发展 suízhe chéngshì de fāzhǎn»); «由于 yóuyú» + cause = a causa di, dato che: at the head, more formal than «因为 yīnwèi», and it may be followed by «因此 yīncǐ» (90) but not by «所以 suǒyǐ» in good style; «反而 fǎn'ér» = anzi, al contrario; nouns made from verbs: «发展 fāzhǎn», «普及 pǔjí», «变化 biànhuà», with «的 de» before them.
- Words: 赵 Zhào = Zhao (cognome); 小区 xiǎoqū (个) = complesso residenziale; 随着 suízhe = con, man mano che; 发展 fāzhǎn = sviluppo, svilupparsi; 留 liú = restare; 由于 yóuyú = a causa di; 技术 jìshù (门、种) = tecnica, abilità; 价格 jiàgé (个) = prezzo; 低 dī = basso; 居民 jūmín (个、位) = residente; 愿意 yuànyì = essere disposto a; 配钥匙 pèiyàoshi = duplicare una chiave; 篮球 lánqiú (个) = pallone da basket; 支付 zhīfù = pagamento; 普及 pǔjí = diffusione; 二维码 èrwéimǎ (个) = codice QR; 下雪 xià xuě = nevicare; 早晨 zǎochen (个) = mattino; 手套 shǒutào (副、双) = guanti; 干活 gànhuó = lavorare (di mani); 京剧 jīngjù (出) = opera di Pechino; 建议 jiànyì (个、条) = consigliare, consiglio; 习惯 xíguàn (个) = abituarsi, abitudine; 反而 fǎn'ér = anzi, al contrario; 忽然 hūrán = di colpo; 发现 fāxiàn = scoprire, accorgersi; 破 pò = rotto, rompersi; 洞 dòng (个) = buco.
- Notes: «关门 guānmén» = chiudere la giornata, and closing for good; «老赵 Lǎo Zhào» and «赵师傅 Zhào shīfu»: who is called how; «早晨 zǎochen» and «早上 zǎoshang»; «忽然 hūrán» and «突然 tūrán».
- Characters: «由 yóu» and «油 yóu»; «雪 xuě»: the rain (雨) above; «篮 lán» with the bamboo.
- Culture: the cobbler with his box at the gate of the compound; the QR code even there, since about 2015 (to check with a source).
- Refs: 88 («甚至 shènzhì»), 82 («退休 tuìxiū»), 80 («维修 wéixiū»), 40 («一边 yìbiān»).
- Pinyin by hand: «随着城市的发展，旁边的小店都关了门，只有他还留在那儿。 Suízhe chéngshì de fāzhǎn, pángbiān de xiǎodiàn dōu guānle mén, zhǐ yǒu tā hái liú zài nàr.» «他不但修鞋，还修伞、修包、配钥匙，甚至修过篮球。 Tā búdàn xiū xié, hái xiū sǎn, xiū bāo, pèi yàoshi, shènzhì xiūguo lánqiú.» «下雪的早晨，他戴着手套，一边干活，一边听京剧。 Xià xuě de zǎochen, tā dàizhe shǒutào, yìbiān gànhuó, yìbiān tīng jīngjù.» «有人建议他退休，他摇摇头：“习惯了，在家反而睡不着。” Yǒu rén jiànyì tā tuìxiū, tā yáoyao tóu: “Xíguàn le, zài jiā fǎn'ér shuìbuzháo.”»

### 93 · B2 · 10 lines · ~200 characters · 一封投诉信 Yì fēng tóusù xìn (Una lettera di reclamo)
- Scene: Text: a formal letter to the manager of a residential compound, about a cock.
- Voices: f, one voice.
- Dialogue: «尊敬的物业经理：您好！我是六号楼的居民，在这里住了八年。» «我写这封信，是想反映一个严重的情况。» «五号楼的李奶奶在院子里养了一只公鸡和三只母鸡。» «每天早晨四点，公鸡就准时唱歌，声音非常响亮。» «我休息不好，于是上班经常迟到，上个月还受到了批评。» «此外，母鸡常常跑进我的菜地，把白菜都吃光了。» «我曾经找李奶奶讨论过两次，可惜没有结果。» «因此，希望您能及时解决，还大家一个安静的环境。» «此致，敬礼！六号楼居民。» «另外：李奶奶刚才送来了十个新鲜鸡蛋，味道好极了。这封信，您就当没收到吧！»
- Last line: «另外：李奶奶刚才送来了十个新鲜鸡蛋，味道好极了。这封信，您就当没收到吧！ Lìngwài: Lǐ nǎinai gāngcái sòngláile shí ge xīnxiān jīdàn, wèidao hǎo jí le. Zhè fēng xìn, nín jiù dàng méi shōudào ba!» = P.S.: La nonna Li mi ha appena portato dieci uova fresche, squisite. Questa lettera faccia conto di non averla ricevuta!
- Grammar: explained: the formal letter: «尊敬的…… zūnjìng de……» + title + «：», «您好！ Nín hǎo!», the reason («我写这封信，是想…… wǒ xiě zhè fēng xìn, shì xiǎng……»), the facts, the request («希望您能…… xīwàng nín néng……»), the closing «此致 cǐzhì», «敬礼 jìnglǐ»; «于是 yúshì» = e così, allora: it carries a story on; «此外 cǐwài», «另外 lìngwài» = inoltre; «受到 shòudào» + noun = ricevere (criticism, welcome); «曾经 céngjīng» = un tempo, già in passato, with «过 guò».
- Words: 投诉 tóusù = reclamare; 封 fēng = measure word of letters; 尊敬 zūnjìng = stimare, egregio; 物业 wùyè (家) = amministrazione del complesso; 反映 fǎnyìng = segnalare; 严重 yánzhòng = grave; 情况 qíngkuàng (个、种) = situazione; 李 Lǐ = Li (cognome); 养 yǎng = allevare; 公 gōng = maschio (di animale); 准时 zhǔnshí = puntuale; 经常 jīngcháng = spesso; 响亮 xiǎngliàng = sonoro; 于是 yúshì = e così; 受到 shòudào = ricevere, subire; 此外 cǐwài = inoltre; 地 dì = terreno; 白菜 báicài (棵) = cavolo cinese; 曾经 céngjīng = già, un tempo; 讨论 tǎolùn = discutere; 希望 xīwàng = sperare; 及时 jíshí = in tempo; 解决 jiějué = risolvere; 环境 huánjìng (个) = ambiente; 此致敬礼 cǐzhì jìnglǐ = distinti saluti; 另外 lìngwài = inoltre; 味道 wèidao (种) = sapore.
- Notes: «还 huán» in «还大家一个安静的环境 huán dàjiā yí ge ānjìng de huánjìng» = restituire (46); «就当没收到吧 jiù dàng méi shōudào ba» = faccia finta di niente; «母 mǔ» and «公 gōng» for animals, never «男», «女 nǚ»; the tone changes in the last line: from the office to the kitchen.
- Characters: «信 xìn» = person (亻) + word (言): one who stands by his word (a memory aid); «解 jiě» = horn (角), knife (刀), ox (牛).
- Culture: letters are now messages to the group of the compound; what one still writes on paper: applications, thanks, complaints.
- Refs: 86 (neighbours), 90 («因此 yīncǐ»), 46 («还 hái»), 44 («新鲜 xīnxiān»).
- Pinyin by hand: «因此，希望您能及时解决，还大家一个安静的环境。 Yīncǐ, xīwàng nín néng jíshí jiějué, huán dàjiā yí ge ānjìng de huánjìng.» «另外：李奶奶刚才送来了十个新鲜鸡蛋，味道好极了。这封信，您就当没收到吧！ Lìngwài: Lǐ nǎinai gāngcái sòngláile shí ge xīnxiān jīdàn, wèidao hǎo jí le. Zhè fēng xìn, nín jiù dàng méi shōudào ba!»

### 94 · B2 · 10 lines · ~197 characters · 车站里的鹦鹉 Chēzhàn li de yīngwǔ (Il pappagallo della stazione)
- Scene: Text: the local news on the radio, seven in the morning.
- Voices: f, one voice.
- Dialogue: «各位听众，早上好！现在播送本市新闻。» «根据地铁公司的消息，上星期三号线发生了一件怪事。» «连续三天，中心站的乘客都听到广播：“列车晚点二十分钟，请换乘公交车。”» «几百名乘客立刻离开，可是列车全部准时到达。» «关于原因，工作人员检查了所有设备，没有发现任何问题。» «后来，通过录像，他们终于找到了答案：是一只鹦鹉！» «它躲在屋顶下面，学会了广播员的声音，连语气都一模一样。» «鹦鹉的主人已经道歉，并且把它接回了家。» «今天早上，车站又广播“列车晚点”，没有一个人相信。» «可惜，这一次是真的。»
- Last line: «可惜，这一次是真的。 Kěxī, zhè yí cì shì zhēn de.» = Purtroppo, questa volta era vero.
- Grammar: explained: the language of news: «根据 gēnjù» = secondo, in base a (a source: never an opinion of a person: «我觉得 wǒ juéde», «他说 tā shuō»); «通过 tōngguò» = per mezzo di, attraverso; «关于 guānyú» = riguardo a: at the head of the sentence, or before «的 de» («关于鹦鹉的新闻 guānyú yīngwǔ de xīnwén»); it differs from «对……来说 duì…… lái shuō» (81); «并且 bìngqiě» = e inoltre, between two verbs; «任何 rènhé» = qualsiasi, with «都 dōu» or in a negative sentence.
- Words: 鹦鹉 yīngwǔ (只) = pappagallo; 播送 bō sòng = trasmettere; 市 shì (个) = città (amministrativa); 新闻 xīnwén (条) = notizia; 根据 gēnjù = in base a; 消息 xiāoxi (个、条) = notizia, informazione; 发生 fāshēng = succedere; 连续 liánxù = di seguito; 乘客 chéngkè (个、位) = passeggero; 广播 guǎngbō = annuncio, trasmettere; 列车 lièchē (列、趟) = treno (negli annunci); 晚点 wǎndiǎn = essere in ritardo (di treni e aerei); 换乘 huàn chéng = cambiare (mezzo); 公交车 gōngjiāochē (辆) = autobus; 怪事 guàishì (件) = cosa strana; 号线 hào xiàn = linea (di metro); 立刻 lìkè = subito; 到达 dàodá = arrivare; 关于 guānyú = riguardo a; 原因 yuányīn (个、种) = causa; 人员 rényuán (个) = personale; 设备 shèbèi (台) = apparecchio; 任何 rènhé = qualsiasi; 所有 suǒyǒu = tutti (davanti al nome); 通过 tōngguò = per mezzo di; 录像 lùxiàng (盘) = videoregistrazione; 答案 dá'àn (个) = risposta; 语气 yǔqì (种) = tono; 并且 bìngqiě = e inoltre; 道歉 dàoqiàn = chiedere scusa.
- Notes: «迟到 chídào» for people, «晚点 wǎndiǎn» for trains; «列车 lièchē», «到达 dàodá», «换乘 huàn chéng»: the words of loudspeakers, against «火车 huǒchē», «到 dào», «换车 huàn chē»; «名 míng» as measure word in writing; «本市 běnshì» = la nostra città.
- Characters: «鹦 yīng», «鹉 wǔ», «鸡 jī», «鸭 yā»: the bird (鸟) on the right; «闻 wén» (26) once more.
- Culture: what one hears in every metro: «请先下后上 qǐng xiān xià hòu shàng», «请站稳扶好 qǐng zhàn wěn fú hǎo».
- Refs: 29 («换 huàn»), 79 («观众 guānzhòng»), 80 («一模一样 yìmú-yíyàng»).
- Pinyin by hand: «各位听众，早上好！现在播送本市新闻。 Gèwèi tīngzhòng, zǎoshang hǎo! Xiànzài bōsòng běn shì xīnwén.» «根据地铁公司的消息，上星期三号线发生了一件怪事。 Gēnjù dìtiě gōngsī de xiāoxi, shàng xīngqī sān hào xiàn fāshēngle yí jiàn guàishì.» «连续三天，中心站的乘客都听到广播：“列车晚点二十分钟，请换乘公交车。” Liánxù sān tiān, zhōngxīn zhàn de chéngkè dōu tīngdào guǎngbō: “Lièchē wǎndiǎn èrshí fēnzhōng, qǐng huànchéng gōngjiāochē.”»

### 95 · B2 · 10 lines · ~198 characters · 甜的还是咸的？ Tián de háishi xián de? (Dolce o salato?)
- Scene: Text: a husband tells of the war of the breakfasts between north and south.
- Voices: m, one voice.
- Dialogue: «中国有两种人：吃甜豆腐脑的与吃咸豆腐脑的。» «豆腐脑是一种很软的豆腐，很多家庭当早餐吃。» «北方人加酱油、蘑菇以及香菜，而南方人只加糖。» «到了端午节，网上又要讨论粽子：该放红枣，还是该放肉？» «双方各有理由，谁也不肯让步。» «我来自北方，而我太太来自南方：结婚十年，厨房里总有两个锅。» «专家说，口味与气候、历史以及习惯有关，没有对错。» «直到上星期，儿子发明了第三种吃法：» «他把酱油倒在甜粽子上，又加了一勺糖，吃得很香。» «我和太太互相看了一眼，十年来第一次意见完全相同：这绝对不行！»
- Last line: «我和太太互相看了一眼，十年来第一次意见完全相同：这绝对不行！ Wǒ hé tàitai hùxiāng kànle yì yǎn, shí nián lái dì yī cì yìjiàn wánquán xiāngtóng: zhè juéduì bùxíng!» = Mia moglie e io ci siamo guardati: per la prima volta in dieci anni eravamo perfettamente d'accordo. Così proprio no!
- Grammar: explained: the joints of the written sentence: «与 yǔ» = e, con (written «和 hé», «跟 gēn»); «以及 yǐjí» = nonché: it closes a list; «而 ér» = mentre, e invece: it joins two clauses that contrast, and never two nouns («苹果而面包 píngguǒ ér miànbāo» is an Italian "e" in the wrong place); «来自 láizì» = provenire da; «与……有关 yǔ…… yǒuguān» = dipendere da, riguardare; «直到 zhídào» = fino a (quando); «该 gāi» = «应该 yīnggāi».
- Words: 与 yǔ = e, con (scritto); 豆腐脑 dòufunǎo (碗) = tofu morbidissimo; 家庭 jiātíng (个) = famiglia; 早餐 zǎocān (份、顿) = colazione; 蘑菇 mógu (个) = fungo; 以及 yǐjí = nonché; 香菜 xiāngcài (棵) = coriandolo; 而 ér = mentre, invece; 端午节 Duānwǔ Jié = festa delle barche drago; 粽子 zòngzi (个) = fagottino di riso glutinoso; 红枣 hóngzǎo (颗) = giuggiola rossa; 双方 shuāngfāng = le due parti; 理由 lǐyóu (个) = ragione; 肯 kěn = voler, essere disposto a; 让步 ràngbù = cedere; 来自 láizì = provenire da; 专家 zhuānjiā (个、位) = esperto; 口味 kǒuwèi (种) = gusto; 气候 qìhòu (种) = clima; 直到 zhídào = fino a; 发明 fāmíng (项、个) = inventare, invenzione; 锅 guō (个) = pentola; 吃法 chīfǎ (种) = modo di mangiare; 勺 sháo = cucchiaio (measure word); 互相 hùxiāng = a vicenda; 意见 yìjiàn (条、个) = opinione; 完全 wánquán = del tutto; 相同 xiāngtóng = uguale; 绝对 juéduì = assolutamente.
- Notes: «谁也不肯让步 shéi yě bù kěn ràngbù» = nessuno vuole cedere; «没有对错 méiyǒu duìcuò»; «吃得很香 chī de hěn xiāng» = mangiare di gusto; «十年来 shí nián lái» = in dieci anni; false friend: «意见 yìjiàn» with «有 yǒu» alone is a complaint: «我对你有意见 wǒ duì nǐ yǒu yìjiàn».
- Characters: «甜 tián» = tongue (舌) + sweet (甘), «咸 xián» as a whole; «粽 zòng», «糖 táng»: the rice; «枣 zǎo» as a whole.
- Culture: sweet south, salty north: jokes more than statistics (to check with a source); 端午节, the fifth of the fifth lunar month; rice in the south, wheat in the north.
- Refs: 86 («而是 ér shì»), 39 («什么都 shénme dōu»), 20 («还是 háishi»), 58 («各 gè»).
- Pinyin by hand: «豆腐脑是一种很软的豆腐，很多家庭当早餐吃。 Dòufunǎo shì yì zhǒng hěn ruǎn de dòufu, hěn duō jiātíng dàng zǎocān chī.» «我和太太互相看了一眼，十年来第一次意见完全相同：这绝对不行！ Wǒ hé tàitai hùxiāng kànle yì yǎn, shí nián lái dì yī cì yìjiàn wánquán xiāngtóng: zhè juéduì bùxíng!»

### 96 · B2 · 16 lines · ~201 characters · 等电梯还是走楼梯？ Děng diàntī háishi zǒu lóutī? (Aspettare l'ascensore o salire a piedi?)
- Scene: The entrance of a tower on a hot evening, the lift out of order, two shopping bags.
- Voices: f and m, husband and wife: m ends.
- Dialogue: «电梯又坏了！咱们可住二十二层啊！» «通知说，半个小时以后才能修好。» «与其干等，不如走上去，就当锻炼身体。» «我宁可等一个小时，也不爬二十二层楼！» «爬楼对心脏有好处，你最近胖了不少。» «走就走。» «刚到八层，怎么喘成这样？» «歇一会儿……早知道这样，还不如在楼下喝冷饮呢。» «坚持！想想冰箱里的西瓜！» «为了西瓜，我拼了！……十五层……二十层……» «到了！十八分钟，咱们成功了！» «快开门，这两条腿不属于我了。» «钥匙呢？不是在你那儿吗？» «我以为在你那儿！……糟糕，忘在车里了！» «你听，什么声音？» «是电梯，修好了！我早就说过：与其爬楼，不如等一等！»
- Last line: «是电梯，修好了！我早就说过：与其爬楼，不如等一等！ Shì diàntī, xiūhǎo le! Wǒ zǎo jiù shuōguo: yǔqí pá lóu, bùrú děng yi děng!» = È l'ascensore, l'hanno riparato! Io l'avevo detto: piuttosto che salire a piedi, meglio aspettare!
- Grammar: explained: choosing between two bad things: «与其A，不如B yǔqí A, bùrú B» = piuttosto che A, meglio B (the choice is the second); «宁可A，也不B nìngkě A, yě bù B» = preferisco A pur di non fare B (the choice is the first); «不如 bùrú» alone = tanto vale, e è meglio; «走就走 zǒu jiù zǒu» = e va bene, andiamo; «成 chéng» after a verb = diventare: «喘成这样 chuǎn chéng zhèyàng».
- Words: 层 céng = piano (measure word); 通知 tōngzhī (个、份) = avviso; 与其 yǔqí = piuttosto che; 干等 gān děng = aspettare a vuoto; 不如 bùrú = meglio; 宁可 nìngkě = preferire; 胖 pàng = grasso, ingrassare; 坚持 jiānchí = tener duro; 钥匙 yàoshi (把) = chiave; 喘 chuǎn = ansimare; 歇 xiē = riposare un po'; 冷饮 lěngyǐn (杯、瓶) = bibita fredda; 拼 pīn = mettercela tutta; 成功 chénggōng = riuscire, successo; 属于 shǔyú = appartenere a; 糟糕 zāogāo = accidenti.
- Notes: «走就走 zǒu jiù zǒu», «买就买 mǎi jiù mǎi»: the verb twice around «就 jiù»; «早知道 zǎo zhīdào» = se l'avessi saputo; «不少 bù shǎo» = parecchio; three words for bad luck: «糟糕 zāogāo», «倒霉 dǎoméi», «完了 wán le»; «脏 zàng» here, «脏 zāng» = sporco in 54.
- Characters: «层 céng», «屋 wū», «居 jū»: 尸 stands here for a building; «歇 xiē», «喝 hē» have the same right side or left side: look before reading.
- Culture: buildings above the sixth floor have a lift, those under it often not: floors without a lift cost less (to check with a source).
- Refs: 86 («楼梯 lóutī»), 66 («出来 chūlai»), 89 («以为 yǐwéi»).
- Pinyin by hand: «电梯又坏了！咱们可住二十二层啊！ Diàntī yòu huài le! Zánmen kě zhù èrshí'èr céng a!» «与其干等，不如走上去，就当锻炼身体。 Yǔqí gān děng, bùrú zǒu shàngqu, jiù dàng duànliàn shēntǐ.» «是电梯，修好了！我早就说过：与其爬楼，不如等一等！ Shì diàntī, xiūhǎo le! Wǒ zǎo jiù shuōguo: yǔqí pá lóu, bùrú děng yi děng!»

### 97 · B2 · 13 lines · ~198 characters · 马马虎虎 Mǎmahūhū (Così così)
- Scene: The table of a family in Hangzhou: a young Italian eats for the first time with the parents of his girlfriend.
- Voices: m (the Italian) and f (the mother): m ends.
- Dialogue: «阿姨，我来帮您端菜！» «不用，你是客人，千万别客气！快坐。» «哇，这么丰盛的晚餐！真是……一举两得？» «哈哈，你想说的是“丰富多彩”吧？» «对！为了今天，我背了二十个成语。» «不简单！我们家的孩子都没有你努力。» «成语太有意思了：只有四个字，后面却有一个故事。» «没错。比如“画蛇添足”，意思是做了多余的事。来，尝尝这条鱼。» «味道……马马虎虎！» «……是吗？是不是盐放多了？» «不是，我是说太好吃了！又有马，又有虎，难道不是很棒的意思吗？» «孩子，“马马虎虎”的意思是“还可以”，或者“不认真”！» «糟糕！我送给叔叔的贺卡上写着：“祝您一辈子马马虎虎”！»
- Last line: «糟糕！我送给叔叔的贺卡上写着：“祝您一辈子马马虎虎”！ Zāogāo! Wǒ sòng gěi shūshu de hèkǎ shang xiězhe: “Zhù nín yíbèizi mǎmahūhū”!» = Accidenti! Sul biglietto d'auguri che ho regalato allo zio c'è scritto: "Le auguro una vita così così"!
- Grammar: explained: the chengyu (成语): four characters, one word, often a story behind them; one does not change a character; their place in the sentence: predicate («画蛇添足 huàshé-tiānzú»), before a noun with «的 de», before a verb with «地 de» («高高兴兴地回家 gāogāoxìngxìng de huí jiā» is no chengyu, but the same music); when a foreigner uses one, it must fit: one well chosen is worth twenty; «比如 bǐrú» = per esempio; «是说 shì shuō» = intendo dire.
- Words: 事 shì (件) = cosa, faccenda; 千万 qiānwàn = mi raccomando; 丰盛 fēngshèng = abbondante; 晚餐 wǎncān (顿) = cena; 哈哈 hāhā = ah ah; 一举两得 yìjǔ-liǎngdé = due piccioni con una fava; 丰富多彩 fēngfù-duōcǎi = ricco e vario; 成语 chéngyǔ (个、条) = espressione di quattro caratteri; 比如 bǐrú = per esempio; 画蛇添足 huàshé-tiānzú = aggiungere le zampe al serpente (strafare); 多余 duōyú = di troppo; 马马虎虎 mǎmahūhū = così così; 虎 hǔ = tigre; 棒 bàng = formidabile; 是……的意思 shì…… de yìsi = vuol dire; 认真 rènzhēn = serio, accurato; 贺卡 hèkǎ (张) = biglietto d'auguri; 一辈子 yíbèizi = tutta la vita.
- Notes: how the story of «画蛇添足 huàshé-tiānzú» goes, in four Italian lines (from 战国策, Strategies of the Warring States); «不简单 bù jiǎndān» = complimenti, mica facile; «你是客人 nǐ shì kèrén» ; «阿姨 āyí» for the mother of a friend; two literal translations that deceive: «马马虎虎 mǎmahūhū», and «小心 xiǎoxīn» (literally "small heart").
- Characters: «虎 hǔ», «龙 lóng», «马 mǎ», «鸟 niǎo»: animals that were drawings; in «蛇 shé» the snake was the right half, 它.
- Culture: when one is invited: how one praises the food, why the host says that there is nothing to eat with twelve dishes on the table; gifts taken with two hands and not opened at once.
- Refs: 48 («写着 xiězhe»), 87 («难道 nándào»), 65 («父母 fùmǔ»), 54 («厉害 lìhai»).
- Pinyin by hand: «阿姨，我来帮您端菜！ Āyí, wǒ lái bāng nín duān cài!» «哇，这么丰盛的晚餐！真是……一举两得？ Wā, zhème fēngshèng de wǎncān! Zhēn shì…… yìjǔ-liǎngdé?» «对！为了今天，我背了二十个成语。 Duì! Wèile jīntiān, wǒ bèile èrshí ge chéngyǔ.»

### 98 · B2 · revision · 14 lines · ~196 characters · 复习 Fùxí (Ripasso)
- Scene: The courtyard of a village house in Guangxi: a journalist with a notebook and an old man as straight as a pine.
- Voices: f (the journalist) and m (the old man): m ends.
- Dialogue: «大爷，您的精神真好！根据调查，这个村子的老人特别长寿。» «哪里哪里！请坐，喝茶。» «通过这次采访，我们想了解您长寿的秘密。» «与其说是秘密，不如说是习惯。我早睡早起，每天走五公里。» «关于饮食呢？» «多吃蔬菜以及水果，少放盐。我宁可饿一点儿，也不吃得太饱。» «抽烟喝酒吗？» «绝对不抽，也不喝。此外，我从来不生气。» «真让人佩服！您今年多大年纪？» «不大，才七十九。» «……屋里是什么声音？好像有人在唱歌。» «别管他！那是我父亲。» «您父亲？！他今年多大？» «一百零二。由于昨天过生日，他跟朋友喝了一夜的酒，到现在还没睡呢！»
- Last line: «一百零二。由于昨天过生日，他跟朋友喝了一夜的酒，到现在还没睡呢！ Yìbǎi líng èr. Yóuyú zuótiān guò shēngrì, tā gēn péngyou hēle yí yè de jiǔ, dào xiànzài hái méi shuì ne!» = Centodue. Siccome ieri era il suo compleanno, ha bevuto tutta la notte con gli amici e non è ancora andato a dormire!
- Sections: 1 the connectives of writing, beside their sisters in speech (table: 由于 and 因为, 因此 and 所以, 此外 and 还有, 与 and 和, 而 and 可是, 若 none, 即使 and 就算, 关于, 根据, 通过); 2 choosing: «与其……不如…… yǔqí…… bùrú……», «宁可……也不…… nìngkě…… yě bù……», «还是……吧 háishi…… ba», «或者 huòzhě» (table); 3 the last of the traps of an Italian, one line each with the lesson: 是 before an adjective, 了 as a past, the place after the verb, 二 and 两, 不 and 没, 的 and 得 and 地, 和 between clauses, 想 and 要 and 觉得, 会 and 能 and 可以, 以为; 4 how to read a text: look for the verb, then for what stands before 的; 5 the formal letter in five lines; 6 «成 chéng» , «成为 chéngwéi», «成功 chénggōng», «成语 chéngyǔ», «完成 wánchéng» (one character, five words); 7 two readings: 地, 倒, 干, 脏, 还, 空 (table).
- Notes: new words in the dialogue, to name in the opening lines: «精神 jīngshen» = vitalità, «调查 diàochá» = indagine, «村子 cūnzi» = villaggio, «长寿 chángshòu» = longevo, «哪里哪里 nǎli nǎli» = ma si figuri, «屋里 wū li» = in casa, «饮食 yǐnshí» = alimentazione, «蔬菜 shūcài» = verdura, «佩服 pèifú» = ammirare, «父亲 fùqīn» = padre, «抽烟 chōuyān» = fumare (36), «少 shǎo» + verb = di meno.
- Refs: 92–97, 78–91.
- Pinyin by hand: «大爷，您的精神真好！根据调查，这个村子的老人特别长寿。 Dàye, nín de jīngshen zhēn hǎo! Gēnjù diàochá, zhège cūnzi de lǎorén tèbié chángshòu.» «与其说是秘密，不如说是习惯。我早睡早起，每天走五公里。 Yǔqí shuō shì mìmì, bùrú shuō shì xíguàn. Wǒ zǎo shuì zǎo qǐ, měi tiān zǒu wǔ gōnglǐ.»

## Week 15

### 99 · B2 · 9 lines · ~205 characters · 学完了，然后呢？ Xuéwán le, ránhòu ne? (Finito il libro, e poi?)
- Scene: Text: a teacher answers the question that everybody asks at the end of a course.
- Voices: f, one voice.
- Dialogue: «很多人问我：课本学完了，怎么才能不忘？» «首先，别太着急：周末学五个小时，不如每天学二十分钟，这样效果更好。» «其次，把手机改成中文。第一天你也许找不到闹钟，会迟到，不过这个词你永远忘不了。» «第三，跟着电视剧大声念。即使邻居以为你疯了，也别停止。» «第四，去中国饭馆，把菜名念出来。念错了，就能吃到新菜！» «第五，找一个中国朋友，互相帮助：你教他做比萨，他教你包饺子。» «最重要的是，别怕犯错误。说错一百次的人，比从来不开口的人流利。» «有人问：“老师，那什么时候才能学完呢？”» «这个我也不清楚：我自己还没学完呢！»
- Last line: «这个我也不清楚：我自己还没学完呢！ Zhège wǒ yě bù qīngchu: wǒ zìjǐ hái méi xuéwán ne!» = Questo non lo so neanch'io: nemmeno io ho ancora finito!
- Grammar: explained: how a written speech is ordered: «首先 shǒuxiān», «其次 qícì», «第三 dì sān», «最重要的是 zuì zhòngyào de shì», «总之 zǒngzhī»; «把A改成B bǎ A gǎichéng B» = cambiare A in B (成: 96); nothing else new: the whole course at work, each construction with the lesson that brought it.
- Words: 课本 kèběn (本) = libro di testo; 效果 xiàoguǒ (个) = effetto, risultato; 首先 shǒuxiān = in primo luogo; 其次 qícì = in secondo luogo; 改 gǎi = cambiare, correggere; 词 cí (个) = parola; 永远 yǒngyuǎn = per sempre; 念 niàn = leggere ad alta voce; 停止 tíngzhǐ = smettere; 帮助 bāngzhù = aiutare, aiuto; 犯 fàn = commettere; 错误 cuòwù (个) = errore; 开口 kāikǒu = aprire bocca; 流利 liúlì = fluente.
- Notes: «忘不了 wàngbuliǎo» = non si dimentica (48); «开口 kāikǒu» = parlare; «犯错误 fàn cuòwù», «说错 shuōcuò», «念错 niàncuò»; the proverb «活到老，学到老 huó dào lǎo, xuédào lǎo» = non si finisce mai di imparare; what to read next: subtitles, menus, comics, the messages of friends.
- Characters: the dictionary by radicals and the dictionary in the phone: how to look up a character one cannot read: draw it with a finger, or photograph it.
- Culture: films and series with subtitles in characters: in China nearly everything has them, because the characters unite those whom the pronunciation divides.
- Refs: 96, 79, 85, 87, 11 («比萨 bǐsà»).

### 100 · B2 · 9 lines · ~211 characters · 再见！ Zàijiàn! (Arrivederci!)
- Scene: Text: the course takes its leave, and looks back at the lift of lesson 1.
- Voices: f, one voice.
- Dialogue: «你还记得第一课吗？电梯里的两个邻居，只说了几句话。» «那时候，你连“我很忙”都觉得难：四个声调，没有字母，满纸小画儿。» «现在，你看得懂菜单，会讲价，还听得出来谁在开玩笑。» «一百课，一千多个字：一篇普通的文章，你能读懂一大半了。» «当然，路还很长。你还会念错，还会把“睡觉”说成“水饺”。» «别担心：中国人也常常忘记一个字怎么写。» «语言不是一座山，爬到山顶就算结束，而是一条河，天天向前流，带你去看更大的世界。» «中国人离开朋友的时候，不说“结束”，而说“再见”：“再”是又一次，“见”是见面。» «所以，这不是告别，而是约会。那么，明天，第五十二课，再见！»
- Last line: «所以，这不是告别，而是约会。那么，明天，第五十二课，再见！ Suǒyǐ, zhè bú shì gàobié, ér shì yuēhuì. Nàme, míngtiān, dì wǔshí'èr kè, zàijiàn!» = Quindi questo non è un addio, è un appuntamento. Allora a domani, alla lezione cinquantadue: arrivederci!
- Grammar: nothing new: «不是……而是…… bú shì…… ér shì……» (86), «连……都 lián…… dōu» (67), «看得懂 kàndedǒng» (48), «把……说成 bǎ…… shuō chéng» (99) and the rest of the way, each with its lesson; the last note shows «再见 zàijiàn» taken apart, as in lesson 1.
- Words: 声调 shēngdiào (个) = tono; 字母 zìmǔ (个) = lettera (dell'alfabeto); 画儿 huàr (张、幅) = disegno, quadro; 讲价 jiǎng jià = contrattare; 开玩笑 kāi wánxiào = scherzare; 大半 dàbàn = più di metà; 算 suàn = contare, valere; 结束 jiéshù = finire; 河 hé (条) = fiume; 向前 xiàng qián = in avanti; 世界 shìjiè (个) = mondo; 担心 dānxīn = preoccuparsi; 告别 gàobié = dire addio; 约会 yuēhuì (个) = appuntamento.
- Notes: «睡觉 shuìjiào» and «水饺 shuǐjiǎo»: the same syllables, other tones, and a dish in place of a sleep; «忘记一个字怎么写 wàngjì yí ge zì zěnme xiě»: «提笔忘字 tíbǐwàngzì» = prendere la penna e dimenticare il carattere, since everybody types pinyin; the second wave: from tomorrow lesson 52, one a day up to 100, this time from Italian into Chinese; how far one is: B2, and what is still missing.
- Characters: how many characters: a thousand cover about nine tenths of a page (to check with a source); the others are guessed by their halves: a sense and a sound.
- Culture: what one says when leaving in China: «慢走 màn zǒu», «路上小心 lùshang xiǎoxīn», «到家了告诉我 dào jiā le gàosu wǒ».
- Refs: 1, 7, 35, 48, 52, 67, 86.
- Pinyin by hand: «当然，路还很长。你还会念错，还会把“睡觉”说成“水饺”。 Dāngrán, lù hái hěn cháng. Nǐ hái huì niàncuò, hái huì bǎ “shuìjiào” shuōchéng “shuǐjiǎo”.» «中国人离开朋友的时候，不说“结束”，而说“再见”：“再”是又一次，“见”是见面。 Zhōngguórén líkāi péngyou de shíhou, bù shuō “jiéshù”, ér shuō “zàijiàn”: “zài” shì yòu yí cì, “jiàn” shì jiànmiàn.»
