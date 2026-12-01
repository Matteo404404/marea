#!/bin/bash
# Writes one week of English Perfectionnement (or, with STAGE=mastery, Mastery)
# lessons with the Cursor agent CLI
# (the user's Cursor subscription), headless. Usage: cursor_week.sh FIRST LAST [MODEL]
# PROMPT_FILE=file runs that prompt instead. Output goes to work/tools/logs/week-FIRST-LAST.log; the reviewer checks every
# lesson afterwards, as for any writer.
set -euo pipefail
REPO=$(cd "$(dirname "$0")/../.." && pwd -P)  # the repository root
A=$1; B=$2; MODEL=${3:-grok-4.7-medium}
mkdir -p "$REPO/work/tools/logs"
printf -v FA "%03d" "$A"; printf -v FB "%03d" "$B"
PREV=$((A - 7)); printf -v FP "%03d" "$PREV"; printf -v FPE "%03d" $((A - 1))
if [ "${STAGE:-perfectionnement}" = pt-perfectionnement ] || [ "${STAGE:-perfectionnement}" = pt-mastery ]; then
C=${STAGE#pt-}; W=perf-writer.md; [ "$C" = mastery ] && W=mastery-writer.md
PROMPT="You write lessons $A–$B of the $C course of European Portuguese for Italian speakers, in the repository $REPO.

Your full instructions are in work/pt/it/$W: read it first and follow it exactly, including every section \"Rules added after week N\" at its end (the mistakes of the last weeks, the ones most often broken). It lists what to read and in which order, the lesson format, the rules and the checks to run before you finish. The plan is work/pt/it/$C.md: your lessons are its blocks \"### $A\" to \"### $B\". The approved lessons are in work/pt/it/$C/: read all of the previous week ($FP.txt to $FPE.txt) and enough earlier ones to match their voice, length and format exactly.

Write work/pt/it/$C/$FA.txt to $FB.txt, one file per lesson. Everything original: never open any PDF or reference course book, and never invent a legend, tradition or anecdote about a real place, person or work.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. Run only the commands the brief allows.

Work strictly in order, one lesson at a time, and run the brief's checks. At the end report briefly as the brief says."
elif [ "${STAGE:-perfectionnement}" = nl-foundation ]; then
PROMPT="You write lessons $A–$B of the Dutch Foundation course for Italian speakers (standard Netherlands Dutch), in the repository $REPO.

Your full instructions are in work/nl/it/writer.md: read it first and follow every rule, including everything it tells you to read (work/BRIEF.md sections, METHOD.md section 1, content/FORMAT.md, work/PATTERNS.md, the key content/nl/pronunciation.md). The plan is work/nl/it/foundation.md: your lessons are its blocks \"### $A\" to \"### $B\". Lessons already written and approved are in work/nl/it/foundation/: read all of them (at least the two weeks before yours) to reuse their words and match their voice, length and format exactly.

Write work/nl/it/foundation/$FA.txt to $FB.txt, one file per lesson. Every 7th lesson is the revision lesson of the six before it: its dialogue is a NEW little scene between two people, never a montage of the week's lines. Never write pron.it lines by hand: the figure tool adds them. Italian text stays Italian: no Dutch words used as Italian words.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. The only commands you may run besides reading files and grep are: target/release/marea --check work/nl/it/foundation/NNN.txt ; python3 -I work/tools/figure_nl.py work/nl/it/foundation/NNN.txt --write ; python3 -I work/tools/progression.py . nl/it foundation 1 $B

Work strictly in order, one lesson at a time. Run the figure tool and the checker on each file and fix everything the checker reports. At the end report briefly as writer.md says."
elif [ "${STAGE:-perfectionnement}" = fr-foundation ]; then
PROMPT="You write lessons $A–$B of the French Foundation course for Spanish speakers (standard French of France; all Spanish text in the Spanish of Spain), in the repository $REPO.

Your full instructions are in work/fr/es/writer.md: read it first and follow every rule, including everything it tells you to read (work/BRIEF.md sections, METHOD.md section 1, content/FORMAT.md, work/PATTERNS.md, the key content/fr/pronunciation.md). The plan is work/fr/es/foundation.md: your lessons are its blocks \"### $A\" to \"### $B\". Lessons already written and approved are in work/fr/es/foundation/: read all of them (at least the two weeks before yours, $FP.txt to $FPE.txt) to reuse their words and match their voice, length and format exactly; 001.txt and 002.txt are the model.

Write work/fr/es/foundation/$FA.txt to $FB.txt, one file per lesson. Every 7th lesson is the revision lesson of the six before it: its dialogue is a NEW little scene between two people, never a montage of the week's lines. Never write pron.es lines by hand: the figure tool adds them. Spanish text stays Spanish: no French words used as Spanish words.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/, the plan, the brief or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/es/foundation/NNN.txt ; python3 -I work/tools/figure_fr.py work/fr/es/foundation/NNN.txt --write ; python3 -I work/tools/figure_fr.py --say \"French words\" ; python3 -I work/tools/progression.py . fr/es foundation 1 $B ; python3 -I work/tools/first_seen.py work/fr/es/foundation 'PATTERN'

Work strictly in order, one lesson at a time. Run the figure tool and the checker on each file and fix everything the checker reports. At the end report briefly as writer.md says."
elif [ "${STAGE:-perfectionnement}" = fr-it-perfectionnement ]; then
PROMPT="You add the Italian side to lessons $A–$B of the French Perfectionnement course (standard French of France, B2 to C1), first written for Spanish speakers, in the repository $REPO. The Italian side is an adaptation for Italian speakers, not a translation of the Spanish.

Your full instructions are in work/fr/it/perf-writer.md: read it first, and through it work/fr/it/writer.md with every section \"Rules added after week N\" at the end of both. Lessons already completed in work/fr/it/perfectionnement/ are the model (at least $FP.txt to $FPE.txt, if they exist).

Edit only work/fr/it/perfectionnement/$FA.txt to $FB.txt, and in them only add the Italian lines (title.it, it:, sounds.it, notes.it, culture.it, aside.it). The French lines, voices:, refs: and every es line stay exactly as they are. No pron lines. Italian text stays Italian: no French words used as Italian words, no Spanish left.

Strict limits: never touch src/, content/, work/tools/, the briefs or any other file. Never run git or cargo. Never open any PDF or reference course book. The only command you may run besides reading files and grep is: target/release/marea --check work/fr/it/perfectionnement/NNN.txt

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports; go through the review checklist for each lesson. At the end report briefly as perf-writer.md says."
elif [ "${STAGE:-perfectionnement}" = fr-it-mastery ]; then
PROMPT="You add the Italian side to lessons $A–$B of the French Mastery course (standard French of France, C1 to C2), first written for Spanish speakers, in the repository $REPO. The Italian side is an adaptation for Italian speakers, not a translation of the Spanish.

Your full instructions are in work/fr/it/mastery-writer.md: read it first, and through it work/fr/it/perf-writer.md and work/fr/it/writer.md with every section \"Rules added after week N\" at the end of all three. Lessons already completed in work/fr/it/mastery/ are the model (001.txt and 002.txt, and at least $FP.txt to $FPE.txt, if they exist).

Edit only work/fr/it/mastery/$FA.txt to $FB.txt, and in them only add the Italian lines (title.it, it:, notes.it, task.it, rubric.it, aside.it). The French lines, voices:, refs: and every es line stay exactly as they are. No pron lines. Italian text stays Italian: no French words used as Italian words, no Spanish left.

Strict limits: never touch src/, content/, work/tools/, the briefs or any other file. Never run git or cargo. Never open any PDF or reference course book. The only command you may run besides reading files and grep is: target/release/marea --check work/fr/it/mastery/NNN.txt

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports; go through the review checklist for each lesson. At the end report briefly as mastery-writer.md says."
elif [ "${STAGE:-perfectionnement}" = fr-it-foundation ]; then
PROMPT="You add the Italian side to lessons $A–$B of the French Foundation course (standard French of France), first written for Spanish speakers, in the repository $REPO. The Italian side is an adaptation for Italian speakers, not a translation of the Spanish.

Your full instructions are in work/fr/it/writer.md: read it first and follow every rule, including everything it tells you to read (content/FORMAT.md, the Italian section of the key content/fr/pronunciation.md) and every section \"Rules added after week N\" at its end. Lessons already completed in work/fr/it/foundation/ are the model: 001.txt and 002.txt, and all the finished weeks before yours (at least $FP.txt to $FPE.txt); reuse their Italian and match their voice, length and format exactly.

Edit only work/fr/it/foundation/$FA.txt to $FB.txt, and in them only add the Italian lines (title.it, it:, sounds.it, notes.it, culture.it, aside.it). The French lines, voices:, refs: and every es line stay exactly as they are. Never write pron.it lines by hand, except to mirror a hand correction of pron.es as the brief says. Italian text stays Italian: no French words used as Italian words, no Spanish left.

Strict limits: never touch src/, content/, work/tools/, the brief or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/it/foundation/NNN.txt ; python3 -I work/tools/figure_fr.py --base it work/fr/it/foundation/NNN.txt --write ; python3 -I work/tools/figure_fr.py --base it --say \"French words\"

Work strictly in order, one lesson at a time. Run the figure tool and the checker on each file and fix everything the checker reports; go through the brief's review checklist for each lesson. At the end report briefly as writer.md says."
elif [ "${STAGE:-perfectionnement}" = vi-foundation ]; then
PROMPT="You write lessons $A–$B of the Vietnamese Foundation course for Spanish speakers (northern Vietnamese), in the repository $REPO.

Your full instructions are in work/vi/es/writer.md: read it first and follow every rule. The plan is work/vi/es/foundation.md: your lessons are its blocks \"### $A\" to \"### $B\". Lessons already written are in work/vi/es/foundation/: read all of them before writing, to reuse their words and match their format.

Write work/vi/es/foundation/$FA.txt to $FB.txt, one file per lesson. Every 7th lesson is the revision lesson of the six before it. Its dialogue is a NEW little scene between two people, as in 035.txt and 042.txt, never a montage of the week's lines. No Vietnamese words inside Spanish sentences. Nobody says vâng, dạ or ạ to someone younger.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. The only commands you may run besides reading files and grep are: target/release/marea --check work/vi/es/foundation/NNN.txt and python3 work/tools/figure_vi.py work/vi/es/foundation/NNN.txt

Work strictly in order, one lesson at a time. Run the checker on each file and fix everything it reports. At the end report briefly as writer.md says."
elif [ "${STAGE:-perfectionnement}" = vi-perfectionnement ]; then
PROMPT="You write lessons $A–$B of the Vietnamese Perfectionnement course for Spanish speakers (northern Vietnamese, B2 to C1), in the repository $REPO.

Your full instructions are in work/vi/es/perf-writer.md: read it first and follow every rule. The plan is work/vi/es/perfectionnement.md: your lessons are its sections \"### $A\" to \"### $B\". Lessons already written and approved are in work/vi/es/perfectionnement/: read all of the previous week ($FP.txt to $FPE.txt, if they exist) to match their voice, length and format exactly.

Write work/vi/es/perfectionnement/$FA.txt to $FB.txt, one file per lesson. The last lesson of the week is the revision lesson of the six before it. Word lessons end their notes with the expression list. Exercise 1 sentences are new, never copies of text lines. No Vietnamese words used as Spanish words inside Spanish sentences. Nobody says vâng, dạ, ạ or thưa to someone younger.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. The only command you may run besides reading files and grep is: target/release/marea --check work/vi/es/perfectionnement/NNN.txt

Work strictly in order, one lesson at a time. Run the checker on each file, reread each lesson against the checks in perf-writer.md, and verify every Fundamentos reference and every \"(lección N, nota M)\" reference by opening the cited text. At the end report briefly as perf-writer.md says."
elif [ "${STAGE:-perfectionnement}" = fr-perfectionnement ]; then
PROMPT="You write lessons $A–$B of the French Perfectionnement course for Spanish speakers (standard French of France, B2 to C1; all Spanish text in the Spanish of Spain), in the repository $REPO.

Your full instructions are in work/fr/es/perf-writer.md: read it first and follow every rule, including every section \"Rules added after week N\" at its end. The plan is work/fr/es/perfectionnement.md: your lessons are its sections \"### $A\" to \"### $B\". Lessons already written and approved are in work/fr/es/perfectionnement/: read all of the previous week ($FP.txt to $FPE.txt, if they exist) to match their voice, length and format exactly.

Write work/fr/es/perfectionnement/$FA.txt to $FB.txt, one file per lesson. The last lesson of the week is the revision lesson of the six before it. Word lessons end their notes with the expression list. Exercise 1 sentences are new, never copies of text lines. Spanish text stays Spanish: no French words used as Spanish words. Never run figure_fr.py on a lesson file: no pron lines in this course.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/, the plan, the brief or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/es/perfectionnement/NNN.txt ; python3 -I work/tools/progression.py . fr/es perfectionnement 1 $B ; python3 -I work/tools/first_seen.py DIR 'PATTERN' ; python3 -I work/tools/extra_checks.py work/fr/es/perfectionnement/*.txt ; python3 -I work/tools/figure_fr.py --say \"French words\"

Work strictly in order, one lesson at a time. Run the checker on each file, reread each lesson against the checks in perf-writer.md, and verify every Fundamentos reference and every \"(lección N, nota M)\" reference by opening the cited text. At the end report briefly as perf-writer.md says."
elif [ "${STAGE:-perfectionnement}" = fr-mastery ]; then
PROMPT="You write lessons $A–$B of the French Mastery course for Spanish speakers (standard French of France, C1 to C2; all Spanish text in the Spanish of Spain), in the repository $REPO.

Your full instructions are in work/fr/es/mastery-writer.md: read it first and follow every rule, including every section \"Rules added after week N\" at its end. The plan is work/fr/es/mastery.md: your lessons are its sections \"### $A\" to \"### $B\". Lessons already written and approved are in work/fr/es/mastery/: read all of the previous week ($FP.txt to $FPE.txt, if they exist) to match their voice, length and format exactly.

Write work/fr/es/mastery/$FA.txt to $FB.txt, one file per lesson. The last lesson of the week is the revision lesson of the six before it: one new scene with its own twist, never a montage of the week's lines. Every lesson has the plan's open tasks with a model answer, task.es and rubric.es. Exercise 1 sentences are new, never copies of text lines. Spanish text stays Spanish: no French words used as Spanish words. Never run figure_fr.py on a lesson file: no pron lines in this course.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/, the plan, the brief or any other file. Never run git or cargo. Never open any PDF or reference course book. The only commands you may run besides reading files and grep are: target/release/marea --check work/fr/es/mastery/NNN.txt ; python3 -I work/tools/progression.py . fr/es mastery 1 $B ; python3 -I work/tools/first_seen.py DIR 'PATTERN' ; python3 -I work/tools/extra_checks.py work/fr/es/mastery/*.txt ; python3 -I work/tools/figure_fr.py --say \"French words\"

Work strictly in order, one lesson at a time. Run the checker on each file, reread each lesson against the checks in mastery-writer.md, and verify every Fundamentos, Perfeccionamiento and \"(lección N, nota M)\" reference by opening the cited text. At the end report briefly as mastery-writer.md says."
elif [ "${STAGE:-perfectionnement}" = vi-mastery ]; then
PROMPT="You write lessons $A–$B of the Vietnamese Mastery course for Spanish speakers (northern Vietnamese, C1 to C2), in the repository $REPO.

Your full instructions are in work/vi/es/mastery-writer.md: read it first and follow every rule. The plan is work/vi/es/mastery.md: your lessons are the rows $A to $B of its tables. Lessons already written and approved are in work/vi/es/mastery/ (read all of the previous week, $FP.txt to $FPE.txt, if they exist) to match their voice, length and format exactly.

Write work/vi/es/mastery/$FA.txt to $FB.txt, one file per lesson. Every 7th lesson is the revision lesson of the six before it. Exercise 1 sentences are new, never copies of text lines. No Vietnamese words used as Spanish words inside Spanish sentences. Nobody says vâng, dạ, ạ or thưa to someone younger. Notes never mention the plan.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. The only commands you may run besides reading files and grep are: target/release/marea --check work/vi/es/mastery/NNN.txt and python3 work/tools/first_seen.py DIR 'pattern'

Work strictly in order, one lesson at a time. Run the checker on each file, reread each lesson against the checks in mastery-writer.md, and verify every reference by opening the cited text. At the end report briefly as mastery-writer.md says."
elif [ "${STAGE:-perfectionnement}" = mastery ]; then
PROMPT="You write lessons $A–$B of the English (British) Mastery course for Italian speakers (C1 to C2), in the repository $REPO.

Your full instructions are in work/en/mastery-writer.md: read it first and follow every rule. The plan is work/en/mastery.md: your lessons are the rows $A to $B of its tables. Lessons already written and approved are in work/en/mastery/ (read all of the previous week, $FP.txt to $FPE.txt, if they exist) to match their voice, length and format exactly.

Write work/en/mastery/$FA.txt to $FB.txt, one file per lesson. Every 7th lesson is the revision lesson of the six before it.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. The only command you may run besides reading files and grep is: target/release/marea --check work/en/mastery/NNN.txt

Work strictly in order, one lesson at a time. Run the checker on each file, reread each lesson against the checks in mastery-writer.md, and verify every reference by opening the cited text. At the end report briefly as mastery-writer.md says."
else
PROMPT="You write lessons $A–$B of the English (British) Perfectionnement course for Italian speakers, in the repository $REPO.

Your full instructions are in work/en/perf-writer.md: read it first and follow every rule (the newest rules are near the end of its rules section). Lessons 1–$((A - 1)) are written and approved in work/en/perfectionnement/ (001.txt to $FPE.txt): read several of them, especially $FP.txt to $FPE.txt, to match their voice, length and format exactly.

Write work/en/perfectionnement/$FA.txt to $FB.txt, each to its section in work/en/perfectionnement.md (sections \"### $A\" to \"### $B\"). The last lesson of the week is the revision lesson of the six before it. Word lessons end their notes with the expression list, as in 040.txt and 045.txt.

Strict limits: create or edit only those lesson files. Never touch src/, content/, work/tools/ or any other file. Never run git or cargo. The only command you may run besides reading files is: target/release/marea --check work/en/perfectionnement/NNN.txt

Work strictly in order, one lesson at a time. Run the checker on each file, reread each lesson against the checks in perf-writer.md, and verify every Fondamenti reference and every \"(lezione N, nota M)\" reference by opening the cited text. At the end report briefly as perf-writer.md says."
fi
# Another task (e.g. the appendix) through the same runner: PROMPT_FILE=brief.md.
LOG="$REPO/work/tools/logs/${STAGE:-perfectionnement}-week-$A-$B.log"
if [ -n "${PROMPT_FILE:-}" ]; then PROMPT=$(cat "$PROMPT_FILE"); LOG="$REPO/work/tools/logs/$(basename "$PROMPT_FILE" .md).log"; fi
cd "$REPO"
run_cursor() { agent -p --model "$MODEL" --force --trust --workspace "$REPO" "$PROMPT" >>"$LOG" 2>&1; }
# Codex (the user's ChatGPT plan) only when Cursor is out of quota and the only
# fix would be waiting for the renewal; a transient failure gets one retry.
LIMIT='out of usage|usage limit|quota|rate limit|out of (requests|credits)|limit reached|exceeded|upgrade your plan|resets? (on|at|in)'
: >"$LOG"
# CODEX=1: the user's ChatGPT plan only (the user resets its limit when it runs out).
if [ -n "${CODEX:-}" ]; then codex exec -C "$REPO" -s workspace-write "$PROMPT" >>"$LOG" 2>&1; exit $?; fi
if run_cursor; then exit 0; fi
if ! grep -Eiq "$LIMIT" "$LOG"; then
    sleep 60
    echo "--- cursor retry" >>"$LOG"
    if run_cursor; then exit 0; fi
fi
if grep -Eiq "$LIMIT" "$LOG"; then
    echo "--- cursor out of quota: falling back to codex" >>"$LOG"
    codex exec -C "$REPO" -s workspace-write "$PROMPT" >>"$LOG" 2>&1
else
    echo "--- cursor failed (not a quota limit): see above" >>"$LOG"
    exit 1
fi
