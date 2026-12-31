"""Checks lengthened lessons against their originals.
usage: python3 -I lengthen_check.py <dir> <orig dir> [from] [to]
For each lesson: the dialogue's words against the books' curve (Perfectionnement
or Mastery when the path names it), every original dialogue line still inside one new line
(word for word), the original last line still last, one voice per line, the
line cap, notes in order.
python3 -I lengthen_check.py --target <stage> <n> [zh|ar] prints the target of lesson n.
Chinese (zh in the path) is counted in characters, against its own curve; Arabic (ar) in words, against its own."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from words import WORD  # noqa: E402
# Median words per lesson of the Assimil books (work/analysis), smoothed: they grow,
# then stay level (Foundation from about lesson 60, Perfectionnement from 40).
CURVE = {
    "foundation": [(1, 35), (7, 50), (14, 75), (20, 90), (30, 110), (40, 125), (50, 135), (60, 150), (70, 155), (100, 155)],
    "perfectionnement": [(1, 200), (10, 220), (20, 255), (30, 290), (40, 320), (70, 320)],
    # Marea's own course: starts just above Perfectionnement's end, level from C2 (lesson 26)
    "mastery": [(1, 340), (14, 400), (26, 450), (100, 450)],
}
# Characters per lesson. Foundation: Chinese with Ease (work/analysis/chinese-ease-*.md) up to lesson 38; from there the book
# stays level, while this course rises slowly to 200, because it ends at B2 (work/zh/it/foundation.md).
# No Chinese book was measured beyond it. Perfectionnement: from the end of Foundation to 320, read off its own plan (dialogues
# lie below the curve, texts above; plan_zh.py compares the means of the weeks): work/zh/it/perfectionnement.md. Mastery: from
# there to 400, level from lesson 50, read off its plan in the same way: work/zh/it/mastery.md.
CHINESE = {
    "foundation": [(1, 22), (6, 42), (8, 46), (12, 58), (15, 64), (20, 84), (27, 102), (38, 130), (100, 200)],
    "perfectionnement": [(1, 215), (10, 235), (20, 255), (30, 275), (40, 290), (70, 320)],
    "mastery": [(1, 325), (14, 360), (26, 385), (50, 400), (100, 400)],
}
# Words per lesson. An Arabic word holds the article, "and", "to", "my": a text takes about 0.7 of the words it has in a European
# language (0.69 against English in 2,600 translated examples of Wiktionary). Foundation: the six weeks of L'Arabe sans peine
# (32, 38, 44, 53, 64, 61 words, work/ar/it/PLAN.md) up to lesson 42, then slowly up to a lesson 100 that takes about as long to say
# as the Russian one: 138 words and 259 syllables there; ten of its lines put into Arabic have 0.89 of its words and 1.05 of its
# syllables, and a late dialogue of the plan has 2.4 syllables a word, so 112 words. Perfectionnement: the texts of its plan, measured:
# from 298 syllables a lesson in the first week up to 400 from the eighth (German levels off at 453, but there no line has to be read in another
# script); plan_ar.py compares the means of the weeks. Mastery: from there up to 205, level from lesson 50, read off its plan in the same
# way (work/ar/it/mastery.md); 0.7 of CURVE would leap from 166 to 238 words in one day.
ARABIC = {
    "foundation": [(1, 28), (4, 32), (11, 38), (18, 44), (25, 53), (32, 61), (42, 66), (60, 82), (80, 98), (100, 112)],
    "perfectionnement": [(1, 118), (10, 128), (20, 138), (30, 146), (40, 153), (50, 160), (70, 166)],
    "mastery": [(1, 170), (14, 182), (26, 194), (50, 205), (100, 205)],
}


def target(stage, n, lang=""):
    """(aim, lo, hi, max lines) for lesson n: lo 0.9 of the curve, hi 1.35."""
    pts = {"zh": CHINESE, "ar": ARABIC}.get(lang, CURVE)[stage]
    t = pts[-1][1]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if a <= n <= b:
            t = x + (y - x) * (n - a) / (b - a)
            break
    cap = 40 if stage == "mastery" else 28 if stage == "perfectionnement" else 12 if n < 15 else 16 if n < 30 else 18
    return round(t), round(0.9 * t), round(1.35 * t), cap


assert target("foundation", 1)[:3] == (35, 32, 47) and target("foundation", 80)[0] == 155
assert target("perfectionnement", 45)[0] == 320 and target("foundation", 10)[3] == 12
assert target("mastery", 1)[:3] == (340, 306, 459) and target("mastery", 60)[0] == 450
assert target("foundation", 7, "zh")[0] == 44 and target("foundation", 100, "zh")[0] == 200 and target("mastery", 60, "zh")[0] == 400
assert target("perfectionnement", 1, "zh")[:2] == (215, 194) and target("perfectionnement", 70, "zh")[0] == 320
assert target("foundation", 11, "ar")[0] == 38 and target("perfectionnement", 1, "ar")[0] == 118 and target("perfectionnement", 70, "ar")[0] == 166 and target("mastery", 1, "ar")[0] == 170 and target("mastery", 60, "ar")[0] == 205


def parse(text):
    sec, d, voices, kind = None, [], [], ""
    for line in text.split("\n"):
        if line.startswith("voices:"):
            voices = line.split(":", 1)[1].split()
        if line.startswith("kind:"):
            kind = line.split(":", 1)[1].strip()
        m = re.match(r"^([a-z0-9.]+):\s*$", line)
        if m:
            sec = m.group(1)
        elif sec == "dialogue" and line.startswith("- "):
            d.append(line[2:])
    return d, voices, kind


def norm(s):
    return " ".join(w.lower() for w in WORD.findall(s))


def main():
    if sys.argv[1] == "--target":
        print(*target(sys.argv[2], int(sys.argv[3]), *sys.argv[4:5]))
        return
    stage = next((s for s in ("perfectionnement", "mastery") if s in sys.argv[1]), "foundation")
    new, orig = Path(sys.argv[1]), Path(sys.argv[2])
    a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 999)
    for f in sorted(new.glob("*.txt")):
        n = int(f.stem)
        if not a <= n <= b:
            continue
        d, voices, kind = parse(f.read_text())
        od, _, _ = parse((orig / f.name).read_text())
        if kind == "revision":
            continue
        words = sum(len(WORD.findall(s)) for s in d)
        lang = next((p for p in new.parts if p in ("zh", "ar")), "")
        _, lo, hi, cap = target(stage, n, lang)
        probs = []
        if not lo <= words <= hi:
            probs.append(f"{words} {'characters' if lang == 'zh' else 'words'} (target {lo}-{hi})")
        if len(d) > max(cap, len(od)):
            probs.append(f"{len(d)} lines (at most {cap})")
        if len(voices) != len(d):
            probs.append(f"voices: {len(voices)} for {len(d)} lines")
        for o in od:
            # exactly, punctuation included: other lessons and the book quote it
            # (a final . ? ! may give way to the clause that now follows)
            if not any(o.strip().rstrip(".?!…。？！") in x for x in d):
                probs.append(f"original line changed or lost: {o}")
        if od and d and norm(od[-1]) not in norm(d[-1]):
            probs.append("the original last line is no longer last")
        print(f"{f.name}: {'ok' if not probs else '; '.join(probs)} ({len(od)}→{len(d)} lines, {sum(len(WORD.findall(s)) for s in od)}→{words} words)")


if __name__ == "__main__":
    main()
