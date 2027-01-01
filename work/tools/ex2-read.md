# Reading the wider blanks of exercise 2

`work/tools/ex2_widen.py LANG STAGE` has proposed, for every sentence of exercise 2, a wider blank: `3 [Je suis de Lyon]. Et vous ? | it: Sono di Lione. E Lei?`.
The learner sees the translation and the sentence without the words in brackets, one dot for each letter, and writes the missing words.
You read every line and write down **only the lines to change**. Most are good: expect to change one or two in ten.

Change a line when:

1. **The translation does not say what is missing.** Another tense, person, number, subject or word would fit the translation just as well, and neither the
   dots nor the printed part settles it. Give a translation that is natural and closer to the sentence. Never a calque nobody would say. A
   synonym the learner can rule out by the number of letters is no problem. Formal or informal "you" that the translation cannot show gets the tag the course
   already uses: `(formal)`, `(to a friend)`, `(a un amico)`, `(formale)`.
   Every translation given (it, en, es) is read by a different learner: each must work on its own.
2. **The brackets cut a phrase badly.** They must begin and end where a phrase does: not between article and noun, verb and its particle, the two halves of a
   compound or of an idiom; not leaving one meaningless little word printed. Move the brackets and keep about the same number of words.
   At most two pairs of brackets in a sentence; `¿ ¡` and the final mark stay outside.

Never change the words of the sentence itself. A sentence that is wrong or unnatural in its language goes in the doubts, with the reason.

Your file (the same lesson headings, only what changes; the numbers are those of the sentences):

```
== 12
2 [Il y a un peu de] farine.
   it: C'è un po' di farina.
5 Tu as [du pain] ?
== 15
1 [Elle est partie hier].
   en: She left yesterday.
== doubts
23.4: "..." is not said; people say "..."
```

Each line gives the whole sentence with its brackets, even when only the translation changes; under it only the translations that change.
Run `python3 -I work/tools/ex2_edits.py PROPOSED YOURS --check` until it says 0 problems (it writes nothing). Change no other file.
