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

Setup D (Opus, 2026-12-18), planned from the Foundation and the
Perfectionnement plan while its last weeks were still being written:
- work/ru/it/mastery.md: the plan of the 100 lessons (C1 1–25, C2 26–100):
  how the course works, what the learner already has (Foundation's scenes,
  Perfectionnement's word lessons, portraits and figures: never retold), the
  thread table of the language path (register and the functional styles,
  spoken Russian, aspect nuances, participial syntax, word order and
  emphasis, word formation, the precise word, punctuation, rhetoric,
  idioms and catchphrases, varieties, humour, verse, Italian and Russian,
  the culture of conversation, pastiche), 14 weeks with a focus each, one
  block per lesson (kind, items, words, text and last line, Language step
  with its Foundation and Perfectionnement lessons, notes, tasks with their
  rubric idea), revision lessons every 7th, asides in 25 and 49.
- work/ru/it/mastery-writer.md: the writer's brief. It makes the writer read
  writer.md and perf-writer.md (their stress, script and shared rules and
  every weekly rule apply) and says what Mastery adds: length by the new
  curve, notes 12–16, ex1 and ex2 at C2, the open tasks (a stressed Russian
  model, task.it, a 4–5 point rubric.it), the revision text as a new scene
  with refs, and "For the reviewer" (REVIEW.md with the Mastery points;
  weekly rules are appended to mastery-writer.md).
- The models work/ru/it/mastery/001.txt (essay «Здра́сьте», 378 words) and
  002.txt (chat and letter «Што́ры», 337 words): `marea --check` ok, 1
  lessons; lengthen_check ok; stress check and leak regex clean.
- work/tools/lengthen_check.py: a "mastery" curve (340 words in lesson 1,
  400 by 14, 450 from 26; at most 40 items), chosen from the end of
  Perfectionnement (320) and the Dutch and Portuguese Mastery for Italians
  (430–550 Dutch and Portuguese words); `lengthen_check.py
  work/ru/it/mastery work/ru/it/mastery A B` picks it from the path.
- work/tools/addbase/ru-it.json, stage "mastery": weeks 3–7, 8–14 ...
  92–98, 99–100, figure "", writer / review / fix prompts with the same
  fill() placeholders as the perfectionnement stage.

Steps:
1. Commit setup D (work/ru/it/mastery.md, mastery-writer.md, mastery/001.txt
   and 002.txt, PLAN.md, ru-it.json, work/tools/lengthen_check.py).
2. After Perfectionnement week 10 is done (the plan and the brief point to
   its lessons 64–70), the weeks:
   `python3 -I work/tools/addbase/run.py . work/tools/addbase/ru-it.json mastery`
   (15 weeks). Per week: Haiku writes, Sonnet reviews by REVIEW.md with the
   Mastery points of mastery-writer.md and appends "Rules added after week
   N" to mastery-writer.md, the gate (no removed tracked lines, `marea
   --check` "ok, 1 lessons", the Italian leak regex, which also reads
   task.it and rubric.it), one Sonnet fix, commit and push. State in
   work/tools/addbase/state-ru-it-mastery.json.
3. The coordinator checks every week: stress spot checks and the stress
   one-liner of perf-writer.md on the week's files, voices against the past
   tenses, `lengthen_check.py work/ru/it/mastery work/ru/it/mastery A B`,
   `extra_checks.py` on all the files, the facts of the plan's real people
   and places, idioms and catchphrases real and exact, each task's model
   meeting its rubric, the revision text a new scene.
4. Merge: `python3 -I work/tools/merge_stage.py . ru mastery --from work/ru/it/mastery --write`
   (C1 1–25 into content/ru/mastery-c1.txt, C2 26–100 into mastery-c2.txt),
   then `cargo test --release --locked`.
5. Book: content/ru/appendix-mastery.it.txt (intro with the sentence on
   Perfectionnement's wave, the style and grammar appendix from the revision
   sections, the index topic → lessons, the expressions; model
   content/nl/appendix-mastery.it.txt), registered in BUILTIN in
   src/appendix.rs.
6. Cohesion audit of the three courses (Sonnet): cross-course references
   point to the right lesson ("Fondamenti", "Perfezionamento", "lezione N"),
   one Italian term per grammar point across the three courses and their
   books, pointers back instead of re-explanations, no character, line or
   punchline reused, the length curves joined (Foundation 155 → Perf 200 →
   320 → Mastery 340 → 450). Fixes in place, then `cargo test --release
   --locked`.
7. Release v1.20.0 (work/HANDOFF.md, "Release steps"): Russian for Italians
   complete, all three courses.
