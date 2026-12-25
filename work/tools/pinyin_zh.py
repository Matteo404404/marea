#!/usr/bin/env python3
"""Writes the pinyin of Chinese lessons from the characters.
usage: python3 -I pinyin_zh.py <lesson file>... [--write]
       python3 -I pinyin_zh.py --say "<中文句子>"
       python3 -I pinyin_zh.py --test

Fills the missing `pron:` lines of the dialogue and of both exercises (the format asks them there, not in tasks). Existing lines are
kept, so a hand correction survives. Without --write it prints what it would add.

The readings are the dictionaries' of check_zh.py (its docstring says how to build them), and so are the course's own choices:
TONE_CHANGES, NAMES, OK. A word is written together or apart as in the 2021 HSK list, else as in Wiktionary, else by GB/T 16159:
kànguo, péngyoumen, kànbudǒng, zhège, liǎng ge, dì yī, chī fàn; no hyphens but in idioms. A numeral in figures is spelled out.
A character with several readings is settled by its word, or by its neighbours when reading() of check_zh.py knows the pattern
(跑得很快 de, 我得走 děi). Otherwise nothing is guessed: the line is reported with the readings to choose from, and is written
by hand; check_zh.py then judges it. So is a line with what looks like a person's name that is not in NAMES."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_zh as zh  # noqa: E402

MARKS = {"，": ", ", "、": ", ", "。": ". ", "？": "? ", "！": "! ", "：": ": ", "；": "; ", "“": " “", "”": "” ", "《": " “", "》": "” ", "（": " (",
         "）": ") ", "…": "…", "—": "–", "·": " ", "-": "-", "‘": " ‘", "’": "’ ", "%": "%"}
DIGITS = "零〇一二两三四五六七八九"
NUMERAL = re.compile("[零〇一二两三四五六七八九十百千万亿]+")
NOT_NUMBERS = ("万一", "千万", "一一")
TITLES = "先生|小姐|女士|太太|老师|经理|医生|大夫|师傅|教授|同学|阿姨|叔叔|总|大妈|大爷|大娘|奶奶|爷爷|姑娘|编辑|导演|记者|司机|律师"
SURNAMES = "王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾萧田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤"
TWO_WAYS = set("还给 都会 大都 一行 得了 不得 没收 同行 好学 正当 朝阳 重读 教学 看中 空地 着手 本行 地带".split())  # huángěi, or hái gěi
RESULT = "完懂掉错住坏饱满"  # after a verb of one syllable: chīwán


def figures(d, text):
    """The text with its numbers in characters: 3点 三点, 2个 两个, 2026年 二零二六年."""
    def spell(m):
        n, after = m[0], text[m.end():m.end() + 1]
        if len(n) == 4 and after == "年" or len(n) > 6 or n[0] == "0" and len(n) > 1:
            return "".join(zh.number(int(c)) for c in n)
        return "两" if n == "2" and after not in tuple("月号日楼路") and (after == "点" or "classifier" in d.kinds(after)) else zh.number(int(n))
    return re.sub(r"(?<![\d.:,])\d+(?![\d.:,]*\d)", spell, text)


def choose(d, w):
    """The word's reading, decoded, or None when the dictionaries give several that differ in more than a neutral tone."""
    readings = d.readings(w)
    if not readings or w in TWO_WAYS:
        return None
    plain = lambda r: [(s.lower(), t) for s, t, *_ in r]
    first = [r for k, r in readings if k == readings[0][0]]
    common = [r for r in first if not any(s == "zhei" or s == "nei" and c in "那哪" for c, (s, *_) in zip(w, r))]  # zhè beside zhèi
    best = [r for i, r in enumerate(common or first) if plain(r) not in map(plain, (common or first)[:i])]
    levels = d.get(w).get("H", [])
    if readings[0][0] == "h" and len(best) > 1 and len(levels) == len(best) and sorted(levels)[1] - min(levels) > 2:
        best = [best[levels.index(min(levels))]]  # jiéguǒ, a result (level 2), not jiēguǒ, to bear fruit (7)
    if len(best) > 1:  # the reading that the other sources have too, first the one with the neutral tone
        others = [plain(r) for k, r in readings if k != readings[0][0]]
        same = [r for r in best if plain(r) in others] or best
        if len({tuple(s for s, _ in plain(r)) for r in same}) > 1 or any(len({r[i][1] for r in same} - {5}) > 1 for i in range(len(w))):
            return None
        best = sorted(same, key=lambda r: -sum(t == 5 for _, t, *_ in r))
        if readings[0][0] == "h" and len(same) > 1:
            return None  # 过去 guòqù, guòqu: two words of the list
    r = best[0]
    ours = [x for k, x in readings if k == "c"]
    if readings[0][0] == "w" and ours and not zh.fits(w, plain(r), [("c", x) for x in ours], True):
        return None  # Wiktionary and CC-CEDICT differ: 切成
    # xué·shēng: whether the tone that may go is written is CC-CEDICT's choice
    light = [x for k, x in readings if k == "c" and len(x) == len(r) and all(a[0].lower() == b[0].lower() and (a[1] == b[1] or a[1] == 5 and b[3]) for a, b in zip(x, r))]
    small = [r[0][0][0].islower() for k, r in readings if k == "c"]
    capital = r[0][0][0].isupper() if readings[0][0] in "oh" or not small else not any(small) and not re.match("星期|周|礼拜|.*月$", w)
    if re.fullmatch("[上下进出回过起开][来去]", w) and len(best) == 1:
        light = [[*r[:1], (*r[1][:1], 5)]]  # chūqu, huílai: the usual way, though CC-CEDICT varies
        r = [r[0], (*r[1][:3], True)]
    return [(s.capitalize() if i == 0 and capital else s if i else s.lower(), light[0][i][1] if may and light else t, gap, may) for i, (s, t, gap, may) in enumerate(r)]


def cut(d, clause):
    """The words of a clause; a numeral of several characters is one, a phrase of common words is its words (很多, 喝茶, 一次, 小王)."""
    out, at = [], 0
    for m in NUMERAL.finditer(clause):
        w, before = m[0], clause[:m.start()][-1:]
        if before != "第" and (len(w) < 2 or w in NOT_NUMBERS or before and before in "统唯专单乱" or w[0] in "百千万亿"):
            continue
        if before == "第":
            out += zh.segment(d, clause[at:m.start() - 1]) + ["第"]
        else:
            out += zh.segment(d, clause[at:m.start()])
        out, at = out + [w], m.end()
    words = []
    for w in out + zh.segment(d, clause[at:]):
        e, kinds = d.get(w), d.kinds(w)
        before = words[-1][-1] if words else ""
        if w == "个人" and before and before in zh.COUNT or len(w) == 2 and w[0] == "不" and w[1] == before:  # yí ge rén, yào bu yào
            words += w
            continue
        if w == "年前" and before and before in zh.COUNT + "多几" or w == "的话" and (not clause.endswith("的话") or re.search("(?:说|讲|听|写|问)(?:过|完|出来)?$", "".join(words))):
            words += [w[0], w[1]]  # 三百年前 sānbǎi nián qián; 他说的话 tā shuō de huà
            continue
        if w in ("来", "去") and re.fullmatch(".得[上下进出回过起]", words[-1] if words else ""):  # 看得出 来: put together below, kàndechūlai
            v = words.pop()
            words += [v[0], v[1], v[2] + w]
            continue
        if len(w) < 2 or NUMERAL.fullmatch(w) or e.get("h") or "o" in e:
            if len(w) == 1 and words and len(words[-1]) == 1 and d.kinds(words[-1] + w) == {"name"}:
                w = words.pop() + w  # 马 可: Mǎkě
            words.append(w)
            continue
        if re.fullmatch(r"(.)不\1", w):  # hǎo bu hǎo
            words += w
            continue
        parts = zh.segment(d, w, len(w) - 1)
        measure = len(w) == 2 and (w[0] in zh.COUNT and "classifier" in d.kinds(w[1]) or "classifier" in d.kinds(w[0]) and words and words[-1][-1] in zh.COUNT + "这那哪每")
        person = len(w) == 2 and w[0] in "小老" and "surname" in d.kinds(w[1])
        phrase = kinds and not kinds & {"noun", "name", "pron"} and all(d.get(p).get("h") or "o" in d.get(p) for p in parts) and not (
            re.fullmatch(".[不得].+", w) or w[0] == w[-1] or len(w) == 2 and w[1] in "完到见懂掉错住清好成走开出进起上下回过给" and "verb" in kinds)
        words += parts if measure or person or phrase or w[0] == "不" and len(w) == 2 else [w]
    return words


def numeral(w):
    """The breaks in a numeral: 二十三 èrshísān, 三百五十 sānbǎi wǔshí, 一九九八 yī jiǔ jiǔ bā."""
    if not re.search("[十百千万亿]", w):
        return [" "] * len(w)
    # 一百万 yībǎi wàn, but 十万 shíwàn, 三万 sānwàn (GB/T 16159)
    return ["" if not i or c in "十百千" or c in "万亿" and re.search("(?:^|亿)[^百千万亿]$", w[:i]) or c not in "万亿" and w[i - 1] == "十" else " " for i, c in enumerate(w)]


def clause_pinyin(d, clause, problems):
    """[(letters, tone, what comes before, capital)] for a run of characters without punctuation."""
    words, out, chars = cut(d, clause), [], ""
    for n, w in enumerate(words):
        left, right = words[:n], words[n + 1:]
        prev, start = left[-1] if left else "", len(out)
        verb = bool(d.kinds(prev) & {"verb", "adj", "to"})
        if len(w) > 1 and NUMERAL.fullmatch(w) and w not in NOT_NUMBERS:
            for gap, c in zip(numeral(w), w):
                s, t = zh.plain("líng" if c == "〇" else zh.show([d.readings(c)[0][1][0]]))
                out.append([s, t, gap or ("" if len(out) > start else " "), False])
        elif len(w) > 1:
            r = choose(d, w)
            if r is None:
                problems.append(f"{w}: " + (" or ".join(dict.fromkeys(zh.show(r) for _, r in d.readings(w))) or "not in the dictionary"))
                r = [("_", 5, "", False)] * len(w)
            out += [[s.lower(), t, {"?": "", "+": "", "|": ""}.get(gap, gap), s[0].isupper()] for s, t, gap, _ in r]
        elif w == "儿" and prev:
            out.append(["r", 5, "", False])
        else:
            right_one, _ = zh.reading(d, left, w, right)
            surname = w in SURNAMES
            named = surname and (re.match(TITLES, "".join(right)) or prev == "姓" or prev in ("小", "老") and not (right and len(right[0]) == 1 and d.get(w).get("h")))
            if surname and not named and (not d.get(w).get("h") or right and len(right[0]) == 1 and not d.get(right[0]).get("h") and right[0] != "儿"):
                problems.append(f"{w}{''.join(right[:1])}: a name? then it goes in NAMES of check_zh.py")
            if named:
                right_one = next((r for r in d.get(w).get("c", []) if r[0].isupper()), right_one)
                if prev in ("小", "老"):
                    out[-1][3] = True
            if not right_one:
                problems.append(f"{''.join(left[-2:])}{w}{''.join(right[:2])}: {w} is " + (" or ".join(dict.fromkeys(zh.show(r) for _, r in d.readings(w))) or "not in the dictionary"))
                right_one = "_5"
            out.append([right_one[:-1].lower(), int(right_one[-1]), "", bool(named)])
        # joined to the word before, or apart
        apart = " "
        if w in "着过们" and out[-1][1] == 5 and prev or w == "儿" and prev:
            apart = ""
        elif w == "了" and verb and right and right[0] not in tuple("吗呢吧啊呀嘛"):
            apart = ""
        elif w in RESULT and len(prev) == 1 and verb:
            apart = ""
        elif len(w) == 1 and w == prev and d.kinds(w) & {"verb", "to"}:  # 找找 zhǎozhao
            apart, out[-1][1] = "", 5
        elif w in ("人", "语") and "name" in d.kinds(prev) and out[start - len(prev)][3]:  # Měiguórén
            apart = ""
        elif w == "月" and NUMERAL.fullmatch(prev + "十"):
            apart = ""
        out[start][2] = apart
        chars += w
    tones = [t for _, t, *_ in out]
    at = 0
    for n, w in enumerate(words):
        for i, c in enumerate(w):
            k = at + i
            if c in "不一" and out[k][0] in ("bu", "yi") and (out[k][1] != 5 or c == "一" and words[n] != "一" and w[i - 1:i] != w[i + 1:i + 2]):
                then = words[n + 1] if i == len(w) - 1 and n + 1 < len(words) else ""
                out[k][1] = zh.said_tone(d, chars, tones, k, 0, len(chars), w, i, then)[0][0]
                if c == "不" and out[k][1] == 5 and 0 < k < len(chars) - 1 and chars[k - 1] != chars[k + 1] and chars[k - 2:k] != chars[k + 1:k + 3] and chars[k + 1:k + 3] != "清楚":
                    out[k][2] = out[k + 1][2] = ""  # kànbudǒng, but shì bu shì
            if c == "得" and w[0] == "得" and out[k][0] == "de" and 0 < k < len(chars) - 1 and (words[n + 1:n + 2] == [chars[k + 1]] and chars[k + 1] in RESULT + "见到动" or re.fullmatch("[上下进出回过起][来去]", "".join(words[n + 1:n + 2]))) and len(words[n - 1]) == 1 and "verb" in d.kinds(words[n - 1]):
                out[k][1], out[k][2], out[k + 1][2] = 5, "", ""  # chīdewán, tīngdejiàn, but chàng de hǎo
        at += len(w)
    return out


def pinyin(d, text):
    """(the pinyin of a sentence, the problems that a person must settle)."""
    text, problems, out = figures(d, re.sub(r"[\[\]]", "", text)), [], ""
    for piece in re.findall(rf"[{zh.HAN}〇]+|[{zh.LETTER}]+|\d+|.", text):
        if not zh.IS_HAN.match(piece):
            if piece.isdigit() or piece not in MARKS and not piece.strip().isalpha() and piece != " ":
                problems.append(f"{piece}: how is it read?")
            out += MARKS.get(piece, f" {piece} " if piece.isalpha() else piece)
            continue
        for s, tone, gap, capital in clause_pinyin(d, piece, problems):
            s = zh.mark(s, tone) if s != "_" else s
            out += (gap if gap or not s[0] in "aāáǎàeēéěèoōóǒò" else "'") + (s.capitalize() if capital else s)
    out = re.sub(r" +", " ", out)
    out = re.sub(r" (?=[,.?!:;…”)’%])|(?<=[“(‘]) ", "", out).strip()
    out = re.sub(r"(?<=[.?!])(?=…)", " ", out)  # 我看看。……是: kànkan. …… Shì
    return re.sub(rf"(^[“(‘]?|[.?!…][”)’]? [“(‘]?|: “)([{zh.LETTER}])", lambda m: m[1] + m[2].upper(), out), problems


def fill(d, path, write):
    lines = Path(path).read_text(encoding="utf-8").split("\n")
    out, part, lesson, added, bad = [], None, 0, 0, 0
    for n, line in enumerate(lines):
        out.append(line)
        lesson = int(m[1]) if (m := re.match(r"== (\d+)", line)) else lesson
        part = m[1] if (m := re.match(r"([a-z][\w.]*):", line)) else part
        if not line.startswith("- ") or part not in ("dialogue", "ex1", "ex2"):
            continue
        block = []
        for below in lines[n + 1:]:
            if not below.startswith("  "):
                break
            block.append(below.strip())
        if any(b.startswith("pron:") for b in block):
            continue
        pron, problems = pinyin(d, line[2:])
        if problems:
            bad += 1
            print(f"{path}:{n + 1}: lesson {lesson}: {'; '.join(problems)}\n    {line[2:]}\n    {pron}")
        else:
            out.append(f"  pron: {pron}")
            added += 1
    if write:
        Path(path).write_text("\n".join(out), encoding="utf-8")
    print(f"{path}: {added} lines {'added' if write else 'to add'}" + (f", {bad} lines to write by hand" if bad else ""))
    if not write:
        print("\n".join(out))
    return bad == 0


CASES = {
    "你好！我叫马可。": "Nǐ hǎo! Wǒ jiào Mǎkě.", "你是美国人吗？不是，我是意大利人。": "Nǐ shì Měiguórén ma? Bú shì, wǒ shì Yìdàlìrén.",
    "他跑得很快，我得走了。": "Tā pǎo de hěn kuài, wǒ děi zǒu le.", "这个多少钱？两块五。": "Zhège duōshao qián? Liǎng kuài wǔ.",
    "我想不起来，也听不清楚。": "Wǒ xiǎngbuqǐlai, yě tīng bu qīngchu.", "问问他吧。": "Wènwen tā ba.",
    "谁都看得出来！": "Shéi dōu kàndechūlai!",
    "咱们吃得完吗？": "Zánmen chīdewán ma?", "你没弄坏我的锁吧？": "Nǐ méi nònghuài wǒ de suǒ ba?", "你看得懂看不懂？": "Nǐ kàndedǒng kànbudǒng?", "她喜欢不喜欢喝茶？要不要？好不好？": "Tā xǐhuan bu xǐhuan hē chá? Yào bu yào? Hǎo bu hǎo?", "我在2026年3月12号去过北京。": "Wǒ zài èr líng èr liù nián sānyuè shí'èr hào qùguo Běijīng.",
    "第一次、第二十一课。": "Dì yī cì, dì èrshíyī kè.", "王先生，小王来了。": "Wáng xiānsheng, Xiǎo Wáng lái le.", "我想看看那本书。": "Wǒ xiǎng kànkan nà běn shū.",
    "我吃完饭了，你呢？": "Wǒ chīwán fàn le, nǐ ne?", "西安很远，女儿不想去。": "Xī'ān hěn yuǎn, nǚ'ér bù xiǎng qù.", "她说：“你试试一下。”": "Tā shuō: “Nǐ shìshi yíxià.”",
    "一百个人，一千块，三百五十块。": "Yìbǎi ge rén, yìqiān kuài, sānbǎi wǔshí kuài.", "我睡着了。": "Wǒ shuìzháo le.", "外面下着大雨。": "Wàimiàn xiàzhe dàyǔ.",
    "四百年前，他没说出来的话。": "Sìbǎi nián qián, tā méi shuō chūlai de huà.", "要是你有时间的话，就来吧。": "Yàoshi nǐ yǒu shíjiān dehuà, jiù lái ba.",
    "一个月一次，星期一去。": "Yí ge yuè yí cì, xīngqīyī qù.", "万一下雨，怎么办？": "Wànyī xià yǔ, zěnme bàn?", "不客气，对不起！": "Bú kèqi, duìbuqǐ!", "孩子们都去吃饭。": "Háizimen dōu qù chī fàn.",
    "我[不]喝[咖啡]。": "Wǒ bù hē kāfēi.", "他有2个孩子。": "Tā yǒu liǎng ge háizi.", "你有一点儿累。": "Nǐ yǒuyìdiǎnr lèi."}
ASKED = {"还书还是借书？": "还 is", "我叫王丽。": "a name?", "这是还给你的。": "还给", "他重看了。": "重 is", "啊，是你！": "啊 is", "电话是8:30。": "how is it read"}


def selfcheck():
    """The sentences above, their pinyin judged by check_zh.py too; and what the characters do not settle is asked, not guessed."""
    d, bad = zh.Dictionary(), 0
    for s, want in CASES.items():
        got, problems = pinyin(d, s)
        found = [x for x in zh.sentence(d, figures(d, re.sub(r"[\[\]]", "", s)), want) if x[0]]
        if got != want or problems or found:
            bad += 1
            print(f"{s} gives {got!r} {problems} {found}, expected {want!r}")
    for s, why in ASKED.items():
        problems = pinyin(d, s)[1]
        if not any(why in p for p in problems):
            bad += 1
            print(f"{s} gives {problems}, expected {why!r}")
    print(f"selfcheck: {len(CASES) + len(ASKED) - bad} of {len(CASES) + len(ASKED)} pass")
    return not bad


if __name__ == "__main__":
    if "--test" in sys.argv:
        sys.exit(0 if selfcheck() else 1)
    d = zh.Dictionary()
    if "--say" in sys.argv:
        ok = True
        for s in sys.argv[sys.argv.index("--say") + 1:]:
            text, problems = pinyin(d, s)
            print(text)
            for p in problems:
                ok = False
                print(p, file=sys.stderr)
        sys.exit(0 if ok else 1)
    sys.exit(0 if all([fill(d, p, "--write" in sys.argv) for p in sys.argv[1:] if not p.startswith("--")]) else 1)
