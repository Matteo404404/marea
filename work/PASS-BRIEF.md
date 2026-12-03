# Gloss and exercise pass over a Foundation course

Two fixes found by the course reviews (work/audit/), on the lesson files named in your task
(working copies, one lesson each). Read content/FORMAT.md and the course's writer brief
named in your task first. Change only what is described here.

## 1. Literal renderings in brackets

Assimil gives, under the idiomatic translation, the word-for-word sense wherever the target
language builds the sentence differently: "Tengo hambre." → "I'm hungry. (I have hunger.)".
Marea's lessons 1–14 do it; later lessons almost stopped. In each dialogue line's base-language
translation (the `<base>:` line under it), add the literal rendering in brackets when the
structure, an idiom or a word's literal meaning differs from the base language, in the
style the course already uses (round brackets after the sentence for a whole literal version;
square brackets inside for a word the target language leaves out). Not when the two languages
say it the same way. In a lesson, expect one line in three to five to need it; idiom-heavy
lessons more. Never change the target-language line.

## 2. Exercises that copy the dialogue

ex1 (translate) and ex2 (fill the blanks) should recombine the lesson: new sentences built from
its words and forms (and earlier lessons'), not its dialogue lines. For every ex1 or ex2 item
that is a dialogue line of the same lesson word for word (or that line with only a name, a
"señor"/"monsieur" added or one word changed), write a new sentence:
- same size as the course's other items at that stage; only words and forms the learner has
  met by this lesson (this dialogue or earlier lessons; when unsure, check with
  `python3 -I work/tools/progression.py . <lang> foundation N N`);
- ex2: the blanks keep one possible answer, and test words of this lesson;
- give its base-language translation in the same format.
Keep at least half of the items as they are when they already recombine. In lessons 1–6, where
ex1 is words and phrases of the dialogue by design (METHOD.md), leave ex1 alone.

## Checks

`target/release/marea --check FILE` on every file you changed: no errors. Write only the files
of your task. Reply with one line per lesson: brackets added, exercise items rewritten.

## Rules added after the Spanish pass

- A proverb, saying or fixed idiom is never altered to make a "new" sentence: in a lesson about
  proverbs, the exercises keep the proverbs whole (they are the lesson's content), or use them
  in a short new context ("Mi abuela siempre dice: más vale tarde que nunca").
- Use only words met in this or an earlier dialogue; a new form of a known word is fine.
