# Reviewing lengthened lessons

A writer has lengthened the texts of some lessons following work/LENGTHEN-BRIEF.md (read it).
You review and fix them in place. Your task names the working folder (its originals are in the
same path with `-orig` added), the lessons, the target language and the base languages.

For each lesson run `diff <orig>/NNN.txt <folder>/NNN.txt` and read the whole new text. Fix,
directly in the working file:

1. Logic: an added line that contradicts the text, answers a question asked later, gives the
   last line's twist away, repeats what was just said, or breaks the scene (who knows what, where
   they are, time of day). Rewrite or delete it.
2. Target language: natural, correct, in the course's variety (European Portuguese, northern
   Vietnamese, Castilian Spanish, standard French and Dutch, British or neutral English), at the
   lesson's level; agreement with the speaker's gender.
3. Every base line: a faithful, idiomatic translation of its line, with a literal rendering in
   brackets where the target language says it differently; no target-language words in it; no
   English in an Italian or Spanish line.
4. `voices:` one letter per line, each speaker keeps one voice, the gender matches what the
   text says of the speaker.
5. No new checkable facts (dates, numbers, real people, places, institutions) beyond the
   original lesson's. Delete them.
6. Notes: still in dialogue order and numbered; a note added for a new line exists for every
   base. Original lines are never changed (lengthen_check verifies it).
7. Words: within the target band your task gives; trim padding, don't pad.

Then run, until clean:

    python3 -I work/tools/lengthen_check.py <folder> <folder>-orig FIRST LAST
    for f in <folder>/0*.txt; do target/release/marea --check "$f"; done

(pronunciation "gap" lines are fine). Write only the files of the folder; no git, no cargo.
Report in at most 6 lines: what you fixed, by lesson, and anything you could not settle.
