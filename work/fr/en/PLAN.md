# English→French: plan for the weekly writers

The English base is added to the 270 French lessons written for Spanish speakers, which
already have the Italian side (one course per language and stage; the French texts stay).
Everything around the text is a real adaptation for English speakers, made from the French,
not a translation of the Spanish or Italian. Set up on 2026-12-06:

- Key: content/fr/pronunciation.md, section "## For English speakers (English readers)" (same
  subsections as the Italian one). Shared signs: *stress*, ë, ü, ø, œ, O, ⁿ, ‣, ‿, (ë), ž; the
  rest spelt for English eyes, one spelling per sound: a, ay (é), eh (è), ee (i), oh (closed
  o), oo (ou), aⁿ ehⁿ oⁿ œⁿ, y (before a vowel) / ï (after one), w, ss (s after a vowel), z,
  sh, g (always hard), ñ, k. No Assimil French book for English speakers exists in
  marea-books; the approach follows German with Ease (familiar English respellings) and the
  English section of content/es/pronunciation.md (ss, ï). The app already shows it to English
  learners: reader_part() in src/app.rs keeps the "English readers" section for base en.
- Tool: `python3 -I work/tools/figure_fr.py --base en FILE --write` writes numeral.pron.en and
  pron.en after the es and it figures. A lesson already figured for Spanish readers gets each
  pron.es converted to the English signs (es_to_en: same words, hand corrections included;
  checked equal to the direct English figure on all 1852 distinct Foundation lines); an item
  with no pron.es gets none. `--test` checks the es, it and en cases (CASES_EN) and that the
  conversion matches the direct figure.
- Working copies: work/fr/en/foundation/001–100, perfectionnement/001–070, mastery/001–100,
  each the lesson as content/fr had it on 2026-12-06 (after ff0fcfe), header `bases: es it
  en`. If a content/fr lesson changes before its merge, make the same change in the working
  copy, or the merge undoes it.
- Shared lines: work/fr/en/shared.md (Perfectionnement 13 ex2 and 69 sentence 8 made neutral in
  the working copies, with their es and it lines; the Mastery ones were done for v1.15.0).
- Briefs: work/fr/en/writer.md (Foundation), perf-writer.md, mastery-writer.md.
- Models (English side complete, --check "ok, 1 lessons"): foundation/001–002,
  perfectionnement/001, mastery/001–002.

## Order (user, 2026-12-06)

Strictly one course after the other, for continuity: Foundation (weeks, merge, English book,
v1.16.8), then Perfectionnement (its writers read the finished English Foundation; v1.16.9), then
Mastery (v1.17.0). Runner: `python3 -I work/tools/addbase/run.py . work/tools/addbase/fr-en.json <stage>`.

## Weeks (one Haiku writer per week, strictly in order; the review of a week ends before the next starts)

| Course | Weeks (lessons) |
|---|---|
| Foundation | 1: 3–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 · 11: 71–77 · 12: 78–84 · 13: 85–91 · 14: 92–98 · 15: 99–100 |
| Perfectionnement | 1: 2–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 |
| Mastery | 1: 3–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 · 11: 71–77 · 12: 78–84 · 13: 85–91 · 14: 92–98 · 15: 99–100 |

Each week ends with the revision lesson (7, 14 … 98). After each review, add the week's
recurring errors to the brief as "## Rules added after week N" (Foundation errors to
writer.md, which the other two briefs include).

## Prompt for one week

Fill A (first lesson), B (last), FA and FB (the same, three digits), FP and FPE (FP = A − 7 and
FPE = A − 1, three digits). REPO is /home/plugga404/Documents/VS_files/personal/projects/marea.
Launch one Haiku subagent with the prompt of its course (model haiku, per the writer rule in
memory), or add an fr-en branch with the same text to work/tools/cursor_week.sh.

### Foundation (STAGE fr-en-foundation)

```
You add the English side to lessons A–B of the French Foundation course (French of France), first written for Spanish speakers and already given an Italian side, in the repository REPO. The English side is an adaptation for English speakers, made from the French, not a translation of the Spanish or the Italian.

Your full instructions are in work/fr/en/writer.md: read it first and follow every rule, including everything it tells you to read (content/FORMAT.md, the English section of the key content/fr/pronunciation.md, work/fr/en/shared.md) and every section "Rules added after week N" at its end. Lessons already completed in work/fr/en/foundation/ are the model: 001.txt and 002.txt, and all the finished weeks before yours (at least FP.txt to FPE.txt); reuse their English and match their voice, length and format exactly.

Edit only work/fr/en/foundation/FA.txt to FB.txt, and in them only add the English lines (title.en, en:, sounds.en, notes.en, culture.en, aside.en). The French lines, voices:, refs: and every es and it line stay exactly as they are. Never write pron.en lines by hand: the figure tool adds them. English text stays English: no French words used as English words, no Spanish or Italian left.

Strict limits: never touch src/, content/, work/tools/, the brief or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/en/foundation/NNN.txt ; python3 -I work/tools/figure_fr.py --base en work/fr/en/foundation/NNN.txt --write ; python3 -I work/tools/figure_fr.py --base en --say "French words" ; python3 -I work/tools/first_seen.py work/fr/en/foundation 'words'

Work strictly in order, one lesson at a time. Run the figure tool and the checker on each file and fix everything the checker reports; go through the brief's review checklist for each lesson. At the end report briefly as writer.md says.
```

### Perfectionnement (STAGE fr-en-perfectionnement)

```
You add the English side to lessons A–B of the French Perfectionnement course (French of France, B2 to C1), first written for Spanish speakers and already given an Italian side, in the repository REPO. The English side is an adaptation for English speakers, made from the French, not a translation of the Spanish or the Italian.

Your full instructions are in work/fr/en/perf-writer.md: read it first, and through it work/fr/en/writer.md with every section "Rules added after week N" at the end of both. Lessons already completed in work/fr/en/perfectionnement/ are the model (001.txt, and at least FP.txt to FPE.txt, if they exist).

Edit only work/fr/en/perfectionnement/FA.txt to FB.txt, and in them only add the English lines (title.en, en:, notes.en, aside.en). The French lines, voices:, refs: and every es and it line stay exactly as they are. No pron lines. English text stays English: no French words used as English words, no Spanish or Italian left.

Strict limits: never touch src/, content/, work/tools/, the briefs or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/en/perfectionnement/NNN.txt ; python3 -I work/tools/first_seen.py DIR 'words'

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports; go through the review checklist for each lesson. At the end report briefly as perf-writer.md says.
```

### Mastery (STAGE fr-en-mastery)

```
You add the English side to lessons A–B of the French Mastery course (French of France, C1 to C2), first written for Spanish speakers and already given an Italian side, in the repository REPO. The English side is an adaptation for English speakers, made from the French, not a translation of the Spanish or the Italian.

Your full instructions are in work/fr/en/mastery-writer.md: read it first, and through it work/fr/en/perf-writer.md and work/fr/en/writer.md with every section "Rules added after week N" at the end of all three. Lessons already completed in work/fr/en/mastery/ are the model (001.txt and 002.txt, and at least FP.txt to FPE.txt, if they exist).

Edit only work/fr/en/mastery/FA.txt to FB.txt, and in them only add the English lines (title.en, en:, notes.en, task.en, rubric.en, aside.en, and en: under the task models that have es: and it:). The French lines, voices:, refs: and every es and it line stay exactly as they are. No pron lines. English text stays English: no French words used as English words, no Spanish or Italian left.

Strict limits: never touch src/, content/, work/tools/, the briefs or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/en/mastery/NNN.txt ; python3 -I work/tools/first_seen.py DIR 'words'

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports; go through the review checklist for each lesson. At the end report briefly as mastery-writer.md says.
```

## Review and merge (coordinator)

1. Per week: read every lesson (the adaptation, not just the checker), as a diff against the
   previous state; `marea --check` on each file; Foundation: rerun `figure_fr.py --base en
   --write` after any fix (it only adds missing lines: delete a pron.en line to refresh it) and
   check that pron.en and pron.es show the same words; fix, then add the week's rules to the
   brief.
2. When a stage is complete:
   `python3 -I work/tools/merge_stage.py . fr <stage> --from work/fr/en/<stage> --write`,
   then `bases: es it en` in every content/fr/<stage>-*.txt at once, `marea --check` on the
   stage files, `cargo test --release --locked`.
3. Book: content/fr/appendix-<stage>.en.txt (Opus), adapted from appendix-<stage>.it.txt for
   English speakers (the English contrasts and false friends of the briefs, English course
   names, the English section of the key), checked against the final notes.en.
4. Releases as planned in work/HANDOFF.md: v1.16.8 Foundation, v1.16.9 Perfectionnement,
   v1.17.0 with Mastery.
