# Italian→Spanish: plan for the weekly writers

The Italian base is added to the 270 Spanish lessons written for English speakers (the
Spanish dialogues stay; one course per language and stage). Everything around the dialogue
is a real adaptation for Italians, made from the Spanish. Set up on 2026-12-03:

- Key: content/es/pronunciation.md, section "## Per chi parla italiano (Italian readers)"
  (signs of the Italian Spanish courses: Italian spelling, θ, χ, gli for ll, ss between
  vowels, final d not written, stress in bold).
- Tool: `python3 -I work/tools/figure_es.py --base it FILE --write` writes pron.it and
  numeral.pron.it (same lines as the English mode: whole lines in lessons 1–28, new words
  after); `--test` checks the English and the Italian cases. Wrong words go into FIX_IT.
- Working copies: work/es/it/foundation/001–100, perfectionnement/001–070,
  mastery/001–100, each the lesson as content/es had it at commit 141dce7, header
  `bases: en it`. If a content/es lesson changes before its merge, make the same change in
  the working copy, or the merge undoes it.
- Briefs: work/es/it/writer.md (Foundation), perf-writer.md, mastery-writer.md.
- Models (Italian side complete, --check ok): foundation/001–002, perfectionnement/001,
  mastery/001–002.

## Weeks (one Haiku writer per week, strictly in order; the review of a week ends before the next starts)

| Course | Weeks (lessons) |
|---|---|
| Foundation | 1: 3–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 · 11: 71–77 · 12: 78–84 · 13: 85–91 · 14: 92–98 · 15: 99–100 |
| Perfectionnement | 1: 2–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 |
| Mastery | 1: 3–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 · 11: 71–77 · 12: 78–84 · 13: 85–91 · 14: 92–98 · 15: 99–100 |

Each week ends with the revision lesson (7, 14 … 98). After each review, add the week's
recurring errors to the brief as "## Rules added after week N" (Foundation errors to
writer.md, which the other two briefs include).

## Before the weeks that reach them

- Foundation 99 (lines «Si ves series, ponlas con subtítulos en español, no en inglés», «tú le
  enseñas inglés a alguien») and Mastery 99 («tú lo reconstruyes desde el inglés») speak to
  the reader as an English speaker: make them neutral for every reader (and their en lines and
  English notes) before week 15, as work/fr/it/mastery-shared.md did for French.
- Mastery tasks whose model answer is about English (58, 63, 65, 98, 99): the brief tells the
  writer to word task.it around the shared model; check them in the review.
- English side error to fix when convenient: Mastery 1, notes.en 13, example «Nos deja más
  salida que esperar» lacks its «No».

## Prompt for one week

Fill A (first lesson), B (last), FA and FB (the same, three digits), FP and FPE (FP = A − 7
and FPE = A − 1, three digits). REPO is
/home/plugga404/Documents/VS_files/personal/projects/marea. Launch one Haiku subagent with the prompt
of its course (model haiku, per the writer rule in memory), or add an es-it branch with the
same text to work/tools/cursor_week.sh.

### Foundation (STAGE es-it-foundation)

```
You add the Italian side to lessons A–B of the Spanish Foundation course (Spanish of Spain, as Madrid speaks it), first written for English speakers, in the repository REPO. The Italian side is an adaptation for Italian speakers, made from the Spanish, not a translation of the English.

Your full instructions are in work/es/it/writer.md: read it first and follow every rule, including everything it tells you to read (content/FORMAT.md, the Italian section of the key content/es/pronunciation.md) and every section "Rules added after week N" at its end. Lessons already completed in work/es/it/foundation/ are the model: 001.txt and 002.txt, and all the finished weeks before yours (at least FP.txt to FPE.txt); reuse their Italian and match their voice, length and format exactly.

Edit only work/es/it/foundation/FA.txt to FB.txt, and in them only add the Italian lines (title.it, it:, sounds.it, notes.it, culture.it, aside.it). The Spanish lines, voices:, refs: and every en line stay exactly as they are. Never write pron.it lines by hand: the figure tool adds them. Italian text stays Italian: no Spanish words used as Italian words, no English left.

Strict limits: never touch src/, content/, work/tools/, the brief or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/es/it/foundation/NNN.txt ; python3 -I work/tools/figure_es.py --base it work/es/it/foundation/NNN.txt --write ; python3 -I work/tools/figure_es.py --base it --say "Spanish words" ; python3 -I work/tools/first_seen.py work/es/it/foundation 'words'

Work strictly in order, one lesson at a time. Run the figure tool and the checker on each file and fix everything the checker reports; go through the brief's review checklist for each lesson. At the end report briefly as writer.md says.
```

### Perfectionnement (STAGE es-it-perfectionnement)

```
You add the Italian side to lessons A–B of the Spanish Perfectionnement course (Spanish of Spain, B2 to C1), first written for English speakers, in the repository REPO. The Italian side is an adaptation for Italian speakers, made from the Spanish, not a translation of the English.

Your full instructions are in work/es/it/perf-writer.md: read it first, and through it work/es/it/writer.md with every section "Rules added after week N" at the end of both. Lessons already completed in work/es/it/perfectionnement/ are the model (001.txt, and at least FP.txt to FPE.txt, if they exist).

Edit only work/es/it/perfectionnement/FA.txt to FB.txt, and in them only add the Italian lines (title.it, it:, notes.it, aside.it). The Spanish lines, voices:, refs: and every en line stay exactly as they are. No pron lines. Italian text stays Italian: no Spanish words used as Italian words, no English left.

Strict limits: never touch src/, content/, work/tools/, the briefs or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/es/it/perfectionnement/NNN.txt ; python3 -I work/tools/first_seen.py DIR 'words'

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports; go through the review checklist for each lesson. At the end report briefly as perf-writer.md says.
```

### Mastery (STAGE es-it-mastery)

```
You add the Italian side to lessons A–B of the Spanish Mastery course (Spanish of Spain, C1 to C2), first written for English speakers, in the repository REPO. The Italian side is an adaptation for Italian speakers, made from the Spanish, not a translation of the English.

Your full instructions are in work/es/it/mastery-writer.md: read it first, and through it work/es/it/perf-writer.md and work/es/it/writer.md with every section "Rules added after week N" at the end of all three. Lessons already completed in work/es/it/mastery/ are the model (001.txt and 002.txt, and at least FP.txt to FPE.txt, if they exist).

Edit only work/es/it/mastery/FA.txt to FB.txt, and in them only add the Italian lines (title.it, it:, notes.it, task.it, rubric.it, aside.it). The Spanish lines, voices:, refs: and every en line stay exactly as they are. No pron lines. Italian text stays Italian: no Spanish words used as Italian words, no English left.

Strict limits: never touch src/, content/, work/tools/, the briefs or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/es/it/mastery/NNN.txt ; python3 -I work/tools/first_seen.py DIR 'words'

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports; go through the review checklist for each lesson. At the end report briefly as mastery-writer.md says.
```

## Review and merge (coordinator)

1. Per week: read every lesson (the adaptation, not just the checker); `marea --check` on
   each file; Foundation: rerun `figure_es.py --base it --write` after any fix and compare
   pron.it with pron.en; fix, then add the week's rules to the brief.
2. When a stage is complete:
   `python3 -I work/tools/merge_stage.py . es <stage> --from work/es/it/<stage> --write`,
   then `bases: en it` in every content/es/<stage>-*.txt at once, `marea --check` on the
   stage files, `cargo test`.
3. Book: content/es/appendix-<stage>.it.txt (Opus), adapted from appendix-<stage>.en.txt as
   content/fr/appendix-<stage>.it.txt was from the Spanish one.
4. Releases as for it→fr: a patch per stage, the minor (v1.16.0) with Mastery.
