# German for Italian speakers, Foundation: what every week must follow

Read first, in this order:
1. work/BRIEF.md: the sections "The learner", "How a Foundation lesson is built", "The revision lesson" and "Checks". Where it speaks of English, read German; where it names figure_en.py and content/en/pronunciation.md, use the tool and key below.
2. METHOD.md section 1, content/FORMAT.md (with its section "German"), work/PATTERNS.md.
3. The plan: work/de/it/foundation.md: its opening sections, the grammar path table, and your lessons' blocks.
4. The pronunciation key: content/de/pronunciation.md, section "Per chi parla italiano". Learn it: sounds lines and notes quote sounds with exactly its signs.
5. Every lesson already written in work/de/it/foundation/ (all of them in the first weeks; later at least the two weeks before yours): reuse their words, point back to their notes, match their voice and format. 001.txt and 002.txt are the models.

Files: work/de/it/foundation/NNN.txt, one lesson each, a new file you create, starting:

    course: de
    stage: foundation
    bases: it

    == N A1
    numeral: Dritte Lektion
    title: ...
    title.it: ...

Levels: A1 1–25, A2 26–50, B1 51–75, B2 76–100.

## The lesson

- `numeral:` the German ordinal + Lektion: Erste, Zweite, Dritte, Vierte, Fünfte, Sechste, Siebte, Achte, Neunte, Zehnte, Elfte, Zwölfte, Dreizehnte, Vierzehnte, Fünfzehnte, Sechzehnte, Siebzehnte, Achtzehnte, Neunzehnte, Zwanzigste, Einundzwanzigste, Zweiundzwanzigste ... Dreißigste, Einunddreißigste ... Vierzigste, Fünfzigste, Sechzigste, Siebzigste, Achtzigste, Neunzigste ... Neunundneunzigste, Hundertste Lektion, always in one word. The tool adds `numeral.pron.it:`.
- `title:` the plan's German title; `title.it:` its Italian. Revision lessons: title "Wiederholung", title.it "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per dialogue line (f or m), from the plan's Voices field: speakers alternate, one per line. Even number of lines: the second speaker ends; odd: the one who opened. Write the voices line first, then the dialogue. A text with one voice repeats one letter. German shows the speaker's gender in nouns for people (ich bin Lehrerin, ich bin Deutscher) and in names: each letter must match them.
- `dialogue:` one item per line, of the plan's size, each with `it:`, a natural Italian translation; where German builds the sentence differently, add the word-for-word sense in brackets, only where it teaches something: «Freut mich!» is "Piacere (mi rallegra)!".
- Address: «Sie» to strangers, in shops and offices, to a boss; «du» among friends, family, children, colleagues of the same age. Italian: lei for «Sie», tu for «du», voi for «ihr», and voi (siete) for «Sie» said to several people; one form per speaker through the lesson.
- `pron.it:` never write it by hand. Run `python3 -I work/tools/figure_de.py work/de/it/foundation/NNN.txt --write` after the dialogue is final: it adds the numeral line and, in lessons 1–28, the whole sentence; from lesson 29 only the new words. If you change a dialogue line afterwards, delete its old pron.it line and run it again.
- When the tool says that a word "is not in the dictionary" or "has 2 sounds" and gives no figure: first look for a mistake in the word; then take another word; only if the plan needs that very word (a name, die Band, das Band), write that one line's figure by hand with the signs of the key, and name the word in your report.
- `sounds.it:` one to three points on a sound of this lesson compared with Italian, the plan's Sounds field, quoting words and figures from the lesson's own pron lines, copied exactly. In nearly every lesson of weeks 1–4, then when a sound is new or tricky.
- `notes.it:` four to eight notes on words of the dialogue, in the order of the lines, as BRIEF.md says. Each starts with the German word or phrase in «» and a colon: «Das macht vier Euro»: ... Explain with the plan's grammar step and nothing beyond it, simply and truly, compared with Italian. Point back ("l'abbiamo visto nella lezione 3") and ahead ("lo vedremo più avanti").
- `ex1:` five items, `ex2:` five sentences (four in lessons 1–2) with [blanks], `culture.it:` and `aside.it:` as BRIEF.md and the plan say.
- Revision lessons: BRIEF.md "The revision lesson", in Italian, with the plan's sections and full tables. The dialogue is a NEW little scene between two people about one situation, never a montage of the week's lines: no names or people from earlier lessons, the twist makes sense on its own, only words already met, `refs:` on every line. Lessons 7, 14, 21 and 28 get pron.it on their dialogue too (the tool does it).

## Conventions

- German stands in «», Italian in "...": in notes, sounds, culture and asides every German word, phrase, ending or letter is inside «» («-en», «ß»), Italian glosses and literal senses are in "..." or plain. Table rows in a revision lesson are the only exception. Figures take no «»: *bi*të. In `it:` lines there is no «» at all. German speech inside a German line takes „ and “.
- A new noun always comes with its article and its plural, in the form that check_de.py reads: «die Tür, -en», «der Lehrer, -» (no change), «das Haus, ¨-er» (the dots: the vowel takes the Umlaut), «die Mutter, ¨-», «das Museum, die Museen» (irregular: the whole plural), «die Milch» (no plural: say "senza plurale"). In a table: `| die Tür | die Türen |`.
- A verb: before lesson 36 the infinitive, with the present when the vowel changes: «fahren», «er fährt». From 36: «fahren, fährt, ist gefahren». From 64: «fahren, fährt, fuhr, ist gefahren». A reflexive verb: «sich freuen, freute sich, hat sich gefreut».
- A separable verb is given as the dictionary has it, in one word, with no bar or hyphen: our notes on the book show no sign for it. What shows the prefix is the stress, in bold in the figure (*an*komën), and an example with the prefix at the end: «ankommen»: «Der Zug kommt um acht an». The rule of thumb to repeat: to find the verb in the dictionary, put the prefix back in front.
- A wrong form is shown only right after "non" or "mai": non «das Tür», mai «heute ich gehe». Anywhere else check_de.py takes it for a mistake, and so does the learner.
- Never state a gender, a plural, an auxiliary or a verb form from memory: `python3 -I work/tools/check_de.py --say Tür gehen` gives them.
- Italian prose stays Italian: quote a German word as an example, never use it as an Italian word. No English words where Italian has one. Grammar terms: nominativo, accusativo, dativo, genitivo; verbo separabile; participio; Perfekt and Präteritum keep their German names, in «», explained the first time (the passato prossimo of every day; the past of stories); Konjunktiv II the same way.
- Free text is never hard-wrapped: each note, each sounds point, the culture paragraph and the aside are one line each, as in 001.txt.
- Apostrophes are straight ('), German contractions too (geht's), names in the genitive have none (Peters Schal).

## German to keep exact

Read every German line twice for the first two points: no tool sees them.

1. **The case a verb wants.** Dative alone: helfen, danken, gefallen, gehören, fehlen, passen, schmecken, gratulieren, antworten, glauben (a person), folgen, zuhören, wehtun (ich helfe der Frau). Accusative where Italian has "a": fragen, anrufen (ich frage ihn, ich rufe sie an). Person in the dative and thing in the accusative: geben, schenken, zeigen, bringen, sagen, erklären, leihen. Verbs with a preposition want its case: warten auf + accusative, denken an + accusative, träumen von + dative.
2. **The place of the verb.** Second in a statement, whatever comes first, with the subject right after it: Heute gehe ich nach Hause. First in a yes/no question and in an order. Last after dass, weil, wenn, ob, als, damit, obwohl, bevor, nachdem, a relative pronoun, a question word in an indirect question: weil ich keine Zeit habe. After und, aber, oder, denn, sondern nothing changes. A subordinate clause in first place: the main verb follows the comma at once. Infinitive, participle and separable prefix close the clause; in a subordinate clause the conjugated verb comes after them (weil er gekommen ist; dass er kommen kann).
3. Prepositions: mit, von, zu, bei, aus, nach, seit, außer + dative; für, um, durch, ohne, gegen + accusative; in, an, auf, unter, über, vor, hinter, neben, zwischen + dative for where, accusative for where to. im, am, vom, zum, zur, beim, ins, ans are the normal forms.
4. The adjective before a noun always has its ending; after sein, werden, bleiben never. After der: -e or -en; after ein, kein, mein also -er, -es; with no article the ending of the article itself.
5. The weak nouns: der Herr, der Junge, der Kollege, der Kunde, der Nachbar, der Student, der Mensch take -n or -en in every case but the nominative singular (den Kollegen, mit Herrn Braun).
6. haben or sein: sein for going somewhere and for a change of state (gehen, kommen, fahren, fliegen, fallen, laufen, aufstehen, einschlafen, werden, bleiben, sein, passieren); haben for the rest, reflexive verbs included. The participle never agrees.
7. Commas: before dass, weil, wenn, ob, relative clauses, um ... zu, and between two main clauses with aber, denn, sondern. None before und or oder with a single clause.
8. ß after a long vowel or a diphthong (Straße, weiß), ss after a short one (dass, muss). Every noun, and an adjective used as a noun, with a capital (etwas Neues, der Deutsche); languages too after auf (auf Deutsch); «Sie», «Ihnen», «Ihr» for lei with a capital, «sie», «ihnen», «ihr» without.
9. A year stands alone or after im Jahr: 1918, im Jahr 1918, never "in 1918".

## What an Italian gets wrong (name it when it comes)

- The gender: der Tisch, die Sonne, der Mond, das Mädchen are not il or la of their Italian names.
- The subject after the first word: "oggi io vado" becomes heute gehe ich. The verb last after "perché", "che", "se".
- One "perché" (warum, weil), one "se" (wenn, ob), one "quando" (als, wenn, wann), one "conoscere / sapere" that split otherwise (kennen, wissen, können), one "dovere" (müssen, sollen), one "potere" (können, dürfen), one "mettere" (legen, stellen, setzen, hängen), one "ma" (aber, sondern), one "suo" (sein, ihr, Ihr), "in, a, da" by the case.
- Cases where Italian has prepositions or nothing; mir and mich for one "mi"; aiutare, ringraziare, seguire with the dative.
- «Sie» = lei with a verb in -en; «sie» = lei and loro.
- No article before a job or a possessive; no "di" after a measure (eine Tasse Kaffee, ein Kilo Tomaten).
- halb zwei = l'una e mezza; einundzwanzig from right to left; "da due anni" = seit zwei Jahren with the present.
- The two negations nicht and kein; no double negation (ich sehe nichts).
- piacere, mancare, far male are built like Italian (gefallen, fehlen, wehtun + dative): say so, it is good news.
- False friends, each in a note where the plan has it: alt (vecchio), also (dunque), kalt (freddo), Regal (scaffale), Termin (appuntamento), Gymnasium (liceo), Kantine (mensa), Notiz (appunto), Firma (ditta), Rente (pensione), Dose (lattina), Tasse (tazza), bekommen (ricevere), nett (gentile), toll (fantastico), Kasse, Formular, Rezept (ricetta, also the doctor's).

## Rules

- Natural German as people in Germany say it today, nothing bookish unless the plan asks for a written register. In the Austrian and Swiss lessons the standard German of the plan, and the local words named as such. The little words (denn, doch, mal, ja) only once met.
- Everyday modern life, gently humorous: no politics, war, religion as a topic, or jokes about nations. Everything original. Never open the reference course books (they are kept outside the repository) or any PDF. work/de/old-drafts/ and work/de/syllabus.md are early drafts: never copy from them. Only well-established facts; a fact the plan marks "to check with a source" is written only as far as you are sure, and named in the report; never invent legends, sayings or anecdotes about real people or places.
- Italian: natural, tu to the learner ("ricorda", "nota"), never lei or voi to the learner.
- Each lesson uses only words and forms met before plus the plan's new step. `python3 -I work/tools/progression.py . de/it foundation 1 N` lists the new words and the exercise words not met yet; it counts every inflected form as a new word, so an exercise word it lists may be another form of a word met: fine only if the form itself was explained; otherwise change the sentence. A form the plan brings later may stand in a dialogue only where the block says "seen".
- Every plan element (grammar example, key word, last line) stands in a dialogue line, not only in a note.
- Any count a note states is true; every "(lezione N)" points to the lesson where that very form first stands in a dialogue line: `python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'` finds it (it also matches inside longer words: use \b, and read the line it prints).
- ex2 Italian is a plain translation, never a riddle or a hint; one answer per blank: «sie» can be lei or loro, «Sie» lei, «ihr» voi: the Italian must settle it. An exercise never contradicts the dialogue.
- Names belong to one lesson; no continuing story, no recurring cast.
- Length: the plan's line count and word aim, within the curve: `python3 -I work/tools/lengthen_check.py work/de/it/foundation work/de/it/foundation N N` must print ok (it counts the dialogue's words; revision lessons are not counted). Reach the aim with natural lines, never with padding; run it again after every rewrite.

## The scene (what went wrong most often in the course before this one)

- Name the speaker of every line before you write it. Each line answers the one before it and belongs to that person's role (the waiter does not ask what is on the menu). A question gets an answer in the next line.
- Read the scene aloud once for facts, not only for grammar: neighbouring lines do not contradict each other, times and sums agree, an object that is lost is not in someone's hand, nothing important happens between two lines without a word.
- The twist stays in the last line. Ask what it reveals, and let no earlier line say it; a clue is fine, a conclusion is not. The speaker of the twist never said the opposite before. A last line that repeats what was agreed is no twist.
- No joke, phrase or opening repeated in several lines; no filler; no line that praises the learner's German.
- A time joke or a sum needs its mechanism said once, in numbers that agree (lesson 52: shown 9:30, both have put the clock forward, so it is 8:30).
- Do not replace the plan's twist with your own: if it does not work with the words met, say so in the report.
- A revision dialogue has a set-up, a twist that comes from a fact of its first lines, and only met words: it is never a string of the week's sentences or a story two people tell in turn.

## Notes, sounds and tables

- A note's claim is true for the very forms quoted; when unsure, cut the claim. No "always" where there are exceptions.
- A note explains only words that stand in the dialogue; what the plan says is "explained" in this lesson is stated fully, not put off to the revision lesson; what is "seen" gets one sentence.
- A sounds point quotes only words that have a figure in this lesson's pron lines, letter by letter.
- Revision tables: every example is a line or a word of the lesson cited, in that very form; a form no dialogue holds goes in a "Completamento" line. After changing a dialogue, check the tables that quote it. Headings and example words name the right class (a pronoun is no example of a noun ending).

## Commands you may run

Besides reading files and grep, only these:

- `target/release/marea --check work/de/it/foundation/NNN.txt`
- `python3 -I work/tools/figure_de.py work/de/it/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_de.py --say "ein deutscher Satz"` (prints the figure, to quote in sounds)
- `python3 -I work/tools/check_de.py work/de/it/foundation/NNN.txt` (prints what is certainly wrong: genders, plurals, cases after a preposition, adjective endings, capitals, spelling, haben for sein; it must print nothing)
- `python3 -I work/tools/check_de.py --unknown work/de/it/foundation/NNN.txt` (what is doubtful: read each line, correct or keep)
- `python3 -I work/tools/check_de.py --say Tür gehen` (a noun's article and plural, a verb's forms)
- `python3 -I work/tools/progression.py . de/it foundation 1 N`
- `python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'`
- `python3 -I work/tools/lengthen_check.py work/de/it/foundation work/de/it/foundation N N`

No git, no cargo, nothing outside your own lesson files.

## Review checklist, for each lesson before you finish

1. The plan's block: scene, last line, grammar step, words, sounds, culture, aside; lines and words within the plan's size (lengthen_check ok).
2. **Every German line, one by one, in dialogue, ex1, ex2 and notes: which case does this verb want? where is the verb?** (points 1 and 2 of "German to keep exact").
3. Voices: each letter matches the speaker; the last line falls to the plan's speaker; du / Sie and tu / lei consistent.
4. Italian natural, no English; German in «» everywhere in free text, none in `it:` lines.
5. Notes in dialogue order, each starting from its «phrase»; every claim true and within the plan's path; new nouns with article and plural; every "(lezione N)" right.
6. Sounds quote the figures exactly as the pron lines give them.
7. ex1 five items, ex2 five (four in lessons 1–2), one answer per blank, no unmet word (progression.py).
8. figure_de.py --write run last on the final text, check_de.py prints nothing, then `marea --check` prints only "ok, 1 lessons".

Report briefly: per lesson the lines and words, the checker output, any word the figure tool refused and what you did, any fact you were not sure of, anything in the plan you changed or think is wrong.

## Rules added after week 1

1. Tick off the plan's block element by element before finishing: every listed word, noun and turn of the scene stands in a dialogue line (lesson 5 had lost the handbag, lesson 6 «immer»).
2. After writing the last line, reread the four lines before it: none may ask or say what the twist answers, and each must answer the one before.
3. One letter of `voices:` per speaker: two people in a scene get alternating letters, never the same letter for the whole text unless both are the same gender in the plan.
4. A note compares with Italian only after checking the Italian side: «die Lampe» and "la lampada" have the same gender, so it is no example of a difference.
5. Revision: no dialogue line copied from an earlier lesson; a table quotes only forms that stand in a dialogue (other forms go in "Completamento").
6. Notes stand in the order of the dialogue lines they explain; no words about the course's own making in a lesson («Una riga per chiudere la settimana»).

## Rules added after week 2

1. The last line is the plan's word for word, with nothing added (lesson 12 had gained «wirklich»), and no line uses a construction the plan brings later («darauf»).
2. Strangers stay on «Sie» in every line, also when the grammar step lists a «du» form (lesson 9 opened with «hast du», then answered with «Sie»).
3. What the block says is "explained" is stated in full in a note: all the numbers, the whole of «sein», the plural endings; every new noun of the dialogue gets article and plural.
4. A revision table quotes a line exactly as it stands (no word dropped or moved) and has every column and section the plan lists.

## Rules added after week 3

1. After the plan's lines, every added line must still make sense as an answer in that place and in that scene (lesson 19 had «Es ist nur weit weg» about a hotel that looked too big; lesson 16 a goodbye said to the woman who was leaving too).
2. No line brings grammar the plan explains later, even a small one: «auf dem See» (dative), a «wer» clause, «es» for a thing, «ja» as a little word.
3. Every listed word stands in a dialogue line (lesson 17 had lost «der Bruder»), and what the grammar step says it "also settles" gets its sentence in a note (lesson 16: «Guten Tag» is an accusative).
4. `sounds.it` quotes only figures that stand in this lesson's pron lines, and compares only with an Italian sound that is really the same («lungo» has a g, «singen» has none).
5. A rule about stress or sound in sounds.it is true for every word it covers: try two or three with figure_de.py --say first (lesson 17 said that all numbers from 13 up are stressed on the ten; 13–19 are stressed on the first part).
6. An Italian line is what an Italian would say ("Continuiamo a remare!", not "Remiamo avanti!"; "di sera", not "la sera", for «am Abend»).

## Rules added after week 4

1. Before keeping an added or changed line, ask what its speaker knows and wants: no "I don't know him" about a person the last line names, no weekend day asked as free right after the weekend's plans (lessons 23, 25), no line that answers nothing (lesson 28 «Nein, das ist meine Tasche»).
2. Keep the plan's opening and its exchanges; change a line only when the grammar path forbids it (lesson 22 had a clerk ordering «Zwei Karten, bitte?» instead of asking «Für wen»).
3. An ex2 blank of a pronoun needs the noun in the line: "Ce l'ho già" allows «ihn», «sie», «es» (lesson 24: «Der Hammer? Ich habe ihn schon.»).
4. A note's side remarks are checked like the rest: no "all months are stressed on the second syllable", no «keine Kinder» as an example of a feminine singular.


## Rules added after week 5

1. After the plan's twist-bearing turn, do not fill the line count with new characters or objects (a second doctor, a cat at a pool, a suitcase): every line's person and thing must already be there, and each speaker keeps what they know (lesson 34's trumpet player asked when the neighbour would move).
2. Give a line to the right speaker: after inserting or removing one, count the turns again (lesson 33 had the friend who refused to run proposing to run).
3. An exercise's Italian must force the German blank: "Canto molto bene" does not ask for «kann»; "non possiamo" may be «können» or «dürfen».
4. «sitzen» is essere seduto, not sedersi; two blanks in ex2 never test the same word in the same sentence pattern.

## Rules added after week 6

1. Copy the plan's sentences as they stand: rewriting them lost the grammar example or its words (lesson 38 had dropped both «Wenn Sie …» lines, «fragen nach» and «gesehen»). A listed word gets a new line or a clause that the scene can explain, never a tail on a plan line («für die Reise» for a drill).
2. Every added line stays true next to the lines around it: no «jeden Abend» about a film found yesterday, and no line naming what the last line reveals (lesson 40 said the paint was new).
3. A note's rule is limited to what it covers: "the accusative first" holds for two pronouns only, «jemand» can take endings, «ng» in «Ausgang» is one sound.
4. In a revision lesson German outside the table rows stands in «», and a table of regular participles takes no irregular one («mitgebracht»).
5. The Italian lines agree with the Italian noun, not the German one: «die Bohrmaschine» is "il trapano", so «Eva hat sie mir gegeben» is "me l'ha dato Eva", never "data" (lesson 37 mixed the two).
6. In sounds.it a stressed syllable has its two signs, *maχt*: one alone breaks the bold. In a revision table German stands in «», never in "...".

## Rules added after week 7

1. A line added to reach the count must follow from the one before: no "what did he do then?" after "he was strict", no food offered in the middle of it, no "trotzdem" with nothing it goes against.
2. From lesson 36 a verb in a note has infinitive, present and Perfekt («fallen, fällt, ist gefallen»); the simple past («fiel», «hängte») waits for lesson 64.
3. A note gives a reason only if it is the real one: «ihn» is accusative because it is the object, not because of «legen»; «Dann geben Sie mir» is a request, not a plain statement.
4. A grammar step the block lists as explained is given whole (all the reflexive pronouns, both verbs of each pair «stehen / stellen», every case row of a revision table, genitive too).
5. Two people in a scene alternate f and m when the plan does not say they are alike; an ex2 Italian must rule out the near verb or participle («steht» or «liegt»).

## Rules added after week 8

1. A text the plan tells in the Perfekt stays in the Perfekt in every past sentence, not only in the plan's two quoted ones (lesson 51 slipped into the present).
2. Before a time or clock twist, write down who knows what and which clock each line reads: no line may contradict it («Die stimmt bestimmt nicht» from the person who believes the clock).
3. Two speakers never share one letter of `voices:` for a whole text (lesson 52 had seventeen «f»).
4. No line added only to seat a listed word: «Das Zelt ist nicht zum Lachen» is not German, and nobody tells a person who is not laughing to stop.
5. A revision table of endings gives every gender and the plural for all four cases, and the possessive table every person.
6. The ending of a word is always "la finale" («-en»), never "la desinenza": one Italian term for each thing in the whole course.
7. «denn» in a question stands before a noun subject: «Wo ist denn dein Heft?», not «Wo ist dein Heft denn?» (after a pronoun: «Was macht ihr denn?»).
8. A note quotes the line as it now stands: after changing a dialogue line, change its quotation in the notes too (lessons 51, 54).

## Rules added after week 9

1. A tense the plan brings later stays out: before lesson 64 no «kosteten», write «haben ... gekostet» as the plan does.
2. A revision keeps the plan's scene, words and last line (lesson 63 had swapped the pumpkin and the donkey for an apple and a dog); its new words are listed in the intro of the notes.
3. A line added around the plan's twist must not break its logic: no boast between «niemand etwas gesehen» and «so dunkel» (lesson 58), no «Die Preise kann ich mir nicht vorstellen» after someone has read them (lesson 62).
4. A revision table has every item the plan's section names («gut, viel, gern, hoch, nah», all five participle families).
5. The plan's labels never reach the lesson: «F:» in the plan means a false friend, in the note write the warning in words. The two dots are «l'Umlaut», never «la dieresi».
6. A question's courtesy goes where an Italian puts it ("quante persone vivono in casa sua?", not "quante persone vivono, per favore, nella sua casa?").

## Rules added after week 10

1. An added line brings no new fact that can be false or that the plan leaves open: no «nur zwei Firmen» in a real town, no invented tables or head counts in a true story (lesson 64); a story introduces its people by name before using the name.
2. Follow who buys, says and does what: an Austrian says «Paradeiser» also when speaking of another customer (lesson 67), and «dort» must point to the right room (lesson 68).
3. An Italian line translates a German word the scene is about by the word itself: when the point is «Paradeiser» against «Tomaten», "pomodori" for both loses it (lesson 67).
4. A table's claim about what "no scene contains" is checked with grep over all dialogues («gekommen», «gesehen», «gestanden» were there), and a photo album is not «das Buch» (lesson 70).
5. The Italian shows the grammar the lesson teaches when Italian has it: «damit du anrufen kannst» is "perché potessi chiamare tu", not "così puoi chiamare tu". An Italian word in a note stands in "...", never in «» ("di", not «di»).
6. A lesson number after a word is checked with grep for that meaning: «weiß» (bianco) is lesson 18, «weiß» (so) lesson 31.
7. A table holds only what its title says: «das Telefon» and «das Gesicht» do not belong among the adjectives used as nouns.

## Rules added after week 11

1. The plan's grammar sentence and plan words stay as written («Als ich eingeschlafen bin, war es noch hell», «die Bahn»), and every element of the grammar step has its line («wo», «warten auf»).
2. Read each question with its answer and each «sie», «es», «die» with the last noun before it: «Ist die Tür zu?» - «Ja. Aber ich weiß nicht, ob ich sie zugemacht habe» is nonsense (lesson 76), and a revision scene where nobody answers anybody is rewritten whole (lesson 77).
3. A dialogue between two people alternates f and m even when the plan says the same letter opens and ends (lesson 76 had seventeen «f»).
4. A table example is copied from the dialogue with every word («dieses alte Zelt», «in Hamburg»), and every section item the plan names is there («was», «wer», «wo»).
5. Check what a note says about word order against its own example: the preposition stands before the relative pronoun, never after.
6. The Italian line agrees with what it stands for and says it as an Italian would: «die Sonnenbrille» is "gli occhiali", so "ce li hai sul naso"; «schon die ganze Zeit» is not "da tutto il tempo"; no "in fondo" or "leggera" added to fill (lessons 73, 75, 76).
7. A «Completamento» is only for a form no scene contains: grep first («Stell dir vor» gives the dative «dir» in lesson 62).

## Rules added after week 12

1. The plan's facts and grammar words are not changed or dropped: Brentano invented the Loreley (he did not write down an old story), and «trotzdem», «außerdem», «sich freuen über», «selbst», «war» + participle each need a dialogue line.
2. No line that only makes the count or seats a form: no weekend and coffee in a doctor's answer, no «Mit wem denn?» right after «mit ihnen», no order that the next line does not answer (lesson 79).
3. «denn» in «Wie viel denn?» is the particle, not the conjunction "perché": a table of conjunctions quotes a real one, and every table quotation is copied with its capitals and every word, under the right lesson number.
4. Every new noun of the dialogue gets article and plural, and every new verb its forms (lessons 78–83 lacked most of them).
5. After the formal greeting and its comma the letter goes on with a small letter («vielen Dank»).
6. Never more than eight notes, in an ordinary lesson: lessons 79 and 80 had eleven and twelve. Join two points on the same line or the next one in one note.
7. A revision's scene is read as a story: what the traveller says must lead to the last line (chocolate put in the boot, the officer opens the boot, it has melted: lesson 84).
8. In an Italian line «dopo aver» needs the same subject as the main clause: «Nachdem ich ... gebacken hatte, hat Opa ...» is "dopo che avevo fatto ..., il nonno ..." (lesson 83).

## Rules added after week 13

1. The plan's scene is kept word for word in a revision too: lesson 91 had swapped «gestrichen», «eingeladen», «geliefert», «Band», «Mitte», «Hälfte» and «nächstes Jahr» for other words; its new words go in the intro of the notes.
2. In the passive the thing is the subject: «nichts» in «Es ist nichts gestohlen worden» and «etwas» in «Es wird etwas repariert» are never a "complemento oggetto"; a separable verb splits in the present and the Präteritum, not only in one of them.
3. An added line gives away nothing the plan reveals later, and its times and places agree with the scene (lesson 88 told of the clean bathroom early; lesson 90 said "im Rathaus vielleicht?" inside the town hall).
4. A comparison with an Italian sound or stress is said aloud first: «Theater» and "teatro" are stressed on the same syllable.
5. In a table the number in brackets is always the lesson, never the line of the scene: a quotation of the revision itself has the revision's own number (lesson 91 had 1–16).
6. In a passive lesson the Italian line is passive too ("viene messa in ordine", "vengo salvato", "si ripara sempre qualcosa"), not "la mette in ordine qualcuno" or "mi salvano".
7. A note quotes the line that is there after the last change: «Damals war er ...», not an earlier «In diesem Moment war er ...» (lesson 87). The Perfekt passive is «ist» + participle + «worden», in that order.

## Rules added after week 14

1. Lines added to reach the count go in the middle of the scene, never between the plan's last exchanges and the twist, and none undoes the set-up (lesson 92 cancelled the schnitzel, lesson 97 said «Damit ich wach bleibe» and offered the tea three times before «Tee?»).
2. After «als ob» the verb is Konjunktiv II in every line, exercises too: «als ob du krank wärst», never «bist».
3. The Italian of a Konjunktiv I line is a real Italian sentence ("il sindaco sarebbe soddisfatto"), never «c'è scritto che ... sia» or a bare congiuntivo.
4. What the plan's Grammar field explains is all in the notes: the form in both halves of the unreal condition (93), «sie hätten» and «dass» + indicative for reported speech (96).
5. The Italian of the dialogue lines in Konjunktiv I uses the conditional of the press ("le strade sarebbero pulite"), like the exercises: one lesson, one way (lesson 96).
6. A list of false friends says what the word is NOT ("die Kasse: la cassa, non la casa"), and takes every one the notes named («putzen», «die Notiz» were missing in lesson 98).
7. A saying is translated with an Italian saying ("con i se e con i ma la storia non si fa"); the literal words go in the note (lesson 94).

## Rules added after week 15

1. A text of the course speaking to the learner still ticks off the plan's scene item by item: lesson 99 had lost the radio, the series, the podcast and the article of new nouns.
2. The plan's words all stand in a dialogue line (lesson 100 had lost «das Ende»), and no line says the last line's word before it («Adieu»).
3. Say every sentence for sense, not only grammar: nobody can «die Nachrichten langsam hören»; the speed belongs to whoever reads them.
4. No line with two possible subjects: «Seine ersten Lektionen bringen diese hier alle wieder mit» says nothing a German would say.
