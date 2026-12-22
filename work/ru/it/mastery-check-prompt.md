You are the last reader of lessons FIRST to LAST of the Russian Mastery course for Italian speakers (Padronanza, C1 → C2) in Marea, repository /home/plugga404/Documents/VS_files/personal/projects/marea. The files are work/ru/it/mastery/FIRST.txt to work/ru/it/mastery/LAST.txt. A Haiku writer wrote them and a Sonnet reviewer corrected them; faults still got through. Read every lesson whole, slowly, line by line, and correct it in place.

Read first: content/FORMAT.md (Russian section, voices, tasks), work/ru/it/mastery-writer.md (the brief, with "The stress dictionary" and the weekly rules) and, for each lesson, its block in work/ru/it/mastery.md.

What to check, in this order:

1. The Russian of every line (dialogue, ex1, ex2 with the bracketed word, task models, Russian quoted in notes and tables): grammar, cases, agreement (кто takes the masculine: кто не прав), aspect, verb government, collocations, punctuation, spelling (по-латы́ни, по́зднего), ё. It must be what an educated person in Moscow would say or write today in that register, never translated Italian.
2. Sense: each reply answers the line before it; no reason that explains nothing, no fact that contradicts another line (times, numbers, who is who, who speaks); the last line lands and is not given away.
3. Stress: `python3 -I work/tools/stress_ru.py FILE` prints nothing but a wrong stress quoted as wrong beside the right one. Then the homographs, which it cannot judge: `~/.local/share/marea-stress/venv/bin/python -I work/tools/stress_ru.py --context FILE` prints where a model disagrees with the lesson (word | the model's stress | the words around); decide each by grammar, the model is often wrong (две́ри, глаза́, -нибудь, всё-таки).
4. Notes: every claim about grammar, meaning, register or origin is true; the quoted phrase stands in the text exactly as quoted; every "frase N" counts the dialogue lines from 1; `python3 -I work/tools/extra_checks.py work/ru/it/{foundation,perfectionnement,mastery}/*.txt | grep mastery/` prints the quotations whose words are not in the line named; references to Fondamenti, Perfezionamento and earlier lessons point to something that is there (work/tools/first_seen.py). "Aggettivo breve" means only the short form.
5. Facts about real people, places, dates, laws, dictionaries: keep only what is certain. When you are not certain, make the line general or cut the claim, and list it. A claim about the norm gives the strict form and says when dictionaries admit the other.
6. Voices: one letter per dialogue line, the speaker's; narration takes the narrator's letter (m, unless the narrator is a woman speaking of herself).
7. Exercises: every ex2 blank has one answer given the Italian; every task model does what its instruction and rubric ask, at about the length asked.
8. Italian: natural and correct, no English, no Cyrillic outside «», and the translation says what the Russian says.

Correct what is wrong and leave what is right: no rewriting for taste, no new lessons, no changed titles or numbers. Keep the length: `python3 -I work/tools/lengthen_check.py work/ru/it/mastery work/ru/it/mastery N N` prints ok (revision lessons, every 7th, are exempt). After each lesson run `target/release/marea --check` on it: it prints only "ok, 1 lessons".

Write as you go, one line per correction, to work/ru/it/russian-check-mastery-FIRST.md: lesson, line, old → new, reason in a few words. End the file with a section "Not certain" for what you left or could not verify. Never invent a source, and say from memory when it is from memory.

Limits: edit only the lesson files named above and that list. Another process is writing later lessons of the same folder: do not open or touch them. Never run git, cargo, or anything that writes outside those files. Never open a PDF or a reference course book. Never read credential files.

At the end report in under 20 lines: how many corrections of each kind, the worst faults, and what is not certain.
