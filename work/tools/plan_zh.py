#!/usr/bin/env python3
"""Checks the Chinese plan of a course, and the lessons against it.
usage: python3 -I work/tools/plan_zh.py PLAN.md [FROM TO]       what is wrong in the plan's blocks, then a table: lines, characters, new characters
       python3 -I work/tools/plan_zh.py PLAN.md FILE...         each lesson file against its block; prints only faults
       python3 -I work/tools/plan_zh.py --test
Every block holds its whole dialogue, so the plan can be judged before a lesson exists: a form used before the lesson that brings it
(GRAMMAR, the path table in machine form), a new word that the block does not list, a length off the curve or shorter than the
lesson before, a last line said by the wrong voice, a measure word that no dictionary gives the noun. In perfectionnement.md, which
starts from the foundation.md beside it: PERF for GRAMMAR; the mean length of a week, not each lesson, never falls (dialogues are
shorter than texts); no title or line of Foundation comes back; no syllable the app's voice cannot say. mastery.md starts from both:
MASTERY; the same rules, at most 15 new characters in a lesson after week 3, and every ordinary lesson with its tasks and their models. In a lesson file: a
dialogue line, a title or a pinyin given by hand that is not the plan's, voices that do not alternate as the plan says, a form too early in an
exercise and, after Foundation, a word that no block up to there has; in Mastery a model answer that is not the plan's.
The table's patterns are few and cautious: they see 把 or 比, not a relative clause or a word order. Pinyin is check_zh.py's job."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_zh as zh  # noqa: E402
from lengthen_check import target  # noqa: E402
from words import WORD  # noqa: E402

H = zh.HAN
ANY = list("个杯碗瓶块斤份袋盒种位名批次")  # the general ones, containers and weights: a dictionary lists them for few nouns
# (first lesson, what, pattern): the lesson that brings it, or first shows it as a fixed phrase ("seen")
GRAMMAR = [
    (2, "什么", "什么"), (2, "A-not-A", rf"([{H}])不\1"), (3, "也", "也"), (4, "是", "是(?!不是)"), (4, "谁", "谁"), (5, "有", "有"), (5, "们", "们"),
    (6, "在", "在(?!见)"), (8, "去", "(?<!过)去(?!年)"), (8, "想", "想"), (8, "太", "太"), (10, "个", "个"), (11, "都", "都"), (12, "的", "的"),
    (12, "吧", "吧"), (12, "双", "双"), (13, "呢", "呢"), (13, "一点儿", "一点儿"), (11, "会", "会"), (15, "怎么", "怎么"),
    (12, "太……了", "太.{1,3}了"), (13, "sentence 了", "(?<!太.)(?<!太..)了(?=[。！？，……”]|$)"), (19, "了 after a verb", f"了(?=[{H}])(?![吗吧呢啊嘛没])"),
    (18, "什么时候", "时候"), (19, "没 + verb", "没(?!有|关系|事|电|什么)"), (20, "还是", "还是"), (20, "两", "两"), (22, "是……的", r"是.{0,8}(?:买|来|做|写|说|唱|学|认识|送|画|去)的(?=[。？！，]|$)"),
    (23, "用 before a verb", "用.{1,4}(?:吃|写|付|喝|说|做|打|画)"), (23, "给", "给"), (24, "跟", "跟"), (24, "可以", "可以"), (24, "就", "就(?!业)"),
    (25, "从", "从(?!来|前)"), (25, "往", "往(?!往)"), (25, "先……再", "先.{1,8}再"), (26, "过 after a verb", "(?<=[去来吃喝看听学做买用说写住见坐想试])过(?!去|来)"),
    (26, "快……了", "快(?:要)?.{1,4}了(?=[。！？，])"), (27, "得 of degree", "(?<![觉记值认懂显获取晓舍来])得(?=很|不|真|太|怎么样|这么|那么|非常|更|多好|多快)"),
    (29, "给 + person before the verb", "给.{1,4}(?:打|买|做|发|写|送|介绍|讲|拿|带|准备|照)"), (29, "有点儿", "有(?:一)?点儿"), (30, "还没", "还没"), (30, "已经", "已经"),
    (31, "因为, 所以", "因为|所以"), (32, "觉得", "觉得"), (32, "打算", "打算"), (33, "一样", "一样"), (34, "在 + verb", "正在|正(?=[听看吃])|在(?=听|看|吃|喝|做|说|写|睡|开会|洗|等|找|想|跳|唱|练)"),
    (36, "应该", "应该"), (36, "得 děi", "(?<=[你我他她们您])得(?=[多少早去走快先])"), (36, "能", "(?<!可)能"), (38, "如果, 要是", "如果|要是"), (39, "什么都", "(?:什么|谁|哪儿|怎么)[都也]"), (39, "一……也不", "一[点次个句天].{0,3}[都也][不没]"),
    (40, "的时候", "的时候"), (40, "一边", "一边"), (41, "result complement", "(?<=[吃喝写看做洗说听读买卖])完|找到|买到|听懂|看懂|(?<=[走打拿说听写住坐])错|(?<=[修洗做写])好了"),
    (45, "direction complement", "(?<=[进出上下])来|(?<=[进出上下回])去(?!年)"), (43, "让", "让"), (46, "借", "借"), (47, "着", "(?<!睡)(?<!接)着(?!急)"), (48, "potential", "(?:听|看|吃|买|找|拿|搬|喝|睡|做|走|起|记|受)[不得](?:懂|完|到|见|了(?!解)|起|动|着|住|清|下)"),
    (50, "才", "(?<!刚)才(?!能)"), (51, "一……就", "一[^。！？，]{1,4}就(?!是)"), (52, "更", "更"), (52, "感兴趣", "兴趣"), (53, "虽然", "虽然"), (53, "但是", "但(?:是|不)"), (54, "比", "(?<!相)(?<!评)比(?!较|赛|萨|如|例|分)"), (55, "没有……那么", "没有.{1,6}[这那]么"),
    (57, "最", "最(?!近|后|好)"), (57, "除了", "除了"), (58, "地 before a verb", f"[慢兴常真静心快细速]地(?=[{H}])"), (59, "离", "离(?!开|婚)"), (60, "越", "越(?!南)"),
    (61, "把", "(?<![一两三四五几这那])把(?!握)"), (65, "split verb", "(?:见|帮|结|理|吵|聊|游|跳)(?:了|过|个|一).{0,4}(?:面|忙|婚|发|架|天|泳|舞)"), (50, "连……都", "连(?!忙|续|接).{1,9}[都也]"), (68, "被", "被(?!子)"),
    (71, "不但", "不但|不仅"), (71, "而且", "而且"), (72, "只要", "只要(?=.{1,14}就)"), (73, "只有……才", "只有.{1,14}才"), (74, "起来, extended", "(?:看|听|说|想|笑|唱|哭|做|吃|闻|热闹|跑|响)起来"), (75, "下去, extended", "(?:说|跑|走|坚持|做|活|写|学|听)下去"),
    (78, "无论, 不管", "无论|(?<!都)不管|不论"), (79, "即使, 就算", "即使|就算|哪怕"), (80, "既然", "既然"), (81, "对……来说", "对.{1,8}来说"), (82, "什么……什么", r"(什么|谁|哪儿|怎么).{1,4}就.{0,4}\1"), (83, "非……不可", "非.{1,6}不可"), (83, "不得不", "不得不"),
    (83, "否则", "否则"), (85, "居然", "居然|竟然"), (74, "其实", "其实"), (85, "本来, 结果", "本来|结果"), (86, "不是……就是, 而是", "不是[^。！？]{1,14}(?:就是|而是)"), (86, "要么", "要么"), (87, "难道", "难道"), (88, "百分之", "百分之"), (89, "以为, 认为", "以为|认为"),
    (90, "由, 因此, 为了", "(?<!自)(?<!理)由(?!于)|因此|为了"), (92, "随着, 由于", "随着|由于"), (93, "于是, 此外", "于是|此外"), (94, "根据, 通过, 关于", "根据|通过|关于"), (95, "与, 而, 以及", "与|(?<![因然反])而(?!且|是)|以及"), (96, "宁可, 与其", "宁可|与其"),
]
PERF = [  # the same for Perfectionnement
    (2, "既……又……", "既(?!然).{1,12}[又也]"), (3, "呗", "呗"), (3, "着呢, very", "[冷热大小好多远长重]着呢"), (4, "于 after a verb", "[位建]于|闻名于"), (4, "以……闻名", "以.{1,8}闻名"), (4, "之一", "之一"),
    (6, "幸亏, 要不然", "幸亏|要不然"), (6, "好不容易", "好不容易"), (6, "差点儿没", "差点儿没"), (6, "白 + verb", "白[跑来去等忙]"), (8, "至于", "至于"), (8, "自从", "自从"),
    (10, "directions with another sense", "[答写]不上来|喘不过气|昏过去|[醒明白]过来"), (12, "把……当成", "当成"), (13, "何必", "何必"), (13, "有什么好……的", "有什么好.{1,3}的"), (15, "为……所", "为.{1,12}所"),
    (17, "万一, 除非, 一旦, 要不是", "万一|除非|一旦|要不是"), (18, "顺着, 沿着, 朝着, 靠着, 凭着", "[顺沿朝靠凭]着"), (19, "之所以", "之所以"), (19, "以便, 以免", "以便|以免"), (20, "偏偏, 明明, 毕竟, 动不动", "偏偏(?!钱)|明明|毕竟|动不动"),
    (23, "恨不得", "恨不得"), (24, "在……过程中, 方面", "过程中|在.{1,8}方面"), (24, "有所", "有所"), (25, "使, 令", "使(?!用)(?=.{1,8})|(?<!命)令"), (26, "占, 率", "占|率"),
    (29, "一来……二来", "一来[^，。]{0,8}，二来"), (31, "似乎, 恐怕, 仿佛, 未必, 不见得, 说不定", "似乎|恐怕|仿佛|未必|不见得|说不定"), (32, "以……为", "以.{1,8}为[名生]"), (32, "将 for 把", "(?<!现)将(?!来|近|成|会)"), (33, "曾", "(?<!不)曾"),
    (36, "the official verbs", "予以|加以|不予|特此|即日"), (40, "所 + verb", "所(?=发现|做的|看见的|说的)"), (43, "尽管, 固然, 哪怕", "尽管|固然|哪怕"), (43, "再……也……", "再(?!也).{1,3}也"), (44, "正要, 眼看", "正要|眼看"), (46, "则, 故, 即可", "(?<!原)(?<!规)(?<!否)则|(?<!事)故(?!事|乡|宫|意)|即可"), (47, "以求", "以求"),
    (50, "凡, 须, 不得, 严禁, 违者", "凡(?!是)|(?<!必)须|(?<![恨舍笑巴])不得(?!了|不|已)|严禁|违者"), (51, "一股, 一丝, 一番, 一通", "一[股丝番通]"), (55, "原则上", "原则上"), (57, "唯独, 看作", "唯独|看作"), (58, "来着, 罢了", "来着|罢了"), (60, "未免, 不无, 何尝, 无非, 并非, 不妨", "未免|不无|何尝|无非|并非|不妨"),
    (61, "无不, 先后", "无不|先后"), (62, "不由得, 巴不得, 忍不住, 懒得", "不由得|巴不得|忍不住|懒得"), (64, "除此之外", "除此之外"), (65, "诚然, 由此可见, 何况, 总而言之", "诚然|由此可见|何况|总而言之|退一步说|换句话说"),
]
MASTERY = [  # the same for Mastery
    (25, "看官, 且听下回分解", "看官|且听下回分解"), (38, "甲方, 乙方", "甲方|乙方"), (40, "诉称, 本院认为", "诉称|本院认为"), (41, "享年", "享年"), (57, "合着, 敢情", "合着(?!书)|敢情"), (66, "差强人意, 首当其冲", "差强人意|首当其冲"),
    (85, "乃, 吾", "乃(?!是|至)|吾"), (86, "余 = I, 矣, 若有所", "余(?=[夜翻喜倦自只甚起])|矣|若有所"), (87, "非……也, 何处", "非[^常但洲，。]{1,3}也|何处"), (89, "令尊, 家父, 犬子, 寒舍", "令尊|家父|犬子|寒舍|贵府|拙作"), (90, "何……之有", "何.之有"),
    (92, "检讨书", "检讨书"), (93, "节哀", "节哀"), (99, "兹证明, 务必", "兹证明|务必"),
]
TABLE = {"foundation": GRAMMAR, "perfectionnement": PERF, "mastery": MASTERY}
BEFORE = {"foundation": (), "perfectionnement": ("foundation",), "mastery": ("foundation", "perfectionnement")}
NAME = {"foundation": "Fondamenti", "perfectionnement": "Perfezionamento"}
UNSAID = ("xiong", "qiong", "jiong")  # the Chinese voice of the app has no such syllables


def blocks(text):
    """{number: {level, revision, lines, count, title, voices, dialogue, last, words, hand, all}} of the plan."""
    out = {}
    for part in re.split(r"(?m)^(?=### \d+ · )", text)[1:]:
        part = re.split(r"(?m)^## ", part)[0]
        m = re.match(r"### (\d+) · (\w\d) · (?:([\w' -]+) · )?(\d+) lines · ~(\d+) characters · (\S+) ", part)
        assert m, f"header not understood: {part[:90]}"
        field = dict(re.findall(r"(?m)^- (\w[\w -]*): (.*)$", part))
        out[int(m[1])] = {"level": m[2], "revision": m[3] == "revision", "lines": int(m[4]), "count": int(m[5]), "title": m[6],
                          "voices": field.get("Voices", ""), "dialogue": re.findall("«([^«»]*)»", field.get("Dialogue", "")),
                          "last": (re.findall("«([^«»]*)»", field.get("Last line", "")) or [""])[0], "words": field.get("Words", ""), "hand": field.get("Pinyin by hand", ""),
                          "models": re.findall("Model: «([^«»]*)»", field.get("Tasks", "")),
                          "all": "\n".join(v for k, v in field.items() if k not in ("Dialogue", "Tasks"))}
    return out


def earlier(path):
    """[(name, number, block)] of the courses before this one, from the plans beside it."""
    return [(NAME[s], n, b) for s in BEFORE[path.stem] for n, b in blocks(path.with_name(f"{s}.md").read_text(encoding="utf-8")).items()]


def voices(block):
    """The letters of `voices:` that the block asks for: [m f f m] letter by letter, or two in turn."""
    if listed := re.match(r"\[([fm ]+)\]", block["voices"]):
        return listed[1].split()
    pair = re.findall(r"\b[fm]\b", re.sub(r"\([^)]*\)", "", block["voices"]).split(":")[0])[:2]
    return [pair[i % len(pair)] for i in range(len(block["dialogue"]))] if pair else []


def early(n, text, table=GRAMMAR):
    """What a text of lesson n uses before the lesson that brings it."""
    return [f"{what} (lesson {first}): {text}" for first, what, rx in table if n < first and re.search(rx, text)]


def named(w, met, text):
    """Whether a word was met, or stands in the block, whole or in parts (吃火锅)."""
    return w in met or w in zh.NAMES or w in text or any(named(w[:k], met, text) and named(w[k:], met, text) for k in range(1, len(w)))


def size(lines):
    return sum(len(WORD.findall(s)) for s in lines)


def segments(d, lines):
    return [w for s in lines for run in re.findall(f"[{H}]+", s) for w in zh.segment(d, run)]


def learnt(d, b):
    """The words of a block: its dialogue's and those of its Words field."""
    return set(segments(d, b["dialogue"])) | set(re.findall(rf"([{H}]+) [^=;]* = ", b["words"]))


def check_plan(path, first, last):
    d, plan, stage = zh.Dictionary(), blocks(path.read_text(encoding="utf-8")), path.stem
    perf, mastery = stage != "foundation", stage == "mastery"
    met, met_words, before, rows, said, titles, weeks = set(), set(), 0, [], {}, {}, []
    for name, n, b in earlier(path):
        met |= {c for s in b["dialogue"] for c in s if zh.IS_HAN.match(c)}
        met_words |= learnt(d, b)
        said |= {s: f"{name} {n}" for s in b["dialogue"]}
        titles[b["title"]] = f"{name} {n}"
    for n in sorted(plan):
        b, bad = plan[n], []
        chars = {c for s in b["dialogue"] for c in s if zh.IS_HAN.match(c)}
        new, count = sorted(chars - met, key="".join(b["dialogue"]).index), size(b["dialogue"])
        words = segments(d, b["dialogue"])
        if (len(b["dialogue"]), count) != (b["lines"], b["count"]):
            bad.append(f"the header says {b['lines']} lines, {b['count']} characters: they are {len(b['dialogue'])}, {count}")
        if not b["dialogue"] or not b["last"].startswith(b["dialogue"][-1] + " "):
            bad.append(f"the last line is not the dialogue's: {b['last']}")
        if len(voices(b)) != len(b["dialogue"]):
            bad.append(f"voices not understood: {b['voices']}")
        ends = re.search(r"\b([fm]) ends", b["voices"])
        if ends and voices(b) and voices(b)[-1] != ends[1]:
            bad.append(f"{len(b['dialogue'])} lines: the last one falls to the other voice")
        aim, lo, hi, cap = target(stage, n, True)
        if not b["revision"]:
            if not lo <= count <= hi or len(b["dialogue"]) > cap:
                bad.append(f"{len(b['dialogue'])} lines, {count} characters: the curve asks {lo}-{hi}, at most {cap} lines")
            if not perf and count < before - 4:
                bad.append(f"{count} characters: shorter than the lesson before ({before})")
            before = max(before, count)
            weeks += [[]] * ((n + 6) // 7 - len(weeks))
            weeks[-1] = weeks[-1] + [count]
        elif perf and len(weeks) > 1 and sum(weeks[-1]) / len(weeks[-1]) < min(aim, sum(weeks[-2]) / len(weeks[-2])) - 3:  # a long week does not lift the curve
            bad.append(f"the week's lessons have {sum(weeks[-1]) // len(weeks[-1])} characters, those of the week before {sum(weeks[-2]) // len(weeks[-2])}")
        bad += [x for s in b["dialogue"] for x in early(n, s, TABLE[stage])]
        if perf:
            bad += [f"the voice cannot say {c}" for c in sorted(chars) if {s for s, _ in d.char(c)} & set(UNSAID)]
            if b["title"] != "复习" and b["title"] in titles:
                bad.append(f"the title of lesson {titles[b['title']]}")
            titles[b["title"]] = n
        if mastery:
            if n > 21 and len(new) > 15:
                bad.append(f"{len(new)} new characters: {''.join(new)}")
            if not b["models"]:
                bad.append("no task with its model")
            words += segments(d, b["models"])
        for w in dict.fromkeys(words):
            if not named(w, met_words, b["all"]) and not set(w) <= set("第" + zh.COUNT):
                bad.append(f"a new word the block does not name: {w}")
        for w, cl in re.findall(rf"([{H}]+) [^=;()]*\(([{H}、]+)\) = ", b["words"]):
            e = d.get(w)
            known = e.get("m", []) + e.get("M", [])
            bad += [f"{w} counted with {c}: the dictionaries have {'、'.join(known) or 'nothing'}" for c in cl.split("、") if known and c not in known + ANY and c + w not in zh.ALSO]
        for s in b["dialogue"]:
            if (len(s) > 5 or perf and s == b["dialogue"][-1]) and said.get(s, n) != n:
                bad.append(f"already in lesson {said[s]}: {s}")
            said.setdefault(s, n)
        if first <= n <= last:
            for x in bad:
                print(f"{n}: {x}")
            rows.append(f"{n:4}{'R' if b['revision'] else ' '}{len(b['dialogue']):3} lines {count:4} characters (aim {aim}) {len(new):3} new: {''.join(new)}")
        met |= chars
        met_words |= learnt(d, b)
    print("\n".join(rows))
    print(f"{len(met)} characters in {len(plan)} lessons")


def check_lessons(path, files):
    plan, bad, perf = blocks(path.read_text(encoding="utf-8")), 0, path.stem != "foundation"
    d, table = zh.Dictionary(), TABLE[path.stem]
    before = set().union(*(learnt(d, b) for _, _, b in earlier(path)))
    for f in files:
        lesson = Path(f).read_text(encoding="utf-8")
        n = int(re.search(r"(?m)^== (\d+)", lesson)[1])
        b, found = plan[n], []
        part, items = None, {}
        for line in lesson.split("\n"):
            if m := re.match(r"([a-z][\w.]*):", line):
                part = m[1]
            elif line.startswith("- "):
                items.setdefault(part, []).append(line[2:].strip())
        title = re.search(r"(?m)^title: (.*)", lesson)
        if not title or title[1].strip() != b["title"]:
            found.append(f"the plan's title is {b['title']}")
        mine = items.get("dialogue", [])
        for i in range(max(len(mine), len(b["dialogue"]))):
            a, p = (x[i] if i < len(x) else "(no line)" for x in (mine, b["dialogue"]))
            if a != p:
                found.append(f"dialogue line {i + 1}: {a} -> the plan has {p}")
        for han, pron in re.findall(rf"«([^«»{zh.LETTER}]+) ([^«»]+)»", b["hand"]):
            given = re.search(rf"(?m)^- {re.escape(han)}\n(?:  (?!pron:).*\n)*  pron: (.*)", lesson)
            if given and given[1].strip() != pron:
                found.append(f"pinyin of {han}: {given[1].strip()} -> the plan has {pron}")
        letters = re.search(r"(?m)^voices: (.*)", lesson)
        if not letters or letters[1].split() != voices(b):
            found.append("voices: the plan asks " + " ".join(voices(b)))
        if path.stem == "mastery" and items.get("tasks", []) != b["models"]:
            found.append("tasks: the model answers are not the plan's: " + " / ".join(m[:12] for m in b["models"]))
        found += [f"too early, {x}" for part in ("ex1", "ex2") for s in items.get(part, []) for x in early(n, re.sub(r"[\[\]]", "", s), table)]
        if perf:  # Foundation has progression.py for this
            met = before.union(*(learnt(d, plan[k]) for k in plan if k <= n))
            for w in dict.fromkeys(segments(d, [re.sub(r"[\[\]]", "", s) for part in ("ex1", "ex2") for s in items.get(part, [])])):
                if not named(w, met, "") and not set(w) <= set("第" + zh.COUNT):
                    found.append(f"a word of the exercises not met yet: {w}")
        for x in found:
            print(f"{f}: {x}")
        bad += len(found)
    return bad


def test():
    text = ("## Week 1\n\n### 1 · A1 · 2 lines · ~5 characters · 你好！ Nǐ hǎo! (Ciao!)\n- Voices: f (a neighbour) and m: m ends.\n"
            "- Dialogue: «你好！» «你好吗？»\n- Last line: «你好吗？ Nǐ hǎo ma?» = Come stai?\n- Words: 你 nǐ = tu; 好 hǎo = buono.\n\n## Week 2\n")
    b = blocks(text)[1]
    assert (b["dialogue"], b["last"], voices(b), b["title"]) == (["你好！", "你好吗？"], "你好吗？ Nǐ hǎo ma?", ["f", "m"], "你好！"), b
    c = blocks("### 22 · B2 · post · 3 lines · ~3 characters · 好 Hǎo (Bene)\n- Voices: [m m f]: a post\n- Dialogue: «好» «好» «好»\n")[22]
    assert voices(c) == ["m", "m", "f"] and not c["revision"], c
    c = blocks("### 1 · C1 · essay · 1 lines · ~1 characters · 好 Hǎo (Bene)\n- Dialogue: «好»\n- Tasks: 1 say it (rubric: «好 hǎo»). Model: «很好。»; 2 again (rubric: x). Model: «好吧。»\n")[1]
    assert c["models"] == ["很好。", "好吧。"], c
    assert early(5, "何必呢", PERF) and not early(13, "何必呢", PERF)
    assert early(1, "我也买") and early(1, "要不要") and not early(3, "我也买")
    print("ok")


if __name__ == "__main__":
    ARGS = sys.argv[1:]
    if ARGS[:1] == ["--test"]:
        test()
    elif len(ARGS) > 1 and not ARGS[1].isdigit():
        sys.exit(1 if check_lessons(Path(ARGS[0]), ARGS[1:]) else 0)
    else:
        a, b = (int(ARGS[1]), int(ARGS[2])) if len(ARGS) > 2 else (1, 999)
        check_plan(Path(ARGS[0]), a, b)
