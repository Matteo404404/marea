You audit the cohesion of the three Russian courses for Italian speakers in Marea, repository /home/plugga404/Documents/VS_files/personal/projects/marea: Fondamenti (work/ru/it/foundation, 100 lessons), Perfezionamento (work/ru/it/perfectionnement, 70), Padronanza (work/ru/it/mastery, 100), and their Italian books (content/ru/appendix-foundation.it.txt, appendix-perfectionnement.it.txt, appendix-mastery.it.txt). One learner takes them in this order: they must read as one path. The Russian texts are final: you work on the Italian notes, tables, translations and books.

Read first: content/FORMAT.md (Russian section), work/ru/it/shared.md, work/ru/it/PLAN.md, and the last part of work/ru/it/followups.md. Work with scripts that extract what you compare; do not read the 270 lessons one after the other.

1. References. List every "(Fondamenti, lezione N…)", "(Perfezionamento, lezione N…)", "(lezione N…)" of Perfezionamento and Padronanza and check that the lesson named really teaches or shows that point (open its notes). Correct the number or the claim. `python3 -I work/tools/extra_checks.py work/ru/it/{foundation,perfectionnement,mastery}/*.txt | grep "is not in"` prints the quotations whose words are not where the note says.
2. Terms. One name for one thing in the three courses and books, the one Fondamenti uses: cases, aspect (perfettivo, imperfettivo), short adjectives, participles and gerunds, verbs of motion, particles, impersonal sentences. List the variants with their counts, then unify.
3. The same point explained again from the start in a later course: keep what is new there and point to the lesson that explains it. The same word or idiom explained in two ways that disagree: find which is right and correct the other.
4. Names and conventions. One Italian spelling for each Russian name and place (scientific transliteration as in Fondamenti: Gennadij, Klavdija, Tjutčev); floors the Italian way («пя́тый эта́ж» is "quarto piano"); «крыльцо́» is not "portico"; the lei and the tu of the translations follow «вы» and «ты».
5. Books. The introduction of each book names the courses as the app does and says that all three are ready; no book says something that the lessons deny; the rows on the same point agree from one book to the next.

6. Reuse. extra_checks.py also prints the dialogue lines that two lessons share: list those that are not set phrases, and any ending or joke told twice, under "Left open".

Correct only what is wrong or really disagrees, with the smallest change. Never touch a Russian line of a dialogue, an exercise or a task model, never a lesson's number, title or `refs:`. After the changes run on each file you changed `target/release/marea --check FILE` ("ok, 1 lessons") and `python3 -I work/tools/stress_ru.py FILE` (prints nothing), and extra_checks again.

Write the list of changes to work/ru/it/cohesion-audit.md (course, lesson, place, old → new, why) with a section "Left open" for what needs a decision. No git, no cargo, no PDF or reference course book, no credential files.

At the end report in under 20 lines: how many changes of each kind, the worst disagreements, what is left open.
