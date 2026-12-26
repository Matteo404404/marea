# Cohesion audit of the three Chinese courses (2026-12-26)

Scope: the 270 lessons, the three plan files and the three books. Line numbers are those of the file in work/zh/it/<stage>/ (plan: work/zh/it/<stage>.md; libro: content/zh/appendix-<stage>.it.txt). The merged lesson files content/zh/*.txt were not touched.

## Changes other than pinyin, with the reason

| Course, lesson | Old -> new | Why |
|---|---|---|
| F 001 | «Sì?», «No!» -> "Sì?", "No!" (also «Pronuncia» -> "Pronuncia" twice in the Fondamenti book) | «» hold Chinese only |
| F 051, 066 | "... Oh!", "... Rimetti" -> "...Oh!", "...Rimetti" | opening dots |
| P 039 | 到底是……还是…… (Fondamenti, 69) -> the reference is on 到底 | 69 teaches 到底 only |
| P 048, 050, 057, 061; M 004, 011, 032, 080 | reference moved onto the words the named lesson has (不管, 如果, 越来越, 自行车, 像……似的, 手头, 宁可……也不, 先是) | the quoted words were not there |
| P 033 | 于 "nato a" (Fondamenti, 95) -> (lezione 4) | F 95 has no 于 |
| M 075 | cause after, with 因为 (Perfezionamento, 13) -> 19 | P 13 has no 因为 |
| M 037 | 据 (Perfezionamento, 36) -> 15 | P 36 has no 据 |
| M 001, 003, 014, 019, 034, 040, 049, 075, 076, 078, 084; P 052, 067; F 067 | "parola/parole" -> "carattere/caratteri" where 字 is counted or read | one name for one thing |
| M 052 note 1 | «弄 nòng» si legge lòng, non nòng -> «弄 lòng» non si legge nòng | the pinyin contradicted the note |
| M 060, 061, 062, 066, 046; P 006 | lei / suo -> Lei / Suo / Sua | polite form |
| M 019 line 15 | "ti stanno attaccate" -> "Le stanno attaccate" | tu and Lei in one line |
| P 038 lines 9, 11, 13, 15 and note 5 | tu -> Lei for the granddaughter, note rewritten | «您» is Lei, as in the other courses |
| M 095 ex 1 | "I noodles sono appena cotti" -> "La pasta è appena cotta" | cooked by an Italian grandmother in Italy |
| M 021 | "il vecchio Qin del primo piano" (一楼) -> "del pianterreno" | 一楼 is the ground floor, as elsewhere |
| M 019 note | adds "(lo Yangtze di Perfezionamento, lezione 18)" after Fiume Azzurro | one river, two names |
| P 059 note 2, P book | spaghetti di soia -> spaghettini di fecola (粉丝) | Fondamenti's name |
| M 100 note | 香菜 (根) -> (棵) | Fondamenti's measure word |
| M 096 note 12 | adds (Perfezionamento, lezione 53) to the 乌 explanation | already explained there |

## Pinyin: one form (lessons, plans, books)

街上 jiē shang; 一早 yìzǎo; 也好 yě hǎo; 脚下 jiǎoxià; 从头到脚 cóngtóudàojiǎo, 从头到尾 cóngtóudàowěi; V + 好 one word (睡好, 吃好, 收好, 关好, 订好, 照好, 洗好); 过 in 从来没……过 guo; 哪里 nǎli; 倒是 dàoshi; 不再 bú zài; 改天 gǎi tiān; 要不是 yàobushì; 长高 zhǎnggāo; 下面 xiàmiàn; 本市 běnshì; 满头大汗 mǎntóudàhàn; 说来说去 shuō lái shuō qù; 清蒸 qīngzhēng; 换乘 huànchéng; 十几 shíjǐ; 那位 nàwèi (the two lines plan_zh.py was already reporting); 趁热吃 chèn rè chī.

Already uniform, nothing changed: 开饭 kāi fàn, 拿出 (náchū before an object, ná chūlai), 站起身来, 一家人 yìjiārén, 台上 tái shang, 包好, 做好, 往前, 刚刚, 知道 zhīdào (course form), 道理 dàoli. No "Lao X" in Italian, no nested double quotes, no 《》 used as punctuation in a note. Terms (carattere, parola di misura, particella, risultato, tema) had no competing variant; no "classificatore".

## Every changed line

| Course | Lesson | Place | Old -> new | Why |
|---|---|---|---|---|
| Fondamenti | 001 | riga 35, nota 1 | `nostro «Sì?» al` -> `nostro "Sì?" al`; `un «No!» secco` -> `un "No!" secco` | vedi la tabella dei motivi |
| Fondamenti | 029 | riga 43, pinyin | `yào zhǎng gāo!` -> `yào zhǎnggāo!` | una sola grafia del pinyin |
| Fondamenti | 029 | riga 50, nota 1 | `长高 zhǎng gāo»` -> `长高 zhǎnggāo»` | una sola grafia del pinyin |
| Fondamenti | 029 | riga 62, nota 8 | `yào zhǎng gāo»:` -> `yào zhǎnggāo»:`; `长高 zhǎng gāo»` -> `长高 zhǎnggāo»` | una sola grafia del pinyin |
| Fondamenti | 035 | riga 112, tabella | `长高 zhǎng gāo \|` -> `长高 zhǎnggāo \|` | una sola grafia del pinyin |
| Fondamenti | 049 | riga 135, tabella | `yào zhǎng gāo \|` -> `yào zhǎnggāo \|` | una sola grafia del pinyin |
| Fondamenti | 049 | riga 137, tabella | `yào zhǎng gāo \|` -> `yào zhǎnggāo \|` | una sola grafia del pinyin |
| Fondamenti | 051 | riga 33, italiano | `.. Oh!` -> `..Oh!` | una sola grafia del pinyin |
| Fondamenti | 056 | riga 135, tabella | `yào zhǎng gāo!` -> `yào zhǎnggāo!` | una sola grafia del pinyin |
| Fondamenti | 062 | riga 73, pinyin | `chuānghu guān hǎo.` -> `chuānghu guānhǎo.` | una sola grafia del pinyin |
| Fondamenti | 066 | riga 51, italiano | `.. Rimetti` -> `..Rimetti` | una sola grafia del pinyin |
| Fondamenti | 067 | riga 63, nota 4 | `… guò».` -> `… guo».` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | 067 | riga 87, italiano | `nemmeno una parola.` -> `nemmeno un carattere.` | 字 è «carattere» |
| Fondamenti | 070 | riga 123, nota 6 | `… guò»` -> `… guo»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | 070 | riga 127 | `… guò»` -> `… guo»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | 071 | riga 23, pinyin | `Zài nǎlǐ xué` -> `Zài nǎli xué` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | 071 | riga 56, nota 3 | `zài nǎlǐ xué` -> `zài nǎli xué`; `哪里 nǎlǐ»` -> `哪里 nǎli»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | 073 | riga 26, pinyin | `: Xǐ hǎo le` -> `: Xǐhǎo le` | una sola grafia del pinyin |
| Fondamenti | 076 | riga 20, pinyin | `zài xiàmian hē` -> `zài xiàmiàn hē` | vedi la tabella dei motivi |
| Fondamenti | 082 | riga 53, pinyin | `dōu dìng hǎo le` -> `dōu dìnghǎo le` | una sola grafia del pinyin |
| Fondamenti | 082 | riga 68, nota 6 | `dōu dìng hǎo le` -> `dōu dìnghǎo le` | una sola grafia del pinyin |
| Fondamenti | 085 | riga 16, pinyin | `qǐng shí jǐ ge` -> `qǐng shíjǐ ge` | una sola grafia del pinyin |
| Fondamenti | 094 | riga 13, pinyin | `bōsòng běn shì xīnwén` -> `bōsòng běnshì xīnwén` | una sola grafia del pinyin |
| Fondamenti | 094 | riga 44, nota 1 | `本市 běn shì»` -> `本市 běnshì»` | una sola grafia del pinyin |
| Fondamenti | piano | riga 402 | `… guò»` -> `… guo»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | piano | riga 417 | `哪里 nǎlǐ =` -> `哪里 nǎli =` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | piano | riga 439 | `长高 zhǎng gāo»` -> `长高 zhǎnggāo»` | una sola grafia del pinyin |
| Fondamenti | piano | riga 745 | `! Nà wèi nǎinai` -> `! Nàwèi nǎinai` | una sola grafia del pinyin |
| Fondamenti | piano | riga 818 | `长高 zhǎng gāo»)` -> `长高 zhǎnggāo»)` | una sola grafia del pinyin |
| Fondamenti | piano | riga 928 | `… guò»` -> `… guo»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | piano | riga 955 | `清蒸 qīng zhēng =` -> `清蒸 qīngzhēng =` | una sola grafia del pinyin |
| Fondamenti | piano | riga 967 | `… guò»;` -> `… guo»;` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | piano | riga 980 | `哪里 nǎlǐ =` -> `哪里 nǎli =` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | piano | riga 981 | `哪里 nǎlǐ»` -> `哪里 nǎli»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | piano | riga 1049 | `zài xiàmian hē` -> `zài xiàmiàn hē` | vedi la tabella dei motivi |
| Fondamenti | piano | riga 1119 | `dōu dìng hǎo le` -> `dōu dìnghǎo le` | una sola grafia del pinyin |
| Fondamenti | piano | riga 1159 | `十几个 shí jǐ ge` -> `十几个 shíjǐ ge` | una sola grafia del pinyin |
| Fondamenti | piano | riga 1273 | `换乘 huàn chéng =` -> `换乘 huànchéng =` | una sola grafia del pinyin |
| Fondamenti | piano | riga 1274 | `换乘 huàn chéng»:` -> `换乘 huànchéng»:` | una sola grafia del pinyin |
| Fondamenti | piano | riga 1278 | `bōsòng běn shì xīnwén` -> `bōsòng běnshì xīnwén` | una sola grafia del pinyin |
| Perfezionamento | 006 | riga 40, pinyin | `… Zhào hǎo le` -> `… Zhàohǎo le` | una sola grafia del pinyin |
| Perfezionamento | 006 | riga 50, italiano | `la sua patente` -> `la Sua patente` | una sola grafia del pinyin |
| Perfezionamento | 017 | riga 22, pinyin | `yǒu shí jǐ ge` -> `yǒu shíjǐ ge` | una sola grafia del pinyin |
| Perfezionamento | 017 | riga 25, pinyin | `: Yàobú shì wǒ` -> `: Yàobushì wǒ` | vedi la tabella dei motivi |
| Perfezionamento | 021 | riga 42, pinyin | `shíwù shōu hǎo,` -> `shíwù shōuhǎo,` | una sola grafia del pinyin |
| Perfezionamento | 027 | riga 13, pinyin | `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma` | una sola grafia del pinyin |
| Perfezionamento | 027 | riga 62, nota 1 | `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma`; `睡好了吗 shuì hǎo le` -> `睡好了吗 shuìhǎo le` | una sola grafia del pinyin |
| Perfezionamento | 028 | riga 136, tabella | `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma`; `睡好了吗 shuì hǎo le` -> `睡好了吗 shuìhǎo le` | una sola grafia del pinyin |
| Perfezionamento | 028 | riga 137 | `睡好了吗 shuì hǎo le` -> `睡好了吗 shuìhǎo le`; `Zuótiān shuì hǎo le` -> `Zuótiān shuìhǎo le` | una sola grafia del pinyin |
| Perfezionamento | 029 | riga 28, pinyin | `yǒu mǎn tóu dà hàn.` -> `yǒu mǎntóudàhàn.` | una sola grafia del pinyin |
| Perfezionamento | 030 | riga 81, pinyin | `mén guān hǎo.` -> `mén guānhǎo.` | una sola grafia del pinyin |
| Perfezionamento | 033 | riga 51, nota 2 | `(Fondamenti, lezione 95).` -> `(lezione 4).` | rimando: la lezione citata non aveva quelle parole o quel punto |
| Perfezionamento | 035 | riga 34, pinyin | `Zhè dào shì zhēn` -> `Zhè dàoshi zhēn` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 038 | riga 38, italiano | `, puoi parlare` -> `, può parlare` | Lei per 您 |
| Perfezionamento | 038 | riga 44, italiano | `Come fai a` -> `Come fa a` | Lei per 您 |
| Perfezionamento | 038 | riga 50, italiano | `: Fai come` -> `: Lei fa come` | Lei per 您 |
| Perfezionamento | 038 | riga 56, italiano | `? Te li ridò` -> `? Glieli ridò` | Lei per 您 |
| Perfezionamento | 038 | riga 66, nota 5 | `si dice tu, e la traduzione lo fa.` -> `si direbbe tu; la traduzione tiene il Lei, per far sentire il «您 nín».` | Lei per 您 |
| Perfezionamento | 039 | riga 19, pinyin | `zài jiēshang mài` -> `zài jiē shang mài` | una sola grafia del pinyin |
| Perfezionamento | 039 | riga 40, pinyin | `, jiēshang búzài zǒu` -> `, jiē shang bú zài zǒu` | una sola grafia del pinyin |
| Perfezionamento | 039 | riga 57, nota 5 | `…» (` -> `…»: «到底 dàodǐ» (`; `69): alla` -> `69) qui è alla` | vedi la tabella dei motivi |
| Perfezionamento | 039 | riga 58, nota 6 | `不再 búzài»` -> `不再 bú zài»` | una sola grafia del pinyin |
| Perfezionamento | 039 | riga 81, pinyin | `shūdiàn búzài mài` -> `shūdiàn bú zài mài` | una sola grafia del pinyin |
| Perfezionamento | 042 | riga 79 | `不再 búzài»,` -> `不再 bú zài»,` | una sola grafia del pinyin |
| Perfezionamento | 042 | riga 133 | `不再 búzài»` -> `不再 bú zài»`; `街上不再走汽车 jiēshang búzài zǒu` -> `街上不再走汽车 jiē shang bú zài zǒu` | una sola grafia del pinyin |
| Perfezionamento | 048 | riga 54, nota 5 | `…» (` -> `…», con «不管 bùguǎn» (` | vedi la tabella dei motivi |
| Perfezionamento | 050 | riga 56, nota 4 | `yǒu» (` -> `yǒu», con «如果 rúguǒ» (` | vedi la tabella dei motivi |
| Perfezionamento | 052 | riga 40, pinyin | `Tā cóng tóu dào jiǎo kànle` -> `Tā cóngtóudàojiǎo kànle` | una sola grafia del pinyin |
| Perfezionamento | 052 | riga 50, italiano | `indicato le parole sulla` -> `indicato i caratteri sulla` | 字 è «carattere» |
| Perfezionamento | 052 | riga 58, nota 6 | `从头到脚 cóng tóu dào jiǎo»` -> `从头到脚 cóngtóudàojiǎo»` | una sola grafia del pinyin |
| Perfezionamento | 052 | riga 77 | `从头到脚 cóng tóu dào jiǎo»,` -> `从头到脚 cóngtóudàojiǎo»,` | una sola grafia del pinyin |
| Perfezionamento | 052 | riga 108, pinyin | `, cóng tóu dào jiǎo dōu` -> `, cóngtóudàojiǎo dōu` | una sola grafia del pinyin |
| Perfezionamento | 053 | riga 28, pinyin | `Zhù nǎlǐ?` -> `Zhù nǎli?` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 053 | riga 40, pinyin | `qù nǎlǐ le` -> `qù nǎli le` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 056 | riga 14, pinyin | `nǐ cóng tóu dào wěi kàn` -> `nǐ cóngtóudàowěi kàn` | una sola grafia del pinyin |
| Perfezionamento | 056 | riga 151, tabella | `从头到脚 cóng tóu dào jiǎo,` -> `从头到脚 cóngtóudàojiǎo,` | una sola grafia del pinyin |
| Perfezionamento | 057 | riga 57, nota 2 | `yuǎn» (` -> `yuǎn», con «越来越 yuè lái yuè» (`; `60) è` -> `60), è` | vedi la tabella dei motivi |
| Perfezionamento | 057 | riga 90, pinyin | `chéngle shí jǐ zhǒng` -> `chéngle shíjǐ zhǒng` | una sola grafia del pinyin |
| Perfezionamento | 059 | riga 57, nota 2 | `gli spaghetti di soia.` -> `gli spaghettini di fecola.` | vedi la tabella dei motivi |
| Perfezionamento | 060 | riga 25, pinyin | `Wǒ nǎlǐ shì` -> `Wǒ nǎli shì` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 060 | riga 55, nota 3 | `wǒ nǎlǐ shì` -> `wǒ nǎli shì`; `… nǎlǐ shì` -> `… nǎli shì` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 060 | riga 75, pinyin | `Tā nǎlǐ shì` -> `Tā nǎli shì` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 061 | riga 56, nota 4 | `» (Fondamenti` -> `» dice il giro, in «自行车 zìxíngchē» (Fondamenti`; `70) dice il giro;` -> `70);` | rimando: la lezione citata non aveva quelle parole o quel punto; vedi la tabella dei motivi |
| Perfezionamento | 063 | riga 30, pinyin | `zhè nǎlǐ shì` -> `zhè nǎli shì` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 066 | riga 37, pinyin | `wūzi dào shì shōushi` -> `wūzi dàoshi shōushi` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 066 | riga 61, nota 6 | `倒是 dàoshì»` -> `倒是 dàoshi»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 066 | riga 106, pinyin | `gē dàoshì hǎotīng` -> `gē dàoshi hǎotīng` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | 067 | riga 94, italiano | `sono parole difficili` -> `sono caratteri difficili` | 字 è «carattere» |
| Perfezionamento | piano | riga 415 | `Yǒu shuì hǎo ma` -> `Yǒu shuìhǎo ma`; `？ Shuì hǎo le` -> `？ Shuìhǎo le` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 421 | `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 442 | `满头大汗 mǎn tóu dà hàn =` -> `满头大汗 mǎntóudàhàn =` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 520 | `Zhè dào shì zhēn` -> `Zhè dàoshi zhēn` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | piano | riga 566 | `不再 búzài =` -> `不再 bú zài =` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 603 | `不再 búzài»,` -> `不再 bú zài»,` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 730 | `从头到脚 cóng tóu dào jiǎo»)` -> `从头到脚 cóngtóudàojiǎo»)` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 731 | `从头到脚 cóng tóu dào jiǎo =` -> `从头到脚 cóngtóudàojiǎo =` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 735 | `Tā cóng tóu dào jiǎo kànle` -> `Tā cóngtóudàojiǎo kànle` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 780 | `从头到尾 cóng tóu dào wěi =` -> `从头到尾 cóngtóudàowěi =` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 783 | `nǐ cóng tóu dào wěi kàn` -> `nǐ cóngtóudàowěi kàn` | una sola grafia del pinyin |
| Perfezionamento | piano | riga 829 | `… nǎlǐ shì` -> `… nǎli shì` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | piano | riga 904 | `倒是 dàoshì»` -> `倒是 dàoshi»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | 001 | riga 13, pinyin | `yǒu shí jǐ jiàn` -> `yǒu shíjǐ jiàn` | una sola grafia del pinyin |
| Padronanza | 001 | riga 32, italiano | `sono appese due parole,` -> `sono appesi due caratteri,` | 字 è «carattere» |
| Padronanza | 001 | riga 62, nota 7 | `改天 gǎitiān»` -> `改天 gǎi tiān»` | una sola grafia del pinyin |
| Padronanza | 003 | riga 91, italiano | `nemmeno una parola di` -> `nemmeno un carattere di` | 字 è «carattere» |
| Padronanza | 003 | riga 105, italiano | `due sole parole:` -> `due soli caratteri:` | 字 è «carattere» |
| Padronanza | 004 | riga 22, pinyin | `dàsuàn yì zǎo jiù` -> `dàsuàn yìzǎo jiù` | una sola grafia del pinyin |
| Padronanza | 004 | riga 59, nota 4 | `一早就 yì zǎo jiù` -> `一早就 yìzǎo jiù`; `一早 yì zǎo»,` -> `一早 yìzǎo»,` | una sola grafia del pinyin |
| Padronanza | 004 | riga 66, nota 11 | `» (Fondamenti` -> `» fa il paragone, con «像……似的 xiàng…… shìde» (Fondamenti`; `76) fa il paragone.` -> `76).` | rimando: la lezione citata non aveva quelle parole o quel punto; vedi la tabella dei motivi |
| Padronanza | 011 | riga 91, nota 12 | `jǐn»` -> `jǐn», con «手头 shǒutóu»` | vedi la tabella dei motivi |
| Padronanza | 014 | riga 23, italiano | `l'ultima parola di` -> `l'ultimo carattere di` | 字 è «carattere» |
| Padronanza | 019 | riga 56, italiano | `invece ti stanno` -> `invece Le stanno` | Lei per 您 |
| Padronanza | 019 | riga 95, nota 13 | `Azzurro e` -> `Azzurro (lo Yangtze di Perfezionamento, lezione 18) e` | rimando: la lezione citata non aveva quelle parole o quel punto |
| Padronanza | 019 | riga 134, italiano | `più parole ci` -> `più caratteri ci` | 字 è «carattere» |
| Padronanza | 021 | riga 23, italiano | `del primo piano si` -> `del pianterreno si` | vedi la tabella dei motivi |
| Padronanza | 027 | riga 85, pinyin | `, jiēshang de` -> `, jiē shang de` | una sola grafia del pinyin |
| Padronanza | 032 | riga 72, nota 5 | `pá……` -> `pá…… yě bù……», lo schema «宁可……也不…… nìngkě……` | vedi la tabella dei motivi |
| Padronanza | 034 | riga 68, nota 7 | `: la quarta parola è quella che` -> `: il quarto carattere è quello che` | 字 è «carattere» |
| Padronanza | 037 | riga 122, nota 13 | `lezione 36).` -> `lezione 15).` | rimando: la lezione citata non aveva quelle parole o quel punto |
| Padronanza | 039 | riga 37, pinyin | `zài nǎlǐ.` -> `zài nǎli.` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | 040 | riga 41, italiano | `ma le parole "` -> `ma i caratteri "`; `già uscite dalla` -> `già usciti dalla`; `ed entrate nella` -> `ed entrati nella` | 字 è «carattere»; vedi la tabella dei motivi |
| Padronanza | 040 | riga 68, nota 10 | `quattro parole sono uscite dalla` -> `quattro caratteri sono usciti dalla`; `ed entrate nella` -> `ed entrati nella` | 字 è «carattere»; vedi la tabella dei motivi |
| Padronanza | 046 | riga 154, italiano | `il suo spazio` -> `il Suo spazio` | una sola grafia del pinyin |
| Padronanza | 047 | riga 28, pinyin | `; yàobú shì Shěn` -> `; yàobushì Shěn` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | 047 | riga 66, nota 5 | `要不是沈括记了一笔 yàobú shì Shěn` -> `要不是沈括记了一笔 yàobushì Shěn`; `要不是 yàobú shì»` -> `要不是 yàobushì»` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | 047 | riga 94, pinyin | `: Yàobú shì nǐ` -> `: Yàobushì nǐ` | vedi la tabella dei motivi |
| Padronanza | 049 | riga 71, italiano | `' troppe parole.` -> `' troppi caratteri.`; `anche quelle,` -> `anche quelli,` | 字 è «carattere»; vedi la tabella dei motivi |
| Padronanza | 051 | riga 105, pinyin | `zǒu yěhǎo,` -> `zǒu yě hǎo,`; `zǒu yěhǎo,` -> `zǒu yě hǎo,` | una sola grafia del pinyin |
| Padronanza | 052 | riga 65, nota 1 | `弄 nòng» si legge lòng, non nòng` -> `弄 lòng» non si legge nòng` | vedi la tabella dei motivi |
| Padronanza | 057 | riga 19, pinyin | `méi chī hǎo,` -> `méi chīhǎo,`; `méi shuì hǎo,` -> `méi shuìhǎo,` | una sola grafia del pinyin |
| Padronanza | 060 | riga 68, italiano | `E lei che` -> `E Lei che` | una sola grafia del pinyin |
| Padronanza | 061 | riga 26, italiano | `il suo latte` -> `il Suo latte` | una sola grafia del pinyin |
| Padronanza | 062 | riga 26, italiano | `a lei:` -> `a Lei:` | una sola grafia del pinyin |
| Padronanza | 062 | riga 74, italiano | `Anche lei ha` -> `Anche Lei ha` | una sola grafia del pinyin |
| Padronanza | 062 | riga 92, italiano | `usi lei.` -> `usi Lei.` | una sola grafia del pinyin |
| Padronanza | 066 | riga 26, italiano | `Nel suo nome` -> `Nel Suo nome` | una sola grafia del pinyin |
| Padronanza | 067 | riga 111, pinyin | `dào nǎlǐ dōu` -> `dào nǎli dōu` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | 071 | riga 58, pinyin | `zhùyì jiǎo xià.` -> `zhùyì jiǎoxià.` | una sola grafia del pinyin |
| Padronanza | 072 | riga 91, pinyin | `míngtiān yì zǎo jiù` -> `míngtiān yìzǎo jiù` | una sola grafia del pinyin |
| Padronanza | 074 | riga 34, pinyin | `mén guān hǎo,` -> `mén guānhǎo,` | una sola grafia del pinyin |
| Padronanza | 075 | riga 14, italiano | `arrivando alle ultime parole.` -> `arrivando agli ultimi caratteri.` | 字 è «carattere» |
| Padronanza | 075 | riga 43, nota 6 | `lezione 13).` -> `lezione 19).` | rimando: la lezione citata non aveva quelle parole o quel punto |
| Padronanza | 076 | riga 20, italiano | `quattro parole:` -> `quattro caratteri:` | 字 è «carattere» |
| Padronanza | 076 | riga 56, nota 4 | `e le quattro parole sono` -> `e i quattro caratteri sono` | 字 è «carattere» |
| Padronanza | 078 | riga 76, italiano | `sono scritte soltanto due parole.` -> `sono scritti soltanto due caratteri.` | 字 è «carattere» |
| Padronanza | 080 | riga 99, nota 2 | `…» (` -> `…», con «先是 xiān shì» (`; `29) mette` -> `29), mette` | vedi la tabella dei motivi |
| Padronanza | 084 | riga 23, italiano | `dentro la parola "` -> `dentro il carattere "` | 字 è «carattere» |
| Padronanza | 095 | riga 13, pinyin | `, shuōláishuōqù,` -> `, shuō lái shuō qù,` | una sola grafia del pinyin |
| Padronanza | 095 | riga 47, nota 1 | `只有两种 shuōláishuōqù,` -> `只有两种 shuō lái shuō qù,`; `说来说去 shuōláishuōqù»` -> `说来说去 shuō lái shuō qù»` | una sola grafia del pinyin |
| Padronanza | 095 | riga 85, pinyin | `nǐ chènrè chī` -> `nǐ chèn rè chī` | una sola grafia del pinyin |
| Padronanza | 095 | riga 86, italiano | `: I noodles sono appena cotti: mangiali finché sono caldi,` -> `: La pasta è appena cotta: mangiala finché è calda,`; `si raffreddino.` -> `si raffreddi.` | vedi la tabella dei motivi |
| Padronanza | 096 | riga 109, nota 12 | `'occhio:` -> `'occhio (Perfezionamento, lezione 53):` | rimando: la lezione citata non aveva quelle parole o quel punto |
| Padronanza | 099 | riga 40, pinyin | `“Nǎlǐ nǎlǐ.”` -> `“Nǎli nǎli.”` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | 100 | riga 70, nota 12 | `(根 gēn)` -> `(棵 kē)` | vedi la tabella dei motivi |
| Padronanza | piano | riga 245 | `一早就 yì zǎo jiù` -> `一早就 yìzǎo jiù` | una sola grafia del pinyin |
| Padronanza | piano | riga 249 | `dàsuàn yì zǎo jiù` -> `dàsuàn yìzǎo jiù` | una sola grafia del pinyin |
| Padronanza | piano | riga 820 | `… yàobú shì……` -> `… yàobushì……` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | piano | riga 967 | `méi chī hǎo,` -> `méi chīhǎo,`; `méi shuì hǎo,` -> `méi shuìhǎo,` | una sola grafia del pinyin |
| Padronanza | piano | riga 1157 | `zhùyì jiǎo xià.»` -> `zhùyì jiǎoxià.»` | una sola grafia del pinyin |
| Padronanza | piano | riga 1478 | `说来说去 shuōláishuōqù»,` -> `说来说去 shuō lái shuō qù»,` | una sola grafia del pinyin |
| Padronanza | piano | riga 1480 | `只有两种 shuōláishuōqù,` -> `只有两种 shuō lái shuō qù,` | una sola grafia del pinyin |
| Fondamenti | libro | riga 59 | `scheda «Pronuncia» qui` -> `scheda "Pronuncia" qui` | vedi la tabella dei motivi |
| Fondamenti | libro | riga 88 | `scheda «Pronuncia» spiega` -> `scheda "Pronuncia" spiega` | vedi la tabella dei motivi |
| Fondamenti | libro | riga 586, tabella | `qǐng shí jǐ ge` -> `qǐng shíjǐ ge` | una sola grafia del pinyin |
| Fondamenti | libro | riga 1063, tabella | `dōu dìng hǎo le` -> `dōu dìnghǎo le` | una sola grafia del pinyin |
| Fondamenti | libro | riga 1435 | `哪里 nǎlǐ».` -> `哪里 nǎli».` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | libro | riga 1446, tabella | `\| nǎlǐ \|` -> `\| nǎli \|` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | libro | riga 1477, tabella | `yào zhǎng gāo!` -> `yào zhǎnggāo!` | una sola grafia del pinyin |
| Fondamenti | libro | riga 2169 | `换乘 huàn chéng \|` -> `换乘 huànchéng \|` | una sola grafia del pinyin |
| Fondamenti | libro | riga 2483 | `哪里 nǎlǐ \|` -> `哪里 nǎli \|` | una sola grafia del pinyin (tono neutro / sandhi) |
| Fondamenti | libro | riga 2594 | `清蒸 qīng zhēng \|` -> `清蒸 qīngzhēng \|` | una sola grafia del pinyin |
| Fondamenti | libro | riga 2848 | `下面 xiàmian \|` -> `下面 xiàmiàn \|` | vedi la tabella dei motivi |
| Perfezionamento | libro | riga 437, tabella | `, jiēshang búzài zǒu` -> `, jiē shang bú zài zǒu` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 521, tabella | `倒是 dàoshì \|` -> `倒是 dàoshi \|`; `wūzi dào shì shōushi` -> `wūzi dàoshi shōushi` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | libro | riga 596, tabella | `哪里是 nǎlǐ shì` -> `哪里是 nǎli shì`; `wǒ nǎlǐ shì` -> `wǒ nǎli shì` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | libro | riga 667, tabella | `\| Yàobú shì wǒ` -> `\| Yàobushì wǒ` | vedi la tabella dei motivi |
| Perfezionamento | libro | riga 978, tabella | `yǒu mǎn tóu dà hàn \|` -> `yǒu mǎntóudàhàn \|` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1033, tabella | `\| spaghetti di soia, che suonano come` -> `\| spaghettini di fecola; il nome suona come` | vedi la tabella dei motivi |
| Perfezionamento | libro | riga 1180, tabella | `从头到脚 cóng tóu dào jiǎo \|` -> `从头到脚 cóngtóudàojiǎo \|`; `tā cóng tóu dào jiǎo kànle` -> `tā cóngtóudàojiǎo kànle` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1284, tabella | `满头大汗 mǎn tóu dà hàn \|` -> `满头大汗 mǎntóudàhàn \|` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1496, tabella | `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1497, tabella | `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma`; `睡好了吗 shuì hǎo le` -> `睡好了吗 shuìhǎo le`; `yǒu shuì hǎo ma` -> `yǒu shuìhǎo ma` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1665 | `倒是 dàoshì»:` -> `倒是 dàoshi»:` | una sola grafia del pinyin (tono neutro / sandhi) |
| Perfezionamento | libro | riga 1804 | `从头到脚 cóng tóu dào jiǎo \|` -> `从头到脚 cóngtóudàojiǎo \|` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1882 | `满头大汗 mǎn tóu dà hàn \|` -> `满头大汗 mǎntóudàhàn \|` | una sola grafia del pinyin |
| Perfezionamento | libro | riga 1992 | `Zhè dào shì zhēn` -> `Zhè dàoshi zhēn` | una sola grafia del pinyin (tono neutro / sandhi) |
| Padronanza | libro | riga 708, tabella | `méi chī hǎo,` -> `méi chīhǎo,`; `méi shuì hǎo,` -> `méi shuìhǎo,` | una sola grafia del pinyin |
| Padronanza | libro | riga 1107, tabella | `dàsuàn yì zǎo jiù` -> `dàsuàn yìzǎo jiù` | una sola grafia del pinyin |
| Padronanza | libro | riga 1572 | `说来说去 shuōláishuōqù \|` -> `说来说去 shuō lái shuō qù \|` | una sola grafia del pinyin |

## Left open

1. Floors, settled: the translations keep the Chinese number (二楼 = "secondo piano", 一楼 = "pianterreno"); note 5 of Fondamenti 58 now says so, and that for us 二楼 is the first floor.
2. 面条, settled: "noodles" in the three courses and in the books of Fondamenti and Perfezionamento (44 lines, the coordinator, after the audit). "Spaghetti" stays for the Italian ones (Perfezionamento 60) and once as an explanation (Fondamenti 13).
3. Dictionary against course majority, majority kept: 开饭 kāi fàn (dictionary kāifàn), 也好 yě hǎo (yěhǎo), 说来说去 shuō lái shuō qù (shuōláishuōqù).
4. 药方: 个 in Perfezionamento 40 (a remedy), 张 in 45 (the written slip). Both right, not unified.
5. Enclitic pronouns of Lei are written both ways (chiederLe, dirle). Left.
6. Reuse: no dialogue line of seven characters or more stands in two lessons; in the closing lines of all non-revision lessons no joke is told twice. The middle of the lessons was not read for repeated jokes.
7. Point 1 was checked by script (quotation next to the reference) plus the flagged cases by hand; section headings with lists of lessons in the revisions were only sampled.
8. extra_checks.py, check_zh.py and plan_zh.py are silent; marea --check says "ok, 1 lessons" on every changed lesson. It rejects the books (unknown course key `base`): that is the book format, not a lesson file.
