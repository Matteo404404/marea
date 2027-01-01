# Italian→Arabic: the pipeline to v1.23.0

> **GO (user, 2026-12-30: "Ispirati e vai full auto fino alla ultima nuova versione", with the Assimil book attached)**: full auto through the three courses, their books and releases, as for Chinese. After v1.23.0 stop and wait for the user's OK before a new pair.

A new target written from scratch for Italian speakers: modern standard Arabic. Only the Italian base. Foundation → v1.22.1, Perfectionnement → v1.22.2, Mastery + cohesion audit → v1.23.0. The path is the Chinese one: work/zh/it/PLAN.md.

The book the user gave: Assimil "L'arabe sans peine", tome 1 (J.-J. Schmidt; 42 lessons, "arabe moderne unifié"), a scan, in /home/plugga404/Documents/VS_files/personal/data/marea-books/arabic (never in the repository). Only its structure is studied, by one agent, into work/analysis/arabe-01-42.md; no text of it is copied, and no writer opens it. Tome 2 is not there: from about lesson 45 the order of the grammar is ours, on the model of the other courses.

## Setup

- Analysis of the book (Opus), done 2026-12-30: work/analysis/arabe-01-42.md. Prompt: work/ar/it/analysis-prompt.md.
- A (Opus): dictionary and checks, transliteration tool, course files, app. Prompt: work/ar/it/setup-a-prompt.md.
- B (Opus), done 2026-12-30, every dialogue read and some thirty lines corrected by the coordinator the same day: key (content/ar/pronunciation.md), plan (work/ar/it/foundation.md), brief (writer.md), review rules (REVIEW.md), runner config (work/tools/addbase/ar-it.json), work/tools/plan_ar.py, two model lessons (foundation/001.txt, 002.txt). Prompt: work/ar/it/setup-b-prompt.md.
- C (Opus), done 2026-12-31: Perfectionnement (perfectionnement.md, perf-writer.md, perf-review.md); its 70 lessons and its book are released as v1.22.2.
- D (Opus), running from 2026-12-31: Mastery. Prompt: work/ar/it/setup-d-prompt.md. Book prompts: book-prompt.md, book-prompt-perfectionnement.md.

## Decisions (coordinator, 2026-12-30, from the pages of the book)

- **The language**: modern standard Arabic, the one of the press, radio and television, as the book has it. A dialect word only where it is named as such, with its country.
- **Three lines**, as in the book: Arabic, transliteration (`pron:`), Italian with the word-for-word sense in brackets where the two languages differ. No figured line (`pron.it`).
- **What is written is what is said.** The book gives in both lines what a careful speaker says: «hal turīd jarīda», not «hal turīdu jarīdatan». So:
  - every vowel inside a word is written, with šadda and sukūn. **This is ours, not the book's**: its Arabic line leaves the inner vowels out from lesson 1 (it writes šadda, -an and the endings that are said) and lets the transliteration carry them. We need them for the voice, for the checks and for the dictionary; the app can hide them, and then the line looks as the book prints it;
  - the ending of case or mood is written only where it is said: before a word that begins with hamzat al-waṣl (it carries the link: الدَّرْسُ الأَوَّل ad-darsu l-awwal), on a ة that is followed by its complement (عُلْبَةَ شَاي ʿulbata šāy), before a suffix (بَيْتُك baytuk: the last vowel of the suffix is not said), in -an wherever the spelling has its alif (adverbs: شُكْرًا, جِدًّا; the indefinite object and its adjective: أَعْرِف مَطْعَمًا مُمْتَازًا aʿrif maṭʿaman mumtāzan), in the subjunctive after أَنْ (أَنْ أَذْهَبَ), in the past, in numbers 11–19, and where a lesson teaches it or the register asks for it (news, speeches, verse: Perfectionnement and Mastery);
  - elsewhere the last letter stands bare, and that means "the ending is not said here"; a sukūn on a last letter is a real one (هَلْ, مِنْ, لَمْ يَكْتُبْ).
  Text, transliteration and voice then agree, and the transliteration is derived from the text by a tool, never written from memory.
- **The signs of the transliteration** are the book's, with the Italian u for the French ou: ā ī ū; ḥ ṣ ḍ ṭ ẓ with a dot; ṯ ḏ ẖ with a line below (ث ذ خ); š (ش), ġ (غ), j (ج), q (ق), w, y; ʿ for ʿayn (raised), ' for hamza inside and at the end of a word, not at its beginning; ay, aw. The article al-, joined to the sun letters (aš-šams), l- after a vowel (wa l-ān). ة is a, and at when it is linked.
- **Spelling** is the standard one: hamza written where the norm puts it (أَنَا, إِلَى), none on hamzat al-waṣl (اِبْن is written ابْن), final ي with its dots and ى without, no ٱ.
- Punctuation of the Arabic: ، ؛ ؟ and “ ” for quotations («» hold the Arabic in the Italian notes). Numbers in words.
- The book puts in brackets, in the transliteration, an ending that is right but can be dropped (bāb(ou) l-ẖouroūj). We do not: an ending is written in both lines, or in neither. The note that brings the cases says that it can be heard or not.
- From the book, where it is a model: the order of the grammar to lesson 42, the lengths of its six weeks (32, 38, 44, 53, 64, 61 words a dialogue), the kinds of notes, the word-for-word sense. Not a model: its one long story, exercises with nothing to fill in, revisions without a dialogue (ours are as in every course), its facts (a table of numbers with the headings crossed), its hotel servants and tips. Broken plurals, إِنَّ, لِـ for "to have", relatives, months and dates are not taught in it: ours to place.
- The alphabet comes as in the book, before lesson 1, in the key (four forms, sound, sign), and again a few letters at a time in the notes of the first weeks. Exercise 2 is typed in Arabic; the app already turns Latin keys into Arabic letters and does not ask for the vowels.
- The vowels can be hidden in the app, so that the reader does what the book wants: learns little by little to do without them.
- Every seventh lesson is a revision with its own dialogue and tables, as in every course.
- One Arabic voice, a man's (kareem): both speakers are said by it; the `voices:` line keeps the speakers' real letters.
- Content: everyday life in the Arab countries today, each scene in a place that is named; formulas such as الحَمْدُ لِلّٰه and إِنْ شَاءَ اللّٰه as people use them; nothing on politics or conflicts, no religious teaching; culture only where it is certain, the rest marked "to check with a source".

## Settled by setup B (2026-12-30)

- "What is written is what is said", word by word: work/ar/it/foundation.md, "How the Arabic is written here". New there: the words that never change (أَيْنَ, مَعَ, بَعْدَ, هُوَ ...) always keep their vowel; ـُك is written alike for a man and a woman; -un and -in are written only in lesson 95 and in سَوَاءٌ; no sign on hamzat al-waṣl at the head of a sentence either; patterns are named by example words, never with ف ع ل.
- Length: a lesson 100 of 112 words. The Russian one has 138 words and 259 syllables; ten of its lines put into Arabic have 0.89 of its words and 1.05 of its syllables; a late dialogue of the plan has 2.4 syllables a word. The curve is ARABIC in work/tools/lengthen_check.py. Perfectionnement goes from 118 to 166 words, measured on the texts of its plan (298 syllables a lesson in week 1, about 400 from week 8). Mastery stands at 0.7 of the European curve, not measured: setup D settles it.
- About 1,250 words in the dialogues, counted by dictionary form (plan_ar.py).
- check_ar.py now also sees: لَيْسَ before a verb, لَا before a past, the wrong person after أَنَا and نَحْنُ, هٰذَا before a feminine without article, مِنَ and مِنِ, a wrong plural in «...» (plurale «...»); and in `--unknown` the verb in the plural before its subject, the article on both nouns of a chain, an ending after the article that nothing links, a predicate of the other gender. What no tool sees: REVIEW.md, point 2. table_zh.py reads Arabic tables too.

## To start Foundation

From /home/plugga404/Documents/VS_files/personal/projects/marea

1. The working tree is clean and pushed (setup B committed), the build is current (the key is compiled in), the tools answer:

   ```
   git status --short
   cargo build --release --locked
   python3 -I work/tools/check_ar.py --test
   python3 -I work/tools/translit_ar.py --test
   python3 -I work/tools/plan_ar.py --test
   python3 -I work/tools/check_ar.py work/ar/it/foundation.md
   python3 -I work/tools/plan_ar.py work/ar/it/foundation.md
   ls ~/.local/share/marea-german/LanguageTool-6.6/languagetool-commandline.jar
   ```

   (--test of check_ar.py says so when the dictionary is not built: its header has the addresses, `--build` makes it.)

2. The weeks (15: 3–7, 8–14 ... 92–98, 99–100), in the background:

   ```
   nohup work/tools/addbase/resume.sh ar-it foundation &
   ```

   It is `python3 -I work/tools/addbase/run.py . work/tools/addbase/ar-it.json foundation` with its log in work/tools/logs/ar-it-foundation-runner.log. Resumable: the state is in work/tools/addbase/state-ar-it-foundation.json (absent until the first start). It commits and pushes each week that passes (lessons, brief and plan: the reviewer may correct a line of the plan) and stops at the first week that fails the gate twice.

3. To hear when a week is done: `work/tools/addbase/watch.sh ar-it-foundation ar-it.json`

## Foundation (to v1.22.1)

1. Per week: Haiku writes the new files from the plan's blocks; Sonnet reviews by REVIEW.md and adds "Rules added after week N" to writer.md; the gate: translit_ar.py `--write`, `marea --check` "ok, 1 lessons" for every file, check_ar.py and plan_ar.py print nothing, the Italian leak regex; one Sonnet fix if it fails; then commit and push.
2. The coordinator checks every week (work/HANDOFF.md, "My job each week"), starting from `work/tools/addbase/week.sh ar-it foundation N` (LEVEL=B1 in front from week 9):
   - **every Arabic sentence of the exercises, notes and tables** for what no tool sees (REVIEW.md, point 2): another real word, -an, the case in a link, agreement, the article in a chain, the preposition, whether an Arab would say it. The review log must have the line with the count for each lesson;
   - a plan line changed by the reviewer (`git diff HEAD~1 -- work/ar/it/foundation.md`);
   - its lists: doubtful words and endings, LanguageTool;
   - `python3 -I work/tools/progression.py . ar/it foundation 1 N`, `python3 -I work/tools/lengthen_check.py work/ar/it/foundation work/ar/it/foundation A B`, `python3 -I work/tools/extra_checks.py work/ar/it/foundation/*.txt`, `python3 work/tools/voices.py work/ar/it/foundation --check`, at a revision `python3 -I work/tools/table_zh.py work/ar/it/foundation N N`;
   - the facts the plan marks "to check with a source" (`grep -n "to check with a source" work/ar/it/foundation.md`).
3. Merge: `python3 -I work/tools/merge_stage.py . ar foundation --from work/ar/it/foundation --write`, then `cargo test --release --locked`.
4. Book and release as for German (work/de/it/PLAN.md, "Foundation", 4 and 5). Prompt of the book: work/ar/it/book-prompt.md.

The 100 lessons are done, read and corrected by the coordinator, and merged (2026-12-31).

## Perfectionnement (to v1.22.2)

Setup C (Opus): work/ar/it/setup-c-prompt.md. Then the weeks by the guard (stage `ar-it perfectionnement`), read by the coordinator like Foundation's; merge, Italian book, release.

Done and released 2026-12-31 (v1.22.2).

## Mastery (to v1.23.0)

Setup, weeks, reading, merge and book as above (plan work/ar/it/mastery.md; prompt of the book work/ar/it/book-prompt-mastery.md), then the cohesion audit of the three courses (work/ar/it/cohesion-prompt.md, result work/ar/it/cohesion-audit.md). Done and released 2027-01-01 (v1.23.0).
