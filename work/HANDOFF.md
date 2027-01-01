# Handoff — Marea content, from 2026-11-29

State, rules and next steps for the next chat. Read this first, then the memory
index (MEMORY.md is loaded automatically) and only the files named below.

## Where things stand

- Repo: /home/plugga404/Documents/VS_files/personal/projects/marea (GitHub Matteo404404/marea, branch main).
- Last release: **v1.23.2** (2027-01-01): the same work as v1.23.1 in the other nine languages, asked by the user.
  Exercise 2 leaves out phrases everywhere; median words a sentence in Foundation, Perfectionnement, Mastery: en 4, 7, 8; fr and nl and pt 4,
  6, 7; de 4, 6, 7; ru 3, 5, 6; vi 4, 5, 7 syllables; zh 3, 6, 7 characters; ar 2, 4, 5; es 4, 6, 8. The scales are `aim()` in
  work/tools/ex2_widen.py: close to Spanish where the book leaves out less (French 3–4, Dutch 3, Portuguese 2–3), lighter for another
  alphabet; the Chinese book leaves out one word and the Arabic book has no exercise 2, so theirs are our choice. Notes of Perfectionnement
  cut to 8–9 a lesson in fr, nl, pt, ru, vi (2702 fewer); in English rewritten (577 short ones instead of about 900 of 740 characters, each
  with the line it is about), and every pointer to a note renumbered. About 50 false or garbled notes corrected on the way. Mastery keeps
  its 13–17 notes on longer texts (not asked). In the app, Arabic only: the dots stand from the right, the comparison word by word runs from
  the right, and a word ending in ق or ف no longer touches what follows (egui measures from its dot; `label` in src/script.rs).
  Checked: `--check` on every file, numbering and pointers of all notes by script, LanguageTool on every new text, all tests. No native
  reader has seen the changes. **Next:** nothing queued; the phone version is another session's work (branch claude/mobile-web-f60f3e).
  Way of working for exercise 2: ex2_widen.py proposes, one Sonnet reader per language corrects (work/tools/ex2-read.md), the coordinator
  reads the corrections, ex2_edits.py applies them; notes to cut: work/tools/notes-cut.md.
- v1.23.1 (2027-01-01), asked by the user after doing Spanish Perfectionnement lesson 1 (exercise 2 too easy, notes on
  nearly every sentence). Measured on the books: exercise 2 leaves out a median of 6 words in Espagnol perfectionnement, 2 → 5 through Lo
  Spagnolo; ours left out 1, because work/PATTERNS.md and work/BRIEF.md said so (corrected, with METHOD.md). Spanish, both bases, all three
  courses: median words to write now 4 in Foundation (2 → 6), 6 in Perfectionnement, 8 in Mastery; notes that only repeated the translation or
  said "as in Italian" cut (Perfectionnement 14 → 7 a lesson, Foundation 5–6, Mastery 13 on longer texts). Perfectionnement lesson 1 rewritten
  as one story; `a todo tirar` (lesson 53) had a false meaning, now "at the very most" (RAE); "anche se" + present subjunctive removed from
  the Italian. In the app a long answer is compared word by word (src/practice.rs, src/session.rs, src/placement.rs).
  Exercise 2 shows one dot a letter with the words apart, as in the books.
- v1.23.0 (2027-01-01): Italian→Arabic complete. Mastery, 100 lessons written from scratch (plan
  work/ar/it/mastery.md by Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator, the facts looked up),
  the Italian book content/ar/appendix-mastery.it.txt by Opus (29 grammar chapters, 984 table rows, 241 index topics, 435 expressions, every
  example checked by script against its lesson, read by the coordinator), and the Sonnet cohesion audit of the three courses
  (work/ar/it/cohesion-audit.md), applied by the coordinator with the user's yes. Terms fixed by it: "forma breve" (never "accorciata"),
  "desinenza", "possessivo" and "pronome attaccato" (never "suffisso"), «» for Arabic only; names Riad, Khartum, AlUla. Left as they are: the
  plural mawāʿid of «مَوْعِد», Giufà/Giuha. Not compared: the present vowel of each verb across the lessons, tu/Lei. No native reader has
  seen the Arabic, and nobody has checked its one voice by ear.
- v1.22.3 (2026-12-31), the app only, asked by the user: a button in a row of words goes whole to the next line ("Try
  again" under a long sentence was one letter a line; root in Btn, src/theme.rs); every screen checked at five widths by the new test
  `every_screen_fits` (src/layout.rs), which found and now guards cut titles, answers, tables and overlapping controls; the first words are
  no longer lost (the sound device is woken and kept open, src/audio.rs; "Speak now" only when the microphone delivers, src/speech.rs).
  The sound on the user's Bluetooth headphones is to be confirmed by ear.
- v1.22.2 (2026-12-31): Italian→Arabic Perfectionnement, 70 lessons written from scratch (plan
  work/ar/it/perfectionnement.md by Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator) and the
  Italian book content/ar/appendix-perfectionnement.it.txt by Opus (55 grammar chapters, 1273 table rows, 161 index topics, 228 phrases,
  every example checked by script against its lesson, read by the coordinator). Eight texts are said with all their endings (17, 25, 32,
  39, 46, 53, 60, 67): there, and in the four dialect sentences of 54, a native reader is most needed. None has seen the Arabic.
- v1.22.1 (2026-12-31): Italian→Arabic Foundation, 100 lessons written from scratch (the whole Arabic of every dialogue in
  the plan work/ar/it/foundation.md by Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator) and the
  Italian book content/ar/appendix-foundation.it.txt by Opus (69 grammar chapters, 2045 table rows, 164 index topics, 1272 words, 216
  phrases, every example checked by script against its lesson). In the app: words and phrases of the book in reading order for Arabic, «» of a
  note never reordered, air between the Arabic and its translation, table columns as wide as their longest word, the "Before lesson 1"
  button, the course name inside its box, the book's search finds a transliteration typed without its signs. No native reader has seen the
  Arabic (most needed for 95); one voice, a man's.
- v1.22.0 (2026-12-26): Italian→Chinese complete. Mastery, 100 lessons written from scratch (plan
  work/zh/it/mastery.md by Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator, the facts
  looked up), the Italian book content/zh/appendix-mastery.it.txt by Opus (28 grammar chapters, 689 table rows, 191 index topics,
  338 expressions, every example checked by script against its lesson, read by the coordinator), and the Sonnet cohesion audit of the
  three courses (189 lines, work/zh/it/cohesion-audit.md, with what is left open). Fixed by the audit: one pinyin per word through the
  courses (街上 jiē shang, 一早 yìzǎo, 哪里 nǎli, V + 好 joined), 字 = "carattere", 您 = "Lei" also from a grandchild, 面条 = "noodles",
  floors keep the Chinese number (note 5 of Foundation 58). No native reader has seen the Chinese: most needed for Mastery 50–54, 58,
  78–84, 86, 87, 90.
- v1.21.2 (2026-12-26): Italian→Chinese Perfectionnement, 70 lessons written from scratch (plan
  work/zh/it/perfectionnement.md by Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator, the facts
  looked up) and the Italian book content/zh/appendix-perfectionnement.it.txt (55 grammar chapters, 1086 table rows, 163 index topics,
  237 expressions, every example checked by script against its lesson). About 1500 characters in the two courses together. No native
  reader has seen the Chinese.
- v1.21.1 (2026-12-25): Italian→Chinese Foundation, 100 lessons written from scratch (the whole Chinese of every dialogue in
  the plan work/zh/it/foundation.md by Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator) and the
  Italian book content/zh/appendix-foundation.it.txt (51 grammar chapters, 166 index topics, 1408 words, 179 phrases). 1062 characters in
  dialogues and exercises. The book's words sort by pinyin (sort_key in src/appendix.rs). No native reader has seen the Chinese; the one
  voice (a woman's) cannot say xiong, qiong, jiong.
- v1.21.0 (2026-12-24): Italian→German complete. Mastery, 100 lessons written from scratch (plan work/de/it/mastery.md by
  Opus, Haiku per week, Sonnet review, every lesson read and corrected by the coordinator, the facts looked up), the Italian book
  content/de/appendix-mastery.it.txt by Opus (27 chapters, 522 table rows, 180 index topics, 450 expressions, every example checked by
  script), and the Sonnet cohesion audit of the three courses (450 changes, work/de/it/cohesion-audit.md, with what is left open).
  Terms fixed by the audit: "prima / seconda posizione", "frase secondaria", "nome debole", "piuccheperfetto", names of tenses in «» in the
  notes, polite "Lei" with the capital only as a stand-alone pronoun. No native reader has seen the regional sentences of Mastery 50–54.
- **Nothing runs** (guard stage empty, marea-guard.timer disabled). STOP: a new pair only on the user's word.
  Plan, decisions and commands of Italian→Arabic: work/ar/it/PLAN.md; setup in 3g. Of Italian→Chinese: work/zh/it/PLAN.md; setup in 3f.
- v1.20.3 (2026-12-23): Italian→German Perfectionnement, 70 lessons and the Italian book (54 grammar chapters, 686 table rows, 153 index
  topics, 222 expressions).
- v1.20.2 (2026-12-23): Italian→German Foundation, 100 lessons and the Italian book (41 grammar sections, 146 index topics, 1172 words,
  180 phrases). The findings of extra_checks.py on the other courses were read one by one the same day: one was a real fault (French
  Perfectionnement 28, a wrong sentence number, corrected), the others are glosses and declined forms.
- v1.20.1 (2026-12-22): LanguageTool on every published course (en, es, fr, nl, pt and the Italian, Spanish and English
  sides; it has no Vietnamese): about 25 faults corrected, among them the Dutch diminutive «rekeningetje», taught as «rekeninkje» in
  Foundation 47 and 49 (checked on woordenlijst.org). Before it, v1.20.0 (same day): Italian→Russian complete (see 3d).
  Done pairs, 15 of 24 (the 24 were counted before Russian and Arabic): it→en, es→vi, it→nl, en→es, it→pt, es→fr, it→fr, it→es, en→fr, en→nl, en→vi, it→ru, it→de, it→zh, it→ar.
  Italian→German ran in marea-guard.service (guard stage "de-it <stage>" in ~/.config/marea-guard-stage). To run a stage: write it
  there, `systemctl --user enable --now marea-guard.timer`, `systemctl --user start --no-block marea-guard.service`; to pause:
  `systemctl --user disable --now marea-guard.timer`, `systemctl --user stop marea-guard.service` and an empty stage file. Notes on the two German Assimil books are
  complete: work/analysis/german-ease-*.md (100 lessons), perf-allemand-*.md (56).
- v1.18.1 (2026-12-15, user: "full rebrand to marea and total forget"): Marea is the only name. A Mac bundle
  still called by the old name (updated from before the rename) becomes Marea.app at start (src/update.rs
  `renamed`, test old_mac_bundle_takes_the_new_name); releases no longer ship old-named files (15 assets);
  docs, work files, the old-path symlinks and the old env fallbacks no longer carry the old name.
  Then (user, same day): en→vi full auto to v1.19.0, then Italian→Russian, from scratch, to v1.20.0.
- v1.19.0 (2026-12-16): English→Vietnamese complete (Mastery + book + cohesion audit; see 3c).
- v1.15.0 (2026-12-01): Italian→French complete. Mastery for Italian speakers:
  Italian side of lessons 1–100 (bases: es it), book content/fr/appendix-mastery.it.txt (Opus, checked
  against the final notes), Perfezionamento book intro now points to Padronanza. Haiku wrote it week
  by week from work/fr/it/mastery-writer.md (rules after weeks 1–14); every week reviewed and fixed
  by me, with Spanish-side fixes along the way. Lesson 88 voiced as a man.
- Before it, v1.14.3 (2026-12-01): French Perfectionnement for Italian speakers (Italian side of
  lessons 1–70, book content/fr/appendix-perfectionnement.it.txt).
- Before it, v1.14.2 (2026-12-01): French Foundation for Italian speakers (Italian side of
  lessons 1–100, bases: es it, book content/fr/appendix-foundation.it.txt), the new level test, the
  course menu, distinct language colours (its book intro now says Perfezionamento is ready).
  Before it, v1.14.1 (2026-11-30): voices play in the app (no highlight delay) and dialogues
  of fr, es, en in two voices. Before it, v1.14.0 (2026-11-30): Spanish→French complete (Mastery 100 + book,
  content/fr/appendix-mastery.es.txt); v1.13.1 and v1.13.2 were its Foundation and
  Perfectionnement. Before them, v1.13.0: Italian→Portuguese complete.
- App, 2026-12-02 (v1.15.2): voices on Apple silicon. Upstream piper's "macos_aarch64" archive (program and
  libraries) is x86_64, so without Rosetta the engine never started and the app waited silently (level test,
  dialogues). packaging/build-piper.sh builds piper 2023.11.14-2 + piper-phonemize 2023.11.14-4 natively on each
  Mac runner, onnxruntime 1.14.1 from Microsoft's NuGet package (its GitHub repo is gone, 404); release.yml ships
  marea-voice-macos-{arm64,x86_64}.tar.gz and speaks with it before publishing. The app downloads it from its own
  release, replaces an Intel engine on Apple silicon at start (voices kept), and an engine that cannot speak now
  shows why. Homebrew's bin folders are searched for mpv on macOS. Not tested on a real Mac.
- App, 2026-12-01 (v1.15.1): the level test asks the speaking questions wherever recognition knows the
  language and starts its download (engine + 190 MB model) when the test starts; "Skip the speaking questions"
  while it is not ready. Voices play in-app when no outside player exists (Player::available counts the sound
  card). Downloads fall back to wget, and a stalled one fails after a minute. Updates: release builds are
  stripped (Linux 51 → 41 MB) and Linux/Windows also ship marea-*-x86_64.tar.gz (about a third), which the
  updater tries first (fallback: the plain build); the banner shows the MB downloaded.
- App, 2026-11-30 (released in v1.14.1): voices now play inside the app (cpal, src/audio.rs `Sound`),
  so the lit dialogue line no longer runs ahead of the voice (mpv took 0.5–0.9 s to start;
  Windows' player gave no position at all). Test: `cargo test voice_starts_at_once -- --ignored`.
  Two voices per dialogue, 2026-11-30 (released in v1.14.1): every lesson of
  fr, es, en has `voices: f m ...` before `dialogue:` (one letter per line; a text read by one
  person repeats the main voice's letter). Made by work/tools/voices.py (rules: turn-taking,
  monsieur/madame, agreement, names in work/tools/names.json, a text-vs-conversation test) with
  Haiku for the 112 lessons the rules could not settle. A 45-lesson sample matched Haiku's blind
  labels except where Haiku was wrong (narratives) or genders were free. Second voices: fr tom,
  es sharvard speaker 1 (F), en alan; nl (only a Flemish female), vi, it, pt have one voice.
  Later maybe a sherpa-onnx engine for Kokoro voices (en/es/fr/it).
- NEW COURSES: writers add the `voices:` line (rule in work/BRIEF.md and content/FORMAT.md; put
  it in every new writer brief too). Each week run `python3 work/tools/voices.py
  work/<lang>/<base>/<stage> --check` (missing lines, lines that contradict monsieur/madame,
  agreement or names); `marea --check` counts the letters. For a language with no second voice
  yet the line costs nothing and is ready when one comes.
- **Italian→French, started 2026-12-01 (user: "lets start with ita to french full")**, full auto.
  It ADDS the Italian base to the 270 existing French lessons (one course per language and stage;
  the French dialogues stay): title.it, it:, pron.it, sounds.it, notes.it (rewritten for Italians),
  ex1/ex2 it:, culture.it, aside.it, task.it/rubric.it. Each lesson is copied to
  work/fr/it/<stage>/NNN.txt (header "bases: es it"; marea --check lists what is missing).
  Setup by Opus: key section "Per chi parla italiano (Italian readers)" in content/fr/pronunciation.md,
  figure_fr.py --base it, brief work/fr/it/writer.md, model 001–002, runner STAGE=fr-it-foundation.
  Haiku weekly, my review, merge_stage.py . fr <stage> --from work/fr/it/<stage> --write; add "it"
  to the stage files' bases: line only when the whole stage is done. Books
  content/fr/appendix-<stage>.it.txt (Opus). Releases: v1.14.2 Foundation, v1.14.3
  Perfectionnement, v1.15.0 with Mastery. NEXT (user, 2026-12-01): Italian→Spanish, the same way (add the Italian base to the 270 Spanish lessons written for English speakers; the Italian Assimil "Lo Spagnolo" books are in /home/plugga404/Documents/VS_files/personal/data/marea-books/ for the key's signs). Then queued on the user's OK: en→fr, en→it. Italian→Spanish setup done 2026-12-03 (Opus agent): work/es/it/PLAN.md lists the key section, figure_es.py --base it, the working copies, the three briefs, the models and the weekly prompts.
  User, 2026-12-01: a REAL adaptation, not a translation of the Spanish side: notes, sounds, culture
  rethought for Italians (Italian false friends, Italian-specific traps, comparisons with Italy).
  Check this in every weekly review.
  Mastery setup (2026-12-01): brief work/fr/it/mastery-writer.md, model 001–002, runner
  STAGE=fr-it-mastery; shared lines written for Spanish readers made neutral in
  work/fr/it/mastery/ (list in work/fr/it/mastery-shared.md; they reach content/ at the merge).
- User, 2026-11-29 (after v1.13.0): "Do Spanish to french full now full auto": **Spanish→French**
  (French of France for Spanish speakers, bases: es) Foundation, Perfectionnement, Mastery with
  books; patches v1.13.1 (Foundation) and v1.13.2 (Perfectionnement), **v1.14.0** when all three
  are done. Setup by an Opus agent: plan work/fr/es/foundation.md, brief work/fr/es/writer.md,
  key content/fr/pronunciation.md (section "Para hispanohablantes"; Italian/English readers will
  need their own sections later), tool work/tools/figure_fr.py, runner STAGE=fr-foundation,
  model lessons work/fr/es/foundation/001–002. Haiku writes weeks; I review each.
- Call the courses by their Italian names when talking to the user:
  Fondamenti, Perfezionamento, Padronanza. In code and files they are
  foundation, perfectionnement, mastery.

## Progress (update each week)

- en→fr Foundation (2026-12-06): English side of the 100 lessons (Haiku per week, Sonnet review per week, coordinator check of every week; runner work/tools/addbase/run.py with work/tools/addbase/fr-en.json), merged (bases: es it en), English book content/fr/appendix-foundation.en.txt by Opus, released as v1.16.8.
- en→fr Perfectionnement (2026-12-06): English side of the 70 lessons (same flow; brief builds on the English Foundation), merged, English book content/fr/appendix-perfectionnement.en.txt by Opus (221 rows checked), released as v1.16.9.
- en→fr Mastery (2026-12-07): English side of the 100 lessons, merged, English book content/fr/appendix-mastery.en.txt by Opus (228 rows checked; the Foundation and Perfectionnement English intros now name the later courses); Sonnet cohesion audit of the three English courses (cross-course references checked, grammar terms unified on the Foundation forms, 22 notes turned into pointers); released as v1.17.0. en→fr is a DONE pair. Next pair: en→nl (user, 2026-12-06), on the user's go; same runner (work/tools/addbase, a new config), one course after the other. Follow-ups in work/fr/en/followups.md.

- pt Mastery: done (100 lessons + book, released in v1.13.0, 2026-11-29).
- fr/es Foundation: all 100 lessons + book, released in v1.13.1.
- fr/es Perfectionnement: all 70 lessons + book, released in v1.13.2, 2026-11-29. Plan and brief:
  work/fr/es/perfectionnement.md, perf-writer.md. Merge: merge_stage.py . fr perfectionnement
  --from work/fr/es/perfectionnement --write (content/fr/perfectionnement-*.txt carry "bases: es").
- fr/es Mastery: all 100 lessons + book, released in v1.14.0, 2026-11-30. Plan and brief by Opus
  (work/fr/es/mastery.md, mastery-writer.md, STAGE=fr-mastery in cursor_week.sh); Haiku weekly,
  book brief work/fr/es/mastery-appendix.md (Opus). Merge: merge_stage.py . fr mastery --from
  work/fr/es/mastery --write (content/fr/mastery-*.txt carry "bases: es").
- Reviewer helpers (mine, not for writers) in work/tools/review/: rep.py (exact
  block replace, `<<<`/`===`/`>>>`, every old block whole lines or inside one
  line), scan.py (note quotes vs frase N, English/Italian in Portuguese lines,
  gerunds, você), revtab.py (revision table cells vs the week's dialogue),
  renum.py (renumber notes, --drop N).

Reference books: /home/plugga404/Documents/VS_files/personal/data/marea-books/ (moved from ~/Downloads
2026-12-02). Per-book analyses in work/analysis/ (Lo Spagnolo 1–100, German with ease 1–50, Espagnol
perfectionnement) and how the Lo Spagnolo recordings are built: work/analysis/spagnolo-audio.md.

## v1.16.1: texts follow the books' length curve (user, 2026-12-03)

User: follow the Assimil books' length and gradual growth; a later lesson is never shorter than
an earlier one; Foundation levels off around lesson 60, Perfectionnement similarly. Curve =
median words per lesson of the books in work/analysis/, smoothed: Foundation 35 (L1) → 90 (L20)
→ 125 (L40) → 150 (L60) → 155 level; Perfectionnement 200 → 255 (L20) → 320 (L40) level
(work/tools/lengthen_check.py CURVE; `--target <stage> <n>` prints a lesson's aim). Lessons under
0.9 of the curve were lengthened (originals kept word for word), revision lessons and Perf 34
(poem) untouched, Mastery untouched (beyond the books). 801 lessons in 62 chains, run headless
by work/tools/len2/run.py (claude -p: Haiku writers per week, Sonnet reviewer
work/LENGTHEN-REVIEW.md, gate, merge, commit; state.json, logs/). Brief: work/LENGTHEN-BRIEF.md
(updated for the curve, Perfectionnement and lessons 1–14). de, la, zh are first drafts, not
lengthened: they get the curve when their pair is written. Lesson: tools.Agent from the REPL
returns at launch (async), so a REPL script cannot wait for agents; use the headless runner.

## Pipeline to v1.16.0 (user, 2026-12-02: full auto, in this order)

USER, 2026-12-02 (final): v1.15.3 = Spanish lengthening + Spanish review fixes; v1.15.4 = every

   v1.15.4 (2026-12-03): every other course (fr es+it, pt, nl, vi, en) has Foundation 15–75 lengthened (Haiku per week, reviewed by diff, merges gated by lengthen_check), PASS-BRIEF passes on Foundation 1–100 (brackets + exercises), and its course-review fixes (Opus fixer per course). Released (CI green, 19 assets, installed). Next: v1.16.0 Italian→Spanish: setup done (work/es/it/PLAN.md, briefs, models, key section, figure_es --base it). Three streams in parallel (Foundation, Perfectionnement, Mastery), each week sequential, Haiku; REPL helpers itWeek/launchIt/itIdx. Before Foundation 99 / Mastery 99: make the English-speaker lines neutral (PLAN.md "Before"). DONE 2026-12-03: all 270 lessons with the Italian side merged (78e945c F, 2b54e05 P, 4627b2b M) and the three Italian books (f811fda, appendix-mastery.it.txt); v1.16.0 tagged. Open for later: English-side slips the it writers reported (wrong lesson refs in some notes.en), voices in older courses never audited systematically.
other course (fr es+it sides, pt, nl, vi, en) lengthened 15–75 + its review fixes; v1.16.0 =
Italian→Spanish complete (Foundation, Perfectionnement, Mastery + books). Then STOP and tell the user.

1. DONE 2026-12-02. Book notes: every Assimil book in marea-books/ analysed lesson by lesson into work/analysis/
   (BRIEF.md rules: structure in our words, no copied text). Scans OCR'd with tesseract from
   /home/plugga404/.local/share/marea-ocr (micromamba env, no sudo) into the scratchpad; the OCR text
   is deleted once the notes are checked (done: no 8-word overlap with the books left except
   proverbs, a suffix list, a preposition list and short titles). Cross-book lengths: PATTERNS.md,
   "Length across all the books". Finding: every Marea Foundation has Assimil's line counts but
   a half to a third of its words from lesson 15 (work/tools/audit.py). Asked the user whether to
   lengthen the Spanish dialogues 15–75 before it→es (pending).
2a. User, 2026-12-02: "yes every course should be proper go full auto": lengthen the Foundation
   dialogues 15–75 of EVERY course, Spanish first (before it→es), the others after v1.16.0.
   Spanish setup: copies work/es/en/lengthen/NNN.txt (originals in lengthen-orig/), brief
   work/es/en/lengthen-writer.md, checker work/tools/lengthen_check.py (targets per band, original
   lines kept word for word, last line last), extract_lessons.py. Haiku per week (15–20, 22–27,
   29–34, 36–41, 43–48, 50–55, 57–62, 64–69, 71–75; revisions untouched); I review each week, then
   figure_es.py --write on the files, marea --check, merge_stage.py . es foundation --from
   work/es/en/lengthen --write, cargo test → v1.15.3 when all 9 weeks are in. Then it→es
   Foundation v1.15.4, Perfectionnement v1.15.5, Mastery v1.16.0.
   Progress: 15–20 merged (1971c3d). Review steps per week: showDiff of "- "/en lines vs
   lengthen-orig, fix, lengthen_check.py, figure_es.py --write, pron_same.py (kept lines keep their
   pron), marea --check, merge, cargo test, commit. 22–27, 29–34, 36–41, 43–48, 50–55, 57–62, 64–69 merged (69 stays at 154 words: its original lines are already over the band); review fixes applied (14c83e5). All 9 weeks merged (b38dc50). PASS-BRIEF pass on 15–75 merged (83aff78); v1.15.3 released (CI green, 19 assets, installed locally). Local cargo test shows one failure only from the en fixer's uncommitted edits (`roll` in lesson 97); CI tests the committed tree. vi and pt review fixes committed (82cb577, 94ae334); fr review fixes + fr 15–20 merged (136d24c); pt 15–20 merged (2239b0e). vi 15–20 merged (4ae61c1). fr/pt/vi 22–27 merged (f129c3c). After figure_fr: sed "tus le "→"tu le "; after figure_pt: *gósh*→*gòsh*. Running: fr, pt, vi 29–34; en and nl fixers resumed after the limit (SendMessage); en and nl review fixes committed (64703b3, f24d949), their lengthen copies set up. Merged: pt 29–34, vi 29–34, fr 29–34. Lengthening 15–75 complete and merged for pt, vi, en, fr; passes merged for pt (925e840), vi (4be04b0), en (2a2ca9c), fr (e3b5285); cargo test 45 ok. nl lengthened to 69, 71–75 running, nl passes 1–14 and 76–100 running, 15–75 after. Then: README/HANDOFF, tag v1.15.4. Earlier note: fr up to 69 and nl up to 55 merged, fr 71–75 and nl 57–62 running. PASS-BRIEF passes running for pt (5 Sonnet batches), vi and en (3 each) in work/<lang>/passes (1–14, 76–100; -orig beside) and work/<lang>/lengthen (15–75); then merge_stage from both folders, ex check, cargo test. finishWeek in the REPL gates merges on lengthen_check (fr: never rebuild from -orig; lengthen-orig 56–75 refreshed with the fixer edits). pt: after figure_pt.py check gostar is gòsh (open o), the tool may write gósh. Wakeups: hourly :17 cron + one-shot 02:31 (session-only). Other courses: Opus review fixers launched 2026-12-02 for vi, en, nl, pt (edit content/ directly: set up their lengthen copies only after they finish) and fr (content/ + work/fr/lengthen 22–75, -orig in step). Passes (PASS-BRIEF.md: brackets + exercises) on 1–14 and 76–100 in work/es/en/passes/ (orig in passes-orig/), Sonnet; 15–75 after the lengthening.
2c. FIX PLAN from the reviews (work/audit/*.md, all 7 done 2026-12-02), per course, before its release:
   a) lengthening 15–75 (brief rules: frequent missing words work/freq/<lang>-missing.txt from
      tools/vocab_missing.py, literal brackets, no drills; es: vosotros/ustedes/nuestro);
   b) gloss pass Foundation 1–100: literal renderings in brackets where the structure differs
      (all courses lost them after ~lesson 14);
   c) exercise pass: ex1/ex2 items that copy a dialogue line become new sentences recombining
      the lesson (only met words; progression.py);
   d) every local finding of the course's report (wrong notes, tables, voices, translations);
   e) Mastery/Perf ex2 blanks that test words absent from the lesson (script) fixed;
   f) course-specific: es se habla/se venden one consistent label (59, 63, 79, 88, 94 "se bailan",
      97), first imperfect subjunctive sighting before 71, "(to a friend)" labels off Spanish lines;
      vi: rename the 11 titles of 1–25 copied from the book, rewrite Mastery 2–10 (translated from
      the English course), 61 thứ tư = miércoles; fr: Spanish-only content in the Italian base
      (P54, M33, M37, M96, M98 §5), drache/témoin notes; en: vocabulary (family, brother, parents,
      month, learn never met), grammar-drill lessons 31–87, Mastery 71–98 serial.
   Done: fr Foundation 78–80 culture.it lines (09690a7). es review fixes applied (14c83e5).
   Other courses (v1.15.4): generic brief work/LENGTHEN-BRIEF.md, copies work/<lang>/lengthen/ (+ -orig),
   missing words work/freq/<lang>-missing.txt; fr week 15–20 started in parallel with es (figure_fr.py, --base it). es-en review fixes 2026-12-02, uncommitted
   (cargo test ok, marea --check ok): 2.1 se rule (59, 63 in lengthen/, 79, 88, 94 se bailan, 97, appendix §17),
   2.4 all 209 Mastery ex2 blanks now from their lesson, 2.5 lesson 81 dialogue + quisiera in 62,
   2.6–2.15 local fixes, possessive table in 49, hundreds in 28, notes in line order (F, P, M).
   Left for lessons 43–48 (other writer): 44 note "never future after si" (whether-si), notes order 45/47/48.
   Appendix-foundation has no possessives section (nuestro/vuestro not added).
2b. User, 2026-12-02 ("either the length or other things"): sampled qualitative review of every
   course (es-en, fr-it, fr-es, pt-it, nl-it, vi-es, en-it) by Opus agents, brief work/QUALITY-AUDIT.md,
   reports in work/audit/<lang>-<base>.md (systematic vs local findings). Fix systematic findings
   course by course (Spanish before it→es; the others with their lengthening pass after v1.16.0).
2. Sampled quality check of the Spanish course (base of it→es) against the notes: scripts for the
   measurable rules (dialogue growth, revision every 7th, notes per lesson, figured line whole until
   28, active wave from 50, exercise shape) plus a read of a sample of lessons. Fix real deviations
   in place (never renumber) → patch release if anything changed.
3. Italian→Spanish (below, 2b) → v1.15.3 Foundation, v1.15.4 Perfectionnement, v1.16.0 Mastery.
4. Then sampled checks of the other courses (fr, pt, nl, vi, en), each against its own book → patches.

## The queue (user's order, full auto)

1. ~~Italian→Portuguese Padronanza (Mastery)~~: done, v1.13.0.
2. ~~Italian→French~~: done, v1.14.2, v1.14.3, v1.15.0 (2026-12-01).
2b. **Italian→Spanish** (next, user 2026-12-01): add the Italian base to the 270 Spanish lessons;
   patches after each course, then v1.16.0.
3. ~~English→French~~: done, v1.16.8, v1.16.9, v1.17.0 (2026-12-07). (user, 2026-12-06: go, full auto until the complete release): same three courses with English as base language → patches v1.16.8 / v1.16.9, then v1.17.0. Plan: work/fr/en/PLAN.md. Setup done 2026-12-06 (not committed): key section "For English speakers",
   figure_fr.py --base en (pron.en converted from pron.es), 270 working copies in work/fr/en/, briefs, shared.md,
   models Foundation 1–2, Perfectionnement 1, Mastery 1–2. Next: Foundation week 1 (lessons 3–7) with Haiku.
3b. **English→Dutch** (user, 2026-12-06: the pair after en→fr): the English base added to the Dutch lessons, the same way.
   Plan: work/nl/en/PLAN.md. Setup done 2026-12-07 (not committed): key section "For English speakers" in
   content/nl/pronunciation.md (Italian intro moved under its heading), figure_nl.py --base en (from the IPA,
   same words as pron.it; it output byte-identical), 270 working copies in work/nl/en/, briefs, shared.md
   (Foundation 100, Mastery 33, 65, 89 made neutral), models Foundation 1–2, Perfectionnement 1, Mastery 1–2,
   runner config work/tools/addbase/nl-en.json (with "leak"). Foundation: English side of the 100 lessons merged
   (b658b27); English book content/nl/appendix-foundation.en.txt by Opus, 2026-12-07 (226 grammar rows checked
   against the Dutch lines, 112 index topics, 898 words, 151 phrases; registered in src/appendix.rs; cargo test
   passes); lesson 96's Dutch lines made neutral (no Italian words); released as v1.17.1. Perfectionnement (full auto, same flow): English side of the 70 lessons merged
   (ac34b59, every week checked; Italian revision refs in 42, 49, 63, 70 fixed by script against the Dutch); English book
   content/nl/appendix-perfectionnement.en.txt by Opus (218 grammar rows checked, 92 index topics, 255 phrases; 4 wrong
   lesson refs fixed in the Italian book); released as v1.17.2. Mastery: English side of the 100 lessons merged (1e8b68a); English book
   content/nl/appendix-mastery.en.txt by Opus, 2026-12-08 (177 grammar rows checked against the Dutch lines, 110 index
   topics, 296 phrases; registered in src/appendix.rs; cargo test passes; Foundation/Perfectionnement English intros
   now say Mastery is ready; Italian book: 4 table examples and 5 phrase rows fixed against the lessons). Sonnet
   cohesion audit of the three English Dutch courses (5 cross-course refs fixed, grammar terms unified on the Foundation
   forms: het-word, particle, simple past; Mastery 33 keeps the Italian words its Dutch text names); released as v1.18.0.
   en→nl is a DONE pair. Next pair only on the user's go. Timed runs: work/tools/addbase/resume.sh (systemd-run
   timer), books: work/tools/addbase/book.sh PROMPTFILE LOG MODEL. Italian-side faults: work/nl/en/followups.md.
3c. **English→Vietnamese** (user, 2026-12-08: plan now, start later on the user's go): the English base added to the 270 Vietnamese lessons (only base so far: Spanish), the same way as en→nl.
   Plan: work/vi/en/PLAN.md. Setup done 2026-12-08 by Opus (headless, book.sh), checked and committed: key section "For English speakers" in content/vi/pronunciation.md,
   figure_vi.py --base en (pron.en converted from pron.es, --test; es output byte-identical), 270 working copies in work/vi/en/ (bases: es en; 52 missing pron.es
   lines of Foundation 1–13 filled), briefs, shared.md (Spanish-addressed Vietnamese lines made neutral: Foundation 100, Perfectionnement 13, Mastery 1, 66, 69, 99, 100),
   models Foundation 1–2, Perfectionnement 1, Mastery 1–2, runner config work/tools/addbase/vi-en.json (Spanish leak regex; Mastery overrides it so usted/del pass:
   run.py now reads a stage's own "leak"). Mastery 61 ex1 2–5 (Spanish where the Vietnamese belonged) fixed in content/vi too. Open Spanish-side faults: work/vi/en/followups.md.
   Foundation (2026-12-15): English side of the 100 lessons merged (da8c586; every week checked, voices fixed in 25, 45;
   71's «để anh lo» → «để cô lo»; Spanish-side fixes in 7, 8, 12), English book content/vi/appendix-foundation.en.txt by Opus
   (prompt work/vi/en/book-prompt.md; it also fixed 19 examples, 114 lesson lists and 3 index rows of the Spanish book), released as v1.18.2.
   Perfectionnement (2026-12-15/16): English side of the 70 lessons merged (1cf98ef; every week checked; voices of 58 fixed;
   Spanish 49 table row fixed), English book content/vi/appendix-perfectionnement.en.txt by Opus (106 grammar rows,
   81 index topics, 191 phrases; 3 Spanish book rows fixed), released as v1.18.3. Mastery (2026-12-16, user: "vai fino alla 1.19"): English side of the 100 lessons merged (edd3c26; every week checked;
   Vietnamese/Spanish fixes in 11, 14, 27, 38, 41, 49, 51, 54–56, 61–63, 66, 67, 72 (proverb «gió chẳng đừng», Spanish book too), 84, 87; list in
   work/vi/en/followups.md), English book content/vi/appendix-mastery.en.txt by Opus (162 grammar rows, 109 index topics, 285 expressions;
   4 Spanish book rows fixed; the English Foundation and Perfectionnement books say Mastery is ready), Sonnet cohesion audit of the three English
   courses (2 cross-course refs fixed, terms unified: reduplicated word, sentence particle, kinship word; 4 pointers to Foundation; kẻo, không sao
   aligned), released as v1.19.0. en→vi is a DONE pair. Open: Mastery 69 task and 70 notes keep the Spanish song of the shared model
   (the model text is about Spanish stress). Then Italian→Russian from scratch, DONE in v1.20.0 (see 3d).
   Started (user, 2026-12-15: go, after the v1.18.1 rebrand release): full auto, Foundation → v1.18.2, Perfectionnement → v1.18.3, Mastery + cohesion audit → v1.19.0 (runner: python3 -I work/tools/addbase/run.py . work/tools/addbase/vi-en.json <stage>).
3d. **Italian→Russian** (user, 2026-12-17: "fallo fino a 1.20", full auto): a NEW target written from scratch for Italian speakers,
   Foundation → v1.19.1, Perfectionnement → v1.19.2, Mastery + cohesion audit → v1.20.0. Reference book: Assimil "Le nouveau russe sans
   peine" (French edition, scan, 70 lessons), OCR'd and turned into our notes work/analysis/russe-01-35.md and russe-36-end.md; the user
   allowed deleting the zip from ~/Downloads once the notes exist (the PDF is kept in /home/plugga404/Documents/VS_files/personal/data/marea-books/russe/
   like the other books). Pipeline: Opus setup A (stress convention in the app, content/ru/pronunciation.md for Italian readers,
   work/tools/figure_ru.py, content/ru files, BUILTIN), Opus setup B (work/ru/it/ plan, briefs, models 001–002, runner config
   work/tools/addbase/ru-it.json; run.py's leak check now follows the config's "base"), then the weekly runner (Haiku writer, Sonnet review).
   Setup B done 2026-12-17: see work/ru/it/PLAN.md (plan, brief, REVIEW.md, models 001–002,
   ru-it.json; run.py's leak check now also reads the free-text sections; first_seen.py ignores stress marks).
   Foundation (2026-12-17/18): 100 lessons, every week checked (fixes in work/ru/it/followups.md), then an Opus check of every Russian
   line (57 stress forms, 5 grammar faults: work/ru/it/russian-check.md), merged into content/ru/foundation-*.txt; Italian book
   content/ru/appendix-foundation.it.txt by Opus (116 index topics, 1122 words, 127 phrases); released as v1.19.1. A language is
   offered only once its Foundation has 100 lessons (MAREA_DRAFTS=1 shows drafts). Perfezionamento setup by Opus (plan of 70 lessons,
   perf-writer.md, model 001, stage "perfectionnement" in ru-it.json); its runner started 2026-12-18.
   Perfezionamento (2026-12-18): 70 lessons, every week checked, then an Opus check of every Russian line
   (work/ru/it/russian-check-perf.md; it also found that the Foundation check had wrongly made хо́лодно into холо́дно: restored),
   merged; Italian book content/ru/appendix-perfectionnement.it.txt by Opus (417 grammar rows, 106 index topics, 253 phrases);
   released as v1.19.2. Padronanza setup by Opus (work/ru/it/mastery.md, mastery-writer.md, models 001–002, stage "mastery",
   a Mastery length curve in lengthen_check.py); its runner started 2026-12-18 (guard stage "ru-it mastery").
   **Stress check (2026-12-22):** two Padronanza lessons read word by word had wrong stresses that the Haiku writers, the Sonnet
   reviews and both Opus checks had let through, so work/tools/stress_ru.py now checks every mark against Wiktionary's 977,000
   Russian forms (--fix, --unknown, --say) and --context compares each sentence with the Silero model, which sees homographs
   (четы́ре сло́ва / слова́). Data and venv in ~/.local/share/marea-stress (not in the repo; the tool's docstring says how to rebuild).
   Corrected: 33 words in the Foundation and 245 in the Perfezionamento (both already released), 713 in Padronanza 1–49, the two
   books, the plans, nine weekly rules that taught a wrong stress and seven notes that explained one; released as v1.19.3.
   From week 8 the gate runs --fix (the mastery stage's "figure"), the brief gives writer and reviewer the tool, and week.sh prints
   its three lists: read them for every week. Lessons 1–42 were corrected inside the runner's commit 44294ca ("week 7").
   **Padronanza written and read** (2026-12-22): the 100 lessons, each week read by the coordinator (050–100 in full) and all of
   them by Opus (prompt work/ru/it/mastery-check-prompt.md; lists work/ru/it/russian-check-mastery-*.md, about 1,400
   corrections). Checks per file: stress_ru.py (it must print nothing), marea --check, lengthen_check.py, extra_checks.py on the
   three courses ("is not in" = a note quotes words the line does not have). Merged in content/ru/mastery-c1.txt and -c2.txt.
   Safety net: systemd user timer marea-guard (~/.config/systemd/user/marea-guard.{service,timer}, every 2 h and 10 min after boot)
   runs `resume.sh <stage>` for the stage named in ~/.config/marea-guard-stage when no runner is alive; the runner runs inside that
   service. Off since 2026-12-22, with the stage file empty: for the next pair write its stage there and run
   `systemctl --user enable --now marea-guard.timer`.
   **Book, audit, release** (2026-12-22): Italian book content/ru/appendix-mastery.it.txt by Opus (18 sections, 253 table rows,
   189 index topics, 367 expressions; prompt work/ru/it/book-prompt-mastery.md), read by the coordinator; Sonnet cohesion audit of
   the three courses (work/ru/it/cohesion-audit.md: one set of grammar terms, one transliteration; the open points are decided at
   its end); then work/tools/lt_check.py (LanguageTool, offline) and a rule on prepositions, now in stress_ru.py, found seven
   faults that every reading had let through (list in followups.md). Released as v1.20.0.
   **Before the next release of any pair run lt_check.py on its stages** and read the findings: 40 seconds for 270 lessons.
   Pictures without touching the desktop: `env -u WAYLAND_DISPLAY MAREA_HOME=DIR xvfb-run -a target/release/marea --screenshot out.png
   --open study:4` (a progress.json in DIR picks the base, course and lesson; src/app.rs, App::new, lists what --open takes).
   App: the light theme's sidebar is now one shade deeper than the page with dark text (was near-black), v1.19.1; Cyrillic titles
   are bold like the Latin ones (Archivo has no Cyrillic: Noto Sans Bold is its first fallback), v1.20.0.
3e. **Italian→German** (user, 2026-12-22): a NEW target written from scratch, as 3d. **Setup A done 2026-12-22, checked by the coordinator**
   (prompt work/de/it/setup-a-prompt.md): key content/de/pronunciation.md (registered in src/store.rs), work/tools/figure_de.py,
   work/tools/check_de.py, the eight header-only course files (bases: it; the old three-base drafts are in work/de/old-drafts/),
   voices.py knows German, a typed ae/oe/ue counts as an accent slip like ss for ß (src/practice.rs).
   Both tools read ~/.local/share/marea-german/german.sqlite: the two Wiktionary extracts of kaikki.org, English and German edition
   (the German one has the sounds of 990,000 forms); rebuild in a minute with check_de.py --build. The way nouns and verbs are written
   in the notes is in content/FORMAT.md, "German". Signs: š for sch, ç for ich, χ for ach, one ø and one ü, ‣ for every long vowel,
   also in the second part of a compound.
   Names of the cast go in figure_de.py's FIX and in work/tools/names.json.
   **Setup B done 2026-12-22** (prompt work/de/it/setup-b-prompt.md): the plan work/de/it/foundation.md (100 blocks; its bullets are
   single lines, so check_de.py reads every German quotation in it), the brief writer.md, REVIEW.md, PLAN.md (the pipeline to v1.21.0
   and the commands to start), the models 001 and 002, the config work/tools/addbase/de-it.json. run.py has a "check" command in the
   gate (check_de.py for German), week.sh prints the German lists, lt_check.py checks German as de-DE; LanguageTool is in
   ~/.local/share/marea-german/LanguageTool-6.6.
   **Neither check_de.py nor LanguageTool sees the case a verb wants (ich helfe die Frau) nor the place of the verb (weil ich habe keine
   Zeit)**: the reviewer reads every line for these two and says so in the report; the coordinator checks that it did.
5. **Later (user, 2026-12-05): Arabic and Russian** as new target languages; not scheduled. Typing is ready
   (src/keyboard.rs, v1.16.4: letter row, phonetic Latin keys for ru/ar, native layouts passed through).
   v1.16.5: on-screen keyboard, the system's layout asked (Windows, macOS, Linux desktops), Arabic display
   (src/script.rs word/run reordering; egui 0.36 already joins letters via HarfBuzz), Noto Sans Arabic,
   ru/ar in LANGS with voices, speech recognition and number words; de/it second voices. Only settings:
   no ru/ar lessons. v1.16.6 fixed both limits: every ui.label goes through script::label (lines broken
   by measured words in logical order, then reordered, Arabic paragraphs flush right); Arabic answer
   fields draw their own text and cursor over a transparent TextEdit (keyboard::draw_rtl). Fill-in rows
   wrap from the right for Arabic (script::wrapped). v1.16.7: Arabic fields take the arrows (left moves left),
   clicks and drags on what is drawn, paint their selection; every field with Arabic (editor, searches)
   uses keyboard::field; one-line fields scroll to the cursor; tooltips with titles via script::one_line.
   Gotcha: never call Response::has_focus (or anything taking the context) inside ctx.data_mut: deadlock.
4. **English→Italian: LAST of all** (user, 2026-12-05: Italian as a target language after every other pair): same, Italian as target language with English base → patches, then the next minor.
   Italian is not yet a target language in the app: it needs a course id, a
   pronunciation key (content/it/pronunciation.md for English readers), the speech
   language (src/speech.rs already has "it" number words), a voice, and the
   language offered only once its Foundation is complete (like pt).

Release numbering (memory release-numbering.md): a new minor only when a pair has
all three courses with books; a patch as soon as each course with its book is done;
2.0.0 at 24 pairs. Never move existing tags.

3f. **Italian→Chinese** (user, 2026-12-25): a NEW target written from scratch, as 3d and 3e. The reference book (Chinese with Ease, scans and
   audio, from the user's Drive) is in /home/plugga404/Documents/VS_files/personal/data/marea-books/chinese, never in the repository; notes on its
   105 lessons: work/analysis/chinese-ease-*.md. Three lines as in the book: characters, pinyin (`pron:`), Italian; no figured line. 不 and 一
   are written with the tone they are said with, two third tones are not. **Setup A and B done and checked by the coordinator 2026-12-25**:
   check_zh.py (readings, tones, characters, measure words, from CC-CEDICT, Wiktionary, the HSK list and Unihan in
   ~/.local/share/marea-chinese/), pinyin_zh.py (writes the pinyin), plan_zh.py (plan and lessons against each other, forms used too early).
   The plan holds the whole Chinese dialogue of all 100 lessons, read by the coordinator before the start: the writer copies it and writes the
   Italian side. No tool sees 在/再, 他/她, a sentence nobody would say: every Chinese sentence is read one by one.
   App: Noto Sans SC is bundled, typed answers in characters or pinyin, lines never start with a comma. One Chinese voice, a woman's
   (huayan), which cannot say xiong, qiong, jiong (work-around for 儿 and 便宜 in src/audio.rs).
3g. **Italian→Arabic** (user, 2026-12-30): a NEW target written from scratch, as 3f. The reference book (L'arabe sans peine, tome 1, a scan of 42
   lessons, in the reference folder outside the repository) was studied into work/analysis/arabe-01-42.md. Setup A (Opus, 2026-12-30): check_ar.py
   (morphology database, Wiktionary, KELLY) and translit_ar.py, src/arabic.rs (each word respelled as it sounds, because the engine puts its own
   vowels on Arabic), the box that hides the vowels, content/ar with headers only. The Arabic is written with its inner vowels, and an ending only
   where it is said: transliteration and voice follow the text. My review scripts are in work/tools/coord (they were lost once with /tmp).

## Writer: Haiku (user's choice for these chats)

Each week (7 lessons) is written by one **Haiku** subagent (Agent tool, `model: "haiku"`,
general-purpose), strictly in sequence. Its prompt = the text of the matching branch
of work/tools/cursor_week.sh (for pt-mastery: the `pt-perfectionnement|pt-mastery`
branch with C=mastery, W=mastery-writer.md), with FIRST/LAST filled in. Codex is an
alternative only if the user asks (`CODEX=1 STAGE=pt-mastery bash work/tools/cursor_week.sh 1 7`;
on "usage limit" in the log, ask the user to reset).

Subagents never run on Fable; Opus at most, always with an explicit model.

## My job each week (never skip)

1. Read the plan block for the week (`sed -n '/^## Week N/,/^## Week N+1/p' work/<lang>/<base>/<stage>.md`).
2. Review every lesson against the plan, one by one: facts, plot coherence, the
   plan's last line really last (nothing after it, twist not given away earlier),
   line counts, target language norm (European Portuguese: no Brazilianisms
   unless named as Brazilian), Italian correct and with no target-language words,
   notes in text order with correct frase numbers and true grammar claims, Foundation
   references real (grep the Foundation lesson), exercise blanks with one answer.
   Expect to rewrite 3–6 lessons a week; Codex/Haiku often add moralising lines,
   wrong grammar notes and course references inside dialogue lines.
3. Rebuild the revision lesson (every 7th) from the final texts.
4. Checks: `target/release/marea --check FILE`, `python3 -I work/tools/extra_checks.py FILES`
   (only "Revisão" repeated is OK), `python3 -I work/tools/progression.py . pt/it mastery A B | grep "not met"`.
5. Append "## Rules added after week N" (the week's mistakes) to the writer brief.
6. Merge: `python3 -I work/tools/merge_stage.py . pt mastery --from work/pt/it/mastery --write`,
   `cargo test --release --locked` (39 pass, 6 ignored), commit (the merged content/… files and the
   changed briefs, tools and HANDOFF in work/; .gitignore keeps builds and logs out), push.

Edit with Python scripts (`python3 -I - <<'EOF'`, `assert s.count(a)==1` before replace)
or full-file heredocs. Never run `cargo fmt`.

## Book (after each course)

`python3 -I work/tools/appendix_draft.py . pt/it mastery work/pt/it/appendix-mastery`
gives forms.tsv and grammar.tsv. An **Opus** agent writes
content/<lang>/appendix-<stage>.<base>.txt modelled on the same stage's book of a
finished pair (content/nl/appendix-mastery.it.txt for Mastery; content/en/appendix-mastery.it.txt),
registers it in BUILTIN in src/appendix.rs, and must pass `builtin_appendices_match_their_lessons`.
I then verify every grammar-table example is an exact substring of its lesson
(script used for pt Perfectionnement: collect `- ` lines per lesson, strip `[ ]`, check each
table row's Esempio against the cited lessons) and read the intro and several sections.

## Release steps

1. Update README.md (the per-language sentence near line 55) and memory
   (content-one-pair-at-a-time.md, MEMORY.md line).
2. Commit, `git tag vX.Y.Z`, `git push origin main`, `git push origin vX.Y.Z`.
3. `gh run watch <id> --repo Matteo404404/marea --exit-status` (run in background;
   use a tracked background task, never a self-matching pgrep loop).
4. `gh release view vX.Y.Z --repo Matteo404404/marea --json assets` → 15 assets
   (no old-named files since v1.18.1, user 2026-12-15). Never change the Inno AppId.
5. `sh packaging/install.sh`. To check it, compare with the build (`cmp ~/.local/bin/marea target/release/marea`): there is no
   `--version`, any unknown option opens the app on the user's own profile.
6. Showcase check (CLAUDE.md rule): portfolio facts live in
   /home/plugga404/Documents/VS_files/personal/projects/Matteo404404.github.io/projects.json
   (Marea: "270 lessons per language"); run the showcase skill only if a published fact changes.

## New pair from scratch (French, then English base, then Italian target)

Follow the path used for Portuguese (see memory content-one-pair-at-a-time.md and
method-follows-assimil.md): read the reference books' structure in /home/plugga404/Documents/VS_files/personal/data/marea-books/ (structure only,
never copy text; writers never open the PDFs), write the plan (work/<lang>/<base>/foundation.md),
the writer brief (writer.md; copy work/pt/it/writer.md and adapt), the pronunciation key for the
base language's readers (content/<lang>/pronunciation.md, registered in PRONUNCIATION in src/store.rs)
and the figure tool (work/tools/figure_<lang>.py; figure_pt.py is the model), add a runner branch in
cursor_week.sh, then weeks of 7 as above. content/fr already holds 13 old sample lessons to replace.
Then Perfezionamento (perfectionnement.md + perf-writer.md) and Padronanza (mastery.md + mastery-writer.md).

## New base for an existing target (e.g. French for Italian readers, then English readers)

No new dialogues: the course gains a base (rule in content/FORMAT.md and work/BRIEF.md, "Adding a base").
1. Key: add a "## ... (<Language> readers)" section to content/<lang>/pronunciation.md (reader_part in
   src/app.rs picks the reader's section) and a figure mode for that reader in work/tools/figure_<lang>.py.
2. Brief: work/<lang>/<base>/writer.md (copy the first base's, replace the reader-specific rules; the
   BRIEF.md section "Adding a base" applies).
3. Copy each lesson to work/<lang>/<base>/<stage>/NNN.txt with header "bases: <old> <new>"; marea --check
   then lists what is missing. Add a runner branch in cursor_week.sh.
4. Weekly loop as above (Haiku, 7 lessons, reviewer checks every week); merge with
   work/tools/merge_stage.py . <lang> <stage> --from work/<lang>/<base>/<stage> --write.
   A target line that needs changing for the first base's sake is changed once, for every base.
5. Book per stage: content/<lang>/appendix-<stage>.<base>.txt, then its include_str! line in BUILTIN in
   src/appendix.rs.
6. When a whole stage has the base, add it to "bases:" in every file of that stage (the app reports files
   that disagree) and check the name.<base> lines. Run cargo test --release --locked.
7. Release a patch per finished stage; a minor when all three stages have the base.

## Standing rules

- Lesson content original; never invent legends, traditions or anecdotes about real things.
- Name files to the user as full absolute paths from /home/plugga404/, nothing right after the path.
- Never read real credentials; the user's email is private.
- Keep MEMORY.md an index under 30 lines.
- Push and release are authorized; full auto, stay on 1.x.
