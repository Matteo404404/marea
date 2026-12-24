# German for Italian speakers, Mastery: what every week must follow

This brief is complete: every rule of the course stands here; you need no other brief. Read, in this order:

1. This file, whole, with every section "Rules added after week N" at its end.
2. The plan, work/de/it/mastery.md: its opening sections, the thread table, then your lessons' blocks, twice.
3. The two models, work/de/it/mastery/001.txt (a text) and 002.txt (a dialogue): match their layout, the length and voice of their notes, their exercises, tasks and rubrics. For the layout of a revision lesson only: work/ru/it/mastery/007.txt (never its content).
4. The lessons already written in work/de/it/mastery/, all of the week before yours at least.
5. The learner knows the two courses before this one: work/de/it/foundation/*.txt (100 lessons, "Fondamenti") and work/de/it/perfectionnement/*.txt (70 lessons, "Perfezionamento"), with their plans work/de/it/foundation.md and work/de/it/perfectionnement.md, whose tables "The grammar path at a glance" name the lesson that explains each point. You open them to point back, not to read them through.

Files: work/de/it/mastery/NNN.txt, one lesson each, a new file you create, starting:

    course: de
    stage: mastery
    bases: it

    == N C1
    numeral: Dritte Lektion
    title: ...
    title.it: ...

Levels: C1 1–25, C2 26–100.

## The lesson

- `numeral:` the German ordinal + Lektion, in one word: Erste, Zweite, Dritte, Vierte, Fünfte, Sechste, Siebte, Achte, Neunte, Zehnte, Elfte, Zwölfte, Dreizehnte ... Neunzehnte, Zwanzigste, Einundzwanzigste ... Hundertste Lektion: copy it from work/de/it/foundation/NNN.txt.
- `title:` the plan's German title; `title.it:` its Italian, with no German in it and nothing of the finale. Revision lessons: `kind: revision` on the line after `== N C1`, title "Wiederholung", title.it "Ripasso".
- `voices:` on the line just before `dialogue:`, one letter per item, f or m, as the plan's Voices field says. A dialogue: the speakers alternate, always in turn; an even number of items ends with the second speaker, an odd one with the first. A text (essay, story, letter, speech, minutes): one letter repeated for every item, also where it quotes other people. Lessons 3, 50, 52 and 66 have their own pattern: follow their Voices field. Write the voices line first and count it against the items.
- `dialogue:` one item per line of a dialogue or per numbered sentence (or two) of a text, the number the plan's header gives, two more or fewer at most (keep it even or odd in a dialogue), never more than 40. Each has `it:`, a free, natural Italian translation that renders tone and register, not only sense; where the German image teaches something or carries a joke, its literal sense follows in a plain bracket: "Santo cielo! Le sue scuse gridano vendetta (puzzano fino al cielo)!".
- Length: `python3 -I work/tools/lengthen_check.py work/de/it/mastery work/de/it/mastery N N` must print ok; aim at the number of words in the block's header, a little above it rather than below. Run it before you write the notes, and again after every rewrite. Reach it with content (an argument, a detail, a turn of the scene), never with padding and never with a closing paragraph that says the text again.
- `notes.it:` ten to twelve notes, fourteen at most, never more, in the order of the lines (see "Notes and references").
- `ex1:` five sentences to translate, `ex2:` five with [blanks] (see "Exercises").
- `tasks:` the block's one or two open tasks, each with `task.it:` and `rubric.it:` (see "Open tasks").
- `aside.it:` only where the plan's block has an "Aside" field (lessons 25 and 49), one line.
- No `pron.it:`, no `numeral.pron.it:`, no `sounds.it:`, no `culture.it:`: this course has none, and figure_de.py is never run here.
- Free text is never hard-wrapped: each note, each table row, each line of a revision's introduction, each task, rubric and aside is one line.

## How the files are written

- German stands in «», Italian in "...": in notes, tables' Italian columns, tasks, rubrics and asides every German word, phrase, ending or letter is inside «» («-en», «ß»), Italian glosses and literal senses in "..." or plain; never one «» inside another. A revision table's German column is the only exception. In `it:` lines there is no «» at all: quoted speech there takes "...".
- German speech inside a German line takes „ and “, and after them a comma before the verb of saying, even after ? and !: „Geht das?“, fragt sie. No other quotation marks in German. Apostrophes are straight ('), in contractions too (geht's, reicht's); a name in the genitive has none (Peters Haus). Three dots with a space before them for a sentence that breaks off (Ich ... Moment), without one inside a broken word (ger...).
- When a text is about a German word itself, its `it:` line keeps the word in "..." with its sense once in a plain bracket: "Una volta si diceva "Gesegnete Mahlzeit!" (benedetto sia il pasto)". A count of letters or words is true of the German word, so the Italian line names it: "Ehemann" (marito). These are the only exceptions to "no German in an it: line". The literal bracket has no "lett.".
- A noun comes with its article and its plural, in the form that check_de.py reads: «die Tür, -en», «der Lehrer, -» (no change), «das Haus, ¨-er» (the dots: the vowel takes the Umlaut), «die Mutter, ¨-», «das Museum, die Museen» (irregular: the whole plural), «die Milch» ("senza plurale").
- A verb comes with its forms: «ausgehen, ging aus, ist ausgegangen», and with the present first when its vowel changes: «fahren, fährt, fuhr, ist gefahren». A separable verb is written in one word, as in the dictionary, with an example that shows the prefix at the end. A reflexive verb: «sich irren, irrte sich, hat sich geirrt».
- Never state a gender, a plural, an auxiliary or a verb form from memory: `python3 -I work/tools/check_de.py --say Schild ausgehen` gives them.
- A wrong form is shown only right after "non" or "mai": non «wegen den Regen». Anywhere else the checker takes it for a mistake, and so does the learner. Forms of a region, of Berlin, of the young or of the old are no wrong forms: they stand where the block has them and a note names what they are; so do her slips in lesson 30, which he corrects in the next line.
- One Italian term for each thing in the three courses: "il piuccheperfetto" (never "il trapassato"); "la finale" of a word, never "la desinenza"; "l'Umlaut", never "la dieresi"; "il finale" or "la battuta" for the end of a text; nominativo, accusativo, dativo, genitivo; verbo separabile; participio; frase principale, frase secondaria; discorso indiretto libero for «erlebte Rede»; stile nominale, stile verbale. «Perfekt», «Präteritum», «Konjunktiv I», «Konjunktiv II» keep their German names, in «».
- The courses are "Fondamenti", "Perfezionamento" and "Padronanza" (this one: "questo corso"), never "Foundation", "Perfectionnement", "Mastery".
- The automatic gate refuses English, French and Spanish words in Italian lines, among them "the, and, with, you, word, is, are, of, here, for, not, but, how, please, merci, une, pour, pero, hola". Say "merce" or "mercanzie" for goods, "battuta finale" for punchline, "attenuazione" for hedging.

## German to keep exact

No tool sees points 1 to 9: read every German line twice for them, in the text, ex1, ex2 (with the blanks filled in), the task models and the notes.

1. **The case a verb wants.** Dative alone: helfen, danken, gefallen, gehören, fehlen, passen, schmecken, gratulieren, antworten, glauben (a person), folgen, zuhören, einfallen, begegnen, nachgehen, widersprechen, kündigen (a person), abraten (a person, von + thing), zureden, gebühren, entgegenkommen, verzeihen. Accusative where Italian has "a": fragen, anrufen, and lehren, kosten, nennen with two accusatives. Person in the dative and thing in the accusative: geben, schenken, zeigen, bringen, sagen, erklären, leihen, anbieten, mitteilen, verraten, verleihen, vorwerfen, unterstellen, verdanken, ansehen, anhören. Genitive in the high style: bedürfen, gedenken, sich annehmen, sich schämen. A verb with a preposition wants that preposition's case for that verb: warten auf, denken an, sich freuen auf / über, halten für, achten auf, verzichten auf, sich beziehen auf, verweisen auf, sich einigen auf + accusative; träumen von, halten von, bestehen aus, bestehen auf, rechnen mit, riechen nach, abraten von, sich drücken vor + dative. In «es fällt ihr ein» the «es» is the subject.
2. **The place of the verb.** Second in a statement, whatever comes first, with the subject right after it. First in a yes/no question, in an order, in the opening of a joke, and in a condition without «wenn» (Sollte ..., Nähert sich ...). Last in every subordinate clause: after dass, weil, wenn, ob, als, damit, obwohl, bevor, nachdem, während, solange, ehe, sobald, seitdem, indem, sodass, sofern, a relative pronoun, a question word inside a sentence, wer / was / wohin ... auch. After «als» alone in a comparison that is not true, right behind it (als gingen wir spazieren); after «als ob», last. A subordinate clause in first place: the main verb follows the comma at once; but after wer / was / wohin ... auch the main clause keeps its own order. After und, aber, oder, denn, sondern nothing changes. Adverbs are no conjunctions: deshalb, trotzdem, dennoch, folglich, allerdings, jedenfalls in first place have the verb right behind them. «es sei denn» and «vorausgesetzt» are followed by a main clause. Parts put after the bracket (lessons 71, 78) only where the block wants speech.
3. **Two infinitives** at the end: the conjugated verb stands before them in a clause (dass er mich hätte fragen müssen); in a main clause: Er hätte mich fragen müssen, never "gemusst".
4. **Prepositions with the genitive**: wegen, trotz, während, statt, aufgrund, innerhalb, außerhalb, dank, bezüglich, hinsichtlich, angesichts, infolge, mangels, zwecks, anlässlich, mithilfe, seitens. With an article always the genitive; the noun takes -s or -es in the masculine and neuter singular, the weak ones -n (wegen eines Nachbarn). laut, zufolge (after its noun), gemäß, mitsamt, gegenüber (often after its noun), innerhalb von take the dative.
5. **Konjunktiv I** in a report, in minutes and in court: er habe, sei, werde, könne, müsse, solle, wolle, gebe, komme. Where it looks like the indicative (ich habe, sie haben, sie kommen), Konjunktiv II takes over (sie hätten, sie kämen): never "sie haben" in the middle of a report. One past only: habe / sei + participle. After laut, zufolge and so ... the indicative; what was decided stands in the indicative too. It needs a verb of saying or an evident speaker behind it: hoffen, wissen, sehen alone do not bring it.
6. **The order of pronouns**: right after the verb (or the conjunction), accusative before dative: Ich habe es ihr gesagt. A pronoun stands before a noun, also before a noun subject (fuhr es ein Traktor um; ob es ihr jemand gesagt hat).
7. **The passive**: the thing is the subject and rules the verb; a dative stays a dative (Ihm wurde der Preis verliehen); ist ... worden, never "ist ... geworden". With bekommen the person becomes the subject, and only with verbs that have a person in the dative.
8. **Agreement across the sentence**: the apposition in the case of its noun (an der Trave, einem ruhigen Fluss); als + noun in the case of the word it goes with; deren and dessen agree with the owner, and the adjective after them has the endings of no article (mit deren kleinem Hund); the participle phrase speaks of the subject of the main clause; a relative pronoun has the gender of its noun and the case of its own verb.
9. **The noun and its verb**: eine Entscheidung treffen, eine Frage stellen, eine Rede halten, eine Prüfung ablegen, einen Vertrag schließen, Maßnahmen ergreifen, einen Fehler machen or begehen, einen Antrag stellen, Kritik üben, Wert legen auf, zur Folge haben. Not sure of a pair: another sentence.
10. Prepositions: mit, von, zu, bei, aus, nach, seit, außer + dative; für, um, durch, ohne, gegen + accusative; in, an, auf, unter, über, vor, hinter, neben, zwischen + dative for where, accusative for where to. im, am, vom, zum, zur, beim, ins, ans are the normal forms.
11. The adjective before a noun always has its ending, a participle too; after sein, werden, bleiben never. After der: -e or -en; after ein, kein, mein also -er, -es; with no article the ending of the article. After alle, beide, sämtliche, keine: -en; after viele, einige, mehrere, wenige, etliche: -e. In a long noun phrase find the noun first, then the ending of every word before it.
12. The weak nouns take -n or -en in every case but the nominative singular: der Herr, der Junge, der Kollege, der Kunde, der Nachbar, der Student, der Mensch, der Praktikant, der Zeuge, der Bär, der Schütze, der Experte, der Mandant, der Produzent, der Bote.
13. sein for going somewhere and for a change of state (also umfallen, erscheinen, vergehen, aufwachsen, ausgehen, schiefgehen, bleiben, einschlafen, eingehen); haben for the rest, reflexive verbs included; fahren takes haben when it says what one drives (Er hat den Wagen gefahren).
14. Commas: before every subordinate and relative clause and behind it, around an apposition, before sondern, aber, denn, before um / ohne / statt ... zu. None before und or oder, none after a time or a place put first, none before als or wie in a comparison without a verb. After a colon a capital when a whole sentence follows.
15. ß after a long vowel or a diphthong (Straße, weiß), ss after a short one (dass, muss). Every noun and every adjective or verb used as a noun with a capital (etwas Neues, das Telefonieren, Folgendes, Nein sagen). «Sie», «Ihnen», «Ihr» for lei with a capital; du small, also in a letter. zurzeit, infrage, zu Hause, sodass as written here; a colour or adjective verb with a new sense is one word (blaumachen, schwarzfahren, krankschreiben). Quotations of old authors in today's spelling.
16. A year stands alone or after im Jahr: 1918, im Jahr 1918, never "in 1918". Other numbers up to twelve in words; a large number as the block writes it.

## Register

- Every text has the register its block names, from the first item to the last, and shifts only where the block makes the shift the point. Before you write, put down three words the text would use and three it never would.
- The marks: **spoken** (umgangssprachlich): short forms (ich hab, 's, 'ne), du or a lively Sie, particles where they belong, main clauses, parts after the bracket. **Standard**: whole forms, clear verbs. **Official** (amtlich): nouns in -ung with erfolgen, vorliegen, zur Folge haben, the passive, genitive prepositions, no person. **Trade** (Fachsprache): the word of the trade in its own sense, exact numbers. **Elevated** (gehoben): Haupt, vernehmen, weilen, the genitive, man + Konjunktiv I.
- Irony in this course comes from a register kept with a straight face over an object that does not deserve it. So the official text is faultless office German, the paper a real paper, the obituary a real obituary: nobody winks, nobody explains, and no «lustig», «komisch», «natürlich ironisch» in the text.
- A spoken line has at most one or two particles, each with its work: "denn" in a question that wants to know, "doch" against what the other thinks, "ja" for what both know, "eben" and "halt" for what cannot be changed, "mal" to make a request small, "wohl" for a guess. "denn" stands after a pronoun and before a noun subject (Was macht ihr denn? Wo ist denn dein Heft?). If the line says the same without the particle, leave it out.
- Varieties (50–56, 80–82): only the words and forms the block has; every one named in a note with its region or its generation and its standard form. A local word stays in the mouth of its speaker: the guest says «Fahrrad», only the Swiss says «Velo». No joke against a region, a nation, an accent, a body, an age.
- Sie to strangers, in shops and offices, to a boss; du among friends, family, children, colleagues who agreed on it. Italian: lei for Sie, tu for du, voi for ihr and for Sie said to several people. One form for each pair of speakers through the lesson. Decide who is who and what every «Sie» means before you write.
- German a native would say: say every sentence for sense, not only grammar: who does it, to whom, with what. If you would not hear it from a German, or read it in a German paper, write a plainer one. Nothing translated from Italian (no "machen eine Frage", "eine Entscheidung nehmen", "ich habe Hunger von", "ein Preis wird billiger"). Idioms in their real shape, checked whole, and only where their sense fits the scene. No Italian word in a German line, no English one where German has its own.

## What an Italian gets wrong (name it when it comes)

- The gender that is not the Italian one; the subject after the verb when something else stands first; the verb last after "perché", "che", "se", "mentre".
- One "se" (wenn, ob, falls, sofern, sollte), one "mentre" (während, never als), one "dovere" (müssen, sollen, dürfte), one "ma" (aber, sondern), one "suo" (sein, ihr, Ihr), one "cui" (dem, der, dessen, deren), one "quale" (welcher, was für ein), one "fare" (machen, stellen, treffen, halten, lassen).
- The congiuntivo: after "affinché", "a meno che", "purché", "chiunque", "sebbene", "penso che" German has the indicative; the Italian congiuntivo is not the Konjunktiv.
- "glielo" is es ihm, es ihr: two words, thing first. The gerundio (indem, während, beim + infinitive), "da fare" (zu + infinitive), "si" (man, the passive, sich lassen), "far fare" (lassen).
- Particles have no dictionary equivalent: a note gives the whole Italian sentence, never "doch = ma".
- False friends, each in a note where the plan has it: say what the word is and what it is not. The plan's label **F** never reaches the lesson: write "Non va confuso con ...". And never for two senses of the same word: those are simply listed.

## The text and its scene

- Before the first line write down, for yourself, the facts: who is there, what each knows and wants, what happens in what order, the clock, the sums, who has what in the hand. Then check every line against them. Two people are never mixed up: a name or a role goes with each act. Clock times add up: a meeting from nine to twelve has no lunch before "after three hours". Follow every object, place and posture to the end: who sits, who has gone, how many chairs, what has already been asked; a ball is not fetched and held at once; a place in a story is used once. Every turn of a game or a plan works with what is already placed, and the hours agree with the title or headline. Things have the word of their world (Tell's arrow lies on a crossbow, not on a bow).
- The sentences the plan puts in «» stay as they are, word for word, in their order; what the plan says in English between them is the content of your own lines, all of it. The last line is the plan's, word for word, with nothing added. If you think one is wrong, keep it and say so in the report.
- Put each plan sentence against the next before adding anything. A question and its answer, a set-up and its reason, the last exchange and the finale stay side by side: **never a line between them**. Added lines go where the plan's English has something to say, never into a pair.
- Every line you add follows from the one before, says something, and leaves the next plan sentence its reason. Say it aloud in one breath to a German: if you cannot explain why it stands there, it goes. No general remark with no object, no question about what has just been said, no invented filler ("Die Kasse weiß mehr"), no new person or object after the turn that prepares the twist, and no line that changes what a plan sentence means. No device or form that a later lesson brings stands in a text unless its own block has it; everything of the two earlier courses is free.
- Connectors are true: with «aber», «doch», «dafür», «deshalb», «trotzdem», «auch», «nämlich» ask what is opposed, made up for, explained or repeated. No answer: the word is wrong. «dort», «er», «dieser ...» point to something named in the line just before; otherwise name it again.
- Two lines in a row, or three in five, never open with the same subject unless the block wants an anaphora.
- In a dialogue each line answers the one before, tested against the two before it (who did what, when), says what that person's role would say and only what that person can know, and is plain speech: no "sagt er", no dash, no speaker's name. One speaker's orders agree from line to line.
- In a story the narrator speaks and the people stand in „ “; it introduces a person before using the name. It keeps its tense: Präteritum with the pluperfect for what came before, or the tense the block says; the historical present only in lesson 22 and where a block has it. Dialogues use the Perfekt for what one did.
- **The finale.** Ask what it reveals, and with which word: no earlier line, title, Italian line or note of an earlier line says it, uses that word or that sense, or draws the conclusion; and nobody has said the opposite. A clue is fine and should be there, a conclusion is not; in a text with a disguise or a twist no helpful word points at the solution (a «Werkstatt» gives the car away). The other speaker's blindness is the joke: nobody says to his face what the end reveals. Everything the finale names has been introduced. Nothing comes after it.
- Tick off the block before you write the notes: every «» sentence, every turn of the scene, every form of the Language line stands in an item of the text, in its plain form and not as a shortened answer, not only in a note: count them word by word, every form and every position the Language line lists.
- Real people, places and works: only the block's facts, in its words, no more surely than it says them («soll», «so wird erzählt», «gilt als»). Never add a date, a number, a habit, a motive, a feeling or a quotation; a line you add there only draws on the block's facts or does plain arithmetic on them. A fact "to check with a source" is written as the block has it and named in your report. A legend is told as a legend; a classic tale is retold with what belongs to it, with no family, past or feelings of your own for its hero. A statement of law stays as general as the block makes it.
- Everything is original. Never open a course book or a PDF. work/de/old-drafts/ and work/de/syllabus.md are early drafts: never copy from them. Nothing of the 170 lessons before comes back as a scene, joke, title or last line, nor of this course; a name belongs to one lesson, no recurring people, never "lo conosci già" of a character.
- Humour is dry and kind. No politics, war, religion as a topic, no jokes about nations, bodies or accents.

## The kinds

- Essay, column, speech: one thread; each item goes one step on from the last; an example is a thing one can see. The speech is meant for the ear: short items, pauses, the figures the block names.
- Letter, e-mail, contract, minutes, regulations, paper, obituary, horoscope, leaflet, recipe: the real form of the genre, its parts in their order, its formulas exact.
- One side of a call, a monologue to somebody (24, 54, 80): every line lets one hear what the other has just said.
- Transcript (78): fillers and repairs where the block has them, not in every line; it must still be possible to follow.
- **Verse** (58, 64, 66, 68, 69): the verses of the block are complete: copy them letter by letter, with their stroke ( / ) between the lines, and add none. The Italian gives the sense of each item in plain prose, with no forced rhyme. What a note says of beats, syllables, words and rhymes is counted on the very line.
- Aphorisms (59), glossary (33), reviews (10), diary (26): your own entries are as short and as dry as the block's; each is tried for sense a second time the next minute; a saying one has heard before goes.
- A pun is checked on both senses in one natural sentence; when the joke hangs on a word order or an idiom, the Italian line gives the literal sense in a bracket or finds an Italian pun that works (68: "ti scarico"). A sentence whose sense hangs on its commas or capitals keeps the same play in Italian ("Il capo, dice l'apprendista, fa il pane migliore").

## The Italian of the translations

- What an Italian would say in that scene and in that register: office German becomes real Italian office language, slang real speech, a fairy tale "C'era una volta". Congiuntivo where Italian wants it ("penso che sia", "a meno che non sia", "prima che arrivi"), "se" + congiuntivo + condizionale. It agrees with the Italian noun, not the German one.
- **Do not translate the words and lose the joke.** Read the `it:` lines alone, from the first to the last: an Italian who knows no German must smile at the end. If the last line does not land, rewrite it, or give the literal sense in a bracket.
- An idiom becomes an Italian idiom only if that one exists and means the same ("un rospo in gola" is not «ein Frosch im Hals»); otherwise the plain sense, and the literal words in brackets or in the note.
- It shows the grammar the lesson teaches when Italian has it: a passive for a passive, stile nominale for noun style, "il cui" for dessen, "cosa che" for was, "chiunque" for wer ... auch, the futuro for a guess with werden.
- Konjunktiv I: the conditional of the press for what others are said to have done ("l'animale sarebbe entrato"); after a verb of saying in the past the discorso indiretto ("rispose che era stato"); "dice di aver pensato" when one reports about oneself. One lesson, one way, and a note says which.
- A story told in the passato remoto has every verb of the frame in it, the first and the last line too. "Dopo aver" only with the subject of the main clause, otherwise "dopo che".
- One Italian word for a thing through the lesson; a pronoun agrees with the Italian noun; an adverb of degree stays ("am liebsten" = preferisce); «zum einen ..., zum anderen» = primo, secondo; «einerseits ..., andererseits» = da un lato, dall'altro. No regional form, no English word, no German word but as said above. "Mir geht es gut" is "sto bene": never the parts one by one; "worüber lacht er" is "di che cosa ride", "ob ihm etwas fehlt" is "se sta male", «Den nehmen wir» said of a man is "questo lo prendiamo", «der Bezirk» "distretto", «am Kanal» "lungo il canale".
- The Italian title, a sign, a menu, an advertisement, a notice: what an Italian would write on that very one.
- When a joke hangs on the German word order (the verb that comes too late: 73, 74), the Italian line keeps its own verb for the end too: "Che lei a me ... un bicchiere d'acqua ... porti!".
- Tu to the learner everywhere ("ricorda", "nota", "vedi"), never lei or voi.

## Notes and references

- Ten to twelve notes in every lesson, fourteen at most. In the order of the lines. Each starts with the words of the line exactly as they stand now, in «», and the number: «nicht restlos überzeugt» (frase 18): ... After changing a line, change its quotation in the notes too. A quotation followed by "(frase N)" is always copied from that line; a dictionary form or an example stands without that bracket.
- What a Mastery note holds, in 40 to 90 words: the register of the word and what changes it; what is meant and not said; the real sense of an idiom first, its literal image after; the precise word against its near-synonyms, each with a short example and its Italian; the figure of speech and its effect; the cultural reference; the Italian trap. New nouns with article and plural, new verbs with their forms. A note that only says the line again is cut.
- What the Language field *brings* is stated in full in the notes: the rule, its forms, its word order, its register, the comparison with Italian, and an example of each form from the text. What it goes *back to* gets one sentence and the reference.
- A claim is true for every form it covers: no "sempre" or "mai" where usage varies, no reason that is not the real one, no count you have not counted, no unique ("l'unico", "il solo"). When unsure, cut it. Never explain where an idiom or a word comes from unless the plan says it. A sentence with a reported order or question is explained by what really stands last, the verb. The case and the class of every form a note names are checked on that very form; a rule is tried on the other words it covers; a note explains the words as they stand in that line and says only what the line shows: first ask what the word is there (in «steigt ein Herr in die Postkutsche» «ein» is the article, not a prefix). Say which way round a form stands («Einem Nachbarn zufolge»: after its noun).
- **No note gives the finale away**, not even with a harmless word: what the end reveals is named in the last note only. The last note says briefly what the ending does, never retells the text.
- Stress only where it decides the meaning or makes the metre (58, 64–66), with the stressed syllable in bold: «*um*fahren»; every * has its pair.
- No word about how the course is made: no "il piano", "la battuta richiesta", "F:", "riga aggiunta", "forma richiesta".
- References: "(Fondamenti, lezione N)", "(Perfezionamento, lezione N)"; an earlier lesson of this course "(lezione N)"; a line or note of the same lesson "(frase N)", "(nota N)". One bracket names one course only. N is the lesson where that very word or form first stands in a line of the text: `python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'` (it also matches inside longer words: read the line it prints, and check that it is that sense). For a grammar point, N is the lesson whose note explains it: the plans' tables and the block's Language line name it; open it. In the plan "Perf N" is Perfezionamento, "this course N" or a bare number a lesson of this course. Two to five references in a lesson are enough. No reference is better than a wrong one. Never point to a later lesson.

## Exercises

- `ex1:` five new sentences or short passages of eight to thirty words, each with `it:`, where the nuance matters (register, a particle, an idiom, the order); the learner rebuilds them from the Italian, so the Italian points to one natural German text.
- `ex2:` five new sentences with one or two [blanks] of one or two words, with the plain Italian sentence, never a hint or a riddle. One right answer for each blank, settled by the Italian: «sie» can be lei or loro, «Sie» lei; a pronoun for a thing needs its noun in the line; never blank a word that has a twin (aber / jedoch, können / dürfen for "non possiamo", bevor / ehe, wegen / aufgrund, sofern / falls, scheinbar / anscheinend unless the sentence decides it, lauten / heißen, eben / halt, wurde / ist geboren), nor a time or a place beside the point.
- At least six of the ten practise the step the Language line brings, the others its idioms and collocations: a lesson on the litotes has litotes, one on erlebte Rede has erlebte Rede. Read the ten and say which step each trains; no answer, no sentence.
- New little situations with a sense of their own: never a line of the text, of a task model or of another lesson, whole or with a word changed, never an example of a note, never two on the same pattern, never against the text. What a German would say: a price does not get «billiger», rain does not «aufhalten» children at home.
- Words met only: the three courses so far and this lesson, notes included. Check a doubtful one with first_seen.py on the three folders.

## Open tasks

- The block's Tasks field gives each task and its rubric idea. Each item of `tasks:`:
  - the item's text is the **model answer**, in German: what a very good learner would write, of the length and in the register the task asks, natural and correct, never sentences of the text;
  - `task.it:` the instruction, in Italian, tu to the learner, German words in «»: the kind of text, the length ("in circa 80 parole"), what to include;
  - `rubric.it:` four or five points separated by `;`, each a short Italian sentence with no `;` inside, that the learner can tick with yes or no: the facts, the register, the structure, the idiom or form, the effect. Not "il testo è bello".
- The model meets every point of its own rubric: read them one by one against it. Count its words: no more than a fifth above or below what the task says. If the task asks for two versions, the model has both, in one item, the second after „Zweite Fassung:“ or its like.
- A model has no line breaks: a letter runs on in one line; verses are divided by " / ".
- The model gives facts that agree with the text (names, sums, days) and its last sentence lands too.

## Revision lessons (7, 14 ... 98)

    == 7 C1
    kind: revision
    numeral: Siebte Lektion
    title: Wiederholung
    title.it: Ripasso

    voices: f f f ...
    dialogue:
    - German line
      it: Italian line
      refs: 1 6

    notes.it:
    One or two lines that open the revision, warm and short, about this very week.

    1. Title of the section (lezioni 1, 2, 6). One to three sentences that say the rule.

    | German | Italian heading | Esempio (lezione) |
    |---|---|---|
    | ... | ... | ... (1) |

    Completamento: a form that no text of the week holds, with its example.

    2. ...

    tasks:

- The revision text is one new scene with new people, the one the block tells, 24 to 28 items, with something at stake in the first lines and a detail that pays off in the last. It uses the week's devices and words in its own sentences: never a string of the week's lines in new mouths, never a quiz. All the rules of "The text and its scene" hold; it is told by one voice, with the speech in „ “.
- Every item has `refs:`, one to three numbers of this week's lessons whose word or device it really uses, without a comma (`refs: 1 6`).
- An empty line stands between the opening sentences and section 1. The sections are the plan's, in its order, each with a table that has every item the plan names and every cell filled, unless the plan has no table there. The opening never says "Sei lezioni ... Prendi una sezione alla volta".
- **An example is copied from the text of the lesson cited**, a whole sentence from its first capital to its full stop, with every word as it stands in the file today: open the lesson and copy it, never shorten it and never quote from memory. If the sentence is too long for a table, take another, or an exercise of that lesson. The bare German sentence, no "..." round it; its lesson in brackets at the end: extra_checks.py compares the two. A form no text holds goes in the "Completamento" line only, after a grep over the folder.
- The first column is a form the learner can use again («jemandem etwas vorwerfen»), the Italian column translates that form, not the sentence; no two columns say the same thing; no example serves twice: a sentence that shows three things is quoted once, above the table. In a table the number in brackets is always the lesson; a modal's or a particle's example has the very sense of its row; a list outside a table has no "- " before its lines.
- No ex1, no ex2; one task.

## Commands you may run

Besides reading files and grep, only these:

- `target/release/marea --check work/de/it/mastery/NNN.txt`
- `python3 -I work/tools/check_de.py work/de/it/mastery/NNN.txt` (prints what is certainly wrong: genders, plurals, cases after a preposition, endings, capitals, spelling, haben for sein; it must print nothing. It does not see the genitive prepositions, the Konjunktiv, the order of pronouns, the case a verb wants, the place of the verb, a false idiom)
- `python3 -I work/tools/check_de.py --unknown work/de/it/mastery/NNN.txt` (what is doubtful: read each line, correct or keep; regional and old words of the block stand here)
- `python3 -I work/tools/check_de.py --say Schild ausgehen` (a noun's article and plural, a verb's forms)
- `python3 -I work/tools/lengthen_check.py work/de/it/mastery work/de/it/mastery N N`
- `python3 -I work/tools/first_seen.py work/de/it/foundation '\bWort\b'` and the same on work/de/it/perfectionnement and work/de/it/mastery
- `python3 -I work/tools/extra_checks.py work/de/it/{foundation,perfectionnement,mastery}/*.txt | grep mastery/` (a line repeated, a quotation or a table example that is not in the lesson named: it must print nothing)
- `python3 work/tools/voices.py work/de/it/mastery --check` ("all fine"; a question about "conversation or text" is answered by the plan)

No git, no cargo, no PDF, no script of your own, nothing outside your own lesson files.

## Checklist, for each lesson before you go to the next

1. The block ticked off: every «» sentence in its order, every turn of the scene, the last line word for word, every form of Language in an item, notes, tasks, aside; lengthen_check ok.
2. **Every German line, one by one, in the text, ex1, ex2, task models and notes: which case does this verb want? where is the verb?** Then points 3 to 9 of "German to keep exact".
3. The text read aloud once as its people: each line follows from the one before and says something; no line between a question and its answer or a set-up and its end; who is who; times and sums agree.
4. The finale: the word it turns on searched in the file (grep): only in the last item and the last note.
5. The register held to the end; particles with work to do; Sie / du and lei / tu consistent; voices: as many letters as items.
6. The Italian read alone: natural, and the last line lands.
7. Notes: ten to twelve, in order, each quoting its line as it stands now; the step explained whole; every claim true; every reference opened.
8. ex1 five, ex2 five, one answer per blank, at least six on the week's step, nothing copied, no unmet word.
9. Tasks: the model does what its instruction says, meets each point of its rubric, has the length asked (counted).
10. German inside «», Italian inside "..."; no «» in `it:` lines; no English; nothing hard-wrapped.
11. check_de.py prints nothing, extra_checks.py nothing for mastery/, voices.py "all fine", `marea --check` "ok, 1 lessons".

Report briefly: for each lesson the items, words, number of notes, words of each task model, and what the checks printed; every fact the plan marks "to check with a source" as you wrote it; any word or phrase you were not sure of; anything in the plan you think is wrong (quote it; do not change it).

Rules added after a week go below this line.

## Rules added after week 1

- The plan's pairs stay glued and the plan's one last line is one item: nothing between «Und in zehn Minuten sind Sie dran.» and «So lebt denn wohl!», or «Moment …» and «Was begehrt Ihr noch?» (6); «„Sehr mineralisch“ … Es war das Leitungswasser.» (4) and «„Fundstück 318 …“» (7) had been split in two.
- No line before the end shows or names what the end reveals: a «Karaffe Wasser» in the corner (4), «an der Kasse», «Ein König bezahlt aber trotzdem» before the bill (6).
- Every added line is checked against what its speaker has already said and done: «Ich schwöre gar nichts» right after swearing (3), «zehn nach elf» after «Viertel nach elf» (7), a word explained («„Abgang“ kannte ich nur …») before anybody has said it (4).
- Each double or form of the Language line stands in the text, and so does each answer a task or a scene counts on: «sich erheben / aufstehen» were only in an exercise (6), the three questions of the form had no answers (7).
- A claim the text makes about itself must hold line by line: «Die Fakten blieben in allen fünf Fassungen dieselben» while the weather and the label named none of them (5). Better still, make the fact do the joke: «Die Aussichten bleiben bedeckt, was man vom Becher nicht sagen kann».
- A joke is not explained, or contradicted, by the next line: she looks at the door at «Schöner Abgang», then says she knew the word only for trains (4).
- An answer that takes up a word needs the word just before it: «Bei uns heißt das „Kopf“» came sixteen lines after «Haupt» (6).
- ex2 blanks practise a word or form of this very lesson: «ich bin [ganz] Ohr», «auf der [Hand]», «kennt sich [aus]» had nothing to do with it (4, 5).
- Where German «ihr / sein» is clear, Italian "suo" may not be: "gli occhi di lei", "il petto di lui" (5). The tense of a story stays the same in the Italian: passato remoto beside imperfetto, no passato prossimo in between (4, 5).
- In a revision, a table of pairs shows the pair side by side, both whole sentences (what is said, what is written), not one half with its gloss (7).
- A note counts right or does not count: «drei Wörter» for four, «fünf Wörter» for six (4, 5). Italian articles before a German word follow its sound: "l'«aufstehen» solenne".

## Rules added after week 2

- A deadpan answer still answers its own review and contradicts nothing: ask what the line claims and whether it can follow: «nicht zuständig» then «hat sich entschuldigt», a photographer below who makes a path look flat, mushrooms «informiert» about plans (10).
- A count that the plan's scene fixes holds in every added line: the «empty fridge» got milk and eggs, four seats became three (9); «mit sofortiger Wirkung» then ending at the next ring (13).
- In a dialogue each new offer is tried against what that speaker said before: «Nur nicht um drei» after offering three to half past four, «Die Nummer habe ich schon» before knowing the name (11).
- An idiom or fixed phrase is used with its own object and sense: «Den Kuchen muss man ihr lassen» for praise, «Kann man lassen» explained as «lassen» + infinitive (12, 8).
- A revision story gives nobody a week's line that the story denies («Gar nicht mal so schlecht, hatte der Vater gesagt», who never had), and its notes hold no drafting remark («no wait, lesson 8 must hold?») (14).
- A person in the story says what fits this evening, not a line of the week put in his mouth: «Hiermit kündige ich das Abendessen … fristlos» broke the rule that nobody is impolite (14). Nor does a revision repeat the gesture of the last one («sah an die Decke», 7 and 14).
- When the German plays on a word (the «ihr» the son picks up), the Italian line must hold it too: "Che luce avete, qui" – "E perché «avete»?" (9). A colour, a shop or a dish with a speaking name is translated, never kept in German with a bracket (9).
- One German word, one Italian word through lesson and revision: «irgendwann» "prima o poi", «demnächst» "prossimamente" (11, 14); the title.it and the line it comes from say the same (8, 12).
- Every particle or form the block lists gets its note, also when it is one line in the text: «doch» and «halt» had none (9).
- A thing keeps its nature: an alarm clock with batteries has no cable, one always set to the same hour was not «mehrfach neu gestellt» (13).
- The polite form in Italian: "Lei" with a capital as a pronoun of its own ("Chiama Lei?", "a Lei"); "la", "le", "suo", "sua" small, but capital in a formal letter only if the whole letter does so (10, 11, 14).
- Revision tables: the German words of the first column in «», whole sentences of the text without them; no example standing alone above a table, no added «Completamento» (7, 14).

## Rules added after week 3

- The Italian takes the sense the verb has in this very line, not the sense of its stem: «So sieht kein Dieb aus» is "un ladro non ha questa faccia", not "così non guarda un ladro" (20).
- A task model does what its own instruction says to what it names: "rewrite three sentences of the lesson" names the three, and the model rewrites those, not three new ones (16).
- What the title names is named in the text: a plea «für einen Dackel» never said «Dackel» (20).
- No explanation in brackets inside an Italian line, least of all in the last one: German school marks become the Italian ones ("un dieci" for «eine Eins», "appena la sufficienza" for «eine Vier») and the note says so (18, 19).
- One name, one person in a week: Jonas and Mia were the daughter's friends in 19 and pupils in 21.
- The Italian name of a term is the same in the line, the note and the revision: «das falsche Entweder-oder» "falso dilemma" (19, 21).
- A sentence with two senses keeps both in Italian when it can: «Nichts wiegt weniger» "Niente pesa meno" (16).

## Rules added after week 4

- A plan sentence's actor stays the actor: «asked what he owed» is the guest, not the innkeeper asking the guest; and a step the story needs (a beer ordered before the sip, a window still open) stands in the text (25, 27).
- What the finale reveals must be true of every earlier line: a cat has no glasses (23); a saying stays a saying, never the man's real name («Mein Name ist Hase», 24).
- «trotzdem» only with a real obstacle behind it, «streng genommen» only where something is redefined (26, 28).
- In a revision the scene ends with its turn: the confessions, then the last line; no «später», no narrator's aside between them (28).
- Case after a set phrase is checked, not guessed: «sich einer Sache sicher sein» takes the genitive (22).
- An added line must not take the point away from a plan line: «Zucker im Kaffee: null» on the 13th killed «Trinke gar keinen Kaffee» on the 16th (26); a light broken «seit dem Sommer» made the slip about the light no slip (24).
- Play fair with the finale: the clue it needs stands in the text and works like a cause: the music stops on the very evening he sits down (22).
- A set phrase gets an Italian set phrase in the line ("casco dalle nuvole"), its literal sense goes into the note, never into a bracket in the line (24).
- Dates in a diary: no weekday, unless the whole month agrees with it (26).
- An «(lezione N)» is opened before it is written: «heiraten» was sent to a lesson that only had the word (27). The word for a trade is the one that fits its rank: «der Geselle» is no "garzone" (25).

## Rules added after week 5

- Lines added to reach the length are part of the scene: each answers the one before and knows who has done what; in lessons 29–34 filler contradicted the story (a lent thing never lent, the faint speaker swapped, a jumble about pan lids and dishwashers) (29, 30, 34).
- What the Language line or the list of entries names stands in the text, every one: «Geschwätz», «Gejammer», «mitnichten», «-ling» without contempt were missing (33, 34).
- A wrong form in an exercise to correct is really wrong: «anscheinend so getan» is good German and no slip; and the model does the whole instruction, reasons included (30).
- A revision scene keeps the finale's word out of every earlier line («abwaschen» in line 1 before «Abwasch») and has no line a German could not say («Uwe nannte sie die Einzige, die so etwas durfte») (35).
- A German word stays in an Italian line only where Italian cannot play the same game. «scheinbar / anscheinend» is "apparentemente / a quanto pare", «brauchen … zu» is "aver bisogno … di": the whole talk works in Italian, wrong forms included ("più rumoroso come") (30). No capitals for stress ("DI").
- An image the next line takes literally stays literal: «Kohle und Kies, Moos und Heu» must be "carbone e ghiaia, muschio e fieno", or nothing lies in the garden (29).
- One thing, one gender through the Italian text: the dead word is "la parola": "nata", "la ricordiamo", "della defunta" (32).

## Rules added after week 6

- A new clause of a rule or contract is tried against every clause before it: a cup taken "for four weeks" was never given back (36); care ending at 18 o'clock met a bedtime and a Sunday pick-up, a contract "until they are grown" was also extended automatically (38).
- In minutes and court reports each act belongs to who may do it, and nothing follows the end: the meeting was closed before its last decision (39); the judge turned down an offer only the plaintiff could refuse, and found «nichts über Äpfel» in an apple case (40).
- A story in the Präteritum quotes the clauses of its papers in „ “, it does not drop them in the present among its own sentences (42).
- In a revision table the example holds the very word of its row: the row «wegen» → «weil» showed a sentence without «weil» (42).
- A character who cannot do a thing does not do it before the lesson lets him: Herr Ahrend spoke four faultless verb sentences in line 8 and learned them in line 26 (37).
- The word of the right field in Italian: a civil case has "l'attore" and "la convenuta", never "il querelante", who belongs to a crime (40). Introduce him once in plain words ("che ha fatto causa").
- A task that asks for facts one can prove has a model with facts one can prove: a real person, looked up, no invented one (41).
- The heading of a paragraph covers all its clauses: drums stood under «Süßigkeiten», the dog as a horse under «Fernsehen» (38). Headings may be as dry and as funny as the rest.
- The capital of politeness: "Lei", "a Lei" alone; "la", "le", "suo" small (37).

## Rules added after week 7

- A question and its answer stay glued also when the answer is followed by «Wie winzig?» or «Und die fallen nicht runter?»: added lines go after the pair is closed, never between a claim and the question that takes it up (43: fog and elephants split three pairs; 46).
- A note never states what the last line reveals, sums included, and every fact added around a real person or a measurement comes from the block: no invented childhood, fame, weather or feeling (47: the fifty pairs added up in an early note, «Vom Ruhm hielt er wenig»).
- A genre keeps its order: a paper has nothing but the last line after its thanks, and no thought on the results comes after them (44: discussion after «Dank gebührt»).
- A participle phrase speaks of the subject, also in an exercise: «Die Zeit vergeht, den Kopf über das Heft gebeugt» (45).
- Added lines are literal German about things that can happen: «eine Wolke auf dem Rücken eines Elefanten», «ein Witz, den keiner kennt», «man konnte die Aufgabe gut ins Heft schreiben» say nothing (43, 45, 47).
- A blank in ex2 is a form the lesson brought, found in its text or notes; «der Chef [sei] nicht im Haus» under a lesson on numbers and legends is not (47, 48).
- Every clue agrees with the finale down to the room: the bulb is changed next door, so the light flickers from next door (48).
- Standard German of Germany unless the lesson is about another country: «die Turnhalle», not «der Turnsaal» (49).
- An example in a revision table is a whole item or a whole sentence of it, never one cut short with a new full stop (49).

## Rules added after week 8

- Every added line is a thing a person could say there, with a fact the scene holds: no sea in Hannover, no fish caught by a reporter, no hat, stairs or «Ziel» that mean nothing, no publisher in the wrong city (50, 51, 52).
- A revision scene is checked against its finale as a chain of causes: who sits next to the basket, who has not eaten, and no other person eats the thing; refs name lessons whose device the line really has (56: a mouth full with nothing before it, «Gell» in a Zurich mouth, a Vienna word sent to the lesson on the North).
- A task model keeps the facts of the text, not new ones («zehn Minuten», a second eater of the one roll), and its rubric counts what the instruction counts: two regional words, ten lines, times written in digits (50, 54, 55, 56).
- A dialect lesson uses only the forms of its block: «ooch», «nischt», «mir» for «mich», «et», «de» had slipped into Berlin speech (54).
- ex1 and ex2 are built new for the lesson's step: copies of text lines, an Italian that says «suo» for «mein» and blanks on words that do not train the step are no exercise (50, 51, 52).
- No label in brackets after an Italian line, in ex1 and ex2 either («(in berlinese)», «(alla viennese)»). Where the blank wants a regional word, the German sentence names the place: «In Basel hat das Tram immer [Vortritt]» (50–55).
- A German word inside spoken Italian that already has quotation marks stands bare: "Guardi che quella è una Semmel", never a quotation mark inside a quotation mark (56).
- A note quotes the line as it stands, dialect included, never a detour round it («la prima parola della frase è «ist» senza la «t»») (50).
- The accident happens as it would happen: one sits down on a hat, one does not «trifft» it (51).

## Rules added after week 9

- A comic or game dialogue keeps its stage: an inserted pair never takes back what was just said or served, the score is counted, and a plan's "he" is checked against who it is (57: water brought before the coffee; 60: «zwei zu null» at three all; 63: the man who never smiles was the waiter, not the grandfather).
- A verse or a riddle in a task model or a story is read aloud for beats, rhyme and sense: rhyme words strung together are no limerick (58, 63: «vom Mond im Schein», «Was mag? / Ihr Tag?»).
- An aphorism states one thought that can be true: try each as a claim, and nothing but the last one breaks off with «...» (59: «Das Gedächtnis hält dafür besser als jeder Fakt»).
- "The quotations" of a task are the lesson's own: no new quotation in a model or an exercise (62: Goethe lines the block never checked).
- An Italian line about a German word gives its senses in running speech, never in brackets: 'Lo "Schloss", castello e lucchetto!', '"die Kiefer", il pino, e "der Kiefer", la mascella' (60).
- A rule a character has invoked holds for the rest of the scene, or the other one says that it does not: «zwei Artikel, das gilt nicht!» and then a second word with two articles (60).
- A line said to have a beat is quoted whole and scans whole: no word left out to make it fit (58).
- In the Italian polite form only «Lei» as a stand-alone pronoun has a capital: "le cadrà un macigno", "benché le abbia chiesto" (61, 62).
- A note knows who speaks and which meal it is: the question «Was denn?» is the teacher's, not the vet's (62); «Guten Abend» is no lunch (57).

## Rules added after week 10

- A model poem and a verse quoted in an exercise are scanned foot by foot, and each line is still a whole, sensible German sentence: «und niemand kennt das Päckchen mehr» said nothing, iambs stood where trochees were asked, «aus ganzem Herz» and «der nie zu spät gekommen kann» are no German (64, 66, 68, 70).
- What a note says of a rhyme or a word's sound is tried on other words: «Lauch» rhymes with «Rauch», not only with «auch»; «Käse» has two syllables; «eignen» does not rhyme with «Prise» (65, 66, 69).
- A twin formula that says one thing twice is "senso raddoppiato", never "doppio senso", which is the pun (67, 70).
- A form that is counted is counted in Italian too: an Elfchen has 1, 2, 3, 4 and 1 words in its `it:` line ("Pioggia / sul vetro / conta le dita / poi perde il conto / ancora") (69).
- Where Italian has the same game, it plays it: "cuore" and "dolore", "le ha perse dormendo", "un ahimè e un putiferio"; the German word stands in the `it:` line only where the sound itself is the matter («Schlauch», «auch») (66–70).
- A formula or a table example is quoted whole, never with «…» in the place of a word (67, 70).
- The bold of a stress covers the syllable: «*But*ter», not «*Butt*er» (65).
- A model text agrees with the story it continues: the chief who rents has no «Haus und Hof» (70). A blank is not used twice in one week (67, 68).

## Rules added after week 11

- The plot is checked on a timeline before writing: nobody gets off at Würzburg and is grabbed before München, no snail leads and is far behind, no visitor praises a thing he is said to be returning, and «takes it back» means withdrawing the praise (71, 73, 74, 75).
- Never add a line between a plan question and its answer, or after the reveal and before the last line: «Am Steuer saß ...» was cut from «Ja? Wer?», and «Der Arme ...» stood before the finale (73, 72).
- A note on a zeugma, a case or a word order is checked on the very words: «fiel das erste Wort» is not «ausfallen», «um ... anhalten» has «an» as prefix and «um» as preposition, «Schlag auf einen Topf» takes the accusative (75, 71).
- A capital or spelling claim in the text is true of today's spelling: «kleinschreiben» (small initial) is one word, «recht haben» and «Recht haben» are both right (76).
- A revision story is written with one small cast kept on a list (who phones, who writes, who paints) and its finale words appear nowhere earlier; its refs name a lesson whose device that line really has (77).
- A number given in a note is counted on the line: three asides, not four; a question of eight words, not nine (72, 74).
- Whatever is changed in the course of a story ends in the state the finale shows: a dash dictated, taken out and put back would stand on the banner (77).
- Before an Italian line explains a German pun, look for an Italian word with the same two senses: "aiuto, che bestie" for «hilfe, die spinnen», "saltò la corrente e poi fuori la prima parola gentile" (75, 76). The note explains the German.
- A verb that serves two halves fits both: «vom Wetter nichts weiß und von dir auch nur, dass ...», not «verstehe» (74).

## Rules added after week 12

- An ex2 mini-dialogue is read aloud with the blank filled: the answer must be a reply one would give: «Das Essen ist fertig!» – «[Genau], ich komme» and «Wer ist das?» – «[Ach so], dein Bruder!» answer nothing (78).
- A scene that only talks about a place is not in it, and a sign the block prescribes stays in the items: the laboratory turned into a real lift with floors to go (79); the one-sided call lost its dashes and the son said the mother's share (80).
- A proverb, saying or idiom added to the block's ones is a real one, in its real shape: «Wer zu schnell rennt, stolpert» is none (83).
- Who did what in the finale is read off the last line's subject before the last note is written: «Es steht seit gestern unten vor der Tür» means that she bought the camper, not he (83).
- Slang is translated with Italian slang of the same age, not kept in German with a gloss: «Digga» "zio", «dufte» "ganzo", «knorke» "una cannonata", so that the last line works in Italian too (82).
- A proverb gets one Italian line: the Italian sister, or the literal sense where the next speaker takes up its words («Eigener Herd» and the camper's «Herd»); never both (83).
- An insult the other one takes literally is translated literally: "Uomo da doccia calda!" – "Io la doccia la faccio calda" (81). «Eben nicht» is "appunto, no" (80).

## Rules added after week 13

- Before writing decide in whose home the evening is and who leaves, and read every formula off that: «Kommt gut nach Hause» is said to those who leave, and «bei den Hellwigs» cannot end with «Kommt doch kurz rein» said by the narrator (90).
- A time before the hour is counted again in Italian: «um zehn vor elf» is "alle undici meno dieci", not "dieci meno dieci" (90).
- No exercise or task model does what the lesson's own text says not to do: «Wenn du eine helfende Hand brauchst, sag es mir» under a letter that refuses to write «Melde dich, wenn du etwas brauchst» (85).
- Where a story has a street, a house or a room, it is drawn before writing: the lady who lives across the road cannot send the narrator «gegenüber» for roses that stand on her side; «nebenan» is right (86).
- «nicht müssen» is "non c'è bisogno che", in the exercises too, never "non devi" (85).
- A pronoun goes back to the last noun of its gender: «Die Anzeige sprang auf zwanzig Minuten, und Vater gab ihr gute Ratschläge» advises the board; name the person (91).
- Inside a family the Italian says "tu": "non dovevi disturbarti" (91).

## Rules added after week 14

- Before the voices line, mark who says each «» sentence of the plan and in which language's sense the word is meant: the «Kamera» question went to the Italian, the misunderstanding ran backwards, and his «firma» came out as "ditta" in his own Italian line (92).
- A dictionary claim is checked with check_de.py --say or left out: «auffegen» does exist, and «gebrannte Mandeln» are not the Italian "confetti" («die Zuckermandel») (92).
- Decide what each person reads, writes and orders in which language: the translator does not look for the Italian word that stands on her page, and the Milanese says «Würstel», not «Würste» (93, 94).
- The revision table's header is Italian, "| Tedesco | In italiano | Esempio (lezione) |"; "German / Italian heading" in the layout above is a placeholder (98).

## Rules added after week 15

- The codes of one reference agree in grade: the task model set «stets bemüht» (failed) beside «zu unserer vollsten Zufriedenheit» (top) (99).
- An added sentence states a consequence that really follows: «Schreib über etwas, das dich interessiert, sonst lernst du nur für dich» says nothing (99).
- In an essay built on the block's threads each added line carries one of the threads named and leaves the plan's lines true: «der Meister sucht gar nicht mehr» denied «zwei davon wegzulassen», while register and the unsaid were missing (100).
- A task model is read as German of its own, first sentence first: «Ich bemerkte es nicht, sondern erst im Zug» has nothing for «sondern» to correct (100).
