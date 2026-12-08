# English→Vietnamese: plan for the weekly writers

The English base is added to the 270 Vietnamese lessons (northern Vietnamese, Hanoi) written for
Spanish speakers, whose only base is Spanish (one course per language and stage; the Vietnamese
texts stay). Everything around the text is a real adaptation for English speakers, made from the
Vietnamese, not a translation of the Spanish. Set up on 2026-12-08:

- Key: content/vi/pronunciation.md, section "## For English speakers (English readers)" (same
  subsections as the Spanish one: the six tones with the same arrows and rows, vowels,
  consonants, special signs, words not linked, names and numbers); the H1 is bilingual. Signs
  shared with content/fr and content/nl's English sections where the sound is the same: a, eh,
  ay, ee, O, oh, oo, ï, w, ow, ch, ng, ñ, χ; plus ă, ơ, ư, eeơ, ooơ, ươ, k, kw, z and tʰ (the
  aspirated t of th). The app already shows it to English learners: reader_part() in src/app.rs
  keeps the "English readers" section for base en and drops the "Spanish readers" one; no code
  change.
- Tool: `python3 -I work/tools/figure_vi.py --base en FILE --write` adds numeral.pron.en and
  pron.en (after en:) on exactly the items that have a pron.es (lessons 1–14), each converted
  from it to the English signs (es_to_en: same words, hand corrections kept; the written
  syllable settles the glide u of tuần and thủy against the vowel u of muốn and vui, which the
  Spanish signs write alike). `--base en --say` gives the direct English figure. `--test`
  checks the es cases, CASES_EN (83 words and sentences: every tone, onset and rime class) and
  that the conversion equals the direct English figure on all 73 distinct pron.es lines of
  content/vi (also checked on the 122 of the working copies, filled lines included). The es output is byte-identical to before (checked on every content/vi file, and
  on a copy with 62 perturbed pron.es lines).
- Working copies: work/vi/en/foundation/001–100, perfectionnement/001–070, mastery/001–100,
  each the lesson as content/vi had it on 2026-12-08 (after 93f1da2), header `bases: es en`;
  merging them back unchanged gives content/vi byte for byte. If a content/vi lesson changes
  before its merge, make the same change in the working copy, or the merge undoes it.
- pron.es gaps: the 52 dialogue lines of lessons 1–6 and 8–13 that the longer texts added
  without a figure got their pron.es in the working copies (the tool's own figure), so no
  Foundation lesson shows a `gap:` line any more (followups.md).
- Shared lines: work/vi/en/shared.md (Foundation 100, Perfectionnement 13, Mastery 1, 66, 69,
  99, 100 made neutral in the working copies, with their es lines and the Spanish notes that
  quote them; the tasks whose English instruction must be rethought; the lines the gate rejects
  unless written carefully).
- Spanish-side faults found: work/vi/en/followups.md. Mastery 61 ex1 2–5 have Spanish where the
  Vietnamese should be: write their Vietnamese before Mastery week 9.
- Briefs: work/vi/en/writer.md (Foundation), perf-writer.md, mastery-writer.md.
- Models (English side complete, --check "ok, 1 lessons"): foundation/001–002,
  perfectionnement/001, mastery/001–002.

## Order

Strictly one course after the other, for continuity: Foundation (weeks, merge, English book,
release), then Perfectionnement (its writers read the finished English Foundation; release),
then Mastery (release with the cohesion audit). Runner:
`python3 -I work/tools/addbase/run.py . work/tools/addbase/vi-en.json <stage>`.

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

The writer, review and fix prompts of each course are in work/tools/addbase/vi-en.json (A, B,
FA, FB, FP, FPE, WEEK and REPO are filled by run.py). The review follows
work/tools/addbase/REVIEW.md. The gate greps English lines for ¿ ¡ (always) and for Spanish
left in them (the config's "leak" pattern: Spanish function words, ñ words, ü; it never fires on
Vietnamese words or on pron.en figures). Mastery has its own pattern without usted and with
"del" only before a lower-case word, because its stories quote usted and Cerámica del Sur
(run.py: a stage's "leak" overrides the config's).

## Review and merge (coordinator)

1. Per week: read every lesson (the adaptation, not just the checker), as a diff against the
   previous state; `marea --check` on each file; Foundation 1–14: rerun `figure_vi.py --base en
   --write` after any fix (it only adds missing lines: delete a pron.en line to refresh it) and
   check that every pron.en shows the words of its pron.es; fix, then add the week's rules to the
   brief.
2. When a stage is complete:
   `python3 -I work/tools/merge_stage.py . vi <stage> --from work/vi/en/<stage> --write` (checked
   without --write on all three stages: 100, 70, 100 lessons), then `bases: es en` in every
   content/vi/<stage>-*.txt at once, `marea --check` on the stage files,
   `cargo test --release --locked`.
3. Book: content/vi/appendix-<stage>.en.txt (Opus), adapted from appendix-<stage>.es.txt for
   English speakers (the English contrasts and look-alikes of the briefs, English course names,
   the English section of the key), checked against the final notes.en, and registered in the
   BUILTIN list of src/appendix.rs next to the .es book.
4. Releases: Foundation → v1.18.1, Perfectionnement → v1.18.2, Mastery + cohesion audit of the
   three English Vietnamese courses → v1.19.0. Each: commit, tag, push, release CI with 19
   assets, install (`sh packaging/install.sh`).
