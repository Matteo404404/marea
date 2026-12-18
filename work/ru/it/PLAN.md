# Italian→Russian: the pipeline to v1.20.0

A new target written from scratch for Italian speakers (user, 2026-12-17:
"fallo fino a 1.20", full auto). The course has only the Italian base: no
English or Spanish side, now or in this run. Foundation → v1.19.1,
Perfectionnement → v1.19.2, Mastery + cohesion audit → v1.20.0.

## Setup (done)

- A (Opus): the stress convention (content/FORMAT.md, "Russian"; the app
  strips the marks for the voice and for answers), the key
  content/ru/pronunciation.md (Italian section), work/tools/figure_ru.py
  (`FILES --write`, `--say`, `--test`), content/ru/*.txt, registration.
- B (Opus, 2026-12-17): the plan work/ru/it/foundation.md (100 blocks, the
  grammar path table at its top), the brief work/ru/it/writer.md, the
  reviewer's rules work/ru/it/REVIEW.md, the models
  work/ru/it/foundation/001.txt and 002.txt (`marea --check`: ok), the
  runner config work/tools/addbase/ru-it.json. Tool changes:
  work/tools/addbase/run.py checks the leak regex also in the free-text
  sections (notes.it, sounds.it, culture.it, aside.it), not only in keyed
  lines; work/tools/first_seen.py ignores stress marks.

## Foundation (to v1.19.1)

1. Commit setup B (work/ru/it/, ru-it.json, run.py, first_seen.py).
2. Weeks: `python3 -I work/tools/addbase/run.py . work/tools/addbase/ru-it.json foundation`
   (15 weeks: 3–7, 8–14 ... 92–98, 99–100). Per week: Haiku writes the
   new files from the plan's blocks, Sonnet reviews by REVIEW.md and adds
   "Rules added after week N" to writer.md, the gate (figure_ru.py
   `--write`, no removed tracked lines, `marea --check` "ok, 1 lessons" for
   every file, the Italian leak regex), one Sonnet fix if it fails, then
   commit and push. Resumable; state in
   work/tools/addbase/state-ru-it-foundation.json, logs in
   work/tools/logs/. Timed resume: work/tools/addbase/resume.sh ru-it
   foundation.
3. The coordinator checks every week (work/HANDOFF.md, "My job each
   week"): stress spot checks against a dictionary, voices against the
   past tenses, `progression.py . ru/it foundation 1 N`,
   `lengthen_check.py work/ru/it/foundation work/ru/it/foundation A B`, the
   revision lesson a new scene.
4. Merge: `python3 -I work/tools/merge_stage.py . ru foundation --from work/ru/it/foundation --write`,
   then `cargo test --release --locked`.
5. Book: content/ru/appendix-foundation.it.txt by Opus after the merge
   (`python3 -I work/tools/appendix_draft.py . ru/it foundation work/ru/it/appendix-foundation`
   for forms.tsv and grammar.tsv; model content/nl/appendix-foundation.it.txt;
   registered in BUILTIN in src/appendix.rs; must pass
   builtin_appendices_match_their_lessons; every table example checked
   against its lesson).
6. Release v1.19.1 (work/HANDOFF.md, "Release steps").

## Perfectionnement (to v1.19.2)

Setup C (Opus, 2026-12-18), planned from the finished Foundation:
- work/ru/it/perfectionnement.md: the plan of the 70 lessons (B2 1–45, C1
  46–70): rules from our notes on the Assimil Perfectionnement books, the
  thread table of the language path, one block per lesson (kind, items,
  words from the curve, text and last line, Language step with its
  Foundation lessons, notes), revision sections every 7th lesson, asides
  in 35 and 49.
- work/ru/it/perf-writer.md: the writer's brief. It makes the writer read
  writer.md (its stress, script and shared rules and every weekly rule
  apply) and says what changes: no pron.it, sounds or culture, no
  figure_ru.py, length by `lengthen_check.py work/ru/it/perfectionnement
  work/ru/it/perfectionnement N N` (the Perfectionnement curve, 200 → 320
  words), a stress-check one-liner, and a section "For the reviewer" (the
  changes to REVIEW.md; weekly rules are appended to perf-writer.md).
- The model work/ru/it/perfectionnement/001.txt (word lesson «Идти́»;
  `marea --check`: ok, 1 lessons; lengthen_check ok, 190 words).
- work/tools/addbase/ru-it.json, stage "perfectionnement": weeks 2–7,
  8–14 ... 64–70, figure "" (no figured lines), writer / review / fix
  prompts with the same fill() placeholders as the foundation stage.

Steps:
1. Commit setup C (work/ru/it/perfectionnement.md, perf-writer.md,
   perfectionnement/001.txt, PLAN.md, ru-it.json).
2. Weeks: `python3 -I work/tools/addbase/run.py . work/tools/addbase/ru-it.json perfectionnement`
   (10 weeks). Per week: Haiku writes, Sonnet reviews by REVIEW.md with
   perf-writer.md's changes and appends "Rules added after week N" to
   perf-writer.md, the gate (no removed tracked lines, `marea --check`
   clean, the Italian leak regex), one Sonnet fix, commit and push. State
   in work/tools/addbase/state-ru-it-perfectionnement.json.
3. The coordinator checks every week: stress spot checks, the stress-check
   one-liner of perf-writer.md on the week's files, voices against the
   past tenses, `lengthen_check.py work/ru/it/perfectionnement
   work/ru/it/perfectionnement A B`, `extra_checks.py` on all the files,
   the facts of portraits and figures against the plan, idioms real and in
   their real sense.
4. Merge: `python3 -I work/tools/merge_stage.py . ru perfectionnement --from work/ru/it/perfectionnement --write`,
   then `cargo test --release --locked`.
5. Book: content/ru/appendix-perfectionnement.it.txt (intro, grammar,
   index, phrases of the word lessons; model
   content/nl/appendix-perfectionnement.it.txt), registered in src/appendix.rs.
6. Release v1.19.2.

## Mastery (to v1.20.0)

Planned only after Perfectionnement is merged: work/ru/it/mastery.md and
mastery-writer.md (100 lessons, C1→C2), a model and a stage in
ru-it.json; the same weekly loop, merge, book
(content/ru/appendix-mastery.it.txt), release. After Mastery, a Sonnet
cohesion audit of the three courses (cross-course references, one term per
grammar point, pointers back to Foundation), then v1.20.0.
