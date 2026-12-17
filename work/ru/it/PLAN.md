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

## Perfectionnement (to v1.19.2) and Mastery (to v1.20.0)

Planned only after Foundation is merged, by a later run that reads the
finished Foundation and its book: work/ru/it/perfectionnement.md and
perf-writer.md (70 lessons, B2→C1), then work/ru/it/mastery.md and
mastery-writer.md (100 lessons, C1→C2), each with models and a stage added
to ru-it.json; the same weekly loop, merge, book
(content/ru/appendix-<stage>.it.txt), release. After Mastery, a Sonnet
cohesion audit of the three courses (cross-course references, one term per
grammar point, pointers back to Foundation), then v1.20.0.
