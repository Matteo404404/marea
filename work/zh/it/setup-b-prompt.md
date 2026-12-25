You prepare the key and the plan of the Chinese Foundation course for Italian speakers (Mandarin, Putonghua, simplified characters,
A1 to B2, 100 lessons; the only base is Italian) in the repository in the current directory (/home/plugga404/Documents/VS_files/personal/projects/marea). This is part B: pronunciation key, plan,
brief, review rules, runner config, two model lessons. Part A1 (dictionary check, pinyin tool, course files, app) is done: use it.

**Write only the two model lessons, 001 and 002.** The weekly writer goes on from 003.

Read first, only what you need: work/zh/it/PLAN.md (its "Decisions" are settled), work/zh/it/setup-a1-prompt.md and the header and --help of
work/tools/check_zh.py and pinyin_zh.py, work/de/it/foundation.md (the rules, the grammar path table and two or three week sections: the
model of form), work/de/it/writer.md with all its "Rules added after week N" and work/de/it/REVIEW.md (keep every rule that is not about
German; many correct faults that come back in every language), work/tools/addbase/de-it.json, content/de/pronunciation.md (the model of
tone for the key), work/analysis/chinese-ease-01-49.md and chinese-ease-50-105.md in full (order of grammar, lengths, kinds of titles and
notes), work/PATTERNS.md, work/BRIEF.md, METHOD.md section 1, content/FORMAT.md. work/zh/syllabus.md and work/zh/old-drafts/ are early drafts: take
an idea when it is good, never a text as it is.

Never open the reference books (PDF, images, audio, archives), never download one. The scenes are new: our notes give structure and
progression, not scenes, jokes or sentences to repeat. Never read a file named pron-key* nor a credential file. Never run cargo fmt. No commit, no
push, no git add. Do not start other agents.

Produce:
1. content/zh/pronunciation.md: the key, with an Italian section "Per chi parla italiano", for a reader who sees pinyin under every line
   and no figured line. What it must teach an Italian: the four tones and the neutral one (with contours described in words an Italian
   knows from the melody of his own sentences), the third tone in speech (low) and two thirds together (first said as second, not written),
   the written tone changes of 不 and 一; b d g without voice and p t k with a breath; j q x against zh ch sh r and z c s; the three values
   of i (nǐ, sì, shì); e, en, eng, er; ü and where it is written u (ju, qu, xu, yu); -ian, -uan, -ui, -iu, -un; -n against -ng; h; the -r
   ending; how syllables are divided (Xī'ān). Pinyin letters that deceive an Italian (c, z, q, x, zh, r, e, h). Compare only with sounds that Italian or
   a language an Italian surely knows has; say plainly where there is none and what the tongue does. Register it if the app needs that.
2. work/zh/it/foundation.md: rules, the grammar path table, then one block per lesson in 15 weeks (1–7, 8–14 ... 92–98, 99–100): Chinese
   title with pinyin and Italian, scene and place, who speaks, the last line (the twist) in characters with pinyin, new grammar and words
   (characters, pinyin, Italian, measure word of a new noun), notes, sounds, characters, culture, refs. Every 7th lesson is a revision with a dialogue
   of its own, as in our other languages.
   - Order: the book's, as our notes record it (questions with 吗 and A-not-A, 有/没有, measure words, 在, 了 in two steps, 过, 是…的,
     complements of degree, direction, result, potential, 比, 着), completed to B2 with what the book leaves out or barely touches: 把, 被 and
     让/叫, the passive without a mark, 连…都, 虽然…但是, 不但…而且, 只要/只有, 无论, 即使, 既然, 越…越, 除了…以外, 对…来说, resultative
     and directional complements in their extended senses (起来, 下去, 出来), separable verbs (见面, 帮忙, 结婚), written connectives in the last weeks.
   - Lengths in characters: week 1 about 20–45, week 2 30–60, week 3 60–85, then up to about 130 by lesson 38, as the book; from there not flat as in the
     book but rising slowly to about 200 by lesson 100, since this course ends at B2 and the next one starts from there. No lesson
     shorter than the ones before it, revisions apart. Put the curve where work/tools/lengthen_check.py can judge it for zh.
   - Vocabulary: new characters 4–10 a lesson in weeks 1–2, 10–18 later, about 1200 in all; check the levels with check_zh.py --hsk: words of HSK
     1–3 first, 4 and 5 later, nothing rare without a reason.
   - China first, everyday life today (phones that pay, high-speed trains, canteens, lifts, neighbours, dumplings), with one or two lessons
     in Taiwan, Singapore or Hong Kong where a different word or the traditional character is named as such. Nothing on politics. Culture
     only where it is certain; mark the rest "to check with a source".
   - The characters: every line is read in characters; a "characters" point in most lessons of the first ten weeks (a radical, a pair that
     looks alike, how a character is built), true etymology only, and marked as a memory aid when it is only that.
   - What an Italian gets wrong: tones as sentence melody, plural and gender looked for where there are none, 是 before an adjective, 了 as a past
     tense, the place of time and place before the verb, measure words, 二 and 两, 不 and 没, 的 得 地, 会 能 可以, 想 要, 还是 and 或者, yes and no answered
     with the verb, polite 您.
3. work/zh/it/writer.md: the brief for the weekly writer (Haiku): format, conventions (Chinese in «» with characters and pinyin: «学生 xuésheng», Italian in
   "..."; a new noun with its measure word; the word-for-word sense in brackets as our notes say the book writes it), length, notes in the
   order of the text, tu/Lei for 你/您, how to run pinyin_zh.py and check_zh.py, and the rule that no tone, no character and no measure
   word is ever given from memory.
4. work/zh/it/REVIEW.md: the weekly reviewer's rules (Sonnet), with the checks to run. Test the tools on planted faults (a wrong tone, 他是很高,
   我昨天去了北京了, 三个书, 二个人, 把 without a complement, 的 for 得, a word order copied from Italian) and write down which ones no tool sees:
   the reviewer reads every line for those, one by one, and says so in the report.
5. work/tools/addbase/zh-it.json, stage "foundation": weeks from 3–7, prompts with the same placeholders as de-it.json, the same leak regex adapted,
   "figure" running pinyin_zh.py --write, "check" running check_zh.py. In work/tools/addbase/week.sh what zh needs, as for de.
6. work/zh/it/foundation/001.txt and 002.txt, the models of form and quality, from their blocks: every section a lesson can have, notes that explain to
   an Italian, Chinese that a native would say. They must pass pinyin_zh.py, check_zh.py, marea --check and lengthen_check.py.
7. work/zh/it/PLAN.md: add the exact commands to start a stage, as in work/de/it/PLAN.md.

Check your own work: the config is valid JSON and the runner reads it without starting a week; every lesson 1–100 has a block; no grammar
point is used in a block before the lesson that brings it; no two scenes alike, none like the book's; every Chinese title and last line
passes check_zh.py; cargo test --release --locked passes.

Finish with a report in under 35 lines: files, decisions, the faults no tool sees, facts to check with a source, what you are not sure of.

What part A1 found, to respect in the plan and the brief:
- The app has one Chinese voice, a woman's (huayan): both speakers are said by it, as in our Dutch or Vietnamese; the `voices:` line is still
  written with the speakers' real letters. It cannot say xiong, qiong, jiong (熊猫, 兄弟, 英雄, 穷): keep these syllables out of the first 60
  lessons and rare after.
- check_zh.py has a table `NAMES`: choose the cast's names for the whole Foundation in the plan and put them there. A name belongs to one lesson, as in
  German; common surnames and given names of today, no name of a known person.
- lengthen_check.py has the curve `CHINESE["foundation"]`: set it to this plan's curve (about 200 characters at lesson 100, never falling).
- check_zh.py does not see 在/再, 他/她, 的/得, a wrong sentence, or a possible but wrong reading of a character; LanguageTool for zh
  (work/tools/lt_check.py) sees 的/得, 门/们, 己/已 and some measure words, not 再/在.
- Exercise 2 takes characters or pinyin; a sentence with a number in figures takes characters only: write numbers in characters there.
