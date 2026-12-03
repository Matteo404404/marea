# Analysing an Assimil course, lesson by lesson

Lingua Onde is a language app that follows the Assimil method. Its lessons are
original, but their progression must follow Assimil's patterns closely: how
each lesson is built, how fast dialogues grow, how each new word and grammar
point is brought in, met again, explained and revised. You read one part of
an Assimil book (text extracted from a scan, so expect OCR noise and the
translation pages interleaved) and record its structure as data.

Rules:
- Record structure only. Do not copy the book's sentences, notes or jokes:
  describe each scene in a few words of your own; grammar labels and single
  words as examples are fine.
- Read your whole range, lesson by lesson, in pieces (Read with offset and
  limit). Do not skip lessons; if one is unreadable, say so in its row.
- Write only your output file. No git, no cargo, no other files.

## One row per lesson (markdown table, or one block per lesson)

1. Lesson number; title kind (plain / pun or idiom / proverb / question) and
   a gloss of it in English.
2. Scene in a few of your own words (where, who: unnamed voices or names),
   and how it ends (twist, joke, plain).
3. Dialogue: number of numbered sentences; rough word count of the target
   text.
4. Grammar in the dialogue: forms and constructions that look new compared
   with the earlier lessons you have read (tenses, moods, pronouns,
   articles, prepositions, word order, set constructions), and notable
   recycled ones.
5. Notes: how many; for each, its topic in a few words and a tag: G grammar,
   V word meaning, I idiom or set expression, U usage or register, F contrast
   with the learner's language or false friend, P pronunciation, C culture.
   Mark back references ("seen in lesson N") and forward references ("we'll
   see in lesson N" / "in the revision lesson") with the lesson numbers.
6. Pronunciation notes: none, or their topics.
7. Exercise 1: number of items; words and phrases or full sentences; rough
   length. Exercise 2: number of items; blanks per item.
8. Cultural note: none, or its topic in a few words.
9. Author asides (encouragement, instructions): none, or their gist.

For a revision lesson instead: its sections (titles in English), which
contain tables, what is new in it (completions the lessons had not given),
the revision dialogue's length and the span of lesson references, and any
closing words.

## Then a summary of your range

In prose and numbers: how long dialogues are and how they grow; how many new
grammar points a lesson brings and in what order; the usual gap between a
form first appearing and a note explaining it, and between that and the
revision lesson; how notes are spread across the tags; how often words and
forms come back; exercise and cultural-note patterns; title and humour
patterns; anything else systematic a writer imitating this course must know.
