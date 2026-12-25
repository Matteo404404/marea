#!/usr/bin/env python3
"""Checks the Chinese plan of a course, and the lessons against it.
usage: python3 -I work/tools/plan_zh.py PLAN.md [FROM TO]       what is wrong in the plan's blocks, then a table: lines, characters, new characters
       python3 -I work/tools/plan_zh.py PLAN.md FILE...         each lesson file against its block; prints only faults
       python3 -I work/tools/plan_zh.py --test
Every block holds its whole dialogue, so the plan can be judged before a lesson exists: a form used before the lesson that brings it
(GRAMMAR, the path table in machine form), a new word that the block does not list, a length off the curve or shorter than the
lesson before, a last line said by the wrong voice, a measure word that no dictionary gives the noun. In a lesson file: a
dialogue line, a title or a pinyin given by hand that is not the plan's, voices that do not alternate as the plan says, a form too early in an exercise.
The table's patterns are few and cautious: they see 把 or 比, not a relative clause or a word order. Pinyin is check_zh.py's job."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_zh as zh  # noqa: E402
from lengthen_check import target  # noqa: E402
from words import WORD  # noqa: E402

H = zh.HAN
ANY = list("个杯碗瓶块斤份袋盒种位")  # the general one, containers and weights: a dictionary lists them for few nouns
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


def blocks(text):
    """{number: {level, revision, lines, count, title, voices, dialogue, last, words, hand, all}} of the plan."""
    out = {}
    for part in re.split(r"(?m)^(?=### \d+ · )", text)[1:]:
        part = re.split(r"(?m)^## ", part)[0]
        m = re.match(r"### (\d+) · (\w\d) · (revision · )?(\d+) lines · ~(\d+) characters · (\S+) ", part)
        assert m, f"header not understood: {part[:90]}"
        field = dict(re.findall(r"(?m)^- (\w[\w -]*): (.*)$", part))
        out[int(m[1])] = {"level": m[2], "revision": bool(m[3]), "lines": int(m[4]), "count": int(m[5]), "title": m[6],
                          "voices": field.get("Voices", ""), "dialogue": re.findall("«([^«»]*)»", field.get("Dialogue", "")),
                          "last": (re.findall("«([^«»]*)»", field.get("Last line", "")) or [""])[0], "words": field.get("Words", ""), "hand": field.get("Pinyin by hand", ""),
                          "all": "\n".join(v for k, v in field.items() if k != "Dialogue")}
    return out


def voices(block):
    """The letters of `voices:` that the block asks for."""
    pair = re.findall(r"\b[fm]\b", re.sub(r"\([^)]*\)", "", block["voices"]).split(":")[0])[:2]
    return [pair[i % len(pair)] for i in range(len(block["dialogue"]))] if pair else []


def early(n, text):
    """What a text of lesson n uses before the lesson that brings it."""
    return [f"{what} (lesson {first}): {text}" for first, what, rx in GRAMMAR if n < first and re.search(rx, text)]


def named(w, met, text):
    """Whether a word was met, or stands in the block, whole or in parts (吃火锅)."""
    return w in met or w in zh.NAMES or w in text or any(named(w[:k], met, text) and named(w[k:], met, text) for k in range(1, len(w)))


def size(lines):
    return sum(len(WORD.findall(s)) for s in lines)


def check_plan(text, first, last):
    d, plan = zh.Dictionary(), blocks(text)
    met, met_words, before, rows, said = set(), set(), 0, [], {}
    for n in sorted(plan):
        b, bad = plan[n], []
        chars = {c for s in b["dialogue"] for c in s if zh.IS_HAN.match(c)}
        new, count = sorted(chars - met, key="".join(b["dialogue"]).index), size(b["dialogue"])
        words = [w for s in b["dialogue"] for run in re.findall(f"[{H}]+", s) for w in zh.segment(d, run)]
        if (len(b["dialogue"]), count) != (b["lines"], b["count"]):
            bad.append(f"the header says {b['lines']} lines, {b['count']} characters: they are {len(b['dialogue'])}, {count}")
        if not b["dialogue"] or not b["last"].startswith(b["dialogue"][-1] + " "):
            bad.append(f"the last line is not the dialogue's: {b['last']}")
        if len(voices(b)) != len(b["dialogue"]):
            bad.append(f"voices not understood: {b['voices']}")
        ends = re.search(r"\b([fm]) ends", b["voices"])
        if ends and voices(b) and voices(b)[-1] != ends[1]:
            bad.append(f"{len(b['dialogue'])} lines: the last one falls to the other voice")
        aim, lo, hi, cap = target("foundation", n, True)
        if not b["revision"]:
            if not lo <= count <= hi or len(b["dialogue"]) > cap:
                bad.append(f"{len(b['dialogue'])} lines, {count} characters: the curve asks {lo}-{hi}, at most {cap} lines")
            if count < before - 4:
                bad.append(f"{count} characters: shorter than the lesson before ({before})")
            before = max(before, count)
        bad += [x for s in b["dialogue"] for x in early(n, s)]
        for w in dict.fromkeys(words):
            if not named(w, met_words, b["all"]) and not set(w) <= set("第" + zh.COUNT):
                bad.append(f"a new word the block does not name: {w}")
        for w, cl in re.findall(rf"([{H}]+) [^=;()]*\(([{H}、]+)\) = ", b["words"]):
            e = d.get(w)
            known = e.get("m", []) + e.get("M", [])
            bad += [f"{w} counted with {c}: the dictionaries have {'、'.join(known) or 'nothing'}" for c in cl.split("、") if known and c not in known + ANY]
        for s in b["dialogue"]:
            if len(s) > 5 and s in said:
                bad.append(f"already in lesson {said[s]}: {s}")
            said.setdefault(s, n)
        if first <= n <= last:
            for x in bad:
                print(f"{n}: {x}")
            rows.append(f"{n:4}{'R' if b['revision'] else ' '}{len(b['dialogue']):3} lines {count:4} characters (aim {aim}) {len(new):3} new: {''.join(new)}")
        met |= chars
        met_words |= set(words) | set(re.findall(rf"([{H}]+) [^=;]* = ", b["words"]))
    print("\n".join(rows))
    print(f"{len(met)} characters in {len(plan)} lessons")


def check_lessons(text, files):
    plan, bad = blocks(text), 0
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
        found += [f"too early, {x}" for part in ("ex1", "ex2") for s in items.get(part, []) for x in early(n, re.sub(r"[\[\]]", "", s))]
        for x in found:
            print(f"{f}: {x}")
        bad += len(found)
    return bad


def test():
    text = ("## Week 1\n\n### 1 · A1 · 2 lines · ~5 characters · 你好！ Nǐ hǎo! (Ciao!)\n- Voices: f (a neighbour) and m: m ends.\n"
            "- Dialogue: «你好！» «你好吗？»\n- Last line: «你好吗？ Nǐ hǎo ma?» = Come stai?\n- Words: 你 nǐ = tu; 好 hǎo = buono.\n\n## Week 2\n")
    b = blocks(text)[1]
    assert (b["dialogue"], b["last"], voices(b), b["title"]) == (["你好！", "你好吗？"], "你好吗？ Nǐ hǎo ma?", ["f", "m"], "你好！"), b
    assert early(1, "我也买") and early(1, "要不要") and not early(3, "我也买")
    print("ok")


if __name__ == "__main__":
    ARGS = sys.argv[1:]
    if ARGS[:1] == ["--test"]:
        test()
    elif len(ARGS) > 1 and not ARGS[1].isdigit():
        sys.exit(1 if check_lessons(Path(ARGS[0]).read_text(encoding="utf-8"), ARGS[1:]) else 0)
    else:
        a, b = (int(ARGS[1]), int(ARGS[2])) if len(ARGS) > 2 else (1, 999)
        check_plan(Path(ARGS[0]).read_text(encoding="utf-8"), a, b)
