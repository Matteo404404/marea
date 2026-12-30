"""Grammar and spelling of a course, offline, with LanguageTool. Run it once per stage, before the release:
it found «о у́жине», «Бежи́» for «Беги́» and "un'ordine" in lessons that every reading had let through.

usage: python3 -I work/tools/lt_check.py LTDIR TARGET BASE STAGE...
       python3 -I work/tools/lt_check.py ~/lt/LanguageTool-6.6 ru it foundation perfectionnement mastery
       a STAGE may name some lessons only: foundation:22-28 (a week is much quicker than the stage)
LTDIR: https://languagetool.org/download/LanguageTool-stable.zip, unzipped (needs java).

Prints the grammar findings one per line, then the unknown words. Most are false alarms (names, slang,
spoken forms): read them all, correct only what is wrong.
# shortcut: target text inside the notes is not checked, it becomes "x"; the quotations are extra_checks.py's job."""
import bisect, collections, glob, json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

VARIANT = {"de": "de-DE", "zh": "zh-CN"}  # plain "de" has no spelling check
OFF = "UPPERCASE_SENTENCE_START,WHITESPACE_RULE,COMMA_PARENTHESIS_WHITESPACE,DOPPIE_VIRGOLETTE,RU_UNPAIRED_BRACKETS,GERMAN_WORD_REPEAT_BEGINNING_RULE"


def pieces(path, base):
    """(line number, is it target text, text) of every line a learner reads."""
    part = None
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip("\n")
        head = re.match(r"([a-z][\w.]*):", line)
        part = head[1] if head else part
        if line.startswith("- ") and part in ("dialogue", "ex1", "ex2", "tasks"):
            yield n, True, re.sub("[\u0301\u064c-\u0652\u0670\\[\\]]", "", line[2:])  # without stress marks and Arabic vowels, but -an
        elif m := re.match(rf"\s*(?:{base}|(?:title|task|rubric)\.{base}): (.*)", line):
            yield n, False, m[1]
        elif part in (f"notes.{base}", f"culture.{base}") and not head and not re.match(r"\|[-| ]+\|$", line):
            for cell in line.strip("|").split("|") if line.startswith("|") else [re.sub(r"^\d+\. ", "", line)]:
                cell = re.sub(r"«(?:[^«»]|«[^«»]*»)*»", '"x"', cell).replace("*", "").strip()
                if len(cell) > 12:
                    yield n, False, cell


def findings(ltdir, lang, rows):
    starts, at = [], 0
    for *_, text in rows:
        starts.append(at)
        at += len(text.encode("utf-16-le")) // 2 + 2  # LanguageTool counts UTF-16 units
    with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8") as f:
        f.write("\n\n".join(r[-1] for r in rows))
        f.flush()
        out = subprocess.run(["java", "-jar", f"{ltdir}/languagetool-commandline.jar", "-l", VARIANT.get(lang, lang), "--json",
                              "-c", "utf-8", "-d", OFF, f.name], capture_output=True, text=True)
    if '{"software"' not in out.stdout:
        sys.exit(f"LanguageTool failed: {out.stderr[-500:]}")
    for m in json.loads(out.stdout[out.stdout.index('{"software"'):])["matches"]:
        i = bisect.bisect_right(starts, m["offset"]) - 1
        path, n, text = rows[i]
        o = m["offset"] - starts[i]
        yield m["rule"]["id"], f"{path}:{n}", text[o:o + m["length"]], [r["value"] for r in m["replacements"][:2]], text, o


if __name__ == "__main__":
    ltdir, target, base, *stages = sys.argv[1:]
    for stage in stages:
        stage, _, span = stage.partition(":")
        first, last = map(int, span.split("-")) if span else (1, 999)
        files = [f for f in sorted(glob.glob(f"work/{target}/{base}/{stage}/[0-9]*.txt")) if first <= int(f[-7:-4]) <= last]
        rows = [(f, n, is_target, t) for f in files for n, is_target, t in pieces(f, base)]
        assert rows, f"no lessons in work/{target}/{base}/{stage}"
        run = lambda lang: list(findings(ltdir, lang, [(f, n, t) for f, n, tgt, t in rows if tgt == (lang == target)]))
        for lang, found in zip((target, base), ThreadPoolExecutor(2).map(run, (target, base))):  # two languages at once
            unknown = collections.Counter()
            for rule, where, word, better, text, o in found:
                if "MORFOLOGIK" in rule or "HUNSPELL" in rule or "SPELLER" in rule:
                    unknown[word] += 1
                else:
                    print(f"{where} [{rule}] «{word}» → {better} | …{text[max(0, o - 40):o + len(word) + 40]}…")
            print(f"{stage} {lang}: words not in the dictionary:", ", ".join(f"{w} {c}" for w, c in sorted(unknown.items())), "\n")
