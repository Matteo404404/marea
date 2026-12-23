# German for Italian speakers · Perfectionnement plan (70 lessons)

For learners who have finished the Foundation course (B2 at the start, C1 at the end). Standard German as it is written and spoken in Germany today, with one lesson in Vienna (25), one legend and one flat in Switzerland (34, 47), where the words that differ are named as such. Everything else in Italian (tu to the learner). Levels: B2 1–45, C1 46–70.

This plan applies `work/PATTERNS.md` (section "Perfectionnement") and `work/BRIEF.md` (section "Perfectionnement") to German for Italians. The order of the grammar, the lengths, the kinds of titles, texts and notes come from our notes on the Assimil German book of that level (`work/analysis/perf-allemand-01-27.md`, `perf-allemand-28-end.md`; the book itself is never opened): no scene, joke or sentence comes from it, and no scene, joke, character or last line of the 100 Foundation lessons comes back. The writer's brief is `work/de/it/perf-writer.md`; the model is lesson 1, `work/de/it/perfectionnement/001.txt`.

In this file every bullet is one line, never wrapped, so that `python3 -I work/tools/check_de.py work/de/it/perfectionnement.md` reads every German quotation, gender, plural and verb form in it. Keep it so.

## How the course works

- Each lesson is a text complete in itself, and its kind changes from day to day: a dialogue, a story, a letter, a notice, a report, a radio feature, a tale, a portrait, a speech. No continuing story, no recurring cast: a name belongs to one lesson.
- Length: about 200 words of German in lesson 1 (Foundation ends at 155), rising to 320 by lesson 40 and level after; it never falls back. `python3 -I work/tools/lengthen_check.py --target perfectionnement N` prints aim, minimum, maximum and the most lines. 17–19 lines in lessons 1–19, 20–21 in 20–39, 22 from 40 (24–26 in a dialogue).
- Humour is the second aim: wordplay on the lesson's keyword, satire of everyday life, a last line that undoes the premise. Some figures and portraits end with a smile only.
- Ten "word" lessons (1, 9, 16, 23, 30, 37, 45, 52, 59, 66): one common word, or one family of images, with its idioms; the last note is the list of the expressions.
- Nine portraits of a place (4, 11, 18, 25, 32, 39, 47, 54, 61) and five figures (33, 40, 48, 57, 64); three tales and a legend told as such (5, 13, 34, 44).
- Notes: at most eight in every lesson, word lessons included (their eighth is the list). They widen as much as they explain: word families, the other senses of a word, idioms with the real sense first and the literal image after, register, Italian traps and false friends.
- Grammar is never basic again. A point Foundation explained is recalled in one sentence with its lesson and taken further. Each lesson brings one step (**Grammar**), and every revision lesson puts the week's steps in tables.
- No figured pronunciation, no `sounds.it`, no `culture.it`: culture lives in the text and in one of the notes. A note speaks of the stress only where it decides the meaning (lesson 8).
- Revision lessons (7, 14 ... 70) have no text: a few lines of encouragement, numbered sections with tables and examples of the week, then a practice of five + five items in ex1 and ex2.
- Foundation's active wave goes on beside these lessons (the app does it: each of the first ones brings back one of Foundation 52–100); from lesson 50 this course's own wave brings back lesson N − 49. Only lessons 2, 49 and 69 speak of it.
- Modern everyday life, Germany first. No politics, war, religion as a topic, or jokes about nations. Real people only in the figure lessons and portraits, with well-established facts; never an invented anecdote, opinion or quotation. Legends are told as legends.

## How to read a lesson block

- Header: `### N · level · kind · lines · ~words · German title (Italian title)`.
- **Scene**: place, people, the turns that matter, the idioms. The German in a block shows the sense and the grammar: its sentences stay as they are, the lines between are yours.
- **Voices**: who opens and who ends, f or m. In a dialogue speakers alternate: an even number of lines ends with the second speaker, an odd one with the first. If you change the count, change it by two. A text has one letter throughout.
- **Last line**: word for word, last, and not given away earlier.
- **Grammar**: *explained* = this lesson brings the point, whole; *recalled* = known, one sentence with its lesson; *later* = do not use it yet, or only as a fixed phrase.
- **Words**: the new words that matter, nouns with article and plural, verbs with their three forms. **F** = a false friend or a trap for Italians, to warn of in words (the letter F never reaches the lesson).
- **Notes**: subjects besides the grammar; choose, eight in all.
- **Culture**: the facts the text or a note carries; "to check with a source" = the coordinator checks it before publication, or it is cut.
- **Refs**: "Fondamenti N" = the Foundation lesson to point back to; a bare number = a lesson of this course.

## The grammar path at a glance

*Brings*: the lesson that explains the point. *Completes*: later lessons that take it further. *Builds on*: the Foundation lessons that first explained it.

| Topic | Builds on (Fondamenti) | Brings | Completes | Reviews |
|---|---|---|---|---|
| gehen and es geht beyond walking | 6, 30, 90 | 1 | – | 7 |
| Two-part conjunctions: nicht nur ... sondern auch, sowohl ... als auch, entweder ... oder | 34 (weder ... noch), 75 (zwar ... aber), 97 | 2 | 27 (je ... desto recalled), 65 (einerseits ... andererseits, zum einen ... zum anderen) | 7, 70 |
| Infinitive clauses: ohne ... zu, statt ... zu, nicht brauchen zu | 26, 50, 65, 66 | 3 | 44 (zu ..., um ... zu), 51 (zu + present participle) | 7 |
| Describing a place: bestehen aus, gelten als, zählen zu; people and adjectives in -er | 33, 87 | 4 | 18, 32 | 7 |
| The tenses of a story: Präteritum, pluperfect, was für ein | 64, 68, 82, 83 | 5 | 41 (the present of jokes), 48 (chains of clauses) | 7, 49 |
| Konjunktiv II in one word: käme, ginge, wüsste, bräuchte, gäbe, fände, ließe | 92, 93 | 6 | 34 (beinahe, hätte fragen müssen), 60 | 7, 35 |
| Prefixes with two lives: um-, über-, unter-, wieder-, durch- | 11, 40, 43 | 8 | 23 (zer-), 46 (ver-, er-) | 14 |
| Time and contrast: während, solange, kaum, ehe | 79, 83 | 10 | 48 (chains) | 14, 49 |
| Compounds and their linking letters | 5, 12 | 11 | 32 (strengthening compounds) | 14 |
| Participles before the noun | 61 | 12 | 51 (the long attribute), 57 (participle phrases) | 14, 56, 63 |
| Hearsay: sollen, wollen + perfect infinitive | 87, 88 | 13 | 29 (Konjunktiv I), 38 (müssen, dürfte, können) | 14, 42 |
| Prepositions with the genitive | 47, 48, 92 (statt) | 15 | 50 (the official ones), 58 and 62 (the dative of speech) | 21, 56 |
| hin- and her-, rauf and runter | 41, 43, 58 | 17 | – | 21 |
| The first place of the sentence | 2, 12, 25, 59 | 18 | 41 (verb first), 64 (the whole sentence) | 21, 70 |
| The passive's other faces: sein + zu, sich lassen, -bar | 69, 85, 90, 91 | 19 | 36 (bekommen, gehören), 40 (all tenses), 55 (haben + zu) | 21, 42 |
| Order in the middle: pronouns, person and thing, time and place | 37, 38, 39 | 20 | 22 (nicht) | 21, 70 |
| The place of nicht, nur, auch | 5, 9, 30 | 22 | – | 28 |
| Dative of the person with body and thoughts | 62, 78 | 23 | – | 28 |
| Nouns from verbs: das Telefonieren, das Gerede; eigentlich, ruhig, wohl | 78, 86, 97 | 24 | 26 (suffixes), 54 (noun style) | 28 |
| Comparatives that compare nothing, möglichst, aller- | 57, 59, 62 | 25 | – | 28 |
| Suffixes that decide the gender | 5, 52 | 26 | 53 (adjectives) | 28 |
| Fractions, percentages, doppelt so | 58, 78 | 27 | – | 28 |
| Konjunktiv I in full: present, past, future; laut, zufolge | 96 | 29 | 31 (questions and orders), 33 (a whole report), 67 (wishes) | 35, 70 |
| Diminutives and strengthening compounds | 1, 50 | 32 | – | 35 |
| Guessing: werden, müssen, dürfte, könnte, mag, kann nicht | 26, 55, 65 | 38 | – | 42 |
| Apposition and als + case | 65, 73 | 39 | – | 42 |
| Relative clauses: deren, dessen; was, weshalb, worüber for a whole clause | 72, 73 | 43 | – | 49 |
| Consequence: so ... dass, sodass, zu ... als dass | 82 | 44 | – | 49 |
| Means: indem, dadurch, dass; verbs from adjectives | 86 | 46 | – | 49 |
| Conditions: es sei denn, vorausgesetzt, sofern, je nachdem, außer wenn | 38, 83 (falls) | 47 | – | 49 |
| Verb and noun pairs: eine Entscheidung treffen | – | 52 | 54 | 56 |
| From the verb to the noun and back | 80 | 54 | – | 56 |
| Orders and bans of every kind | 11, 32, 53 | 55 | – | 56 |
| Spoken syntax | 97 | 58 | – | 63 |
| Concession: wie ... auch, wer auch immer, egal wie, selbst wenn | 72, 76, 97 | 60 | – | 63 |
| Indefinites and the adjective after them | 40, 50 | 61 | – | 63 |
| The genitive after verbs and adjectives; two accusatives | 47, 70 | 62 | – | 63 |
| Connectors of an argument | 80, 84 | 65 | 68 (their commas) | 70 |
| Wishes and exclamations | 57, 97 | 67 | – | 70 |
| Commas | 33, 38 | 68 | – | 70 |

## Week 1

### 1 · B2 · word · 19 lines · ~200 words · Geht nicht, gibt's nicht! (Non si può? Non esiste!)
- Scene (a small printing firm, one working day; a story in the present): written, the model 001.txt. The boss, Herr Stolte, has hung his favourite sentence over the coffee machine: „Geht nicht, gibt's nicht!“ The machine itself has not worked since Monday, the clocks go wrong, fifty calendars must be ready by four, the paper runs out, the light goes out, and each time he points at the sign. At four, when the calendars are done, Frau Petersen wants to go home early, and for him that cannot be done.
- Voices: m, one voice.
- Last line: «Frau Petersen zeigt auf das Schild. „Geht nicht, gibt's nicht“, sagt sie und geht.»
- Grammar: explained: «gehen» for all that works, starts, passes or ends without legs; «es geht» with a dative («Mir geht es gut»), without one («Es geht» = insomma; «Das geht nicht» = non si può) and with «um» (recalled); the separable verbs of its family (losgehen, ausgehen, angehen, schiefgehen, kaputtgehen, vorgehen, nachgehen, weitergehen, vorbeigehen) with «sein» in the Perfekt.
- Words: das Schild, -er; die Besprechung, -en; der Auftrag, ¨-e; der Kalender, -; losgehen, ging los, ist losgegangen; schiefgehen, ging schief, ist schiefgegangen; ausgehen, ging aus, ist ausgegangen; nachgehen, ging nach, ist nachgegangen; heimlich. F: «Es geht» as an answer is no "va tutto bene": it is "insomma".
- Notes: «Geht doch!»; «auf die Nerven gehen»; «einer Sache nachgehen»; «die Uhr geht vor, geht nach»; the eighth note is the expression list.
- Culture: none.
- Aside: welcome to the second course; the notes are at most eight, and one a day is enough.
- Refs: Fondamenti 6 («Es geht»), 30 («Das geht nicht!»), 56 («es geht los»), 85 («weiter»), 89 («ausgehen»), 90 («es geht um»).

### 2 · B2 · introduction · 17 lines · ~202 words · Was dich erwartet (Che cosa ti aspetta)
- Scene (text, the course speaks to the learner with du): «Schön, dass du da bist! Vielleicht kommst du direkt aus dem ersten Kurs, vielleicht fängst du erst hier an.» «Dich erwartet jeden Tag ein neuer Text.» «Du wirst nicht nur Dialoge lesen, sondern auch Briefe, Märchen und Nachrichten.» «Sowohl ein Wildschwein als auch ein Nobelpreisträger kommen darin vor.» (lessons 29 and 40) «Entweder verstehst du einen Satz sofort, oder du findest ihn in den Anmerkungen.» No figured line any more: «Die Aussprache steht nicht mehr unter dem Satz: Die kannst du längst.» «Am Anfang steht weder eine Regel noch eine Liste, sondern immer ein Text.» Every seventh day the week is put in order. «Aus dem ersten Kurs kommt weiter jeden Tag eine alte Lektion zurück»; whoever starts here has a wave of their own from lesson fifty on. One text a day, half an hour, aloud.
- Voices: f, one voice.
- Last line: «Morgen geht es richtig los, und zwar mit einem großen Karton und ohne Anleitung.»
- Grammar: explained: the conjunctions in two parts: «nicht nur ..., sondern auch» = non solo ... ma anche, «sowohl ... als auch» = sia ... sia (no comma, the verb in the plural), «entweder ... oder» = o ... o (the verb may stand right after «entweder»); recalled: «weder ... noch», «zwar ... aber»; the future with «werden» for what will come.
- Words: die Anmerkung, -en; das Märchen, -; das Wildschwein, -e; die Aussprache, -n; die Anleitung, -en; erwarten, erwartete, hat erwartet; vorkommen, kam vor, ist vorgekommen; erst. F: «erwarten» = aspettarsi, attendere, «warten auf» = aspettare.
- Notes: «und zwar»; «jeden siebten Tag»; «laut lesen»; «vorkommen» = comparire, and «Das kommt mir bekannt vor».
- Culture: none.
- Refs: Fondamenti 34 («weder ... noch»), 75 («zwar»), 93 («und zwar»), 55 (future), 99 («Übung macht den Meister»); 1 («losgehen»).

### 3 · B2 · dialogue · 18 lines · ~204 words · Wer braucht schon eine Anleitung? (A chi servono le istruzioni?)
- Scene (a living room, evening, a huge cardboard box): a couple put up a wardrobe. f: «Willst du wirklich anfangen, ohne die Anleitung zu lesen?» m: «Um einen Schrank aufzubauen, braucht man keine Anleitung.» «Statt zu reden, könntest du mir den Hammer geben.» f: «Du brauchst nicht so laut zu klopfen, die Kinder schlafen!» The courier: «Der Bote hat den Karton einfach vor die Tür gestellt, ohne zu klingeln.» At last: f: «Es sind drei Schrauben übrig.» m: «Die sind immer übrig.» He is proud, it stands. f: «Hast du eigentlich gelesen, was auf dem Karton steht?» m: «Natürlich: „Oben“.» f: «Und hier, an der Seite?»
- Voices: f opens, m ends.
- Last line: «„Familie Kunze, zweiter Stock“. Das ist ja gar nicht unser Schrank!»
- Grammar: explained: «ohne ... zu» = senza + infinitive, «statt ... zu» (or «anstatt») = invece di + infinitive, beside «um ... zu» (recalled); «zu» goes inside a separable verb («aufzubauen»), and the clause takes a comma; «nicht brauchen zu» = non dover fare, non esserci bisogno di, the usual negative of «müssen»; with two subjects «ohne dass» (one example: «ohne dass wir es gehört haben»).
- Words: der Schrank, ¨-e; der Karton, -s; die Schraube, -n; die Seite, -n; der Bote, -n; aufbauen, baute auf, hat aufgebaut; klopfen, klopfte, hat geklopft; klingeln, klingelte, hat geklingelt; übrig. F: «die Seite» = lato and pagina.
- Notes: «Wer braucht schon ...?» = a chi serve mai ...?; «übrig sein», «übrig bleiben»; «Der Schrank steht»; «nicht müssen» against «nicht dürfen».
- Culture: neighbours take in each other's parcels: one sentence back to Fondamenti 20.
- Refs: Fondamenti 50 («um ... zu»), 66 («anzurufen»), 19 (zu + infinitive), 30 («müssen»), 24 (der Hammer, die Schraube), 5 («Hier steht»); 2 («die Anleitung»).

### 4 · B2 · portrait · 17 lines · ~207 words · Das Ruhrgebiet (Il bacino della Ruhr)
- Scene (text, a radio portrait): «Das Ruhrgebiet liegt im Westen Deutschlands und hat seinen Namen von der Ruhr, die hier in den Rhein fließt.» «Es besteht aus dreiundfünfzig Städten und Gemeinden, und wo die eine aufhört, fängt die nächste schon an.» More than five million people live there; Essen, Dortmund, Duisburg, Bochum. «Hundertfünfzig Jahre lang lebte man hier von Kohle und Stahl.» «Im Dezember 2018 wurde in Bottrop die letzte Steinkohle nach oben gebracht.» «Die Zeche Zollverein in Essen zählt seit 2001 zum Welterbe der UNESCO.» «Aus Fabriken sind Museen geworden, aus alten Halden grüne Berge.» «Der Hafen von Duisburg gilt als der größte Binnenhafen der Welt.» «Die Dortmunder und die Gelsenkirchener sind in einem Punkt nie einer Meinung: beim Fußball.» At the „Bude“, the kiosk, there is everything from the newspaper to the last roll of the evening, and somebody to talk to.
- Voices: m, one voice.
- Last line: «„Glück auf!“, sagt man hier bis heute, obwohl längst niemand mehr unter die Erde fährt.»
- Grammar: explained: the verbs of a portrait: «bestehen aus» + dative, «gelten als» + nominative = essere considerato, «zählen zu» + dative = essere fra; people of a town in «-er», «-erin» («der Dortmunder», «die Essenerin») and the adjective in «-er», capital and never changing («der Essener Dom», «im Dortmunder Hafen»); recalled: «werden aus» = diventare di.
- Words: die Gemeinde, -n; die Kohle, -n; der Stahl, ¨-e; die Zeche, -n; die Halde, -n; der Hafen, ¨-; bestehen, bestand, hat bestanden; gelten, gilt, galt, hat gegolten; zählen, zählte, hat gezählt; längst. F: «die Meinung» = opinione; «bestehen» with «aus» is no "insistere" («bestehen auf»).
- Notes: «einer Meinung sein»; «Glück auf!», the miners' greeting; «die Zeche», the mine and the bill at the inn («die Zeche zahlen»); «lang» after a time.
- Culture: 53 towns and communes, over five million people; Zollverein, UNESCO 2001; the last German hard coal, Bottrop, 21 December 2018; checked with a source: Duisburg as the largest inland port of the world.
- Refs: Fondamenti 33 («Berliner»), 85 («werden aus»), 87 (passive past, years), 51 (years), 89 («worauf», «reich an»).

### 5 · B2 · tale · 18 lines · ~209 words · Kannitverstan (Kannitverstan)
- Scene (text, retold from Johann Peter Hebel, the title of his story kept): a young craftsman from Tuttlingen comes to Amsterdam and has never seen such a town. «Vor einem prächtigen Haus blieb er stehen: So etwas Schönes hatte er noch nie gesehen.» He asks a passer-by, in direct speech: «„Guter Herr, wem gehört denn dieses wunderbare Haus?“» The man is in a hurry: «„Kannitverstan!“, antwortete er und ging weiter.» «Was für ein reicher Mann, dieser Herr Kannitverstan!» In the harbour a great ship is being unloaded; whose is it? „Kannitverstan!“ «Jetzt wurde er fast ein bisschen traurig: Der eine hatte alles, der andere nichts.» Then a funeral comes along the street, he takes off his hat and asks who has died. „Kannitverstan.“ «Da wurde ihm das Herz schwer, und gleich darauf wieder leicht.» «„Armer Herr Kannitverstan“, dachte er, „was hast du jetzt von deinem Haus und deinem Schiff?“»
- Voices: m, one voice.
- Last line: «Und immer wenn er später unzufrieden war, dachte er an den reichen Herrn Kannitverstan und an sein enges Grab.»
- Grammar: explained: the tenses of a story: Präteritum for what happens, pluperfect for what was before («hatte ... gesehen»), present only in direct speech; the words that carry it on: «da», «gleich darauf», «schließlich»; «was für ein» in an exclamation (known as a question); recalled: «als» once, «immer wenn» every time.
- Words: der Handwerker, -; das Grab, ¨-er; der Hafen, ¨-; das Herz, -en; das Schiff, -e; ausladen, lädt aus, lud aus, hat ausgeladen; sterben, stirbt, starb, ist gestorben; stehen bleiben, blieb stehen, ist stehen geblieben; prächtig, unzufrieden. F: «der eine ..., der andere» = chi ... chi.
- Notes: the answer in Dutch, «ik kan niet verstaan», which a German almost understands; «Was hast du davon?»; «Mir wird das Herz schwer»; «an den reichen Herrn» (the weak noun).
- Culture: Johann Peter Hebel (1760–1826) wrote short stories for a calendar; this one is of 1808 and came out in his „Schatzkästlein“ of 1811.
- Refs: Fondamenti 64, 68, 82 (Präteritum), 83 (pluperfect), 22 («was für eine»), 57 («als»), 94 («stehen bleiben»), 61 (weak nouns).

### 6 · B2 · dialogue · 18 lines · ~211 words · Der Schluckauf (Il singhiozzo)
- Scene (a restaurant, late): a guest cannot stop hiccuping, the waitress knows every remedy. m: «Zahlen, bitte, hick!» f: «Ein Schluckauf? Da wüsste ich etwas: An Ihrer Stelle würde ich die Luft anhalten.» m: «Das ginge vielleicht, wenn ich nicht lachen müsste. Hick!» f: «Meine Oma käme jetzt mit einem Löffel Zucker.» m: «Ich bräuchte nur fünf Minuten Ruhe.» f: «Sie sollten das Glas austrinken, ohne zu atmen.» «Es gäbe natürlich noch ein Mittel ...» m: «Dann ließe ich es gern auf einen Versuch ankommen.» She goes to the till and comes back. f: «Hier ist erst einmal Ihre Rechnung.» m: «Zweihundertvierzig Euro? Für eine Suppe?»
- Voices: m opens, f ends.
- Last line: «Sieben Euro fünfzig natürlich. Aber Ihr Schluckauf ist weg!»
- Grammar: explained: the Konjunktiv II in one word of the common strong verbs, from the simple past + Umlaut + «-e»: «käme», «ginge», «gäbe», «fände», «ließe», «bliebe», «wüsste», and «bräuchte» (used by everybody, beside «brauchte»); the others, and all the regular ones, with «würde»; advice: «An Ihrer Stelle würde ich ...», «Sie sollten ...», «Sie könnten ...».
- Words: der Schluckauf (no plural in use); das Mittel, -; der Löffel, -; die Rechnung, -en; der Versuch, -e; anhalten, hält an, hielt an, hat angehalten; austrinken, trank aus, hat ausgetrunken; atmen, atmete, hat geatmet. F: «das Mittel» = rimedio, mezzo; «die Mitte» = il centro.
- Notes: «die Luft anhalten» (and as an order: stop talking big); «Ich lasse es auf einen Versuch ankommen»; «erst einmal»; «Da wüsste ich etwas».
- Culture: none.
- Refs: Fondamenti 92, 93 (Konjunktiv II), 94 («an seiner Stelle»), 86 («atmen»), 76 («anhalten»), 31 («sollen»); 3 («ohne ... zu»).

### 7 · B2 · revision · Wiederholung (Ripasso)
- Sections: 1 «gehen» without legs (table: subject, sense, Italian, example of lesson 1) and «es geht» with a dative, alone, with «um»; 2 the conjunctions in two parts (table: German, Italian, where the verb stands, comma or not, example of 2); 3 «um ... zu», «ohne ... zu», «statt ... zu», «nicht brauchen zu» (table, examples of 3); 4 the verbs of a portrait and the people in «-er» (table, examples of 4); 5 the tenses of a story (table: before, then, in direct speech, examples of 5); 6 the Konjunktiv II in one word (table: infinitive, Präteritum, Konjunktiv II, Italian, example of 6), and when «würde» is better.
- Practice: five + five on the week.
- Refs: 1–6; Fondamenti 92–94, 98.

## Week 2

### 8 · B2 · phone call · 18 lines · ~216 words · Umfahren! (Un cartello in mezzo alla strada)
- Scene (two telephones: a site manager in her office, a lorry driver in his cab): f: «Wo sind Sie denn? Wir warten seit einer Stunde auf Ihren Sand!» m: «Ich stehe vor der Baustelle, und mitten auf der Straße steht ein Schild.» f: «Das Schild müssen Sie umfahren.» m: «Umfahren? Sind Sie sicher?» f: «Ganz sicher! Soll ich es wiederholen?» m: «Nein, ich wollte es nur nicht falsch verstehen. Mich hat vorhin schon ein Traktor überholt.» f: «Sie haben den Plan doch unterschrieben!» m: «Unterschrieben ja. Gelesen nein.» f: «Umfahren, geradeaus, dann sind Sie da!» m: «Gut, wie Sie wollen. Moment ...» A crash. f: «Was war denn das? Haben Sie das Schild umfahren?»
- Voices: f opens, m ends.
- Last line: «Nein, umgefahren. Genau wie Sie gesagt haben!»
- Grammar: explained: prefixes with two lives, «um-», «über-», «unter-», «wieder-», «durch-»: with the stress on the prefix the verb separates and has «ge-» («*um*fahren», «fuhr um», «umgefahren» = travolgere); with the stress on the verb it stays whole and has no «ge-» («um*fah*ren», «umfuhr», «umfahren» = aggirare); in the infinitive they are written alike, and the joke lives there; «wiederholen», «überholen», «unterschreiben», «übersetzen», «überlegen» stay whole.
- Words: die Baustelle, -n; das Schild, -er; der Sand, -e; der Plan, ¨-e; überholen, überholte, hat überholt; unterschreiben, unterschrieb, hat unterschrieben; wiederholen, wiederholte, hat wiederholt; übersetzen, übersetzte, hat übersetzt; vorhin, mitten. F: «überholen» = sorpassare; «über*set*zen» = tradurre.
- Notes: bold shows the stressed syllable, the only lesson where it is needed; «mitten auf»; «vorhin» = poco fa; the saying of learners and Germans alike that «umfahren» is the opposite of «umfahren».
- Culture: none.
- Refs: Fondamenti 11, 43 (separable verbs), 40 (no «ge-»), 87 («die Baustelle»), 98 («überlegen»); 1 («das Schild»).

### 9 · B2 · word · 18 lines · ~218 words · In vollen Zügen (A pieni treni)
- Scene (a man crosses Germany by train; a story in the present): «Herr Ahlers zieht den Zug dem Auto vor.» His daughter «ist letztes Jahr nach Flensburg gezogen», and he visits her. «Im Zug zieht es: Eine Dame friert und zieht ihren Mantel an, ein Herr schwitzt und zieht die Jacke aus.» One opens the window, the other shuts it, and the quarrel «zieht sich bis Hannover». There is one seat for two: they draw matches, «und Herr Ahlers zieht den Kürzeren». A child opposite plays chess with her grandfather: «„Opa, du bist am Zug!“ – „Wir sind alle im Zug, mein Schatz.“» He reads a whole book «in einem Zug», draws the balance of the day («zieht Bilanz»), and thinks that «es zieht ihn ans Meer». In the evening he writes a postcard.
- Voices: m, one voice.
- Last line: «„Ich genieße den Urlaub in vollen Zügen“, schreibt er seiner Frau, und zwar im Stehen.»
- Grammar: explained: «ziehen» with «haben» = tirare and with «sein» = trasferirsi; its family (anziehen, ausziehen, umziehen, vorziehen + dative and accusative, sich zurückziehen); «es zieht» = c'è corrente, «es zieht mich nach» = mi sento attirato da; the noun «der Zug»: treno, corrente d'aria, mossa, sorso, tratto. The idioms are the point of the lesson.
- Words: der Zug, ¨-e; das Streichholz, ¨-er; das Brett, -er; das Schach, -s; ziehen, zog, hat gezogen; vorziehen, zog vor, hat vorgezogen; frieren, fror, hat gefroren; schwitzen, schwitzte, hat geschwitzt; genießen, genoss, hat genossen. F: «umziehen» = traslocare, «sich umziehen» = cambiarsi.
- Notes: «den Kürzeren ziehen» comes from the shorter match; «in vollen Zügen» = a pieni sorsi and in crowded trains, on which the last line plays; «im Stehen» = in piedi; the eighth note is the expression list.
- Culture: none; the Italian "colpo d'aria" and the German «Es zieht!» are the same fear.
- Refs: Fondamenti 34 («ausziehen»), 76 («genießen»), 78 («beim Sitzen»), 62 («lieber»), 56 («weiterfahren»); 1 (a word and its family).

### 10 · B2 · satire · 17 lines · ~220 words · Der Elternabend (La riunione dei genitori)
- Scene (a primary school, a Tuesday evening; told by a father in the Präteritum): «Zwanzig Erwachsene saßen auf Stühlen, die für Achtjährige gebaut waren.» «Während die einen noch einen Platz suchten, waren die anderen schon beim Thema Kuchen.» «Während meine Frau zu Hause auf dem Sofa lag, sprach ich über Klebstoff.» Point eight is the election of the parents' speaker. «Kaum hatte die Lehrerin das Wort „Elternsprecher“ gesagt, da schauten alle auf ihre Schuhe.» «„Solange wir niemanden haben“, sagte sie freundlich, „geht auch niemand nach Hause.“» One had a new job, one a sick dog, one said he could not write. «Ehe sie mich ansehen konnte, stand ich auf und ging leise zur Toilette.» He washed his hands for a long while.
- Voices: m, one voice.
- Last line: «Als ich zurückkam, klatschten alle: Ich war gerade gewählt worden.»
- Grammar: explained: «während» + clause in its two senses, mentre (at the same time) and mentre (whereas); «solange» = finché (as long as) against «bis» = finché (until), one word in Italian; «kaum ..., da» = appena, with the pluperfect; «ehe» = «bevor», a little higher; the verb last in all of them. Recalled: the passive pluperfect («war gewählt worden»). Later: «während» as a preposition (15).
- Words: der Erwachsene, -n; der Stuhl, ¨-e; der Klebstoff, -e; das Thema, die Themen; der Punkt, -e; die Wahl, -en; wählen, wählte, hat gewählt; klatschen, klatschte, hat geklatscht; ansehen, sieht an, sah an, hat angesehen; leise. F: «klatschen» = applaudire, also spettegolare; «wählen» = eleggere, scegliere, fare un numero.
- Notes: «die einen ..., die anderen»; the age in one word («der Achtjährige»); «auf die Schuhe schauen»; «der Elternsprecher», «der Klassensprecher».
- Culture: the Elternabend, the evening for all the parents of a class, once or twice a year, with the election of two speakers whom nobody envies.
- Refs: Fondamenti 79 («sobald», «bis», «seitdem»), 83 («bevor», pluperfect), 88 («gestohlen worden»), 53 (adjective as a noun), 64 (Präteritum); 5 (tenses of a story).

### 11 · B2 · portrait · 17 lines · ~224 words · Wo ist das Meer? (Dov'è il mare?)
- Scene (text, a radio portrait of the Wadden Sea): «Zweimal am Tag verschwindet an der deutschen Nordseeküste das Meer.» «Zurück bleibt das Watt: grauer Meeresboden bis zum Horizont.» «Das Wattenmeer reicht von den Niederlanden über Deutschland bis nach Dänemark und gehört seit 2009 zum Welterbe der UNESCO.» «Bei Ebbe geht man mit einem Wattführer barfuß von der Küste auf eine Insel. Aber Vorsicht: Wer die Uhr vergisst, den holt die Flut.» «Die Halligen sind winzige Inseln. Bei Sturmflut heißt es dort „Land unter“, und nur noch die Häuser schauen aus dem Wasser.» On the beach: «Man mietet einen Strandkorb, isst ein Krabbenbrötchen und wartet auf den Sonnenuntergang.» «Mit einem Wort kommt man hier durch den ganzen Tag: „Moin!“» A tourist from Munich, with towel and rubber ring, stands before kilometres of mud and asks a fisherman.
- Voices: f, one voice.
- Last line: «„Moin! Wo ist denn hier das Meer?“ – „Das kommt um Viertel nach vier wieder.“»
- Grammar: explained: how compounds are built: read them from the end, the last noun gives the gender and the plural; the linking letters: nothing («der Strandkorb»), «-(e)n-» («der Sonnenuntergang», «das Krabbenbrötchen»), «-(e)s-» («der Meeresboden»), always «-s-» after «-ung», «-heit», «-keit», «-schaft», «-ion» («der Rettungsring»); they are no plurals and no genitives to work out: they are learnt with the word.
- Words: das Watt, -en; der Strandkorb, ¨-e; die Ebbe, -n; die Flut, -en; die Insel, -n; der Boden, ¨-; die Krabbe, -n; der Rettungsring, -e; verschwinden, verschwand, ist verschwunden; mieten, mietete, hat gemietet; barfuß, winzig. F: «die See» = il mare, «der See» = il lago; «das Watt» is also the unit of the light bulb.
- Notes: «Moin» at every hour; «Land unter» = also to be up to one's ears in work; «bei Ebbe», «bei Flut»; «wer ..., den ...».
- Culture: the Wadden Sea, World Heritage since 2009 with the Netherlands and Germany, Denmark's part since 2014; walks over the mud with a guide only.
- Refs: Fondamenti 5 (compounds), 89 («die Küste», «die Nordsee»), 82 («das Ufer», «das Schiff»), 33 («wer ...»), 52 («Viertel nach»); 4 (verbs of a portrait).

### 12 · B2 · dialogue · 18 lines · ~227 words · Textilfrei (Senza costume)
- Scene (the entrance of a sauna): the attendant and an Italian who has just come to live in Germany, in his swimming trunks. f: «Entschuldigung, mit nasser Badehose dürfen Sie hier nicht hinein.» m: «Und mit trockener?» f: «Auch nicht. Haben Sie das Schild am Eingang nicht gelesen? „Textilfreier Bereich“!» m: «Ich dachte, hier werden keine Kleider verkauft.» f: «Sie brauchen nur ein frisch gewaschenes Handtuch. Das kommt unter Sie, aufs Holz.» m: «Und die schwitzenden Leute da drinnen reden nicht miteinander?» f: «Nein. Zehn Minuten schweigend sitzen, bei geschlossener Tür, dann unter die kalte Dusche.» m: «Kochend heiß und dann eiskalt? Wer hat denn das erfunden?» He gives in; then: «Eine letzte Frage: Grüßt man hier die Leute, die man kennt?» f: «Natürlich, ganz normal. Warum fragen Sie?»
- Voices: f opens, m ends.
- Last line: «Weil der singende Herr da hinten mein neuer Chef ist!»
- Grammar: explained: participles before the noun: the present one, infinitive + «-d» («schwitzend» = che suda; recalled from Fondamenti 61) for what is going on, the past one («gewaschen», «geschlossen») for what is done; both take the adjective's ending, and an adverb before them has none («ein frisch gewaschenes Handtuch»); the present participle also says how («schweigend sitzen», «kochend heiß»). Later: whole phrases before the noun (51).
- Words: das Handtuch, ¨-er; die Badehose, -n; der Eingang, ¨-e; das Holz, ¨-er; die Dusche, -n; schwitzen, schwitzte, hat geschwitzt; schweigen, schwieg, hat geschwiegen; erfinden, erfand, hat erfunden; nass, trocken. F: «das Holz» = legno, «der Wald» = bosco; «nass» = bagnato, no "naso".
- Notes: «-frei» after a noun = senza («textilfrei», «zuckerfrei», «autofrei»); «miteinander»; «eiskalt»; «da drinnen», «da hinten».
- Culture: in German saunas one sits naked on one's own towel, men and women together as a rule, and speaks little.
- Refs: Fondamenti 61 («eine tanzende Maschine»), 40, 50 (adjective endings), 32 («dürfen»), 72 («der Erfinder»), 95 («der Chef»); 9 («schwitzen»).

### 13 · B2 · tale · 18 lines · ~230 words · Eulen und Meerkatzen (Gufi e scimmie)
- Scene (text, a prank of Till Eulenspiegel, told as a legend): «Till Eulenspiegel soll um 1300 in Kneitlingen geboren sein.» «1350 soll er in Mölln gestorben sein, und noch heute will ihn fast jede Stadt im Norden gekannt haben.» «In Braunschweig soll er einmal bei einem Bäcker gearbeitet haben.» One evening he asks: «„Meister, was soll ich heute Nacht backen?“» The baker, annoyed at such a question: «„Eulen und Meerkatzen!“» «Eulenspiegel tat immer genau das, was man ihm sagte.» In the morning the bakery was full of owls and monkeys of bread dough. The baker shouted and wanted the money for the dough; Eulenspiegel paid, carried everything to the church of St Nicholas, for the next day was the saint's day, and sold every piece for much more than he had paid. «Als der Bäcker davon hörte, lief er los: Jetzt wollte er auch noch Geld für das Holz haben.»
- Voices: m, one voice.
- Last line: «Aber da war Eulenspiegel schon längst über alle Berge.»
- Grammar: explained: hearsay with a modal and the perfect infinitive: «sollen» + «gestorben sein», «gearbeitet haben» = si dice che sia morto, pare che abbia lavorato (completes Fondamenti 87); «wollen» + «gekannt haben» = sostiene di aver conosciuto; the perfect infinitive is participle + «haben» or «sein» at the end. Recalled: «was soll ich ...?»; «alles, was», «das, was». Later: guessing with «müssen», «dürfte» (38).
- Words: die Eule, -n; die Meerkatze, -n; der Teig, -e; der Bäcker, -; der Meister, -; der Streich, -e; backen, backte, hat gebacken; verkaufen, verkaufte, hat verkauft; tun, tat, hat getan; längst. F: «die Meerkatze» is a monkey, no sea cat.
- Notes: «über alle Berge sein»; to take a word literally, the whole of Eulenspiegel's humour; «einem einen Streich spielen»; «auch noch».
- Culture: the book of his pranks was printed in Strasbourg about 1510; whether he ever lived is not certain; the Italian Bertoldo is a distant cousin.
- Refs: Fondamenti 87 («sollen»), 88 («sollen»), 31, 34 («dass», «alles, was»), 83 («backen»), 65 («wollte»); 5 (tenses of a story).

### 14 · B2 · revision · Wiederholung (Ripasso)
- Sections: 1 prefixes with two lives (table: stress on the prefix, stress on the verb, the three forms, Italian, examples of 8); 2 «während» twice, «solange» and «bis», «kaum ..., da», «ehe» (table, examples of 10); 3 compounds: reading from the end, the linking letters (table, examples of 11); 4 participles before the noun (table: present, past, ending, adverb, examples of 12); 5 hearsay: «sollen» and «wollen» with the present and with the perfect infinitive (table, examples of 13); 6 the «ziehen» family (list).
- Practice: five + five on the week.
- Refs: 8–13; Fondamenti 61, 79, 87.

## Week 3

### 15 · B2 · announcements · 18 lines · ~238 words · Störungen im Betriebsablauf (Anomalie nel servizio)
- Scene (the loudspeaker of a long-distance train from Hamburg to Frankfurt; one voice, the guard, more and more honest from station to station): «Meine Damen und Herren, wegen einer Störung im Betriebsablauf haben wir zurzeit acht Minuten Verspätung.» «Aufgrund eines langsamen Güterzugs vor uns sind es jetzt fünfzehn.» «Während der Fahrt bleibt das Bordbistro leider geschlossen: Der Kaffee ist in Hamburg geblieben.» «Trotz der Verspätung erreichen Sie in Hannover alle Anschlüsse. Fast alle.» «Statt des Zuges nach Bremen nehmen Sie bitte den Bus. Oder ein Buch.» «Innerhalb der nächsten Stunde sage ich Ihnen, warum wir stehen. Sobald ich es selbst weiß.» After Göttingen something begins to go right: «Dank unseres Lokführers, der heute Abend noch nach Hause möchte, fahren wir jetzt sehr, sehr schnell.»
- Voices: m, one voice.
- Last line: «Meine Damen und Herren, wir erreichen Kassel drei Minuten zu früh. Dafür bitten wir um Entschuldigung.»
- Grammar: explained: the prepositions with the genitive: «wegen» = a causa di, «trotz» = nonostante, «während» = durante, «statt» (recalled) = invece di, «aufgrund» = a causa di (written), «innerhalb» and «außerhalb» = entro, fuori da, «dank» = grazie a; «während» the preposition and «während» the conjunction (10) side by side; «wegen» with the dative is heard every day (later: 58, 62).
- Words: die Störung, -en; die Verspätung, -en; der Anschluss, ¨-e; der Güterzug, ¨-e; der Lokführer, -; die Fahrt, -en; die Entschuldigung, -en; erreichen, erreichte, hat erreicht; stehen, stand, hat gestanden; zurzeit. F: «der Betrieb» = azienda, servizio, attività; «der Ablauf» = svolgimento.
- Notes: «der Betriebsablauf», a word that every traveller knows by heart; «zurzeit» in one word; «dafür» = di questo; «bitten um» + accusative.
- Culture: the announcements of the railway; in its statistics a train is on time as long as it is less than six minutes late (checked: 5 minutes 59 seconds at most).
- Refs: Fondamenti 47, 48 (genitive), 92 («statt»), 79 («sobald»), 61 («Büro ist geschlossen»), 80 («bitten um»); 10 («während»), 9 («der Zug»).

### 16 · B2 · word · 18 lines · ~241 words · Es geht um die Wurst (Ci si gioca tutto)
- Scene (a village fair; a story in the Präteritum): «Beim Dorffest ging es um die Wurst, und zwar um die beste Bratwurst des Jahres.» Two butchers in the final, Herr Huber and Frau Kolb; the prize is a sausage two metres long; the judge is the mayor (f). «Jeder im Dorf gab seinen Senf dazu, manche sogar mit dem Löffel.» «Den Vegetariern war das Ganze natürlich Wurst.» «Herr Huber fand wie immer ein Haar in der Suppe und spielte die beleidigte Leberwurst.» «Frau Kolb ließ sich die Butter nicht vom Brot nehmen.» «„Da haben wir den Salat!“, rief jemand, als es zu regnen begann.» «In diesen sauren Apfel musste die Bürgermeisterin beißen: Beide Würste schmeckten genau gleich gut.» Two winners and only one prize.
- Voices: f, one voice.
- Last line: «„Alles hat ein Ende, nur die Wurst hat zwei“, sagte die Bürgermeisterin und schnitt den Preis in der Mitte durch. Jetzt waren es vier.»
- Grammar: the idioms of the table are the point: each one with its real sense, the image, and when it is said; the word in them is taken literally now and then, and the fun lies there. Recalled: «lassen» + dative + infinitive («sich nichts nehmen lassen»); «es geht um».
- Words: die Wurst, ¨-e; der Senf, -e; der Metzger, -; das Haar, -e; der Preis, -e; die Butter (no plural); beißen, biss, hat gebissen; durchschneiden, schnitt durch, hat durchgeschnitten; beleidigt, sauer. F: «der Preis» = prezzo and premio; «der Senf» = senape.
- Notes: «Das ist mir Wurst» = non me ne importa niente; «seinen Senf dazugeben»; «ein Haar in der Suppe finden»; «Da haben wir den Salat!»; «Alles in Butter» (completion); the butcher has a name for each region, «der Metzger», «der Fleischer», «der Schlachter»; the eighth note is the expression list.
- Culture: some 1,500 kinds of sausage are counted in Germany (checked with a source).
- Refs: Fondamenti 90 («es geht um»), 92 («der Salat»), 69 («lassen»), 79 («das Würstchen»), 96 («der Bürgermeister»); 1 («gehen»).

### 17 · B2 · dialogue · 19 lines · ~244 words · Da oben! (Lassù!)
- Scene (a garden, an old apple tree; a neighbour on a branch, the owner of the cat below): f: «Herr Lindner, was machen Sie denn da oben?» m: «Ich hole Ihre Katze herunter!» f: «Und wie sind Sie hinaufgekommen, ohne Leiter?» m: «Hinauf ging es ganz leicht. Aber jetzt komme ich nicht mehr hinunter.» f: «Kommen Sie langsam herunter, einen Fuß nach dem anderen!» m: «Von hier oben sieht das alles viel höher aus.» f: «Soll ich zu Ihnen hinaufklettern?» m: «Nein, bitte nicht! Werfen Sie mir lieber mein Handy herauf.» f: «Ich rufe die Feuerwehr an, die holt Sie runter.» m: «Die Feuerwehr? Wegen einer Katze?» f: «Nein, wegen eines Nachbarn!» m: «Und wer holt die Katze?»
- Voices: f opens, f ends.
- Last line: «Die ist schon längst unten. Sie sitzt neben mir und schaut zu Ihnen hinauf.»
- Grammar: explained: «her-» = towards the one who speaks, «hin-» = away from him: she says «Kommen Sie herunter!», he says «Ich komme nicht hinunter»; hinauf / herauf, hinunter / herunter, hinein / herein, hinaus / heraus; in speech all become «rauf», «runter», «rein», «raus»; where one is («oben», «unten», «drinnen», «draußen»), where to («nach oben»), where from («von oben»); Italian has only su, giù, dentro, fuori.
- Words: die Leiter, -n; der Ast, ¨-e; das Handy, -s; die Feuerwehr, -en; der Nachbar, -n; klettern, kletterte, ist geklettert; werfen, wirft, warf, hat geworfen; herunterholen, holte herunter, hat heruntergeholt; oben, unten. F: «die Leiter» = scala a pioli, «die Treppe» = scale; «der Leiter» = il capo.
- Notes: «Herein!» to a knock at the door; «Raus!»; «einen Fuß nach dem anderen»; «wegen eines Nachbarn» (15 and the weak noun).
- Culture: none.
- Refs: Fondamenti 43 («die Treppe hinaufgegangen»), 11 («Komm her!»), 41 (where, where to), 58 («hinuntergetragen»), 29 («unten»); 15 («wegen»).

### 18 · B2 · portrait · 18 lines · ~248 words · Leipzig (Lipsia)
- Scene (text, a radio portrait): «Berühmt wurde Leipzig durch seine Messe: Schon vor mehr als fünfhundert Jahren verkauften hier Kaufleute aus halb Europa ihre Waren.» «Im Frühling kommen die Bücher: Dann ist Buchmesse, und überall wird vorgelesen.» «Gegründet wurde der Thomanerchor schon 1212.» «Siebenundzwanzig Jahre lang war Johann Sebastian Bach sein Kantor.» «Studiert hat in Leipzig auch der junge Goethe.» «In Auerbachs Keller lässt er im „Faust“ ein paar Studenten trinken: Das Lokal gibt es heute noch.» «„Klein-Paris“ nannte er die Stadt.» «Im Herbst 1989 gingen hier jeden Montag Tausende mit Kerzen in der Hand auf die Straße.» «Gegessen wurden in Leipzig früher Lerchen, Hunderttausende im Jahr.» «1876 wurde die Jagd verboten. Da hatten die Bäcker eine Idee.»
- Voices: m, one voice.
- Last line: «Seitdem ist die „Leipziger Lerche“ aus Marzipan. Den echten Lerchen ist das auch lieber.»
- Grammar: explained: the first place of the sentence as a spotlight: anything can stand there, the subject moves behind the verb, and what comes first is what the sentence is about: a time («Im Frühling kommen ...»), a place, an object, a dative («Den echten Lerchen ist das lieber»), even a participle or an adjective («Gegründet wurde ...», «Berühmt wurde ...»); one element only, and Italian does with è ... che or with the voice what German does with the place.
- Words: die Messe, -n; die Ware, -n; der Kaufmann, die Kaufleute; der Chor, ¨-e; der Keller, -; die Kerze, -n; die Lerche, -n; die Jagd, -en; vorlesen, liest vor, las vor, hat vorgelesen; nennen, nannte, hat genannt. F: «die Messe» = fiera, and also messa; «der Keller» = cantina.
- Notes: «ein paar» and «ein Paar»; «Den Lerchen ist das lieber»; «auf die Straße gehen» = manifestare; «der Kaufmann, die Kaufleute».
- Culture: the Thomanerchor, by tradition of 1212; Bach cantor at St Thomas 1723–1750; Goethe a student there 1765–1768, and «Mein Leipzig lob' ich mir! Es ist ein klein Paris» in „Faust“; the peaceful Mondays of 1989 in one neutral sentence; checked with a source: the ban on lark hunting in Saxony in 1876, the pastry born of it, and the number of larks («Hunderttausende im Jahr»).
- Refs: Fondamenti 12, 25 (the verb second), 59 (a clause first), 82 («der Dichter»), 85, 87 (passive), 62 («lieber»); 4 (verbs of a portrait).

### 19 · B2 · instructions · 19 lines · ~252 words · Bedienungsanleitung (Istruzioni per l'uso)
- Scene (text, the manual of a new device, in the tone of the trade): «Herzlichen Glückwunsch zu Ihrem neuen Modell!» «Bitte lesen Sie diese Anleitung, solange Sie noch Zeit dazu haben.» «Das Modell wiegt etwa dreieinhalb Kilo und lässt sich leicht tragen.» «Es ist nur bei siebenunddreißig Grad waschbar.» «Der Ton ist nicht regulierbar, und ausschalten lässt sich das Modell leider auch nicht.» «Alle drei Stunden ist es oben zu füllen und unten zu leeren.» «Nachts ist mit mehreren Alarmen zu rechnen.» «Der Grund für den Alarm ist nicht immer erkennbar.» «Ersatzteile sind nicht lieferbar, ein Umtausch ist nicht möglich.» «Nach etwa einem Jahr läuft es von allein, meistens in die falsche Richtung.» The guarantee: none, but it lasts for life.
- Voices: f, one voice.
- Last line: «Alles Gute für Sie und Ihre kleine Tochter wünscht Ihnen Ihre Hebamme.»
- Grammar: explained: three ways to say a passive without «werden»: «sein» + «zu» + infinitive = si deve or si può fare, è da fare («ist zu füllen»), «sich lassen» + infinitive = si può, si lascia («lässt sich tragen»; recalled from Fondamenti 91), adjectives in «-bar» = Italian -bile («waschbar», «erkennbar», «lieferbar»); the same sense side by side: «Das kann man waschen», «Das kann gewaschen werden», «Das lässt sich waschen», «Das ist waschbar».
- Words: das Gerät, -e; der Ton, ¨-e; der Alarm, -e; der Grund, ¨-e; das Ersatzteil, -e; die Hebamme, -n; wiegen, wog, hat gewogen; füllen, füllte, hat gefüllt; leeren, leerte, hat geleert; rechnen mit, rechnete, hat gerechnet. F: «der Alarm» = allarme; «rechnen mit» = aspettarsi; «der Ton» = suono, tono.
- Notes: «laufen» = camminare and funzionare («von allein laufen»), the pun before the end; «der Umtausch»; «alle drei Stunden» = ogni tre ore; «unbezahlbar» = impagabile.
- Culture: none.
- Refs: Fondamenti 91 («sich lassen»), 90 (passive with a modal), 85 («füllen»), 78 («dreieinhalb»), 61 (the machine and its instructions); 3 («die Anleitung»), 10 («solange»).

### 20 · B2 · dialogue · 20 lines · ~255 words · Sag es ihr nicht! (Non dirglielo!)
- Scene (the phone, brother and sister, three days before their mother's sixtieth birthday, a surprise party): f: «Hast du Mama etwas von der Feier erzählt?» m: «Ich? Nein! Ich habe es nur Papa erzählt.» f: «Und Papa hat es ihr verraten!» m: «Nein, er hat es gestern aus Versehen dem Nachbarn gesagt.» f: «Und der hat es ihr dann an der Mülltonne erzählt?» m: «Schlimmer: Er hat ihr die Einladung gezeigt.» f: «Warum hast du sie ihm denn gegeben?» m: «Ich habe sie ihm nicht gegeben, ich habe sie ihm in den Briefkasten geworfen.» f: «Weißt du, ob es ihr noch jemand gesagt hat?» m: «Tante Gerda hat ihr gestern Abend am Telefon gratuliert. Drei Tage zu früh.» f: «Dann sagen wir einfach gar nichts mehr, und sie wird sich trotzdem freuen.»
- Voices: f opens, m ends.
- Last line: «Zu spät. Sie hat mir gerade geschrieben, dass sie lieber Schokoladenkuchen möchte.»
- Grammar: explained: the order in the middle of the sentence: pronouns first, right behind the verb, accusative before dative («Ich habe es ihr gesagt»: the reverse of glielo); a pronoun before a noun («Er hat ihr die Einladung gezeigt»); of two nouns the person before the thing as a rule; then time, cause, manner, place («gestern aus Versehen», «gestern Abend am Telefon»); in a clause the pronoun comes even before the subject noun («ob es ihr jemand gesagt hat»).
- Words: die Feier, -n; die Einladung, -en; die Überraschung, -en; der Briefkasten, ¨-; das Versehen, -; verraten, verrät, verriet, hat verraten; erzählen, erzählte, hat erzählt; zeigen, zeigte, hat gezeigt; gratulieren, gratulierte, hat gratuliert; schlimm. F: «gratulieren» + dative = fare gli auguri; «verraten» = tradire, svelare.
- Notes: «aus Versehen» = per sbaglio; «verraten» and «der Verräter»; «noch jemand»; to congratulate before the day brings bad luck, many Germans say.
- Culture: birthday wishes are never given before the day.
- Refs: Fondamenti 37, 38, 39 (two pronouns, dative before accusative), 44 (indirect question), 78 (dative), 62 («lieber»); 17 («der Nachbar»).

### 21 · B2 · revision · Wiederholung (Ripasso)
- Sections: 1 the prepositions with the genitive (table: German, Italian, example of 15), «während» twice; 2 «hin-» and «her-» (table: where the speaker is, the movement, written form, spoken form, examples of 17); 3 the first place (table: what stands first, example of 18, what the sentence is about); 4 the passive without «werden» (table: the same sense in four ways, examples of 19); 5 the order in the middle (table: verb, pronouns, time, cause, manner, place, what is new, examples of 20); 6 the expressions of the table (list with the sentences of 16).
- Practice: five + five on the week.
- Refs: 15–20; Fondamenti 37–39, 47–49, 91.

## Week 4

### 22 · B2 · dialogue · 20 lines · ~262 words · Gestern nicht! (Ieri no!)
- Scene (a front garden; a neighbour with a ball in her hand, a boy of nine who never lies): f: «Hast du gestern mit deinem roten Ball mein Fenster kaputt gemacht?» m: «Nein, gestern nicht.» f: «Wann denn dann?» m: «Nicht gestern, sondern vorgestern.» f: «Aber mit diesem Ball hier!» m: «Nein, nicht mit dem roten. Mit dem blauen.» f: «Du hast ihn also gegen das Fenster geschossen.» m: «Nicht geschossen. Geworfen!» f: «Warst du allein?» m: «Nicht ganz. Auch mein Bruder war dabei, aber nur ich habe geworfen.» f: «Und warum hast du mir das nicht sofort gesagt?» m: «Sie haben mich nicht gefragt.» f: «Nicht einmal deine Mutter weiß es?» m: «Doch. Sogar Oma weiß es.» f: «Na gut, du bist wenigstens ehrlich. Es ist ja nur ein Fenster.»
- Voices: f opens, m ends.
- Last line: «Nein, nicht eins. Zwei!»
- Grammar: explained: the place of «nicht»: at the end when it denies the whole sentence, but before the participle, the infinitive, the prefix, the adjective after «sein» and the complement the verb needs («Sie haben mich nicht gefragt»); right before one word when it denies only that one, with «sondern» to correct it («nicht gestern, sondern vorgestern»); «nur», «auch», «sogar», «nicht einmal» stand before the word they aim at, and move the meaning with them («nur ich habe geworfen», «ich habe nur geworfen»); Italian non stays always before the verb.
- Words: der Ball, ¨-e; das Fenster, -; der Bruder, ¨-; die Wahrheit, -en; schießen, schoss, hat geschossen; werfen, wirft, warf, hat geworfen; lügen, log, hat gelogen; ehrlich, vorgestern, sogar. F: «sogar» = perfino; «nicht einmal» = nemmeno, and also "non una volta".
- Notes: «Wann denn dann?»; «Doch» after a negative question; «dabei sein»; «wenigstens».
- Culture: none.
- Refs: Fondamenti 5, 9 («nicht», «kein»), 30 («nicht ..., sondern»), 19 («doch»), 94 («schießen»); 17 («werfen»), 2 («nicht nur ..., sondern auch»).

### 23 · B2 · word · 20 lines · ~266 words · Kopf hoch! (Su con la vita!)
- Scene (a house with a cellar; a story in the Präteritum): «Frau Engel hatte es sich in den Kopf gesetzt, im Keller etwas zu holen.» Down there she did not know any more what. She went up again, and in the kitchen «fiel es ihr wieder ein». Down again: gone. «Den ganzen Vormittag zerbrach sie sich den Kopf.» «„Kopf hoch!“, sagte ihr Mann. „Es fällt dir schon wieder ein.“» «Sie war nicht auf den Kopf gefallen: Sie schrieb es auf einen Zettel.» «Den Zettel ließ sie auf dem Küchentisch liegen.» «Wer es nicht im Kopf hat, der hat es in den Beinen, sagt man.» «Beim vierten Mal stellte sie den ganzen Keller auf den Kopf.» Her husband «schüttelte den Kopf»; her head «rauchte». Then, at the very back of the shelf, she put her hand on it.
- Voices: f, one voice.
- Last line: «Es war ein Buch: „Ein gutes Gedächtnis in dreißig Tagen“.»
- Grammar: explained: the person in the dative with the body and what goes on in it, where Italian has mi, gli, le: «Mir raucht der Kopf», «Er wäscht ihr den Kopf», «Sie zerbricht sich den Kopf»; «einfallen» + dative = venire in mente, the thing is the subject; the prefix «zer-» = in pieces («zerbrechen», «zerreißen», «zerschneiden»). The idioms are the point.
- Words: der Kopf, ¨-e; das Gedächtnis, -se; der Zettel, -; das Bein, -e; der Keller, -; einfallen, fällt ein, fiel ein, ist eingefallen; zerbrechen, zerbricht, zerbrach, hat zerbrochen; schütteln, schüttelte, hat geschüttelt; auf den Kopf stellen, stellte, hat gestellt. F: «der Kopf» is no "coppa", that is «der Pokal»; «der Zettel» = foglietto.
- Notes: «nicht auf den Kopf gefallen sein»; «jemandem den Kopf waschen»; «etwas auf den Kopf stellen»; the proverb of the head and the legs = chi non ha testa ha gambe; the eighth note is the expression list.
- Culture: none.
- Refs: Fondamenti 78 («Mir tut der Rücken weh», «der Kopf»), 62 (reflexive in the dative), 44 («der Zettel»); 18 («der Keller»), 13 (tenses of a story).

### 24 · B2 · dialogue · 20 lines · ~269 words · Im Ruhebereich (Nella carrozza silenziosa)
- Scene (a train, the quiet carriage; a lady with a book, a man with a telephone at his ear): f: «Entschuldigen Sie, darf ich Sie kurz stören?» m: «Moment, Schatz, hier will jemand etwas ... Bitte?» f: «Ich wollte eigentlich nur in Ruhe lesen.» m: «Das verstehe ich gut! Dieses Gerede überall ist ja nicht auszuhalten.» f: «Nicht wahr? Vor allem das Telefonieren.» m: «Das Telefonieren, das Essen, das ewige Husten! Gestern hat einer zwei Stunden lang mit seiner Frau gesprochen.» f: «Haben Sie überhaupt gesehen, in welchem Wagen wir sitzen?» m: «Natürlich! Ich sitze immer hier, wegen der Stille.» f: «Dann lesen Sie doch ruhig einmal das Schild da oben.» m: «„Ruhebereich. Bitte nicht telefonieren.“» f: «Das wird wohl einen Grund haben.»
- Voices: f opens, m ends.
- Last line: «Sehen Sie! Genau das erkläre ich meiner Frau seit einer Stunde!»
- Grammar: explained: nouns from verbs: the infinitive with a capital, neuter, no plural («das Telefonieren», «beim Lesen», «zum Lesen»), and «das Ge-...-e» for a noise or a thing that goes on too long («das Gerede», and without «-e» «das Gelächter»); the little words «eigentlich» = in realtà, a dire il vero, «überhaupt» in a question = ma, «ruhig» with an order = pure, «wohl» = immagino, sarà; recalled: «nicht auszuhalten» («sein» + «zu», 19).
- Words: der Wagen, -; das Gerede (no plural); die Ruhe (no plural); der Grund, ¨-e; das Buch, ¨-er; stören, störte, hat gestört; aushalten, hält aus, hielt aus, hat ausgehalten; husten, hustete, hat gehustet; erklären, erklärte, hat erklärt; ruhig. F: «stören» = disturbare; «ruhig» = tranquillo, and pure in an order.
- Notes: «Nicht wahr?»; «Schatz»; «vor allem»; «Das wird wohl einen Grund haben» (the guess with «werden»: one sentence, later 38).
- Culture: long-distance trains have carriages marked «Ruhebereich», where one neither telephones nor talks loudly.
- Refs: Fondamenti 78 («beim Sitzen»), 93 («überhaupt»), 97 (little words), 32 («verboten»); 15 («wegen»), 19 («sein» + «zu»).

### 25 · B2 · portrait · 20 lines · ~272 words · Ein kleiner Brauner (Un piccolo bruno)
- Scene (a coffeehouse in Vienna; a story in the Präteritum): «Herr Brandt aus Bremen, sechzig Jahre alt, bestellte einfach einen Kaffee.» «„Einen Kaffee haben wir nicht, der Herr“, sagte der Ober. „Wir haben einen kleinen Braunen, einen großen Braunen, eine Melange und einen Einspänner.“» The glass of water on the silver tray, the newspapers in their wooden holders, nobody in a hurry: «Hier durfte man so lange sitzen, wie man wollte.» «Beim zweiten Kaffee war Herr Brandt schon „der Herr Doktor“.» «Zum Apfelstrudel kam „der Herr Professor“, und das Allerbeste: „Noch ein Schlagobers, Herr Hofrat?“» «Ein älterer Herr am Nebentisch lächelte.» «„Ein Titel kostet hier nichts“, erklärte er. „Man muss nur möglichst oft bestellen.“» The bill: fourteen euros eighty.
- Voices: m, one voice.
- Last line: «Herr Brandt gab ihm fünfzehn Euro und wartete auf die zwanzig Cent. „Auf Wiederschauen, junger Mann“, sagte der Ober.»
- Grammar: explained: comparatives that compare nothing: «ein älterer Herr» = un signore di una certa età (younger than «ein alter Herr»), «eine längere Pause» = una pausa piuttosto lunga; «möglichst» + adverb = il più ... possibile («möglichst langsam»); superlatives raised with «aller-» («das Allerbeste») and «höchst»; the third person of old courtesy («der Herr»). Recalled: Austrian words are standard German of Austria.
- Words: der Ober, -; die Melange, -n; das Tablett, -s; die Rechnung, -en; der Hofrat, ¨-e; der Titel, -; das Schlagobers (no plural); bestellen, bestellte, hat bestellt; zahlen, zahlte, hat gezahlt; möglichst. F: «der Ober» = cameriere (called with «Herr Ober!»); «der Kellner» = cameriere, no "cantiniere".
- Notes: «ein kleiner Brauner», with its adjective as a noun; «der Sessel» in Austria is the plain chair; «Auf Wiederschauen» and «Servus»; «das Trinkgeld», the tip, five to ten per cent.
- Culture: the culture of the Viennese coffeehouse has been on Austria's list of intangible heritage since 2011; titles are dear to the Viennese.
- Refs: Fondamenti 67, 92 (Vienna, Austrian words), 57, 62 (comparative, superlative), 53, 69 (adjective as a noun); 13 (Präteritum), 18 (portraits).

### 26 · B2 · notices · 20 lines · ~276 words · Am Schwarzen Brett (In bacheca)
- Scene (the notice board of a supermarket, five notes one after the other): 1 (f) «Nette Wohngemeinschaft sucht Mitbewohner. Wir bieten: Freundlichkeit und viel Platz im Kühlschrank. Wir erwarten: Sauberkeit, Pünktlichkeit, keine Haustiere, keine Musik.» 2 (m) «Regenschirm verloren, dunkelblau, kleine Beschädigung am Griff. Hohe Belohnung! Das Ding ist hässlich, aber eine Erinnerung an meinen Großvater.» 3 (f) «Zu verschenken: Sammlung von zweihundert Kaffeetassen, in gutem Zustand. Grund: Heirat.» 4 (m) «Schlagzeug zu verkaufen, kaum gebraucht, wegen Schwierigkeiten mit der Nachbarschaft. Preis: hundert Euro, Verhandlung möglich.» Then the fifth note, in thick red pencil.
- Voices: f and m, one letter for each note; f ends.
- Last line: «Kaufe Schlagzeug, zahle jeden Preis! Die Nachbarn aus dem dritten Stock.»
- Grammar: explained: suffixes decide the gender: «-ung», «-heit», «-keit», «-schaft», «-ion», «-tät» always feminine, plural in «-en»; «-chen», «-lein» and «-um» neuter; «-ling», «-ismus» masculine; «-nis» neuter or feminine; what each makes («sauber», «die Sauberkeit»; «sammeln», «die Sammlung»); the style of a notice: no article, no subject («Suche ...»), «zu verkaufen», the adjective with no article before it («in gutem Zustand»).
- Words: die Wohngemeinschaft, -en; die Belohnung, -en; der Griff, -e; der Zustand, ¨-e; das Schlagzeug, -e; die Schwierigkeit, -en; verkaufen, verkaufte, hat verkauft; verschenken, verschenkte, hat verschenkt; sammeln, sammelte, hat gesammelt; hässlich. F: «das Brett» = asse, tavola; «die Nachbarschaft» = vicinato.
- Notes: «das Schwarze Brett»; «sich melden» = farsi vivo; «zu verschenken» = regalasi (19); «Verhandlungssache», «VB» on real notices.
- Culture: none.
- Refs: Fondamenti 50 (adjective with no article), 52 (suffixes in a note), 5 («-ung»), 18 (a notice), 10 («das Sofa»); 19 («sein» + «zu»), 11 (linking «-s-» after «-ung»), 2 («erwarten»).

### 27 · B2 · dialogue · 20 lines · ~280 words · Halbe-halbe (Metà e metà)
- Scene (a kitchen, a couple with a pencil and a sheet of paper): m: «Ich finde, wir teilen die Hausarbeit sehr gerecht. Halbe-halbe!» f: «Die Hälfte? Du machst höchstens ein Viertel.» m: «Ein Viertel? Ich koche doch jeden zweiten Tag!» f: «Du kochst eine halbe Stunde, und ich putze danach anderthalb Stunden die Küche.» m: «Dann eben ein Drittel.» f: «Rund achtzig Prozent der Wäsche wasche ich.» m: «Dafür bringe ich hundert Prozent des Mülls hinunter.» f: «Einmal pro Woche! Ich gehe dreimal so oft einkaufen wie du.» m: «Und ich fahre doppelt so weit zur Arbeit.» f: «Das ist keine Hausarbeit.» m: «Je länger wir rechnen, desto weniger mache ich.» f: «Endlich verstehen wir uns.» m: «Kaufen wir einen Roboter! Dann macht jeder ein Drittel: du, ich und er.»
- Voices: m opens, f ends.
- Last line: «Einverstanden. Und welches Drittel putzt dann den Roboter?»
- Grammar: explained: fractions in «-tel» («ein Drittel», «ein Viertel», «zwei Drittel», neuter), «die Hälfte», «halb» as an adjective («eine halbe Stunde»), «anderthalb» (recalled); «Prozent» with the genitive («achtzig Prozent der Wäsche») and its verb; «doppelt so ... wie», «dreimal so ... wie»; about: «rund», «etwa», «knapp» (a little less), «gut» (a little more), «höchstens», «mindestens»; «jeden zweiten Tag» = un giorno sì e uno no.
- Words: die Hälfte, -n; das Drittel, -; das Viertel, -; das Prozent, -e; die Hausarbeit, -en; der Roboter, -; teilen, teilte, hat geteilt; rechnen, rechnete, hat gerechnet; gerecht, einverstanden. F: «rund» = tondo and circa; «knapp» = scarso, appena.
- Notes: «halbe-halbe machen»; «Endlich verstehen wir uns»; «dafür» = in compenso; «pro Woche».
- Culture: none.
- Refs: Fondamenti 78 («dreieinhalb», «anderthalb»), 58, 60 («so ... wie»), 97 («je ... desto»), 91 («die Hälfte»), 30 (household); 20 (order in the middle).

### 28 · B2 · revision · Wiederholung (Ripasso)
- Sections: 1 «nicht», «nur», «auch», «sogar», «nicht einmal» (table: what is denied, where the word stands, example of 22); 2 the person in the dative (table: German, Italian, examples of 23); 3 nouns from verbs, «eigentlich», «überhaupt», «ruhig», «wohl» (table: word, what it adds, Italian, example of 24); 4 «ein älterer Herr», «möglichst», «aller-» (table, examples of 25); 5 suffixes and genders (table: suffix, gender, plural, example of 26); 6 fractions, percentages, times (table, examples of 27); 7 the «Kopf» family (list).
- Practice: five + five on the week.
- Refs: 22–27; Fondamenti 57, 62, 78.

## Week 5

### 29 · B2 · news · 20 lines · ~286 words · Ein Wildschwein im Rathaus (Un cinghiale in municipio)
- Scene (local radio news from an invented small town, Kleinwinkel, read with a perfectly straight face): «In Kleinwinkel hat ein Wildschwein die Nacht im Rathaus verbracht.» «Eine Mitarbeiterin berichtet, das Tier sei gegen sieben Uhr durch den Haupteingang gekommen und habe sich ganz ruhig verhalten.» «Es sei die Treppe hinaufgegangen und habe vor Zimmer zwölf gewartet.» «Zwei Kollegen sagen, sie hätten zuerst an einen Scherz gedacht.» «Laut Polizei war niemand in Gefahr.» «Einem Zeugen zufolge fraß das Tier drei Formulare, darunter ein ausgefülltes.» «Der Bürgermeister erklärt, er habe erst beim Frühstück davon erfahren.» «Man werde nun prüfen, ob die Tür nachts abgeschlossen werden könne.» The weather: dry. Sport: none.
- Voices: f, one voice.
- Last line: «Man habe das Tier leider wegschicken müssen, so die Stadt: Es habe keinen Termin gehabt.»
- Grammar: explained: the Konjunktiv I to use, no longer only to recognise: present («er habe», «sie sei», «es gebe», stem + «-e»), past («habe ... gewartet», «sei ... gekommen»: one past for all the pasts), future («werde ... prüfen»); where it looks like the indicative the Konjunktiv II takes over («sie hätten gedacht»); the source with «laut» + dative, «... zufolge» after its dative, «so die Stadt», where the verb stays in the indicative.
- Words: das Wildschwein, -e; der Zeuge, -n; der Scherz, -e; der Haupteingang, ¨-e; der Termin, -e; sich verhalten, verhielt sich, hat sich verhalten; erfahren, erfährt, erfuhr, hat erfahren; berichten, berichtete, hat berichtet; verbringen, verbrachte, hat verbracht; darunter. F: «der Termin» = appuntamento; «der Scherz» = scherzo, «der Witz» = barzelletta.
- Notes: «gegen sieben Uhr»; «erfahren» = venire a sapere, and «die Erfahrung»; «ein ausgefülltes» without its noun; «wegschicken müssen» with two infinitives.
- Culture: without an appointment nothing gets done in many German town halls.
- Refs: Fondamenti 96, 98 (Konjunktiv I), 90 («das Formular», «der Antrag»), 31 («der Termin»), 94 (two infinitives), 76 («ob»); 13 (hearsay), 12 (participle before the noun).

### 30 · B2 · word · 21 lines · ~290 words · Ich halte mich kurz (Sarò breve)
- Scene (a wedding dinner; a story in the Präteritum): «„Ich halte mich kurz“, sagte Onkel Herbert und holte achtzehn Seiten aus der Jacke.» «Ich halte eigentlich nicht viel von langen Reden», he began. «Das Brautpaar hielt sich unter dem Tisch an den Händen, der Bräutigam hielt sich außerdem an den Wein.» On page four «hielten wir ihn für fertig, aber er hielt nur an, um Luft zu holen». «Der Koch hielt die Suppe warm, dann das Fleisch, dann sich selbst mit Mühe wach.» «Die Kinder hielten es keine halbe Stunde aus.» «Meine Tante hielt mich auf dem Laufenden: „Seite elf!“» «Die Freude hielt sich in Grenzen.» «„Halten Sie durch!“, sagte der Kellner leise zu mir.» «Niemand hielt ihn auf.»
- Voices: m, one voice.
- Last line: «Eines muss man Onkel Herbert lassen: Er hat Wort gehalten. Kurz vor Mitternacht war er fertig.»
- Grammar: explained: «halten» and its prepositions: «halten für» + accusative = ritenere, prendere per, «halten von» + dative = pensare di, «sich halten an» + accusative = attenersi a; its family (anhalten, aushalten, durchhalten, aufhalten, sich unterhalten); «etwas warm halten». Recalled: «halt» the little word comes from it. The idioms are the point.
- Words: die Rede, -n; das Brautpaar, -e; der Bräutigam, -e; die Braut, ¨-e; die Grenze, -n; die Mühe, -n; halten, hält, hielt, hat gehalten; durchhalten, hält durch, hielt durch, hat durchgehalten; aufhalten, hält auf, hielt auf, hat aufgehalten; fertig. F: «halten» at a stop = fermarsi; «die Rede» = discorso.
- Notes: «sich kurz halten» against «kurz vor Mitternacht», the pun of the end; «Wort halten» and «sein Wort halten»; «eine Rede halten»; «auf dem Laufenden halten»; «Das muss man ihm lassen»; the eighth note is the expression list.
- Culture: none.
- Refs: Fondamenti 76 («anhalten»), 97 («halt»), 83 («heiraten»); 6 («die Luft anhalten»), 24 («aushalten»), 23 (idioms).

### 31 · B2 · story · 21 lines · ~293 words · Stille Post (Telefono senza fili)
- Scene (an office on a day when the telephone line crackles; a story in the Präteritum): the boss rings from the motorway: «„Frau Kern soll bitte die alten Akten in den Keller bringen, und zwar heute noch!“» Herr Albers tells Frau Noack «der Chef habe angerufen, Frau Kern solle etwas in den Keller bringen». «Sie fragte, was es denn sei und ob es eile.» «Er antwortete, die Leitung sei schlecht gewesen, aber es habe sehr wichtig geklungen.» Frau Noack tells the trainee; he asks «wie viele es seien», she tells him «er solle nicht so viel fragen». The trainee finds Frau Kern at last: «sie möge sich bitte beeilen, sie seien alt und dem Chef sehr lieb». «Frau Kern wunderte sich ein wenig und fragte nur, ob sie sie vorher noch gießen solle.»
- Voices: f, one voice.
- Last line: «Am Abend lagen die Akten noch im Büro. Im Keller standen die Kakteen des Chefs.»
- Grammar: explained: reported questions with «ob» or the question word («fragte, ob es eile», «fragte, was es sei»), the verb last and in the Konjunktiv I; reported orders with «sollen» («sie solle ... bringen») and wishes with «mögen» («sie möge sich beeilen»); what changes on the way: ich → er / sie, «heute» → «am selben Tag», «hier» → «dort»; no «dass», or «dass» with the verb last.
- Words: die Akte, -n; der Keller, -; die Leitung, -en; der Praktikant, -en; der Kaktus, die Kakteen; ausrichten, richtete aus, hat ausgerichtet; sich beeilen, beeilte sich, hat sich beeilt; gießen, goss, hat gegossen; klingen, klang, hat geklungen; dringend. F: «die Akte» = pratica, fascicolo; «die Leitung» = linea, conduttura, and direzione.
- Notes: «stille Post», the children's game; «jemandem etwas ausrichten»; «heute noch» = entro oggi; «jemandem lieb sein».
- Culture: none.
- Refs: Fondamenti 96 (Konjunktiv I), 44, 76 (indirect questions), 81 («der Kaktus»), 86 («die Akte» against «der Akt»), 88 («Er soll wiederkommen»); 29 (Konjunktiv I), 23 («der Keller»).

### 32 · B2 · portrait · 21 lines · ~296 words · Alles außer Hochdeutsch (Tutto, tranne il tedesco standard)
- Scene (text, a radio portrait of the Swabians and their capital Stuttgart): «„Wir können alles. Außer Hochdeutsch.“ Mit diesem Satz machte Baden-Württemberg jahrelang Werbung für sich selbst.» «Hier wurde das Auto groß: Aus Stuttgart kommen Daimler, Bosch und viele kleine Firmen, die kaum jemand kennt.» «Schaffen heißt hier nicht „es schaffen“, sondern arbeiten.» «An alles hängt man ein „-le“: Das Haus ist ein Häusle, auch mit zehn Zimmern, und der Garten ein Gärtle.» «Einmal in der Woche hängt an einer Tür das Schild „Kehrwoche“: Dann muss die Treppe blitzsauber sein.» «Wer steinreich ist, zeigt es nicht: Er trägt weiter seinen uralten Mantel.» The food: Spätzle, lentils, and Maultaschen, pockets of dough with meat. «Mönche, so die Legende, versteckten darin in der Fastenzeit das Fleisch, damit der liebe Gott es nicht sah.»
- Voices: f, one voice.
- Last line: «Der liebe Gott soll bis heute nichts gemerkt haben.»
- Grammar: explained: diminutives: «-chen» in the standard, «-lein» in tales and songs, «-le» in the south-west, «-erl» in Austria and Bavaria; always neuter, Umlaut where it can, plural unchanged («das Häuschen, -»); compounds that strengthen: «blitzsauber», «steinreich», «uralt», «nagelneu», «eiskalt», «stockdunkel»: stressed on both parts, no comparative.
- Words: die Werbung, -en; die Treppe, -n; der Garten, ¨-; das Häuschen, -; die Maultasche, -n; der Mönch, -e; kehren, kehrte, hat gekehrt; verstecken, versteckte, hat versteckt; merken, merkte, hat gemerkt; uralt, blitzsauber. F: «schaffen» = farcela, creare, and lavorare in the south; «merken» = accorgersi, «sich merken» = tenere a mente.
- Notes: «Hochdeutsch», the standard language, from the «high» south; «der liebe Gott»; «Werbung machen für»; «jahrelang».
- Culture: the slogan of Baden-Württemberg, from 1999; the Kehrwoche, the turn of cleaning stairs and pavement; the legend of the Maultaschen, a legend; checked with a source: the year of the slogan.
- Refs: Fondamenti 1 («das Brötchen»), 29, 100 («schaffen»), 64 («die Firma»), 48 (a house and its rules); 13 («sollen» + perfect infinitive), 26 («-chen»), 12 («eiskalt»).

### 33 · B2 · figure · 20 lines · ~299 words · Vier Wochen Urlaub (Quattro settimane di permesso)
- Scene (text, a radio feature on Bach at twenty): «Im Herbst 1705 bat der junge Organist Johann Sebastian Bach in Arnstadt um vier Wochen Urlaub.» «Er wolle nach Lübeck, sagte er, und dort den berühmten Dietrich Buxtehude hören.» «Lübeck lag rund vierhundert Kilometer weit weg. Bach ging, so heißt es, zu Fuß.» «Aus vier Wochen wurden vier Monate.» In February 1706 he stood before his superiors, and the minutes have been kept: «Wo er so lange gewesen sei, fragte man ihn, und warum er nicht um Erlaubnis gebeten habe.» «Er sei in Lübeck gewesen, antwortete Bach, um dort etwas über seine Kunst zu lernen.» «Er habe gehofft, sein Vertreter werde die Orgel so gut spielen, dass sich niemand beschweren müsse.» «Man warf ihm außerdem vor, er spiele seit der Reise so viele fremde Töne, dass die Gemeinde ganz verwirrt sei.»
- Voices: m, one voice.
- Last line: «Genau diese fremden Töne hört heute die ganze Welt.»
- Grammar: explained: a whole report in the Konjunktiv I: it goes on sentence after sentence with no «sagte er», because the form says that somebody else is speaking; the past of the report («sei gewesen», «habe gebeten») for what came before, the present for what is still true, «werde» for what was to come; the verb of saying may stand in the middle or at the end («sagte er», «antwortete Bach»); «so heißt es» = a quanto si dice.
- Words: der Urlaub, -e; die Erlaubnis, -se; die Orgel, -n; der Vertreter, -; die Gemeinde, -n; die Kunst, ¨-e; vorwerfen, wirft vor, warf vor, hat vorgeworfen; bitten um, bat, hat gebeten; hoffen, hoffte, hat gehofft; verwirrt, fremd. F: «die Gemeinde» = comune and parrocchia; «der Vertreter» = supplente, rappresentante; «fremd» = estraneo, straniero.
- Notes: «Aus vier Wochen wurden vier Monate» («werden aus», 4); «jemandem etwas vorwerfen» = rimproverare; «fremd» and «ausländisch»; «rund».
- Culture: Bach organist at Arnstadt 1703–1707; the journey to Lübeck in the autumn of 1705; the questioning recorded on 21 February 1706, which this text retells in its own words; checked with a source: the length of the stay (about four times the leave) and the reproach for the strange notes.
- Refs: Fondamenti 80 («bitten um», «sich beschweren»), 76 («der Urlaub»), 96 (Konjunktiv I), 13 (the choir); 18 (Bach in Leipzig), 29, 31 (Konjunktiv I), 27 («rund»).

### 34 · B2 · monologue · 21 lines · ~302 words · Der mit dem Apfel (Quello della mela)
- Scene (an old man in a tavern of the canton of Uri talks to a stranger; the legend of William Tell from underneath the apple): «Ich heiße Walter. Der mit dem Apfel, ja, das bin ich.» «Alle reden immer nur von meinem Vater. Der beste Schütze im ganzen Land, sagen sie. Und wer hat stillgehalten?» «Um ein Haar hätte er mich getroffen, das können Sie mir glauben.» «Beinahe wäre ich vor Angst umgefallen.» «Wäre ich an dem Morgen einen Zentimeter gewachsen, säße ich heute nicht hier.» «Er hätte mich wenigstens fragen können.» «Meine Mutter sagte bis zuletzt, dass er mich hätte fragen müssen.» «Man hätte ja auch einen Kürbis nehmen können. Aber nein, ein Apfel!» A new glass is brought. «Seitdem schenkt mir jeder Äpfel. Zum Geburtstag, zu Weihnachten, einfach so.»
- Voices: m, one voice.
- Last line: «Und wissen Sie, was das Schlimmste ist? Ich mag gar keine Äpfel.»
- Grammar: explained: what almost happened: «beinahe», «fast», «um ein Haar» + Konjunktiv II of the past («hätte ... getroffen» = per poco non mi colpiva, with no "non" in German); the reproach with a modal («Er hätte mich fragen können») and its place in a clause, the conjugated verb before the two infinitives («dass er mich hätte fragen müssen»); recalled: the sentence without «wenn»; «säße», «bliebe» (6).
- Words: der Apfel, ¨-; der Schütze, -n; der Pfeil, -e; das Haar, -e; der Kürbis, -se; treffen, trifft, traf, hat getroffen; umfallen, fällt um, fiel um, ist umgefallen; stillhalten, hält still, hielt still, hat stillgehalten; wachsen, wächst, wuchs, ist gewachsen; beinahe. F: «treffen» = colpire and incontrare; «der Schütze» = tiratore, and Sagittario.
- Notes: «das können Sie mir glauben»; «bis zuletzt»; «einfach so» = così, senza motivo; «Der mit dem Apfel» = quello della mela.
- Culture: Tell and the shot at the apple in Altdorf are a legend; Schiller made it a play in 1804.
- Refs: Fondamenti 94 (past of the unreal, «hätte abgeben müssen»), 95 (without «wenn»), 63 («der Kürbis»), 62, 71 (Switzerland); 6 (Konjunktiv II in one word), 16 («das Haar»), 30 («halten»).

### 35 · B2 · revision · Wiederholung (Ripasso)
- Sections: 1 the Konjunktiv I: forms (table: sein, haben, werden, the modals, gehen; where the Konjunktiv II takes over); 2 its three tenses (table: what was said, how it is reported, examples of 29 and 33); 3 reported questions, orders and wishes (table: direct, reported, examples of 31), and what changes on the way; 4 the sources: «laut», «zufolge», «so ...», «es heißt» (table); 5 the Konjunktiv II for what almost happened and for reproaches, with the place of the verbs (table, examples of 34); 6 diminutives and strengthening compounds (table, examples of 32); 7 the «halten» family (list).
- Practice: five + five on the week.
- Aside: half the course is done; the texts grow a little more, up to lesson 40, and then stay at that length.
- Refs: 29–34; Fondamenti 94, 96.

## Week 6

### 36 · B2 · satire · 21 lines · ~308 words · Sie oder du? (Lei o tu?)
- Scene (an office; a man confesses, in the Perfekt and the present): «Seit drei Jahren weiß ich nicht, ob ich meinen Kollegen Seidel duzen oder siezen soll.» «Auf der Weihnachtsfeier habe ich von ihm das Du angeboten bekommen, um halb zwölf, nach dem dritten Glühwein.» «Am nächsten Morgen hat er „Guten Morgen, Herr Wendt“ gesagt.» «Seitdem spreche ich ihn überhaupt nicht mehr an. Ich benutze das Passiv.» «„Wird noch Kaffee gewünscht?“, frage ich in der Küche.» «„Hier wird heute wohl lange gearbeitet!“» «„Ist das Fenster mit Absicht geöffnet worden?“» «„Man sieht sich!“, sage ich abends, denn mit „man“ geht es auch.» «Das gehört eigentlich verboten, ich weiß.» Seidel does the same: since last week he only writes notes. The trouble is the habit.
- Voices: m, one voice.
- Last line: «„Ist schon gegessen worden?“, habe ich gestern Abend meine Frau gefragt. Da hat sie mir das Sie angeboten.»
- Grammar: explained: the passive as a way round a person: «Wird noch Kaffee gewünscht?», «Ist schon gegessen worden?», «man»; the passive of the one who receives: «bekommen» (in speech «kriegen») + participle, where the dative of the active becomes the subject («Er bietet mir das Du an», «Ich bekomme das Du angeboten» = mi viene offerto il tu); «gehören» + participle, spoken = andrebbe («Das gehört verboten»).
- Words: das Du, -s; die Feier, -n; der Glühwein, -e; die Absicht, -en; die Anrede, -n; duzen, duzte, hat geduzt; siezen, siezte, hat gesiezt; anbieten, bot an, hat angeboten; ansprechen, spricht an, sprach an, hat angesprochen; vermeiden, vermied, hat vermieden. F: «das Du anbieten» = proporre di darsi del tu; «benutzen» = usare.
- Notes: «per du sein», «per Sie sein»; who offers it: the older person, the boss; «Man sieht sich!»; «mit Absicht» = apposta.
- Culture: the du among colleagues has to be offered, once and for all; many firms today have it for everybody.
- Refs: Fondamenti 86, 88, 91 (passive with no subject), 17 («man»), 40 («bekommen»), 32 («verboten»); 20 («die Feier»), 19 (passive without «werden»).

### 37 · B2 · word · 21 lines · ~311 words · Zwei linke Hände (Due mani sinistre)
- Scene (a sister-in-law tells of Ralf, who does everything himself; present): «Mein Schwager Ralf nimmt alles selbst in die Hand.» «Hand aufs Herz: Er hat zwei linke Hände.» «Das liegt auf der Hand, wenn man sein Regal gesehen hat.» «Seine Reparaturen haben weder Hand noch Fuß.» «Zurzeit hat er alle Hände voll zu tun: Es handelt sich um das Bad.» «Das Werkzeug hat er unter der Hand gekauft, die Tipps kommen aus erster Hand, von seinem Nachbarn, der Lehrer ist.» «Eine Hand wäscht die andere: Er streicht unsere Küche, und wir streichen sie danach noch einmal.» «Für unseren Hund würde ich die Hand ins Feuer legen, für Ralfs Lampen nicht.» «Das Handtuch wirft er nie.» Last month he was forty, and everybody asked what one gives such a man.
- Voices: f, one voice.
- Last line: «Von mir hat er Handschuhe bekommen, extra für ihn: zwei linke.»
- Grammar: explained: the family of «Hand»: «handeln» = agire, «handeln mit» = commerciare in, «handeln von» = trattare di, «es handelt sich um» + accusative, more formal than «es geht um»; «der Handel», «die Handlung», «der Handwerker», «das Handtuch», «der Handschuh», «behandeln»; the idioms are the point. Recalled: the dative and accusative after «in», «auf», «unter» inside idioms.
- Words: die Hand, ¨-e; der Schwager, ¨-; das Werkzeug, -e; der Handschuh, -e; die Reparatur, -en; das Feuer, -; handeln, handelte, hat gehandelt; behandeln, behandelte, hat behandelt; streichen, strich, hat gestrichen; geschickt. F: «streichen» = verniciare, spalmare, cancellare; «der Handschuh» is a shoe for the hand.
- Notes: «Hand aufs Herz»; «weder Hand noch Fuß haben» = non avere né capo né coda; «unter der Hand» = sottobanco; «das Handtuch werfen» = gettare la spugna; the eighth note is the expression list.
- Culture: none.
- Refs: Fondamenti 24 («das Regal»), 90 («es geht um»), 34 («weder ... noch»), 91 («streichen»); 12 («das Handtuch»), 23 (idioms of the body), 5 («das Herz»).

### 38 · B2 · dialogue · 21 lines · ~314 words · Wo bleiben sie nur? (Ma dove sono finiti?)
- Scene (a table laid for ten, candles, half past eight; the hosts): m: «Halb neun, und niemand ist da.» f: «Sie werden im Stau stehen.» m: «Alle acht? Aus vier verschiedenen Richtungen? Das kann nicht sein.» f: «Karin müsste längst hier sein, die kommt immer zu früh.» m: «Ihr könnte der Bus weggefahren sein.» f: «Und die anderen dürften sich im Tag geirrt haben.» m: «Einer vielleicht. Aber acht können sich nicht geirrt haben!» f: «Mag sein. Wie spät ist es jetzt?» m: «Viertel vor neun. Der Braten muss inzwischen kalt geworden sein.» f: «Vielleicht sind sie beleidigt, wegen Silvester.» m: «Sie werden doch nicht alle beleidigt sein!» f: «Du wirst ihnen doch die Einladungen geschickt haben?»
- Voices: m opens, m ends.
- Last line: «Natürlich! Moment ... Sie müssten noch in meiner Jacke stecken.»
- Grammar: explained: guessing, from the surest to the least sure: «muss» = dev'essere, «müsste» = dovrebbe, «dürfte» = con ogni probabilità, «könnte» = potrebbe, «mag» = può darsi, «kann nicht» = non può essere; about the past with the perfect infinitive («kann sich nicht geirrt haben»); the future for a guess about now («Sie werden im Stau stehen» = saranno in coda) and the second future about the past («Du wirst ... geschickt haben» = avrai mandato), exactly the Italian futuro. The sense of duty and that of guessing are told apart by the scene.
- Words: der Stau, -s; die Richtung, -en; der Braten, -; die Einladung, -en; die Jacke, -n; Silvester, no article; sich irren, irrte sich, hat sich geirrt; schicken, schickte, hat geschickt; stecken, steckte, hat gesteckt; beleidigt, verschieden. F: «der Stau» = ingorgo; «verschieden» = diverso; «stecken» = trovarsi, infilare.
- Notes: «sich im Tag irren», «sich in der Tür irren»; «Mag sein»; «Du wirst doch ... haben?», a question that hopes for a yes; «inzwischen».
- Culture: arriving more than a quarter of an hour late at dinner calls for a telephone call.
- Refs: Fondamenti 55 (future), 27, 30, 32 (modals), 52 (punctuality); 13 (hearsay with modals), 16 («beleidigt»), 20 («die Einladung»), 24 («wohl»).

### 39 · B2 · portrait · 21 lines · ~317 words · Lübeck (Lubecca)
- Scene (text, a radio portrait): «Lübeck, die alte „Königin der Hanse“, liegt an der Trave, einem ruhigen Fluss kurz vor der Ostsee.» «Schon von Weitem sieht man die sieben Türme seiner Kirchen.» «Das Holstentor, ein Stadttor aus dem 15. Jahrhundert, ist das Wahrzeichen der Stadt. Es steht schief, aber es steht.» «Hier wurde 1875 Thomas Mann geboren, der Sohn eines reichen Kaufmanns.» «Als junger Mann zog er nach München, und mit fünfundzwanzig beendete er „Buddenbrooks“, seinen ersten Roman, die Geschichte einer Lübecker Familie.» «Viele Lübecker erkannten sich wieder und waren, vorsichtig gesagt, nicht begeistert.» «1929 bekam er dafür den Nobelpreis, und da waren sie stolz auf ihn, ihren berühmtesten Sohn.» The marzipan, and its legend: in a time of hunger, it is told, there was no flour left in the town, «nur noch Mandeln und Zucker».
- Voices: m, one voice.
- Last line: «Wer das glaubt, bekommt ein Stück Marzipan. Wer es nicht glaubt, übrigens auch.»
- Grammar: explained: the apposition, between commas and in the same case as its noun: «Lübeck, die Königin ...», «an der Trave, einem ruhigen Fluss», «auf ihn, ihren berühmtesten Sohn»; «als» = in veste di, da, with the case of the word it goes with and no article («Als junger Mann zog er ...»); Italian has no case to show it: the trap is to leave the apposition in the nominative.
- Words: der Turm, ¨-e; das Tor, -e; das Wahrzeichen, -; der Roman, -e; die Mandel, -n; das Marzipan, -e; das Mehl, -e; ziehen, zog, ist gezogen; wiedererkennen, erkannte wieder, hat wiedererkannt; begeistert, schief. F: «der Roman» = romanzo, «der Römer» = romano; «das Mehl» = farina.
- Notes: «vorsichtig gesagt» = per dirla con prudenza; «von Weitem»; «übrigens»; «stolz auf».
- Culture: the old town, World Heritage since 1987; the Holstentor, on the old fifty-mark note; „Buddenbrooks“ (begun in Italy in October 1897, a fact for a note, finished in July 1900, printed in 1901; never "written in Munich"), Nobel Prize 1929; the legend of the marzipan is told in more than one town, and is a legend.
- Refs: Fondamenti 65 («als Kind»), 73 (cases of the relative), 57 («die Zugspitze»), 89 («stolz auf», «die Ostsee»), 94 («das Tor»); 18 (portraits, «Marzipan»), 9 («ziehen» with «sein»).

### 40 · B2 · figure · 22 lines · ~320 words · Unbekannte Strahlen (Raggi sconosciuti)
- Scene (text, a radio feature on Wilhelm Conrad Röntgen): «Als Schüler war Röntgen, so wird erzählt, in Utrecht von der Schule geworfen worden, wegen einer Zeichnung, die ein anderer gemacht hatte.» «Am Abend des 8. November 1895 war er allein in seinem Labor in Würzburg.» «Die Röhre war mit schwarzem Papier verdeckt, und trotzdem begann auf der anderen Seite des Zimmers ein Schirm zu leuchten.» «Sieben Wochen lang wurde geforscht, und niemandem wurde etwas gesagt.» «Kurz vor Weihnachten wurde die Hand seiner Frau durchleuchtet: Zu sehen waren die Knochen und der Ring.» «Er nannte sie X-Strahlen, weil sie noch nicht erklärt werden konnten.» «1901 wurde ihm der erste Nobelpreis für Physik verliehen.» «Das Geld schenkte er seiner Universität, ein Patent wollte er nicht: Die Entdeckung sollte allen gehören.»
- Voices: f, one voice.
- Last line: «Nur wenige Menschen sind zu einem Verb geworden. Er schon: Seit mehr als hundert Jahren wird geröntgt.»
- Grammar: recalled and completed: the passive in all its tenses inside one text: «wurde ... durchleuchtet», «ist ... worden», «war ... geworfen worden», with a modal («erklärt werden konnten»), with no subject («wurde geforscht»); a dative stays a dative («Ihm wurde der Nobelpreis verliehen»), as in Italian; against the state («war verdeckt»); «werden zu» + dative = diventare (from a thing to another), beside «werden aus».
- Words: der Strahl, -en; das Labor, -s; die Röhre, -n; der Schirm, -e; der Knochen, -; die Entdeckung, -en; forschen, forschte, hat geforscht; leuchten, leuchtete, hat geleuchtet; verleihen, verlieh, hat verliehen; röntgen, röntgte, hat geröntgt. F: «entdecken» = scoprire what was there, «erfinden» = inventare; «der Schirm» = schermo, ombrello.
- Notes: «Er schon» = lui sì; «durchleuchten» (8); «Die Strahlen» in the plural; «von der Schule werfen».
- Culture: 8 November 1895; the picture of his wife's hand with the ring; the first Nobel Prize in Physics, 1901, its money left to the University of Würzburg; no patent; the drawing at school in Utrecht is told by a friend and doubted by historians, so «so wird erzählt» stays.
- Refs: Fondamenti 85–91 (passive), 72 («der Erfinder», «leuchten»), 82 («wurde zu einem Lied»), 51 («geworden»); 8 (prefixes that stay whole), 33 (figures), 36 (passive with no subject).

### 41 · B2 · jokes · 22 lines · ~320 words · Treffen sich zwei Uhren (Si incontrano due orologi)
- Scene (three jokes, told one after the other): 1 «Treffen sich zwei Uhren. Sagt die eine: „Du siehst müde aus.“ – „Kein Wunder, ich gehe seit Tagen nach.“ – „Wem denn?“ – „Dir!“ – „Hör auf damit! Du gehst mir langsam auf den Zeiger.“» 2 «Kommt ein Mann zum Optiker: „Ich sehe alles schwarz.“ – „Auch die Zukunft?“ – „Die ganz besonders.“ – „Seit wann denn?“ – „Seit ich hier hereingekommen bin.“ – „Dann mache ich erst einmal das Licht an.“» 3 «Kommt ein Nebensatz ins Café. „Was darf es sein?“, fragt die Kellnerin. „Dass Sie mir, weil ich seit heute Morgen unterwegs bin und auch weil es draußen so heiß ist, möglichst schnell ein großes, kaltes Glas Wasser ...“ Die Kellnerin wartet. Die anderen Gäste zahlen. Es wird dunkel. „Ja?“, fragt sie.»
- Voices: m, one voice.
- Last line: «„... bringen!“, sagt der Nebensatz.»
- Grammar: explained: the statement with the verb first, only in jokes and lively stories («Kommt ein Mann zum Arzt ...» = un uomo va dal medico); the present as the tense of jokes, against the Präteritum of tales (5) and the Perfekt of what one did; adverbs that place a story: «neulich», «vorhin», «damals», «inzwischen»; recalled: the verb at the end of a clause, however much stands before it.
- Words: der Witz, -e; der Zeiger, -; die Zukunft, ¨-e; der Nebensatz, ¨-e; der Gast, ¨-e; die Kellnerin, -nen; treffen, trifft, traf, hat getroffen; aussehen, sieht aus, sah aus, hat ausgesehen; hereinkommen, kam herein, ist hereingekommen; unterwegs. F: «der Witz» = barzelletta; «der Gast» = ospite and cliente, never the host.
- Notes: «nachgehen» of a clock and of a person (1); «jemandem auf den Zeiger gehen», a cousin of «auf die Nerven gehen»; «schwarzsehen» = essere pessimista; how a German joke begins.
- Culture: none.
- Refs: Fondamenti 34 (verb last), 92 («Was darf es sein?»), 95 («aussehen»), 52 (clocks); 1 («nachgehen», «auf die Nerven gehen»), 34 («treffen»), 17 («herein»).

### 42 · B2 · revision · Wiederholung (Ripasso)
- Sections: 1 the passive and its other faces, all together (table: «werden», «sein», «sein» + «zu», «sich lassen», «-bar», «bekommen», «gehören», with Italian and an example of 19, 36 or 40); 2 speaking to somebody without du or Sie (table, examples of 36); 3 the scale of guessing (table: form, how sure, about now, about the past, examples of 38); 4 hearsay and guessing side by side: «soll», «will», «muss», «dürfte» (table); 5 the apposition and «als» (table: case, example of 39); 6 which past for what: Präteritum, Perfekt, pluperfect, the present of jokes (table, examples of 5, 36, 41); 7 the «Hand» family (list).
- Practice: five + five on the week.
- Refs: 36–41; 13, 19; Fondamenti 85–91.

## Week 7

### 43 · B2 · dialogue · 24 lines · ~320 words · Die Sitzordnung (La disposizione dei posti)
- Scene (a kitchen table, a big sheet of paper with little paper people; two cousins plan their grandmother's ninetieth birthday): f: «Neben wen setzen wir Tante Inge, deren Hund überall mitkommt?» m: «Neben Onkel Rolf jedenfalls nicht. Er redet seit zehn Jahren kein Wort mit ihr, was ich gut verstehen kann.» f: «Worum ging es da eigentlich?» m: «Um einen Regenschirm, worüber heute noch die ganze Familie lacht.» f: «Und Cousin Dirk, dessen neue Freundin keiner kennt?» m: «Neben die Zwillinge, deren Namen er immer verwechselt.» f: «Die Zwillinge sitzen schon bei den Nachbarn, mit deren Enkel sie zur Schule gehen.» m: «Herr Pohl hört auf dem linken Ohr nichts, weshalb er rechts sitzen muss.» f: «Rechts sitzt Tante Inge!» Every solution breaks another one; one by one the paper people fall under the table.
- Voices: f opens, m ends.
- Last line: «Dann gibt es nur eine Lösung: Wir feiern im Stehen!»
- Grammar: explained: the relative in the genitive: «dessen» after a masculine or neuter, «deren» after a feminine or a plural = il cui, la cui; it agrees with the owner, not with the thing (the reverse of cui with its article), and the adjective after it has the endings of no article («dessen neue Freundin»); with a preposition («mit deren Enkel»); the relative that takes up a whole clause: «was» = cosa che, «worüber», «weshalb» = ragion per cui.
- Words: die Sitzordnung, -en; der Zwilling, -e; der Enkel, -; der Cousin, -s; die Freundin, -nen; das Ohr, -en; setzen, setzte, hat gesetzt; verwechseln, verwechselte, hat verwechselt; feiern, feierte, hat gefeiert; jedenfalls. F: «der Enkel» = nipote of the grandparents, «der Neffe» = nipote of the uncle; «der Zwilling» is one of two.
- Notes: «jedenfalls» and «auf jeden Fall»; «kein Wort mit jemandem reden»; «eine runde Zahl»; «neben wen» (where to).
- Culture: none.
- Refs: Fondamenti 72, 73 (relative clause, «dessen»), 41, 45 (where to, «setzen»), 34 («alles, was»), 80 («die Lösung»); 9 («im Stehen»), 30 (a family party).

### 44 · B2 · tale · 22 lines · ~320 words · Jonas im Glück (Jonas il fortunato)
- Scene (text, „Hans im Glück“ of the Brothers Grimm in a town of today; Präteritum): «Jonas hatte ein Handy, das so teuer war, dass er es nie aus der Hand legte.» «Er schaute so oft darauf, dass er jeden Morgen an seiner Haltestelle vorbeifuhr.» One day at the bus stop he exchanged it for a bicycle. «Das Fahrrad war zu alt, um damit weit zu kommen», and he exchanged it for a guitar. «Er spielte so schlecht, dass die Leute ihm Geld gaben, damit er aufhörte.» «Die Gitarre war außerdem zu schwer, als dass er sie den ganzen Tag hätte tragen können.» He exchanged it for a dog. «Der Hund war gut erzogen, sodass er sofort zu seinem alten Herrn zurücklief, als der nach ihm rief.» There Jonas stood by the river with empty hands; the sun was going down, and he saw it for the first time in years.
- Voices: f, one voice.
- Last line: «Niemand rief ihn an, niemand schrieb ihm, und Jonas war der glücklichste Mensch der Stadt.»
- Grammar: explained: consequence: «so» + adjective or adverb + «, dass» = così ... che; «sodass» (also «so dass») = cosicché, always second; «zu ..., um ... zu» = troppo ... per, one subject; «zu ..., als dass» + Konjunktiv II = troppo ... perché, two subjects or a higher style; the comma in all of them. Recalled: «damit» for a purpose, two subjects.
- Words: das Handy, -s; die Haltestelle, -n; die Gitarre, -n; der Fluss, ¨-e; das Glück (no plural); tauschen, tauschte, hat getauscht; erziehen, erzog, hat erzogen; aufhören, hörte auf, hat aufgehört; vorbeifahren, fährt vorbei, fuhr vorbei, ist vorbeigefahren; leer. F: «das Glück» = felicità and fortuna; «glücklich» = felice; «das Handy» is a false English word.
- Notes: «tauschen gegen» + accusative; «im Glück sein», «Glück haben»; «mit leeren Händen»; what Hans exchanges in the tale: gold, horse, cow, pig, goose, grindstone.
- Culture: „Hans im Glück“, a tale of the Brothers Grimm; the end of ours follows theirs in spirit.
- Refs: Fondamenti 82 («so gefährlich, dass»), 66 («damit»), 50 («um ... zu»), 94 (two infinitives); 34 («hätte ... können»), 30 («halten»), 5 (tenses of a story).

### 45 · B2 · word · 22 lines · ~320 words · Blaumachen (Marinare il lavoro)
- Scene (a story in the Präteritum, one Monday of Frau Reimann): «Am Montag rief Frau Reimann im Büro an und hustete ins Telefon. Sie war nicht krank, sie machte blau.» «Ihr Kollege gab ihr grünes Licht: „Geh nur, das merkt keiner.“» «Schon der Gedanke an die Besprechung ließ sie rot sehen.» «Raus aus dem grauen Alltag, dachte sie, und machte eine Fahrt ins Blaue.» «Die Fahrkarte hatte sie vergessen, sodass sie auch noch schwarzfuhr.» The train went out into the country, «ins Grüne», to a small lake. She ate an ice and saw the world «durch die rosarote Brille». «Ihr Chef, Herr Grau, hatte ihr am Freitag das Blaue vom Himmel versprochen, nur keinen freien Tag.» «Um drei erlebte sie dann ihr blaues Wunder: Auf der Bank am Ufer saß, mit nassen Haaren und einem Eis in der Hand, Herr Grau.»
- Voices: m, one voice.
- Last line: «„Sind Sie nicht krank, Frau Reimann?“ – „Doch, Herr Grau. Genauso krank wie Sie.“»
- Grammar: explained: verbs built with an adjective, separable and in one word when the sense is new: «blaumachen», «schwarzfahren», «krankschreiben», «sich totlachen», but «blau machen» = to make blue; colours as nouns: neuter, with a capital («das Blaue», «ins Grüne», «bei Rot»). The colour idioms are the point.
- Words: das Eis (no plural); der Alltag, -e; der Himmel, -; das Wunder, -; die Fahrkarte, -n; blaumachen, machte blau, hat blaugemacht; schwarzfahren, fährt schwarz, fuhr schwarz, ist schwarzgefahren; versprechen, verspricht, versprach, hat versprochen; erleben, erlebte, hat erlebt; genauso. F: «blau sein» = essere ubriaco, no "essere giù".
- Notes: «sein blaues Wunder erleben», a bad surprise; «das Blaue vom Himmel versprechen» = promettere mari e monti; «grünes Licht geben», «schwarzfahren», «rot sehen»; the eighth note is the expression list.
- Culture: none.
- Refs: Fondamenti 96 («schwarz auf weiß»), 95 («so tun, als ob»); 41 («schwarzsehen»), 1 («kaputtgehen»), 44 («sodass»).

### 46 · C1 · essay · 22 lines · ~320 words · Wörter ohne Übersetzung (Parole senza traduzione)
- Scene (text, a light essay): «Das Deutsche verbindet Wörter, indem es sie einfach aneinanderhängt.» «Dadurch, dass das jeder darf, entstehen jeden Tag neue.» «Der „Feierabend“ ist kein Fest und oft nicht einmal ein Abend: Er beginnt um vier, sobald die Arbeit zu Ende ist.» «„Fernweh“ hat, wer zu Hause sitzt und krank vor Sehnsucht nach der Ferne wird.» «„Kummerspeck“ bekommt man, indem man Liebeskummer mit Schokolade behandelt.» «Ein „Ohrwurm“ ist ein Lied, das man nicht mehr loswird.» «„Fingerspitzengefühl“ braucht man, um all das einem Italiener zu erklären.» Then the author's favourite: «„verbessern“ heißt besser machen, „verschlimmern“ schlimmer machen. Und „verschlimmbessern“? Etwas noch schlechter machen, indem man es verbessert.»
- Voices: f, one voice.
- Last line: «Natürlich könnte man all diese Wörter übersetzen. Aber dann hätte man sie verschlimmbessert.»
- Grammar: explained: the means: «indem» + clause (recalled) and «dadurch, dass» + clause = per il fatto che, with the Italian gerundio; «wodurch»; verbs made from adjectives, transitive: with «ver-» («verbessern», «verschlimmern», «vergrößern», «verlängern», «verkürzen») and «er-» («erleichtern», «erweitern»), often on the comparative; «ver-» also for a thing done wrong or to the end («sich verlaufen», «verblühen»).
- Words: der Feierabend, -e; das Fernweh (no plural); die Sehnsucht, ¨-e; der Kummer (no plural); der Ohrwurm, ¨-er; das Lied, -er; entstehen, entstand, ist entstanden; loswerden, wird los, wurde los, ist losgeworden; verbessern, verbesserte, hat verbessert; verschlimmern, verschlimmerte, hat verschlimmert. F: «verbessern» = migliorare and correggere; «das Fest» = festa.
- Notes: «Schönen Feierabend!», the greeting at the end of work; «krank vor Sehnsucht»; «der Speck», the bacon of sorrow; «jemanden loswerden».
- Culture: none.
- Refs: Fondamenti 86 («indem»), 5 (compounds), 79 («sobald»), 94 («hätte» + participle); 11 (linking letters), 8 (prefixes), 23 («zer-»), 45 («der Alltag»).

### 47 · C1 · dialogue · 24 lines · ~320 words · Der Waschtag (Il giorno del bucato)
- Scene (the cellar of a block of flats in Zurich; a new tenant from Hamburg with a full basket, the caretaker): f: «Guten Tag! Wo steht hier denn die Waschmaschine?» m: «Grüezi! Ich bin der Abwart. Sie können heute nicht waschen, es sei denn, Sie heißen Bucher.» f: «Ich heiße Paulsen. Wann darf ich denn?» m: «Wann Sie wollen, vorausgesetzt, Sie haben Waschtag.» f: «Und wann habe ich Waschtag?» m: «Je nachdem, wie viele Leute im Haus wohnen. Bei uns alle drei Wochen.» f: «Auch am Sonntag?» m: «Am Sonntag wäscht niemand, außer wenn die Maschine von selbst angeht.» f: «Und wo trockne ich die Wäsche?» m: «Im Estrich, sofern Frau Bucher ihre Hemden schon abgenommen hat.» He speaks of the Velo, the Tram, of grillieren on the balcony; f: «Und wenn ich an meinem Dienstag keine Zeit habe?»
- Voices: f opens, m ends.
- Last line: «Dann haben Sie Glück: In drei Wochen ist schon wieder Dienstag.»
- Grammar: explained: conditions beyond «wenn»: «es sei denn, ...» = a meno che, with the verb second and in the indicative; «vorausgesetzt, ...» = a patto che; «sofern» = sempre che, verb last; «außer wenn» = tranne quando; «je nachdem, ob / wie ...» = a seconda di, «Je nachdem!» alone = dipende; Italian wants the congiuntivo after most of them, German the indicative.
- Words: der Abwart, -e; der Waschtag, -e; die Wäsche (no plural); der Korb, ¨-e; das Hemd, -en; der Mieter, -; trocknen, trocknete, hat getrocknet; abnehmen, nimmt ab, nahm ab, hat abgenommen; angehen, ging an, ist angegangen; sofern, vorausgesetzt. F: «der Abwart», «das Velo», «parkieren», «grillieren» are Swiss for «der Hausmeister», «das Fahrrad», «parken», «grillen»; «der Estrich» in Switzerland is the attic.
- Notes: «Grüezi»; «von selbst»; «alle drei Wochen»; the Swiss write «ss» for «ß»: this course keeps the spelling of Germany.
- Culture: the shared washing machine and its plan, in many Swiss blocks of flats; among themselves German-speaking Swiss speak dialect.
- Refs: Fondamenti 62, 71 (Switzerland), 38 («wenn»), 83 («falls»), 79 («die Wäsche»); 27 («jeden zweiten Tag»), 19 («alle drei Stunden»), 44 («das Glück»), 1 («angehen»).

### 48 · C1 · figure · 22 lines · ~320 words · A wie Anfang (I come inizio)
- Scene (text, a radio feature on the dictionary of the Brothers Grimm): «Als Jacob und Wilhelm Grimm, die jeder von den Märchen kennt, 1838 ein Wörterbuch der deutschen Sprache begannen, rechneten sie mit etwa zehn Jahren.» «Kein Wort sollte fehlen, das seit Luther jemand geschrieben hatte.» «Bis der erste Band erschien, vergingen sechzehn Jahre: Er ging von „A“ bis „Biermolke“.» «Wilhelm, der das D übernommen hatte, starb 1859, kurz nachdem er damit fertig geworden war.» «Jacob arbeitete allein weiter, bis er 1863, während er an dem Artikel „Frucht“ schrieb, selbst starb.» «Seitdem haben ganze Generationen von Professoren daran weitergearbeitet, ehe im Januar 1961 der letzte Band gedruckt werden konnte.» «Zweiunddreißig Bände, hundertdreiundzwanzig Jahre, und als das Z fertig war, war das A längst veraltet.»
- Voices: m, one voice.
- Last line: «Das letzte Wort heißt „Zypressenzweig“. Bis dahin sind nur wenige Leser gekommen.»
- Grammar: explained: the long sentence: clauses of time chained and one inside the other («bis», «ehe», «nachdem», «während», «seitdem», «als»); how to read it: find the first verb of the main clause, open and close the commas like brackets, each clause ending with its own verb; which tense beside which (pluperfect before Präteritum, Perfekt before the present); recalled: every single conjunction.
- Words: das Wörterbuch, ¨-er; der Band, ¨-e; der Buchstabe, -n; der Zweig, -e; die Frucht, ¨-e; erscheinen, erschien, ist erschienen; vergehen, verging, ist vergangen; übernehmen, übernimmt, übernahm, hat übernommen; drucken, druckte, hat gedruckt; veraltet. F: «der Band» = volume, «das Band» = nastro, «die Band» = gruppo musicale; «drucken» = stampare, «drücken» = premere.
- Notes: «rechnen mit» (19); «A wie Anfang», how Germans spell on the telephone; «an etwas schreiben»; «ganze Generationen».
- Culture: begun 1838, first volume 1854, Wilhelm dead in 1859, Jacob in 1863, finished in January 1961 in 32 volumes; checked with a source: the ten years they reckoned with, „Biermolke“ as the end of the first volume, „Frucht“ and „Zypressenzweig“.
- Refs: Fondamenti 83 («bevor», «nachdem»), 79 («bis», «seitdem»), 44 («das Wörterbuch»), 91 («das Band»); 10 («während», «ehe»), 44 (a tale of the Grimms), 19 («rechnen mit»).

### 49 · C1 · revision · Wiederholung (Ripasso)
- Sections: 1 «dessen» and «deren» (table: owner, relative, ending of the adjective, example of 43), «was», «weshalb», «worüber» for a whole clause; 2 consequence (table: German, Italian, one or two subjects, examples of 44); 3 means: «indem», «dadurch, dass» (table), and verbs from adjectives with «ver-», «er-» (table, examples of 46); 4 conditions (table: German, Italian, where the verb stands, example of 47); 5 the long sentence, taken to pieces step by step (one sentence of 48 in a table: clause, conjunction, verb); 6 Switzerland, Austria, Germany: the same thing in three words (table, words of 25 and 47 and of Fondamenti 62, 67); 7 the colours (list).
- Practice: five + five on the week.
- Aside: from tomorrow the active wave of this course: lesson 50 brings back lesson 1, rebuilt from the Italian.
- Refs: 43–48; 10, 25; Fondamenti 72, 73.

## Week 8

### 50 · C1 · official letter · 22 lines · ~320 words · Betreff: Ruhestörung (Oggetto: disturbo della quiete)
- Scene (text, a formal letter to the council of the district; the reader must work out who writes): «Betreff: Nächtliche Ruhestörung in unserem Haus im Wald» «Sehr geehrte Damen und Herren, bezüglich der Ereignisse der vergangenen Nacht teilen wir Ihnen Folgendes mit.» «Wir saßen friedlich beim Abendessen, als infolge eines schrecklichen Lärms unser Fenster zerbrach.» «Angesichts der späten Stunde und mangels einer Lampe konnten wir die Täter nicht genau erkennen.» «Einer von uns ging zwecks Klärung zurück: Laut seiner Aussage kratzte ihn eine Hexe, stach ihn ein Mann mit einem Messer, schlug ihn ein schwarzes Ungeheuer, und vom Dach rief ein Richter.» «Einem Nachbarn zufolge handelt es sich jedoch um einen Esel, einen Hund, eine Katze und einen Hahn, unterwegs nach Bremen.» «Hinsichtlich des Goldes auf dem Tisch bitten wir Sie, keine Fragen zu stellen.»
- Voices: m, one voice.
- Last line: «Es grüßen Sie die Räuber, zurzeit leider ohne festen Wohnsitz.»
- Grammar: explained: the prepositions of offices, with the genitive: «bezüglich», «hinsichtlich» = riguardo a, «angesichts» = di fronte a, «infolge» = in seguito a, «mangels» = in mancanza di, «zwecks» = allo scopo di, «gemäß» + dative = secondo; recalled: «laut», «zufolge», «aufgrund»; what one says at home instead (wegen, weil, um ... zu); «Folgendes», «Wir teilen Ihnen mit, dass ...», «Wir bitten Sie, ... zu ...».
- Words: der Betreff, -e; das Ereignis, -se; der Lärm (no plural); der Täter, -; der Räuber, -; die Hexe, -n; das Dach, ¨-er; der Wohnsitz, -e; mitteilen, teilte mit, hat mitgeteilt; kratzen, kratzte, hat gekratzt; stechen, sticht, stach, hat gestochen. F: «der Richter» = giudice; «fest» = fisso, «das Fest» = festa.
- Notes: «ohne festen Wohnsitz», the formula of the police reports = senza fissa dimora; «Folgendes» with a capital; «zerbrach» (23); the animals of the tale make the witch, the knife, the monster and the judge.
- Culture: the town musicians of Bremen, from the tales of the Brothers Grimm: in the tale they never reach Bremen.
- Refs: Fondamenti 80 (formal letter), 90 («das Beamtendeutsch»), 96 («erklären»); 15 (genitive), 29 («laut», «zufolge»), 37 («es handelt sich um»), 44, 48 (the Grimms).

### 51 · C1 · dialogue · 24 lines · ~320 words · Was wollen die von mir? (Che cosa vogliono da me?)
- Scene (a staircase; a young woman with a letter of two pages from the tax office, an old neighbour who worked in one for forty years; du): f: «Hör dir das an: „der von Ihnen am 3. Mai eingereichte Antrag“. Was heißt das?» m: «Das ist ganz einfach: der Antrag, den du am 3. Mai eingereicht hast.» f: «Und warum schreiben sie das nicht?» m: «Weil sie dafür bezahlt werden. Lies zuerst „der“, spring dann zum Nomen, und erst danach liest du, was dazwischensteht.» f: «„Die im beigefügten Formular aufgeführten Kosten“ ...» m: «Die Kosten, die im Formular stehen.» f: «„Der bis zum Monatsende zu zahlende Betrag“?» m: «Der Betrag, den du bis zum Monatsende zahlen musst.» f: «Und wo steht der?» m: «Auf Seite zwei, ganz unten. Setz dich lieber.» f: «Jetzt sag schon: Was heißt das alles zusammen?»
- Voices: f opens, m ends.
- Last line: «Dass du null Euro zahlen musst. Und zwar innerhalb von vierzehn Tagen!»
- Grammar: explained: the long attribute: article + everything that belongs to the participle + participle with its ending + noun («der von Ihnen eingereichte Antrag»), read in three jumps, article, noun, then what stands between, and turned back into a relative clause; «zu» + present participle = da + infinitive («der zu zahlende Betrag» = l'importo da pagare); used in offices, laws and science, hardly ever aloud.
- Words: der Betrag, ¨-e; die Kosten (plural only); die Frist, -en; das Finanzamt, ¨-er; die Seite, -n; einreichen, reichte ein, hat eingereicht; aufführen, führte auf, hat aufgeführt; springen, sprang, ist gesprungen; sich anhören, hörte sich an, hat sich angehört; beigefügt, dazwischen. F: «die Kosten» only plural; «das Finanzamt» = l'ufficio delle imposte.
- Notes: «Jetzt sag schon!»; «innerhalb von» + dative (15); «Hör dir das an!»; letters that ask for nothing by a date do exist.
- Culture: none.
- Refs: Fondamenti 90 (offices, «das Formular»), 72 (relative clause); 12 (participles before the noun), 15 («innerhalb»), 19 («sein» + «zu»), 3 («die Seite»), 50 (the language of offices).

### 52 · C1 · word · 22 lines · ~320 words · Eine Entscheidung treffen (Prendere una decisione)
- Scene (a meeting room; told by one of those present, a woman, in the Präteritum): «Um neun trafen sich zehn Leute, um eine Entscheidung zu treffen: Braucht die Firma einen neuen Stuhl?» «Es gab nämlich nur neun Stühle, und ich stand.» «Der Direktor stellte die erste Frage, Frau Adam stellte alles infrage.» «Herr Blum brachte zum Ausdruck, was er schon am Dienstag zum Ausdruck gebracht hatte.» «Die Buchhaltung übte Kritik, der Betriebsrat traf den richtigen Ton.» «Ein Hocker kam nicht infrage.» «Um elf traf Frau Adam den Nagel auf den Kopf: „Wer hat eigentlich den zehnten Stuhl?“» «Niemand wusste Bescheid.» «Um zwölf kam das Mittagessen zur Sprache, was sich gut traf.» «Auf meine Beine nahm niemand Rücksicht.»
- Voices: f, one voice.
- Last line: «Nach drei Stunden trafen wir endlich eine Entscheidung: Wir treffen uns nächste Woche wieder.»
- Grammar: explained: pairs of a noun and a pale verb, one meaning together: «eine Frage stellen» = fare una domanda, «eine Entscheidung treffen» = prendere una decisione, «Kritik üben», «Rücksicht nehmen auf», «infrage stellen» and «infrage kommen», «zum Ausdruck bringen», «zur Sprache kommen», «Bescheid wissen»; the verb is not the Italian one and must be learnt with its noun; the plain verb beside it («fragen», «entscheiden», «kritisieren») is shorter and often better. The word is «treffen»: colpire, incontrare, prendere.
- Words: die Entscheidung, -en; der Ausdruck, ¨-e; die Kritik, -en; die Rücksicht, -en; der Betriebsrat, ¨-e; der Nagel, ¨-; der Hocker, -; entscheiden, entschied, hat entschieden; üben, übte, hat geübt; bringen, brachte, hat gebracht; endlich. F: never «eine Entscheidung» with «nehmen»; «der Nagel» = chiodo and unghia.
- Notes: «den Nagel auf den Kopf treffen» (23); «den richtigen Ton treffen»; «Das trifft sich gut»; «Das trifft zu» = è esatto; the eighth note is the expression list.
- Culture: the Betriebsrat, elected by the staff, has a say in many matters of a firm.
- Refs: Fondamenti 65 («die Buchhaltung»), 95 («der Chef»); 1 («die Besprechung»), 34 («treffen»), 41 («sich treffen»), 23 («der Kopf»), 24 («eigentlich»).

### 53 · C1 · dialogue · 24 lines · ~320 words · Stets bemüht (Si è sempre impegnato)
- Scene (the personnel office of a firm; a new colleague reads applications, the head of personnel explains the secret language of German job references): m: «Hier steht: „Er hat sich stets bemüht.“ Das klingt doch nett!» f: «Nett? Das heißt: Er hat es versucht, und es hat nie geklappt.» m: «Und „zu unserer Zufriedenheit“?» f: «Das war kaum brauchbar. „Zu unserer vollen Zufriedenheit“, das ist gut. „Stets zu unserer vollsten Zufriedenheit“: Den nehmen wir!» m: «Aber „voll“ kann man doch gar nicht steigern!» f: «Richtig. Grammatisch ist es fehlerhaft, beruflich ist es traumhaft.» m: «„Sie war pünktlich.“» f: «Sonst fiel ihnen nichts Lobenswertes ein.» They go through „zuverlässig“, „verantwortungsvoll“, „humorlos“. It is noon; m: «Sie sind gnadenlos! Und wie ist hier eigentlich das Essen in der Kantine?»
- Voices: m opens, f ends.
- Last line: «Sagen wir so: Der Koch ist stets bemüht.»
- Grammar: explained: adjectives and their suffixes: «-voll», «-reich» = pieno di, «-los», «-frei», «-arm» = senza, con poco, «-haft» = come, da («traumhaft», «fehlerhaft»), «-wert» = degno di («lobenswert»), «-sam» («sparsam»), «-lich», «-ig», «-isch»; recalled: «-bar»; two adjectives of one noun are not the same («fehlerlos», «fehlerhaft»); adjectives with no comparative (voll, tot, leer) and what jokes and references do with them.
- Words: das Zeugnis, -se; die Zufriedenheit, -en; die Bewerbung, -en; der Fehler, -; das Lob, -e; sich bemühen, bemühte sich, hat sich bemüht; klappen, klappte, hat geklappt; steigern, steigerte, hat gesteigert; stets, zuverlässig, brauchbar. F: «das Zeugnis» = pagella, attestato, «der Zeuge» = testimone; «stets» = sempre, written.
- Notes: «Es hat geklappt»; «einfallen» + dative (23); «Sagen wir so»; what is not said counts most.
- Culture: an employer owes a reference that is true and kindly worded, hence the code; the grades of „Zufriedenheit“ are known to every personnel office.
- Refs: Fondamenti 65 («geklappt»), 75 («die Kantine»), 89 («zufrieden mit»), 2 («der Koch»), 57 (comparative); 26 (suffixes), 19 («-bar»), 12 («-frei»), 25 («aller-»).

### 54 · C1 · portrait · 22 lines · ~320 words · Der Nürnberger Trichter (L'imbuto di Norimberga)
- Scene (text, a radio portrait): «Bei der Ankunft in Nürnberg riecht es, je nach Jahreszeit, nach Bratwurst oder nach Lebkuchen.» «Nach der Rückkehr aus Venedig malte hier Albrecht Dürer, der berühmteste Sohn der Stadt, seine schönsten Bilder.» «Seit der Eröffnung der ersten deutschen Eisenbahn im Jahr 1835 fahren von hier Züge nach Fürth, damals mit der Lokomotive „Adler“, ganze sechs Kilometer.» «Zur Freude der Kinder beginnt am Freitag vor dem ersten Advent der Christkindlesmarkt.» «Die Nürnberger Bratwurst ist höchstens neun Zentimeter lang. Sie sei so klein, erzählt man, damit der Wirt sie nach der Schließung des Lokals noch durchs Schlüsselloch verkaufen könne.» «Zum Erlernen der Dichtkunst genügten sechs Stunden: Das versprach 1647 der Nürnberger Georg Philipp Harsdörffer in einem Buch mit dem Titel „Poetischer Trichter“.» Ever since, one speaks of a funnel through which knowledge is poured into the head.
- Voices: f, one voice.
- Last line: «Diesen Trichter hat bis heute niemand gefunden. Es geht also morgen weiter, und zwar mit Lektion fünfundfünfzig.»
- Grammar: explained: from the clause to the noun and back: «nachdem sie eröffnet worden war» → «nach der Eröffnung», «wenn man ankommt» → «bei der Ankunft», «damit ... sich freuen» → «zur Freude», «um zu lernen» → «zum Erlernen»; the subject or object of the clause becomes a genitive («die Eröffnung der Eisenbahn»); the noun keeps the preposition of its verb; nouns make a text dense and written, verbs make it alive.
- Words: der Trichter, -; die Ankunft, ¨-e; die Rückkehr (no plural); die Eröffnung, -en; die Eisenbahn, -en; der Lebkuchen, -; das Schlüsselloch, ¨-er; malen, malte, hat gemalt; eröffnen, eröffnete, hat eröffnet; genügen, genügte, hat genügt; ganze (sechs Kilometer). F: «malen» = dipingere, «mahlen» = macinare; «der Wirt» = oste.
- Notes: «je nach» + dative = a seconda di; «ganze sechs Kilometer», ironic; «der Nürnberger Trichter» as an idiom; «riechen nach».
- Culture: Dürer (1471–1528), born and dead in Nuremberg, in Venice 1505–1507; the railway of 7 December 1835; Harsdörffer's „Poetischer Trichter“, 1647; the legend of the keyhole is a legend; checked with a source: the length of the sausage (seven to nine centimetres).
- Refs: Fondamenti 33 («Berliner»), 79 («riechen nach»), 83 («nachdem»), 44 («der Schlüssel»); 16 («die Bratwurst»), 24 (nouns from verbs), 26 («-ung»), 39 (apposition), 47 («je nachdem»).

### 55 · C1 · dialogue · 24 lines · ~320 words · Kleingartenverein Abendruhe (Orti "Pace della sera")
- Scene (an allotment garden; a new member with a deckchair under her arm, the chairman with a folder): f: «Ist das nicht herrlich ruhig hier?» m: «Moment, erst die Ordnung! Die Hecke darf nicht höher sein als ein Meter fünfundzwanzig.» f: «Meine ist ein Meter dreißig.» m: «Dann haben Sie sie bis Samstag zu schneiden.» f: «Darf ich am Samstag denn Lärm machen?» m: «Zwischen dreizehn und fünfzehn Uhr ist jeder Lärm zu vermeiden. Sonntags: Rasenmähen verboten!» f: «Und was steht da auf dem Schild? „Betreten der Beete nur in Gummistiefeln“?» m: «Hunde an die Leine nehmen, Tor abschließen, Wasser sparen!» f: «Und Gartenzwerge?» m: «Die sind bis zu einer Höhe von vierzig Zentimetern erlaubt.» «Aufgepasst! Sie stehen auf meinem Salat.» f: «Und wann soll man sich hier eigentlich ausruhen?»
- Voices: f opens, m ends.
- Last line: «Ausruhen? Darüber muss erst die Versammlung abstimmen.»
- Grammar: explained: orders and bans of every kind: «haben» + «zu» + infinitive = you must («Sie haben sie zu schneiden») beside «sein» + «zu», the bare infinitive of signs («Tor abschließen!», «Bitte nicht berühren!»), the noun («Betreten verboten!»), the participle («Aufgepasst!»), «dürfen nicht», «sollen», «Dass du mir ja aufpasst!»; from the politest to the harshest, and where each is written or said.
- Words: der Garten, ¨-; die Hecke, -n; das Beet, -e; der Rasen, -; die Leine, -n; der Zwerg, -e; die Versammlung, -en; sich ausruhen, ruhte sich aus, hat sich ausgeruht; abstimmen, stimmte ab, hat abgestimmt; abschließen, schloss ab, hat abgeschlossen; betreten, betritt, betrat, hat betreten. F: «das Beet» = aiuola, «das Bett» = letto; «der Rasen» = prato.
- Notes: «Aufgepasst!»; «der Verein», of which Germany has several hundred thousand; «abstimmen über»; «Gartenzwerg».
- Culture: the Kleingarten, in a club with statutes; by custom a third of the plot is for fruit and vegetables; checked with a source: the height of the hedge (it changes from club to club).
- Refs: Fondamenti 30 (rules and order), 32 («verboten», «erlaubt»), 53 (imperatives), 81 («achten auf»); 19 («sein» + «zu»), 36 («das gehört verboten»), 24 (nouns from verbs).

### 56 · C1 · revision · Wiederholung (Ripasso)
- Sections: 1 the prepositions of offices and what one says at home (table: official, everyday, Italian, example of 50); 2 the long attribute in three jumps, and «zu» + participle (table: phrase of 51, relative clause, Italian); 3 pairs of noun and verb (table: German, plain verb, Italian, example of 52); 4 adjective suffixes (table: suffix, sense, Italian suffix, example of 53); 5 clause and noun (table: conjunction, preposition, both sentences, examples of 54); 6 orders and bans (table: form, example of 55, where it is written or said); 7 the «treffen» family (list).
- Practice: five + five on the week.
- Refs: 50–55; 12, 15, 19, 26.

## Week 9

### 57 · C1 · figure · 22 lines · ~320 words · Raupen (Bruchi)
- Scene (text, a radio feature on Maria Sibylla Merian): «1647 in Frankfurt am Main geboren, wuchs Maria Sibylla Merian zwischen Farben und Büchern auf.» «Schon mit dreizehn züchtete sie Seidenraupen, neugierig auf alles, was sich verwandelte.» «Viele glaubten damals noch, Insekten entstünden aus Schlamm.» «Mit Pinsel und Lupe ausgerüstet, zeichnete sie, was sie sah: Ei, Raupe, Puppe, Schmetterling, und dazu die Pflanze, von der das Tier lebte.» «In Nürnberg, wo sie mit ihrem Mann wohnte, erschien 1679 ihr Raupenbuch.» «Mit zweiundfünfzig Jahren reiste sie, nur von ihrer jüngeren Tochter begleitet, nach Surinam.» «Dort angekommen, ließ sie sich keine Raupe entgehen.» «Von Hitze und Fieber geschwächt, kehrte sie 1701 nach Amsterdam zurück, die Koffer voller Schmetterlinge.»
- Voices: f, one voice.
- Last line: «Später kam ihr Bild auf den Fünfhundertmarkschein. Deshalb haben es die meisten Deutschen nur selten gesehen.»
- Grammar: explained: participle phrases, the written cousin of a clause: past participle or adjective with its complements before it, closed by a comma, about the subject of the main clause («Dort angekommen, ...» = arrivata lì, «Von Fieber geschwächt, ...» = indebolita dalla febbre): close to the Italian participio, but the participle comes last and has no ending; the present one is rarer («lachend», «auf Ideen hoffend»); a trap: the phrase must speak of the subject.
- Words: die Raupe, -n; die Puppe, -n; das Insekt, -en; der Pinsel, -; die Hitze (no plural); das Fieber, -; züchten, züchtete, hat gezüchtet; sich verwandeln, verwandelte sich, hat sich verwandelt; begleiten, begleitete, hat begleitet; aufwachsen, wächst auf, wuchs auf, ist aufgewachsen. F: «die Puppe» = bambola, and crisalide; «der Koffer» = valigia.
- Notes: «neugierig auf»; «sich etwas nicht entgehen lassen»; «entstünden», a Konjunktiv II for a Konjunktiv I that would not be seen; «voller» + noun.
- Culture: Merian (1647–1717), her book of caterpillars of 1679, Surinam 1699–1701, the great book on its insects of 1705; the five-hundred-mark note of the 1990s.
- Refs: Fondamenti 94 («der Schmetterling»), 24 («der Pinsel»), 53 («neugierig»), 57 (the mark); 12 (participles), 51 (long attribute), 6 (Konjunktiv II), 46 («entstehen»), 54 («Nürnberg»).

### 58 · C1 · voice message · 22 lines · ~320 words · Eine ganz kurze Sprachnachricht (Un messaggio vocale brevissimo)
- Scene (a voice message to a friend on holiday; the speaker is her neighbour, who waters the plants and has the key; spoken German as it is spoken): «Hallo Moni, ich bin's. Ich mach's ganz kurz, weil: Ich hab eigentlich überhaupt keine Zeit.» «Weißt du, wen ich gestern getroffen hab? Den Klaus! Den kennst du doch, der mit dem roten Auto.» «Hat sich überhaupt nicht verändert. Obwohl: Die Haare sind weg.» «Und der Klaus, der hat jetzt drei Kinder, stell dir vor.» «Kann ich mir gar nicht vorstellen.» «Das Wetter hier? Vergiss es. Regen, Regen, nichts als Regen.» «Ach, und dein Kaktus, der ist mir leider runtergefallen, aber das sieht man kaum.» «Jedenfalls, ich muss jetzt los, ich rede schon wieder viel zu lang.» «War da noch was?»
- Voices: f, one voice.
- Last line: «Ach so, weswegen ich eigentlich anrufe: In deinem Keller steht seit heute Morgen das Wasser.»
- Grammar: explained: how speech builds its sentences: the first place left empty («Kann ich mir nicht vorstellen», «Hat sich nicht verändert»); a noun first and then its pronoun («Der Klaus, der hat ...»); the article before a first name; «weil», «obwohl» with a pause and the verb second, to go on or to correct oneself; the endings lost («ich hab», «ich mach's», «'ne», «was» for «etwas»); «wegen» + dative: to recognise and, among friends, to use, never to write in a letter.
- Words: die Sprachnachricht, -en; das Haar, -e; der Regen (no plural); der Keller, -; sich verändern, veränderte sich, hat sich verändert; runterfallen, fällt runter, fiel runter, ist runtergefallen; sich vorstellen, stellte sich vor, hat sich vorgestellt; loslaufen, läuft los, lief los, ist losgelaufen; jedenfalls, kaum. F: «der Regen» = pioggia, «das Regal» = scaffale.
- Notes: «ich bin's» = sono io, with the verb agreeing as in Italian; «Ach so»; «War da noch was?»; «nichts als»; «im Keller steht das Wasser».
- Culture: none.
- Refs: Fondamenti 45 («sich verändern»), 62 («stell dir vor»), 81 («der Kaktus»), 41, 97 (little words); 17 («runter»), 43 («jedenfalls»), 15 («wegen»), 18 (the first place).

### 59 · C1 · word · 22 lines · ~320 words · Schwein gehabt! (Che fortuna!)
- Scene (a farm; a vet is called out at night; a story in the Präteritum): «Um drei Uhr nachts klingelte beim Tierarzt das Telefon. Er war hundemüde und hatte einen Frosch im Hals.» «„Kommen Sie schnell“, sagte Frau Kröger, „meine Berta liegt da und schreit!“» «„Sie macht bestimmt wieder aus einer Mücke einen Elefanten“, dachte er.» Frau Kröger had bought the sow on the internet a week before: «Sie hatte die Katze im Sack gekauft.» «Der Verkäufer hatte ihr einen Bären aufgebunden: „Die ist nur gut gefüttert.“» «Ihr Mann fand sowieso, sie habe einen Vogel.» «Im Stall sah der Tierarzt sofort, wo der Hund begraben lag.» «Er schlug zwei Fliegen mit einer Klappe: Er half Berta und wurde dabei wach.» «Um fünf lagen da zehn rosa Ferkel in einer Reihe.»
- Voices: m, one voice.
- Last line: «„Da haben Sie aber Schwein gehabt!“, sagte der Tierarzt. „Gestern hatte ich eins“, sagte Frau Kröger. „Heute habe ich elf.“»
- Grammar: the idioms with animals are the point: «Schwein haben» = avere fortuna, «die Katze im Sack kaufen», «jemandem einen Bären aufbinden», «einen Vogel haben», «zwei Fliegen mit einer Klappe schlagen», «Da liegt der Hund begraben» = lì sta il punto; where Italian has another animal or none; animals that strengthen («hundemüde», «bärenstark»). Recalled: the indicative and the Konjunktiv I after «fand, ...».
- Words: das Schwein, -e; das Ferkel, -; der Frosch, ¨-e; der Bär, -en; die Mücke, -n; die Fliege, -n; der Sack, ¨-e; der Stall, ¨-e; der Tierarzt, ¨-e; schreien, schrie, hat geschrien; aufbinden, band auf, hat aufgebunden. F: «die Fliege» = mosca, and farfallino; «die Mücke» = zanzara; «der Hals» = collo and gola.
- Notes: «Glück haben» and «Schwein haben» (spoken); «einen Frosch im Hals haben»; «aus einer Mücke einen Elefanten machen»; the marzipan pig given at New Year; the eighth note is the expression list.
- Culture: pigs of marzipan bring luck on New Year's Eve.
- Refs: Fondamenti 65 («die Tierärztin»), 86 («begraben»), 97 («wach»), 27, 56 (animals); 32 (strengthening compounds), 13 (Eulenspiegel takes words literally), 39 («das Marzipan»), 31 (Konjunktiv I).

### 60 · C1 · dialogue · 26 lines · ~320 words · Bitte wenden! (Fate inversione!)
- Scene (a car in the rain, a man who knows better, and the voice of the navigator): m: «Ich brauche dich nicht. Ich kenne die Strecke.» f: «Wohin Sie auch fahren, ich finde den Weg. In zweihundert Metern links abbiegen.» m: «Ich fahre geradeaus, egal was du sagst.» f: «Bitte wenden.» m: «Wer auch immer dich gebaut hat, war noch nie in dieser Gegend.» f: «Wie Sie wollen. Die Straße endet in achthundert Metern.» m: «Selbst wenn sie enden würde, käme ich weiter.» f: «Was auch passiert: Bitte bleiben Sie ruhig.» m: «Ich bin ruhig!» f: «So schön die Aussicht auch ist: Das ist ein Fluss.» m: «Das ist eine Abkürzung.» f: «Wie oft ich es auch sage, Sie hören nicht zu.» f: «Bitte steigen Sie aus, solange es noch geht.» m: «Na wunderbar. Nasse Füße! Und was jetzt?»
- Voices: m opens, f ends.
- Last line: «Sie haben Ihr Ziel erreicht. Welches auch immer es war.»
- Grammar: explained: concession: question word + «auch» or «auch immer» = chiunque, ovunque, qualunque cosa, verb last («Wohin Sie auch fahren»), and the main clause goes on in its normal order, as if nothing stood before it («Wohin Sie auch fahren, ich finde den Weg»); «so ... auch» + adjective = per quanto («So schön die Aussicht auch ist»); «egal was», «egal wie» in speech; «selbst wenn», «auch wenn» = anche se; Italian has the congiuntivo, German the indicative.
- Words: die Strecke, -n; die Gegend, -en; die Aussicht, -en; die Abkürzung, -en; das Ziel, -e; wenden, wendete, hat gewendet; abbiegen, bog ab, ist abgebogen; aussteigen, stieg aus, ist ausgestiegen; erreichen, erreichte, hat erreicht; egal. F: «die Abkürzung» = scorciatoia and abbreviazione; «wenden» = fare inversione, girare.
- Notes: «Wie dem auch sei» (Fondamenti 97) is this very form; «Wie Sie wollen»; «Da kommt man nicht weiter»; du and Sie across the two speakers.
- Culture: none.
- Refs: Fondamenti 97 («Wie dem auch sei»), 76 («auch wenn»), 72 («obwohl»), 48 («egal»); 8 (a phone and a road), 10 («solange»), 6 («käme»), 47 (conditions).

### 61 · C1 · portrait · 22 lines · ~320 words · Berlin (Berlino)
- Scene (text, a radio portrait): «Mancher kommt für ein Wochenende nach Berlin, und manch einer ist zwanzig Jahre später immer noch da.» «Sämtliche Klischees über die Stadt stimmen, und das Gegenteil stimmt auch.» «Berlin hat zwölf Bezirke, etliche Zentren und mehr Brücken als Venedig.» «Der Fernsehturm am Alexanderplatz, 368 Meter hoch, ist von allen großen Straßen aus zu sehen.» «Achtundzwanzig Jahre lang ging eine Mauer durch die Stadt. Heute zeigt vielerorts eine doppelte Reihe Steine, wo sie stand.» «Irgendein Kiosk hat immer offen; hier heißt er „Späti“.» «Einige berühmte Museen stehen auf einer Insel in der Spree.» «Die Berliner sind herzlich, aber sie sagen es keinem.» «„Da kann man nicht meckern“ ist das höchste Lob, das man hier hören kann.» Then the bakery, and the round cake with jam that all Germany calls a Berliner.
- Voices: m, one voice.
- Last line: «Den „Berliner“ kennt jeder Bäcker in Deutschland. Nur in Berlin heißt er Pfannkuchen.»
- Grammar: explained: the indefinites: «mancher», «manch einer», «einige», «etliche», «mehrere», «sämtliche», «irgendein», «keiner», alone and before a noun; the adjective after them: after «alle», «beide», «sämtliche», «keine» in «-en» («alle großen Straßen»), after «viele», «einige», «mehrere», «etliche», «wenige» in «-e» («einige berühmte Museen»); «ein Bezirk», «einer» («Einer hat immer offen»).
- Words: der Bezirk, -e; die Mauer, -n; die Reihe, -n; das Gegenteil, -e; die Spree; der Pfannkuchen, -; das Lob, -e; meckern, meckerte, hat gemeckert; sämtlich, etliche, herzlich. F: «die Mauer» = muro outside, «die Wand» = parete; «meckern» = lamentarsi, like a goat.
- Notes: «Da kann man nicht meckern»; «die Berliner Schnauze», rough and warm; «Berliner» and «Pfannkuchen», which elsewhere is a pancake; «Venedig».
- Culture: twelve districts; the television tower, 368 metres, 1969; the Wall, 1961–1989, in one neutral sentence; the Museum Island, World Heritage since 1999; checked with a source: more bridges than Venice (more than 900 against more than 400).
- Refs: Fondamenti 33 («Berliner»), 76 («irgend-»), 50, 40 (adjective endings), 57 (superlative); 18 (portraits), 19 («sein» + «zu»), 26 (genders), 39 (apposition).

### 62 · C1 · interview · 24 lines · ~320 words · Rettet den Genitiv! (Salvate il genitivo!)
- Scene (a local radio studio, rain on the windows; a reporter and the founder of the „Verein zur Rettung des Genitivs“): f: «Herr Doktor Amsel, wozu braucht der Genitiv einen Verein?» m: «Weil er unserer Hilfe bedarf! Wir nehmen uns seiner an, bevor er ausstirbt.» f: «Ist es wirklich so schlimm?» m: «Meines Erachtens ja. Eines Abends sagte mein eigener Sohn: „das Auto von dem Papa“.» f: «Das hat Sie sicher viel Kraft gekostet.» m: «Es hat mich den Schlaf gekostet!» f: «Manche nennen Sie einen Besserwisser.» m: «Dessen bin ich mir bewusst. Ich schäme mich meiner Liebe nicht.» f: «Und wer lehrt die Kinder heute den Genitiv?» m: «Niemand! Deshalb haben wir gestern zur großen Versammlung eingeladen.» f: «Und wie viele sind gekommen?» m: «Ich bin guten Mutes. Aber gestern war ich allein.» f: «Warum denn das?»
- Voices: f opens, m ends.
- Last line: «Na, wegen dem Regen!»
- Grammar: explained: the genitive after a few verbs of high style («bedürfen», «sich annehmen», «sich schämen», «gedenken»), after adjectives («sich einer Sache bewusst sein», «sicher sein») and in fixed phrases («meines Erachtens», «eines Abends», «guten Mutes»); the plain way beside each («brauchen», «sich kümmern um», «meiner Meinung nach»); the pronoun in the genitive («unser», «seiner», «dessen»); two accusatives: «kosten», «nennen», «lehren»; «wegen» + dative, which everybody says, and so does he.
- Words: der Verein, -e; die Rettung, -en; die Kraft, ¨-e; der Mut (no plural); der Besserwisser, -; bedürfen, bedarf, bedurfte, hat bedurft; sich schämen, schämte sich, hat sich geschämt; lehren, lehrte, hat gelehrt; aussterben, stirbt aus, starb aus, ist ausgestorben; bewusst. F: «lehren» = insegnare, «lernen» = imparare; «der Mut» = coraggio.
- Notes: «Das kostet mich den Schlaf»; «sich einer Sache annehmen»; «zur Versammlung einladen»; the last word undoes the whole interview.
- Culture: the dative does take the place of the genitive in speech, after «wegen» above all; in writing the genitive holds.
- Refs: Fondamenti 47, 48 (genitive), 70 («eines Tages»), 81 («sich kümmern um»); 15 («wegen»), 58 (the dative of speech), 55 («der Verein», «die Versammlung»), 43 («dessen»).

### 63 · C1 · revision · Wiederholung (Ripasso)
- Sections: 1 participle phrases (table: phrase of 57, clause with the same sense, Italian); 2 participles, the whole path: before the noun, with a long attribute, in a phrase (table, examples of 12, 51, 57); 3 spoken and written German (table: said, written, example of 58); 4 concession (table: German, Italian, word order after it, examples of 60); 5 indefinites and the adjective after them (table, examples of 61); 6 the genitive after verbs and adjectives, with its plain twin, and the two accusatives (table, examples of 62); 7 the animals (list).
- Practice: five + five on the week.
- Refs: 57–62; 12, 15, 51.

## Week 10

### 64 · C1 · figure · 22 lines · ~320 words · Herr Möller reist nach Süden (Il signor Möller va a sud)
- Scene (text, a radio feature; the past, with a few sentences in the historical present): «Am 3. September 1786, um drei Uhr früh, steigt in Karlsbad ein Herr Möller in die Postkutsche.» «In Wahrheit heißt er Goethe, ist siebenunddreißig, Minister in Weimar und berühmt bis nach Italien.» «Verabschiedet hatte er sich von niemandem, nicht einmal von seinen besten Freunden.» «In Malcesine am Gardasee zeichnete er eine alte Burg. Für einen Spion hielt man ihn dort, und verhaften wollte man ihn auch.» «Gerettet hat ihn ein Mann, der in Frankfurt gearbeitet hatte und die Stadt lobte.» «Vicenza sah er, Venedig, Rom, Neapel und Sizilien, zu Fuß, zu Pferd und zu Schiff.» «In Rom wohnte er bei dem Maler Tischbein und zeichnete selbst, so viel er konnte.» «„Auch ich in Arkadien!“, schrieb er Jahre später über seine „Italienische Reise“.»
- Voices: m, one voice.
- Last line: «Im römischen Kirchenbuch steht Herr Möller als „Filippo Miller“, zweiunddreißig Jahre alt. Italien hatte ihn also fünf Jahre jünger gemacht.»
- Grammar: explained: the whole order of the sentence as a means of style: what stands first (the theme, or the thing to strike), what stands last in the middle (the news), and what may come after the closing verb: comparisons with «als» and «wie», a list, an afterthought; the bracket of verb and participle and how much it can hold; the historical present in a story; recalled: the first place (18), «nicht», the middle (20, 22).
- Words: die Kutsche, -n; die Burg, -en; der Spion, -e; der Maler, -; die Wahrheit, -en; das Pferd, -e; reisen, reiste, ist gereist; zeichnen, zeichnete, hat gezeichnet; verhaften, verhaftete, hat verhaftet; loben, lobte, hat gelobt; in Wahrheit. F: «zeichnen» = disegnare, «malen» = dipingere; «die Burg» = castello fortified, «das Schloss» = castello, palazzo, and serratura.
- Notes: «für einen Spion halten» (30); «zu Fuß, zu Pferd, zu Schiff»; «Kennst du das Land, wo die Zitronen blühn», the line he had written before he ever saw them; «das Kirchenbuch».
- Culture: Goethe left Karlsbad on 3 September 1786 as Johann Philipp Möller; the drawing of the castle at Malcesine, told by himself; Rome, at Tischbein's on the Corso; back in 1788; checked with a source: the parish register of Santa Maria del Popolo, 1787, has him as „Filippo Miller“, German, aged thirty-two (he was thirty-seven); it is not known here that it calls him a painter, so do not say it.
- Refs: Fondamenti 82 («das Gedicht», «der Dichter»), 51 (a journey told), 44 (indirect question), 100 («sich verabschieden»); 18 (first place), 20, 22 (the middle), 30 («halten für»), 39 («als»), 54 («malen»).

### 65 · C1 · debate · 24 lines · ~320 words · Eine Decke oder zwei? (Una coperta o due?)
- Scene (a radio debate, very formal, Sie; a gentleman for one big blanket on the double bed, a lady for two): m: «Meine Damen und Herren, meines Erachtens gehört zu einem Ehebett eine einzige Decke.» f: «Mit Verlaub, Herr Kollege: Zum einen friert dabei immer einer, zum anderen ist es immer derselbe.» m: «Einerseits mag das stimmen, andererseits schläft halb Europa so.» f: «Halb Europa hat allerdings auch wärmere Nächte.» m: «Dennoch: Zwei Decken sind keine Ehe, sondern eine Nachbarschaft.» f: «Eine gute Nachbarschaft ist immerhin etwas Schönes.» m: «Folglich könnte man auch gleich zwei Zimmer nehmen!» f: «Kein schlechter Gedanke. Wer schnarcht, sollte ihn jedenfalls prüfen.» m: «Schnarchen gehört nicht zum Thema!» f: «Hingegen gehört es zu Ihnen.» m: «Ich fasse zusammen: Die Liebe braucht nur eine Decke.»
- Voices: m opens, f ends.
- Last line: «Einverstanden. Dann nimm dir heute Nacht bitte eine eigene, Georg!»
- Grammar: explained: the words that build an argument and where they stand: «einerseits ... andererseits», «zum einen ... zum anderen», «allerdings» = però, a dire il vero, «dennoch» = ciononostante, «hingegen» = invece, «folglich», «demnach» = quindi, «immerhin» = se non altro, «jedenfalls»; they are adverbs: in first place they push the subject behind the verb, in the middle they slip in; «mag ... stimmen, aber» = sarà anche vero, ma; the change from Sie to du is the twist.
- Words: die Decke, -n; das Ehebett, -en; die Ehe, -n; der Gedanke, -n; das Thema, die Themen; schnarchen, schnarchte, hat geschnarcht; frieren, fror, hat gefroren; zusammenfassen, fasste zusammen, hat zusammengefasst; gehören zu, gehörte, hat gehört; allerdings, immerhin. F: «die Decke» = coperta, soffitto, tovaglia; «hingegen» = invece.
- Notes: «mit Verlaub», courtesy with a sting; «unter einer Decke stecken» = essere d'accordo di nascosto; «meines Erachtens» (62); «derselbe».
- Culture: in Germany a couple sleeps as a rule under two separate duvets.
- Refs: Fondamenti 75 («zwar ... aber»), 80, 84 («trotzdem», «jedoch»), 48 («dieselbe»); 2 (conjunctions in two parts), 9 («frieren»), 26 («die Nachbarschaft»), 27 («einverstanden»), 38 («mag»), 62 («meines Erachtens»).

### 66 · C1 · word · 22 lines · ~320 words · Das letzte Wort (L'ultima parola)
- Scene (a couple and the Sunday crossword; a story in the present): «Jeden Sonntag nach dem Frühstück lösen Herr und Frau Winkler zusammen das Kreuzworträtsel.» «Er liest vor, sie kommt selten zu Wort.» «Fragt er etwas, fällt er sich selbst mit der Antwort ins Wort.» «Kaum hat sie einen Fluss gefunden, nimmt er ihr das Wort aus dem Mund.» «Ein ernstes Wort hat sie schon oft mit ihm geredet, aber gute Worte helfen bei ihm nicht.» «Nur einmal hat er sein Wort gebrochen und einen ganzen Sonntag geschwiegen: Da war er erkältet.» «Heute fehlt nur noch ein Wort, unten rechts.» «Mit anderen Worten: Es wird ernst.» «„Hat immer recht, sieben Buchstaben“, liest er vor. „Das ist leicht: Ehemann.“» «Sie zählt nach, ohne ein Wort zu sagen, und lächelt.»
- Voices: f, one voice.
- Last line: «Dann nimmt sie ihm den Stift aus der Hand, schreibt „Ehefrau“ und hat, wie immer, das letzte Wort.»
- Grammar: explained: two plurals, two senses: «die Wörter» (one by one: in a dictionary) and «die Worte» (connected: what somebody says); the family: «das Wörterbuch», «der Wortschatz», «das Sprichwort», «wörtlich», «wortlos», «antworten», «die Antwort»; the idioms are the point; recalled: the condition with the verb first («Fragt er etwas, ...»).
- Words: das Wort, ¨-er; das Kreuzworträtsel, -; der Stift, -e; der Buchstabe, -n; der Mund, ¨-er; die Antwort, -en; lösen, löste, hat gelöst; brechen, bricht, brach, hat gebrochen; raten, rät, riet, hat geraten; erkältet, ernst. F: «raten» = indovinare and consigliare; «der Stift» = matita, penna; «ernst» = serio.
- Notes: «jemandem ins Wort fallen»; «zu Wort kommen»; «jemandem das Wort aus dem Mund nehmen»; «Wort halten» (30) against «sein Wort brechen»; «recht haben»; the eighth note is the expression list.
- Culture: none.
- Refs: Fondamenti 36 («jedes Wort»), 95 (the verb first); 30 («Wort halten»), 48 («der Buchstabe», «das Wörterbuch»), 13 (to take at one's word), 10 («kaum»).

### 67 · C1 · speech · 22 lines · ~320 words · Eine Abschiedsrede (Un discorso d'addio)
- Scene (a farewell speech before family and friends in a courtyard; until the last word everybody would take the one who leaves for an old uncle): «Liebe Familie, liebe Freunde, wie schnell die Zeit vergeht!» «Einundzwanzig Jahre war er bei uns, und was haben wir nicht alles mit ihm erlebt!» «Nie hat er sich beklagt, höchstens ein wenig gehustet, morgens, im Winter, bei Kälte.» «Getrunken hat er immer gern, in den letzten Jahren leider zu viel.» «Was für eine Freude, wenn er nach langem Zureden doch noch in Gang kam!» «Er brachte uns nach Italien, auch wenn er am Brenner eine lange Pause brauchte.» «Die Kinder sind auf ihm groß geworden. Er roch immer ein bisschen nach Hund.» «Man sage nicht, er sei alt gewesen. Er war erfahren.» «Möge er es gut haben, dort, wo er jetzt hinkommt.» «Es lebe die Erinnerung!»
- Voices: m, one voice.
- Last line: «Lieber alter Freund, danke für dreihunderttausend Kilometer. Roste in Frieden!»
- Grammar: explained: the Konjunktiv I of wishes and orders: «Es lebe ...!» = viva, «Möge er ...» = possa, «Man nehme ...» (old recipes), «Gott sei Dank», «Man sage nicht ...» = non si dica; exclamations: «Wie schnell die Zeit vergeht!» with the verb last, «Was für eine Freude!», «Was haben wir nicht alles erlebt!» where «nicht» denies nothing; the figures of a speech: three members, the pause, the repeated beginning.
- Words: der Abschied, -e; die Rede, -n; der Frieden (no plural); die Freude, -n; die Kälte (no plural); sich beklagen, beklagte sich, hat sich beklagt; husten, hustete, hat gehustet; rosten, rostete, ist gerostet; vergehen, verging, ist vergangen; erfahren. F: «erfahren» as an adjective = esperto; «rosten» = arrugginire, «rösten» = tostare.
- Notes: «in Gang kommen», of an engine and of a person; «jemandem gut zureden»; «Ruhe in Frieden» behind the last word; «trinken», of a man and of an engine.
- Culture: the car as a member of the family.
- Refs: Fondamenti 100 («der Abschied»), 97 («Wie dem auch sei», wishes), 22, 57 (exclamations), 62 («Stell dir vor»); 5 («was für ein»), 24 («husten»), 29 («erfahren», Konjunktiv I), 30 (a speech), 48 («vergehen»).

### 68 · C1 · dialogue · 24 lines · ~320 words · Zwei Kommas (Due virgole)
- Scene (a bakery; on the pavement a board in capitals, DER CHEF SAGT DER LEHRLING BACKT AM BESTEN; the master baker and a customer, a retired teacher): m: «Guten Morgen, Frau Sommer! Was darf es heute sein?» f: «Zwei Brötchen, und ein Komma für Ihr Schild. Oder zwei.» m: «Wieso denn? Das hat mein Lehrling geschrieben, und jeder versteht es.» f: «Eben nicht! Mit einem Komma heißt es: Der Chef sagt, der Lehrling backt am besten.» m: «Was? Das habe ich nie gesagt!» f: «Mit zwei Kommas heißt es: Der Chef, sagt der Lehrling, backt am besten.» m: «Das klingt schon viel richtiger. Zwei Kommas bitte!» f: «Ihr Lehrling hat mir gestern ein Stück Apfelkuchen angeboten. Für ein einziges Komma!» m: «Der Junge lernt schnell! Und was machen wir jetzt?»
- Voices: m opens, f ends.
- Last line: «Das kommt ganz darauf an, wie groß heute mein Brötchen ist.»
- Grammar: explained: the commas, by grammar and never by breath: always before and after a subordinate or relative clause, around an apposition and an inserted clause, before «sondern», «aber», «denn», before «um / ohne / statt ... zu»; as a rule none before «und», «oder», «sowie», none after a time or a place put first («Heute Morgen kam ...», where Italian may have one), none after «Mit freundlichen Grüßen»; how a comma changes who speaks; recalled: „ and “.
- Words: das Komma, -s; der Lehrling, -e; die Regel, -n; der Punkt, -e; der Satz, ¨-e; backen, backte, hat gebacken; setzen, setzte, hat gesetzt; klingen, klang, hat geklungen; ankommen auf, kam an, ist angekommen; wieso, richtig. F: «der Lehrling» = apprendista, «der Lehrer» = insegnante; «das Komma», also in numbers (3,5 is «drei Komma fünf»).
- Notes: «Das kommt darauf an» = dipende; «Eben nicht!»; «einen Punkt machen», «Punkt!»; «er backt» and «er bäckt» both good.
- Culture: apprentices learn in the firm and at school at the same time, for two to three and a half years.
- Refs: Fondamenti 33, 38 (commas in notes), 83 («backen»), 92 («Was darf es sein?»); 13 («der Bäcker»), 26 («-ling»), 3 (infinitive clauses), 36 (receiving), 43 (relative clauses).

### 69 · C1 · letter · 22 lines · ~320 words · Liebe Leserin, lieber Leser (Cara lettrice, caro lettore)
- Scene (text, the author's farewell in a letter): «Liebe Leserin, lieber Leser, du hast neunundsechzig Texte gelesen, und bei einigen hast du hoffentlich gelacht.» «Vor zehn Wochen hast du einen Mann getroffen, für den es kein „Geht nicht“ gab. Inzwischen geht bei dir fast alles.» Go now to real German: a newspaper, whose Konjunktiv holds no more secrets; a novel with a dictionary beside it, but opened only every tenth word; a radio in the kitchen; a letter to an office, if need be. «Wer Fehler macht, der spricht, und wer spricht, der lernt.» The active wave goes on after tomorrow, a text a day, up to this one. «Danach wartet der dritte Kurs auf dich, und mit ihm wartet kein neuer Berg, sondern die Aussicht.» «Ich wünsche dir Geduld mit den Artikeln, Freude am Lesen und immer jemanden, mit dem du reden kannst.» «Alles Gute und herzliche Grüße».
- Voices: f, one voice.
- Last line: «Hals- und Beinbruch! Keine Angst: Das ist auf Deutsch ein Glückwunsch.»
- Grammar: recalled: the formulas of letters from the coldest to the warmest («Mit freundlichen Grüßen», «Viele Grüße», «Herzliche Grüße», «Alles Liebe»); «wünschen» + dative + accusative; relative clauses, «wer ..., der», two-part conjunctions, the whole course. Nothing new.
- Words: die Leserin, -nen; der Leser, -; der Bruch, ¨-e; der Glückwunsch, ¨-e; das Geheimnis, -se; der Fehler, -; wünschen, wünschte, hat gewünscht; lachen, lachte, hat gelacht; hoffentlich, herzlich. F: «der Glückwunsch» = augurio, congratulazione; «Hals- und Beinbruch» is no curse: in bocca al lupo.
- Notes: «Hals- und Beinbruch!» and what one answers («Danke!»), with the first word cut short by the hyphen; «Freude an» + dative; «Geduld mit»; the third course, called Padronanza in Italian.
- Culture: none.
- Refs: Fondamenti 80 (letters), 99, 100 (the end of the first course); 1 («gehen»), 7 (the first week), 60 («die Aussicht»), 53 («der Fehler»).

### 70 · C1 · revision · Wiederholung (Ripasso)
- Sections: 1 the connectors of an argument (table: word, sense, Italian, where it stands, example of 65); 2 the whole sentence: first place, bracket, middle, after the verb (table with one sentence of 18, 20, 22, 64 each); 3 the Konjunktiv I and II, everything they do: report, wish, politeness, unreal, almost (table, examples of 6, 29, 34, 67); 4 commas (table: where always, where never, against Italian, examples of 68); 5 greetings and formulas from the coldest to the warmest (table, examples of 50 and 69); 6 the families of the ten word lessons (one list: gehen, ziehen, Wurst, Kopf, halten, Hand, the colours, treffen, the animals, Wort).
- Practice: five + five on the course, and a closing line.
- Refs: 64–69 and the revision lessons before; Fondamenti 98.

## After the lessons

The book of the course, as in the other Marea courses: `content/de/appendix-perfectionnement.it.txt`, with the introduction (`== intro`), the grammar appendix (`== grammar`, the tables of the revision lessons), the grammar index (`== index`) and the expressions of the ten word lessons (`== phrases`). Models: `content/ru/appendix-perfectionnement.it.txt`, `content/nl/appendix-perfectionnement.it.txt`. Written after lesson 70, checked with check_de.py.

All the facts the blocks leaned on were checked with a source on 2026-12-23: Duisburg "gilt als" the largest inland port of the world (4: the port's own claim, so keep "gilt als"); a train is on time when less than six minutes late (15); some 1,500 kinds of sausage (16); the lark ban in Saxony in 1876, the pastry after it, 400,000 larks sold in 1720 (18); the slogan of Baden-Württemberg, 1999 to 2021 (32); Bach's four weeks that became about four months, the many strange notes (33); the Grimms' "up to ten years", volume one "a–biermolke", Jacob's death at „Frucht“, the last word „Zypressenzweig“ (48); the Nuremberg sausage, seven to nine centimetres (54); the height of the hedge, which each club sets for itself, 1.20 m in Hanover (55, an invented club); Berlin 960 bridges or more, Venice about 400 (61); Goethe in the Roman parish register as Filippo Miller, 32 (64). Not looked up: the other dates of the portraits and figures.
