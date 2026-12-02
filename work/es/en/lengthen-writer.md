# Lengthening the Spanish Foundation dialogues (lessons 15–75)

The Spanish course for English speakers (content/es/foundation-*.txt) has as many
dialogue lines as the Assimil books, but its lines are too short: from lesson 15 its
dialogues carry a half to a third of the words of the books (work/PATTERNS.md,
"Length across all the books"). Your job: make each dialogue of your week longer, in the
same scene, so it reaches the target below. Everything you write is original.

## Read first

1. work/es/en/writer.md: the rules this course was written by (Spanish of Spain, the
   English glosses, notes, exercises). Everything there still holds.
2. content/FORMAT.md: the file format.
3. The lessons of your week in work/es/en/lengthen/NNN.txt (your working copies), and
   the two lessons before your week, to know what the learner has already met.

## Targets (words of Spanish in the dialogue)

| Lessons | Words | Lines |
|---|---|---|
| 15–25 | 55–75 | 8–12 |
| 26–35 | 65–95 | 9–13 |
| 36–50 | 80–120 | 10–15 |
| 51–75 | 95–140 | 11–16 |

Aim for the middle of the range. Revision lessons (21, 28, 35, 42, 49, 56, 63, 70) are
not touched.

## How to lengthen

- **Every original line stays, word for word**, in the same order. Other lessons, the
  revision lessons and the course book quote them. You may:
  - add new lines between them (a question and its answer, a detail, a reaction);
  - add words before or after an original line inside the same line, as long as the
    original text stays unbroken inside it ("Tuve que trabajar hasta tarde" may become
    "Tuve que trabajar hasta tarde, porque mi jefe estaba de viaje").
- **The last line stays last**, untouched: it is the punchline or the close. Do not give
  the twist away earlier.
- Lines grow too, not only their number: from lesson 30 most lines are one full clause
  of 8–14 words, some with a subordinate clause (porque, cuando, que, si).
- Keep the scene, the speakers and the tone. Natural Spanish of Spain, said aloud.
- Use only grammar the learner has met (up to this lesson in the course). New words:
  at most 6–8 per lesson beyond the original ones, everyday and concrete, each clear
  from the English gloss. No forms that a later lesson's note presents as new.
- A lesson built on a repeated line (lesson 40's "¿Y después?") keeps its device:
  lengthen the answers, not the refrain.

## What to update in the same file

- `voices:` one letter per dialogue line, each speaker keeping their voice.
- `en:` under every new or extended line: natural English, with the literal
  rendering in brackets where Spanish works differently, as the course does.
- **Do not write `pron.en:` lines.** Delete the `pron.en:` of any line you changed;
  a tool rewrites all figured lines afterwards.
- `notes.en:` keep the notes, in dialogue order. Add a note only for a word or phrase
  that truly needs one (an idiom, a false friend for English speakers), never for new
  grammar. If you add a note, renumber so they stay in order.
- `aside.en:` if it says the lesson is short or long, make it true or drop that remark.
- `ex1:`, `ex2:`, `culture.en:`, the title and everything else: unchanged.

## Checks, for your week (run them, fix until clean)

```
python3 -I work/tools/lengthen_check.py work/es/en/lengthen work/es/en/lengthen-orig FIRST LAST
for f in work/es/en/lengthen/0NN.txt; do target/release/marea --check "$f"; done
```

The first must print "ok" for every lesson. The second must print no errors (lines about
pronunciation "gap" are fine: the tool fills them). Write only the files of your week.
No git, no cargo, no other files.

## Report

One line per lesson: old → new words and lines, and anything you were unsure of.

## Rules added after week 15–20

- An original line keeps its punctuation exactly, the opening ¿ and ¡ included. When you
  add words after a question, the ¿ stays where it was and the ? moves to the end:
  "Entonces, ¿qué te gusta?" → "Entonces, ¿qué te gusta ver?", never "¿Entonces, qué te gusta ver?".
- Do not add a question right before an original answer that answered something else: in
  lesson 19, "¿Y no te aburres?" before "No, sin subtítulos" made the answer muddled.
- Glosses say what the Spanish says: "Es que tengo sueño" is "It's just that I'm sleepy".

## Rules added after week 22–27

- A new detail must not break the scene's logic: if the problem is returning a wallet, do
  not make the owner a colleague the speaker sees at work every day.
- Double object pronouns (se lo, se la, dársela) first appear in lesson 33: none before it.
- No odd precision for its own sake ("the 29th of February, at ten in the evening" as a
  birthday).

## Rules added after week 29–34

- An added clause must not answer a question the dialogue asks later, nor contradict the
  answer it gives: "solo diez minutos, porque entró mucha gente" before "¿Por qué?" /
  "Porque me perdí"; "después de ver una película" before "¿Qué hiciste hasta las tres?" /
  "Preparé la reunión". Read the whole dialogue after each addition.

## Rules added after the course review (2026-12-02), from lesson 43 on

- **Everyday words the course lacks.** work/freq/es-missing.txt lists the most frequent
  Spanish words that no Foundation dialogue uses yet, most frequent first. In each lesson,
  bring in 4–6 of them where they fit the scene naturally (hablar, nosotros, nuestro,
  seguro, demasiado, encontrar, feliz, esposa, ojos, manos...). Skip swearing, slang,
  violence, English words and anything the learner cannot meet yet. A word used counts:
  do not pick one already in your earlier lessons of the week.
- **Plural "you" and "our".** The course almost never addresses several people. Where a
  speaker talks to two or more people, use vosotros (friends, family) or ustedes (polite):
  ¿Queréis...?, ¿Ustedes vienen...? Use nuestro / nuestra / vuestro where natural.
  Add a short note the first time one of these appears in a lesson of your week.
- **Literal renderings.** In every en: line where Spanish says it differently, add the
  literal rendering in brackets, as lessons 1–14 do: "I'm hungry. (I have hunger.)",
  "It's a bit big on me (It stays me a bit big)". At least one line in three of a lesson
  should have one from now on; not where the two languages say it the same way.
- **No grammar drill.** If an original dialogue repeats one structure line after line,
  your added lines use other, everyday constructions.
