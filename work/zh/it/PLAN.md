# Italian→Chinese: the pipeline to v1.22.0

> **GO (user, 2026-12-25: "Vorrei fare ita a cinese, come ispirazione guarda la mail mandata a me stesso con il materiale … scaricalo sul PC e fai tutto")**: full auto through the three courses, their books and releases, as for German. After v1.22.0 stop and wait for the user's OK before a new pair.

A new target written from scratch for Italian speakers: Mandarin (Putonghua), simplified characters, pinyin on every item. Only the Italian base. Foundation → v1.21.1, Perfectionnement → v1.21.2, Mastery + cohesion audit → v1.22.0. The path is the German one: work/de/it/PLAN.md.

The book the user gave: Assimil "Chinese with Ease" (Philippe Kantor), book and audio, in /home/plugga404/Documents/VS_files/personal/data/marea-books/chinese (never in the repository). Only its structure is studied, by one agent, into work/analysis/chinese-ease-*.md; no text of it is copied, and no writer opens it.

## Setup

- A1 (Opus): dictionary, check_zh.py, pinyin tool, old drafts moved, headers, voices, tools' language lists. Prompt: work/zh/it/setup-a1-prompt.md.
- Analysis of the book (Opus): work/analysis/chinese-ease-*.md.
- A2 (Opus): the key content/zh/pronunciation.md for Italian readers and the figured line, after the analysis (the signs follow the book).
- B (Opus): plan work/zh/it/foundation.md, briefs, model lessons 001 and 002, runner config work/tools/addbase/zh-it.json.
- C and D (Opus): the same for Perfectionnement and Mastery, each after the course before it.

## Decisions (coordinator, 2026-12-25, after the study of the book)

- Three lines, as in the book: characters, pinyin (`pron:`), Italian with the word-for-word sense. No figured line (`pron.it`): the app's check must not ask it of Chinese. The Italian key content/zh/pronunciation.md explains the pinyin, and `sounds.it:` keeps remarks on tones and sounds through the first weeks.
- Pinyin as the book writes it where the book is constant: 不 and 一 with the tone they are said with (bú yào, yí ge, yì běn, dì yī); two third tones together are not rewritten (nǐ hǎo), a note explains them; neutral tones without a mark; 儿 fused as -r (yìdiǎnr, zhèr), the character printed.
- Where the book varies (hyphens, joined or apart), the national standard GB/T 16159 decides, so that check_zh.py can judge: zhège, liǎng ge, kànguo, shì bu shì, kànbudǒng. No hyphens for grammar.
- 比, 把, 被, 着 come after lesson 49 in the book; the path of Foundation still has to reach B2 by lesson 100, as in the other languages.
- Every seventh lesson keeps Marea's form (a revision with its own dialogue and tables), though the book's revisions have none.
- Characters: read in every line, never asked in writing by hand; exercise 2 accepts characters. Radicals and look-alikes in notes and culture sections, a few at a time.
