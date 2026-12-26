#!/usr/bin/env python3
"""Checks the Chinese of lessons and books, and its pinyin, against dictionaries: readings, tones, spelling, characters.
usage: python3 -I work/tools/check_zh.py FILE...             file:line: what is wrong, only what is certain
       python3 -I work/tools/check_zh.py --unknown FILE...   what is doubtful: a person reads these
       python3 -I work/tools/check_zh.py --hsk [LEVEL] FILE... the words of each HSK level, and those above LEVEL (or in no level)
       python3 -I work/tools/check_zh.py --say 长 银行        a word's readings, measure words, level, meaning
       python3 -I work/tools/check_zh.py --build DOWNLOADS | --test
What it reads: every Chinese sentence (dialogue, exercises, tasks, title, numeral) with the pinyin of its pron: line, and in
the notes, tables and books every run of Chinese, with the pinyin that follows it: «你好 nǐ hǎo», «你好» nǐ hǎo, 你好 (nǐ hǎo),
| 你好 | nǐ hǎo |. A quotation after "non" or "mai" is a wrong form shown as wrong.
Certain: a syllable that is no reading of its character, or not the reading of the word (银行 yínxíng); more or fewer syllables than
characters; a tone mark on the wrong vowel, a missing apostrophe (Xiān for Xī'ān); a word of the HSK list written in pieces (péng
you); no capital at the start or in a name; traditional characters; half-width punctuation in Chinese, full-width in pinyin; 不 and 一
without the tone they are said with (bú shì, yí ge, yì tiān; dì yī); in a note, a measure word that no dictionary gives the noun («一张书»).
It does not see a wrong character that is a word (在 for 再, 他 for 她, 的 for 得), a wrong sentence, a tone the context
changes, or which of two right readings the sentence wants, but for the few patterns in reading(): --unknown lists the others,
and the sentence shapes that are nearly always an Italian's Chinese (SHAPES: 他是很高, 二个, 也我, 去北京明天, 请把门关).
The data stay out of the repository, in ~/.local/share/marea-chinese (chinese.sqlite, built from DOWNLOADS, a folder with):
  cedict.txt.gz     CC-CEDICT, CC BY-SA 4.0   https://www.mdbg.net/chinese/export/cedict/cedict_1_0_ts_utf-8_mdbg.txt.gz
  Chinese.jsonl.gz  Wiktionary, CC BY-SA      https://kaikki.org/dictionary/Chinese/kaikki.org-dictionary-Chinese.jsonl.gz
  hsk30.csv         the 2021 HSK list, MIT    https://raw.githubusercontent.com/ivankra/hsk30/master/hsk30.csv
  Unihan.zip        Unicode licence           https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip
  dict.txt          jieba's word counts, MIT  https://raw.githubusercontent.com/fxsjy/jieba/master/jieba/dict.txt
Names of the course's people go in NAMES; a right reading that the dictionaries lack goes in OK, with the reason."""
import csv, gzip, heapq, io, json, math, re, sqlite3, sys, unicodedata, zipfile
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path

DATA = Path.home() / ".local/share/marea-chinese/chinese.sqlite"
# The pinyin writes 不 and 一 with the tone they are said with (bú shì, yí ge, yì tiān), as the reference book does: pinyin_zh.py
# writes by it and this file checks by it. False: the dictionary's bù and yī. Two third tones are never rewritten (nǐ hǎo).
TONE_CHANGES = True
NAMES = {"王大明": "Wáng Dàmíng", "豆豆": "Dòudou", "乐乐": "Lèle",  # the course's people: "王丽": "Wáng Lì", "马可": "Mǎkě"
         # Perfectionnement: figures, places, a painting
         "塞翁": "Sàiwēng", "曹操": "Cáo Cāo", "曹冲": "Cáo Chōng", "利玛窦": "Lì Mǎdòu", "徐光启": "Xú Guāngqǐ", "屠呦呦": "Tú Yōuyōu", "叶公": "Yè Gōng",
         "马泰奥": "Mǎtài'ào", "里奇": "Lǐqí", "徐霞客": "Xú Xiákè", "苏东坡": "Sū Dōngpō", "张择端": "Zhāng Zéduān", "贾岛": "Jiǎ Dǎo", "秦始皇": "Qín Shǐhuáng", "范统": "Fàn Tǒng", "子涵": "Zǐhán",
         "拙政园": "Zhuōzhèng Yuán", "李子坝": "Lǐzǐbà", "莫高窟": "Mògāokū", "保罗": "Bǎoluó", "萨尔皮": "Sà'ěrpí", "马切拉塔": "Mǎqièlātǎ", "清明上河图": "Qīngmíng Shànghé Tú",
         # Mastery
         "小骆": "Xiǎo Luò", "小宇": "Xiǎo Yǔ", "老戴": "Lǎo Dài", "汪姐": "Wāng jiě", "何亮": "Hé Liàng", "丁丁": "Dīngdīng", "小冬": "Xiǎo Dōng", "小乔": "Xiǎo Qiáo",
         "小虎": "Xiǎohǔ", "田小虎": "Tián Xiǎohǔ", "朵朵": "Duǒduo", "老郝": "Lǎo Hǎo", "吕不韦": "Lǚ Bùwéi", "费先生": "Fèi xiānsheng", "韩先生": "Hán xiānsheng", "柳女士": "Liǔ nǚshì",
         "冯老师": "Féng lǎoshī", "尹志平": "Yǐn Zhìpíng", "老尹": "Lǎo Yǐn", "沈括": "Shěn Kuò", "毕昇": "Bì Shēng", "蒲奶奶": "Pú nǎinai", "翁教授": "Wēng jiàoshòu", "梦溪园": "Mèngxī yuán",
         "叶先生": "Yè xiānsheng", "赵元任": "Zhào Yuánrèn", "林老师": "Lín lǎoshī", "张老师": "Zhāng lǎoshī", "罗素": "Luósù", "阿丽思": "Ālìsī", "小兰": "Xiǎo Lán", "牛奶奶": "Niú nǎinai",
         "刘奶奶": "Liú nǎinai", "蓝爷爷": "Lán yéye", "老孟": "Lǎo Mèng", "孟师傅": "Mèng shīfu", "张打油": "Zhāng Dǎyóu", "王老板": "Wáng lǎobǎn", "阿里": "Ālǐ", "小丁": "Xiǎo Dīng",
         "曹总": "Cáo zǒng", "曹操": "Cáo Cāo", "诸葛亮": "Zhūgě Liàng", "小崔": "Xiǎo Cuī", "包小川": "Bāo Xiǎochuān", "小杰": "Xiǎo Jié", "老周": "Lǎo Zhōu", "老赵": "Lǎo Zhào",
         "小吕": "Xiǎo Lǚ", "许老师": "Xǔ lǎoshī", "老高": "Lǎo Gāo", "豆豆": "Dòudou", "胡奶奶": "Hú nǎinai", "柳宗元": "Liǔ Zōngyuán", "小鲁": "Xiǎo Lǔ", "常远": "Cháng Yuǎn",
         "归有光": "Guī Yǒuguāng", "刘禹锡": "Liú Yǔxī", "顾老师": "Gù lǎoshī", "魏大爷": "Wèi dàye", "韩非子": "Hán Fēizǐ", "孔子": "Kǒngzǐ", "扬州": "Yángzhōu", "长安": "Cháng'ān",
         "西安": "Xī'ān", "明朝": "Míngcháo", "郑国": "Zhèngguó", "罗老师": "Luó lǎoshī", "石磊": "Shí Lěi", "玉珍姐": "Yùzhēn jiě", "小琴": "Xiǎo Qín", "老唐": "Lǎo Táng",
         "小夏": "Xiǎo Xià", "大黄": "Dàhuáng", "花花": "Huāhua", "郑叔叔": "Zhèng shūshu", "米兰": "Mǐlán", "福建": "Fújiàn", "荷兰": "Hélán", "荷兰人": "Hélánrén",
         "波斯人": "Bōsīrén", "俄国": "Éguó", "俄国人": "Éguórén", "土耳其人": "Tǔ'ěrqírén", "葡萄牙人": "Pútáoyárén", "摩洛哥": "Móluògē", "蒙特贝洛": "Méngtèbèiluò", "百味来": "Bǎiwèilái",
         "法拉利": "Fǎlālì", "满得宝": "Mǎndébǎo", "美山": "Měishān", "雨果": "Yǔguǒ", "乌狗": "Wūgǒu", "乌先生": "Wū xiānsheng"}
# How the course writes a word when the dictionaries differ or lack it
OK = {"这个": "zhège", "那个": "nàge", "哪个": "nǎge", "一个": "yī ge", "两个": "liǎng ge", "几个": "jǐ ge", "每个": "měi ge", "第一": "dì yī", "吃饭": "chī fàn",
      "不是": "bù shì", "不客气": "bù kèqi", "一下": "yīxià", "每周": "měi zhōu", "故宫": "Gùgōng", "亲爱的": "qīn'ài de", "马马虎虎": "mǎmahūhū",
      # apart, each word with its own sense: a learner sees zài nǐ jiā, zài jiā
      "在家": "zài jiā", "不要": "bù yào", "就是": "jiù shì", "太好了": "tài hǎo le", "几点": "jǐ diǎn", "十分钟": "shí fēnzhōng", "上个星期": "shàng ge xīngqī",
      "下个星期": "xià ge xīngqī", "别看": "bié kàn", "戴帽子": "dài màozi", "最大": "zuì dà", "那天": "nà tiān", "一百万": "yībǎi wàn",
      "你真行": "nǐ zhēn xíng", "不会吧": "bù huì ba", "哪里哪里": "nǎli nǎli", "一下班": "yī xià bān", "一下楼": "yī xià lóu", "他家": "tā jiā", "她家": "tā jiā",
      "才能": "cái néng", "不可": "bùkě", "可不是": "kě bù shì", "这次": "zhè cì", "十年": "shí nián", "更好": "gèng hǎo", "中国菜": "Zhōngguó cài", "北方人": "běifāngrén",
      "知道": "zhīdào", "不知道": "bù zhīdào", "穿着": "chuānzhe",
      # the reading a text nearly always wants (明朝 the dynasty), and words the dictionaries lack or write otherwise
      "明朝": "Míngcháo", "实在": "shízài", "切成": "qiēchéng", "编辑": "biānjí", "干干净净": "gāngānjìngjìng", "动不动": "dòngbudòng", "塞翁失马": "sàiwēng-shīmǎ",
      "手忙脚乱": "shǒumáng-jiǎoluàn", "在家里": "zài jiā li", "城东": "chéngdōng", "丢三落四": "diūsān-làsì", "叶公好龙": "Yè Gōng hào lóng", "一五一十": "yīwǔ-yīshí", "半斤八两": "bànjīn-bāliǎng",
      "乱七八糟": "luànqībāzāo", "窝心": "wōxīn", "学习班": "xuéxíbān",
      # the word in the dictionary is another one: 把手 the handle, 口气 the tone of voice, 松下 the firm
      "把手": "bǎ shǒu", "叹了口气": "tànle kǒu qì", "松下": "sōng xià", "谈谈": "tántan", "说不出来": "shuōbuchūlai", "说不出": "shuōbuchū", "说不出话来": "shuōbuchū huà lái",
      "算了": "suàn le", "一眼": "yī yǎn", "多了一": "duōle yī", "准备好": "zhǔnbèi hǎo", "放手": "fàngshǒu", "一天天": "yī tiāntiān",
      # measure words that paint stay apart like every measure word: yí zhèn dàyǔ, yì liǎn huáiyí
      # Mastery
      "干饭": "gànfàn", "转发": "zhuǎnfā", "涨停": "zhǎngtíng", "摇摇头": "yáoyao tóu", "起不来": "qǐbulái", "儿臣": "érchén", "倒垃圾": "dào lājī", "家人们": "jiārénmen",
      "背着手": "bèizhe shǒu", "母后": "mǔhòu", "乃是": "nǎishì", "不当": "bùdàng", "人话": "rénhuà", "信谣": "xìnyáo", "回府": "huífǔ", "共进": "gòngjìn",
      "做东": "zuòdōng", "落地": "luòdì", "坠地": "zhuìdì", "收摊": "shōutān", "抄底": "chāodǐ", "追高": "zhuīgāo", "套牢": "tàoláo", "上夜班": "shàng yèbān",
      "点点头": "diǎndian tóu", "松了一口气": "sōngle yī kǒu qì", "差得远": "chà de yuǎn", "挨骂": "áimà", "聚餐": "jùcān", "重做": "chóng zuò", "手心": "shǒuxīn", "周末愉快": "zhōumò yúkuài",
      "要说的": "yào shuō de", "有创造力": "yǒu chuàngzàolì", "有主见": "yǒu zhǔjiàn", "好了好了": "hǎo le hǎo le", "好好好": "hǎo hǎo hǎo", "买买买": "mǎi mǎi mǎi", "着凉": "zháoliáng", "受得了": "shòudeliǎo",
      "赶时间": "gǎn shíjiān", "穿上": "chuānshàng", "堵上": "dǔshàng", "不等于": "bù děngyú", "绕远": "ràoyuǎn", "长江路": "Chángjiāng Lù", "黄河路": "Huánghé Lù", "诉诸": "sùzhū",
      "诉诸权威": "sùzhū quánwēi", "神清气爽": "shénqīng-qìshuǎng", "心平气和": "xīnpíng-qìhé", "如初": "rúchū", "长不成": "zhǎngbuchéng", "流不成": "liúbuchéng", "管不好": "guǎnbuhǎo", "负责任": "fù zérèn",
      "上年纪": "shàng niánjì", "售完即止": "shòuwán jí zhǐ", "温馨提示": "wēnxīn tíshì", "从重处罚": "cóngzhòng chǔfá", "点亮": "diǎnliàng", "凉了半截": "liángle bànjié", "往心里去": "wǎng xīnli qù", "教书": "jiāoshū",
      "发福": "fāfú", "戴上": "dàishàng", "当上": "dāngshàng", "挂上": "guàshàng", "飞走": "fēizǒu", "打死": "dǎsǐ", "叹了一口气": "tànle yī kǒu qì", "出了一口气": "chūle yī kǒu qì",
      "出了一口气": "chūle yī kǒu qì", "要不": "yàobù", "来年": "láinián", "哈哈大笑": "hāhā dàxiào", "心里有鬼": "xīnli yǒu guǐ", "经验丰富": "jīngyàn fēngfù", "转过身": "zhuǎnguò shēn", "端上桌": "duānshàng zhuō",
      "此人": "cǐ rén", "一字不差": "yī zì bù chà", "山脚": "shānjiǎo", "琴盖": "qíngài", "下铺": "xiàpù", "站起身": "zhànqǐ shēn", "拿起笔": "náqǐ bǐ", "头一回": "tóu yī huí", "自古": "zìgǔ",
      "充上电": "chōngshàng diàn", "一身轻松": "yī shēn qīngsōng", "实话实说": "shíhuà shí shuō", "早睡早起": "zǎo shuì zǎo qǐ", "谈不拢": "tánbulǒng", "叹了口气": "tànle kǒu qì", "一群人": "yī qún rén", "手指头": "shǒuzhǐtou",
      "有话要说": "yǒu huà yào shuō", "画饼": "huàbǐng", "对齐": "duìqí", "躺平": "tǎngpíng", "内卷": "nèijuǎn", "中奖": "zhòngjiǎng", "中大奖": "zhòng dàjiǎng", "首饰店": "shǒushì diàn",
      "白头到老": "báitóu dào lǎo", "咚咚咚": "dōng dōng dōng", "老伴": "lǎobàn", "赌气": "dǔqì", "热热闹闹": "rèrènàonào", "甩锅": "shuǎiguō", "一行小字": "yī háng xiǎo zì", "一式三份": "yī shì sān fèn",
      "一式两份": "yī shì liǎng fèn", "全年无休": "quánnián wúxiū", "服务质量": "fúwù zhìliàng", "所称": "suǒchēng", "面部表情": "miànbù biǎoqíng", "下列": "xiàliè", "写明": "xiěmíng", "逗笑": "dòuxiào",
      "任何人": "rènhé rén", "暖气管": "nuǎnqìguǎn", "有权": "yǒuquán", "打鼓": "dǎgǔ", "登台": "dēngtái", "未尽": "wèijìn", "列席": "lièxí", "抓紧时间": "zhuājǐn shíjiān",
      "审理": "shěnlǐ", "诉称": "sùchēng", "辩称": "biànchēng", "洗车": "xǐchē", "洗车店": "xǐchē diàn", "洗车费": "xǐchē fèi", "精神损失费": "jīngshén sǔnshīfèi", "并排": "bìngpái",
      "电话局": "diànhuàjú", "避雨": "bìyǔ", "接走": "jiēzǒu", "种上": "zhòngshàng", "妥否": "tuǒfǒu", "来文": "láiwén", "出席率": "chūxílǜ", "听得出": "tīngdechū",
      "装作": "zhuāngzuò", "练好": "liànhǎo", "第三次": "dì sān cì", "配角": "pèijué", "原班人马": "yuánbān rénmǎ", "正因为如此": "zhèng yīnwèi rúcǐ", "无助于": "wúzhù yú", "不足之处": "bùzú zhī chù",
      "物理量": "wùlǐliàng", "关键词": "guānjiàncí", "论文": "lùnwén", "校报": "xiàobào", "炒熟": "chǎoshú", "打发时间": "dǎfā shíjiān", "酒坛子": "jiǔtánzi", "梦溪笔谈": "mèngxī bǐtán",
      "退场": "tuìchǎng", "散场": "sànchǎng", "发白": "fābái", "精密": "jīngmì", "在座": "zàizuò", "左上方": "zuǒshàngfāng", "冒泡": "màopào", "白线": "bái xiàn",
      "过不完": "guòbuwán", "猜得到": "cāidedào", "离不开": "líbukāi", "人民路口": "Rénmín Lù kǒu", "和平街": "Hépíng Jiē", "出界": "chūjiè", "安好心": "ān hǎoxīn", "比不上": "bǐbushàng",
      "施氏食狮史": "shī shì shí shī shǐ", "埋汰": "máitai", "唠嗑": "làokē", "得劲": "déjìn", "靓仔": "liàngzǎi", "靓女": "liàngnǚ", "弄堂": "lòngtáng", "鲔鱼": "wěiyú",
      "择菜": "zháicài", "老灵": "lǎo líng", "侬": "nóng", "阿拉": "ālā", "老克勒": "lǎokèlè", "啥子": "sházi", "莫得": "mòdé", "莫得事": "mòdé shì",
      "一丝不乱": "yī sī bù luàn", "照见": "zhàojiàn", "笔直": "bǐzhí", "壶嘴": "húzuǐ", "壶盖": "húgài", "竹椅子": "zhú yǐzi", "埋单": "máidān", "搞定": "gǎodìng",
      "保定话": "Bǎodìng huà", "常熟话": "Chángshú huà", "湖南话": "Húnán huà", "又惊又喜": "yòu jīng yòu xǐ", "做得了": "zuòdeliǎo", "好使": "hǎoshǐ", "那啥": "nà shá", "曲儿": "qǔr",
      "想不出": "xiǎngbuchū", "译好": "yìhǎo", "家里人": "jiā li rén", "反过来": "fǎn guòlai", "逗哏": "dòugén", "捧哏": "pěnggén", "一面之缘": "yī miàn zhī yuán", "面不改色": "miànbùgǎisè",
      "面面俱到": "miànmiàn-jùdào", "衣见钟情": "yī jiàn zhōngqíng", "衣衣不舍": "yīyī-bùshě", "老王": "Lǎo Wáng", "诗人们": "shīrénmen", "冷冰冰": "lěngbīngbīng", "发笑": "fāxiào", "咬掉": "yǎodiào",
      "忘不了": "wàngbuliǎo", "直不起": "zhíbuqǐ", "高高的": "gāogāo de", "心字头上": "xīn zì tóu shang", "差强人意": "chāqiáng-rényì", "了如指掌": "liǎorúzhǐzhǎng", "来来往往": "láiláiwǎngwǎng", "端端正正": "duānduānzhèngzhèng",
      "拿不定": "nábudìng", "首当其冲": "shǒudāngqíchōng", "一网打尽": "yìwǎng-dǎjìn", "浪子回头": "làngzǐ huítóu", "终点站": "zhōngdiǎnzhàn", "准点": "zhǔndiǎn", "报销单": "bàoxiāodān", "烦人": "fánrén",
      "删改": "shāngǎi", "坐过站": "zuòguò zhàn", "罄竹难书": "qìngzhú-nánshū", "转晴": "zhuǎn qíng", "凤尾": "fèngwěi", "种地": "zhòng dì", "每人": "měi rén", "外套": "wàitào",
      "够着了": "gòuzháo le", "对门": "duìmén", "清高": "qīnggāo", "守夜": "shǒuyè", "合上": "héshàng", "盖上": "gàishàng", "门把手": "ménbǎshou", "好在": "hǎozài",
      "明明白白": "míngmíngbáibái", "黄灿灿": "huángcàncàn", "脚步声": "jiǎobùshēng", "到齐": "dàoqí", "菜价": "càijià", "站直": "zhànzhí", "劝架": "quànjià", "年年": "niánnián",
      "人人": "rénrén", "一步两级": "yí bù liǎng jí", "香满天": "xiāng mǎn tiān", "陋室": "lòushì", "斗室": "dǒushì", "项脊轩": "Xiàngjǐxuān", "重来": "chónglái", "合脚": "héjiǎo",
      "狗形": "gǒuxíng", "立起了": "lìqǐle", "卖起了": "màiqǐle", "有空": "yǒukòng", "种下": "zhòngxià", "座位上": "zuòwèi shang", "尺码表": "chǐmǎbiǎo", "何不": "hébù",
      "弯下腰": "wānxià yāo", "哎": "āi", "沉痛": "chéntòng", "城西": "chéngxī", "煤气罐": "méiqìguàn", "照价赔偿": "zhàojià péicháng", "过去时": "guòqùshí", "改用": "gǎiyòng",
      "难吃": "nánchī", "跑调": "pǎodiào", "翻成": "fānchéng", "端走": "duānzǒu", "踢碎": "tīsuì", "结业": "jiéyè", "持证人": "chízhèngrén", "放慢速度": "fàngmàn sùdù",
      "地铁口": "dìtiěkǒu", "二话没说": "èrhuà méi shuō", "才高八斗": "cáigāobādǒu", "斗转星移": "dǒuzhuǎnxīngyí", "打碎": "dǎsuì", "碰碎": "pèngsuì", "出嫁": "chūjià", "翻出": "fānchū",
      "柴堆": "cháiduī", "摸黑": "mōhēi", "挂断": "guàduàn", "压低": "yādī", "满地": "mǎndì", "心急": "xīnjí", "乘凉": "chéngliáng", "特此": "tècǐ",
      "一阵": "yī zhèn", "一身": "yī shēn", "一肚子": "yī dùzi", "一番": "yī fān", "一脸": "yī liǎn"}
IN_ONE_WORD = {("虎", "hu", 1)}  # a reading that only a word above has; elsewhere the check of the words sees it (lǎohū)

# ---------------------------------------------------------------- syllables
FINALS = {"b p": "a o ai ei ao an en ang eng i ie iao ian in ing u", "p m": "ou", "m": "a o e ai ei ao an en ang eng i ie iao iu ian in ing u",
          "f": "a o ei ou an en ang eng u", "d t n l": "a e ai ei ao ou an ang eng ong i ie iao ian ing u uo uan", "d t": "ui un",
          "d l": "ia iu", "d n": "en", "n l": "iang in ü üe", "n": "iu un", "l": "o un", "j q x": "i ia ie iao iu ian in iang ing iong u ue uan un",
          "g k h zh ch sh z c s": "a e ai ao ou an en ang eng u uo ui uan un", "g k h zh ch z c s": "ong", "g k h zh sh z c": "ei",
          "g k h zh ch sh": "ua uai uang", "zh ch sh r z c s": "i", "r": "e ao ou an en ang eng ong u ua uo ui uan un",
          "y": "a o e ao ou an ang ong i in ing u ue uan un", "w": "a o ai ei an en ang eng u", "": "a o e ai ei ao ou an en ang eng er"}
SYLLABLES = {i + f for initials, finals in FINALS.items() for i in initials.split(" ") for f in finals.split()}
MARKS = {"\u0304": 1, "\u0301": 2, "\u030c": 3, "\u0300": 4}
HAN = "\u3400-\u9fff"
IS_HAN = re.compile(f"[{HAN}〇]")
LETTER = "A-Za-züāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜĀÁǍÀĒÉĚÈŌÓǑÒ"
UNIT = re.compile(rf"[{HAN}〇]|[{LETTER}]+|\d+")


def plain(s):
    """("nü", 3) for "nǚ": the letters in small, and the tone of its mark (0 without one)."""
    out, tone = "", 0
    for c in unicodedata.normalize("NFD", s.lower().replace("v", "ü")):
        if c in MARKS:
            tone = MARKS[c]
        elif c == "\u0308" and out:
            out = out[:-1] + "ü"
        elif c != "\u0308":
            out += c
    return out, tone


def mark(letters, tone):
    """nǚ for nü 3; the mark goes on a, e, the o of ou, else on the last vowel."""
    if tone in (0, 5) or letters == "r":
        return letters
    k = next((letters.index(v) for v in ("a", "e", "ou") if v in letters), None)
    if k is None:
        k = max(i for i, c in enumerate(letters) if c in "iouü")
    sign = next(m for m, t in MARKS.items() if t == tone)
    return unicodedata.normalize("NFC", letters[:k + 1] + sign + letters[k + 1:])


def number(n):
    """两百五十 for 250."""
    if n < 10:
        return "零一二三四五六七八九"[n]
    for size, name in ((10**8, "亿"), (10**4, "万"), (1000, "千"), (100, "百"), (10, "十")):
        if n >= size:
            head, rest = divmod(n, size)
            first = "" if size == 10 and head == 1 else "两" if head == 2 and size > 100 else number(head)
            return first + name + ("" if not rest else ("零" if rest < size // 10 else "") + number(rest))


def units(text):
    """The characters, Latin words and numbers of a Chinese text."""
    return UNIT.findall(text)


# ---------------------------------------------------------------- characters and syllables side by side
class Letters:
    """A line of pinyin as letters without their breaks: which letter starts a word, follows a hyphen or an apostrophe."""
    def __init__(self, pron):
        self.plain, self.raw, self.cut, self.junk = "", [], [], []
        gap = " "
        for c in unicodedata.normalize("NFC", pron):
            letters = plain(c)[0]
            if re.fullmatch("[a-zü0-9]", letters):
                self.plain += letters
                self.raw.append(c)
                self.cut.append(gap)
                gap = ""
            elif c in "'’":
                gap = gap or "'"
            elif c == "-":
                gap = "-" if gap in ("", "'") else gap
            else:
                gap = " "
                if c not in " ,.?!:;…—–·\"“”‘()«»《》/%\n":
                    self.junk.append(c)
        self.cut.append(" ")

    def syllable(self, j, k):
        return "".join(self.raw[j:k])


def align(d, chars, line):
    """For each unit of the text its (from, to) in the pinyin, or None; the pieces of pinyin left over; how bad the fit is."""
    n, m, s = len(chars), len(line.plain), line.plain
    heap, seen = [(0, 0, 0, None)], {}
    while heap:
        cost, i, j, back = heapq.heappop(heap)
        if (i, j) in seen:
            continue
        seen[i, j] = back
        if (i, j) == (n, m):
            break

        def go(cost2, i2, j2):
            if (i2, j2) not in seen:
                heapq.heappush(heap, (cost + cost2, i2, j2, (i, j)))
        whole = [k for k in range(j + 1, min(m, j + 6) + 1) if s[j:k] in SYLLABLES and not any(line.cut[j + 1:k])
                 and sum(plain(c)[1] > 0 for c in line.raw[j:k]) < 2]
        if i < n and IS_HAN.match(chars[i]):
            known = d.char(chars[i])
            for k in whole:
                tone = plain(line.syllable(j, k))[1] or 5
                fit = 0 if (s[j:k], tone) in known else .1 if any(s[j:k] == x for x, _ in known) else 2
                go(fit + .5 * (s[j] in "aeo" and not line.cut[j]), i + 1, k)
            if chars[i] == "儿" and s[j:j + 1] == "r" and j and not line.cut[j]:
                go(0, i + 1, j + 1)
        elif i < n and s.startswith(plain(chars[i])[0], j):
            go(0, i + 1, j + len(chars[i]))
        if i < n:
            go(3, i + 1, j)
        for k in whole or ([j + 1] if j < m else []):
            go(3.1, i, k)
    spans, extra, at = [None] * n, [], (n, m)
    while seen[at]:
        i, j = seen[at]
        if at[0] == i:
            extra.append(line.syllable(j, at[1]))
        elif at[1] > j:
            spans[i] = (j, at[1])
        at = i, j
    return spans, extra[::-1], cost


def syllables(word):
    """How many syllables a word of pinyin has, 0 when it is none: a new one starts with a, e, o only after an apostrophe."""
    line, best = Letters(word), {0: 0}
    for j in range(len(line.plain)):
        for k in range(j + 1, j + 7) if j in best and not (j and line.plain[j] in "aeo" and not line.cut[j]) else ():
            if line.plain[j:k] in SYLLABLES and not any(line.cut[j + 1:k]) or j and line.plain[j:k] == "r":
                best[k] = min(best.get(k, 99), best[j] + 1)
    return best.get(len(line.plain), 0)


def spelled(d, text, pron):
    """The pinyin's letters, the text's units with its numbers spelled the way the pinyin has them (3点: sān diǎn), their places in it,
    what is left over, and how bad the fit is."""
    line, best = Letters(pron), None
    ways = [[u] if not u.isdigit() else ["两"] * (u == "2") + [u, number(int(u)) if len(u) < 10 else u, "".join(number(int(c)) for c in u)]
            for u in units(text)]
    for way in product(*ways) if math.prod(map(len, ways)) < 100 else [[w[-1] for w in ways]]:
        chars = [c for w in way for c in units(w)]
        spans, extra, bad = align(d, chars, line)
        if best is None or bad < best[0]:
            best = bad, chars, spans, extra
    return line, *best[1:], best[0]


# ---------------------------------------------------------------- the dictionary
# A reading is written "xue2+sheng1~": syllables with their tones; + joined, | joined but a separable verb, space or - apart,
# ? the source does not say; ~ a syllable that may lose its tone; a capital for a name; r5 the 儿 of erhua.
# words: c, w, h  the readings by CC-CEDICT, Wiktionary, the HSK list   l  the HSK level, H  each reading's   m  measure words   n  how frequent
#        (m by CC-CEDICT, M by Wiktionary)   p  kinds: noun, verb, to (a meaning is a verb's)...   g  meaning   o  the reading in OK or NAMES
#        y  the tones its 不 and 一 are said with, by the HSK list, else by Wiktionary           chars: t  the standard's readings   s  its simplified form


TAGS = {"v": "verb", "a": "adj", "d": "adv", "n": "noun", "r": "pron", "m": "num", "q": "classifier"}  # jieba's


def code(word, pron, d, said=False):
    """A source's pinyin (běi jīng) in the form above, None when it does not fit the word; said: the tones of its 不 and 一."""
    pron = pron.replace("\u200b", "")
    light, split = ({len(re.sub(r"[^a-zü]", "", plain(pron[:m.start()])[0])) for m in re.finditer(sign, pron)} for sign in "·∥")
    line = Letters(re.sub("[·∥]", "", pron))
    chars = units(word)
    if not all(map(IS_HAN.match, chars)) or len(chars) != len(word):
        return None
    spans, extra, _ = align(d, chars, line)
    if extra or None in spans:
        return None
    if said:
        return [plain(line.syllable(*span))[1] or 5 for c, span in zip(chars, spans) if c in "不一"]
    out = ""
    for c, (j, k) in zip(chars, spans):
        s = line.syllable(j, k)
        letters, tone = plain(s)
        if tone and c in "不一":  # the HSK list writes their changed tones: bú, yí, yì
            tone = 4 if c == "不" else 1
        gap = "" if not out else "|" if j in split else {"": "+", "'": "+"}.get(line.cut[j], line.cut[j])
        out += gap + (letters.capitalize() if s[0].isupper() else letters) + str(tone or 5) + "~" * (j in light and tone > 0)
    return out


def decode(reading):
    """[("xue", 2, "", False), ("sheng", 1, "+", True)]: letters, tone, what comes before, whether it may be neutral."""
    return [(s, int(t), gap, bool(light)) for gap, s, t, light in re.findall(r"([+| ?-]?)([A-Za-zü]+)(\d)(~?)", reading)]


def build(folder):
    folder, words, chars = Path(folder), {}, {}
    find = lambda name: next(folder.rglob(name))

    def add(w, key, value):
        old = words.setdefault(w, {}).setdefault(key, [])
        if value and value not in old:
            old.append(value)
    unihan = zipfile.ZipFile(find("Unihan.zip"))
    simple = {}
    for f in ("Unihan_Readings.txt", "Unihan_OtherMappings.txt", "Unihan_Variants.txt"):
        for row in unihan.read(f).decode().split("\n"):
            if row[:1] != "U":
                continue
            c, key, value = row.split("\t")
            c = chr(int(c[2:], 16))
            if key == "kTGHZ2013":
                chars.setdefault(c, {})["t"] = [x for y in value.split() for x in y.split(":")[1].split(",")]
            elif key == "kHanyuPinlu":
                chars.setdefault(c, {})["f"] = [[a, int(n)] for a, n in re.findall(r"(\S+)\((\d+)\)", value)]
            elif key == "kTGH":
                chars.setdefault(c, {})["std"] = 1
            elif key == "kSimplifiedVariant":
                simple[c] = [chr(int(x[2:], 16)) for x in value.split()]
    for c, to in simple.items():
        if "std" not in chars.get(c, {}):
            chars.setdefault(c, {})["s"] = [x for x in to if "std" in chars.get(x, {})]
    spell = lambda s: re.sub("u:", "ü", s)
    pairs = {}
    with gzip.open(find("cedict.txt.gz"), "rt", encoding="utf-8") as lines:
        for line in lines:
            m = re.match(r"(\S+) (\S+) \[([^\]]+)\] /(.*)/", line)
            if not m or not re.fullmatch(f"[{HAN}〇]+", m[2]):
                continue
            trad, w, pin, gloss = m.groups()
            pairs.setdefault(trad, w)
            pin = spell(pin)
            if len(pin.split()) != len(w) or not re.fullmatch(r"(?:[A-Za-zü]+\d ?)+", pin):
                continue
            old = re.match(r"(?:old |archaic |erroneous |unofficial |Japanese )", gloss)
            if not old:
                add(w, "c", "?".join(pin.split()))
                for also in re.findall(r"(?<!Taiwan )(?:also pr\.|also pronounced) \[([^\]]+)\]", gloss):
                    also = re.findall(r"[A-Za-zü]+\d", spell(also))
                    if len(also) == len(w):
                        add(w, "c", "?".join(also))
                if len(w) == 1 and "surname" in gloss:
                    add(w, "p", "surname")
                for cl in re.findall(r"CL:([^/)]+)", gloss):
                    for one in cl.split(","):
                        add(w, "m", re.sub(r"\[.*", "", one).split("|")[-1])
                if len(w) == 1 and re.search(r"classifier", gloss):
                    add(w, "p", "classifier")
                if len(w) == 1 and re.match(r"(?:\([^)]*\) )?to ", gloss):
                    add(w, "p", "to")
                if len(words[w].get("g", [])) < 4:
                    add(w, "g", gloss.split("/CL:")[0][:90])
            for c, p in zip(w, pin.split()) if len(w) == 1 and not old else ():
                chars.setdefault(c, {}).setdefault("c", []).append(p.lower())
    d = Dictionary({}, {c: v for c, v in chars.items()})
    one = {t: s for t, s in pairs.items() if len(t) == 1}
    simplify = lambda w: pairs.get(w) or "".join((chars.get(c, {}).get("s") or [one.get(c, c)])[0] if "std" not in chars.get(c, {}) else c for c in w)
    for row in csv.DictReader(io.open(find("hsk30.csv"), encoding="utf-8")):
        level = int(row["Level"][0])
        for w, pin in zip(row["Simplified"].split("|"), row["WebPinyin"].split("|")):
            forms = [(re.sub("（.*?）", "", w), re.sub(r"\s*\(.*?\)", "", pin))]
            if "（" in w and row["Variants"]:
                forms = [(v["Simplified"], v["Pinyin"]) for v in json.loads(row["Variants"])]
            for w2, pin2 in forms:
                w2 = w2.strip("…0123456789")
                for p in pin2.strip("… ").split("/"):
                    r = code(w2, p, d)
                    if r:
                        if r not in words.get(w2, {}).get("h", []):
                            words.setdefault(w2, {}).setdefault("H", []).append(level)
                        add(w2, "h", r)
                        if len(forms) == 1 and "（" not in w:  # the variants are not written with the changed tones
                            words[w2].setdefault("y", code(w2, p, d, True))
                        words[w2]["l"] = min(level, words[w2].get("l", 9))
                    else:
                        print("HSK entry left out:", w, pin, file=sys.stderr)
    with gzip.open(find("Chinese.jsonl.gz"), "rb") as lines:
        for line in lines:
            if b'"no-gloss"' in line or b"zh_pron" not in line:
                continue
            e = json.loads(line)
            if not re.fullmatch(f"[{HAN}〇]+", e["word"]) or e["pos"] in ("soft-redirect", "symbol", "punct", "romanization"):
                continue
            w = next((f["form"] for f in e.get("forms", []) if f.get("tags") == ["Simplified-Chinese"]), None) or simplify(e["word"])
            if len(w) != len(e["word"]):
                continue
            here = e["pos"] == "character"  # a single character: its measure words only, the other sources have its readings
            old = here or all(set(s.get("tags", [])) & {"archaic", "obsolete", "historical", "Classical", "Cantonese", "Min", "Hakka", "Wu"} for s in e["senses"])
            for s in e.get("sounds", []):
                tags = set(s.get("tags", []))
                if "zh_pron" not in s or not {"Standard-Chinese", "Pinyin"} <= tags or tags & {"Tongyong-Pinyin", "Erhua", "dated", "nonstandard"} \
                        or "Taiwan" in tags and "Mainland-China" not in tags or old:
                    continue
                pin = s["zh_pron"]
                if "phonetic" in tags:  # the changed tones: yíxià, or yíxià] → yīxia (toneless final syllable variant)
                    if re.search("[不一]", w) and code(w, pin.split("]")[0], d):
                        words.setdefault(w, {}).setdefault("y", code(w, pin.split("]")[0], d, True))
                    pin = (re.findall(r"→ (\S.*?) \(toneless final syllable variant\)", pin) or [""])[0]
                r = pin and code(w, pin, d)
                if r:
                    add(w, "w", r)
                    here = True
            if here:
                if e["pos"] != "character":
                    add(w, "p", e["pos"])
                for s in e["senses"]:
                    for g in s.get("glosses") or []:
                        for cl in re.findall(r"\(Classifier: ([^)]*)\)", g):
                            for x in cl.split(";"):
                                forms, *who = x.split()
                                if not who or "m" in who:
                                    add(w, "M", forms.split("／")[-1])
    tags = {}
    with open(find("dict.txt"), encoding="utf-8") as lines:
        for line in lines:
            w, n, tag = line.split()
            tags[w] = tag
            if w in words:
                words[w]["n"] = int(n)
                if tag[0] in TAGS and (len(w) == 1 or not words[w].get("p")):
                    add(w, "p", TAGS[tag[0]])
    # 山上 Shānshàng, 两周 Liǎngzhōu: a name in one dictionary, two common words in a lesson
    for w, e in list(words.items()):
        rs = [r for k in "hwc" for r in e.get(k, [])]
        if len(w) > 1 and rs and all(r[0].isupper() for r in rs):
            tag = tags.get(w, "")
            if tag[:1] in tuple("mrsvdacpfq") or not e.get("w") and (tag == "n" or not tag and len(w) == 2):
                del words[w]
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.unlink(missing_ok=True)
    with sqlite3.connect(DATA) as db:
        for name, table in (("words", words), ("chars", chars)):
            db.execute(f"create table {name} (w text primary key, j text) without rowid")
            db.executemany(f"insert into {name} values (?, ?)", ((w, json.dumps(v, ensure_ascii=False)) for w, v in sorted(table.items())))
    print(f"{len(words)} words, {len(chars)} characters in {DATA}")


class Dictionary:
    def __init__(self, words=None, chars=None):
        if words is None:
            if not DATA.exists():
                sys.exit(f"no Chinese dictionary in {DATA}: see --build in {Path(__file__).name}")
            with sqlite3.connect(f"file:{DATA}?mode=ro", uri=True) as db:
                words, chars = (dict(db.execute(f"select w, j from {t}")) for t in ("words", "chars"))
        self.words, self.chars = words, chars
        self.char = lru_cache(maxsize=None)(self.of_char)
        for w, pin in {**OK, **NAMES}.items() if words else ():
            r = code(w, pin, self)
            assert r, f"{w}: {pin} does not fit"
            old = self.load(self.words, w)
            self.words[w] = {**old, "o": [r], "n": max(old.get("n", 0), 10**5), "p": ["name"] if w in NAMES else old.get("p", [])}
        self.get = lru_cache(maxsize=None)(lambda w: self.load(self.words, w))
        self.readings = lru_cache(maxsize=None)(self.of_word)

    @staticmethod
    def load(table, w):
        v = table.get(w)
        return json.loads(v) if isinstance(v, str) else v or {}

    def of_char(self, c):
        """Every reading a character can have: {("hang", 2), ("xing", 2)}."""
        e, w = self.load(self.chars, c), self.load(self.words, c)
        out = {(a, t or 5) for x in e.get("t", []) + [f for f, _ in e.get("f", [])] for a, t in [plain(x)]}
        out |= {(p[:-1], int(p[-1])) for p in e.get("c", [])}
        return out | {(s.lower(), t) for r in w.get("w", []) + w.get("h", []) + w.get("c", []) for s, t, *_ in decode(r)}

    def of_word(self, w):
        """The word's readings, the HSK list's first: [(source, decoded)]; the course's own instead, when OK or NAMES has it."""
        e = self.get(w)
        return [(k, decode(r)) for k in ("o" if "o" in e else "hwc") for r in e.get(k, [])]

    def kinds(self, w):
        return set(self.get(w).get("p", []))


# ---------------------------------------------------------------- words
def segment(d, text, longest=8):
    """The words of a run of characters: the most likely cut, by how frequent each word is."""
    best = [(0.0, 0)] + [(-1e9, 0)] * len(text)
    for i in range(len(text)):
        for k in range(i + 1, min(len(text), i + longest) + 1):
            w = text[i:k]
            e = d.get(w)
            if k == i + 1 or e.keys() & {"c", "w", "h", "o"}:
                p = best[i][0] + math.log((e.get("n", 0) + (30 if "h" in e else 20 if k > i + 1 and "w" in e else 1)) / 6e7)
                if p > best[k][0]:
                    best[k] = p, i
    out, k = [], len(text)
    while k:
        out.append(text[best[k][1]:k])
        k = best[k][1]
    return out[::-1]


COUNT = "一二两三四五六七八九十百千万亿零〇几半多数"
DEGREE = "很|不|真|太|非常|更|比较|特别|挺|最|怎么样|这么|那么|十分|越来越|有点|像|跟"
OFTEN_TWO = set("挨数曲假量盛奔钉铺供逮糊漂撒哦扎磨场待空")  # the HSK list gives one reading, the other is as common


def reading(d, left, w, right):
    """(reading, sure) of a character that is a word by itself, from the words around it; (None, False) when they do not tell."""
    before, after = "".join(left[-3:]), "".join(right[:3])
    prev, after1 = left[-1] if left else "", right[0] if right else ""
    verb = lambda x: bool(d.kinds(x) & {"verb", "adj", "to"})
    counted = bool(re.search(f"[{COUNT}这那哪每各某两]$", before))
    if w == "得":
        if re.match("了|过", after) and prev and not verb(prev):
            return "de2", False
        if prev and prev in [*"我你您他她它们咱就都也还总可非只", *"我们 你们 他们 她们 咱们 大家 因为 现在 今天 明天 以后".split()]:
            return ("dei3", after1[0] not in "了到着过") if verb(after1) or after1[:1] == "多" else (None, False)
        if verb(prev) and prev not in "想要会":
            return "de5", bool(re.match(DEGREE, after))
        return None, False
    if w == "地":
        if len(prev) > 3 or len(prev) == 2 and prev[0] == prev[1] or re.search(rf"一([{HAN}])一\1$", "".join(left)):
            return "de5", False  # 平平安安地, 怦怦地, 一片一片地
        if not after and len(prev) > 1 and d.kinds(prev) & {"adj", "adv"}:
            return "de5", False  # «激动地»
        if re.search("[的这那此各]$", before) or not after:
            return "di4", True
        return ("de5", False) if len(prev) > 1 and d.kinds(prev) & {"adj", "adv", "verb"} and verb(after1) else (None, False)
    if w == "还":
        if re.match("没|不|有|在|是|要|想|可以|会|能|行|好|没有|需要|应该|得|剩|差|早|小|年轻", after) or d.kinds(after1) & {"adv"} and after1 not in "给了":
            return "hai2", True
        return ("hai2", False) if verb(after1) and after1[0] not in "给回清完上" and not after1 in "书" else (None, False)
    if w == "长":
        if re.search("(?:很|太|多|这么|那么|最|更|真|比较|不|有点|又|时间|日子)$", before) and after1[:1] not in tuple("大高出胖得"):
            return "chang2", True
        return ("zhang3", True) if re.match("得|大|高|出|胖|成|在", after) else (None, False)
    if w in "只种" and counted:
        return ("zhi1" if w == "只" else "zhong3"), True
    if w == "只":
        return "zhi3", True
    if w == "行":
        return ("xing2", True) if not counted and re.search("^$|不$|还$|也$|都$|就$|才$|真$", before) else (None, False)
    if w == "着":
        if prev in ("不", "得"):
            return "zhao2", False
        return ("zhe5", verb(prev)) if prev and (verb(prev) or len(prev) == 1) and prev not in "睡点找猜逮摸够见" else (None, False)
    if w == "个":
        return "ge5", False
    if w in "啊哇呀哦嗯哎":
        return ({"啊": "a5", "哇": "wa5", "呀": "ya5", "哦": "o5"}.get(w), False) if left else (None, False)
    if w == "了":
        if prev in ("不", "得") and len(left) > 1 and verb(left[-2]) and after1 != "了":
            return ("liao3", True) if prev == "不" else (None, False)  # chībuliǎo
        return "le5", True
    if w == "为":
        if "以" in "".join(left) or re.match("例|题|主|中心", after) or prev and prev in "作称成分变视选译":
            return "wei2", True
        if after1 in ("我", "你", "您", "他", "她", "我们", "你们", "他们", "她们", "大家"):
            return "wei4", False
        return ("wei2", False) if len(prev) == 1 and "verb" in d.kinds(prev) and prev not in "愿想要会能" else (None, False)
    if w == "倒":
        return ("dao4", False) if prev and not verb(prev) and (verb(after1) or after1[:1] in tuple("是不没")) else (None, False)
    if w == "觉":
        return ("jiao4", True) if re.search("睡|午|懒|一$|个$", before) else (None, False)
    if w == "重":
        return ("zhong4", True) if re.search("(?:很|太|多|这么|那么|最|更|真|比较|不|有点)$", before) else (None, False)
    if w == "当":
        return (None, False) if after1[:1] in tuple("成作真") else ("dang1", False)
    if w == "哪":
        return ("na3", False) if right else (None, False)
    if w == "头":
        return "tou2", False
    if w == "过" and verb(prev):
        return (None, False) if prev in tuple("走跑飞跳穿越渡闪路度") else ("guo5", False)
    if w == "过":
        return "guo4", False
    if w in "上里" and (d.kinds(prev) & {"noun", "name"} or prev in ("车", "包")):
        return ("shang5" if w == "上" else "li5"), False  # the HSK list: chē shang, jiā li
    if w in "不一":
        return ("bu4" if w == "不" else "yi1"), False  # said_tone() has their changes
    if w == "谁":
        return "shei2", False
    own = [r for k in "hcw" for r in d.get(w).get(k, []) if not r[0].isupper()]
    hsk = {r for r in d.get(w).get("h", [])}
    if len(hsk) == 1 and w not in OFTEN_TWO:
        return hsk.pop().replace("~", ""), False
    if len(d.char(w)) == 1:
        s, t = next(iter(d.char(w)))
        return f"{s}{t}", True
    freq = d.load(d.chars, w).get("f", [])
    if freq and freq[0][1] > .93 * sum(n for _, n in freq) and w not in OFTEN_TWO:
        s, t = plain(freq[0][0])
        return f"{s}{t or 5}", False
    if hsk:
        return None, False
    return (own[0], False) if len(set(own)) == 1 else (None, False)


COMPLEMENTS = "懂见到完了动住着及成"  # after a verb and 不: 听不懂 tīngbudǒng
MODAL = "是想要会能敢肯该可说怕问猜"


def said_tone(d, chars, tones, i, start, end, word=None, at=0, then=""):
    """(the tones that 不 or 一 may have here, the usual one first, sure): start, end the clause; word the one it is in, at its place;
    then the word after it, when 不 or 一 ends its own."""
    c, home = chars[i], 4 if chars[i] == "不" else 1
    prev, nxt = chars[i - 1] if i > start else "", chars[i + 1] if i + 1 < end else ""
    if c == "不" and prev and nxt:
        verb = d.kinds(prev) & {"verb"} and prev not in MODAL
        whole = "".join(chars[i:i + 3]) not in ("不得了", "不得不", "不得已", "不见得") and (i - 2 < start or chars[i - 2] not in "不说爱")  # 不对不对, 说长不长, 爱去不去
        if whole and (prev == nxt or i - 2 >= start and chars[i - 2:i] == chars[i + 1:i + 3] or verb and nxt in COMPLEMENTS and len(then) < 2):
            return (5,), True  # shì bu shì, xǐhuan bu xǐhuan, kànbudǒng
        if (verb or prev == "想") and re.match("[上下进出回过起开][来去]|清楚", "".join(chars[i + 1:i + 3])) or prev in "上下进出回过" and nxt in "来去" or verb and len(then) < 2 and nxt in "上下起开清住倒掉过出":
            return (5, 4, 2), False  # shuōbuchūlai
    light = word and len(word) > 1 and {r[at][1] for _, r in d.readings(word)} or set()
    if c == "不" and at and 5 in light:
        return (5,) if light == {5} else (5, 4, 2), light == {5}  # duìbuqǐ
    if not TONE_CHANGES:
        return (home,), True
    follows = tones[i + 1] if nxt else 0
    if follows == 5:  # the tone under a neutral syllable: bú shi, yí ge
        under = {t for s, t in d.char(nxt) if t != 5} if IS_HAN.match(nxt) else set()
        follows = 4 if nxt in "个是" else under.pop() if len(under) == 1 else 0
        if not follows:
            return (home, 2, 5), False
    new = home if not follows else 2 if follows == 4 else 4
    if c == "不":
        maybe = prev and (d.kinds(prev) & {"verb"} or nxt in "上下起开出进来去好清倒掉过")  # duìbushàng
        return (new, 5) if maybe else (new,), not maybe
    if not nxt or prev and prev in "第初一二三四五六七八九十百千万亿零〇" or at and prev in "统唯专单之归划期周拜" \
            or nxt in "一二三四五六七八九零〇月号" or prev + nxt == "月日" \
            or "".join(chars[i + 1:i + 3]) == "年级":
        return (1,), True
    if prev == nxt:
        return (5, new, 1), False  # kàn yi kàn
    if not IS_HAN.match(nxt) or nxt in "百千万亿楼班等级流":
        return (1, new) if nxt in "楼等级流" else (new, 1), False
    y = d.get(word).get("y") if word and at < len(word) - 1 else None  # but tóng yí jiàn for 同一
    if y and word.count("一") == 1 and "不" not in word and y[0] != new:
        return (y[0], new), False
    return (new, 5) if 5 in light else (new,), True


# ---------------------------------------------------------------- one sentence and its pinyin
FULL_WIDTH = {"，": ",", "。": ".", "？": "?", "！": "!", "：": ":", "；": ";", "、": ",", "（": "(", "）": ")", "．": "."}


def show(reading):
    """xuésheng for the decoded reading."""
    out = ""
    for s, t, gap, _ in reading:
        syllable = mark(s.lower(), t)
        syllable = syllable.capitalize() if s[0].isupper() else syllable
        apart = gap if gap in " -" else ""
        out += (apart or ("'" if out and s[0].lower() in "aeo" else "")) + syllable
    return out


def said(d, w, reading):
    """The reading with the tones its 不 and 一 are said with: yíbèizi."""
    tones = [t for _, t, *_ in reading]
    for i, c in enumerate(w):
        if c in "不一" and tones[i] != 5:
            tones[i] = said_tone(d, w, tones, i, 0, len(w), w, i)[0][0]
    return show([(s, t, gap, light) for (s, _, gap, light), t in zip(reading, tones)])


def fits(word, said, readings, loose=False):
    """Whether what is written (letters, tone) is one of the word's readings; loose: but for a neutral tone. said_tone() judges 不 and 一."""
    return any(len(r) == len(said) and all(s == a.lower() and (t == b or c in "不一" or c == "个" and {t, b} == {4, 5} or t == 5 and light or loose and 5 in (t, b))
                                           for c, (s, t), (a, b, _, light) in zip(word, said, r)) for _, r in readings)


def sentence(d, text, pron, whole=True):
    """(certain, words, why) for the pinyin of a Chinese text; whole: a sentence, not a word quoted in a note."""
    line, chars, spans, extra, _ = spelled(d, text, pron)
    if line.junk:
        wide = [c for c in line.junk if c in FULL_WIDTH]
        yield True, "".join(line.junk), "full-width punctuation in the pinyin" if wide else "not a letter of the pinyin"
    if extra or None in spans:
        missing = "".join(c for c, s in zip(chars, spans) if not s)
        why = [f"no pinyin for {missing}"] * bool(missing) + [f"nothing in the Chinese for {' '.join(extra)}"] * bool(extra)
        yield True, text, f"{len(chars)} characters, {len(chars) - spans.count(None) + len(extra)} syllables: " + "; ".join(why)
        return
    tone_of, starts = [], []
    for c, (j, k) in zip(chars, spans):
        s = line.syllable(j, k)
        letters, tone = plain(s)
        tone_of.append((letters, tone or 5))
        starts.append(line.cut[j])
        if not IS_HAN.match(c):
            continue
        if s.lower() != mark(letters, tone):
            yield True, s, f"the tone mark goes on another vowel: {mark(letters, tone)}"
        if letters[0] in "aeo" and line.cut[j] == "" and j:
            yield True, "".join(line.raw[max(0, j - 6):k]), f"an apostrophe before {s}"
        elif letters[0] not in "aeo" and line.cut[j] == "'":
            yield True, s, "no apostrophe before a consonant"
    text_at = [m.start() for m in UNIT.finditer(text)]
    if len(text_at) != len(chars):
        text_at = None  # a number was spelled out: no clause ends known
    ends = {i for i in range(len(chars) - 1) if text_at and re.search(r"[^\s\w]", text[text_at[i] + len(chars[i]):text_at[i + 1]])}
    # each character by itself
    wrong = set()
    for i, (c, (s, t)) in enumerate(zip(chars, tone_of)):
        if not IS_HAN.match(c) or s == "r" and c == "儿" or c in "不一" and s in ("bu", "yi"):
            continue
        known = d.char(c)
        if not known:
            yield False, c, "not in the dictionary"
        elif (s, t) not in known and (c, s, t) not in IN_ONE_WORD and not (t == 5 and any(s == a for a, _ in known)):
            wrong.add(i)
            yield True, f"{c} {line.syllable(*spans[i])}", "read " + ", ".join(sorted(mark(a, b) for a, b in known))
    # each word: first as the pinyin joins the syllables, then as the dictionary cuts the characters
    groups, i = [], 0
    while i < len(chars):
        k = i + 1
        while k < len(chars) and starts[k] != " ":
            k += 1
        groups.append((i, k))
        i = k
    edges = {i for i, _ in groups} | {len(chars)}
    here = lambda i, k: pron_of(line, spans, i, k)
    checked = set()

    def judge(i, k, sure):
        w = "".join(chars[i:k])
        readings = d.readings(w)
        if k - i < 2 or not readings or wrong & set(range(i, k)) or not all(map(IS_HAN.match, chars[i:k])):
            return
        checked.update(range(i, k))
        if fits(w, tone_of[i:k], readings):
            return
        verb_and_particle = w[-1] in "了着过得地的" and tone_of[k - 1][1] == 5  # dàole is 到 and 了, not 到了 dàoliǎo
        nearly = fits(w, tone_of[i:k], readings, True)
        if verb_and_particle and fits(w[:-1], tone_of[i:k - 1], d.readings(w[:-1])) or nearly and w[0] == w[-1]:
            return
        if nearly and w[-1] in "上里":
            return  # after a noun: chuán shang
        at, parts = i, []
        for part in segment(d, w, len(w) - 1):
            parts.append(fits(part, tone_of[at:at + len(part)], d.readings(part)))
            at += len(part)
        if nearly and re.fullmatch("[上下进出回过起开][来去]", w):
            return  # after a verb: zhàn qilai
        if nearly and all(parts) and k - i > 2:
            return
        if nearly and len({a for a, _ in readings}) < 2:
            sure = False
        yield sure, f"{w} {here(i, k)}", "is " + ", ".join(dict.fromkeys(said(d, w, r) for _, r in readings))
    runs, clause = [], [0] + sorted(e + 1 for e in ends) + [len(chars)]
    for a, b in zip(clause, clause[1:]):
        i, seg = a, segment(d, "".join(c if IS_HAN.match(c) else "·" for c in chars[a:b]))
        for n, w in enumerate(seg):
            runs.append((i, i + len(w), seg[:n], seg[n + 1:]))
            for m in range(i, i + len(w)):
                if chars[m] in "不一" and tone_of[m][0] in ("bu", "yi"):
                    tones, sure = said_tone(d, chars, [t for _, t in tone_of], m, a, b, w, m - i, seg[n + 1] if m == i + len(w) - 1 and n + 1 < len(seg) else "")
                    if tone_of[m][1] not in tones:
                        near = "".join(chars[max(a, m - 2):min(b, m + 3)])
                        yield sure, f"{near} {line.syllable(*spans[m])}", f"here {chars[m]} is {mark(tone_of[m][0], tones[0])}"
            i += len(w)
            if len(w) > 1 and d.readings(w) and fits(w, tone_of[i - len(w):i], d.readings(w)):
                checked.update(range(i - len(w), i))
    for i, k in groups:
        if not set(range(i, k)) <= checked:
            yield from judge(i, k, True)
    for i, k, left, right in runs:
        w = "".join(chars[i:k])
        near = "".join(left[-2:]) + w + "".join(right[:2])
        if k - i == 1:
            if i in checked or i in wrong or not IS_HAN.match(w) or w in "不一" or tone_of[i][0] == "r":
                continue
            if len(chars) == 1 and not whole:
                continue  # quoted by itself: any of its readings
            right_one, sure = reading(d, left, w, right)
            s, t = tone_of[i]
            if right_one and f"{s}{t}" != right_one.lower():
                a, b = right_one.lower()[:-1], int(right_one[-1])
                if s == a and b == 5 and w in "吗呢吧的了着们么":
                    yield True, f"{near} {here(i, k)}", f"{w} is neutral: {a}"
                elif s == a and t == 5:
                    if not (i and chars[i - 1] == w) and w not in "是有上里下来去":
                        yield (s, 5) not in d.char(w), f"{near} {here(i, k)}", f"no tone mark: {mark(a, b)}"
                elif s != a or b != 5 or w == "得":
                    yield sure and i in edges and k in edges, f"{near} {here(i, k)}", f"here {w} is {mark(a, b)}"
            elif not right_one and len(d.char(w)) > 1:
                yield False, f"{near} {here(i, k)}", "which reading? " + ", ".join(dict.fromkeys(show(r) for _, r in d.readings(w)))
            if w in "着过" and t == 5 and left and d.kinds(left[-1]) & {"verb"} and i in edges and not right_one == "guo4":
                yield True, f"{near} {here(i - 1, k)}", f"one word: {here(i - len(left[-1]), i)}{here(i, k)}"
            continue
        readings = d.readings(w)
        if i in edges and k in edges and readings:
            e = d.get(w)
            pieces = ["".join(chars[a:b]) for a, b in groups if i <= a < k]
            words = "o" not in e and all(d.get(x).get("l", 1 if "o" in d.get(x) else 9) < 5 for x in pieces)  # 都会 dōu huì: each piece is a common word too
            if not set(range(i, k)) <= checked:
                yield from judge(i, k, bool(e.get("l")) and not words)
            shapes = {tuple(g for *_, g, _ in r) for a, r in readings if a != "c"}
            split = tuple("" if n == i else " " if n in edges else "+" for n in range(i, k))
            same = lambda shape: all(a == b or a in "|-" for a, b in zip(shape, split))
            if (e.get("l") or "o" in e) and shapes and not any(map(same, shapes)):
                sure = len(shapes) == 1 and not words and next(iter(shapes))[1:].count("+") == k - i - 1
                yield sure, f"{w} {here(i, k)}", f"one word: {said(d, w, next(r for a, r in readings if a != 'c'))}"
    for i, k in groups:  # joined, and not one word
        w = "".join(chars[i:k])
        if re.fullmatch(r"(.)不\1", w) and w not in OK:  # 动不动 is a word
            yield True, f"{w} {here(i, k)}", "apart: shì bu shì"
        elif k - i > 1 and "o" in d.get(w) and any(g == " " for *_, g, _ in d.readings(w)[0][1]) and (w[-1] != "了" or "".join(chars[k:k + 2]) != "一下"):  # 算了 "drop it", but 算了一下
            yield True, f"{w} {here(i, k)}", f"apart: {said(d, w, d.readings(w)[0][1])}"
        elif k - i > 1 and set(w[:-1]) <= set(COUNT) and (w[-1] == "个" or "classifier" in d.kinds(w[-1]) and not d.readings(w)) and w[-1] not in COUNT + "号点":
            yield True, f"{w} {here(i, k)}", "a number and its measure word are apart"
        elif k - i > 1 and not d.readings(w) and not joined(d, chars, i, k) and not any(starts[n] == "-" for n in range(i + 1, k)):
            yield w[-1] in "的吗呢吧" or w[0] in "很的", f"{w} {here(i, k)}", "not a word of the dictionary: apart?"
    yield from capitals(d, text, chars, line, spans, runs, text_at, whole, edges)
    if whole:
        marks = lambda s, table: [table.get(c, c) for c in s if table.get(c, c) in ".?!,;:"]
        a, b = marks(text.replace("…", ""), FULL_WIDTH), marks(pron.replace("...", ""), {})
        if a != b and not re.search(r"\d[.:,]\d|\b[A-Z]\.", text + pron):
            yield True, " ".join(b) or "nothing", f"the punctuation of the Chinese is {' '.join(a)}"


def pron_of(line, spans, i, k):
    return "".join(({" ": " ", "-": "-", "'": "'"}.get(line.cut[n], "") if n > spans[i][0] else "") + line.raw[n] for n in range(spans[i][0], spans[k - 1][1]))


ENDINGS = "们子儿头了着过性者员家化率度界学式机人店馆里上下中外边面么样些个天年月日号点分到完见懂掉错住好开起来去出回进"


def joined(d, chars, i, k):
    """Whether GB/T 16159 joins these characters though the dictionary has no such word: numbers, 看着, 朋友们, 看看, 吃完."""
    w = "".join(chars[i:k])
    if not all(map(IS_HAN.match, w)) or set(w) <= set("第初" + COUNT) or w[:1] in "第初小老阿非" or re.fullmatch(".[不得].{1,2}", w):
        return True
    if len(w) % 2 == 0 and w[:len(w) // 2] == w[len(w) // 2:] or len(w) == 4 and w[0] == w[1] and w[2] == w[3]:
        return True
    return w[-1] in ENDINGS and (len(w) == 2 or bool(d.readings(w[:-1])) or joined(d, chars, i, k - 1)) or \
        len(w) > 3 and all(len(x) > 1 for x in segment(d, w))


def capitals(d, text, chars, line, spans, runs, text_at, whole, edges):
    first = may = {0} if whole else set()
    if text_at and whole:
        first |= {i + 1 for i in range(len(chars) - 1) if re.search("[。？！]", text[text_at[i]:text_at[i + 1]])}
        may = first | {i + 1 for i in range(len(chars) - 1) if re.search("[：“《…]", text[text_at[i]:text_at[i + 1]])}
    big = lambda i: line.raw[spans[i][0]].isupper()
    for i in sorted(first):
        if not big(i) and line.raw[spans[i][0]].isalpha():
            yield True, line.syllable(*spans[i]), "a capital at the start of the sentence"
    for i, k, *_ in runs:
        w = "".join(chars[i:k])
        r = [x for _, x in d.readings(w)]
        if r and all(x[0][0][0].isupper() for x in r) and k - i > 1 and not big(i) and not set(w) <= set(COUNT):
            yield (len({a for a, _ in d.readings(w)}) > 1 or w in NAMES) and not edges & set(range(i + 1, k)), w, f"a name has a capital: {show(r[0])}"
        elif r and k - i > 1 and big(i) and i not in may and not any(x[0][0][0].isupper() for x in r) and whole:
            yield False, f"{w} {pron_of(line, spans, i, k)}", "a capital, and the dictionary has no such name"


# ---------------------------------------------------------------- the characters alone
def characters(d, text, quoted=False):
    """(certain, words, why) for a Chinese text without its pinyin."""
    for c in dict.fromkeys(re.findall(f"[{HAN}]", text)):
        e = d.load(d.chars, c)
        if e.get("s"):
            yield True, c, f"a traditional character: {'/'.join(e['s'])}"
        elif not e.get("std"):
            yield False, c, "not in the standard list of characters"
    for m in re.finditer(rf"(?<=[{HAN}])[,;:?!.](?=[{HAN}])|(?<=[{HAN}”])[,;:?!.]$", text):
        yield True, text[max(0, m.start() - 4):m.end() + 3], "Chinese punctuation is full-width: " + {b: a for a, b in FULL_WIDTH.items() if a not in "、．"}[m[0]]
    if not quoted and re.search(rf"[{HAN}，。？！、] +[{HAN}]", text):
        yield False, text[:20], "a space between Chinese characters"


# Measure words for one kind of thing: the wrong one is a mistake, while 个, 种, 些, 次, 杯, 斤 go with too much to judge
FOR_ONE_KIND = set("本张条只把件辆座棵匹头支朵台架艘位名间栋幢颗粒顶盏幅扇封份篇首部册枝根家所口")


ALSO = {"口人", "家人", "幅地图", "枝花", "张账单", "杆秤", "条理由", "片沙漠", "座佛像", "段城墙", "道墙", "件作品", "只闹钟", "根绳子", "副面孔", "条缝", "股烟", "张鱼", "张爸爸", "项事业", "项措施", "段回忆", "件证据", "支队", "条舌头", "根糖葫芦", "条鱿鱼", "根拐杖", "段绕口令", "根雨", "座雕像"}  # right, and in neither dictionary's list


def measures(d, text):
    """«一张书»: a number, a measure word and a noun, when both dictionaries' lists for the noun lack the measure word."""
    for m in re.finditer(rf"(?<![{HAN}])[一二两三四五六七八九十几这那哪每]+([{HAN}])([{HAN}]{{1,4}})(?![{HAN}])", text):
        ours, theirs = d.get(m[2]).get("m", []), d.get(m[2]).get("M", [])
        if (ours or theirs) and m[1] in FOR_ONE_KIND and m[1] not in ours + theirs and m[1] + m[2] not in ALSO:
            yield bool(ours and theirs), m[0], f"{m[2]} is counted with {'、'.join(dict.fromkeys(ours + theirs))}"


SHOWN_WRONG = re.compile(r"(?:\b(?:non|mai|no|né|errore|sbagliat[oaie]|invece di|anziché)\b|[*✗])[^«»|.;]{0,25}$", re.I)
RUN = re.compile(rf"[{HAN}〇](?:[{HAN}〇A-Za-z0-9，。？！、：；…—·“”‘’《》（）]*[{HAN}〇？！。…”’》）])?")
AFTER = re.compile(rf"(?:»|\*+)?(?: \| | ?\(| ?[,=:] ?| )(?:«|\*+)?([{LETTER}…][{LETTER}'‘’–—“”:; ,.?!…-]*)")
NOT_ITALIAN = re.compile("[āáǎēěīíǐōǒūúǔǖǘǚǜ]")


def notes(d, text):
    """The runs of Chinese in a line of a note, each with the pinyin after it, when there is one."""
    old_forms = re.search("tradi[tz]ional", text.lower())  # a note on the traditional characters shows some
    end = None
    for m in RUN.finditer(text):
        # 我, 你, 他 wǒ, nǐ, tā: the pinyin after the last one may be that of them all
        listed, end = end is not None and re.fullmatch(r"[\s,;/»«*]*(?:[eo] )?[«*]*", text[end:m.start()]), m.end()
        if SHOWN_WRONG.search(text[:m.start()].rstrip("«(")):
            continue
        yield from ((sure and not (old_forms and "traditional" in why), words, why) for sure, words, why in characters(d, m[0], True))
        yield from measures(d, m[0])
        after = AFTER.match(text, m.end())
        n = sum(len(u) if IS_HAN.match(u) else 1 for u in units(m[0]))
        if not after or not n:
            continue
        taken, count = [], 0
        for w in after[1].split():  # as many syllables as characters: the Italian goes on after them
            if count >= n or w.strip("…") and not syllables(w):
                break
            taken.append(w)
            count += syllables(w)
        said = " ".join(taken).rstrip(",.;")
        if count < n and text[after.end():].strip(" »*") == "":
            continue  # the line ends inside the pinyin
        if not taken or not any(plain(c)[1] for c in said):
            continue
        # bù shì has only marks that Italian has too: pinyin when it fits the characters, not «我 è»
        if not NOT_ITALIAN.search(said) and not re.search(r"\| ?$|\($", text[m.end():after.start(1)]) and spelled(d, m[0], said)[-1] >= 1:
            continue
        for sure, words, why in sentence(d, m[0], said, False):
            yield sure and not listed and not re.search(r": no pinyin for [^;]+$", why), words, why  # 很暖和 nuǎnhuo: perhaps only the last word


# Sentence shapes that are nearly always an Italian's Chinese; each has right uses too, so they are only doubtful
WHO, STOP = "(?:我|你|您|他|她|它|咱|妈妈|爸爸|老师|朋友)", "[^，。！？；：…”]"
WHEN = "(?:昨天|今天|明天|后天|每天|现在|早上|晚上|中午|星期[一二三四五六天日]|去年|今年|明年|[一二三四五六七八九十半]点(?:半)?)"
SHAPES = [(re.compile(p), why) for p, why in [
    (f"(?<![可但还就要总真])是(?:很|非常|太|比较|特别){STOP}{{1,2}}(?:[。！？，]|$)", "an adjective without 是: 他很高"),
    ("(?<![可但还就要总真不])是(?:红|黑|白|蓝|绿|黄|大|小|新|旧|高|贵|热|冷|累|忙|漂亮)(?:[。！？，]|$)", "after 是 an adjective wants 的, or 很 without 是: 是红的, 很红"),
    (f"(?<![十百千万亿第零〇一二三四五六七八九])二(?:个|点|岁|张|本|杯|瓶|块|条|只|次|天|位|件|斤|公斤|小时|分钟|百|千|万)", "两 before a measure word, except in 十二, 二十, 第二"),
    ("不有", "没有"),
    (f"没(?!有|电|钱|事|用|什么|办法|时间|人){STOP}{{1,6}}了(?:[。！？，]|$)", "没 + verb has no 了"),
    (f"(?:昨天|去年|以前|那时候|小时候){STOP}{{0,4}}(?:很|不){STOP}{{1,4}}(?<!为)了(?:[。！？]|$)", "了 is no past tense: 昨天很冷"),
    (f"(?:昨天|上个星期|上个月|去年|刚才){STOP}{{0,3}}不(?!是|在|知道|想|太|会|能|用|舒服|对)", "没 for what did not happen"),
    (f"(?<=[去来吃喝买看写做说])了(?!{STOP}*(?:年|月|天|星期|小时|分钟|次|遍|了吗)){STOP}{{1,8}}(?<!极|太)了(?:[。！]|$)", "two 了 in a single event"),
    (f"(?:^|[，。！？；：“])(?:也|都){WHO}", "也, 都 stand before the verb, after the subject"),
    (f"(?:见面|结婚|帮忙|聊天|吵架|生气|请假|离婚)(?:我|你|您|他|她|咱)", "the person comes before, with 跟: 跟他见面, 帮他的忙"),
    (rf"([{HAN}])不\1{STOP}*吗", "verb-不-verb without 吗"),
    (f"比{STOP}{{1,8}}(?:很|非常|太(?!太)|真)", "no 很 in a comparison with 比"),
    (f"(?:去|来|吃|喝|买|看|写|做|学|睡觉|上班|工作|回家)(?!是|在|到|就|才|的){STOP}{{0,4}}{WHEN}(?:[。！？]|$)", "the time stands before the verb"),
    (f"(?:吃饭|喝茶|喝咖啡|睡觉|工作|学习|看书|上班|做饭|等你|见面|聊天)在", "the place stands before the verb: 在家吃饭"),
    (f"(?:去|来|吃|喝|买|看|住|工作|说话|吃饭){STOP}{{0,4}}跟{WHO}(?:[。！？]|$)", "the person stands before the verb: 跟妈妈去"),
    (f"把{STOP}{{1,8}}(?:看|关|开|吃|喝|买|写|做|洗|放|拿|搬|扔|送|卖|用|找|说|听|打|修|挂|穿)(?:[。！？，]|$)", "把 wants something after the verb: 把门关上"),
    (f"还是(?!很|有|不|没|要|想|会|能|别|去|来|在|那|这|买|吃|走|等|先){STOP}{{1,8}}(?:。|！|$)", "还是 only in a question; 或者 in a statement"),
    (f"{STOP}{{2,}}和{WHO}(?:们)?(?:很|不|也|都|要|想|去|来|吃|喝|看|买|是|有|在)(?!.{{0,6}}(?:都|一起))", "和 joins nouns, not sentences"),
    ("在(?:来一|说一|见[。！？]|给我)|再(?:家|公司|学校|哪儿|这儿|那儿)", "在 or 再?"),
]]


def shapes(text):
    for shape, why in SHAPES:
        if m := shape.search(text):
            yield False, m[0].strip("。！？，；：“"), why


def pieces(text):
    """(line number, Chinese, pinyin or None, is it a sentence) of what a learner reads."""
    part, lines = None, text.split("\n")
    for n, line in enumerate(lines, 1):
        head = re.match(r"([a-z][\w.]*):", line)
        part = head[1] if head else part
        if line.startswith("- ") and part in ("dialogue", "ex1", "ex2", "tasks"):
            pron = None
            for below in lines[n:]:
                if not below.startswith("  "):
                    break
                if below.strip().startswith("pron:"):
                    pron = below.split(":", 1)[1].strip()
            yield n, re.sub(r"[\[\]]", "", line[2:]), pron, True
        elif m := re.match(r"(?:title|numeral): (.*)", line):
            yield n, m[1], None, True
        elif not re.match(r"\s*(?:pron|numeral\.pron|voices|name|course|stage|bases|refs|kind|#)", line):
            yield n, line, None, False


def findings(d, text):
    """(line number, certain, words, why)"""
    for n, s, pron, is_sentence in pieces(text):
        found = notes(d, s)
        if is_sentence:
            found = [*characters(d, s), *shapes(s), *((False, *x[1:]) for x in measures(d, s)), *(sentence(d, s, pron) if pron and units(s) else ())]
        seen = set()
        for x in found:
            if x not in seen:
                seen.add(x)
                yield n, *x


# ---------------------------------------------------------------- the HSK levels
def level(d, w):
    """The word's level; of a word the list lacks, the highest of its parts (中国人: 1), 0 when a part has none either."""
    if d.get(w).get("l"):
        return d.get(w)["l"]
    if w in NAMES or set(w) <= set("第" + COUNT):
        return 1
    best = 0
    for k in range(1, len(w)):
        a, b = level(d, w[:k]), level(d, w[k:])
        if a and b:
            best = min(best or 9, max(a, b))
    return best


def hsk(d, files, top):
    first, count = {}, Counter()
    for f in files:
        for n, s, _, is_sentence in pieces(Path(f).read_text(encoding="utf-8")):
            for run in re.findall(f"[{HAN}]+", s) if is_sentence else ():
                for w in segment(d, run):
                    count[w] += 1
                    first.setdefault(w, f"{f}:{n}")
    levels = {w: level(d, w) for w in count}
    for l in range(10):
        here = [w for w in count if levels[w] == l]
        if here:
            name = "in no level" if not l else "HSK 7–9" if l == 7 else f"HSK {l}"
            print(f"{name}: {len(here)} words, {sum(count[w] for w in here)} times" + ("" if top else ": " + " ".join(here)))
    if top:
        for w, l in sorted(levels.items(), key=lambda x: (x[1] or 10, x[0])):
            if l > top or not l:
                r = d.readings(w)
                print(f"{w}\t{show(r[0][1]) if r else '?'}\t{'7–9' if l == 7 else l or '-'}\t{count[w]}\t{first[w]}")


def say(d, w):
    e = d.get(w)
    if not e:
        return f"{w}: not in the dictionaries; " + " + ".join(f"{x} {'/'.join(dict.fromkeys(show(r) for _, r in d.readings(x))) or '?'}" for x in segment(d, w))
    names = {"o": "the course", "h": "HSK list", "w": "Wiktionary", "c": "CC-CEDICT"}
    out = [f"{names[k]} {', '.join(show(decode(r)) + ('' if '~' not in r else ' (the last may be neutral)' if r.endswith('~') else ' (may be neutral)') for r in e[k])}" for k in "ohwc" if e.get(k)]
    if e.get("l"):
        out.append(f"HSK {'7–9' if e['l'] == 7 else e['l']}")
    if e.get("m") or e.get("M"):
        out.append("counted with " + "、".join(dict.fromkeys(e.get("m", []) + e.get("M", []))))
    if e.get("p"):
        out.append("/".join(e["p"]))
    return f"{w}: " + "; ".join(out + [" | ".join(e.get("g", []))])


RIGHT = {  # Chinese: its pinyin; nothing certain may be found
    "你好！我叫马可。": "Nǐ hǎo! Wǒ jiào Mǎkě.", "他是不是老师？不是。": "Tā shì bu shì lǎoshī? Bú shì.", "我要两个，不要一个。": "Wǒ yào liǎng ge, bú yào yí ge.",
    "银行在哪儿？": "Yínháng zài nǎr?", "他跑得很快。": "Tā pǎo de hěn kuài.", "我得走了。": "Wǒ děi zǒu le.", "我们都会说汉语。": "Wǒmen dōu huì shuō Hànyǔ.",
    "他长大了，头发很长。": "Tā zhǎngdà le, tóufa hěn cháng.", "第一课，十一点，一九九八年。": "Dì yī kè, shíyī diǎn, yī jiǔ jiǔ bā nián.",
    "我去过西安，女儿没去过。": "Wǒ qùguo Xī'ān, nǚ'ér méi qùguo.", "我听不懂，也看不见。": "Wǒ tīngbudǒng, yě kànbujiàn.", "你看一看吧。": "Nǐ kàn yi kàn ba.",
    "我们一起去吃饭，好吗？": "Wǒmen yìqǐ qù chī fàn, hǎo ma?", "3点见！": "Sān diǎn jiàn!", "我算了一下。": "Wǒ suànle yíxià.", "我用手机唱卡拉OK。": "Wǒ yòng shǒujī chàng kǎlā OK.",
    "他睡着了，灯还亮着。": "Tā shuìzháo le, dēng hái liàngzhe.", "还书的人还没来。": "Huán shū de rén hái méi lái.", "这个东西不错，对不对？": "Zhège dōngxi búcuò, duì bu duì?",
    "快进来吧，他出去了。": "Kuài jìnlái ba, tā chūqu le.", "我不知道。": "Wǒ bù zhīdao.", "他只有一只猫。": "Tā zhǐ yǒu yì zhī māo.",
    "爱去不去！": "Ài qù bú qù!", "你们的朋友们呢？": "Nǐmen de péngyoumen ne?", "不对不对，不是这样。": "Bú duì bú duì, bú shì zhèyàng."}
WRONG = {  # Chinese, pinyin: what a certain finding must name
    ("银行很远。", "Yínxíng hěn yuǎn."): "yínháng", ("我很好。", "Wǒ hén hǎo."): "hěn", ("你好！", "Ní hǎo!"): "nǐ", ("我不是。", "Wǒ bù shì."): "bú",
    ("一个人来。", "Yī ge rén lái."): "yí", ("我们一起去。", "Wǒmen yīqǐ qù."): "yì", ("第一天。", "Dì yì tiān."): "yī", ("你是不是他？", "Nǐ shì bú shì tā?"): "bu",
    ("我听不懂。", "Wǒ tīngbùdǒng."): "here 不 is bu", ("他跑得很快。", "Tā pǎo dé hěn kuài."): "de", ("我是老师。", "Wǒ shì lǎo shī."): "lǎoshī",
    ("朋友来了。", "Péng you lái le."): "péngyou", ("朋友来了。", "Péngyǒu lái le."): "péngyou", ("我去北京。", "Wǒ qù běijīng."): "Běijīng", ("我去北京。", "wǒ qù Běijīng."): "capital",
    ("我去西安。", "Wǒ qù Xiān."): "apostrophe", ("我很累。", "Wǒ hěn leì."): "lèi", ("我很累。", "Wǒ hěn."): "no pinyin for 累", ("我累。", "Wǒ hěn lèi."): "nothing in the Chinese for hěn",
    ("我累，他也累。", "Wǒ lèi. Tā yě lèi."): "punctuation", ("我累。", "Wǒ lèi。"): "full-width", ("我去过北京。", "Wǒ qù guo Běijīng."): "qùguo", ("我的书。", "Wǒde shū."): "apart",
    ("两个人。", "Liǎngge rén."): "liǎng ge", ("是不是？", "Shìbushì?"): "apart", ("这个好。", "Zhè ge hǎo."): "zhège", ("我想吃饭。", "Wo xiǎng chī fàn."): "no tone mark", ("他来了吗？", "Tā lái le má?"): "neutral"}


def test():
    assert [plain(x) for x in ("nǚ", "lǜ", "Xiǎo", "de", "nv")] == [("nü", 3), ("lü", 4), ("xiao", 3), ("de", 0), ("nü", 0)]
    assert [mark(*x) for x in (("nü", 3), ("gui", 4), ("liu", 2), ("hao", 3), ("dou", 1), ("xue", 2), ("de", 5))] == ["nǚ", "guì", "liú", "hǎo", "dōu", "xué", "de"]
    assert [number(n) for n in (0, 2, 10, 12, 20, 105, 250, 2026, 10000)] == ["零", "二", "十", "十二", "二十", "一百零五", "二百五十", "两千零二十六", "一万"]
    assert [syllables(w) for w in ("Zhōngguórén", "Xī'ān", "xiān", "diǎnr", "nǎr", "nǚ'ér", "ciao", "molto")] == [3, 2, 1, 2, 2, 2, 0, 0]
    assert len(SYLLABLES) == 413 and not {"bong", "fi", "gi", "jang", "tü"} & SYLLABLES
    assert SHOWN_WRONG.search("non ") and not SHOWN_WRONG.search("si scrive ")
    wrong = "他是很高。|我昨天去了北京了。|我们是二个人。|我不有钱。|我没吃了。|也我去。|我明天见面他。|你去不去吗？|我比你很高。|我去北京明天。|我吃饭在家。|请把门关。|我喝茶还是咖啡。"
    right = "可是很好。|我学了两年汉语了。|十二点见。|我没钱了。|我也去。|我跟他见面。|我比你高。|我明天去北京。|把门关上。|这是红的。|手机没电了。|还是很冷。|二十二个人。"
    assert all(any(shapes(x)) for x in wrong.split("|")) and not [x for x in right.split("|") if any(shapes(x))]
    if not DATA.exists():
        return print("the dictionary is not built: only the rules were tested")
    d = Dictionary()
    for s, pron in RIGHT.items():
        found = [x for x in (*characters(d, s), *sentence(d, s, pron)) if x[0]]
        assert not found, (s, pron, found)
    for (s, pron), why in WRONG.items():
        found = [x for x in sentence(d, s, pron) if x[0]]
        assert any(why in " ".join(x[1:]) for x in found), (s, pron, found)
    for s, why in (("你們好", "们"), ("你好,我来", "，"), ("你好?", "？")):
        assert any(x[0] and why in x[2] for x in characters(d, s)), s
    sure = lambda line: [x[1:] for x in notes(d, line) if x[0]]
    for line in ("1. «你好 nǐ hǎo» è il saluto; 我 wǒ, 你 nǐ e 他 tā.", "«一本书», «两张票», «这件衣服» e «五口人»", "| 银行 | yínháng | banca |", "很暖和 nuǎnhuo «tiepido»", "non «一张书»",
                 "我, 你 e 他 wǒ, nǐ, tā", "«一家人», «一幅地图»", "| 这, 那 | zhè, nà |", "在 zài e non «zǎi»; 不是 bú shì è la negazione", "«得» ha tre letture: 得 de, 得 dé, 得 děi", "La forma tradizionale è 銀行."):
        assert not sure(line), (line, sure(line))
    for line, why in (("«一张书»", "本"), ("| 银行 | yínxíng | banca |", "yínháng"), ("«你好 ní hǎo»", "nǐ"), ("朋友 (péngyǒu)", "péngyou"), ("«這个»", "这"), ("一定 yīdìng", "yí")):
        assert any(why in x[1] for x in sure(line)), (line, sure(line))
    text = "title: 你好\ndialogue:\n- 我不[是]老师。\n  pron: Wǒ bù shì lǎoshī.\n  it: Non sono un insegnante.\nnotes.it:\n1. «不是 bù shì»"
    assert [(n, why) for n, ok, _, why in findings(d, text) if ok] == [(3, "here 不 is bú"), (7, "here 不 is bú")], list(findings(d, text))
    assert [level(d, w) for w in ("朋友", "中国人", "银行")] == [1, 1, 2]
    print("ok")


def main(args):
    if args[:1] == ["--build"]:
        return build(args[1])
    if args[:1] == ["--test"]:
        return test()
    d = Dictionary()
    if args[:1] == ["--say"]:
        return print("\n".join(say(d, w) for w in args[1:]))
    if args[:1] == ["--hsk"]:
        top = int(args[1]) if args[1:2] and args[1].isdigit() else 0
        return hsk(d, args[1 + bool(top):], top)
    unsure = args[:1] == ["--unknown"]
    bad, words, first = 0, Counter(), {}
    for f in args[unsure:]:
        for n, sure, said, why in findings(d, Path(f).read_text(encoding="utf-8")):
            if sure and not unsure:
                bad += 1
                print(f"{f}:{n}: {said} -> {why}")
            elif unsure and not sure:
                words[said, why] += 1
                first.setdefault((said, why), f"{f}:{n}")
    for (said, why), k in sorted(words.items(), key=lambda x: (x[0][1], x[0][0])):
        print(f"{said}\t{k}\t{first[said, why]}\t{why}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
