You prepare the Chinese target course for Italian speakers (Mandarin, Putonghua, simplified characters; the only base is Italian) in the
repository in the current directory (/home/plugga404/Documents/VS_files/personal/projects/marea). This is part A1: dictionary, checks, pinyin tool, course files. The pronunciation key for Italian readers and
the figured line (pron.it) come later (part A2), and the plan, briefs and lessons after that: do not write lessons, plans or the key.

Read first, only what you need: work/zh/it/PLAN.md, work/de/it/setup-a-prompt.md and work/tools/check_de.py (the same step for German: the
model for interface and strictness), content/FORMAT.md (the `pron:` line is pinyin on every Chinese item; `builtin_problems` in
src/format.rs says what is required), the first lessons of content/zh/foundation-a1.txt (an old draft, to see the look), src/model.rs
(entry "zh"), src/audio.rs, src/speech.rs, work/tools/progression.py, lengthen_check.py, extra_checks.py, ex_unmet.py, voices.py,
first_seen.py, lt_check.py, appendix_draft.py, addbase/week.sh. Use `graphify query "<question>"` before grepping the source.

Never open the PDFs, audio or archives of the reference books, never download a book. Never read a file named pron-key* nor any credential
file. Never run cargo fmt. No commit, no push, no git add: the coordinator does that. Do not touch the other languages' content. Do not
start other agents. Python only from the standard library, unless a package is already installed; data in ~/.local/share/marea-chinese,
never in the repository. curl with a generic User-Agent and nothing personal in a request. Downloaded data goes in its own directory, and
Python that reads it runs with -I.

Produce:
1. work/tools/check_zh.py: a deterministic check of the Chinese lines and of the Chinese quoted in «» in the notes and tables, so that no
   tone and no character depends on a model's memory. Sources: CC-CEDICT (https://www.mdbg.net/chinese/dictionary?page=cc-cedict, CC BY-SA)
   and, where it helps, Unihan readings and the Chinese entries of kaikki.org; an HSK word list (the 2021 standard, levels 1–9) if one with
   an open licence is found. It checks: every syllable of the pinyin is a possible reading of its character, and the reading of the word
   where the word is in the dictionary (长 cháng/zhǎng, 行 xíng/háng, 得 de/dé/děi, 了 le/liǎo, 还 hái/huán, 都, 地, 觉, 重, 为 …); number of
   syllables = number of characters (儿 of erhua, digits and Latin letters handled); tone marks on the right vowel; valid syllables only;
   neutral tones as in the dictionary; no traditional characters; full-width Chinese punctuation in Chinese, normal punctuation in pinyin;
   measure words against the dictionary's CL: field when a note states one («一本书»). Words written together as in GB/T 16159, capital for
   names and at the start of the sentence. Options as in check_de.py: --build, --test, --unknown, --say 词, plus --hsk FILES (the level of
   each word and the words above a level). Prefer no finding to a false one: print only what is certain, list the unsure with --unknown.
2. work/tools/pinyin_zh.py: writes the `pron:` line of every Chinese item that has none (dialogue, ex1, ex2, tasks only if the format wants
   it) from the characters, segmenting with the dictionary; `--write`, `--say`, `--test`. A character whose reading depends on the context
   and that the dictionary word does not settle is reported, never guessed in silence; the writer then writes that line by hand and
   check_zh.py judges it. The tone changes of 不 and 一 and of two third tones sit in one place behind one constant, off by default (the
   coordinator decides after studying the reference book how they are written). The blanks of ex2 in [brackets] stay out of the way.
3. content/zh/*.txt: old drafts for three bases, never offered to learners. Move them to work/zh/old-drafts/ (and leave work/zh/lessons
   where it is), and leave the eight stage files with only their header, bases: it, with name and name.it, as content/de had before its
   lessons (`git show` of the commit that set German up shows it). Course ids stay as they are. Learners must not see Chinese before its
   Foundation has 100 lessons.
4. The tools' language lists: "zh" where de and ru are. Length and progression count characters for Chinese, not space-separated words:
   find every place in work/tools that splits on spaces and make it right for Chinese with the smallest change (one shared helper if
   several scripts need it), and leave the results of the other languages as they are, checked on one course of another language.
5. The app: a Chinese voice in src/model.rs and src/audio.rs (which Piper voices exist for zh_CN, how many, and whether a man's and a
   woman's voice are both available), speech recognition, typed answers (characters typed with an input method; pinyin typed with or without
   tone marks: see what the app accepts today and say what a learner would meet; change only what is plainly missing), the font for the
   characters on every platform, line breaking of long Chinese lines, exercise 2 blanks inside a line without spaces. Test with a small
   sample file in your scratch directory, `target/release/marea --check FILE`, and a screenshot of a lesson with a temporary profile:
   `MAREA_HOME=<dir> timeout 60 xvfb-run -a -s "-screen 0 1400x1000x24" env -u WAYLAND_DISPLAY LIBGL_ALWAYS_SOFTWARE=1 target/release/marea --size 1280x860 --screenshot X.png --open study:1`.
   Never run the app without MAREA_HOME set to a temporary folder: it would open the user's own profile.

Check: check_zh.py --test, pinyin_zh.py --test, cargo build --release --locked, cargo test --release --locked. If a test names the Chinese
drafts, adapt the test to the new state without weakening it.

Finish with a report in under 35 lines: files written, sources with their licence, what the checks can and cannot see (say it plainly), the
app's state for Chinese point by point, what you did not verify, and the decisions you leave to the coordinator.
