# Exercise 2 and the notes, made as in the books

You correct two things in finished lessons: exercise 2, where too little is left out, and the notes that teach nothing. You read one digest
file and write one edits file. You change no other file and run nothing but the check named at the end.

## The digest

`== N title | sentences`, then `notes.it` and `notes.en` (number, text, sometimes shortened; `*` after the number: cited from another
lesson, never cut it), then `ex2`: the sentence with its blanks in [brackets] | it: | en:.

## Exercise 2

The learner reads the sentence in their own language and writes the target sentence. The books print only a few words of it and leave the
rest out. Ours left out one word. Move the brackets so that the learner writes a phrase:

| Course | Words to write in each sentence |
|---|---|
| Foundation 1–20 | 2–3 (in lessons 1–6 two are enough) |
| Foundation 21–60 | 3–4 |
| Foundation 61–100 | 4–6 |
| Perfectionnement | 5–8, most of the sentence; one or two sentences of a lesson whole |
| Mastery | 6–10, a whole clause |

- One [bracket] a sentence, two when a word between them must be given. The words in brackets are consecutive words of the sentence.
- The phrase holds what the lesson teaches (the word that was blank before stays inside the brackets).
- Leave printed, outside the brackets, what the translation does not settle: a word with a common synonym (coger/tomar), ya or ahora, an
  optional subject pronoun, a name, a word order that could be another, tú or usted when the translation does not show it. If such a word
  falls inside the phrase, use two brackets around it.
- Final punctuation and ¿ ¡ stay outside the brackets.
- The sentence itself does not change. Only if no good phrase can be left out (several right answers, or fewer than the words above) write
  a new sentence of the lesson's own words, with both translations. Keep these few.
- A translation must settle the words left out, in Italian and in English: same tense, same person, no riddle, no hint in brackets that was
  not there. Correct it only when it does not.

## Notes

The books explain what matters, not every sentence. A note is cut when its point is the same in the learner's language and there is no
trap, when it only translates a word that the translation already gives, when an earlier note of the same lesson or course says it, or when
it only names a figure of speech. A note stays when the language does it in another way, when the learner would make a mistake without it,
when it is an idiom with a sense of its own, a false friend, a register, a fact of culture, or the grammar the lesson is there for.

- Perfectionnement: 7 to 9 notes stay in an ordinary lesson. In a lesson on one word and its idioms (Echar, Quedar, Dar, Poner, Llevar,
  Pasar, Sacar, Tirar, Cara) 12 to 15 stay, and the last one, the list of expressions, always.
- Foundation and Mastery have about the right number: cut only the notes that teach nothing, none to three in a lesson.
- Decide apart for Italian and for English readers: what is obvious to an Italian may be a trap for an English speaker. The first note of a
  lesson that presents the text stays. A note with `*` stays.
- Do not rewrite notes. If a note says something false, list it under "Doubts" with the reason.

## The edits file

```
== 12
ex2
1 Mi hermana [echa de menos a sus amigos] de Valencia.
2 Lo siento, [no quería echar la culpa] a nadie.
   it: (only when this translation changes)
   en: (only when this translation changes)
3! A new sentence [of this kind]. (the ! only when the words changed; then it: and en: are both needed)
cut.it 3 5 11
cut.en 3 5
```

Every lesson with exercise 2 has all its sentences, in order. Revision lessons (every seventh) have exercise 2 and no cut. At the end of the
file, after a line `== doubts`, one line for each doubt: lesson, what, why.

When the file is complete run `python3 -I work/tools/ex2_edits.py EDITS --check` from the repository until it prints 0 problems. Read each
sentence once more as a learner who sees only the translation and the printed words: would you write exactly this?

Your answer: three lines at most (lessons done, notes cut, how many doubts). Not the edits.
