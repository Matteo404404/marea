# Portuguese for Italian speakers, Foundation: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "How a Foundation lesson is
   built", "The revision lesson" and "Checks". Where it speaks of English,
   read Portuguese; where it names figure_en.py and content/en/pronunciation.md,
   use the tools and key below.
2. METHOD.md section 1, content/FORMAT.md, work/PATTERNS.md.
3. The plan: work/pt/it/foundation.md (your lessons' blocks).
4. The pronunciation key: content/pt/pronunciation.md. Learn it: sounds
   lines and notes quote sounds with exactly its signs (ë, ', ⁿ, sh, j, gli,
   gn, *stress*).
5. Every lesson already written in work/pt/it/foundation/ (all of them in
   the first weeks; later at least the two weeks before yours): reuse their
   words, point back to their notes, match their voice and format.

Files: work/pt/it/foundation/NNN.txt, one lesson each, starting:

    course: pt
    stage: foundation
    bases: it

    == N A1
    numeral: Primeira lição
    title: ...
    title.it: ...

## The lesson

- `numeral:` the Portuguese ordinal + lição: Primeira lição, Segunda lição,
  Terceira lição, Quarta lição, Quinta lição, Sexta lição, Sétima lição,
  Oitava lição, Nona lição, Décima lição, Décima primeira lição ...
  Vigésima lição, Vigésima primeira lição ... Trigésima lição ...
  Quadragésima, Quinquagésima, Sexagésima, Septuagésima, Octogésima,
  Nonagésima ... Centésima lição. The tool adds `numeral.pron.it:`.
- `title:` a short Portuguese title of the scene (the plan's); `title.it:`
  its Italian. Revision lessons: title "Revisão", title.it "Ripasso".
- `dialogue:` one item per line of the plan's size, each with `it:`, a
  natural Italian translation; where Portuguese builds the sentence
  differently, add the word-for-word sense in brackets, only where it
  teaches something: «Sto leggendo (sto a leggere).»
- Address: o senhor / a senhora (with the verb in the 3rd person) to
  strangers, older people, in shops and offices; tu among young people,
  friends, family, colleagues of the same level. você only where the plan
  puts it (it is touchy in Portugal). In Italian use lei / tu to match,
  one form per speaker through the lesson.
- `pron.it:` never write it by hand. Run
  `python3 -I work/tools/figure_pt.py work/pt/it/foundation/NNN.txt --write`
  after the dialogue is final: it adds the numeral line and, in lessons
  1–28, the whole sentence; from lesson 29 only the new words. Then read
  each pron line once: if a word's stress or sound is clearly wrong, correct
  that line by hand with the key's signs and list the word in your report.
  Do not "correct" a figure only because it looks unusual: the tool follows
  the key (unstressed o is u, unstressed e is ë or drops, final s is sh).
- `sounds.it:` one to three points on a sound of this lesson compared with
  Italian, quoting figured sounds with the key's signs (nauⁿ, purtu*gésh*,
  'sh*tar*), in nearly every lesson of weeks 1–4, then when a sound is new
  or tricky.
- `notes.it:` four to eight notes on words of the dialogue, in order, as
  BRIEF.md says. Explain contractions (do, na, pelo, num), ser/estar,
  pronoun placement, estar a + infinitive and the like simply and truly,
  compared with Italian. Point back ("l'abbiamo visto nella lezione 3")
  and ahead ("lo vedremo nella lezione di ripasso").
- `ex1:` five items, `ex2:` five sentences (four in lessons 1–2) with
  [blanks], `culture.it:` and `aside.it:` as BRIEF.md and the plan say.
- Revision lessons: BRIEF.md "The revision lesson", in Italian, with the
  plan's sections and full tables (verb tables, contractions, pronouns,
  numbers...). The dialogue is a NEW little scene between two people about
  one situation, never a montage of the week's lines: no names or people
  from earlier lessons, one speaker per line, speakers alternate, the twist
  makes sense on its own and is the last line. Lessons 7, 14, 21 and 28 get
  pron.it on their dialogue too (the tool does it).

## Rules

- European Portuguese as people say it in Lisbon today, spelling of the
  1990 agreement as used in Portugal (ação, ótimo, but facto, contacto).
  Ongoing action is estar a + infinitive (estou a ler), never the
  Brazilian gerund. European words: pequeno-almoço, autocarro, comboio,
  telemóvel, casa de banho, sumo, frigorífico, rapariga (fine in Portugal),
  miúdo, fixe. Nothing a Lisbon speaker would find Brazilian unless a note
  names Brazil.
- Pronouns: after the verb with a hyphen in plain affirmative sentences
  (chamo-me, dá-me, vejo-o); before the verb after não, nunca, já, também,
  que, quem, onde, porque, todos, and in questions with a question word
  (não me chamo, já o vi, onde te sentas?). Future and conditional split
  the pronoun (dar-te-ei) only where the plan asks; speech mostly avoids it.
- Everything original. Never open the reference course books (they are kept
  outside the repository). Only well-established facts about Portugal.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi
  to the learner, no English words in Italian text where Italian has one.
- Italian prose stays Italian: quote a Portuguese word as an example, never
  use it as an Italian word ("ha preso l'autobus", not "ha preso
  l'autocarro").
- Each lesson uses only words and forms met before plus the plan's new step.
  Check with `python3 -I work/tools/progression.py . pt/it foundation 1 N`
  and grep its output for "not met" (it never prints "unmet").
- Any count a note states is true; every "(lezione N)" points to the lesson
  where the word first appears in a dialogue line; ex2 Italian is a plain
  translation, never a riddle or a hint about the answer; no line
  contradicts another; one answer per blank (if tu and o senhor both fit,
  the Italian must settle it, or the blank must avoid it).
- Names belong to one lesson; no continuing story, no recurring cast; never
  the same name for two people in one week.
- The punchline is the last line. Nothing comes after it, and no earlier
  line gives it away.
- Grammar truths to keep exact: ser for what something is, estar for
  where/how it is now (and ficar for where a place is: onde fica a
  estação?); de/em + article contract (do, da, no, na, dos, nas, num,
  numa, pelo, pela), but not before most city and country names (em
  Lisboa, de Portugal; but no Porto, no Brasil); the personal infinitive
  (para fazermos) only from the plan's lesson; the future subjunctive
  (quando puderes, se quiseres) as the plan sets it; pretérito perfeito
  simples for finished actions (comi, fui) where Italian often uses the
  passato prossimo; tenho comido means "I have been eating lately", not
  "ho mangiato".
- Italian traps to name when they come: esquisito (strano, not squisito),
  borracha (gomma, not ubriaca), apelido (cognome), propina (tassa
  universitaria in Portugal), salsa (prezzemolo), fechar (chiudere), puxar
  (tirare), ficar (restare, trovarsi, diventare), o/a (articles, not "or"),
  ter for possession and as the auxiliary.

- Revision dialogues: a scene that makes sense line by line when read
  aloud, with a clear twist at the end. Never a string of the week's
  sentences.
- Revision tables: every example true and from the lesson cited.
- Italian: "il Portogallo"; ex1 Italian is plain and natural; ex1
  Portuguese sentences natural.
- Facts in the plan are checked: if you change one, say so in the report
  with the reason; never replace a true fact with a guess, and never state
  a date, number or record you are not sure of: keep it general.
- Figured sounds quoted in notes follow the key exactly; copy a word's
  figure from its pron line.
- Free text is never hard-wrapped: each note, each sounds point, the
  culture paragraph and the aside are one line each.
- One speaker per dialogue line; tenses consistent inside a story told in
  the past. No English or stage directions inside dialogue lines.

## Checks before you finish

- Run figure_pt.py --write on each lesson (see above).
- `target/release/marea --check work/pt/it/foundation/NNN.txt` prints
  ok with no problem and no `gap:` line, for each file.
- `python3 -I work/tools/progression.py . pt/it foundation 1 N`: no "not
  met" exercise word, the new words within the plan's size.
- Reread each lesson: Portuguese natural, European and correct, the twist
  works, the notes true, one answer per blank, every reference right.
- Touch nothing but your own lesson files. No git, no cargo.

Report briefly: per lesson the lines and new words, the checker output, the
pron words you corrected by hand, anything you were unsure of.

## Rules added after week 1

- Revision scene: decide who the two people are and where, and keep it so
  for every line. A waiter who serves the coffee cannot then be a stranger
  who "lives in Porto" and does not know the street; two customers at a
  counter, or two people in the street, keep it simple.
- Every example in a rule must obey the rule. Week 1 gave Algarve as a
  word stressed on the last syllable (it is al*gar*vë): check each example
  against its pron line before using it.
- Grammar notes say what the sentence really does: in "Por um sumo não,
  por três laranjas" não is a correction (not X, Y), not a rule that não
  goes after the word it negates. When unsure how to explain a form, say
  less, never something false.
- Translations of one word stay the same in the dialogue, notes and
  exercises of a lesson (natural = fresca everywhere, not naturale in one
  place and fresca in another).
- No guesses about people's habits in culture notes ("molti portoghesi lo
  prendono ogni giorno"): say what is true of the thing itself.

## Rules added after week 2

- Do not hand-correct pron lines on a guess (week 2 changed porque to
  *pòr*chë, which is wrong: Lisbon says *pur*chë). If you think the tool is
  wrong, leave its line and name the word in your report.
- In a revision scene, no speaker contradicts what they said earlier (the
  week-2 draft had someone give the bus time, then say no bus runs on
  Sundays). Read the scene once as each speaker.
- Notes never invent a contrast that is not there ("non confonderlo con
  ver in senso di capire", "jogar, mai gettare", "tocar non vuol dire
  toccare": all false or empty). If a word means what it seems to mean, say
  so in a few words and move on.
- Tables: every row has the same shape; never squeeze several numbers or
  forms into one cell.

## Rules added after week 3

- The tool joins a weak word with the vowel after it (dói-me a cabeça →
  dòi-ma ca*bé*sa): that is right, leave it. Never "fix" a pron line by
  dropping a word.
- Possessives in a dialogue follow who is speaking: when B says "a tua
  mãe" to A, A answers about "a minha mãe". Check every meu/teu/seu and
  dele/dela against the speaker before you finish.
- Italian translations read as natural Italian ("Qual è il suo segreto?",
  with the literal sense in brackets if it teaches something), never
  "il segreto di lui" as the translation itself.

## Rules added after week 4

- From lesson 29 the pron lines give only new words: the tool does it. Do
  not hand-edit them; name doubtful words in the report (week 4's list
  was useful: melhores, aquela, estas are now fixed in the tool).
- Revision twist: it must follow from what the scene set up, with the
  same people. A seller who hears "your son knows nothing" and then
  drops the price is not a twist; a reply that turns the buyer's
  bargain against him is (lesson 28).
- ex1 items are five different sentences: never the same sentence twice
  with one word changed.
- Culture facts: describe a place only as far as you are sure (the Ribeira
  market is "in one part produce, in the other places to eat", not "a
  food hall upstairs").

## Rules added after week 5

- Revision scene: one place, and every object in it belongs there (week 5
  had a bus stop with a sofa, a table and a door). Pick the place first,
  then use only what is in it.
- Number notes 1, 2, 3 … with no gaps.
- A note explains the construction as it is: "a + infinitive after a
  noun says what it is doing (água a cair)", not "a + infinitive acts as
  a noun".

## Rules added after week 6

- A speaker never contradicts an earlier line of their own (week 6: "I went
  to the beach near home", then "I went to Nazaré too").
- Translations of a tense match what the note teaches: tens trabalhado
  muito? is "lavori molto, ultimamente?", never "hai lavorato molto?".
- Place names keep the article the lesson gave them (à Nazaré, no Porto)
  in every later line.

## Rules added after week 7

- Notes say only true things about Italian too: talvez + congiuntivo is
  "forse è" in Italian, never "forse sia".
- The revision scene's twist must make sense once you know it; if a line
  only fills time (week 7's "Então a roupa é tua?"), cut it.
- From lesson 50 the lessons are B1: longer lines, fewer notes on forms
  already met, more on expressions.

## Rules added after week 8

- Do not hand-correct the numeral's pron: quinquagésima is said with a w
  sound (cuiⁿcua*jè*zima), as the tool writes it. If the tool crashes on a
  word, report it and leave the line to the reviewer rather than rewriting
  the plan.
- Notes are about dialogue lines, in their order. Forms that only the
  exercises use go in one last note ("Negli esercizi trovi ...").
- A "(lezione N)" is checked with
  `python3 -I work/tools/first_seen.py work/pt/it/foundation 'PATTERN'`
  before it is written (week 8 cited em Lisboa as lesson 55, mesmo as 48).
- Never explain a word by a contrast with English, and never translate a
  bare "Posso." as "ci riesco": the Italian of a one-word answer is what an
  Italian says (Certo), with the literal sense in brackets.
- A rule stated with examples holds for each example: "infinitive + -ia"
  is not true of faria, diria, traria.
- Revision scene: each line answers the one before. Nobody volunteers news
  out of nowhere; build the twist from questions and answers.

## Rules added after week 9

- A witness answer must fit the question: "Did you see his face?" cannot
  be answered "Yes, he was always behind me". Read each question-and-answer
  pair alone before you finish.
- Never add a fact in a line only to explain the next line (week 9's officer
  "also the man in the hat was in the café reading a map"). Let the speaker
  who realises it say it.
- por + o = pelo, por + a = pela (not "per + o"); com + mim = comigo,
  com + ti = contigo.
- Revision scene: two strangers, one place, a question that opens the scene
  and a twist that turns it; no line repeats what the other speaker already
  knows. Revision tables quote only lines that exist in the final lessons.
- An exercise sentence makes sense as a sentence ("Resto a casa perché tu
  arrivi" does not).

## Rules added after week 10

- Never put an Italian word or a bracket inside a Portuguese line (week 10
  had "- Certo (podia). Mas ..." as dialogue).
- A note never explains a phrase the text does not contain (week 10's note
  on "Por volta das dez" when the line said "Às dez"). After any change to
  a line, reread its note.
- Saints, patrons, records, "the first", "the only": only when certain.
  Santo António is Lisbon's most popular saint; the patron is São Vicente.
- Short participles: ser/estar take the short form (está pago, foi
  aceite); with ter only pago, gasto, ganho are common. Do not state more.
- Text lessons (no speakers) keep to about 25 new words: cut names and
  details before adding them.
- An exercise blank is a word, never a number or a date.

## Rules added after week 11

- A speaker never says "I don't know yet" and then, two lines later,
  reveals they knew (week 11, the lost job).
- Read the scene as each speaker: whoever proposes a plan cannot then be
  called stubborn for it by the person who agreed.
- In a revision scene the twist is not given away by an earlier line, and
  nothing is impossible (no train to Madeira).
- Italian translations of the spoken imperfect-for-conditional keep the
  Italian conditional (comprava → comprerei, provava → assaggerei).
- "già" in a note is the Italian word: write já when you mean the
  Portuguese one.
- A Portuguese idea compared with an Italian one must match what Italians
  know (the couvert is not the Italian coperto).

## Rules added after week 12

- A text lesson tells events in the order they happened (week 12's 25 de
  Abril had the carnations in the guns before people gave them).
- Origins and firsts are told as what is said (diz-se que nasceu na
  Alfama) unless certain.
- Notes never explain words that are not in the text (a note on "que
  quer dizer" when the text says "e quer dizer").
- "a gente" for "nós" is spoken Portuguese of both countries but sounds
  Brazilian to learners: keep it out unless the plan asks.
- Notes never put an exercise ("Completa: ...") inside a revision table.

## Rules added after week 13

- Answers and their questions belong to two different speakers; never two
  lines in a row from one speaker (week 13 split one speaker's encouragement
  into two lines).
- Tenses mean what they say: the pluperfect (escrevera, tinha deixado) is
  for something done before another past moment, never for "he left" at
  his death.
- A "(lezione N)" in a note names the lesson the quoted line is in: check
  the line itself, not a word of it.
- Facts about statues, buildings, places: describe only what you are sure
  of (Pessoa's statue sits outside the café, not in it).
- In Portugal "a carta" alone is also the driving licence: never teach
  that a word has only the Italian-looking sense when it has another.

## Rules added after week 14

- An Italian speaker meets a Portuguese false friend only in a scene that
  can happen in order: nobody judges a dish before it is served.
- Never state that a Portuguese word means what the Italian word means
  unless it does (prego is not "you're welcome"; that is de nada).
- Revision scenes stay short (8–12 lines): no line repeats a question
  already asked.
