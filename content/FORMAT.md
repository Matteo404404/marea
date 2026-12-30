# Lesson file format

One plain-text file (UTF-8) holds one course. The app reads the built-in
courses from this folder and your own courses from its data folder
(`~/.local/share/marea/courses/`). You can write lessons here by hand
or with the lesson editor inside the app; both produce this format. What each
part is for is explained in `METHOD.md`.

## Course lines

- `course: es` the target language. Codes: `it` Italian, `en` English, `es`
  Spanish, `fr` French, `de` German, `nl` Dutch, `pt` Portuguese, `zh`
  Chinese, `la` Latin, `vi` Vietnamese, `ru` Russian, `ar` Arabic.
- `stage: foundation`, `perfectionnement` or `mastery` (built-in courses).
- `bases: it` the learners' languages the course is written for. Without it,
  a built-in course gives Italian, English and Spanish (the Spanish course
  Italian and English).
- `name:` and `name.it:`, `name.en:`... the course's name. Every base the
  course gains needs its `name.X:` line (a reader without one sees the English
  name).

A built-in course is one course per language and stage, however many bases it
has. A new base is added to the same lessons: `title.X`, `numeral.pron.X`,
`X:` and `pron.X` under dialogue lines, `sounds.X`, `notes.X`, `X:` under
ex1 and ex2, `culture.X`, `aside.X`, `task.X` and `rubric.X` (Mastery), and a
book `appendix-<stage>.X.txt`. Only the first file of a stage supplies its
`bases:` line; the app reports a later file whose line differs, so change the
line in every file of the stage at once, and only when the whole stage has the
new base (`--check` requires `title.X`, `notes.X`, the translations and, in
Foundation 1–28, `pron.X` for every base the header lists). Chinese and Arabic
have no `pron.X` lines: the pinyin or the transliteration (`pron:`, on every
item) is the pronunciation line.

A built-in course is split by level: `es/foundation-a1.txt`,
`es/foundation-a2.txt`, ... `es/mastery-c2.txt`, each starting with the same
`course:` and `stage:` lines; the first file of a course carries the names.
The files are listed in `src/store.rs`. Built-in lessons are numbered inside
their course, each level in its own range:

| Course | Levels and lesson numbers |
|---|---|
| Foundation (100) | A1 1–25, A2 26–50, B1 51–75, B2 76–100 |
| Perfectionnement (70) | B2 1–45, C1 46–70 |
| Mastery (100) | C1 1–25, C2 26–100 |

## Lessons

Lines starting with `#` are comments; blank lines are ignored. Keys are
written `key: value`; a key may carry a language (`title.it`, `notes.en`).

- `== <number> <level>` starts a lesson; level is `A1 A2 B1 B2 C1 C2`.
- `title:` in the target language, `title.it:`... in the learner's.
- `numeral:` the lesson number spelled in the target language ("Lección
  primera"), and `numeral.pron.it:`... its figured pronunciation.
- `kind: revision` marks a revision lesson (every 7th built-in lesson).
- `audio:` (optional) names a recording, absolute or relative to the course's
  audio folder. Without it the app looks in that folder for a file whose name
  ends with the lesson number (`Leccion 12.mp3`, `L012.mp3`), and otherwise
  reads the text aloud with a downloaded voice.
- `voices:` (optional) the gender of each dialogue line's speaker, `f` or
  `m`, one per line in order: `voices: f m f m`. A monologue (a letter, a
  voicemail) has one letter repeated. Where the language has a voice of each
  gender (French, Spanish, English), the dialogue is spoken by both. The
  number of letters must match the dialogue's lines.

Sections, in this order:

- `dialogue:` the dialogue or text (a revision lesson's revision dialogue).
- `sounds.it:` pronunciation observations, free text.
- `notes.it:` the notes, free text; a revision lesson's grammar recap.
- `ex1:` exercise 1, sentences to translate into the learner's language.
- `ex2:` exercise 2, each missing word in `[brackets]` inside the target
  sentence; the translation is the prompt.
- `culture.it:` a cultural note, free text.
- `tasks:` open tasks (Mastery).
- `aside.it:` a word from the author (encouragement, an announcement), free
  text.

Free-text sections run until the next section. Number the notes (`1. ...`)
and start each from the word or phrase of the dialogue it explains.

`dialogue:`, `ex1:`, `ex2:` and `tasks:` hold items. An item starts with `- `
and the sentence in the target language. Indented lines under it give:

- `it: ...`, `en: ...` the translation for each base language, with the
  word-for-word sense in parentheses where the languages differ:
  `it: Come va (che tale)?`.
- `pron: ...` pinyin (Chinese, every item), transliteration (Arabic, every
  item) or vowel lengths (Latin, every dialogue line).
- `pron.it: ...` the figured pronunciation for an Italian reader (likewise
  `pron.en`, `pron.es`): the sentence spelled as that reader would read it
  aloud, following `content/<lang>/pronunciation.md`. Built-in Foundation
  courses give the whole line on every dialogue line of lessons 1–28, then
  only the line's new words ("… *sè*tëdei …"), each figured once, where it
  first appears in the lesson. The stressed syllable goes
  between asterisks and the app prints it in bold;
  `*...*` is bold in notes too. The app shows the learner's one.
- `refs: 1 3` (revision dialogue) the earlier lessons the line's words come
  from; the app shows "(1, 3)".
- `task.it: ...` and `rubric.it: ...` (tasks only): the instruction, and the
  self-check criteria separated by `;`. The item's sentence is a model answer;
  its translation is optional.

## Russian

Russian text (dialogue, exercises, titles, numerals, Russian words in notes)
shows its stress, as the Assimil book does: a combining acute (U+0301)
after the stressed vowel of every word of two or more syllables (зна́ю,
молоко́), and ё always written, with no mark (ещё). One-syllable words have
none, except a preposition or не that takes the word's stress (на́ пол, не́
был); a hyphenated word counts as one (по-ру́сски). The mark is for the
reader only: the app removes it from the text it gives the voice, and
ignores it when it compares typed answers, exercise 2 blanks, searches and
what speech recognition heard. `work/tools/figure_ru.py` writes the
`pron.it:` lines from the marked text and refuses a word without its mark;
`work/tools/stress_ru.py` checks every mark against a stress dictionary
(`--fix` corrects, `--context` compares homographs with a model). Never mark
a doubtful word from memory: `--say 'сло́во'` gives its stress.

## German

German text carries no mark: the spelling is that of Germany since the 1996
reform (ß after a long vowel, ss after a short one), with every noun
capitalised. Notes and books state a noun and a verb always in the same way,
so that `work/tools/check_de.py` can check them:

- a noun with its article and plural: `die Tür, -en`, `der Lehrer, -`,
  `das Haus, ¨-er`, `das Museum, die Museen`; in a table, `| die Tür | die
  Türen |`;
- a strong verb with its past forms and auxiliary: `gehen, ging, ist
  gegangen`, or with the present too: `fahren, fährt, fuhr, ist gefahren`; a
  reflexive one: `sich freuen, freute sich, hat sich gefreut`;
- German words in «guillemets»; a wrong form only right after "non" or "mai"
  (non «das Tür»), where the check leaves it alone.

`work/tools/figure_de.py` writes the `pron.it:` lines and refuses a word it
does not know or that has two sounds (die Band, das Band). `check_de.py`
prints what is certainly wrong (articles, plurals, cases after a preposition,
adjective endings, capitals, old or Swiss spelling, haben for sein), with
`--unknown` what is doubtful. Never state a gender, a plural or an auxiliary
from memory: `check_de.py --say Tür gehen` gives them.

## Chinese

Simplified characters, without spaces, with full-width punctuation (，。？！：；
“”《》). Every dialogue, ex1 and ex2 item has its pinyin in `pron:`, with the
punctuation and capitals of our alphabet:

- the tone marks of the dictionary, none on a neutral syllable (`xièxie`,
  `wǒmen`, `kànkan`); two third tones in a row stay as they are (`nǐ hǎo`);
- 不 and 一 with the tone they are said with: `bú shì`, `bù hǎo`, `yí ge`,
  `yì bēi`; `yī` alone, in numbers and ordinals (`dì yī`, `shíyī`); 不 is
  neutral in `shì bu shì` and `kànbudǒng`;
- words joined as in GB/T 16159: `Zhōngguórén`, `zhège`, `liǎng ge`,
  `kànguo`, `chī fàn`; 儿 is an r (`yìdiǎnr`, `zhèr`), and stays in the text.

In ex2 the brackets stand around whole words: `我[是]意大利人。`; the learner
may type the characters or the pinyin, with or without tones. In notes and
books a Chinese word is followed by its pinyin: «银行 yínháng», 银行 yínháng,
`| 银行 | yínháng |`; a wrong form comes only right after "non" or "mai".

`work/tools/pinyin_zh.py FILE --write` writes the `pron:` lines that are
missing and lists those it is not sure of. `work/tools/check_zh.py` prints
what is certainly wrong, with `--unknown` what is doubtful, with `--hsk 3` the
words above a level. Never state a reading or a measure word from memory:
`check_zh.py --say 银行 书` gives them.

## Arabic

Every vowel inside a word is written, with šadda and sukūn; the last letter
stands bare where its ending is not said («هَلْ تُرِيد جَرِيدَة؟»), and a sukūn on it
is a real one («هَلْ», «لَمْ يَكْتُبْ»). An ending is written only where it is said:
before a word that begins with hamzat al-waṣl («الدَّرْسُ الأَوَّل»), on a ة followed
by its complement («عُلْبَةَ شَاي»), before a suffix (whose own last -a or -i is not
said: «بَيْتُك»), in -an wherever the spelling has its alif, in the subjunctive, in
the past, in 11–19. The article's ل has no sukūn («القَمَر»). Punctuation is ، ؛ ؟
and “ ”; numbers are in words. The order of šadda and vowel in the file does
not matter.

Every dialogue, ex1 and ex2 item has its transliteration in `pron:`, never in
brackets, written by `work/tools/translit_ar.py FILE --write` from the text
alone: it reports a missing vowel and guesses none. The numeral's one is
`numeral.pron.it:`. In notes and tables the Arabic stands in «» with its
transliteration («كِتَاب kitāb»), or in cells of its own; the same tool
completes them. A plural in a table comes from
`work/tools/check_ar.py --say كِتَاب`, never from memory. `check_ar.py` prints what
is certainly wrong, with `--unknown` what is doubtful, with `--level A2` the
words above a level; people and places go in its table NAMES. Both need the
dictionary that `check_ar.py --build` makes in `~/.local/share/marea-arabic`.

The learner may hide the vowels (the box above the dialogue): the short ones,
sukūn and the small alif go from the sentences, while šadda, -an, hamza and
madda stay; notes, tables and books keep all. In exercise 2 vowels are never
asked, and ا for أ, ه for ة, ى for ي are right.

## Checking

`marea --check <file>...` lists what is wrong in a built-in lesson (a
number outside its level's range, a missing translation, title or note in
one of the course's base languages, an exercise 2 sentence without
`[blanks]`, a missing `pron:` where due) and, on lines with "gap:", what it
still lacks to be finished: the figured pronunciation of lessons 1–28 (1–14
in Vietnamese, none in Chinese and Arabic), the
revision lesson of every 7th place, the lesson references of a revision
dialogue, the open tasks of a Mastery lesson.

## The app's own words

`content/ui/<base>.txt` translates the app's interface (buttons, menus,
messages) for learners whose language is `<base>`; a language without a file
sees the English. The file holds pairs of lines, the English text exactly as
it is written in the code and then its translation, with a blank line between
pairs. Lines starting with `#` are comments, and `\n` stands for a line break.
`{0}`, `{1}`... are filled in by the app (a number, a lesson, a language) and
must all appear in the translation, in any order. A count has two entries,
singular and plural (`{0} lesson`, `{0} lessons`).

```
Today's lesson
Lezione di oggi

Lesson {0} of {1}
Lezione {0} di {1}
```

The code looks texts up with `tr("...")`, `trf("...", &[...])` and
`plural(n, "...", "...")` (`src/i18n.rs`); `cargo test` fails when a text in
the code has no entry in a table, when an entry is no longer used, or when
the `{0}` places differ. A new table is added to `TABLES` in `src/i18n.rs`.

## Example

```
course: es
stage: foundation
bases: it
name: Spanish
name.it: Spagnolo

== 1 A1
title: ¡Hola!
title.it: Ciao!
numeral: Lección primera
numeral.pron.it: lecthióm priméra
voices: m

dialogue:
- Hola, Marta. ¿Qué tal?
  it: Ciao, Marta. Come va (che tale)?
  pron.it: óla, màrta. che tal?

sounds.it:
1. La h non si pronuncia mai: hola si legge óla.

notes.it:
1. ¿Qué tal? è il modo più comune per chiedere "come va?". In spagnolo le
   domande si aprono con ¿ e si chiudono con ?.

ex1:
- ¿Qué tal, Pedro?
  it: Come va, Pedro?

ex2:
- Muy [bien], [gracias].
  it: Molto bene, grazie.

culture.it:
In Spagna ci si saluta spesso con due baci sulle guance, anche appena presentati.
```
