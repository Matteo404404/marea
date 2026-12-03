# Lengthening a course's dialogues to the books' curve (Foundation and Perfectionnement)

The Assimil books' texts grow lesson after lesson and then stay level: Foundation from about 35
words in lesson 1 to about 150 by lesson 60, Perfectionnement from about 200 words to about 320
by lesson 40 (work/tools/lengthen_check.py, CURVE). A later lesson is never clearly shorter than
an earlier one. Your job: make each text of your week longer, in the same scene, to the target
your task gives for each lesson. Everything you write is original. Your task
message gives: the target language, the base language(s), the course's writer brief, the
working-copy folder, the pronunciation tool.

## Read first

1. The course's writer brief (named in your task): everything there still holds.
2. content/FORMAT.md: the file format.
3. The lessons of your week (working copies), and in content/<lang>/ the two lessons before
   each of them (to see the level, and what the learner has met).
4. work/freq/<lang>-missing.txt: frequent words of the target language no dialogue uses yet.

## Targets (words of target text in the dialogue; Vietnamese: syllables)

Your task lists each lesson with its present words, its aim and its upper bound. Reach the aim
(up to 15% over is fine), never pass the bound. Line caps: Foundation lessons 1–14 at most 12
lines, 15–29 at most 16, from 30 at most 18; Perfectionnement at most 28. Lines grow with the
lesson number as in the books: lessons 1–14 short lines of 3–8 words, 15–29 5–10, from 30 most
lines one full clause of 8–14 words. Revision lessons are not touched.

## Perfectionnement texts

Not all are dialogues: a story, a portrait, a letter, a report keep their kind; add sentences
(one per line, as the lesson already does) that deepen the same piece: a detail, a consequence,
an opinion, a reaction, a second example. Grammar and vocabulary of B2–C1, as the lesson
already uses. A monologue keeps its single voice.

## Facts

Add no checkable fact the lesson does not already state: no new dates, numbers, statistics,
names of real people, works or places, nor claims about real institutions. Add what cannot be
wrong: what the characters do, say, feel and think, descriptions of the scene, everyday detail.

## Lessons 1–14

They also carry `pron.xx:` under every line; delete it for each new or changed line as below,
the tool writes it again. New lines use only words and grammar the lesson or the lessons before
it already have, or very common ones a beginner meets on day one (greetings, numbers, yes/no).

## How to lengthen

- **Every original line stays, word for word, punctuation included**, in the same order: other
  lessons, revision lessons and the course book quote them. You may add new lines between them
  (a question and its answer, a detail, a reaction), and add words before or after an original
  line inside the same line, as long as the original text stays unbroken inside it. When you
  add words after a question, the question mark moves to the end and the opening mark (¿ ¡ in
  Spanish) stays where it was.
- **The last line stays last**, untouched: it is the punchline or the close. Do not give the
  twist away earlier.
- **Read the whole dialogue after each addition.** An added clause must not answer a question
  the dialogue asks later, nor contradict the answer it gives; a new detail must not break the
  scene's logic (if the problem is returning a wallet, its owner is not a colleague seen every
  day); no odd precision for its own sake; no new question right before an original answer that
  answered something else.
- Lines grow, not only their number: from lesson 30 most lines are one full clause of 8–14
  words, some with a subordinate clause.
- Keep the scene, speakers and tone. Natural, spoken target language, in the course's variety.
- Grammar: only what the learner has met by this lesson. If an original dialogue repeats one
  structure line after line (a drill), your added lines use other everyday constructions.
- **Everyday words the course lacks:** in each lesson bring in 4–6 words from
  work/freq/<lang>-missing.txt where they fit naturally (skip swearing, slang, violence, English
  words, and words the learner cannot meet yet); not the same word twice in your week.
- **Plural address and "our"/"your" (plural):** where a speaker talks to two or more people,
  use the plural forms of the language; use the plural possessives where natural; a short note
  the first time in your week.
- A lesson built on a refrain keeps its device: lengthen the answers, not the refrain.

## What to update in the same file

- `voices:` one letter per dialogue line, each speaker keeping their voice.
- Under every new or extended line, its translation in **every base language of the course**
  (`es:`, `it:`, `en:`...), idiomatic, with the literal rendering in brackets where the
  target language says it differently: at least one line in three should have one.
- **Do not write `pron.xx:` lines.** Delete the `pron.xx:` lines of every line you changed;
  the course's tool rewrites them.
- Notes (`notes.xx` for every base): keep them, in dialogue order. Add a note only for a word
  or phrase that truly needs one, written for each base's learner; renumber to keep order.
- `aside.xx:` if it says the lesson is short or long, make it true or drop the remark.
- Exercises, culture, title and everything else: unchanged.

## Checks, for your week (fix until clean)

```
python3 -I work/tools/lengthen_check.py <working folder> <working folder>-orig FIRST LAST
for f in <working folder>/0NN.txt; do target/release/marea --check "$f"; done
```

The first must print "ok" for every lesson; the second no errors (pronunciation "gap" lines are
fine). Write only the files of your week. No git, no cargo, no other files.

## Report

One line per lesson: old → new words and lines; anything you were unsure of.
