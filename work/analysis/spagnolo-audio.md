# How the "Lo Spagnolo" recordings are built

Measured on 2026-12-02 from the audio archive in
/home/plugga404/Documents/VS_files/personal/data/marea-books/ (100 MP3 files, one per lesson,
4 CDs; nothing for exercise 2 or the notes). Sampled lessons 1, 2, 3, 5, 7, 8, 10, 12,
15, 18, 20, 22, 25, 28, 30, 50, 51, 75, 100: silences with ffmpeg silencedetect, the order
of what is said with whisper, the voices by pitch. Structure only; no transcript kept.

## One lesson, in order

1. **The number**, said by a male narrator: "Lección" + the ordinal in words in the first
   lessons (primera, segunda, tercera, séptima, décima), the number as a number later
   (treinta, cincuenta, cien). Then about 2 s of silence.
2. **The title**, then about 3 s of silence.
3. **The dialogue.** A scene-setting line, when the book has one, is read as part of the
   text by the narrator (lesson 30 opens with one).
4. **"Ejercicio 1. Traduzca."**, by the narrator, then the five sentences of exercise 1,
   each followed by a 3–6 s gap to translate it aloud.
5. About 8 s of silence; a short music sting at the end of some lessons.

Revision lessons (7, 14, 21, …) record only "diálogo recapitulativo" (said as the title)
and the revision dialogue, with long gaps; no exercise.

## The dialogue: twice at first, then once

| Lessons | Readings | Gaps between lines |
|---|---|---|
| 1–12 (checked up to 12) | twice: first slowly, line by line, then the whole dialogue again at a normal pace | first reading: 3–6 s after each line, about as long as the line itself plus 2–3 s (time to repeat it); second reading: about 1 s |
| 15 onwards | once, at a natural pace | 0.4–1 s; about 1 s after a question or a change of speaker, 0.5 s inside one speaker's turn |

In the first reading a long line is cut into its sense groups with a gap after each
(lesson 12: "Para casarme, yo necesito encontrar un hombre…" / "…bueno, guapo, rico y
tonto."), so no repetition is longer than about 4 s.

## Voices

- A male narrator for the number, the title, "Ejercicio 1, Traduzca" and the
  scene-setting lines (about 115–135 Hz).
- Each speaker of the dialogue has their own voice and keeps it: a man and a woman in
  lesson 2 (about 120–145 Hz against 240–290 Hz), two women in lesson 51. The exercise
  sentences are read by one of the dialogue voices, not the narrator.
- Speed: natural and unhurried from lesson 1; the slowness of the early lessons comes
  from the gaps, not from slowed speech.

## Length

56–135 s per lesson. Lessons 1–12 are long for their text (the double reading:
88–135 s); from lesson 15 they are 56–117 s and grow with the dialogue.

## Compared with Marea (src/session.rs, src/audio.rs)

- Same: one voice per speaker (`voices:`), natural speed, short gaps in the whole-dialogue
  playing (0.6 s, 0.85 s after a question, close to the book's 0.5–1 s).
- Marea's slower speed in the first Foundation lessons is made by the voice engine;
  Assimil keeps natural speed and adds gaps instead.
- "Pause to repeat" is Marea's version of the first slow reading (gap = the line's length
  × the pause factor + 0.3 s, so about the book's).
- Assimil reads the number and the title, and records exercise 1 as a series with
  translation gaps. Marea does not speak the number or the title, and speaks an
  exercise sentence one at a time when it is pressed (session.rs, "ex1").
