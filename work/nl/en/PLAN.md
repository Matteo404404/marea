# English→Dutch: plan for the weekly writers

The English base is added to the 270 Dutch lessons (Netherlands Dutch) written for Italian
speakers, whose only base is Italian (one course per language and stage; the Dutch texts stay).
Everything around the text is a real adaptation for English speakers, made from the Dutch, not
a translation of the Italian. Set up on 2026-12-07:

- Key: content/nl/pronunciation.md, section "## For English speakers (English readers)" (same
  subsections as the Italian one; the Italian introduction now sits under its own heading, so
  each reader sees only their section). Shared signs: *stress*, ‣, ë, ü, œ, ø, χ; the rest as in
  content/fr/pronunciation.md's English section where the sound is the same (eh, ay, ee, oh, O,
  oo, ï, ss, sh, ñ), plus a, i, ow, ehï, œï, eew, w, y, ch. The app already shows it to English
  learners: reader_part() in src/app.rs keeps the "English readers" section for base en; no code
  change.
- Tool: `python3 -I work/tools/figure_nl.py --base en FILE --write` writes numeral.pron.en and
  pron.en (after en:) from the IPA it already computes, on the items that have a pron.it: in
  lessons 1–28 the whole line, from lesson 29 the very words its pron.it figures (same_words).
  FIX_EN carries the Italian lines' hand corrections (ingenieur, tonen, NOS ...). CASES_EN (50
  words and sentences) is checked by the self-check; the it output of the tool is byte-identical
  to before (checked on every content/nl file and every lesson copy).
- Working copies: work/nl/en/foundation/001–100, perfectionnement/001–070, mastery/001–100,
  each the lesson as content/nl had it on 2026-12-07 (after 8a587b6), header `bases: it en`.
  If a content/nl lesson changes before its merge, make the same change in the working copy,
  or the merge undoes it.
- Shared lines: work/nl/en/shared.md (Foundation 100, Mastery 33, 65, 89 made neutral in the
  working copies, with their it lines; the tasks whose English instruction must be rethought).
- Italian-side faults found: work/nl/en/followups.md.
- Briefs: work/nl/en/writer.md (Foundation), perf-writer.md, mastery-writer.md.
- Models (English side complete, --check "ok, 1 lessons"): foundation/001–002,
  perfectionnement/001, mastery/001–002.

## Order

Strictly one course after the other, for continuity: Foundation (weeks, merge, English book,
release), then Perfectionnement (its writers read the finished English Foundation; release),
then Mastery (v1.18.0). Runner: `python3 -I work/tools/addbase/run.py . work/tools/addbase/nl-en.json <stage>`.

## Weeks (one Haiku writer per week, strictly in order; the review of a week ends before the next starts)

| Course | Weeks (lessons) |
|---|---|
| Foundation | 1: 3–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 · 11: 71–77 · 12: 78–84 · 13: 85–91 · 14: 92–98 · 15: 99–100 |
| Perfectionnement | 1: 2–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 |
| Mastery | 1: 3–7 · 2: 8–14 · 3: 15–21 · 4: 22–28 · 5: 29–35 · 6: 36–42 · 7: 43–49 · 8: 50–56 · 9: 57–63 · 10: 64–70 · 11: 71–77 · 12: 78–84 · 13: 85–91 · 14: 92–98 · 15: 99–100 |

Each week ends with the revision lesson (7, 14 … 98). After each review, add the week's
recurring errors to the brief as "## Rules added after week N" (Foundation errors to
writer.md, which the other two briefs include).

## Prompts

The writer, review and fix prompts of each course are in work/tools/addbase/nl-en.json (A, B,
FA, FB, FP, FPE, WEEK and REPO are filled by run.py). The review follows
work/tools/addbase/REVIEW.md. The gate greps English lines for Italian left in them (the
config's "leak" pattern).

## Review and merge (coordinator)

1. Per week: read every lesson (the adaptation, not just the checker), as a diff against the
   previous state; `marea --check` on each file; Foundation: rerun `figure_nl.py --base en
   --write` after any fix (it only adds missing lines: delete a pron.en line to refresh it) and
   check that pron.en and pron.it show the same words; fix, then add the week's rules to the
   brief.
2. When a stage is complete:
   `python3 -I work/tools/merge_stage.py . nl <stage> --from work/nl/en/<stage> --write`,
   then `bases: it en` in every content/nl/<stage>-*.txt at once, `marea --check` on the
   stage files, `cargo test --release --locked`.
3. Book: content/nl/appendix-<stage>.en.txt (Opus), adapted from appendix-<stage>.it.txt for
   English speakers (the English contrasts and false friends of the briefs, English course
   names, the English section of the key), checked against the final notes.en.
4. Releases as planned in work/HANDOFF.md: one after Foundation, one after Perfectionnement,
   v1.18.0 with Mastery.
