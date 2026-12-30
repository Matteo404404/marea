# Italian→Arabic: the pipeline to v1.23.0

> **GO (user, 2026-12-30: "Ispirati e vai full auto fino alla ultima nuova versione", with the Assimil book attached)**: full auto through the three courses, their books and releases, as for Chinese. After v1.23.0 stop and wait for the user's OK before a new pair.

A new target written from scratch for Italian speakers: modern standard Arabic. Only the Italian base. Foundation → v1.22.1, Perfectionnement → v1.22.2, Mastery + cohesion audit → v1.23.0. The path is the Chinese one: work/zh/it/PLAN.md.

The book the user gave: Assimil "L'arabe sans peine", tome 1 (J.-J. Schmidt; 42 lessons, "arabe moderne unifié"), a scan, in /home/plugga404/Documents/VS_files/personal/data/marea-books/arabic (never in the repository). Only its structure is studied, by one agent, into work/analysis/arabe-01-42.md; no text of it is copied, and no writer opens it. Tome 2 is not there: from about lesson 45 the order of the grammar is ours, on the model of the other courses.

## Setup

- Analysis of the book (Opus), done 2026-12-30: work/analysis/arabe-01-42.md. Prompt: work/ar/it/analysis-prompt.md.
- A (Opus): dictionary and checks, transliteration tool, course files, app. Prompt: work/ar/it/setup-a-prompt.md.
- B (Opus): key, plan, brief, review rules, runner config, two model lessons.
- C and D (Opus): the same for Perfectionnement and Mastery, each after the course before it.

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
