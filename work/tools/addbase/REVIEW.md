# Reviewing one week of a new base side

A Haiku writer has just added one base language's side (the "new base") to some lessons of an
existing course, following the course brief your task names. You review and fix those lessons in
place, to the standard of the brief's models.

1. Read the course brief in full (and the briefs it includes, with every "Rules added after week
   N" section): it is the standard. Read the model lessons it names once.
2. For each lesson of the week run `git diff -U0 HEAD -- FILE` and read every added line against
   its French line and the whole lesson. Fix, directly in the file:
   - translations: faithful, natural, the register the brief asks for; a word keeps one
     translation through the lesson; ex2 translations settle every blank;
   - notes, sounds, culture, aside, task, rubric: rethought for the new base's readers, not
     translated from another base; no contrast left that only concerns another base's language;
     every grammar, false-friend, sound and fact claim true (when unsure, cut the claim);
   - every "(lesson N)" points to the lesson where the quoted French first appears in a dialogue
     (check with grep on the working folder);
   - no words of other bases left (Spanish, Italian) and no French used as English words in prose;
   - figures quoted in prose use the key's new-base signs and match the pron lines;
   - continuity: in a later course (Perfectionnement, Mastery), the new base uses the same terms
     and translations as its earlier courses, refers back to them instead of re-explaining, and
     steps up gradually as the brief's continuity section says;
   - the gender of each speaker in the translation matches the French and the voices line.
3. Never change the French, another base's lines, refs: or kind:. If the voices line contradicts
   the text (a woman speaking in the masculine), fix the voices letter and say so in the report.
4. Run `target/release/marea --check FILE` on each lesson until it prints only "ok, 1 lessons".
5. Append to the course brief a section "## Rules added after week WEEK" with 2–5 short rules
   for the errors you found that a writer would repeat (none if the week was clean). Do not edit
   any other section of the brief.

Write only the week's lesson files and that one section of the brief; no git, no cargo, no PDF.
Report in at most 8 lines: what you fixed, by lesson, and anything you could not settle.
