You prepare the plan of the German Foundation course for Italian speakers (standard German of Germany, A1 to B2, 100 lessons; the
only base is Italian) in the repository in the current directory. This is part B: plan, brief, review rules, runner config, two model lessons. Part A
(pronunciation key, figure tool, dictionary check, course files) is done: use it.

**Write only the two model lessons, 001 and 002, and no other**: the user starts the real lessons (from 003) later.

Read first, only what you need: work/HANDOFF.md section 3d, work/ru/it/PLAN.md, work/ru/it/foundation.md (the rules, the grammar
path table and two or three week sections: the model of form), work/ru/it/writer.md with all its "Rules added after week N" and
work/ru/it/REVIEW.md (keep every rule that is not about Russian), work/tools/addbase/ru-it.json, content/de/pronunciation.md,
work/analysis/german-ease-01-50.md and german-ease-51-100.md in full (the book's order of grammar, lengths, kinds of titles and
notes), work/analysis/PATTERNS.md if it exists, work/BRIEF.md, content/FORMAT.md. work/de/syllabus.md and work/de/old-drafts/ are
early drafts: take an idea when it is good, never a text as it is.

Never open the PDFs or any book, never download one. The scenes are new: our notes give the structure and the progression, not
scenes, jokes or sentences to repeat. Never run cargo fmt. No commit, no push, no git add. Do not start other agents.

Produce:
1. work/de/it/foundation.md: rules, the grammar path table (which lesson brings, completes and reviews each point), then one block
   per lesson in 15 weeks (1–7, 8–14 ... 92–98, 99–100): title, scene and place, who speaks, the last line (the twist), new
   grammar and words, notes, sounds, culture, refs. Every 7th lesson is a revision. The order follows the book's: verb second and
   questions, cases in the order nominative, accusative, dative, genitive, separable verbs, modals, Perfekt before Präteritum,
   subordinate clauses with the verb last, adjective endings in three steps, passive, Konjunktiv II, relative clauses. Lengths:
   work/tools/lengthen_check.py --target foundation N. Germany first, with some lessons in Austria and Switzerland.
2. work/de/it/writer.md: the brief for the weekly writer (Haiku): format, conventions (German in «», Italian in "", nouns always
   given with article and plural, separable prefixes marked as our notes say the book does), length, notes in the order of the text,
   what an Italian gets wrong (gender, word order, cases, false friends, Lei = Sie), and how to run figure_de.py and check_de.py.
3. work/de/it/REVIEW.md: the weekly reviewer's rules (Sonnet), with the checks to run: check_de.py, figure_de.py, marea --check,
   extra_checks.py, lengthen_check.py and work/tools/lt_check.py with de-DE every week, not only before the release. Tested on
   planted faults: check_de.py sees plurals, auxiliaries, capitals and ß; it lets pass a second, regional gender (eine Foto, das
   Butter), which LanguageTool sees, with das for dass. **Neither sees the case a verb wants (ich helfe die Frau) nor the place of
   the verb (weil ich habe keine Zeit, ich gehe)**: the reviewer reads every line for these two, one by one, and says so in the report.
4. work/tools/addbase/de-it.json, stage "foundation": weeks from 3–7, prompts with the same placeholders as ru-it.json, a leak
   regex for Italian text with English, French or Spanish words, "figure" running figure_de.py --write.
5. work/de/it/PLAN.md: the pipeline to v1.21.0 (Foundation v1.20.2, Perfectionnement v1.20.3, Mastery and cohesion audit v1.21.0),
   with "STOP after the models 001-002: lesson 003 starts only on the user's word" at the top, and the exact commands to start.

6. work/de/it/foundation/001.txt and 002.txt, the models of form and quality for the weekly writer, from their blocks in the plan:
   every section a lesson can have, notes that explain to an Italian, German a native would say. They must pass figure_de.py,
   check_de.py, marea --check, lengthen_check.py and lt_check.py (LanguageTool is unpacked in
   /home/plugga404/.claude/jobs/34d11192/tmp/lt/x/LanguageTool-6.6). Compare with work/ru/it/foundation/001.txt and 002.txt for form.

Check your own work: the config is valid JSON and the runner reads it without starting a week; every lesson 1–100 has a block; no
grammar point is used in a block before the lesson that brings it; no two scenes alike; every German title and last line in the
plan passes check_de.py; facts of culture are certain, or marked "to check with a source".

Finish with a short report: files, decisions, what you are not sure of.
