# Italian→Chinese: the pipeline to v1.22.0

> **GO (user, 2026-12-25: "Vorrei fare ita a cinese, come ispirazione guarda la mail mandata a me stesso con il materiale … scaricalo sul PC e fai tutto")**: full auto through the three courses, their books and releases, as for German. After v1.22.0 stop and wait for the user's OK before a new pair.

A new target written from scratch for Italian speakers: Mandarin (Putonghua), simplified characters, pinyin on every item. Only the Italian base. Foundation → v1.21.1, Perfectionnement → v1.21.2, Mastery + cohesion audit → v1.22.0. The path is the German one: work/de/it/PLAN.md.

The book the user gave: Assimil "Chinese with Ease" (Philippe Kantor), book and audio, in /home/plugga404/Documents/VS_files/personal/data/marea-books/chinese (never in the repository). Only its structure is studied, by one agent, into work/analysis/chinese-ease-*.md; no text of it is copied, and no writer opens it.

## Setup

- A1 (Opus): dictionary, check_zh.py, pinyin tool, old drafts moved, headers, voices, tools' language lists. Prompt: work/zh/it/setup-a1-prompt.md.
- Analysis of the book (Opus): work/analysis/chinese-ease-*.md.
- B (Opus, 2026-12-25), A2 included: the key content/zh/pronunciation.md, registered in src/store.rs; the plan work/zh/it/foundation.md (100 blocks, the grammar path table at its top, **the whole Chinese dialogue in every block**: the weekly writer copies it and writes the rest); the brief work/zh/it/writer.md; the reviewer's rules work/zh/it/REVIEW.md; the models work/zh/it/foundation/001.txt and 002.txt; the runner config work/tools/addbase/zh-it.json. Changes to the tools:
  - work/tools/plan_zh.py (new): judges the plan (lengths, new characters, a form before its lesson, voices, measure words) and each lesson file against it (dialogue, title, voices, pinyin given by hand, forms too early in the exercises); `--test`. It is in the gate and in week.sh.
  - work/tools/check_zh.py: `--unknown` also prints the sentence shapes that are nearly always an Italian's Chinese (他是很高, 二个, 也我, 去北京明天, 请把门关 ...); the course's names; how it writes some words apart (zài jiā, jiù shì, bú yào, jǐ diǎn).
  - work/tools/pinyin_zh.py: a surname after 姓 with a capital, 一百万 yìbǎi wàn, a space before …… after a full stop, 了 joined after more verbs.
  - work/tools/lengthen_check.py: the curve of zh foundation (22 characters at lesson 1, 200 at lesson 100).
  - work/tools/addbase/week.sh: plan_zh.py for zh-*.
- C and D (Opus): the same for Perfectionnement and Mastery, each after the course before it.

## Decisions (coordinator, 2026-12-25, after the study of the book)

- Three lines, as in the book: characters, pinyin (`pron:`), Italian with the word-for-word sense. No figured line (`pron.it`): the app's check must not ask it of Chinese. The Italian key content/zh/pronunciation.md explains the pinyin, and `sounds.it:` keeps remarks on tones and sounds through the first weeks.
- Pinyin as the book writes it where the book is constant: 不 and 一 with the tone they are said with (bú yào, yí ge, yì běn, dì yī); two third tones together are not rewritten (nǐ hǎo), a note explains them; neutral tones without a mark; 儿 fused as -r (yìdiǎnr, zhèr), the character printed.
- Where the book varies (hyphens, joined or apart), the national standard GB/T 16159 decides, so that check_zh.py can judge: zhège, liǎng ge, kànguo, shì bu shì, kànbudǒng. No hyphens for grammar.
- 比, 把, 被, 着 come after lesson 49 in the book; the path of Foundation still has to reach B2 by lesson 100, as in the other languages.
- Every seventh lesson keeps Marea's form (a revision with its own dialogue and tables), though the book's revisions have none.
- Characters: read in every line, never asked in writing by hand; exercise 2 accepts characters. Radicals and look-alikes in notes and culture sections, a few at a time.

## To start Foundation

From /home/plugga404/Documents/VS_files/personal/projects/marea:

1. The working tree is clean and pushed (setup B committed), the build is current (the key is compiled in), the tools answer:

   ```
   git status --short
   cargo build --release --locked
   python3 -I work/tools/check_zh.py --test
   python3 -I work/tools/pinyin_zh.py --test
   python3 -I work/tools/plan_zh.py --test
   python3 -I work/tools/quote_zh.py --test
   python3 -I work/tools/check_zh.py work/zh/it/foundation.md
   ls ~/.local/share/marea-german/LanguageTool-6.6/languagetool-commandline.jar
   ```

   (--test of check_zh.py says so when the dictionary is not built: its header has the addresses, `--build` makes it.)

2. The weeks (15: 3–7, 8–14 ... 92–98, 99–100), in the background:

   ```
   nohup work/tools/addbase/resume.sh zh-it foundation &
   ```

   It is `python3 -I work/tools/addbase/run.py . work/tools/addbase/zh-it.json foundation` with its log in work/tools/logs/zh-it-foundation-runner.log. Resumable: the state is in work/tools/addbase/state-zh-it-foundation.json (absent until the first start). It commits and pushes each week that passes (lessons, brief and plan: the reviewer may correct a line of the plan) and stops at the first week that fails the gate twice.

3. To hear when a week is done: `work/tools/addbase/watch.sh zh-it-foundation zh-it.json`

## Foundation (to v1.21.1)

Done 2026-12-25: 100 lessons, the book (work/zh/it/book-prompt.md), v1.21.1. Tools written on the way: quote_zh.py (missing pinyin in notes and tables), table_zh.py (a table's example stands in the lesson it cites), joins_zh.py (one word, one spelling through the course). Setup C: work/zh/it/setup-c-prompt.md.

1. Per week: Haiku writes the new files from the plan's blocks; Sonnet reviews by REVIEW.md and adds "Rules added after week N" to writer.md; the gate: pinyin_zh.py `--write`, `marea --check` "ok, 1 lessons" for every file, check_zh.py and plan_zh.py print nothing, the Italian leak regex; one Sonnet fix if it fails; then commit and push.
2. The coordinator checks every week (work/HANDOFF.md, "My job each week"), starting from `work/tools/addbase/week.sh zh-it foundation N` (HSK=5 in front from week 9):
   - **every Chinese sentence of the exercises, notes and tables** for what no tool sees (REVIEW.md, point 2): order, 他 / 她, 得 for 的, the right one of two readings, whether a Chinese would say it. The review log must have the line with the count for each lesson;
   - a plan line changed by the reviewer (`git diff HEAD~1 -- work/zh/it/foundation.md`);
   - its lists: doubtful words and shapes, LanguageTool;
   - `python3 -I work/tools/progression.py . zh/it foundation 1 N`, `python3 -I work/tools/lengthen_check.py work/zh/it/foundation work/zh/it/foundation A B`, `python3 -I work/tools/extra_checks.py work/zh/it/foundation/*.txt`, `python3 work/tools/voices.py work/zh/it/foundation --check`;
   - the facts the plan marks "to check with a source" (`grep -n "to check with a source" work/zh/it/foundation.md`).
3. Merge: `python3 -I work/tools/merge_stage.py . zh foundation --from work/zh/it/foundation --write`, then `cargo test --release --locked`.
4. Book and release as for German (work/de/it/PLAN.md, "Foundation", 4 and 5).

## Perfectionnement (to v1.21.2)

Done 2026-12-26: 70 lessons (weeks of perf-writer.md, rules added after each), the book (work/zh/it/book-prompt-perfectionnement.md, without a word list: the app shows one only for Foundation), v1.21.2. joins_zh.py now takes several folders: a word is joined or apart in the same way in all the courses.

## Mastery (to v1.22.0)

Running since 2026-12-26: plan mastery.md, brief mastery-writer.md (with the rules carried over from Perfectionnement), review mastery-review.md, guard stage "zh-it mastery". To hear when a week is done: `work/tools/addbase/watch.sh zh-it-mastery zh-it.json`. Then the book, the cohesion audit of the three courses (work/de/it/cohesion-prompt.md is the model) and the release. A native reader is most needed for lessons 50–54, 58, 79, 81, 83, 86, 87, 90.
