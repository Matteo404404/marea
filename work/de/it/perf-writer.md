# German for Italian speakers, Perfectionnement: what every week must follow

This brief is complete: every rule of the course stands here. Read, in this order:

1. This file, whole, with every section "Rules added after week N" at its end.
2. The plan, work/de/it/perfectionnement.md: its opening sections, the grammar path table, then your lessons' blocks, twice.
3. The model, work/de/it/perfectionnement/001.txt (a word lesson): match its layout, its length of notes and its voice. For the layout of a revision lesson only: work/ru/it/perfectionnement/007.txt (never its content).
4. The lessons already written in work/de/it/perfectionnement/, all of the week before yours at least.
5. Foundation is known to the learner: work/de/it/foundation/*.txt (100 lessons) and its plan work/de/it/foundation.md, whose grammar path table names the lesson that explains each point. You open them to point back, not to read them through.

Files: work/de/it/perfectionnement/NNN.txt, one lesson each, a new file you create, starting:

    course: de
    stage: perfectionnement
    bases: it

    == N B2
    numeral: Zweite Lektion
    title: ...
    title.it: ...

Levels: B2 1–45, C1 46–70.

## The lesson

- `numeral:` the German ordinal + Lektion, in one word: Erste, Zweite, Dritte, Vierte, Fünfte, Sechste, Siebte, Achte, Neunte, Zehnte, Elfte, Zwölfte, Dreizehnte ... Neunzehnte, Zwanzigste, Einundzwanzigste ... Dreißigste, Vierzigste, Fünfzigste, Sechzigste, Siebzigste Lektion.
- `title:` the plan's German title; `title.it:` its Italian, no German in it. Revision lessons: `kind: revision` on the line after `== N B2`, title "Wiederholung", title.it "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per item, f or m, from the plan's Voices field. A dialogue: the speakers alternate, one letter per line, always f and m in turn; an even number of lines ends with the second speaker, an odd one with the first. A text (story, portrait, report, letter, speech): one letter repeated for every line, also where it quotes other people. Write the voices line first and count it against the lines.
- `dialogue:` one item per line of a dialogue or numbered sentence (or two) of a text, the number the plan's header gives, two more or fewer at most (keep it even or odd in a dialogue). Each has `it:`, a free, natural Italian translation; where the German image or construction teaches something, its literal sense follows in brackets: "Si comincia (va via)".
- No `pron.it:`, no `numeral.pron.it:`, no `sounds.it:`, no `culture.it:`: this course has none, and figure_de.py is never run here.
- `notes.it:` six to eight notes, never more than eight, in the order of the lines (see "Notes and references").
- `ex1:` five sentences to translate, `ex2:` five with [blanks] (see "Exercises").
- `aside.it:` only where the plan's block has an "Aside" field (after lesson 1: lessons 35 and 49).
- Free text is never hard-wrapped: each note, each table row, each line of the revision's introduction and the aside is one line.

## How the files are written

- German stands in «», Italian in "...": in notes, tables' Italian columns and asides every German word, phrase, ending or letter is inside «» («-en», «ß»), Italian glosses and literal senses in "..." or plain. A revision table's German column is the only exception. In `it:` lines there is no «» at all: quoted speech there takes "...". German speech inside a German line takes „ and “, and after them a comma before the verb of saying, even after ? and !: „Geht das?“, fragt sie.
- A noun comes with its article and its plural, in the form that check_de.py reads: «die Tür, -en», «der Lehrer, -» (no change), «das Haus, ¨-er» (the dots: the vowel takes the Umlaut), «die Mutter, ¨-», «das Museum, die Museen» (irregular: the whole plural), «die Milch» ("senza plurale").
- A verb comes with its forms: «ausgehen, ging aus, ist ausgegangen», and with the present first when its vowel changes: «fahren, fährt, fuhr, ist gefahren». A separable verb is written in one word, as in the dictionary, with an example that shows the prefix at the end. A reflexive verb: «sich irren, irrte sich, hat sich geirrt».
- Never state a gender, a plural, an auxiliary or a verb form from memory: `python3 -I work/tools/check_de.py --say Schild ausgehen` gives them.
- A wrong form is shown only right after "non" or "mai": non «wegen den Regen». Anywhere else the checker takes it for a mistake, and so does the learner.
- One Italian term for each thing in the whole course: "il piuccheperfetto" (never "il trapassato"); "la finale" of a word, never "la desinenza"; "l'Umlaut", never "la dieresi"; nominativo, accusativo, dativo, genitivo; verbo separabile; participio; frase principale, frase secondaria. «Perfekt», «Präteritum», «Konjunktiv I», «Konjunktiv II» keep their German names, in «».
- The first course is "Fondamenti", never "Foundation"; this one is "questo corso"; the third is "Padronanza".
- Apostrophes are straight ('), in German contractions too (geht's); a name in the genitive has none (Peters Haus).

## German to keep exact

No tool sees points 1 to 8: read every German line twice for them, in the dialogue, ex1, ex2 (with the blanks filled in) and the notes.

1. **The case a verb wants.** Dative alone: helfen, danken, gefallen, gehören, fehlen, passen, schmecken, gratulieren, antworten, glauben (a person), folgen, zuhören, einfallen, begegnen, nachgehen, widersprechen. Accusative where Italian has "a": fragen, anrufen, and lehren, kosten, nennen with two accusatives. Person in the dative and thing in the accusative: geben, schenken, zeigen, bringen, sagen, erklären, leihen, anbieten, mitteilen, verraten, verleihen. A verb with a preposition wants that preposition's case for that verb: warten auf, denken an, sich freuen auf / über, halten für, achten auf + accusative; träumen von, halten von, bestehen aus, rechnen mit, riechen nach + dative.
2. **The place of the verb.** Second in a statement, whatever comes first, with the subject right after it. First in a yes/no question, in an order and in the opening of a joke (lesson 41). Last in every subordinate clause: after dass, weil, wenn, ob, als, damit, obwohl, bevor, nachdem, während, solange, ehe, sobald, seitdem, indem, sodass, sofern, a relative pronoun, a question word inside a sentence, wer / was / wohin ... auch. A subordinate clause in first place: the main verb follows the comma at once; but after wer / was / wohin ... auch the main clause keeps its own order (Wohin Sie auch fahren, ich finde den Weg). After und, aber, oder, denn, sondern nothing changes. Adverbs are no conjunctions: deshalb, trotzdem, dennoch, folglich, allerdings, jedenfalls in first place have the verb right behind them. es sei denn and vorausgesetzt are followed by a main clause.
3. **Two infinitives** at the end: the conjugated verb stands before them in a clause (dass er mich hätte fragen müssen); in a main clause: Er hätte mich fragen müssen, never "gemusst".
4. **Prepositions with the genitive**: wegen, trotz, während, statt, aufgrund, innerhalb, außerhalb, dank, bezüglich, hinsichtlich, angesichts, infolge, mangels, zwecks. With an article always the genitive (wegen des Regens), but for lesson 58 and the last line of lesson 62. The noun takes -s or -es in the masculine and neuter singular, the weak ones -n (wegen eines Nachbarn). laut, zufolge (after its noun), gemäß, innerhalb von take the dative.
5. **Konjunktiv I** in a report: er habe, sei, werde, könne, müsse, solle, wolle, gebe, komme. Where it looks like the indicative (ich habe, sie haben, sie kommen), Konjunktiv II takes over (sie hätten, sie kämen): never "sie haben" in the middle of a report. One past only: habe / sei + participle. After laut, zufolge and so ... the indicative.
6. **The order of pronouns**: right after the verb (or the conjunction), accusative before dative: Ich habe es ihr gesagt; Er hat sie ihm gegeben. A pronoun stands before a noun: Er hat ihr die Einladung gezeigt. In a clause it may come before the subject noun: ob es ihr jemand gesagt hat.
7. **The passive**: the thing is the subject and rules the verb; a dative stays a dative (Ihm wurde der Preis verliehen); ist ... worden, never "ist ... geworden". With bekommen the person becomes the subject (Ich bekomme das Du angeboten), and only with verbs that have a person in the dative.
8. **Agreement across the sentence**: the apposition in the case of its noun (an der Trave, einem ruhigen Fluss); als + noun in the case of the word it goes with; deren and dessen agree with the owner, and the adjective after them has the endings of no article (dessen neue Freundin, mit deren kleinem Hund); the participle phrase speaks of the subject of the main clause.
9. Prepositions: mit, von, zu, bei, aus, nach, seit, außer + dative; für, um, durch, ohne, gegen + accusative; in, an, auf, unter, über, vor, hinter, neben, zwischen + dative for where, accusative for where to. im, am, vom, zum, zur, beim, ins, ans are the normal forms.
10. The adjective before a noun always has its ending, a participle too (das gebratene Ei); after sein, werden, bleiben never. After der: -e or -en; after ein, kein, mein also -er, -es; with no article the ending of the article. After alle, beide, sämtliche, keine: -en; after viele, einige, mehrere, wenige, etliche: -e.
11. The weak nouns take -n or -en in every case but the nominative singular: der Herr, der Junge, der Kollege, der Kunde, der Nachbar, der Student, der Mensch, der Praktikant, der Zeuge, der Bär, der Schütze.
12. sein for going somewhere and for a change of state (also umfallen, erscheinen, vergehen, aufwachsen, ausgehen, schiefgehen, bleiben); haben for the rest, reflexive verbs included. fahren takes haben when it says what one drives (Er hat den Wagen gefahren).
13. Commas: before every subordinate and relative clause and behind it, around an apposition, before sondern, aber, denn, before um / ohne / statt ... zu. None before und or oder, none after a time or a place put first, none before als or wie in a comparison without a verb.
14. ß after a long vowel or a diphthong (Straße, weiß), ss after a short one (dass, muss). Every noun and every adjective or verb used as a noun with a capital (etwas Neues, das Telefonieren, im Stehen, Folgendes). «Sie», «Ihnen», «Ihr» for lei with a capital. zurzeit, infrage, zu Hause, sodass as written here.
15. A year stands alone or after im Jahr: 1918, im Jahr 1918, never "in 1918". Other numbers up to twelve in words.

## German a native would say

- The standard German of Germany today, spoken or written as the block asks. Offices, letters, news and figures in the written register; kitchens and offices among colleagues in the spoken one, with its little words (denn, doch, mal, ja, eben, halt, wohl, eigentlich, ruhig, schon) where they belong: "denn" stands after a pronoun and before a noun subject (Was macht ihr denn? Wo ist denn dein Heft?).
- Say every sentence for sense, not only grammar: who does it, to whom, with what. If you would not hear it from a German, write a plainer one. Nothing translated from Italian: no "machen eine Frage", "eine Entscheidung nehmen", "ich habe Hunger von".
- Idioms in their real shape and only where their sense fits the scene. Not sure that a phrase is said that way: a plain sentence.
- Vienna (25) and Zurich (47): the standard German of Austria and Switzerland, with the words the plan lists and no others, each named in a note as local. The text keeps ß.
- Never an Italian word in a German line, nor an English one where German has its own.
- Sie to strangers, in shops and offices, to a boss; du among friends, family, children, colleagues who agreed on it (lesson 36 is about that). Italian: lei for Sie, tu for du, voi for ihr and for Sie said to several people. One form for each pair of speakers through the lesson, unless the block changes it (lesson 65).

## What an Italian gets wrong (name it when it comes)

- The gender that is not the Italian one; the subject after the verb when something else stands first; the verb last after "perché", "che", "se", "mentre".
- One "se" (wenn, ob, falls, sofern), one "mentre" (während, and never als), one "dovere" (müssen, sollen, and dürfte, müsste for a guess), one "ma" (aber, sondern), one "suo" (sein, ihr, Ihr), one "cui" (dem, der, dessen, deren), one "quale".
- The congiuntivo: after "affinché", "a meno che", "purché", "chiunque", "sebbene" German has the indicative; the Italian congiuntivo is not the Konjunktiv.
- "glielo" is es ihm, es ihr: two words, thing first.
- The gerundio (indem, während, beim + infinitive), "da fare" (zu + infinitive), "si" (man, the passive, sich lassen), "far fare" (lassen).
- "prendere una decisione" (treffen), "fare una domanda" (stellen), "fare una foto": the verb of the pair is another one.
- False friends, each in a note where the plan has it: say what the word is and what it is not.

## The text and its scene

- Before the first line write down, for yourself, the facts: who is there, what each knows and wants, what happens in what order, the clock, the sums. Then check every line against them. Neighbouring lines do not contradict each other; a lost thing is not in someone's hand; nothing important happens between two lines without a word.
- The sentences the plan's Scene puts in «» stay as they are, in their order; the lines between are yours. The last line is the plan's, word for word, with nothing added. If you think one is wrong, keep it and say so in the report.
- Tick off the block before you write the notes: every form the Grammar field calls "explained", every word of the Words field and every turn of the scene stands in a line of the text, not only in a note.
- A line you add follows from the one before and has its place in the scene: no line only to reach the count or to seat a word, no new person or object after the turn that prepares the twist, no question about what has just been said, no "trotzdem" with nothing it goes against. Added lines go in the middle, never between the last exchanges and the twist.
- In a dialogue each line answers the one before, says what that person's role would say, and is plain speech: no "sagt er", no dash. In a story the narrator speaks and the people stand in „ “; it introduces a person before using the name.
- The twist stays in the last line. Ask what it reveals: no earlier line, title or note of an earlier line says it, and no one said the opposite before. A clue is fine, a conclusion is not.
- A story keeps its tense: Präteritum with the pluperfect for what came before, or the present if the block says so; dialogues use the Perfekt for what one did.
- Humour is dry and kind. No politics, war, religion as a topic, no jokes about nations, bodies or accents.
- Real people and places: only the facts the block gives. Never add a date, a number, a name, an opinion or a quotation of your own. A fact "to check with a source" is written as the block has it and named in your report. Legends are told as legends (der Legende nach, so erzählt man).
- Everything is original. Never open a course book or a PDF. work/de/old-drafts/ and work/de/syllabus.md are early drafts: never copy from them. No scene, joke or sentence of Foundation comes back.
- A name belongs to one lesson; no recurring people, never "lo conosci già" of a character.
- Length: `python3 -I work/tools/lengthen_check.py work/de/it/perfectionnement work/de/it/perfectionnement N N` must print ok; aim at the number of words in the block's header, not at the maximum. Reach it with story, never with padding, and run it again after every rewrite.
- The grammar path: a form the plan brings in a later lesson may stand in a text only where the block itself has it. Everything of Foundation is free.

## The Italian of the translations

- What an Italian would say in that scene, with the congiuntivo where Italian wants it ("penso che sia", "a meno che non sia", "prima che arrivi") and "se" + congiuntivo + condizionale. It agrees with the Italian noun, not the German one.
- It shows the grammar the lesson teaches when Italian has it: a passive for a passive, "cosa che" for was, "il cui" for dessen, "chiunque" for wer ... auch, the futuro for a guess with werden ("saranno in coda").
- Konjunktiv I: in the news the conditional of the press ("l'animale sarebbe entrato"); after a verb of saying in the past the discorso indiretto ("rispose che era stato a Lubecca"). One lesson, one way, and a note says which.
- "Dopo aver" only with the subject of the main clause; otherwise "dopo che".
- An idiom becomes an Italian idiom only if that one exists and means the same; otherwise the plain sense, and the literal words in brackets or in the note.
- Tu to the learner everywhere ("ricorda", "nota", "vedi"), never lei or voi. No English word, no German word outside «».

## Notes and references

- At most eight notes, whatever the lesson; join two points of the same or the next line in one note. A word lesson too: seven notes that group the idioms, and the eighth is the list of the expressions, as in 001.txt, one line each: «Es geht los» (frase 1, nota 1).
- In the order of the lines. Each starts with the words of the line exactly as they stand, in «», and the number: «geht seit Montag nicht mehr» (frase 3): ... After changing a line, change its quotation in the notes too. A quotation followed by "(frase N)" is always copied from that line; a dictionary form stands without that bracket.
- What a note holds: the meaning, the real sense of an idiom first and its literal image after; then what widens it: the family of the word, its other senses, one or two short examples with their Italian, the register, the Italian trap. Two to six sentences. New nouns with article and plural, new verbs with their forms.
- What the Grammar field calls "explained" is stated in full in the notes: the rule, its forms, its word order, the comparison with Italian. "Recalled" gets one sentence and the reference. "Later" gets nothing.
- A claim is true for every form it covers: no "sempre" or "mai" where usage varies, no reason that is not the real one, no count you have not counted. When unsure, cut it. Never explain where an idiom comes from unless the plan says it. The case and the class of every form a note names are checked on that very form.
- Stress is mentioned only where it decides the meaning (lesson 8), with the stressed syllable in bold: «*um*fahren» and «um*fah*ren».
- No word about how the course is made: no "il piano", "la battuta richiesta", "F:", "riga aggiunta". Write "la battuta", "il finale".
- References: Foundation is "(Fondamenti, lezione N)", an earlier lesson of this course "(lezione N)", a line or note of the same lesson "(frase N)", "(nota N)". One bracket names one course only. N is the lesson where that very word or form first stands in a dialogue line: `python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'` (it also matches inside longer words: read the line it prints, and check that it is that sense). For a grammar point, N is the lesson whose note explains it: the plan's table and the block's Refs name it; open it. The Refs field is a help, not a list to copy: two to five references are enough. No reference is better than a wrong one.

## Exercises

- `ex1:` five new sentences of five to twenty words, each with `it:`; the learner rebuilds them from the Italian in the active wave, so the Italian points to one natural German sentence. `ex2:` five sentences with one to three [blanks] of one or two words, with the plain Italian sentence, never a hint.
- One right answer for each blank, settled by the Italian: «sie» can be lei or loro, «Sie» lei; a pronoun for a thing needs its noun in the line; never blank a word that has a twin (aber / jedoch, bevor / ehe, wegen / aufgrund, sofern / falls, können / dürfen for "non possiamo").
- They practise the lesson's grammar step and its idioms with new little situations: never a line of the text, never an example of a note, never two on the same pattern.
- Words met only: Foundation, this course so far, this lesson. Check a doubtful one with first_seen.py on both folders.
- The same care for case and verb place as in the text; they never contradict the text.

## Revision lessons (7, 14 ... 70)

    == 7 B2
    kind: revision
    numeral: Siebte Lektion
    title: Wiederholung
    title.it: Ripasso

    notes.it:
    One or two lines that open the revision, warm and short.
    1. Title of the section (lezione 1). One to three sentences that say the rule.

    | German | Italian heading | In italiano | Esempio della lezione 1 |
    |---|---|---|---|
    | ... | ... | ... | ... |

    Completamento: a form that no text of the week holds, with its example.

    2. ...

    Pratica. Ora le dieci frasi: prima la traduzione dall'italiano, poi gli spazi da riempire.

    ex1:
    ex2:

- No `dialogue:`, no `voices:`. The sections are the plan's, in its order, each with a table that has every item the plan names, and every cell filled. No table row without a German example.
- An example is copied from the text of the lesson cited, with every word and capital; open the lesson and copy it. A form no text holds goes in the "Completamento" line only, after a grep over the folder.
- In a table the number in brackets is always the lesson. A German form in an Italian sentence stands in «».
- ex1 and ex2: five + five plain, natural sentences on the week's points, not puzzles that cram several into one.

## Commands you may run

Besides reading files and grep, only these:

- `target/release/marea --check work/de/it/perfectionnement/NNN.txt`
- `python3 -I work/tools/check_de.py work/de/it/perfectionnement/NNN.txt` (prints what is certainly wrong: genders, plurals, cases after a preposition, endings, capitals, spelling, haben for sein; it must print nothing. It does not see the genitive prepositions, the Konjunktiv, the order of pronouns, the case a verb wants, the place of the verb)
- `python3 -I work/tools/check_de.py --unknown work/de/it/perfectionnement/NNN.txt` (what is doubtful: read each line, correct or keep)
- `python3 -I work/tools/check_de.py --say Schild ausgehen` (a noun's article and plural, a verb's forms)
- `python3 -I work/tools/lengthen_check.py work/de/it/perfectionnement work/de/it/perfectionnement N N`
- `python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'` and the same on work/de/it/perfectionnement
- `python3 -I work/tools/extra_checks.py work/de/it/perfectionnement/*.txt` (a title or line repeated, a quotation that is not in the line the note names: "0 problems")
- `python3 work/tools/voices.py work/de/it/perfectionnement --check`

No git, no cargo, no PDF, no script of your own, nothing outside your own lesson files.

## Checklist, for each lesson before you go to the next

1. The block ticked off: scene and its «» sentences, last line word for word, every form and word of Grammar and Words in a line of the text, notes, aside; lengthen_check ok.
2. **Every German line, one by one, in the text, ex1, ex2 and notes: which case does this verb want? where is the verb?** Then points 3 to 8 of "German to keep exact".
3. The text read aloud once as its people: each line follows, times and sums agree, nothing gives the end away.
4. Voices: as many letters as lines, each the right speaker; Sie / du and lei / tu consistent.
5. Notes: at most eight, in order, each quoting its line as it stands now; what is explained is explained whole; every claim true; every reference opened.
6. Italian natural; German inside «», Italian inside "..."; no «» in `it:` lines; no English.
7. ex1 five, ex2 five, one answer per blank, nothing copied from the text or the notes, no unmet word.
8. check_de.py prints nothing, extra_checks.py "0 problems", voices.py "all fine", `marea --check` "ok, 1 lessons".

Report briefly: for each lesson the lines, words and number of notes, and what the checks printed; every fact the plan marks "to check with a source" as you wrote it; any word or phrase you were not sure of; anything in the plan you changed or think is wrong (quote it).

Rules added after a week go below this line.

## Rules added after week 1
- Test each reply against the two lines before it: who did what, and when, must not clash (3: «Bestimmt nicht ich» then «habe ich ihn hereingeschleppt»; 6: «seit Sie gegangen sind» before she had gone).
- Say the case the verb wants in exercises too: warten auf + accusative (4, ex1: «hat uns gewartet» for «hat auf uns gewartet»).
- A plan sentence in «» stays exact, no added word, and every listed form stands in the text (3: «immer übrig», «schlafen schon»; 4: no adjective in «-er»; 6: no «fände», «bliebe»).
- What was before the story's past is in the pluperfect (5: «Sein Vater starb früh, und seither arbeitete er» → «war gestorben ... hatte gearbeitet»).
- Notes follow the line order and claim no more than is true (2: order 3, 4, 6 ... 2; «ohne» does not forbid the article; the comma before «oder» is optional).
- A classic tale is retold with what belongs to it: no family, past or feelings of your own for its hero (5: a father who had died early), and the hours agree (5: lights in the evening, then the harbour at work, then a funeral).
- The plan's label "F" is written out as a sentence: "Non va confuso con ..." (4 and 6 had «F: ...» in a note; extra_checks.py now reports it).
- In a revision table the example is the bare German sentence, with no "..." round it; the first column is a form the learner can reuse («jemandem auf die Nerven gehen»), and the Italian column translates that form, not the sentence (7).
- "Mir geht es gut" is "sto bene": the Italian of a pattern is what an Italian says, never its parts one by one (7: "a me va bene"; 4: "i gelsenkirchenesi" for "quelli di Gelsenkirchen").

## Rules added after week 2
- No line before the finale uses the word, form or sense the finale turns on (8: «Gestern fuhr ein Traktor es fast um» showed «umfahren» = travolgere before the joke; the pronoun also goes before a noun subject: «fuhr es ein Traktor fast um»).
- After writing, follow each person's place and posture to the end: who sits, who has gone, what has already been asked (9: he loses the seat, then «setzt er sich hin» although he writes «im Stehen»; 11: the tourist asked the fisherman eight lines before his question; 13: Eulenspiegel went back to the bakery and was then far away).
- A rule in a note is tried on the other words it covers (8: «*durch*fahren» and «durch*fah*ren» with senses swapped; 11: «wieder-» does not always separate, see «wiederholen»; 10: «die Erwachsenen» takes the article too).
- A blank has no twin verb and no sentence copied from a note (9: «[gezogen]» also allowed «umgezogen»; 10: «Bleib hier, solange du willst»).
- Italian in «it:» lines has no German word and no regional form (11: «la guida del Watt», «(lo Strandkorb)», «solo più le case»).
- "La finale", never "la desinenza", and "il piuccheperfetto" in Italian sentences (10, 12, 14: ten times; extra_checks.py now reports them). Italian words quoted in a note stand in "...", also "prima che" (10).
- The literal sense in an `it:` line is a plain bracket, "(siamo tutti nel treno)": no "lett." (8, 9, 13).
- The Italian title gives nothing away: no "Aggirare o travolgere?" over a joke on those two senses (8).
- A note explains the words as they stand in that line: in «Im Zug zieht es» the «Zug» is the train (9), and the two senses of «während» are each shown on the line that has it (10).
- A revision table has no two columns that say the same thing; its examples are whole sentences of the lesson; the opening lines are new every week (14).
- ex1 and ex2 practise the step of the lesson: a lesson on participles has participles in at least five of the ten sentences (12).

## Rules added after week 3
- Every form of the block's Grammar field stands in a dialogue line, not only in a note (15: «außerhalb» and the conjunction «während»; 17: «hinein», «heraus», «drinnen», «draußen», «nach oben»; 19: «kann gewaschen werden»).
- A line you add between two plan sentences must leave the next one its reason: nobody promises silence just before «Und Papa hat es ihr verraten!», no train still stands after it has left (20; 15: «Nach dem Halt» after «Im Moment stehen wir»; 17: «eine Viertelstunde» after "I don't know how long").
- Everything the finale or a later line names has been introduced (16: the prize, a sausage, was missing before «schnitt den Preis in der Mitte durch»).
- An idiom is explained with its real sense, checked on the idiom whole (16: «sich die Butter nicht vom Brot nehmen lassen» is not "losing one's bread"; «sauer» also means "arrabbiato").
- A grammar note is tried on the very line: which word is first, where the subject is, which ending (15: after «eines» the adjective has «-en», not a strong ending; 19: «lässt sich das Modell» has the subject behind the verb).
- One speaker's orders agree from line to line (17: "don't move at all", then "come down slowly"), and a sentence that follows another has a link with it (17: "it is warm inside. Only my back hurts").

## Rules added after week 4
- Follow every object and fact of a scene to the end: a ball cannot be fetched and held at once, a note cannot carry one word and also the thing remembered, "ihm" must still point to the person meant (22: the red ball, the heard bang before "ieri?"; 23: «Auf dem Zettel stand nur: Keller»; 25: «gab ihm fünfzehn Euro» after the neighbour's line).
- Every line must answer the one before, also in the sense: no invented filler (26: «Gerne auch mehr», «Die Kasse weiß mehr»; 27: «Einkaufen ist aber auch Hausarbeit» after driving to work), and no added line between a plan sentence and the line that answers it (24: between the sign and «Das wird wohl einen Grund haben»).
- «es» in «es fällt ihr ein» is the subject, not an accusative; a note states the case only after trying it on the line (23).
- A reference is opened before it is written: Fondamenti has no «Ich werfe den Ball», no «Schwarzes Brett»; a bare number in the plan's Refs is a lesson of this course, not of Fondamenti (22, 24, 26).
- Every example of a Grammar rule is in the text, one for each position or form listed (22: «nicht» before infinitive, prefix, adjective; 23: «zerreißen», «zerschneiden»; 27: «zwei Drittel»).
- The line a rule needs is in the text in its plain form, not as a shortened answer (22: «gestern nicht» shown as "nicht at the end of the whole sentence").
- The other speaker's blindness is the joke: no line says to his face what the finale reveals (24: "your phone call cannot be missed" in line 1).
- The revision opens with one or two lines about that very week, never with "Sei lezioni ... Prendi una sezione alla volta, e leggi ad alta voce" (7, 14, 21, 28).
- The Italian title and names of an `it:` line are Italian a person would write on that very notice, menu or sign (26: "Bella coabitazione cerca coinquilini").

## Rules added after week 5
- Never give away the finale, not even in a note or a helpful line (29: «für fast alles einen Termin, auch für ein Wildschwein»; 31: «die Akten» named again after the message had lost the noun, «die Pflanzen» in a note).
- Hours and order of events agree with the headline (29: the boar spent the night there, so it came in the evening, not «am frühen Morgen»; 34: the arrow is on the bow before the shot, not after).
- A real person gets no invented line, feeling or judgement to fill the count (33: «man hörte ihn gern», «ihm war nicht wohl dabei», «niemand fragte weiter»).
- A report's indirect question or order is explained by what stands last, the verb, not «la domanda va in fondo» (31); and every form of the Grammar field stands in a line (29: «es gebe»; 32: «-lein», «-erl», «nagelneu»; 34: «fast»).
- Exercises say what a German says: a price does not get «billiger», rain does not «aufhalten» children at home, «hoffen» does not report with Konjunktiv I on its own (29, 30, 33).
- Reported speech in Italian: "dice di aver pensato" when one reports about oneself; the conditional of the press only for what others are said to have done ("sarebbe entrato") (29: "dicono che avrebbero pensato").
- A text about words may quote them in its Italian lines, "-le", "-chen", in "..."; never go round them ("un terzo suffisso", "la parola locale per pacchetto") (32).
- Things are named with the word of their world: Tell has a crossbow, so the arrow is "sulla balestra" (34).
- The expression list gives the dictionary form, «jemanden aufhalten», not the words of the line, «hielt ihn auf» (30).

## Rules added after week 6
- The «» sentences of the scene keep their order, and no added line comes between the story and the finale that answers it (36: «Das gehört eigentlich verboten» moved up; 39: three filler lines between the legend and «Wer das glaubt»).
- An added line must not change what a plan sentence means (38: making the evening Silvester, although «beleidigt, wegen Silvester» speaks of a past one).
- Every added line says something that makes sense and follows the one before: no film never mentioned, no general remark with no object (37: «Die Handlung des Films»; 40: «Solche Dinge sind selten bewiesen worden»; 41: «haben wir das nie verstanden»).
- A revision table holds every item the plan names, in the columns it names, and a modal's example has the sense of its row (42: «muss» and «dürfte» left out of the scale, no past column, «wolle» of a wish given for «will» of a claim).
- The Italian word for a thing is the Italian one, and the same through the course: "marzapane", never "marzipan" (39, against 18); a pronoun agrees with the Italian noun: "i raggi ... li chiamò" (40).
- When a joke hangs on the word order, the Italian line leaves its own verb for the end too (41: "Che lei a me ... un bicchiere d'acqua ... porti!").
- The expression list follows the order of the lines and gives each idiom with its verb in the infinitive: «auf der Hand liegen» (37). A list in a revision has no "- " before its lines (42).
- A note never says a sense "is not to be confused" with another sense of the same verb: it lists both (37: «streichen» = tinteggiare, spalmare, cancellare).
- "geboren" takes «wurde» and «ist» alike: never a blank there (42).

## Rules added after week 7
- In a figure lesson a line added between plan sentences states no new fact, habit, motive or feeling: only what follows from the block's facts, or plain arithmetic on them (48: «jeder Beleg musste abgeschrieben werden», «jeder Bogen musste von Hand geprüft werden», «der sie nicht aufgeben wollte»).
- Every turn of a game or plan works with what is already placed: who sits where, how many chairs, who is speaking (43: the neighbours invited although the twins already sat there, Oma sent to the kitchen on her own birthday; 45: «Sie blieb wie angewurzelt stehen» then «als sie schon vor ihm stand»).
- A word of one country stays in the mouth of its speaker: the guest from Hamburg says «Fahrrad» and «Straßenbahn», only the caretaker says «Velo» and «das Tram», neuter (47: «mit dem Velo», «mit dem Tram ... Wie oft fährt der?»).
- Before writing, count the Words and Grammar fields against the lines, every item (45: «krankschreiben», «sich totlachen» missing; 43: the ninetieth birthday never said).
- An exercise must be a sentence with a sense of its own and use this week's step (47: «es sei denn, du fährst zu schnell»; 44, 45: blanks on «hat», «gehört», «geschickt»).
- When a text is about a German word itself (46, 48), the `it:` line keeps the word in "..." with its sense in a plain bracket: 'Un "Ohrwurm" (verme dell'orecchio) è una canzone ...'. It is the one exception to "no German in an it: line".
- "worüber lacht" is "di cui ride", never "se ne ride" (43); "ob ihm etwas fehlt" is "se ha qualcosa, se sta male" (44); an adverb of degree stays: "am liebsten" = "preferisce" (43).
- A colour verb with a new sense is one word: «blaumachen», «schwarzfahren», «rotsehen» (45).
- A place in a story is used once: whoever sits on a bench at the start does not find somebody else on "the bench" later (45).
- A revision table gives whole sentences, from the first capital to the full stop, also when the example is long; an exercise of the lesson serves when the line is too long (49).

## Rules added after week 8
- Two plan sentences that are question and answer, or set-up and reason, stay side by side: never a line between «... eingereicht hast» and «Und warum schreiben sie das nicht?», between «Braucht die Firma einen neuen Stuhl?» and «Es gab nämlich ...», or before the last line (51, 52, 55).
- Decide who is who and what «Sie» means before writing: the chairman does not speak of «der Vorstand» as another man, and «Sie stehen auf meinem Salat» is said to her, not of the gnomes (55); robbers who fled do not then search the yard and «go back» (50).
- An exercise uses only words first_seen.py finds: «Ausschuss», «Papierkram», «sehenswert», «füttern» had never been met (51, 53, 55).
- A note says which way round a form stands: «Einem Nachbarn zufolge» has «zufolge» after its noun; the witness is «der Zeuge», the testimony is not (50, 53).
- «dort», «er», «diesen ...» point to the thing named in the line just before: after a line on something else, name it again («Im Wald», 50; «Diesen Trichter» five lines after the funnel, 54).
- Two lines in a row, or three in five, never open with the same subject («Der Direktor ... Der Direktor ... Der Direktor nickte», 52): give the next one a pronoun or another opening.
- Clock times add up: a meeting from nine to twelve has no lunch before "after three hours" (52).
- In an Italian story told in the passato remoto every verb of the frame is in it, the first and the last line too (52: "si riunirono", "prendemmo").
- «Den nehmen wir» is a man: "questo lo prendiamo" (53).
- An example used in one row of a table is not used again in the next: take an exercise of the lesson instead (56).

## Rules added after week 9
- Put each plan sentence against the next before adding anything: the line after it answers it or follows from it, and whoever acts first learns why (59: the vet put his boots on before the call was made; 62: «Hat sich denn niemand angemeldet» before «Warum denn das?»).
- A line added to reach the count is said in one breath to a German and checked for sense; if it cannot be explained, it goes (62: «Und wie haben Sie das durchgehalten ... mit dem Telefon in der Hand?»; 61: «die runden Gebäcke»).
- The word of the finale is nowhere before it, and a figure lesson adds no habit or place the block does not give (61: «man kennt sie als Berliner»; 57: «hatte sie alle selbst gezeichnet», «starb sie in Amsterdam»).
- Every form of the Grammar field is counted word by word against the lines (60: «auch wenn»; 61: «mehrere»; 62: «gedenken», «sicher sein»).
- A note says only what the line shows: «sämtliche» with no adjective behind it is no example of the ending, «aufbinden» is not «binden», and an article quoted gets the right reason (61, 59, 58: «den Klaus» answers «wen»).
- An empty line stands between the opening sentence of a revision and its section "1." (49, 56, 63: it was missing three times).
- When the joke of the finale rests on a German idiom, the Italian line gives the literal sense in a bracket, or the reader of the Italian cannot laugh (59: "Ha avuto proprio fortuna (ha avuto un maiale)!").
- "un rospo in gola" is not «ein Frosch im Hals»: an Italian idiom that looks the same is checked for its sense first (59).
- A blank is one word of the week's step, never the time or place beside it: «am Morgen [gelegt]», not «[am Morgen] [gelegt]» (57).
- «der Bezirk» = distretto; «am Kanal», «an der Spree» = lungo il canale, lungo la Sprea (61).

## Rules added after week 10
- Added lines never split a plan sentence from the line that answers it, and each must make sense said after the one before (68: «Was? Das habe ich nie gesagt!» five lines after «Eben nicht! ...»; 65: «Das war Ihr Argument ... oder habe ich mich verhört?»; 66: «dann liest er die nächste Frage vor» when one word was left).
- Check what a word is in its sentence before explaining it (64: in «steigt in Karlsbad ein Herr Möller in die Postkutsche» «ein» is the article, not the prefix of «einsteigen»).
- In a disguise or twist text no helpful line or added word points at the solution (67: «Werkstatt» for a car; 65: «Sie sind doch derjenige, der jeden Abend als Erster einschläft» for a married couple).
- A dictionary form in a note takes no "(frase N)"; only words copied from the line do (64–68, ten times).
- A sentence whose sense hangs on its commas keeps the same play in Italian: "Il capo dice che l'apprendista fa il pane migliore" / "Il capo, dice l'apprendista, fa il pane migliore" (68).
- A crossword, a count of letters or of words is true of the German word: the Italian line names it, "Ehemann" (marito) (66).
- One sentence is never the example of three rows: quote it once above the table (70).
- «zum einen ..., zum anderen» = primo, secondo; «einerseits ..., andererseits» = da un lato, dall'altro (65).
