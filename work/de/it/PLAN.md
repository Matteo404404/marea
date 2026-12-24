# Italian→German: the pipeline to v1.21.0

> **GO (user, 2026-12-23: "vai col tedesco, full auto fino a mastery compreso")**: full auto through the three courses, their books and releases, to v1.21.0. The weeks stay in order, each one checked by the coordinator.

A new target written from scratch for Italian speakers. The course has only the Italian base. Foundation → v1.20.2, Perfectionnement → v1.20.3, Mastery + cohesion audit → v1.21.0.

## Setup (done)

- A (Opus, 2026-12-22): the key content/de/pronunciation.md, work/tools/figure_de.py (`FILES --write`, `--say`, `--test`), work/tools/check_de.py (genders, plurals, endings, spelling against Wiktionary; `--unknown`, `--say`, `--test`), content/de/*.txt with their headers only, registration.
- B (Opus, 2026-12-22): the plan work/de/it/foundation.md (100 blocks, the grammar path table at its top), the brief work/de/it/writer.md, the reviewer's rules work/de/it/REVIEW.md, the models work/de/it/foundation/001.txt and 002.txt, the runner config work/tools/addbase/de-it.json. Changes to the tools:
  - work/tools/addbase/run.py: a stage may have a "check" command; whatever it prints fails the gate (German: check_de.py). The other configs have none and run as before.
  - work/tools/addbase/week.sh: for de-*, check_de.py, its `--unknown` list, the words figure_de.py refuses, LanguageTool on the week's files.
  - work/tools/lt_check.py: German is checked as de-DE (plain "de" has no spelling check); the rule on two sentences beginning alike is off.
  - work/tools/check_de.py: a reflexive verb's forms are checked too («sich freuen, freute sich, hat sich gefreut»).
  - work/tools/figure_de.py: "Luca." at the end of a sentence is no longer read as "Lucirca" (the short form "ca."); the plan's names and «dreieinhalb» in FIX; work/tools/names.json has Bruno, Eva, Peter, Thomas.
- LanguageTool 6.6 (needs java) is in /home/plugga404/.local/share/marea-german/LanguageTool-6.6 beside the dictionary; if it is missing: https://languagetool.org/download/LanguageTool-stable.zip

## To start (go given 2026-12-23)

From /home/plugga404/Documents/VS_files/personal/projects/marea:

1. The working tree is clean and pushed (setup B committed), the build is current, the tools answer:

   ```
   git status --short
   cargo build --release --locked
   python3 -I work/tools/check_de.py --test
   python3 -I work/tools/figure_de.py --test
   ls ~/.local/share/marea-german/LanguageTool-6.6/languagetool-commandline.jar
   ```

2. The weeks (15: 3–7, 8–14 ... 92–98, 99–100), in the background:

   ```
   nohup work/tools/addbase/resume.sh de-it foundation &
   ```

   It is `python3 -I work/tools/addbase/run.py . work/tools/addbase/de-it.json foundation` with its log in work/tools/logs/de-it-foundation-runner.log. Resumable: the state is in work/tools/addbase/state-de-it-foundation.json (absent until the first start). It commits and pushes each week that passes and stops at the first week that fails the gate twice.

3. To hear when a week is done: `work/tools/addbase/watch.sh de-it-foundation de-it.json`

## Foundation (to v1.20.2): DONE 2026-12-23

1. Per week: Haiku writes the new files from the plan's blocks; Sonnet reviews by REVIEW.md and adds "Rules added after week N" to writer.md; the gate: figure_de.py `--write`, `marea --check` "ok, 1 lessons" for every file, check_de.py prints nothing, the Italian leak regex; one Sonnet fix if it fails; then commit and push.
2. The coordinator checks every week (work/HANDOFF.md, "My job each week"), starting from `work/tools/addbase/week.sh de-it foundation N`:
   - **every German line for the case the verb wants and the place of the verb**: neither check_de.py nor LanguageTool sees them (planted faults: «ich helfe die Frau», «weil ich habe keine Zeit», «heute ich gehe»). The review log must have the line with the count for each lesson;
   - its lists: doubtful words, words with no figure (names go in FIX of figure_de.py and in names.json; other words are changed or figured by hand), LanguageTool;
   - the plan's last line last and not given away; the revision lesson a new scene;
   - `python3 -I work/tools/progression.py . de/it foundation 1 N`, `python3 -I work/tools/lengthen_check.py work/de/it/foundation work/de/it/foundation A B`, `python3 -I work/tools/extra_checks.py work/de/it/foundation/*.txt`, `python3 work/tools/voices.py work/de/it/foundation --check`;
   - the one fact the plan marks "to check with a source": the opening hour of the Fischmarkt (50).
3. Merge: `python3 -I work/tools/merge_stage.py . de foundation --from work/de/it/foundation --write`, then `cargo test --release --locked`.
4. Book: content/de/appendix-foundation.it.txt by Opus after the merge (`python3 -I work/tools/appendix_draft.py . de/it foundation work/de/it/appendix-foundation` for forms.tsv and grammar.tsv; model content/nl/appendix-foundation.it.txt; registered in BUILTIN in src/appendix.rs; must pass builtin_appendices_match_their_lessons; check_de.py on it).
5. Release v1.20.2 (work/HANDOFF.md, "Release steps"): with 100 lessons German appears in the app for Italian readers.

## Perfectionnement (to v1.20.3): DONE 2026-12-23

1. Setup C (Opus), planned from the finished Foundation and from work/analysis/perf-allemand-01-27.md and perf-allemand-28-end.md: work/de/it/perfectionnement.md (70 lessons, B2 1–45, C1 46–70), work/de/it/perf-writer.md, the model work/de/it/perfectionnement/001.txt, stage "perfectionnement" in de-it.json (no figured lines: "figure" empty; "check" as in Foundation). Models of form: the same files in work/ru/it/.
2. Weeks: `work/tools/addbase/resume.sh de-it perfectionnement`, checked each week as above.
3. Merge, book content/de/appendix-perfectionnement.it.txt, release v1.20.3.

## Mastery and cohesion audit (to v1.21.0): DONE 2026-12-24

1. Setup D (Opus): work/de/it/mastery.md (100 lessons, C1 1–25, C2 26–100), work/de/it/mastery-writer.md, the models 001 and 002, stage "mastery" in de-it.json.
2. Weeks: `work/tools/addbase/resume.sh de-it mastery`, checked each week as above.
3. Merge, book content/de/appendix-mastery.it.txt.
4. Cohesion audit of the three courses: references across courses, one Italian term per grammar point in the lessons and the books, no scene, character or last line used twice, the length curves joined; LanguageTool on all three stages (`python3 -I work/tools/lt_check.py ~/.local/share/marea-german/LanguageTool-6.6 de it foundation perfectionnement mastery`). Fixes in place, then `cargo test --release --locked`.
5. Release v1.21.0: German for Italians complete, all three courses.

## Culture facts checked with a source (2026-12-23, lessons 1-91)

Web search, no correction needed: Fischmarkt 1703 (hamburg.de), Spaghettieis, Mannheim 1969, Fontanella "secondo la versione più diffusa" because a rival claim exists (dpa), electronic sick note 2023 (TK, IHK), Schildbürger 1598, the second edition of the Lalebuch of 1597 (Wikipedia), Erdäpfel and Marillen in the EU protocol of 1995 (RIS, Der Standard), Melitta Bentz 1908 (DPMA), Hansaplast 1922 (Beiersdorf), marks changed with no time limit at 1.95583 (Bundesbank), the Dassler split of 1948, Adidas registered on 18 August 1949 (adidas-group.com). The other culture notes carry general knowledge, not looked up.

Lessons 78-91, no correction needed: Loreley 132 m, Brentano 1801 and Heine 1824 (some sources say 1800 and 1823), Cologne Cathedral 1248, 1322, 1842, 1880, tallest building until the Washington Monument of 1884, the crane on the south tower (koelner-dom.de, Structurae, Wikipedia). The end of the works is given as 1473 for the tower and 1560 for the rest: "Im 16. Jahrhundert wurde nicht mehr gebaut" stays. Deposit: 25 cents on throwaway, 8 or 15 on refillable (Verbraucherzentrale).
