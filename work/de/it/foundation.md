# German for Italian speakers · Foundation plan (100 lessons)

Standard German as it is written and spoken in Germany today (the spelling since 1996, ß after a long vowel), with a few lessons in Austria (67, 92) and in Switzerland (62, 71, 84), where the words that differ are named as such. Everyday modern life: bakeries, flats, trains, offices, parks, phones. Translations, notes and everything else in Italian. Levels: A1 1–25, A2 26–50, B1 51–75, B2 76–100.

This plan applies `work/PATTERNS.md` (how Assimil builds a course, measured in the books) to German for Italians. Read it first, then `work/BRIEF.md` and `work/de/it/writer.md`. The order of the grammar follows our notes on the Assimil German book of 100 lessons (`work/analysis/german-ease-01-50.md`, `german-ease-51-100.md`; the book itself is never opened), nearly lesson by lesson: only the order, the sizes and the kinds of notes come from it, no scene, joke or sentence. What we moved for an Italian is listed under the table. Pronunciation key: `content/de/pronunciation.md`. How nouns and verbs are written: `content/FORMAT.md`, "German".

In this file every bullet is one line, never wrapped, so that `python3 -I work/tools/check_de.py work/de/it/foundation.md` reads every German quotation, gender, plural and verb form in it. Keep it so.

## How to read a lesson block

- Header: `### N · level · lines · ~words · German title (Italian title)`. Words = German words in the dialogue, the aim of the length curve (`python3 -I work/tools/lengthen_check.py --target foundation N` prints aim, minimum, maximum and the most lines). A revision dialogue is not measured: about the words of the lessons before it, or a little more.
- **Scene**: place, people and the main lines. A small scene complete in itself: no continuing story, no recurring cast; the only story in two parts is 58–59. Lessons 1–5 end plainly, humour starts at 6. The German in a block shows the sense and the grammar: keep the grammar step and the twist, fill in the lines between, sharpen the rest. Names belong to one lesson, with no surname history: those in the blocks are known to the figure tool.
- **Voices**: who opens and who ends, f or m. Speakers alternate, one per line: with an even number of lines the second speaker ends, with an odd number the one who opened. The line counts of the headers are chosen for that: if you change the count, change it by two.
- **Last line**: the twist, word for word. No earlier line says it or gives it away.
- **Grammar**: *seen* = in the dialogue for the first time as a fixed phrase; its note says only what it is and that it will come back ("lo vedremo più avanti"). *Explained* = a note explains it properly. *Recycle* = earlier forms to use again. A revision lesson lists its sections: there stand the full tables.
- **Words**: the lesson's new words that matter, nouns with article and plural, strong verbs with their forms (from 36 the participle, from 64 the simple past too). **F** = a false friend or a trap for Italians, to put in a note.
- **Notes**: subjects for the notes besides the grammar. Four to eight notes in all, in the order of the dialogue: choose, never list them all if the dialogue does not have the words.
- **Sounds**: pronunciation points (`sounds.it`). **Culture**: the cultural note's subject, or none; only what the block says is certain: "to check with a source" means that the reviewer checks it before it is published, or cuts it. **Aside**: the author's words (`aside.it`), when there are some.
- **Refs**: the earlier lessons the notes point back to; in a revision lesson, the lessons it draws on (each dialogue line has its own `refs:`).

Throughout: «Sie» = lei, always with a capital, and Italian lei in the translations; «du» = tu, «ihr» = voi among friends; one form per speaker through the lesson. The traps that come back in notes again and again ("ricorda: ...", "come nella lezione N"): the gender that is not the Italian one; the verb second and the subject behind it (heute habe ich, never «heute ich habe»); the verb last after dass, weil, wenn; the case a verb wants (helfen + dative); «haben» or «sein» and the participle that never agrees; where and where to; the Umlaut that makes another word. From lesson 76 forms already met are no longer annotated; each lesson adds one to three constructions and many expressions.

## The grammar path at a glance

*Seen*: in a dialogue as a fixed phrase. *Brings*: the lesson that explains it. *Completes*: later lessons that add to it. *Reviews*: the revision lessons with its tables.

| Topic | Seen | Brings | Completes | Reviews |
|---|---|---|---|---|
| Capitals of nouns, «Sie» = lei | – | 1 | 2, 25 (Ihr) | 7 |
| Verb second; yes/no question; question word | 1 | 2 | 12 (inversion), 25 (the full rule) | 7, 14, 28 |
| Present: ich -e, Sie -en, er -t, du -st, ihr -t | 1 | 2 (ich, Sie), 3 (er) | 6 (sie, plural), 8 (du), 10 (ihr, wir), 13 (-e-) | 7, 14 |
| sein, haben | 1 | 2, 9 | 13 | 14 |
| Gender: der, die, das; ein, eine; er, sie, es | 1 | 3 | 5 (compounds), 6 (plural die) | 7, 14 |
| Plural of nouns | 1, 4 | 6, 8 | 13 (Umlaut) | 14 |
| möchten; the infinitive at the end | 1 | 4, 8 | 26 | 14, 35 |
| nicht, kein | – | 5, 9 | 16 (keinen), 34 (weder ... noch) | 14 |
| Possessives: mein, sein, ihr, Ihr, unser, euer | 5, 18 | 5, 23 | 25 (Ihr), 32 (standing alone), 54 (euer) | 28, 56 |
| Orders: Sie, du, ihr, wir | – | 5, 11, 13, 19 | 53 (Seien Sie!), 83 (Lies!) | 14, 21 |
| Separable verbs | – | 11 | 12, 20, 29 (after a modal), 43 (participle), 66 (with zu) | 14, 21, 49 |
| Accusative | 1 (schönen Tag), 2 (Freut mich) | 16 | 22 (für), 24 (ihn, sie, es), 33 (prepositions) | 21, 28 |
| Strong verbs: vowel in the present | 16 | 18 | 22 (wird), 83 (orders) | 21 |
| Numbers, ordinals, dates, years | 1, 15 | 9, 17 | 22 (dates), 51 (years) | 21, 28 |
| The clock | – | 16 | 20 (vor, nach), 25 (halb), 52 (Viertel) | 21, 28, 56 |
| Present with schon, seit | 18 | 19 | 66 (seit, vor) | 21, 70 |
| zu + infinitive | – | 19, 26 | 50 (um ... zu), 65 (after a noun), 66 (anzurufen) | 28, 56 |
| Perfekt | 17, 19 | 20 (first look), 36 | 40 (no ge-), 43 (sein, separable, strong), 46 (-ieren) | 42, 49 |
| Modal verbs | 23 (mag) | 26, 27, 30, 31, 32 | 29 (the family), 65 (simple past) | 35, 70 |
| Clause with the verb last: wer, dass, was | 31 | 33, 34 | 38 (wenn), 44 (indirect question), 54 (weil), 57 (als), 66 (damit), 72 (obwohl), 76 (ob), 79, 83 (time) | 35, 56, 63, 77, 84 |
| Adjective, first step: nominative | 18 | 18, 35 | – | 35 |
| Adjective, second step: after der, ein in accusative and dative | 32 | 40 | 47, 48 (genitive) | 49 |
| Adjective, third step: with no article | 31 | 50 | 53 (dative, adjective as a noun), 69 (etwas Neues) | 56 |
| Dative | 6 (Ihnen), 12 (am), 29, 31, 32, 34 | 37 (pronouns) | 38 (helfen), 39 (articles, prepositions), 40 (plural, gefallen) | 42, 49 |
| Where, where to: the nine prepositions | 25, 26 | 41 | 44 (stehen, stellen, liegen, legen), 45 (sitzen, sich setzen) | 42, 49, 56 |
| war, hatte | – | 45, 46 | 57 (als) | 49 |
| Reflexive verbs | 38 | 45 | 62 (dative), 66, 75 (with a preposition) | 63, 77 |
| Genitive; weak nouns | 37 (Herrn) | 47 | 48 (feminine, plural), 61 (weak nouns) | 49 |
| Future with werden | – | 55 | 89 | 56, 91 |
| Comparative and superlative | 40 | 57 | 58 (so ... wie), 59 (immer), 60, 62 (am ... -sten) | 63 |
| Präteritum (simple past) | 45, 46, 52 | 64 | 65 (modals), 68 (strong, mixed), 82 (in a text) | 70 |
| Question words in the cases | 23 (wen) | 39 (wem), 68 (wessen) | – | 28, 70 |
| Relative clause | 34 (was) | 72 | 73 (dative, preposition, dessen) | 77 |
| Verbs with a preposition; da-, wo- | 45 | 74 (da-), 75 | 79, 80, 81 (wo-), 89 (darauf, dass) | 77, 84, 91 |
| Pluperfect | – | 83 | – | 84 |
| Passive | – | 85 | 86 (von, durch, es wird), 87 (past), 88 (Perfekt, state), 90 (with a modal) | 91 |
| Konjunktiv II | 1 (möchten) | 92 | 93 (würde, wenn), 94 (past), 95 (als ob) | 98 |
| Konjunktiv I | – | 96 | – | 98 |
| je ... desto; the little words | 10 (denn), 19 (doch), 41 (ja) | 97 | – | 98 |

Moved for an Italian, against the book: «halb» already in 25 (Italian counts the half after the hour, German before the next one), the reflexive verb in 45 with its «haben», «gefallen» and «fehlen» beside piacere and mancare (40, 75), «lassen» = far fare in 69, the four ways to say "si" in 91. As in the book, the relative clause (72–73) comes before the passive (85–90) and the Konjunktiv II (92–95).

## Week 1

### 1 · A1 · 10 lines · ~35 words · Zwei Brötchen, bitte! (Due panini, per favore!)
- Scene (a bakery, early morning): a customer buys two rolls and a coffee with milk and no sugar, pays, says goodbye. Written: the model 001.txt.
- Voices: f (baker) opens, m (customer) ends.
- Last line (plain): «Auf Wiedersehen und schönen Tag!»
- Grammar: seen: «möchten» (lessons 4, 8); «schönen Tag» (an ending: lesson 16); the plural that does not change (lesson 6). Explained: every noun has a capital; «Sie», the polite lei, with a verb in «-en» (more in 2); how the course writes a noun: article and plural.
- Words: das Brötchen, -; der Kaffee, -s; die Milch (no plural); der Zucker (no plural); der Euro, -s; gern, auch, mit, ohne, zwei, vier, hier. F: «Danke» alone, when something is offered, means no: to accept, «Ja, bitte».
- Notes: «Guten Morgen» and its hours; «bitte» in its three uses; «gern»; «Das macht vier Euro»; «Auf Wiedersehen» and «Tschüss».
- Sounds: how to read the figured line (bold, ‣, ë); z = ts, w = v; ö.
- Culture: the bakery, open early and in many towns on Sunday morning; the names of the roll: Brötchen, Schrippe, Semmel, Wecken.
- Aside: welcome; nothing to learn by heart.
- Refs: none.

### 2 · A1 · 9 lines · ~38 words · Ist hier frei? (È libero qui?)
- Scene (a train compartment): a man asks if the seat is free; he and the woman beside him say where they come from, their names and their work. Written: the model 002.txt.
- Voices: m (traveller, a cook) opens, m ends.
- Last line (plain, with a smile): «Und ich lerne Deutsch!»
- Grammar: explained: the verb second in a statement, first in a yes/no question, right after the question word («Woher kommen Sie?»); «ich» with «-e», «Sie» with «-en», the pronoun always said; «ich bin», «Sie sind»; people in «-in» (der Lehrer, die Lehrerin); no article before a job.
- Words: kommen, heißen, lernen, sein; woher, aus, frei; der Koch, ¨-e; der Lehrer, -; die Lehrerin, -nen; der Student, -en; Deutsch, Italienisch. F: «ich heiße» has no "mi".
- Notes: «Ist hier frei?» as a formula; «aus» for the origin; «Freut mich»; the letter ß.
- Sounds: ei = ai, ie = long i, eu = oi; the two sounds of ch (ich, Koch); h at the start; final g said k.
- Culture: seats and reservations on long-distance trains; asking «Ist hier frei?» also at a shared table.
- Refs: 1 («Sie», «bitte»).

### 3 · A1 · 9 lines · ~40 words · Was ist das? (Che cos'è?)
- Scene (a flea market): a buyer asks about one thing after another: «Das ist eine Lampe. Sie ist alt.» «Und das? Ist das ein Stuhl?» «Nein, das ist ein Tisch. Er ist klein.» «Und das Bild? Ist es auch alt?» «Nein, es ist neu.» «Was kostet die Lampe?» «Zwanzig Euro.»
- Voices: f (buyer) opens, f ends.
- Last line (plain): «Gut, ich nehme die Lampe!»
- Grammar: explained: the three genders: der, die, das; ein, eine, ein; «er», «sie», «es» for things too, by the gender of the noun; «das» = questo, quello, ciò; the third person in «-t» (kostet), with the exception «ist»; the adjective after «sein» never changes.
- Words: die Lampe, -n; der Tisch, -e; der Stuhl, ¨-e; das Bild, -er; der Flohmarkt, ¨-e; kosten, nehmen; alt, neu, klein, schön, gut. F: «alt» = vecchio, antico, never alto (hoch, groß).
- Notes: the gender is not the Italian one (la lampada is «die Lampe», but la sedia is «der Stuhl»): learn the article with the noun; «Was kostet ...?»; «auch» again; «Gut» alone = va bene.
- Sounds: st and sp at the start said št, šp (Stuhl); long and short vowels (Tisch and Stuhl).
- Culture: the flea markets, on Saturdays or Sundays in most cities; haggling is normal there and only there.
- Refs: 1 («Euro»), 2 (question order, «ist»).

### 4 · A1 · 11 lines · ~42 words · Drei Kugeln Eis (Tre palline di gelato)
- Scene (an ice-cream parlour): the waitress takes an order: «Becher oder Waffel?» «Eine Waffel, bitte.» «Eine Kugel oder zwei?» «Drei Kugeln: Schokolade, Vanille und Zitrone.» «Mit Sahne?» «Nein, danke. Und ich trinke ein Wasser.» He has already drunk the water and asks for the ice cream.
- Voices: f (waitress) opens, f ends.
- Last line (plain): «Das Eis kommt sofort!»
- Grammar: explained: «ich möchte», «Sie möchten» = vorrei, vorrebbe, desidera (its infinitive at the end of the sentence comes in 8); «ich» with «-e» on every regular verb (ich trinke, ich nehme); «oder»; the present for something about to happen («kommt sofort»); «-chen» makes small things, always neuter (das Brot, das Brötchen). Seen: the plural in «-n» (Kugeln: lesson 6).
- Words: das Eis (no plural); die Kugel, -n; der Becher, -; die Waffel, -n; die Schokolade, -n; die Zitrone, -n; die Sahne (no plural); das Wasser (no plural); trinken, sofort, oder, drei. F: «die Kugel» is any ball: a scoop, a marble, a bullet.
- Notes: «Drei Kugeln Eis»: no "di" between the measure and the thing; «ein Eis» = un gelato (and das Eis = il ghiaccio); «möchte» is politer than "voglio"; «Und ich trinke ein Wasser».
- Sounds: sch, one sound (Schokolade); s before a vowel is the s of rosa (Sahne, sofort).
- Culture: the Eiscafé, opened by families from the Veneto valleys in the twentieth century; Spaghettieis, by most accounts invented in Mannheim in 1969 by Dario Fontanella.
- Refs: 1 («möchten», «mit», «ohne»), 3 (genders).

### 5 · A1 · 11 lines · ~45 words · Mein Koffer (La mia valigia)
- Scene (the luggage belt of an airport): two travellers want the same black suitcase. «Entschuldigen Sie, das ist mein Koffer!» «Nein, das ist mein Koffer. Er ist schwarz und neu.» «Wie heißen Sie?» «Ich heiße Braun.» «Hier steht nicht Braun, hier steht Fischer.» He says sorry, she thanks him: her handbag nearly stayed on the belt.
- Voices: m (Herr Braun) opens, m ends.
- Last line (plain, with a smile): «Und wo ist mein Koffer?»
- Grammar: explained: «nicht» before the word it denies, after the verb; «mein», «meine», «mein» like «ein», «eine», «ein»; the polite order: verb first, then «Sie» («Warten Sie!», «Entschuldigen Sie!»); a compound takes the gender of its last part (die Hand + die Tasche: die Handtasche). Seen: «Ihre Tasche» (lesson 25).
- Words: der Koffer, -; die Tasche, -n; die Handtasche, -n; der Flughafen, ¨-; der Name, -n; warten, stehen, heißen; schwarz, wo, nicht. F: none.
- Notes: «Hier steht ...» = qui c'è scritto (letteralmente "sta"); «Entschuldigung»: scusi, and the many nouns in «-ung», all feminine; «Wie heißen Sie?»; no article before «mein» (mein Koffer = la mia valigia).
- Sounds: the stress of a compound falls on its first part (Handtasche, Flughafen); d at the end of «Hand» said t.
- Culture: none.
- Refs: 2 («heißen»), 3 (ein, eine; er for a thing).

### 6 · A1 · 10 lines · ~48 words · Die Kinder sind laut (I bambini fanno rumore)
- Scene (a stairwell in the evening): a neighbour greets Frau Klein: «Guten Abend, Frau Klein! Wie geht es Ihnen?» «Danke, gut. Und Ihnen?» «Es geht. Ihre Kinder sind heute sehr laut.» «Meine Kinder? Nein, sie sind nicht laut.» «Nicht laut? Sie singen und tanzen, und es ist spät!»
- Voices: m (neighbour) opens, f (Frau Klein) ends.
- Last line (the first twist of the course): «Meine Kinder schlafen. Das ist mein Mann!»
- Grammar: explained: the plural has one article for all, «die», and «meine»; «sie» = loro, with the verb in «-en» (sie singen, sie sind): «sie», «Sie» and «sie» (lei) told apart by the verb and the capital; «es» as a subject with no meaning (es ist spät, es geht). Seen: «Wie geht es Ihnen?» («Ihnen» is a dative: lesson 37).
- Words: das Kind, -er; der Mann, ¨-er; die Frau, -en; der Abend, -e; singen, tanzen, schlafen; laut, spät, müde, sehr, heute, immer. F: «der Mann» and «die Frau» are also husband and wife.
- Notes: «Wie geht es Ihnen?» and the answers «Gut», «Es geht»; «Frau Klein» = la signora Klein, no article; adjective and adverb have one form (laut = rumoroso, ad alta voce); the plural must be learnt noun by noun.
- Sounds: au (laut, Frau); ä long (spät); -er at the end (Kinder).
- Culture: the quiet hours at night (Nachtruhe), as a rule from ten in the evening to six in the morning, written in most house rules.
- Aside: tomorrow the first revision lesson: nothing new, everything in order.
- Refs: 3 (articles), 5 («mein», «nicht»).

### 7 · A1 · revision · 10 lines · Wiederholung (Ripasso)
- Scene (a taxi at the kerb): a woman gets in: «Guten Abend! Sind Sie frei?» The driver is glad to talk: where she comes from, if she is a student, that he is learning Italian. At last he asks what she wants: «Ich möchte ... Das Hotel heißt Adler.»
- Voices: f (passenger) opens, m (driver) ends.
- Last line: «Das Hotel Adler? Das ist hier!»
- Sections: 1 reading: the vowels with two dots, ei / ie / eu, z, w, v, s, sch, st, the two ch (table with a met word each); 2 long and short vowels; 3 the present: -e, -t, -en, with «sein» (the persons met; du and ihr come next week); 4 the three genders and the articles der / die / das / die, ein / eine / ein, mein / meine / mein (table); 5 «er», «sie», «es», «sie», «Sie» (table: who is who); 6 the place of the verb: statement, yes/no question, question word; 7 capitals, compounds and «-chen»; 8 the greetings and «bitte».
- Refs: 1–6.

## Week 2

### 8 · A1 · 11 lines · ~54 words · Kochst du gern? (Ti piace cucinare?)
- Scene (the kitchen of a shared flat): a student interviews a candidate for the free room: «Hallo! Wie heißt du?» «Ich heiße Paul. Das Zimmer ist sehr schön!» «Kochst du gern?» «Ja, sehr gern! Ich koche Suppe, Fisch, Pasta.» «Und putzt du auch gern?» «Nein, nicht so gern. Aber ich möchte hier wohnen!» «Was möchtest du trinken?» «Etwas Wasser, bitte.»
- Voices: f (flatmate) opens, f ends.
- Last line: «Du kochst, und wir essen: Das Zimmer ist frei!»
- Grammar: explained: «du», the tu, with «-st» (du kochst, du möchtest; du heißt, du putzt: after s, ß, z only «-t»); «möchten» + the infinitive at the end of the sentence («Ich möchte hier wohnen»); the verb with «gern» = mi piace + infinito («Ich koche gern»); how plurals are given: no rule, five endings.
- Words: das Zimmer, -; die Küche, -n; die Suppe, -n; der Fisch, -e; kochen, putzen, wohnen, spielen, essen; etwas, groß, aber. F: «putzen» = pulire, never puzzare.
- Notes: «du» among young people from the first word; «Wie heißt du?»; «etwas Wasser» = un po' d'acqua; «nicht so gern», a polite no; «Pasta» and what Germans call «Nudeln».
- Sounds: ü short (Küche): lips of u, tongue of i; u and ü are two letters.
- Culture: the WG (Wohngemeinschaft), the shared flat: a room each, one kitchen, a cleaning plan on the fridge; the interview is called "casting".
- Refs: 1 («gern»), 4 («möchte»), 6 (plurals).

### 9 · A1 · 12 lines · ~57 words · Haben Sie Kleingeld? (Ha spiccioli?)
- Scene (a car park, at the ticket machine): «Entschuldigung, haben Sie Kleingeld? Ich habe keine Münzen.» «Wie viel brauchen Sie?» «Zwei Euro.» «Ich habe eins, zwei, drei ... zwölf Cent!» «Das ist nicht genug. Ich habe eine Karte, aber der Automat ist alt.» They look for a coin in the car, under the seat; then she asks: «Ist heute nicht Sonntag?»
- Voices: m (driver) opens, f (passer-by) ends.
- Last line: «Heute ist Sonntag. Sie bezahlen nichts!»
- Grammar: explained: «haben»: ich habe, du hast, er hat, wir haben, Sie haben; «kein», «keine» = nessuno, non ... un: for a noun without article or with «ein», where «nicht» denies the rest; the numbers 0–12; «wie viel»; «Euro» and «Cent» do not change after a number.
- Words: das Geld (no plural); das Kleingeld (no plural); die Münze, -n; die Karte, -n; der Automat, -en; der Sonntag, -e; brauchen, bezahlen; genug, nichts, nur, wie viel. F: «die Karte» is a card, a map, a ticket, a menu.
- Notes: «Ich habe keine Münzen» = non ho monete, with no double negation; «nichts» = niente, and the verb stays positive; «Entschuldigung» to stop someone; «bezahlen» and «kosten».
- Sounds: v said f (vier, viel) against w; the numbers with their stress (sieben).
- Culture: Sunday in Germany: shops shut by law, with few exceptions, streets quiet, street parking often free; some small shops and cafés take only cash.
- Refs: 5 («nicht»), 3 («kosten»).

### 10 · A1 · 11 lines · ~61 words · Habt ihr morgen Zeit? (Avete tempo domani?)
- Scene (on the phone): a friend rings a couple. «Hallo! Was macht ihr denn morgen?» «Morgen? Nichts. Wir bleiben zu Hause.» «Und habt ihr ein Auto?» «Ja, es ist alt, aber groß. Warum?» «Seid ihr fit?» «Natürlich! Wir machen viel Sport.» «Prima!» «Machst du morgen eine Party?»
- Voices: m (friend) opens, m ends.
- Last line: «Nein, keine Party. Ihr habt Zeit, und mein Sofa ist sehr, sehr schwer!»
- Grammar: explained: «ihr», the voi for people you call «du», with «-t» (ihr macht, ihr habt); «wir» with «-en»; the present for the future with a time word («Morgen bleiben wir zu Hause» stays for 12: here «Wir bleiben morgen zu Hause»); «denn» makes a question friendlier. Seen: «ihr seid» (13); «zu Hause» (11).
- Words: die Zeit, -en; das Auto, -s; das Sofa, -s; der Sport (no plural); die Party, -s; machen, bleiben; morgen, warum, natürlich, schwer, prima. F: «morgen» small = domani, «der Morgen» = il mattino.
- Notes: «ihr» is never polite, for two strangers «Sie»; «Zeit haben»; «viel Sport» without article; «nichts» again.
- Sounds: r after a long vowel turns into a short a (ihr, schwer); r before a vowel in the throat (prima).
- Culture: moving house with friends: they carry, the mover offers rolls and beer.
- Aside: two weeks nearly done; you already understand a phone call.
- Refs: 9 («haben», «kein»), 8 («du»).

### 11 · A1 · 11 lines · ~64 words · Komm her, Bruno! (Vieni qui, Bruno!)
- Scene (a dog school in a park): the trainer watches a man and his dog. «Bruno, komm her!» «Er kommt nicht. Rufen Sie laut!» «Bruno, steh auf! Er steht nicht auf.» «Er hört nicht zu. Ist er krank?» «Nein, er ist gesund.» «Geht er gern nach Hause?» «Bruno, wir gehen nach Hause! Nein, er bleibt hier.» «Woher kommt er denn?» «Er kommt aus Neapel.»
- Voices: f (trainer) opens, f ends.
- Last line: «Aus Neapel? Dann versteht er kein Deutsch!»
- Grammar: explained: the order to one friend (or a dog): the stem alone, no pronoun: «Komm!», «Bleib!», «Geh!»; the first separable verbs: aufstehen, zuhören, herkommen: the prefix goes to the end («Er steht nicht auf»); the infinitive is one word, and that is how the dictionary has it; «nach Hause» (where to) and «zu Hause» (where). Seen: «Dann versteht er» (inversion: 12).
- Words: der Hund, -e; der Park, -s; aufstehen, zuhören, rufen, verstehen, gehen; krank, gesund, dann, laut. F: none.
- Notes: how to find a separable verb: put the prefix back in front; «Rufen Sie laut!» against «Ruf laut!»; «kein Deutsch»; «her», towards the speaker.
- Sounds: the stress of a separable verb is on the prefix (aufstehen, zuhören); never on ver- (verstehen).
- Culture: dogs in Germany: a yearly dog tax paid to the town, dogs on trains and in many restaurants, dog schools.
- Refs: 5 («Warten Sie!»), 9 («kein»), 10 («zu Hause»).

### 12 · A1 · 12 lines · ~68 words · Leider habe ich keine Zeit (Purtroppo non ho tempo)
- Scene (on the phone): she invites him, he always has a reason. «Kommst du heute mit?» «Heute habe ich leider keine Zeit.» «Und morgen?» «Morgen arbeite ich.» «Und am Samstag?» «Am Samstag besuche ich die Mutter von Peter.» «Dann rufe ich am Sonntag zurück.» «Am Sonntag bin ich immer müde.» «Schade. Meine Oma ist heute hier, und sie macht Apfelkuchen.»
- Voices: f (friend) opens, m ends.
- Last line: «Apfelkuchen? Heute habe ich Zeit!»
- Grammar: explained: another word in first place (heute, leider, am Samstag, dann): the verb stays second and the subject goes after it («Heute habe ich keine Zeit»), the most Italian of mistakes; «mitkommen», «zurückrufen»: «Kommst du mit?»; possession with «von» and a name («die Mutter von Peter»). Seen: «am Samstag» («am» = an + dem: lesson 20).
- Words: die Mutter, ¨-; die Oma, -s; der Samstag, -e; der Apfelkuchen, -; der Kuchen, -; mitkommen, zurückrufen, besuchen, arbeiten; leider, schade. F: none.
- Notes: «leider» = purtroppo, a polite no; «Schade!»; «mit» as a prefix and as a preposition; «Oma» and «Großmutter».
- Sounds: the catch in the throat before a vowel (am Abend, heute Abend); ü and u again (zurückrufen).
- Culture: Kaffee und Kuchen, the afternoon coffee with cake, above all on Sundays.
- Refs: 2 (verb second), 9 («keine»), 11 (separable verbs).

### 13 · A1 · 12 lines · ~71 words · Alle singen! (Cantano tutti!)
- Scene (a choir rehearsal): the conductor: «Guten Abend! Seid ihr alle da?» «Ja, wir sind alle da!» «Dann singt, bitte! Wartet: eins, zwei, drei!» «La, la, la!» «Halt! Kommt her und hört zu!» She sees a man at the back: «Und Sie? Warum singen Sie nicht?» «Ich? Ich arbeite hier.» «Hier singen alle!» «La, la, la!» «Sehr schön! Die Stimme ist wunderbar!»
- Voices: f (conductor) opens, m (choir, then the man) ends.
- Last line: «Danke. Aber ich bin der Elektriker!»
- Grammar: explained: «ihr seid», and the whole of «sein»; the order to several friends = the «ihr» form without «ihr» («Singt!», «Wartet!», «Hört zu!»); the «-e-» slipped in after t and d (er arbeitet, ihr wartet, du arbeitest); plurals with the Umlaut (der Apfel, die Äpfel).
- Words: der Chor, ¨-e; die Stimme, -n; das Lied, -er; der Elektriker, -; der Apfel, ¨-; alle, da, wunderbar. F: «wer» = chi, «wo» = dove: they look like each other and like nothing Italian.
- Notes: the three orders: «Komm!», «Kommt!», «Kommen Sie!»; «alle» takes a plural verb; «Halt!»; «da» = qui, lì, presente.
- Sounds: ng, one sound with no g (singen); the ch of «Chor» said k.
- Culture: choirs: nearly every town has one, and rehearsal night is sacred.
- Refs: 10 («ihr»), 11 («Hör zu!»), 5 («Warten Sie!»).

### 14 · A1 · revision · 12 lines · Wiederholung (Ripasso)
- Scene (the entrance hall of an office block): two people have been waiting for the lift for a while. «Der Aufzug kommt nicht.» They talk: she works on the fifth floor, he visits a friend, neither has time, both are tired. «Ist der Aufzug kaputt?» «Vielleicht. Haben Sie viel Zeit?» «Nein, leider nicht.» «Und Sie drücken nicht?»
- Voices: f opens, m ends.
- Last line: «Ich? Nein, ich warte. Drücken Sie!»
- Sections: 1 the present in full: kommen, warten, heißen, haben, sein (table, all persons); 2 the articles in the nominative: der, ein, kein, mein (table), and one sentence on the four cases: the role of a noun is written on its article; 3 «nicht» and «kein»; 4 the place of the verb: second, first, and the subject that moves; the infinitive and the prefix at the end; 5 the orders to du, ihr, Sie; 6 separable verbs met (list with the infinitive in one word); 7 the plurals met, by ending (table); 8 sounds: r, -er, ng, v and w, the catch in the throat.
- Refs: 8–13, 5, 6.

## Week 3

### 15 · A1 · 14 lines · ~78 words · Gibt es hier ein Museum? (C'è un museo qui?)
- Scene (a street corner in a small town): a tourist asks a woman with a map: «Gibt es hier ein Museum?» «Ja, es gibt ein Museum. Gehen Sie geradeaus und dann links. Dann kommt eine Brücke.» «Links oder rechts?» «Zuerst links, dann rechts. Es ist die zweite Straße.» «Ist es weit?» «Nein, zehn Minuten.» «Danke! Sie kennen die Stadt sehr gut. Sind Sie von hier?»
- Voices: m (tourist) opens, f (woman with the map) ends.
- Last line: «Ich? Nein, ich suche das Museum auch!»
- Grammar: explained: «es gibt» = c'è, ci sono: one form for one thing and for many, with nouns in the accusative (here neuter and feminine: nothing changes yet); directions with the polite order; «zuerst», «dann» in first place, then the verb (12). Seen: «die zweite Straße» (ordinals: lesson 22).
- Words: das Museum, die Museen; die Stadt, ¨-e; die Straße, -n; die Brücke, -n; die Minute, -n; suchen, kennen; links, rechts, geradeaus, weit, zuerst. F: «suchen» = cercare; «kennen» = conoscere, «wissen» (31) = sapere.
- Notes: «es gibt» against «ist da» (a person or thing already known); «links» and «rechts» need no "a"; «Sind Sie von hier?»; «Danke!» and the answer «Bitte!» or «Gern!».
- Sounds: st and sp again, also inside a compound (Straße, Stadt); long a in «Straße», short a in «Stadt».
- Culture: none.
- Aside: do not try to build sentences yet: understanding comes first, speaking comes in the second half.
- Refs: 12 (verb after «dann»), 5 (polite order), 3 (genders).

### 16 · A1 · 15 lines · ~80 words · Hast du alles? (Hai preso tutto?)
- Scene (in front of the house, a loaded car): she checks, he answers. «Hast du den Schlüssel?» «Ja, ich habe den Schlüssel.» «Und meinen Koffer?» «Natürlich habe ich deinen Koffer.» «Hast du einen Regenschirm?» «Nein, ich brauche keinen Schirm. Die Sonne scheint.» «Wann fahren wir?» «Um acht Uhr. Also jetzt!» He gets in, starts the car, waves at the house.
- Voices: f opens, f ends.
- Last line: «Halt! Du vergisst mich!»
- Grammar: explained: the accusative, the case of the thing done, had, seen: only the masculine changes: «der» becomes «den», «ein» «einen», «kein» «keinen», «mein» «meinen»; «ich» becomes «mich», «du» becomes «dich», as io / me, tu / te; «um acht Uhr» for the hour. Seen: «du vergisst» (18). It also settles «schönen Tag» (lesson 1) and «Guten Tag».
- Words: der Schlüssel, -; der Regenschirm, -e; der Schirm, -e; der Brief, -e; die Sonne, -n; die Uhr, -en; fahren, vergessen, scheinen; jetzt, also, wann. F: «also» = dunque, allora, never anche («auch»).
- Notes: «die Uhr» is the clock and the hour of the day, «die Stunde» (17) the sixty minutes; «Die Sonne scheint»; «Halt!»; «deinen» like «meinen».
- Sounds: the final -en of «den», «einen» is heard: it is the case; long e in «den».
- Culture: none.
- Refs: 5 («mein»), 9 («kein»), 1 («schönen Tag»).

### 17 · A1 · 14 lines · ~82 words · Wer bietet mehr? (Chi offre di più?)
- Scene (an auction room): the auctioneer sells an old piano. «Ein Klavier! Wer bietet dreißig Euro?» A woman waves at someone: «Hallo! Hier!» «Dreißig Euro! Wer bietet mehr?» She waves again. «Fünfundvierzig! ... Achtundneunzig!» «Wie macht man das hier?» «Man hebt die Hand, und dann bezahlt man.» «Hallo, Eva!» «Hundertzwanzig Euro! Das Klavier ist verkauft!»
- Voices: m (auctioneer) opens, f ends.
- Last line: «Aber ich kaufe nichts! Ich grüße nur meine Schwester!»
- Grammar: explained: the numbers 13–99 and the hundreds: the unit comes before the ten, in one word (fünfundvierzig = five-and-forty); «man» + the verb in «-t» = the Italian "si" («Man hebt die Hand» = si alza la mano). Seen: «verkauft» (a participle: lesson 40).
- Words: das Klavier, -e; die Hand, ¨-e; die Schwester, -n; der Bruder, ¨-; die Stunde, -n; bieten, kaufen, heben, grüßen; mehr, nur. F: «man» is not «der Mann».
- Notes: «sechzehn», «siebzehn», «sechzig», «siebzig» lose a piece; «dreißig» with ß; «mehr»; «Wie macht man das?».
- Sounds: in a number the stress falls on the ten (fünfundvierzig); final -ig said iç (dreißig).
- Culture: none.
- Refs: 9 (numbers 0–12), 3 («kosten»), 16 (accusative).

### 18 · A1 · 14 lines · ~85 words · Katze gesucht! (Cercasi gatta)
- Scene (a notice on a lamp post; text): a woman describes her cat: «Unsere Katze ist weg! Sie heißt Mimi. Sie ist klein und weiß, aber ein Ohr ist schwarz. Sie frisst gern Fisch und schläft den ganzen Tag. Sie läuft sehr schnell.» «Sie sieht lieb aus, aber Achtung: Sie mag keine Kinder.» Who sees her, please ring. «Mein Mann sucht sie seit heute Morgen im Park.» A line added by hand at the foot closes it.
- Voices: f, one voice.
- Last line: «PS: Mimi ist wieder da! Jetzt suche ich meinen Mann.»
- Grammar: explained: strong verbs change their vowel with «du» and «er, sie, es»: a to ä (schlafen, schläft; laufen, läuft; fahren, fährt), e to i or ie (essen, isst; sehen, sieht; vergessen, vergisst); «aussehen» («Sie sieht lieb aus»); the adjective before its noun takes an ending («eine kleine Katze»), after «sein» none: named here, no table until 35. Seen: «unsere» (28); «mag» (23); «seit» (19); «den ganzen Tag» (40).
- Words: die Katze, -n; das Ohr, -en; das Auge, -n; der Tag, -e; fressen (frisst), laufen (läuft), sehen (sieht), schlafen (schläft), aussehen; weiß, schwarz, schnell, weg, wieder. F: «fressen» is for animals; of a person it is rude: «essen».
- Notes: «Katze gesucht!» = cercasi: the article is left out in notices; «Die Katze ist weg»; «PS»; «lieb» = caro, buono.
- Sounds: ä and äu (schläft, läuft said oi); «weiß» with a sharp s.
- Culture: none.
- Refs: 16 («vergisst»), 3 (adjective after «sein»), 11 (separable verbs).

### 19 · A1 · 14 lines · ~88 words · Im Ruderboot (Nella barca a remi)
- Scene (a rowing boat on Lake Constance): he rows, she holds the map. «Ich rudere schon eine Stunde! Ich bin müde.» «Hast du Hunger?» «Nein, ich habe keinen Hunger, aber ich habe Durst. Haben wir nichts zu trinken?» «Doch, hier ist Wasser. Machen wir eine Pause!» «Ich sehe immer noch das Hotel. Warum ist es so groß?» «Rudern wir weiter!» «Ich habe keine Lust mehr!» She looks behind them.
- Voices: m (rower) opens, f ends.
- Last line: «Kein Wunder! Das Boot ist noch angebunden!»
- Grammar: explained: the present with «schon» or «seit» for what is still going on («Ich rudere schon eine Stunde» = remo da un'ora: same tense as in Italian); «Hunger haben», «Durst haben», «Lust haben» with «kein»; the wir-order, verb first («Machen wir eine Pause!»); «zu» + infinitive after «etwas», «nichts» («nichts zu trinken» = niente da bere); «doch» = yes, against a no. Seen: «angebunden».
- Words: das Boot, -e; der Hunger (no plural); der Durst (no plural); die Pause, -n; die Lust, ¨-e; das Wunder, -; der See, -n; rudern; schon, noch, weiter. F: «der See» is a lake, «die See» the sea.
- Notes: «immer noch»; «Kein Wunder!»; «keine Lust mehr» = non ho più voglia; «ja», «nein», «doch», three answers where Italian has two.
- Sounds: oo is one long o (Boot); ng and nk (Hunger, trinken).
- Culture: Lake Constance (der Bodensee), shared by Germany, Austria and Switzerland; ferries link the three shores.
- Refs: 9 («kein»), 16 («keinen»), 10 («wir»).

### 20 · A1 · 14 lines · ~90 words · Ein Paket für Frau Krause (Un pacco per la signora Krause)
- Scene (the entry phone of a block of flats): a courier rings. «Guten Tag! Ich habe ein Paket für Frau Krause. Sie ist nicht da.» «Welche Frau Krause?» «Dritter Stock. Wann kommt sie nach Hause?» «Um zehn nach sechs. Am Abend.» «Holt sie das Paket dann ab?» «Ja, sie holt es immer ab.» «Und haben Sie heute etwas bestellt?» «Ich? Ich habe nichts bestellt!»
- Voices: m (courier) opens, f ends.
- Last line: «Geben Sie her! Ich habe schon neun Pakete. Ich bin hier die Post!»
- Grammar: explained: a first look at the past: «haben» + a participle at the very end («Ich habe nichts bestellt» = non ho ordinato niente), the passato prossimo with the verb split in two (its forms: 36); «welcher», «welche», «welches»; «am» = an dem, «im» = in dem, «zum», «vom», «ins»: two words in one; the clock with «nach» and «vor» («zehn nach sechs», «fünf vor acht»); «abholen», «ankommen». Seen: «für» (22); «dritter Stock» (22).
- Words: das Paket, -e; die Post (no plural); der Stock (floor; the plural is die Stockwerke); der Nachbar, -n; die Nachbarin, -nen; abholen, ankommen, bestellen, geben (gibt); schon, etwas. F: «die Post» is the post and the post office.
- Notes: «Geben Sie her!»; «Ich bin hier die Post»; «der erste Stock» is the first floor above the ground, as in Italy («das Erdgeschoss» = piano terra); «am Abend», «am Morgen».
- Sounds: «ge-», «be-», «ver-» have no stress (bestellt, Paket on the last syllable).
- Culture: neighbours take in each other's parcels; the courier leaves a card with the name of the neighbour.
- Aside: three weeks: the past tense has just walked in, and you understood it.
- Refs: 11 (separable verbs), 12 («am Samstag»), 16 («um acht Uhr»).

### 21 · A1 · revision · 12 lines · Wiederholung (Ripasso)
- Scene (the zoo, in front of the lion house): a visitor asks a keeper: «Wann frisst der Löwe?» «Um vier Uhr. Er frisst sieben Kilo Fleisch.» «Und schläft er viel?» «Ja, er schläft zwanzig Stunden am Tag.» «Es ist zehn nach vier. Hat er keinen Hunger?» «Doch.» «Und warum gehen Sie nicht hinein?» The keeper looks for something in every pocket.
- Voices: f (visitor) opens, m (keeper) ends.
- Last line: «Gehen Sie langsam. Der Schlüssel ist weg, und der Löwe auch!»
- Sections: 1 the vowels that change: a to ä, au to äu, e to i, e to ie (table, all persons of fahren, laufen, essen, sehen), with their «du» order («Iss!», «Sieh!», but «Fahr!»); 2 separable verbs: where the prefix goes, five sentences to try; 3 the accusative of der, ein, kein, mein, welcher (table: nominative against accusative) and «mich», «dich»; 4 the numbers 0–1000, how to say and write them (table), «eins» and «ein»; 5 the clock: «um», «vor», «nach»; 6 «es gibt», «man», «schon»; 7 sounds: final consonants, st, sp, ä, äu.
- Refs: 15–20, 9.

## Week 4

### 22 · A1 · 14 lines · ~94 words · Wie alt ist Ihre Tochter? (Quanti anni ha sua figlia?)
- Scene (the ticket desk of a museum): «Für wen sind die Karten?» «Für mich und für meine Tochter.» «Wie alt ist Ihre Tochter?» «Sie ist elf.» «Elf? Sie ist aber groß!» «Ja, zu groß für ihr Alter.» «Kinder bis zwölf bezahlen nichts. Und wann wird sie zwölf?» «Am dritten August.» «Und was für eine Karte möchten Sie? Mit Führung?» Behind them a young woman's voice.
- Voices: m (ticket clerk) opens, f (mother, then the daughter) ends.
- Last line: «Mama, ich parke schnell das Auto!»
- Grammar: explained: «für» always takes the accusative (für mich, für einen Freund); «wie» + adjective («Wie alt?», «Wie groß?»); «zu groß» = troppo grande; «was für ein» = che tipo di; dates: the ordinal with a point, «am dritten August» (1.–19. with «-ten», from 20. «-sten»); «werden» (du wirst, sie wird) = diventare, compiere.
- Words: die Tochter, ¨-; der Sohn, ¨-e; das Alter, -; die Führung, -en; der Monat, -e; das Jahr, -e; der August, -e; werden (wird), parken; bis, zu. F: «zu» here is troppo, not "a".
- Notes: age with «sein», not with «haben»: «Sie ist elf»; «Sie ist aber groß!» («aber» = ma come ...!); «nicht mehr» = non più; «schnell» = in fretta.
- Sounds: the months and their stress (August as the month on the second syllable).
- Culture: none.
- Refs: 16 (accusative), 20 («für Frau Krause», «welche»), 17 (numbers).

### 23 · A1 · 15 lines · ~96 words · Nach der Party (Dopo la festa)
- Scene (a living room, the next morning): a couple clear up and find what the guests left. Nobody left a name: they guess. «Das ist Peters Schal.» «Nein, sein Schal ist blau. Das ist Evas Schal.» «Und die Mütze?» «Ihre Mütze ist rot.» «Magst du Eva?» «Ja, ich mag sie. Sie bringt immer Kuchen mit.» «Und ihren Bruder?» «Den mag ich auch, aber er spricht so viel.» Then he lifts a heap of coats from the sofa.
- Voices: f opens, f ends.
- Last line: «Und wen haben wir hier? Thomas schläft noch!»
- Grammar: explained: «sein» for his, «ihr» for her: the word follows the owner, the ending the thing (sein Schal, seine Mütze; ihr Schal, ihre Mütze): Italian "suo" does not say whose; «ich mag», «du magst», «er mag»: to like a person or a thing; «wen» = chi as an object, against «wer»; «sie», «es» as objects; a name + «-s», no apostrophe (Peters Schal). Seen: «nach der Party» (after «nach», «die» becomes «der»: 39); «den mag ich» (32).
- Words: der Schal, -s; die Mütze, -n; der Mantel, ¨-; der Freund, -e; der Gast, ¨-e; mögen (mag), mitbringen, sprechen (spricht), aufräumen; blau, rot. F: «ich mag» with people is affection, not "amare" («lieben»).
- Notes: «mitbringen» = portare con sé; «so viel»; «noch» = ancora; the capital that tells «ihr» (her, their) from «Ihr» (your, formal: 25).
- Sounds: long a in «Schal», short ü in «Mütze»; a name in «-s» (Evas, Peters).
- Culture: none.
- Refs: 5 («mein»), 16 («mich»), 18 («mag»).

### 24 · A1 · 14 lines · ~98 words · Im Baumarkt (Al negozio di bricolage)
- Scene (a DIY store on a Saturday): a couple with a full trolley. «Heute kaufen wir das Regal!» «Gut. Wir brauchen auch einen Hammer.» «Ich habe ihn schon.» «Und die Schrauben?» «Die sind da. Ich hole noch eine Lampe.» «Wozu? Gehen wir jetzt bezahlen?» «An die Kasse? Da stehen zwanzig Leute Schlange!» «Hast du die Farbe? Und den Pinsel?» «Ja, und zwei Stühle und eine Pflanze.» In the car park, the boot is full and shut: «Und wo ist das Regal?»
- Voices: f opens, m ends.
- Last line: «Das Regal? Das habe ich vergessen!»
- Grammar: explained: the pronouns in the accusative: «ihn», «sie», «es», with the gender of the thing (der Hammer: ich habe ihn); «brauchen» + accusative = aver bisogno di; «gehen» + infinitive («Gehen wir bezahlen?», «Wir gehen einkaufen»); «das» in first place, picking up what was said («Das habe ich vergessen»). Recycle: the past of 20.
- Words: der Hammer, ¨-; die Schraube, -n; das Regal, -e; die Farbe, -n; der Pinsel, -; die Pflanze, -n; die Kasse, -n; die Leute (plural only); holen, einkaufen, Schlange stehen. F: «das Regal» is a shelf, never a present (das Geschenk); «die Kasse» is the till.
- Notes: «Schlange stehen», "stare a serpente"; «holen» = andare a prendere; «Wozu?» = a che scopo; «vergessen» has the same form in the infinitive and the participle.
- Sounds: pf in one breath (Pflanze), sch before a consonant (Schlange, Schraube).
- Culture: the Baumarkt on Saturday morning, a national habit: many paint, build and repair by themselves.
- Refs: 16 (accusative), 20 (past), 8 («möchten» + infinitive).

### 25 · A1 · 16 lines · ~100 words · Mein Trainingsplan (Il mio programma di allenamento)
- Scene (the desk of a gym): a man tells the trainer about his week. «Wie sieht Ihre Woche aus?» «Am Montag schwimme ich eine Stunde. Am Dienstag laufe ich zehn Kilometer.» «Und am Mittwoch?» «Am Mittwoch um halb sieben spiele ich Tennis.» «Trainieren Sie auch am Freitag?» «Natürlich! Am Freitag fahre ich Rad, und am Wochenende gehe ich in die Berge.» «Toll! Machen Sie das schon lange?»
- Voices: f (trainer) opens, m ends.
- Last line: «Nein, noch nicht. Ich fange am Montag an!»
- Grammar: explained: the rule of 2 and 12 in full: the verb is always the second element, whatever comes first, and the subject can come right after it; the days with «am»; «halb sieben» = 6:30, half of the way to seven, not sette e mezza; «Ihr», «Ihre» = suo, sua (formal), always with a capital; the verbs in «-ieren» (trainieren, reservieren, telefonieren), many of them easy for an Italian. Seen: «in die Berge» (41).
- Words: der Montag, -e; der Dienstag, -e; der Mittwoch, -e; der Donnerstag, -e; der Freitag, -e; die Woche, -n; das Wochenende, -n; der Berg, -e; schwimmen, anfangen (fängt an), trainieren, Rad fahren; toll. F: «toll» = fantastico, not "tolto" nor "folle".
- Notes: «Mittwoch» = metà settimana; «Samstag» and «Sonnabend» (in the north and east); «noch nicht» = non ancora; «Machen Sie das schon lange?».
- Sounds: the stress of «-ieren» (trainieren, telefonieren).
- Culture: the Sportverein, the sports club of the town, cheaper than a gym and older than it.
- Aside: a quarter of the course: you can say what you do every day of the week.
- Refs: 12 (inversion), 19 («schon»), 16 («um»), 22 («am»).

### 26 · A2 · 15 lines · ~102 words · Die erste Fahrstunde (La prima lezione di guida)
- Scene (a driving-school car): «Haben Sie Lust, ein bisschen zu fahren?» «Ja, sehr!» «Können Sie schon parken?» «Nein, das kann ich noch nicht.» «Es regnet. Haben Sie keine Angst?» «Nein, ich kann sehr gut sehen.» «Dann fahren wir jetzt ins Zentrum.» «Gern! Kann ich auch auf die Autobahn fahren?» «Langsam, langsam! Da ist eine Ampel. Sie ist rot!»
- Voices: m (instructor) opens, m ends.
- Last line: «Sehr gut, Sie können fahren. Können Sie auch bremsen?»
- Grammar: explained: «können» = sapere, potere: ich kann, du kannst, er kann, wir können, ihr könnt, Sie können, with the bare infinitive at the end; «Lust haben, etwas zu tun»: «zu» + infinitive at the end, after a comma; «ins» = in das, for where to; verbs with «es» for the weather (es regnet, es schneit). Seen: «auf die Autobahn» (41); «die erste Fahrstunde» (adjective: 35).
- Words: die Fahrstunde, -n; die Autobahn, -en; das Zentrum, die Zentren; die Ampel, -n; die Angst, ¨-e; fahren (fährt), bremsen, regnen; langsam, ein bisschen. F: «die Ampel» = semaforo, not ampolla; «eventuell» = forse.
- Notes: «Das kann ich»: «können» can stand alone; «Angst haben»; «ein bisschen»; «Sie können fahren» = lei sa guidare.
- Sounds: ng inside a word, with no g heard (Angst, langsam); final «-nn» short (kann).
- Culture: no general speed limit on the Autobahn, only a recommended 130 km/h, but limits on many stretches.
- Refs: 8 (infinitive last), 19 («Lust», «zu»), 25 (verb second).

### 27 · A2 · 15 lines · ~104 words · Wollt ihr eine Pause? (Volete fare una pausa?)
- Scene (a mountain path in Bavaria): a father with two children. «Das Wandern ist herrlich! Seht ihr den See?» «Papa, wir wollen nach Hause.» «Jetzt schon? Wollt ihr eine Pause? Hier ist das Essen.» «Ich will kein Brot. Und mein Bruder auch nicht.» «Das Beste kommt noch: Oben gibt es eine Hütte mit Eis!» «Eis? Komm, wir laufen!» «Wartet! Ich kann nicht mehr!» «Papa, wir sehen dich nicht. Kommst du?»
- Voices: m (father) opens, m ends.
- Last line: «Lauft nur weiter! Ich will die Seilbahn nehmen.»
- Grammar: explained: «wollen» = volere: ich will, du willst, er will, wir wollen, ihr wollt; an infinitive with a capital and «das» is a noun («das Wandern», «das Essen»), like il camminare, il mangiare; «auch nicht» = neanche; «ich kann nicht mehr» = non ce la faccio più; «euch» = voi, vi as an object. Seen: «das Beste» (69).
- Words: das Wandern (no plural); das Essen, -; das Brot, -e; die Hütte, -n; die Seilbahn, -en; wollen (will), wandern; oben, herrlich, noch. F: «ich will» = voglio (stronger than «ich möchte»): not a future, as English would suggest.
- Notes: «ich will» and «ich möchte»; «nur» softens an order («Lauft nur weiter!»); «Komm, wir laufen!»; «Hier ist das Essen».
- Sounds: «-lich» with ç (herrlich); short ü and tt (Hütte).
- Culture: Wandern, the national pastime: marked paths, huts with a kitchen, and the greeting among walkers in the south, «Grüß Gott».
- Refs: 13 («ihr»-order), 26 («können»), 10 («ihr»).

### 28 · A2 · revision · 13 lines · Wiederholung (Ripasso)
- Scene (a train): a man in a blue jacket stops beside a woman, who takes him for the ticket inspector. «Guten Tag! Welcher Platz ist das hier?» «Moment, ich habe meine Karte. Nein, das ist mein Einkaufszettel. Und das ist ein Foto: mein Mann und unsere Hunde.» «Schöne Hunde! Wie alt sind sie?» «Drei und fünf. Hier, ich habe sie: Wagen neun, Platz zweiundsechzig! Ist alles gut?»
- Voices: m opens, m ends.
- Last line: «Ja, sehr gut! Aber ich suche nur meinen Platz.»
- Sections: 1 the personal pronouns, nominative and accusative (table); 2 the possessives mein, dein, sein, ihr, sein, unser, euer, ihr, Ihr, with the endings of «ein» (table: nominative and accusative); 3 the question words: wer, wen, was, welcher, was für ein, wie, wie viel, wann, wo, wohin, woher, warum, wozu; 4 the place of the verb: first, second, and the infinitive at the end, with and without «zu»; 5 «können», «wollen», «mögen» met so far; 6 the ordinals, the date, the months and the seasons (completed); 7 the days and the clock with «halb»; 8 what the figured line will give from tomorrow: only the new words.
- Refs: 22–27, 16, 20.

## Week 5

### 29 · A2 · 16 lines · ~108 words · Das Gurkenglas (Il barattolo di cetriolini)
- Scene (a kitchen): he is proud of the clean floor: «So sauber! Hier kann man vom Boden essen.» She cannot open a jar: «Kannst du das Glas aufmachen?» «Natürlich kann ich das! Moment ... Nein.» «Wir können Frau Weber fragen.» «Nein, ich schaffe das!» «Mit dem Messer?» «Ich brauche warmes Wasser. Eins, zwei, drei!» A crash. «Geschafft! Ich habe es aufgemacht!» «Und wo sind die Gurken?» «Da unten.»
- Voices: m opens, f ends.
- Last line: «Sehr gut. Jetzt können wir vom Boden essen!»
- Grammar: explained: «können» in full, and the modal verbs as a family of six: no ending for «ich» and «er», the other verb at the end in the infinitive without «zu»; separable verbs stay whole after a modal («Kannst du das Glas aufmachen?»); «schaffen» = farcela, with an accusative. Seen: «vom Boden», «mit dem Messer» (dative: 39); «warmes Wasser» (50).
- Words: das Glas, ¨-er; die Gurke, -n; der Boden, ¨-; das Messer, -; aufmachen, zumachen, schaffen, fragen; sauber, unten. F: «die Gurke» is a cucumber, here a gherkin.
- Notes: «Hier kann man vom Boden essen», said of a very clean house; «Natürlich!»; «Geschafft!» = fatta!; «fragen» takes an accusative (chiedere a = fragen + the person).
- Sounds: from today the figured line gives only the new words; where the voice falls in a sentence with a modal.
- Culture: none.
- Aside: the figured line gets shorter from here: you can read the rest by yourself.
- Refs: 26 («können»), 17 («man»), 11 (separable verbs), 20 (past).

### 30 · A2 · 15 lines · ~110 words · Ordnung muss sein (Ci vuole ordine)
- Scene (the bins in the courtyard): a new tenant with a yoghurt pot asks a neighbour. «Muss ich das in die gelbe Tonne werfen?» «Den Becher, ja. Aber das Papier muss in die blaue Tonne.» «Und der Deckel?» «Der ist nicht aus Papier, sondern aus Metall: gelbe Tonne. Und Sie müssen ihn vom Becher trennen.» «Jeden Tag?» «Jeden Tag! Dienstags kommt die Müllabfuhr. Dann müssen Sie um sechs Uhr aufstehen.» «Drei Tonnen für einen Joghurt?» «Ordnung muss sein!»
- Voices: m (new tenant) opens, m ends.
- Last line: «Gut. Morgen esse ich einen Apfel!»
- Grammar: explained: «müssen» = dovere: ich muss, du musst, er muss, wir müssen; «sondern» = ma, bensì, only after a no, against «aber»; «jeder», «jede», «jedes» with the endings of «der»; «jeden Tag» in the accusative; «dienstags» = di martedì, small letter. Recycle: separable verb after a modal (aufstehen).
- Words: die Ordnung, -en; die Tonne, -n; das Papier, -e; der Deckel, -; das Metall, -e; der Müll (no plural); der Joghurt, -s; müssen (muss), werfen (wirft), trennen; gelb, sondern. F: «die Tonne» is a barrel, here a bin.
- Notes: «Ordnung muss sein», a proverb said with a sigh; «aus Papier» = di carta; «werfen» and «wegwerfen»; the names of the colours.
- Sounds: short ü against short u (müssen, muss).
- Culture: separate collection: paper, packaging, organic waste and the rest have a bin each, and the colours can change from town to town.
- Refs: 29 (modals), 20 («am Abend»), 25 (days).

### 31 · A2 · 16 lines · ~112 words · Was sagt der Arzt? (Cosa dice il medico?)
- Scene (a living room): he is back from the doctor's. «Na, was sagt der Arzt?» «Ich soll weniger arbeiten.» «Sehr gut. Und was sollst du noch machen?» «Ich soll viel schlafen.» «Sollst du auch Sport machen?» «Nein. Er sagt, dass Sport gefährlich ist.» «Wirklich? Und das Essen? Weiß er, dass du jeden Tag Torte isst?» «Ja. Guter Kuchen ist gesund.» «Und der Wein?» «Ich soll jeden Abend ein Glas trinken. Und im Mai habe ich wieder einen Termin.» «Das mit dem Wein sagt dein Arzt?»
- Voices: f opens, m ends.
- Last line: «Nein. Das sagt nicht der Arzt, das sage ich!»
- Grammar: explained: «sollen» = dovere because someone else wants it («Ich soll weniger arbeiten» = mi ha detto di lavorare meno), against «müssen», the need; «wissen» (ich weiß, er weiß), to know a fact, against «kennen». Seen: «dass» with the verb at the end (34); «guter Kuchen» (an ending without article: 50).
- Words: der Arzt, ¨-e; die Ärztin, -nen; der Wein, -e; die Torte, -n; der Termin, -e; sollen (soll), wissen (weiß), sagen; weniger, gefährlich, wirklich. F: «der Termin» = appuntamento, not termine.
- Notes: «Na?» opens a question among friends; «Was soll ich machen?» = che devo fare?; «weniger» and «mehr»; «Wirklich?».
- Sounds: «Arzt» with a long a and three consonants; «ß» in «weiß».
- Culture: the family doctor (Hausarzt) is the first door; the sick note for the employer was a yellow slip, «der gelbe Schein», and people still call it so, though since 2023 it reaches most employers electronically.
- Refs: 30 («müssen»), 29 (modals), 15 («kennen»).

### 32 · A2 · 16 lines · ~113 words · Im Freibad (Alla piscina all'aperto)
- Scene (an open-air pool in July): the attendant is strict. «Halt! Hier dürfen Sie nicht springen!» «Oh, tut mir leid. Darf ich hier essen?» «Nein, das ist verboten.» «Und mein kleiner Sohn? Darf er hier Ball spielen?» «Den Ball dürfen Sie nicht mitbringen.» «Was darf man hier denn?» «Schwimmen. Und telefonieren ist auch nicht erlaubt!» A phone rings, and he points at her bag: «Ist das Ihr Handy?»
- Voices: m (attendant) opens, f ends.
- Last line: «Meins? Nein, meins ist aus. Das ist Ihres!»
- Grammar: explained: «dürfen» = avere il permesso: ich darf, du darfst, er darf; «nicht dürfen» = è vietato, against «nicht müssen» = non c'è bisogno; the possessive that stands alone: «meiner», «meine», «meins», «Ihres»; «der», «die», «das», «den» with a stress = questo, quello lì. Seen: «tut mir leid» («mir»: 37); «mein kleiner Sohn» (35); «verboten», «erlaubt» (34).
- Words: das Freibad, ¨-er; der Ball, ¨-e; das Handy, -s; das Schwimmbad, ¨-er; dürfen (darf), springen, telefonieren; verboten, erlaubt, aus. F: «das Handy» is a mobile phone, a word no English speaker uses that way; «der Ball» is also a dance.
- Notes: «Tut mir leid» = mi dispiace, and «Es tut weh» = fa male; «Mein Handy ist aus» = spento; «denn» in a question again; «können» asked for a permission in everyday speech.
- Sounds: none.
- Culture: the Freibad, open from May to September: a lawn, chips with mayonnaise, and a board with the rules.
- Refs: 29, 30, 31 (modals), 5 («mein»), 25 («Ihr»).

### 33 · A2 · 16 lines · ~114 words · Einmal um den See (Un giro intorno al lago)
- Scene (a lake in Berlin, Sunday): a runner meets a friend on a bench. «Läufst du mit? Einmal um den See!» «Zu Fuß? Wie weit ist das?» «Sechs Kilometer: zuerst durch den Wald, dann um den See.» «Ohne eine Pause? Ohne mich!» «Wer nicht läuft, bleibt nicht gesund.» «Wer schnell läuft, sieht nichts.» «Komm, wir laufen langsam!» «Siehst du das Café? Der Berliner Käsekuchen ist wunderbar.» «Und was machst du jetzt?»
- Voices: m (runner) opens, f ends.
- Last line: «Wer langsam läuft, sieht mehr. Und wer sitzt, trinkt Kaffee!»
- Grammar: explained: the prepositions that always take the accusative: um, durch, ohne, gegen, für (table in 42); «wer» = chi, colui che: the first subordinate clause, with a comma before and the verb at the very end («Wer langsam läuft, sieht mehr»); adjectives from towns in «-er», with a capital and no other ending («der Berliner Käsekuchen», «der Kölner Dom»).
- Words: der Fuß, ¨-e; der Wald, ¨-er; das Café, -s; der Käse, -; der Kilometer, -; sitzen, laufen (läuft); durch, gegen, um, zu Fuß. F: «das Café» is the place, «der Kaffee» the drink.
- Notes: «einmal», «zweimal»; «mitlaufen»; «Ohne mich!» = non contate su di me; «Wie weit ist das?».
- Sounds: «Café» stressed on the end, «Kaffee» on the first part.
- Culture: the lakes in and around Berlin, where people swim in summer; Käsekuchen, the cheesecake made with Quark.
- Refs: 19 («der See»), 22 («für»), 27 («weiter»).

### 34 · A2 · 16 lines · ~116 words · Haben Sie schon gehört? (Ha già sentito?)
- Scene (in front of the letter boxes): a tenant tells the news to a man she does not know: «Haben Sie schon gehört? Der Nachbar zieht aus!» «Welcher Nachbar denn?» «Der Mann mit der Trompete! Alle sagen, dass er furchtbar spielt.» «Ich glaube, dass er viel übt.» «Weder abends noch morgens hat man Ruhe! Frau Krause sagt, dass sie nicht schlafen kann.» «Und wissen Sie, dass er nett ist?» «Nett? Alles, was ich weiß, ist: Er zieht endlich aus. Kennen Sie ihn?»
- Voices: f opens, m ends.
- Last line: «Der Mann mit der Trompete? Das bin ich!»
- Grammar: explained: «dass» = che: a comma, then the verb at the very end, after the infinitive too («dass sie nicht schlafen kann»); a separable verb closes up again («dass er auszieht»); «was» after «alles», «nichts», «etwas» («alles, was ich weiß»); «weder ... noch» = né ... né; «erlaubt», «verboten» as participles used like adjectives. Recycle: the past of 20 («Haben Sie gehört?»).
- Words: die Trompete, -n; die Ruhe (no plural); der Briefkasten, ¨-; ausziehen, einziehen, glauben, üben; furchtbar, nett, endlich. F: «endlich» = finalmente; «nett» = gentile, not netto.
- Notes: «dass» and «das» sound alike: only the first can be che between two clauses; «Ich glaube, dass ...» takes the indicative where Italian wants "che sia"; «abends», «morgens»; «Ruhe!».
- Sounds: «tr» and «br» with the throat r; none new.
- Culture: none.
- Aside: the verb at the end feels strange for a week or two, then it is the ear that asks for it.
- Refs: 31 («dass» seen), 33 (verb last), 24 («das» in first place), 6 (noise on the stairs).

### 35 · A2 · revision · 15 lines · Wiederholung (Ripasso)
- Scene (airport security): an officer opens a traveller's bag. «Sie dürfen keine Flasche mitnehmen.» «Aber das ist guter Wein aus Italien!» «Das glaube ich. Aber Wein darf nicht ins Flugzeug.» «Dann müssen wir ihn hier trinken!» «Ich darf nicht trinken, ich arbeite.» «Und wann sind Sie fertig?»
- Voices: f (officer) opens, f ends.
- Last line: «Um halb neun. Aber dann müssen Sie ein neues Ticket kaufen!»
- Sections: 1 the modal verbs: können, müssen, sollen, wollen, dürfen, mögen, and «möchte» (table, all persons); 2 which "dovere" and which "potere": müssen and sollen; nicht müssen against nicht dürfen; können and dürfen (table with the Italian); 3 the adjective, first step, the nominative: after der, after ein and mein, and the plural (table: der kleine Sohn, ein kleiner Sohn, die kleinen Kinder); 4 the clause with the verb at the end: wer, was, dass, and what comes before the verb; 5 «der», «meiner», «welcher», «jeder» standing alone; 6 the days and the parts of the day: am Montag, montags, heute Abend.
- Refs: 29–34, 18, 25.

## Week 6

### 36 · A2 · 17 lines · ~119 words · Zwei Stunden Deutsch (Due ore di tedesco)
- Scene (a language school, before class): two learners. «Was hast du gestern gemacht?» «Ich habe zwei Stunden Deutsch gelernt!» «Zwei Stunden? Wie denn?» «Ich habe einen Film gesucht, Kopfhörer gekauft und alles ganz genau gehört.» «Und hast du viel gelernt?» «Na ja. Ich habe jedes Wort dreimal gehört, aber die Leute reden so schnell!» «Woher hast du den Film?» «Eva hat ihn mitgebracht, aus Amsterdam. Hör mal!»
- Voices: f opens, f ends.
- Last line: «Das ist kein deutscher Film. Das ist Niederländisch!»
- Grammar: explained: the past of every day (Perfekt) for the regular verbs: «haben» in second place, at the very end the participle ge- + stem + -t (gemacht, gelernt, gekauft; geredet after d, t); it does the work of both passato prossimo and passato remoto; «gestern»; «woher». Recycle: the participles heard so far (bestellt, vergessen, geschafft). Seen: «mitgebracht» (43).
- Words: der Film, -e; das Wort, ¨-er; der Kopfhörer, -; die Sprache, -n; die Freundin, -nen; das Niederländisch (no plural); reden, suchen, hören, lernen; gestern, genau, ganz. F: «lernen» = imparare, studiare a lesson; «studieren» = fare l'università.
- Notes: «Wie denn?»; «Na ja» = mah, insomma; «Hör mal!»; «zwei Stunden» needs no "per"; the verb at the end closes the sentence like a lid.
- Sounds: «ge-» is never stressed (gemacht, gelernt); «gehört» keeps its h.
- Culture: none.
- Aside: a third of the course is behind you.
- Refs: 20 (first past), 24 («vergessen»), 29 («geschafft»).

### 37 · A2 · 16 lines · ~120 words · Die Bohrmaschine (Il trapano)
- Scene (a landing): he rings at his neighbour's door. «Hallo! Kannst du mir deine Bohrmaschine geben?» «Hier ist sie. Aber sie gehört mir nicht: Eva hat sie mir gegeben.» «Dann gehört sie ihr?» «Nein, auch nicht. Herr Braun hat sie ihr gegeben.» «Dann gehört sie ihm!» «Nein, er sagt, dass jemand sie ihm gegeben hat. Und wo ist deine Bohrmaschine?» «Meine? Ich habe sie lange nicht gesehen.» He turns it over: his own name is on it. «Wer hat sie Herrn Braun denn gegeben?»
- Voices: m opens, f ends.
- Last line: «Du! Du hast sie ihm gegeben!»
- Grammar: explained: the dative, the case of the person to whom something is given: «mir», «dir», «ihm», «ihr», «Ihnen» beside the Italian mi, ti, gli, le; two objects: the pronoun in the accusative comes first («Du hast sie ihm gegeben» = gliel'hai dato tu); «gehören» + dative = essere di; «hin» and «her» (Geh hin!, Komm her!). It settles «Wie geht es Ihnen?» (6). Seen: «gegeben» (a strong participle: 43); «Herrn Braun» (47); «Setz dich!» (45).
- Words: die Bohrmaschine, -n; die Maschine, -n; der Herr, -en; die Reise, -n; geben, gibt, hat gegeben; gehören, zeigen; hin, her, jemand. F: «die Maschine» is a machine or a plane, never the car.
- Notes: «mir» and «mich» where Italian has one "mi"; «Wie geht es dir?»; «Das gehört mir»; what a neighbour lends.
- Sounds: «ihr», «ihm», «ihn»: three long i's, only the end tells them apart.
- Culture: none.
- Refs: 6 («Ihnen»), 24 («ihn», «sie», «es»), 20 (neighbours), 36 (past).

### 38 · A2 · 16 lines · ~122 words · Kann ich Ihnen helfen? (Posso aiutarla?)
- Scene (the fourth floor of a department store): an assistant and a man among the coats. «Guten Tag! Kann ich Ihnen helfen?» «Nein, danke, ich sehe mich nur um.» «Wenn Sie eine andere Größe brauchen, hole ich sie Ihnen gern.» «Danke, sehr nett.» «Dieser Mantel passt Ihnen gut!» «Ich habe schon einen Mantel.» «Wenn Sie Schuhe suchen, müssen Sie in den zweiten Stock gehen.» «Da habe ich schon alles gesehen.» «Sind Sie schon lange hier?» «Seit drei Stunden!»
- Voices: f (assistant) opens, m ends.
- Last line: «Ja, Sie können mir doch helfen: Wo ist der Ausgang?»
- Grammar: explained: verbs that want the dative where Italian has a direct object: «helfen» (aiutare qualcuno = helfen + dative), «danken», «gratulieren», «passen», «antworten»; «wenn» = quando, se: verb at the end, and the main clause then starts with its verb («Wenn Sie eine andere Größe brauchen, hole ich sie»); «fragen nach». Seen: «ich sehe mich um» (45); «dieser» (43).
- Words: der Ausgang, ¨-e; der Eingang, ¨-e; die Größe, -n; der Schuh, -e; das Kaufhaus, ¨-er; helfen, hilft, hat geholfen; passen, danken, antworten; ander-. F: «passen» = andare bene, not passare.
- Notes: «Ich sehe mich nur um» = do solo un'occhiata; «doch» = a pensarci bene; «Kann ich Ihnen helfen?» and «Kann ich dir helfen?»; «Wo ist der Ausgang?».
- Sounds: «-g» at the end of «Ausgang»: ng, no g.
- Culture: none.
- Refs: 37 (dative), 33, 34 (verb last), 25 (verb second).

### 39 · A2 · 16 lines · ~124 words · Weihnachtsgeschenke (Regali di Natale)
- Scene (a kitchen table in December): a couple with a list. «Was schenken wir deiner Mutter?» «Meiner Mutter schenken wir das Buch.» «Und wem schenken wir den Wein?» «Meinem Vater. Und dem Kind von Eva die Puppe.» «Bleibt noch dein Bruder.» «Mit meinem Bruder ist es schwer. Er hat alles, außer Geduld.» «Was hat er uns geschenkt?» «Socken. Drei Paar.» «Hast du sie schon getragen?» «Nein, sie sind noch im Paket.»
- Voices: f opens, m ends.
- Last line: «Dann schenken wir ihm seine Socken zurück!»
- Grammar: explained: «wem» = a chi; the articles in the dative: «dem», «der», «dem», and «einem», «einer», «meinem», «meiner»; the prepositions that always take the dative: mit, von, zu, bei, aus, nach, seit, außer (so «am», «im», «vom», «zum», «zur» are explained); the person before the thing («Wir schenken meinem Vater den Wein»). Seen: «getragen» (43).
- Words: das Geschenk, -e; das Weihnachten, -; der Vater, ¨-; das Buch, ¨-er; die Socke, -n; das Paar, -e; die Geduld (no plural); schenken, tragen (trägt); außer. F: «Paar» with a capital = un paio, «paar» small («ein paar») = qualche.
- Notes: «Das ist ein Geschenk für ihn» or «Das schenke ich ihm»; «Bleibt noch ...»; «zurück» in front of many verbs; «Frohe Weihnachten!».
- Sounds: «-em» against «-en»: here the ear needs help, close the lips.
- Culture: presents are opened on the evening of 24 December (Heiligabend); the tree, the four candles of Advent, the calendar with twenty-four doors.
- Refs: 37 (dative pronouns), 23 («nach der Party»), 34 («mit der Trompete»), 20 («am», «im»).

### 40 · A2 · 17 lines · ~125 words · Siehst du nichts? (Non vedi niente?)
- Scene (a living room): he has just come home; she waits. «Siehst du nichts?» «Doch! Du hast eine neue Brille. Sie gefällt mir!» «Die habe ich seit drei Jahren.» «Dann ... du trägst einen neuen Pullover?» «Den habe ich von deinen Eltern bekommen.» «Ich weiß es: Du hast das alte Sofa verkauft!» «Das Sofa ist hier. Gefällt es den Kindern nicht?» «Doch. Es ist heute heller hier ... Hast du eine neue Lampe gekauft?» «Kalt, ganz kalt!» «Neue Schuhe?»
- Voices: f opens, f ends.
- Last line: «Nicht bei mir! Unser Wohnzimmer ist jetzt grün!»
- Grammar: explained: «gefallen» + dative, built like the Italian piacere («Sie gefällt mir»); the dative plural: «den» and an «-n» on the noun (den Kindern, von deinen Eltern, seit drei Jahren); the participle without «ge-» after be-, ge-, er-, ver- (bekommen, gefallen, verkauft); the adjective, second step: after der, ein, mein in the accusative and dative: «-en» nearly everywhere («einen neuen Pullover», «mit der neuen Brille»), but «eine neue Brille», «ein neues Sofa». Seen: «heller» (comparative: 57); «neue Schuhe» (50).
- Words: die Brille, -n; der Pullover, -; die Eltern (plural only); das Wohnzimmer, -; die Wand, ¨-e; gefallen, gefällt, hat gefallen; bekommen, hat bekommen; verkaufen, hat verkauft; grün, hell. F: «bekommen» = ricevere, never diventare («werden»).
- Notes: «Kalt!», «Warm!» in a guessing game: «kalt» is freddo, not caldo; «gern haben», «mögen», «gefallen»: three ways to like; «bei mir» = addosso a me, da me; «Brille» is singular.
- Sounds: «kalt» and «alt» with a short a.
- Culture: none.
- Aside: two cases, then three: you have been using them all along, now they have a name.
- Refs: 37, 39 (dative), 35 (adjective, first step), 23 («mögen»), 36 (participle).

### 41 · A2 · 17 lines · ~126 words · Der Hamster ist weg (Il criceto è scappato)
- Scene (a flat, two children on the floor; f and m): «Der Hamster ist weg! Der Käfig ist offen!» «Ist er unter dem Bett?» «Nein. Da! Er läuft hinter den Schrank!» «Jetzt sitzt er hinter dem Schrank. Komm heraus!» «Er läuft in die Küche!» «Mach die Tür zu! Ist er auf dem Tisch?» «Nein, zwischen den Stühlen ... Weg ist er.» «Leg ein Stück Käse vor die Tür.» «Gib mir das Licht. Warte! Im Käfig, unter dem Heu, schläft etwas.» «Das ist er ja!»
- Voices: f opens, f ends.
- Last line: «Das ist der Hamster? Und wer läuft dann in der Küche?»
- Grammar: explained: the nine prepositions with two cases: in, an, auf, unter, über, vor, hinter, neben, zwischen: where something is, dative («Er sitzt hinter dem Schrank»), where it goes, accusative («Er läuft hinter den Schrank»): the question is «wo?» or «wohin?», where Italian does not mark the difference; «geben» with two objects again.
- Words: der Hamster, -; der Käfig, -e; der Schrank, ¨-e; das Bett, -en; die Tür, -en; das Stück, -e; das Licht, -er; das Heu (no plural); offen, heraus. F: «der Schrank» is a cupboard or a wardrobe.
- Notes: «Weg ist er!» for effect; «ein Stück Käse», no "di"; «Das ist er ja!» («ja» = guarda un po'); «aufmachen», «zumachen», «offen», «zu».
- Sounds: «Käfig» ends in iç; «Tür» with long ü.
- Culture: none.
- Refs: 26 («ins»), 27 («in die Berge»), 38 («in den zweiten Stock»), 29 («aufmachen»), 37 («mir»).

### 42 · A2 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (a staircase, moving day): a removal man asks the owner of the furniture: «Wohin kommt der Tisch?» «In die Küche, neben das Fenster.» «Und das Bett?» «Ins Schlafzimmer.» «Das Klavier steht schon im Wohnzimmer.» «Sie haben mir sehr geholfen!» «Kein Problem. Die Aussicht aus dem dritten Stock ist sehr schön.»
- Voices: m (removal man) opens, f ends.
- Last line: «Im dritten? Meine Wohnung ist im vierten Stock!»
- Sections: 1 the dative: articles, possessives and the plural in «-n» (table: nominative, accusative, dative); 2 the pronouns in three cases (table); 3 the prepositions: with the accusative, with the dative, with both (table); 4 «wo», «wohin», «woher» with «hin» and «her» (table: hier, hierher, dort, dorthin); 5 the regular participle and the one without «ge-» (table); 6 the verbs with the dative; 7 the points of the compass and the sixteen Länder of the Federal Republic (list, as a completion).
- Refs: 36–41, 22, 33.

## Week 7

### 43 · A2 · 16 lines · ~128 words · Wann bist du gekommen? (A che ora sei tornata?)
- Scene (a dark hallway, early morning): a father with a torch, a grown-up daughter on the stairs. «Wann bist du nach Hause gekommen?» «Um elf, Papa.» «Ich habe dich nicht gehört.» «Ich bin ganz leise die Treppe hinaufgegangen.» «Und wo bist du gewesen?» «Wir sind ins Kino gegangen, und dann ist der letzte Bus nicht gekommen.» «Und warum bist du jetzt aufgestanden?» «Ich habe diese Tür gehört. Ich habe Licht gesehen.» She points at his feet.
- Voices: m (father) opens, f (daughter) ends.
- Last line: «Und du, Papa? Warum hast du die Schuhe in der Hand?»
- Grammar: explained: the past with «sein» for going somewhere and for a change of state, much as in Italian (ich bin gekommen, ich bin aufgestanden), but the participle never agrees (sie ist gekommen) and «sein» goes also with «laufen», «schwimmen» (ho corso = ich bin gelaufen); the separable participle: «-ge-» in the middle (aufgestanden, angerufen, mitgebracht); the strong participles in «-en» (gekommen, gesehen, gegangen), to learn with the verb; «dieser», «diese», «dieses» with the endings of «der». Seen: «gewesen» (53).
- Words: das Kino, -s; die Treppe, -n; der Bus, die Busse; kommen, ist gekommen; gehen, ist gegangen; aufstehen, ist aufgestanden; sehen, sieht, hat gesehen; leise, letzt-. F: «leise» = piano, a bassa voce.
- Notes: «nach Hause kommen»; «Ich bin ... gewesen» and «Ich war» (45); reflexive verbs take «haben» where Italian takes essere (from 45); «ganz» = del tutto.
- Sounds: the stress stays on the prefix in the participle (aufgestanden, angekommen).
- Culture: none.
- Aside: the past is complete: you can tell what you did yesterday.
- Refs: 36, 40 (participles), 11 (separable verbs), 41 («in der Hand»).

### 44 · A2 · 16 lines · ~129 words · Wo liegt der Schlüssel? (Dov'è la chiave?)
- Scene (a professor's study): he is looking for his glasses, his assistant has tidied up. «Wissen Sie, wo meine Brille liegt?» «Ich habe sie auf das Wörterbuch gelegt.» «Und wo steht das Wörterbuch?» «Ich habe es in den Schrank gestellt. Hier hat zu viel gelegen!» «Der Schrank ist zu.» «Ja, ich habe ihn abgeschlossen.» «Dann geben Sie mir den Schlüssel.» «Ich weiß nicht mehr, wohin ich ihn gelegt habe ... Aber ich habe es aufgeschrieben!» «Sehr gut! Und wo ist der Zettel?»
- Voices: m (professor) opens, f (assistant) ends.
- Last line: «Der Zettel? Den habe ich auch in den Schrank gelegt!»
- Grammar: explained: Italian says essere or mettere, German says how: «stehen» and «stellen» (upright), «liegen» and «legen» (flat), «hängen»: the first of each pair with «wo» and the dative, the second with «wohin» and the accusative; the indirect question: the question word, then the verb at the end («Ich weiß nicht, wo er liegt»).
- Words: das Wörterbuch, ¨-er; der Zettel, -; liegen, hat gelegen; stehen, hat gestanden; legen, hat gelegt; stellen, hat gestellt; abschließen, hat abgeschlossen; aufschreiben, hat aufgeschrieben. F: «der Zettel» = foglietto, biglietto; «die Notiz» = appunto, not notizia.
- Notes: the regular verb is the one that puts («legen, gelegt»), the strong one the one that lies («liegen, gelegen»); «Der Schrank ist zu»; «nicht mehr wissen»; a book «steht» on a shelf and «liegt» on a table.
- Sounds: short ü in «Schlüssel», long u at the end of «Wörterbuch».
- Culture: none.
- Refs: 41 (where and where to), 34 (verb last), 16 (key), 43 (participles).

### 45 · A2 · 16 lines · ~130 words · Klassentreffen (Ritrovo di classe)
- Scene (a school hall, twenty years later): a woman greets a man at the buffet. «Du hast dich gar nicht verändert! Du warst immer so lustig!» «War ich das?» «Ja! Wir waren alle in dich verliebt.» «Oh, das hat mir niemand gesagt.» «Hier hast du gesessen, am Fenster, bis zum Abitur.» «Hier? Es ist sehr hell.» «Und Mathe war dein Problem!» «Das stimmt.» «Setz dich doch! Erinnert sich noch jemand an Herrn Lehmann?» «Ich nicht. Ist er nett gewesen?»
- Voices: f opens, m ends.
- Last line: «Entschuldigung, ich war nie an dieser Schule. Ich warte nur auf meine Frau!»
- Grammar: explained: «ich war», «du warst», «er war», «wir waren»: the simple past of «sein», used by everybody instead of «ich bin gewesen»; «sitzen» (to be sitting, wo) and «sich setzen» (to sit down, wohin); the reflexive verb: mich, dich, sich, uns, euch, sich, right after the verb in a statement, with «haben» in the past («Du hast dich nicht verändert» = non sei cambiato); «jemand», «niemand»; «bis zu» + dative. Seen: «sich erinnern an» (74), «warten auf» (75).
- Words: die Schule, -n; die Klasse, -n; das Abitur, -e; das Fenster, -; das Gymnasium, die Gymnasien; sitzen, hat gesessen; sich setzen, hat sich gesetzt; sich verändern, hat sich verändert; lustig, verliebt, nie. F: «das Gymnasium» is the liceo, not the gym (die Turnhalle, das Fitnessstudio).
- Notes: «gar nicht» = per niente; «Das stimmt» = è vero; «Setz dich doch!»; «verliebt in» + accusative; «Mathe» for Mathematik.
- Sounds: ss after a short vowel (Klasse, gesessen), a sharp s; the stress of «sich verändern».
- Culture: school after the fourth class splits into several kinds (in Berlin and Brandenburg after the sixth); the Abitur is the exam at the end of the Gymnasium.
- Aside: a class reunion is a good place to use the past tense: so is your diary.
- Refs: 43 (past), 37 («Herrn Braun»), 34 (verb last).

### 46 · A2 · 16 lines · ~131 words · Der Fahrradunfall (L'incidente in bicicletta)
- Scene (a phone call to an insurance company): «Was ist passiert?» «Ich hatte einen Unfall. Ich bin mit dem Fahrrad gefallen.» «Oh! Hatten Sie einen Helm?» «Ja, den hatte ich.» «Und das Fahrrad?» «Es ist kaputt. Und die Tür auch.» «Sie sind gegen eine Tür gefahren?» «Ja, die Tür vom Kühlschrank.» «Ein Kühlschrank auf der Straße?» «Nein, in der Küche.» «Moment, ich habe das notiert, aber ich habe es nicht verstanden. Sie fahren in Ihrer Küche Fahrrad?»
- Voices: f (insurance clerk) opens, m ends.
- Last line: «Nur wenn es regnet!»
- Grammar: explained: «ich hatte», «du hattest», «er hatte», «wir hatten»: with «war», the second simple past everybody uses; the participle of the verbs in «-ieren», without «ge-» (passiert, telefoniert, notiert); more strong participles (gefallen, verstanden, gefahren); «trotzdem» = eppure, lo stesso, in first place with the verb after it. Recycle: accusative with «gegen», dative with «mit».
- Words: der Unfall, ¨-e; das Fahrrad, ¨-er; der Helm, -e; der Kühlschrank, ¨-e; die Versicherung, -en; fallen, fällt, ist gefallen; verstehen, hat verstanden; passieren, ist passiert; notieren, hat notiert; kaputt, trotzdem. F: «notieren» = annotare; «kaputt» = rotto, of things and, jokingly, of people.
- Notes: «Was ist passiert?» with «sein»; «Rad fahren» and «Fahrrad fahren»; «gefallen» twice: the participle of «fallen» and the verb of 40; «verstehen» keeps its stress in the participle.
- Sounds: «-ieren» again in the participle (passiert, notiert).
- Culture: private liability insurance (Haftpflichtversicherung), which most households have, for the damage you do to others.
- Refs: 43 (past with «sein»), 45 («war»), 38 («wenn»), 33 («gegen»).

### 47 · A2 · 17 lines · ~132 words · Das Bett des Königs (Il letto del re)
- Scene (a guided tour of a castle): «Und das ist das Schlafzimmer des Königs.» «Ist das wirklich das Bett des Königs?» «Ja. Bitte setzen Sie sich nicht!» «Und wem gehört die Krone da?» «Das ist nur die Krone eines Schauspielers. Man hat hier gerade einen Film gemacht.» «Und der Hut?» «Der Hut des Films.» «Es ist sehr ruhig hier im Schloss.» «Ja, die Familie des Königs ist im Jahr 1918 ausgezogen.» «Und wessen Schuhe sind das unter dem Bett?»
- Voices: f (guide) opens, f ends.
- Last line: «Das sind die Schuhe des Wärters. Er schläft im Bett des Königs!»
- Grammar: explained: the fourth case, the genitive, di: masculine and neuter «des», «eines», «meines» with «-s» or «-es» on the noun («das Bett des Königs», «die Tür des Hauses»); in speech «von» + dative often takes its place (12); names with «-s» in front («Peters Schal», 23); the weak nouns, «-n» in every case but the first (der Herr, des Herrn; der Junge, der Kollege); «sich» for «Sie» («Setzen Sie sich!»). Seen: «wessen» (68).
- Words: der König, -e; die Königin, -nen; das Schloss, ¨-er; die Krone, -n; der Hut, ¨-e; der Wärter, -; die Familie, -n; der Schauspieler, -; ruhig, gerade. F: «die Familie» = famiglia, «der Familienname» = cognome.
- Notes: «gerade» = proprio adesso; «das Schloss» is a castle and a lock; «im Jahr 1918» or «1918», never «in 1918»; «Es ist sehr ruhig hier».
- Sounds: «-ig» said iç at the end (König), with a g again before a vowel (die Könige).
- Culture: the German princes lost their thrones in 1918; many castles are museums today.
- Refs: 23 (names in «-s»), 12 («von»), 39 («wem»), 45 (sich setzen).

### 48 · A2 · 17 lines · ~133 words · Die Farbe der Fassade (Il colore della facciata)
- Scene (a meeting of flat owners): the chair and a tenant. «Das Thema des Abends ist die Farbe der Fassade.» «Schon wieder!» «Die Meinung der Nachbarn im ersten Stock ist: Gelb.» «Gelb ist die Farbe der Post!» «Die Familie im zweiten Stock will Blau.» «Und die Kinder der Familie wollen Rosa.» «Grün?» «Das Haus am Ende der Straße ist schon grün.» «Mir ist es egal. Ich will nach Hause!» «Sie wohnen doch hier.» «Weiß ist zu teuer, Schwarz ist zu dunkel ...» «Es ist halb elf!»
- Voices: f (chair) opens, f ends.
- Last line: «Gut. Dann bleibt die Farbe dieselbe: grau!»
- Grammar: explained: the genitive of the feminine and of the plural: «der», «einer», «meiner», nothing added to the noun («die Farbe der Fassade», «die Meinung der Nachbarn»); «derselbe», «dieselbe», «dasselbe» = lo stesso, both parts change; «egal» with the dative («Das ist mir egal»); the colours as nouns, with a capital.
- Words: die Fassade, -n; das Thema, die Themen; die Meinung, -en; das Ende, -n; die Mehrheit, -en; das Haus, ¨-er; rosa, grau, dunkel, teuer, egal. F: «das Thema» is neuter, il tema.
- Notes: «Schon wieder!» = di nuovo!; «am Ende der Straße»; «rosa» never changes; «teuer» loses an e («ein teures Haus»); «dasselbe» and «das Gleiche».
- Sounds: -eu- in «teuer», «Leute», «neu».
- Culture: none.
- Refs: 47 (genitive), 30 (colours), 37 (dative with a state).

### 49 · A2 · revision · 15 lines · Wiederholung (Ripasso)
- Scene (a hotel breakfast room): the receptionist and a tired guest. «Haben Sie gut geschlafen?» «Nein. Das Bett war zu kurz, und an der Wand waren Elefanten.» «Elefanten?» «Ja, blaue Elefanten. Und im Bett hat ein Ball gelegen!» «Das tut mir sehr leid. Wer hat Ihnen den Schlüssel gegeben?» «Niemand. Die Tür war offen.» «Welche Nummer war das denn?» «Zwölf.»
- Voices: f (receptionist) opens, f ends.
- Last line: «Nummer zwölf? Das ist das Spielzimmer der Kinder!»
- Sections: 1 the four cases of der, ein, kein, mein: the whole table (masculine, feminine, neuter, plural), and what each case is for; 2 the genitive and «von»; weak nouns; 3 the participles: regular, strong, separable, without «ge-», in «-ieren» (table); «haben» or «sein»; 4 «war» and «hatte» (table); 5 where and where to: the nine prepositions, stehen / stellen, liegen / legen, sitzen / sich setzen, hängen (table); 6 the adjective, second step: after der and ein, all four cases (table); 7 «dieser», «welcher», «jeder», «derselbe».
- Aside: from tomorrow the second wave: each day one old lesson comes back, this time from Italian into German.
- Refs: 43–48, 36, 39–41.

## Week 8

### 50 · A2 · 17 lines · ~135 words · Frische Fische! (Pesci freschi!)
- Scene (the Fischmarkt in Hamburg, Sunday, eight in the morning): a stallholder shouts, a woman stops. «Frischer Fisch! Warme Brötchen! Kaltes Bier!» «Kaltes Bier? Um acht Uhr morgens?» «Guter Käse aus Holland! Süße Bananen!» «Sie haben eine laute Stimme!» «Man braucht eine gute Stimme, um frischen Fisch zu verkaufen!» «Und ich bin gekommen, um Blumen zu kaufen.» «Nehmen Sie einen Aal! Zwei Aale! Mit fünf Bananen für zehn Euro!» «Und welcher Fisch schmeckt Ihnen am Morgen?»
- Voices: m (stallholder) opens, m ends.
- Last line: «Mir? Ich mag keinen Fisch!»
- Grammar: explained: the adjective, third step: with no article it takes the ending of the article itself («frischer Fisch» like «der», «kaltes Bier» like «das», «warme Brötchen» like «die»), nominative and accusative; «um ... zu» + infinitive = per, allo scopo di; «zu» inside a separable verb is for 66.
- Words: der Markt, ¨-e; das Bier, -e; die Banane, -n; die Blume, -n; der Aal, -e; die Ware, -n; schmecken, hat geschmeckt; süß, frisch, warm, kalt. F: «kalt» = freddo; caldo is «warm» or «heiß».
- Notes: «Wie schmeckt es Ihnen?» with the dative; the tongue twister «Fischers Fritze fischt frische Fische»; «acht Uhr morgens»; «Holland» in everyday speech for the Netherlands.
- Sounds: sch and fr: the tongue twister said slowly.
- Culture: the Hamburg Fischmarkt on Sunday morning, with its market criers, an institution since 1703; it closes at half past nine in the morning (the opening hour to check with a source: a later start was discussed in 2026).
- Aside: the second wave starts: today, after this lesson, take lesson 1, read the Italian and say it in German.
- Refs: 31 («guter Kuchen»), 29 («warmes Wasser»), 26 («zu»), 40 («gefällt mir»).

### 51 · B1 · 13 lines · ~136 words · Frau Benz fährt los (La signora Benz parte)
- Scene (text, an audio guide in a car museum): Bertha Benz is born in Pforzheim in 1849: «Bertha Benz ist 1849 in Pforzheim geboren.» Her husband Carl has built a car, but nobody wants it. «Am 5. August 1888 ist sie früh am Morgen losgefahren»: with her two sons, without telling him, she drives from Mannheim to her mother in Pforzheim, about a hundred kilometres. She needs petrol: in Wiesloch she buys it from the chemist. In the evening she sends her husband a telegram. The journey has made the car famous.
- Voices: f, one voice.
- Last line: «Die erste Tankstelle der Welt war also eine Apotheke!»
- Grammar: explained: «geboren» with «sein» («Sie ist 1849 geboren»); the years up to 1999 in hundreds (achtzehnhundertneunundvierzig), with «im Jahr» or alone, never with "in"; «ist geworden» («Das Auto ist berühmt geworden»); time before place («am Abend in Pforzheim»); «bei» + dative = da, presso. Recycle: the past with «sein» and «haben», told in the Perfekt on purpose (the simple past: 64).
- Words: das Benzin (no plural); die Tankstelle, -n; die Apotheke, -n; die Welt, -en; die Fahrt, -en; das Telegramm, -e; losfahren, ist losgefahren; werden, wird, ist geworden; bauen, hat gebaut; berühmt, niemand. F: «das Benzin» = benzina: the name comes from chemistry, not from Benz.
- Notes: «losfahren», «los!»; «die erste ... der Welt»; «also» again; the point after an ordinal («am 5. August» is read «am fünften August»).
- Sounds: how a year is said; Benz and Benzin (the stress moves).
- Culture: the text itself; the Bertha Benz Memorial Route follows the way she took.
- Refs: 22 (dates), 43 (past with «sein»), 47 («im Jahr»), 16 («also»).

### 52 · B1 · 17 lines · ~138 words · Vor oder zurück? (Avanti o indietro?)
- Scene (a bedroom, the last Sunday in March): «Es ist schon halb zehn! Um Viertel nach zehn kommen deine Eltern!» «Halb zehn? Ich bin doch erst um eins ins Bett gegangen.» «Heute Nacht hat die Sommerzeit begonnen.» «Stellt man die Uhr da vor oder zurück?» «Im Frühling vor. Eine Stunde weg!» «Kein Wunder, dass ich so müde bin.» «Ich konnte auch nicht schlafen. Komm, steh auf! Die Uhr in der Küche habe ich heute Morgen schon vorgestellt.» «Die Uhr in der Küche? Die habe ich gestern Abend vorgestellt!»
- Voices: f opens, f ends.
- Last line: «Du auch? Dann ist es erst halb neun!»
- Grammar: explained: the clock in full: «Viertel nach», «Viertel vor», «halb» again (halb neun = 8:30), «fünf vor halb neun»; «erst» = solo, appena (of time) against «nur»; «weg» as a word and a prefix; the nouns in «-heit» and «-keit», all feminine. Seen: «konnte» (65).
- Words: die Sommerzeit (no plural); das Viertel, -; der Frühling, -e; der Herbst, -e; die Nacht, ¨-e; vorstellen, hat vorgestellt; beginnen, hat begonnen; pünktlich, erst. F: «der Herbst» = autunno; «sich vorstellen» (62) is another verb.
- Notes: a memory aid: in spring the garden chairs go out in front of the house (vor), in autumn back (zurück); «doch» = ma se ...; «heute Nacht» = stanotte; «ins Bett gehen».
- Sounds: «Viertel» with a short i.
- Culture: summer time begins on the last Sunday in March and ends on the last Sunday in October; arriving five minutes early is on time.
- Refs: 20, 25 (the clock), 19 («Kein Wunder!»), 44 («stellen»).

### 53 · B1 · 16 lines · ~140 words · Ein Mann mit rotem Bart (Un uomo con la barba rossa)
- Scene (the advertising desk of a newspaper): «Sie möchten eine Anzeige aufgeben?» «Ja: Ich suche einen Mann mit rotem Bart und grüner Jacke.» «Mit kurzen oder langen Haaren?» «Mit kurzen Haaren und mit blauen Augen. Er ist ein Unbekannter: Er hat im Zug neben mir gesessen.» «Ach, wie romantisch! Eine Liebe auf den ersten Blick!» «Nein, nein. Seien Sie nicht so neugierig!» «Aber ich muss doch etwas schreiben. Ist der Unbekannte mit Ihrem Geld weggelaufen?» «Nein, mit seinem Buch!»
- Voices: m (newspaper clerk) opens, f ends.
- Last line: «Ich habe zwei Stunden mitgelesen. Und jetzt weiß ich nicht, wie es endet!»
- Grammar: explained: the third step goes on: with no article in the dative: «mit rotem Bart», «mit grüner Jacke», «mit kurzen Haaren»: the ending of «dem», «der», «den»; an adjective can become a noun, with a capital and its own ending (der Unbekannte, ein Unbekannter; der Reisende); «Seien Sie!», the order of «sein», with «Sei!», «Seid!»; «gewesen».
- Words: der Bart, ¨-e; die Jacke, -n; das Haar, -e; die Anzeige, -n; die Zeitung, -en; der Blick, -e; der Zug, ¨-e; aufgeben, hat aufgegeben; lesen, liest, hat gelesen; kurz, lang, neugierig. F: «die Jacke» = giacca; «das Haar» is used in the plural for i capelli.
- Notes: «Liebe auf den ersten Blick»; «mitlesen» = leggere insieme, di nascosto; «neugierig» = curioso; «Wie es endet» as an indirect question (44).
- Sounds: «-em», «-en», «-er»: the three endings in one sentence.
- Culture: none.
- Refs: 50 (no article), 34, 39 («mit»), 44 (indirect question).

### 54 · B1 · 16 lines · ~141 words · Warum? Darum! (Perché? Perché sì!)
- Scene (a classroom): a teacher and a pupil. «Habt ihr alle eure Hefte?» «Nein, ich nicht.» «Wo ist dein Heft?» «Ich habe es nicht, weil unser Drucker kaputt ist.» «Für ein Heft braucht man keinen Drucker.» «Ich habe es verloren, weil ich so schnell gelaufen bin.» «Und warum bist du gelaufen?» «Ich bin gelaufen, denn ein Hund ist hinter mir hergelaufen.» «Welche Farbe hatte er?» «Braun! Nein, weiß! Er hat mein Heft gefressen!» «Hast du es verloren, oder hat er es gefressen?» «Zuerst das eine, dann das andere.» «Warum hast du so viele Ausreden?»
- Voices: f (teacher) opens, m (pupil) ends.
- Last line: «Weil ich den ganzen Abend Ausreden geübt habe!»
- Grammar: explained: «weil» = perché, in an answer: a comma and the verb at the end («weil unser Drucker kaputt ist»), the auxiliary last of all («weil ich gelaufen bin»); «denn» = perché, poiché, with the normal order; «Warum?» only asks; a clause with «weil» in first place turns the main clause round («Weil ich müde bin, bleibe ich hier»); «euer», «eure» (the e that drops) = vostro. Recycle: «legen», «liegen».
- Words: das Heft, -e; der Drucker, -; die Ausrede, -n; der Schüler, -; die Schülerin, -nen; die Hausaufgabe, -n; verlieren, hat verloren; laufen, läuft, ist gelaufen; fressen, frisst, hat gefressen; braun, darum. F: «warum» asks, «weil» answers: Italian has one perché.
- Notes: «Darum!» = perché sì!; «das eine ... das andere»; «Ausrede» = scusa inventata, against «Entschuldigung»; «hinter mir her».
- Sounds: none.
- Culture: none.
- Refs: 34 (verb last), 38 («wenn»), 10 («denn» in a question), 18 («fressen»).

### 55 · B1 · 16 lines · ~142 words · Die Wahrsagerin (L'indovina)
- Scene (a tent at a village fair): a fortune teller and a sceptical man. «Kommen Sie herein! Ich werde Ihnen Ihre Zukunft zeigen.» «Los, ich bin neugierig.» «Sie werden eine lange Reise machen.» «Wann?» «Bald. Und Sie werden viele Kinder haben.» «Ich habe schon vier!» «Eines Ihrer Kinder wird berühmt werden.» «Nur eines?» «Ich sehe ein großes Haus.» «Das wird meinem Vermieter gefallen.» «Und jetzt werden Sie mir fünfzig Euro geben.»
- Voices: f (fortune teller) opens, m ends.
- Last line: «Haben Sie das nicht gesehen? Ich habe kein Geld dabei!»
- Grammar: explained: the future with «werden» + infinitive at the end («Sie werden eine Reise machen»): for promises, forecasts and suppositions («Das wird stimmen» = sarà vero); every day the present is enough (10); the two uses of «werden» so far: diventare and the future; «los!».
- Words: die Zukunft (no plural); das Glück (no plural); der Vermieter, -; das Zelt, -e; die Hand, ¨-e; zeigen, hat gezeigt; aufhören, hat aufgehört; bald, neugierig, dabei. F: «das Glück» = fortuna and felicità.
- Notes: «Kommen Sie herein!»; «Ich habe kein Geld dabei» = con me; «wird» + a guess; «bald» and «Bis bald!».
- Sounds: «Zukunft» with the stress on the prefix.
- Culture: none.
- Aside: more than half the course: you now know three ways to say the past and two to say the future.
- Refs: 22 («werden»), 10 (present for the future), 37 («Ihnen»).

### 56 · B1 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (a train that has stopped in the fields): a passenger and the conductor. «Warum stehen wir?» «Weil ein Schaf auf den Gleisen liegt.» «Und wann werden wir weiterfahren?» «Wenn das Schaf will.» «Haben Sie es mit frischem Gras versucht?» «Ja. Es mag kein Gras. Es hat nur alte Zeitungen gefressen.» «Ich werde zu spät kommen!» «Moment, mein Kollege ruft an ... Gute Nachrichten!»
- Voices: f (passenger) opens, m (conductor) ends.
- Last line: «Das Schaf liegt nicht mehr auf den Gleisen. Es sitzt jetzt im Speisewagen!»
- Sections: 1 the adjective in full: after der, after ein, with no article (three tables, four cases); the short rule: somebody must show the case, the article or the adjective; 2 adjectives as nouns; 3 the future and the uses of «werden»; 4 the possessives complete, with «unser» and «euer»; 5 «weil», «denn», «dass», «wenn», «um ... zu» (table: where the verb goes); 6 the clock and the years; 7 the verbs of position with their participles.
- Refs: 50–55, 40, 44, 49.

## Week 9

### 57 · B1 · 16 lines · ~146 words · Früher war alles besser (Una volta era tutto meglio)
- Scene (a bench with a view of the Alps): a girl and her grandfather. «Als ich so alt war wie du, waren die Winter kälter.» «Und der Schnee, Opa?» «Höher! Und der Weg zur Schule war länger.» «Waren die Berge auch höher?» «Die Zugspitze war immer der höchste Berg Deutschlands. Aber sie war größer als heute.» «Größer?» «Und die Äpfel waren süßer, die Brötchen waren billiger: Sie haben nämlich fünf Pfennig gekostet.» «Und du, Opa?» «Ich war der schnellste Junge im Dorf.» «War wirklich alles größer?»
- Voices: f (grandchild) opens, m (grandfather) ends.
- Last line: «Natürlich war alles größer. Ich war ja kleiner!»
- Grammar: explained: the comparative in «-er», often with the Umlaut (alt, älter; groß, größer; kalt, kälter), never with "mehr"; «als» after it = di, che; the superlative in «-st» before a noun («der höchste Berg», «der schnellste Junge»); gut, besser, best-; hoch, höher, höchst-; viel, mehr, meist-; «als» = quando, for one time or one stretch of the past, verb at the end; «nämlich» after the verb = cioè, infatti. Seen: «so alt wie» (58).
- Words: der Winter, -; der Sommer, -; der Schnee (no plural); der Weg, -e; der Junge, -n; das Mädchen, -; das Dorf, ¨-er; der Pfennig, -e; besser, billig, hoch, früher. F: «hoch» = alto of things, «groß» of people; «alt» = vecchio.
- Notes: «früher» = una volta and prima; «ja» = lo sai anche tu; «der Junge» is weak (47); a country's name with «-s» (Deutschlands).
- Sounds: the h of «hoch» goes and comes back (hoch, höher, der höchste).
- Culture: the Zugspitze, 2962 metres, Germany's highest mountain; the mark and the pfennig until the end of 2001.
- Refs: 45 («war»), 47 (genitive, weak nouns), 40 («heller»).

### 58 · B1 · 13 lines · ~147 words · Das Rathaus von Schilda (Il municipio di Schilda)
- Scene (text, a tale in two parts, told by a grandmother's voice): the people of Schilda want a new town hall, bigger and finer than the one next door. They meet on the square, they all have ideas, they fell the trees on the hill and carry the trunks down; one trunk rolls down by itself: so they carry the others up again and let them roll. They build three walls instead of four, it is so practical. The day of the opening comes: they walk in, and they see nothing. «Als alle im Rathaus waren, hat niemand etwas gesehen.»
- Voices: f, one voice.
- Last line: «Im neuen Rathaus war es so dunkel wie in einem Sack!»
- Grammar: explained: «so ... wie» = così ... come, tanto ... quanto, against «als» with the comparative; «sich treffen» (Sie haben sich auf dem Platz getroffen); a tale normally uses the simple past: here it is told in the Perfekt, on purpose, with «war» and «hatte»; German quotation marks („ below, “ above).
- Words: das Rathaus, ¨-er; der Bürger, -; der Platz, ¨-e; der Baum, ¨-e; der Sack, ¨-e; die Idee, -n; sich treffen, trifft sich, hat sich getroffen; tragen, trägt, hat getragen; bauen, hat gebaut; bringen, hat gebracht; klug, dunkel. F: «der Platz» = piazza, posto, spazio.
- Notes: «die Schildbürger», in the dictionary since then for clever fools; «klug» and «dumm»; «hinauf» and «hinunter»; «es war einmal» = c'era una volta.
- Sounds: none.
- Culture: the Schildbürger, a folk book of 1598: a legend, Schilda is an invented town.
- Refs: 57 (comparative), 45, 46 («war», «hatte»), 43 (participles).

### 59 · B1 · 13 lines · ~148 words · Das Rathaus von Schilda (Ende) (Il municipio di Schilda, fine)
- Scene (text, second part): why is it dark? They sit in council with a candle on every hat. One has an idea: light can be carried like water. At noon, while the sun is hot, they fill sacks, buckets and pots with sunlight, tie them up and empty them inside: it stays dark. Then they take off the roof: a fine summer! In autumn, when it starts to rain, the roof goes back on. In the dark one of them, feeling his way along the wall, sees a thin ray of light through a crack.
- Voices: f, one voice.
- Last line: «„Freunde“, hat er gerufen, „wir haben ja die Fenster vergessen!“»
- Grammar: explained: a clause first, then the verb of the main clause at once («Als der Regen gekommen ist, haben sie das Dach wieder gebaut»): the comma stands between two verbs; «beim» + infinitive noun = mentre, a («beim Suchen» = cercando); «immer» + comparative («immer dunkler» = sempre più buio); «warten auf» + accusative.
- Words: das Dach, ¨-er; der Eimer, -; die Kerze, -n; der Regen (no plural); der Strahl, -en; rufen, hat gerufen; füllen, hat gefüllt; finden, hat gefunden; scheinen, hat geschienen; leer, voll. F: «der Regen» = pioggia; the verb is «regnen».
- Notes: the speech marks and the order «hat er gerufen»; «voll» and «leer»; «ja» in the last line.
- Sounds: none.
- Culture: none (58).
- Aside: you have just read a German tale to the end.
- Refs: 58, 57 («als»), 54 (a clause first), 27 (infinitive as a noun).

### 60 · B1 · 16 lines · ~150 words · Mein Papa ist stärker (Il mio papà è più forte)
- Scene (a sandpit): a boy and a girl. «Mein Papa ist stärker als deiner!» «Meiner ist aber der stärkste von allen. Er trägt zwei Koffer auf einmal!» «Meiner trägt ein Klavier.» «Und wir haben das größte Auto der Straße.» «Unser Auto ist so lang wie ein Bus!» «Mein Papa läuft immer schneller!» «Und meiner hat schon dreimal gewonnen.» «Gegen wen?» «Gegen den Hund.» «Und wer sagt bei euch: „Ins Bett!“?»
- Voices: m opens, f ends.
- Last line: «Meine Mama. Sie ist die stärkste von allen!»
- Grammar: explained: the superlative with its adjective ending, with or without a noun («das größte Auto», «der stärkste von allen»), in the cases met («mit dem größten Koffer»); «einmal», «zweimal», «das erste Mal», «zum zweiten Mal»; comparison with «so ... wie», «nicht so ... wie»; the comparative before a noun («ein stärkerer Mann»). Recycle: the possessive standing alone (32).
- Words: das Mal, -e; die Mama, -s; der Papa, -s; der Sand, -e; gewinnen, hat gewonnen; verlieren, hat verloren; stark, schwach, auf einmal. F: «stark» = forte; «schwer» = pesante, difficile.
- Notes: «auf einmal» = insieme and all'improvviso; «von allen»; «bei euch» = da voi; «Ins Bett!» without a verb.
- Sounds: a line of consonants (stärkste, größte): take the word in two breaths.
- Culture: none.
- Refs: 57 (comparative), 58 («so ... wie»), 32 («meiner»), 47 (genitive).

### 61 · B1 · 17 lines · ~150 words · Bitte warten Sie! (Attenda, per favore!)
- Scene (a telephone line): a recorded voice and a customer whose washing machine walks through the kitchen. «Herzlich willkommen! Für Fragen zu Ihrer Waschmaschine drücken Sie die Eins.» «Eins!» «Für eine tanzende Maschine drücken Sie die Zwei.» «Zwei! Zwei!» «Wie viele Personen wohnen in Ihrem Haushalt?» «Drei. Und eine laufende Maschine!» «Ich habe Sie nicht verstanden. Der nächste freie Kollege ist gleich für Sie da.» «Ich danke Ihnen!» «Wir danken Ihnen für Ihre Geduld.» «Sie ist jetzt im Flur!»
- Voices: f (recorded voice) opens, f ends.
- Last line: «Vielen Dank für Ihren Anruf. Unser Büro ist seit einer Minute geschlossen.»
- Grammar: explained: the present participle: infinitive + «-d», an adjective like any other (kochendes Wasser, eine tanzende Maschine): Italian says it with a clause ("che balla"); «danken» + dative + «für»; the weak nouns again (der Kollege, den Kollegen; der Kunde; der Name); «wie viele» with a plural, «wie viel» without; «geschlossen» = chiuso, a state. Seen: «für Fragen zu Ihrer Waschmaschine».
- Words: die Waschmaschine, -n; der Kunde, -n; der Kollege, -n; das Büro, -s; der Anruf, -e; der Flur, -e; die Person, -en; drücken, hat gedrückt; schließen, hat geschlossen; folgend, gleich. F: «die Firma» = ditta, not firma (die Unterschrift).
- Notes: «Herzlich willkommen!»; «gleich» = subito and uguale; «Vielen Dank» in the accusative; «der nächste freie Kollege», two adjectives, one ending.
- Sounds: none.
- Culture: none.
- Refs: 38 («danken»), 47 (weak nouns), 53 (adjective endings), 22 («für»).

### 62 · B1 · 16 lines · ~151 words · Berge oder Meer? (Montagna o mare?)
- Scene (a steamer on Lake Lucerne, in Switzerland): a couple with a map. «Ich fahre gern ans Meer, das weißt du.» «Und ich fahre lieber in die Berge.» «Am liebsten sitze ich am Wasser und mache nichts.» «Siehst du: Hier gibt es beides! Welcher Berg ist am höchsten?» «Der da. Aber am schönsten ist der See.» «Stell dir vor, wir wohnen hier!» «Ich kann es mir gut vorstellen. Hast du die Preise gesehen?» «Zwei Kaffee, vierzehn Franken.» «Dann trinken wir am besten Wasser.»
- Voices: f opens, m ends.
- Last line: «In der Schweiz gibt es Berge und Seen. Und die höchsten Preise!»
- Grammar: explained: gern, lieber, am liebsten = mi piace, preferisco, più di tutto («Ich fahre lieber in die Berge» = preferisco andare in montagna: a verb with an adverb, not a verb "to prefer"); «am» + «-sten» when no noun follows («am höchsten», «am schönsten»); the reflexive in the dative: «sich etwas vorstellen» (Ich stelle mir vor, Stell dir vor!); countries with an article (die Schweiz, die Türkei, die USA).
- Words: das Meer, -e; die Schweiz (always with the article); der Preis, -e; der Franken, -; das Schiff, -e; sich vorstellen, hat sich vorgestellt; lieber, am liebsten, beides. F: «der Preis» = prezzo and premio.
- Notes: «ans» = an das; «in der Schweiz», «in die Schweiz»; «sich vorstellen» with «mich» (presentarsi) and with «mir» (immaginarsi); «Zwei Kaffee».
- Sounds: «Schweiz» from sch and ei to z.
- Culture: Switzerland has four national languages: German, French, Italian and Romansh; in writing it uses ss where Germany has ß; among themselves people speak dialect.
- Aside: a landscape of superlatives, and tomorrow they are all in order.
- Refs: 8 («gern»), 57, 60 (superlative), 41 (two-case prepositions), 15 («es gibt»).

### 63 · B1 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (a pumpkin show at a harvest fair): two gardeners. «Mein Kürbis ist schwerer als Ihrer.» «Aber nicht so rund wie meiner.» «Meiner hat jeden Tag Musik gehört.» «Und wo ist der größte? Der von Herrn Schulz?» «Der war heute Morgen noch hier.» «Als ich gekommen bin, hat ein Esel neben dem Tisch gestanden.» «Ein Esel? Und wo ist er jetzt?» «Er liegt im Gras. Er kann nicht mehr laufen.»
- Voices: f opens, m ends.
- Last line: «Das ist der glücklichste Esel des Dorfes: Er hat den größten Kürbis gefressen!»
- Sections: 1 the comparative and the superlative: regular, with the Umlaut, irregular gut, viel, gern, hoch, nah (table); 2 «als», «so ... wie», «immer» + comparative, «am ... -sten»; 3 «als», «wenn», «wann» = quando (table: once in the past; every time, and the future; only in a question); 4 the strong participles by family: fahren gefahren, nehmen genommen, bleiben geblieben, trinken getrunken, verlieren verloren (table); 5 a clause first: where the two verbs meet; 6 the present participle; 7 the reflexive pronouns in the accusative and in the dative (first look).
- Refs: 57–62, 43, 54.

## Week 10

### 64 · B1 · 13 lines · ~152 words · Zwei Brüder, zwei Fabriken (Due fratelli, due fabbriche)
- Scene (text, a radio feature): in the 1920s two brothers, Adolf and Rudolf Dassler, made sports shoes in their mother's washroom in Herzogenaurach, a small town in Bavaria. Their factory grew. After the war they quarrelled, nobody knows exactly why, and in 1948 they parted. Rudolf went to the other side of the river: his firm was soon called Puma. Adolf made a name of his nickname and his surname: Adidas. The town was divided for decades: the workers of the one firm did not go to the baker of the other.
- Voices: f, one voice.
- Last line: «Dort schaute man den Leuten zuerst auf die Schuhe und dann ins Gesicht.»
- Grammar: explained: the simple past (Präteritum), the tense of stories, newspapers and books: the regular verbs with «-te» (machte, arbeitete, schaute), first strong ones (kam, ging, wurde): «ich» and «er» are alike; speech prefers the Perfekt, so no difference of meaning as between passato prossimo and imperfetto; «seit» + dative and «seitdem»; «wurde» = diventò. Recycle: genitive («die Fabrik der Brüder»).
- Words: die Fabrik, -en; der Fluss, ¨-e; das Gesicht, -er; die Seite, -n; der Spitzname, -n; der Krieg, -e; sich streiten, stritt sich, hat sich gestritten; wachsen, wächst, wuchs, ist gewachsen; nennen, nannte, hat genannt; schauen, schaute, hat geschaut. F: «der Spitzname» = soprannome; «die Fabrik» = fabbrica.
- Notes: from this lesson every strong verb is given with three forms; «jemandem auf die Schuhe schauen»; «niemand weiß genau, warum»; «einander».
- Sounds: «-te» said lightly (machte, arbeitete).
- Culture: the text itself (the two firms' dates: 1948 and 1949).
- Refs: 45, 46 («war», «hatte»), 43 (the past), 48 (genitive), 44 (indirect question).

### 65 · B1 · 16 lines · ~152 words · Was wolltest du werden? (Cosa volevi diventare?)
- Scene (an office kitchen): two colleagues at the coffee machine. «Was wolltest du als Kind werden?» «Astronaut. Aber ich hatte Angst vor dem Fliegen.» «Deshalb bist du heute in der Buchhaltung?» «Ich konnte gut rechnen. Und du?» «Ich wollte Tierärztin werden, aber ich durfte keinen Hund haben.» «Hast du versucht, deine Eltern zu fragen?» «Ich musste jeden Tag fragen! Mein Bruder wollte König werden.» «Und was macht er?» «Er hat den Wunsch, früh in Rente zu gehen. Und was wolltest du wirklich?»
- Voices: f opens, m ends.
- Last line: «Ich wollte nie arbeiten. Das hat leider nicht geklappt!»
- Grammar: explained: the modals in the simple past, without the Umlaut (konnte, musste, durfte, wollte, sollte, mochte): these are used in speech too; «deshalb» = perciò, in first place with the verb after it; «zu» + infinitive after a noun (den Wunsch, Angst, die Idee) and after «versuchen»; «als Kind» = da bambino; «Angst vor» + dative. Recycle: «weil».
- Words: der Wunsch, ¨-e; der Beruf, -e; die Rente, -n; die Buchhaltung, -en; der Tierarzt, ¨-e; versuchen, versuchte, hat versucht; rechnen, rechnete, hat gerechnet; klappen, klappte, hat geklappt; deshalb. F: «die Rente» = pensione, not rendita; «die Pension» is a small hotel.
- Notes: «Das klappt» = funziona, riesce; «werden wollen»; «in Rente gehen»; «Wunsch» and «sich wünschen».
- Sounds: «Beruf» with the stress on -ruf.
- Culture: none.
- Refs: 35 (modals), 64 (simple past), 54 («weil»), 19 («zu»).

### 66 · B1 · 17 lines · ~153 words · Besetzt! (Occupato!)
- Scene (two telephones): «Endlich! Ich versuche seit einer Stunde, dich anzurufen!» «Und ich dich! Bei dir war immer besetzt.» «Weil ich dich angerufen habe!» «Vor zehn Minuten habe ich aufgelegt, damit du anrufen kannst.» «Ich habe auch aufgelegt, damit du anrufen kannst.» «Wir haben also beide gewartet?» «Ja. Und ich habe mich schon auf das Gespräch gefreut.» «Dann erzähl! Was gibt es Neues?» «Nichts. Und bei dir?» «Auch nichts. Und was wolltest du mir sagen?»
- Voices: f opens, f ends.
- Last line: «Ich wollte dich fragen, warum du nie anrufst!»
- Grammar: explained: «zu» goes inside a separable verb, all in one word (anzurufen, aufzustehen, mitzukommen); «damit» + verb at the end = perché, affinché, when the subject changes («um ... zu» when it stays); «vor» + dative = fa, prima («vor zehn Minuten») against «seit» + dative and the present = da; «sich freuen auf» (what is to come). Seen: «etwas Neues» (69).
- Words: das Gespräch, -e; das Telefon, -e; die Leitung, -en; anrufen, rief an, hat angerufen; auflegen, legte auf, hat aufgelegt; erzählen, erzählte, hat erzählt; sich freuen, freute sich, hat sich gefreut; besetzt, beide. F: «besetzt» = occupato; «die Notiz» (44) is never the news: «die Nachricht».
- Notes: «Was gibt es Neues?»; «beide» = tutti e due; «sich freuen auf» and «sich freuen über» (79); «auflegen» = riagganciare.
- Sounds: the stress stays on the prefix with «-zu-» inside (anzurufen).
- Culture: none.
- Refs: 50 («um ... zu»), 52 («seit», «vor»), 12 («zurückrufen»), 54 («weil»).

### 67 · B1 · 16 lines · ~154 words · Tomaten oder Paradeiser? (Pomodori: Tomaten o Paradeiser?)
- Scene (the Naschmarkt in Vienna): a German woman and an Austrian stallholder. «Guten Tag, ein Kilo Tomaten, bitte.» «Grüß Gott! Sie meinen Paradeiser.» «Und Kartoffeln?» «Erdäpfel, gnädige Frau.» «Ich bin Deutsche. Ist das kein Deutsch?» «O ja. Ich bin Österreicher, und das ist auch Deutsch.» «Haben Sie Aprikosen und Quark?» «Marillen und Topfen! Zwischen Wien und Berlin liegt nur ein Wörterbuch.» «Und wie sagen Sie zu einem Espresso?»
- Voices: f (customer) opens, m (stallholder) ends.
- Last line: «Espresso. Italienisch verstehen wir alle!»
- Grammar: explained: people and countries: der Österreicher, die Österreicherin; der Italiener; the weak ones in «-e» (der Franzose, der Pole, der Grieche); «der Deutsche», «ein Deutscher», «die Deutschen», an adjective used as a noun; no article («Ich bin Österreicher»); «zwischen» + dative; genitive after «ein Kilo»: none («ein Kilo Tomaten»).
- Words: die Tomate, -n; die Kartoffel, -n; die Aprikose, -n; das Kilo, -s; Österreich (neuter, no article); der Österreicher, -; der Italiener, -; der Franzose, -n; der Quark (no plural); meinen, meinte, hat gemeint. F: «meinen» = voler dire, pensare.
- Notes: «Grüß Gott», «Servus» in the south and in Austria; «Sie meinen ...»; «Topfen», «Marillen», «Erdäpfel», «Paradeiser»: on Austrian labels, right and standard there; «Jänner» for Januar.
- Sounds: the last syllable of «Kartoffel»; «Paradeiser» on -dei-.
- Culture: Austrian German is a standard of its own; when Austria joined the European Union in 1995, a protocol listed food names such as Erdäpfel and Marille.
- Refs: 53 (adjective as a noun), 47 (weak nouns), 1 (names of the roll), 41 («zwischen»).

### 68 · B1 · 16 lines · ~154 words · Wer aß die Torte? (Chi mangiò la torta?)
- Scene (a villa, a mock detective story): Inspector Klug (f) questions the butler (m). «Wer brachte die Torte ins Esszimmer?» «Ich brachte sie um vier Uhr.» «Wen sahen Sie im Flur?» «Den Gärtner. Er dachte an seine Rosen.» «Wem gehörte die Torte?» «Der Dame des Hauses.» «Wessen Schuhe standen vor der Tür?» «Meine, Frau Kommissarin.» «Und wer aß das letzte Stück?» «Ich kannte die Torte nur vom Sehen.» «Ich habe das Zimmer sehr genau geprüft.» «Das glaube ich.» «Haben Sie noch eine Frage?»
- Voices: f (inspector) opens, m (butler) ends.
- Last line: «Ja. Warum haben Sie Sahne an der Nase, Frau Kommissarin?»
- Grammar: explained: the strong verbs in the simple past, with a new vowel and no ending for «ich» and «er» (aß, sah, stand, kam, blieb); the mixed ones, new vowel and «-te» (brachte, dachte, kannte, wusste); the question word in four cases: wer, wen, wem, wessen; three forms to learn: essen, aß, gegessen. Seen: «denken an» (79).
- Words: die Nase, -n; der Gärtner, -; die Dame, -n; das Esszimmer, -; die Kommissarin, -nen; denken, dachte, hat gedacht; bringen, brachte, hat gebracht; kennen, kannte, hat gekannt; essen, isst, aß, hat gegessen; prüfen, prüfte, hat geprüft. F: «der Kommissar» is a police inspector.
- Notes: «vom Sehen kennen» = di vista; «das letzte Stück»; the cook, the gardener and the butler of the classic crime story; the Sunday evening «Krimi».
- Sounds: «aß» long, «dass» short.
- Culture: «Tatort», the crime series on Sunday evenings, since 1970: each episode in another town.
- Aside: strong verbs are a list for life: read it aloud now and then, as a song.
- Refs: 64 (simple past), 47 («wessen»), 39 («wem»), 23 («wen»).

### 69 · B1 · 17 lines · ~154 words · Etwas Neues (Qualcosa di nuovo)
- Scene (a hairdresser's): «Ich möchte etwas Neues!» «Sehr gern. Etwas Modernes?» «Ja, aber nichts Verrücktes.» «Etwas Kurzes?» «Nicht zu kurz. Ich lasse mir seit zehn Jahren die Haare gleich schneiden.» «Zu wem sind Sie denn gegangen?» «Zu Ihrem Vater.» «Dann machen wir heute etwas ganz Besonderes!» An hour goes by. «So! Gefällt es Ihnen?» «Moment, meine Brille ... Das ist ja genau wie vorher! Das kostet achtzig Euro?»
- Voices: f (hairdresser) opens, f ends.
- Last line: «Natürlich! Das war das Schwierigste.»
- Grammar: explained: after «etwas», «nichts», «viel», «wenig» the adjective is a noun, with a capital and «-es» («etwas Neues», «nichts Besonderes», but «alles Gute»); «das Schwierigste», «das Beste» = la cosa più ...; «lassen» + infinitive = far fare: «Ich lasse mir die Haare schneiden»; «zu» + a person, «in» + a place («zum Friseur»); «gleich» = uguale.
- Words: der Friseur, -e; die Friseurin, -nen; der Haarschnitt, -e; der Spiegel, -; lassen, lässt, ließ, hat gelassen; schneiden, schnitt, hat geschnitten; modern, verrückt, besonder-, schwierig, vorher. F: «der Friseur» comes from French, and no French hairdresser uses it.
- Notes: «genau wie vorher»; «lassen» = lasciare and far fare; «ein Termin beim Friseur»; «Alles Gute!» for a birthday.
- Sounds: «Friseur» with the French eu, in the figured line ø.
- Culture: none.
- Refs: 66 («Was gibt es Neues?»), 27 («das Beste»), 53 (adjective as a noun), 39 («zu»).

### 70 · B1 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (a photo album on a sofa): a grandson and his grandmother. «Wie hast du Opa kennengelernt?» «Er stand eines Tages vor unserer Tür und brachte Blumen.» «Wie romantisch! Wer öffnete ihm?» «Ich. Er wurde rot und wusste nicht, was er sagen sollte.» «Und was sagte er?» «Nichts. Er gab mir die Blumen und lief weg.» «Und warum kam er wieder?» «Er suchte seinen Hut. Den hatte ich!» «Und für wen waren die Blumen?»
- Voices: m (grandson) opens, f (grandmother) ends.
- Last line: «Für meine Schwester. Aber ich war schneller an der Tür!»
- Sections: 1 the simple past: regular, strong, mixed, modals, sein, haben, werden (table, all persons); 2 the vowels of the strong verbs by family, three forms each (table); 3 when the Perfekt and when the simple past, beside passato prossimo, passato remoto and imperfetto; 4 wer, wen, wem, wessen and welcher in four cases (table); 5 «vor», «seit», «damit», «um ... zu», «deshalb»; 6 countries, inhabitants, languages (table), and the countries with an article; 7 «etwas Neues» and the other neuter nouns.
- Refs: 64–69, 51, 47.

## Week 11

### 71 · B1 · 17 lines · ~155 words · Endstation (Capolinea)
- Scene (a tram in the depot in Basel, half past midnight): a cleaner finds a sleeping passenger. «Aufwachen! Endstation!» «Wo bin ich?» «Im Depot.» «Im Depot? Als ich eingeschlafen bin, war es noch hell!» «Das ist lange her. Es ist halb eins.» «Hat mich denn niemand geweckt?» «Doch, der Fahrer. Zweimal. Sie sind nicht mal aufgewacht.» «Und wie komme ich jetzt nach Hause?» «Mit der ersten Bahn.» «Und wann fährt die?»
- Voices: f (cleaner) opens, f ends.
- Last line: «Um fünf. Hier ist ein Besen: Zu zweit geht es schneller!»
- Grammar: explained: «als» with the Perfekt and the simple past in one sentence («Als ich aufgewacht bin, war der Zug leer»); falling asleep and waking up are changes of state, so «sein» (ist eingeschlafen, ist aufgewacht), against «schlafen» (hat geschlafen); «wecken» (someone else) and «aufwachen» (by oneself); «nicht mal» = nemmeno; the bare infinitive as an order on signs and in a hurry («Aufwachen!», «Bitte nicht rauchen!»); «zu zweit» = in due.
- Words: die Endstation, -en; die Straßenbahn, -en; der Fahrer, -; der Besen, -; der Wecker, -; einschlafen, schläft ein, schlief ein, ist eingeschlafen; aufwachen, wachte auf, ist aufgewacht; wecken, weckte, hat geweckt; leer. F: none.
- Notes: «Das ist lange her»; «halb eins» = mezzanotte e mezza; «Wie komme ich nach Hause?»; «die Bahn».
- Sounds: «Station» on -tsyo‣n; «Depot» as in French.
- Culture: Basel: trams, three countries at the city's edge, dialect among the locals and standard German with visitors.
- Refs: 57, 59 («als»), 43 («sein»), 52 («halb»), 16 («fahren»).

### 72 · B1 · 16 lines · ~155 words · Der Erfinder (L'inventore)
- Scene (a fair for inventions): a visitor and an inventor at his stand. «Was ist das?» «Das ist eine Lampe, die nur am Tag leuchtet.» «Und das?» «Ein Wecker, den niemand hört.» «Wer braucht einen Wecker, den niemand hört?» «Leute, die gern schlafen!» «Und das Fahrrad, das keine Räder hat?» «Das ist für Menschen, die nicht gern fallen.» «Ich finde Ihre Ideen interessant, obwohl ich sie nicht verstehe.» «Obwohl mir nie jemand glaubt, bin ich Optimist.» «Haben Sie auch etwas, das funktioniert?»
- Voices: f (visitor) opens, m (inventor) ends.
- Last line: «Etwas, das funktioniert? Natürlich: die Kasse!»
- Grammar: explained: the relative clause: «der», «die», «das», «die» = che: a comma, the gender and number of the noun, and the case of its own clause («ein Wecker, den niemand hört»), the verb at the end, never left out; «obwohl» = benché, with the indicative.
- Words: der Erfinder, -; die Erfindung, -en; das Rad, ¨-er; der Mensch, -en; leuchten, leuchtete, hat geleuchtet; erfinden, erfand, hat erfunden; funktionieren, funktionierte, hat funktioniert; finden, fand, hat gefunden; obwohl. F: «der Mensch» is weak: essere umano, against «der Mann».
- Notes: «ich finde» + adjective = trovo che sia; «etwas, das» and «alles, was»; «die Kasse funktioniert»; the comma is not optional.
- Sounds: none.
- Culture: two things of every home that come from Germany: the paper coffee filter, by Melitta Bentz in Dresden in 1908, and Hansaplast, the plaster sold since 1922, from Hamburg.
- Refs: 34 («was», verb last), 33 («wer»), 47 (weak nouns), 32 («den»).

### 73 · B1 · 17 lines · ~155 words · Zurück im Dorf (Ritorno al paese)
- Scene (a village street): a man shows his granddaughter where he grew up. «Das ist das Haus, in dem ich geboren bin.» «Und der Baum?» «Das ist der Baum, auf dem ich immer gesessen habe.» «Und wer ist die Frau, die da winkt?» «Das ist die Frau, mit der ich zur Schule gegangen bin.» «Und auf dieser Bank, auf der die Katze liegt, habe ich deine Oma geküsst.» «Und wer ist der Mann, dessen Hund so bellt?» «Welcher Mann? ... Komm, wir gehen!» «Warum denn so schnell, Opa?» «Sieht er uns?» «Ja, er winkt auch! Wer ist das?»
- Voices: m (grandfather) opens, m ends.
- Last line: «Das ist der Mann, dem ich noch fünfzig Mark schulde. Geh schneller!»
- Grammar: explained: the relative in the dative (dem, der, dem, denen) and after a preposition, which stays in front («das Haus, in dem», «die Frau, mit der»: in cui, con cui); «dessen», «deren» = il cui, la cui, with the noun and no article; «wo» for places («das Dorf, wo ich geboren bin»). Recycle: Perfekt in speech.
- Words: das Gasthaus, ¨-er; die Mark (the old money; no plural); das Dorf, ¨-er; der Baum, ¨-e; die Bank, ¨-e; schulden, schuldete, hat geschuldet; winken, winkte, hat gewinkt; bellen, bellte, hat gebellt; zurück. F: «die Bank» is a bench (die Bänke) and a bank (die Banken).
- Notes: «Ich schulde ihm Geld» with the dative; «in dem» in full before a clause, «im» elsewhere; «Komm, wir gehen!»; «winken».
- Sounds: none.
- Culture: the Bundesbank still changes marks into euros, with no time limit: 1 euro for 1.95583 marks.
- Refs: 72 (relative), 39 (dative), 51 («geboren»), 57 (mark).

### 74 · B1 · 16 lines · ~155 words · Auf dem Dachboden (In soffitta)
- Scene (an attic): a sister and a brother clear out their parents' house. «Erinnerst du dich an dieses Zelt?» «Ich erinnere mich gut daran. Wir haben nie darin geschlafen.» «Und was machen wir damit?» «Behalten! Es gehört uns doch.» «Und die Lampe? Dafür gibt es keine Birnen mehr.» «Aber sie ist schön!» «Und diese Kiste? Wem gehört sie?» «Uns allen, glaube ich. Was ist denn darin?» «Das weiß ich nicht. Sie ist zu. Vielleicht etwas Wichtiges.» «Mach sie auf!» «Steht denn nichts darauf?»
- Voices: f opens, m ends.
- Last line: «Doch, hier unten: „Kann weg!“ Und darunter: Juni 1998.»
- Grammar: explained: a thing after a preposition becomes «da-» (damit, davon, dafür) or «dar-» before a vowel (daran, darauf, darin, darunter) = ci, ne, con esso; for a person the pronoun stays (mit ihm); «sich erinnern an» + accusative = ricordarsi di; «gehören» + dative again.
- Words: der Dachboden, ¨-; die Kiste, -n; das Zelt, -e; sich erinnern, erinnerte sich, hat sich erinnert; behalten, behält, behielt, hat behalten; gehören, gehörte, hat gehört; wegwerfen, wirft weg, warf weg, hat weggeworfen. F: «die Kiste» = cassa, scatolone, not cesta.
- Notes: «Kann weg!» = si può buttare; «hängen an» = essere affezionato a; «es steht darauf»; «zu» = chiuso.
- Sounds: the stress of «damit» and «daran»: on the second part, on the first when you point at the thing.
- Culture: bulky waste (Sperrmüll): on the agreed day old furniture stands on the pavement, and neighbours have a look.
- Refs: 73 (relative with a preposition), 45 («sich erinnern» seen), 37 («gehören»), 42 (prepositions).

### 75 · B1 · 16 lines · ~155 words · Man gewöhnt sich an alles (Ci si abitua a tutto)
- Scene (a canteen in Hamburg): a German and his colleague from Palermo. «Bist du schon lange hier?» «Nein, erst seit einem Jahr.» «Hast du dich schon an das Wetter gewöhnt?» «An den Regen ja, an den Wind noch nicht.» «Fehlt dir etwas?» «Das Meer fehlt mir. Zwar gibt es hier die Elbe, aber sie ist so grau.» «Und das Essen?» «Ich kann auf vieles verzichten, aber nicht auf Zitronen!» «Rufst du oft zu Hause an?» «Jeden Tag. Meine Mutter lacht über mich.» «Warum lacht sie?»
- Voices: m opens, f ends.
- Last line: «Sie sagt, ich bin schon eine Deutsche: Ich esse um sechs!»
- Grammar: explained: «schon» = già, and da already long, against «erst» = solo, da appena; verbs with their preposition, to learn together: sich gewöhnen an, verzichten auf, warten auf, lachen über (+ accusative); «fehlen» + dative, built like mancare («Das Meer fehlt mir»); «zwar ... aber» = è vero che ... ma; a said thing without «dass» keeps the normal order («Sie sagt, ich bin ...»).
- Words: das Wetter, -; der Wind, -e; die Kantine, -n; der Regen (no plural); sich gewöhnen, gewöhnte sich, hat sich gewöhnt; verzichten, verzichtete, hat verzichtet; fehlen, fehlte, hat gefehlt; lachen, lachte, hat gelacht; oft, zwar. F: «die Kantine» = mensa, not cantina (der Keller).
- Notes: «Man gewöhnt sich an alles», a saying; «an den Regen» with the accusative; «vieles» = molte cose; «das Abendbrot».
- Sounds: none.
- Culture: the Abendbrot: bread, cheese, cold cuts, early in the evening; the warm meal was at midday.
- Aside: three quarters of the course: like the woman of this lesson, you too have got used to the verb at the end.
- Refs: 19 («schon», «seit»), 52 («erst»), 67 («Deutsche»), 45 («warten auf»), 74 («sich erinnern an»).

### 76 · B2 · 17 lines · ~155 words · Habe ich den Herd ausgemacht? (Ho spento i fornelli?)
- Scene (a car on the way to the sea): «Halt an! Ich weiß nicht, ob ich den Herd ausgemacht habe.» «Schon wieder? Wir sind erst am Ende der Straße.» «Irgendetwas haben wir vergessen, das fühle ich.» «Das fühlst du jedes Jahr.» «Und wenn etwas passiert?» They go back; she runs in and comes out again. «Na? War er an?» «Nein, er war aus.» «Gefällt dir der Urlaub bis jetzt?» «Frag lieber, ob ich ihn genieße!» «Können wir also endlich fahren?»
- Voices: f opens, f ends.
- Last line: «Ja. Aber jetzt weiß ich nicht, ob ich die Tür zugemacht habe!»
- Grammar: explained: «ob» = se, in an indirect question ("oder nicht?" can follow), against «wenn» = se, a condition; «irgend-» = un qualche, non so (irgendetwas, irgendwo, irgendwann, irgendjemand); «an» and «aus», «zu» and «auf» with «sein» and as prefixes (anmachen, ausmachen, zumachen, aufmachen).
- Words: der Herd, -e; der Urlaub, -e; das Gefühl, -e; ausmachen, machte aus, hat ausgemacht; anhalten, hält an, hielt an, hat angehalten; fühlen, fühlte, hat gefühlt; genießen, genoss, hat genossen; irgendetwas. F: «der Herd» = fornelli, cucina; «der Ofen» = forno, stufa.
- Notes: «Urlaub» (from work) and «Ferien» (from school); «Und wenn etwas passiert?» = e se ...?; «Na?»; «Schon wieder?».
- Sounds: «genießen» with ß, «genossen» with ss.
- Culture: school holidays start on different dates in each Land, so that the motorways do not all fill on one day.
- Refs: 44 (indirect question), 38 («wenn»), 29 («aufmachen»), 48 («Schon wieder!»).

### 77 · B2 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (a bookshop): a bookseller and a customer. «Ich suche ein Buch, das mir sehr gefallen hat.» «Wissen Sie, wie es heißt?» «Nein. Aber der Umschlag, den es hatte, war blau.» «Und der Autor?» «Ein Mann, dessen Name mit B beginnt. Oder eine Frau.» «Ich weiß nicht, ob wir es haben. Erinnern Sie sich an die Geschichte?» «Ja, daran erinnere ich mich gut!» «Und von wem erzählt sie?»
- Voices: f (bookseller) opens, m (customer) ends.
- Last line: «Von einem Mann, der alles vergisst. Habe ich das schon gesagt?»
- Sections: 1 the relative pronoun in all cases (table), three questions to find it: gender, number, case; «was», «wer», «wo»; 2 the reflexive pronouns, accusative and dative (table), with the parts of the body («Ich wasche mir die Hände»); 3 «se»: «wenn» or «ob»; «quando»: «als», «wenn», «wann»; 4 «da-» for things, preposition and pronoun for persons (table); 5 the verbs with their preposition met so far (list); 6 «schon», «erst», «noch», «nur»; 7 «obwohl» and «zwar ... aber».
- Refs: 71–76, 34, 45, 62.

## Week 12

### 78 · B2 · 16 lines · ~155 words · Im Wartezimmer (In sala d'attesa)
- Scene (a doctor's surgery, noon): «Der Nächste, bitte! Was fehlt Ihnen?» «Mir tut der Rücken weh. Und der Kopf auch.» «Tut es beim Gehen weh?» «Nein, beim Sitzen.» «Und die Beine?» «Die schlafen immer ein.» «Haben Sie bei der Arbeit viel Stress?» «Nein, ich bin Rentner.» «Hatten Sie das schon öfter?» «Nur bei Ihnen, Frau Doktor.» «Bei mir? Und seit wann haben Sie diese Schmerzen?»
- Voices: f (doctor) opens, m (patient) ends.
- Last line: «Seit dreieinhalb Stunden. Seit ich in Ihrem Wartezimmer sitze!»
- Grammar: explained: «wehtun» + dative, built like far male («Mir tut der Rücken weh»); the many senses of «bei»: da (beim Arzt), presso, con (bei diesem Wetter), mentre (beim Sitzen); halves: «dreieinhalb», «anderthalb», no ending; «Was fehlt Ihnen?» = che cos'ha?; «seit» also joins a clause.
- Words: der Rücken, -; der Kopf, ¨-e; das Bein, -e; der Arm, -e; der Schmerz, -en; das Wartezimmer, -; die Arbeit, -en; wehtun, tat weh, hat wehgetan; einschlafen, schlief ein, ist eingeschlafen; öfter. F: «arm» small = povero, «der Arm» = braccio; «der Kopf» is also the one that thinks, not a copy.
- Notes: «Der Nächste, bitte!»; «Frau Doktor»; «Gute Besserung!» = buona guarigione; «Die Beine schlafen ein».
- Sounds: «dreieinhalb»: three vowels, three fresh starts.
- Culture: none.
- Refs: 39 («bei»), 59 («beim»), 52 («halb»), 75 («fehlen»), 31 (doctor).

### 79 · B2 · 16 lines · ~155 words · Der Nachbar grillt (Il vicino fa la griglia)
- Scene (a balcony on a Saturday): a couple and a smell of sausages. «Riechst du das? Sobald die Sonne scheint, grillt er.» «Seitdem er den neuen Grill hat, grillt er jeden Tag.» «Ich rege mich nicht darüber auf.» «Nein, du redest nur seit einer Stunde darüber.» «Ich denke nur an die Wäsche! Ich habe die Fenster zugemacht, damit sie nicht nach Rauch riecht.» «Warte, bis er fertig ist.» «Jetzt steht er an der Tür. Ich mache auf.» She goes, and comes back. «Und? Was wollte er?» «Er fragt, ob wir Hunger haben. Er hat zu viel gekauft.»
- Voices: f opens, m ends.
- Last line: «Endlich! Ich denke seit zwei Stunden an seine Würstchen!»
- Grammar: explained: the conjunctions of time: «sobald» = appena, «bis» = finché, «seitdem» = da quando; «damit» again and «dass»; verbs with a preposition and «da-»: sich aufregen über, sich freuen über (what is there), denken an, riechen nach; the plural in «-s» (die Balkons, die Grills).
- Words: der Grill, -s; der Balkon, -s; das Würstchen, -; der Rauch (no plural); die Wäsche (no plural); grillen, grillte, hat gegrillt; riechen, roch, hat gerochen; sich aufregen, regte sich auf, hat sich aufgeregt; denken, dachte, hat gedacht; sobald. F: «der Rauch» = fumo, «rauchen» = fumare.
- Notes: «sich freuen über» and «auf» (66); «zu viel»; «fertig» = pronto, finito; «Mach auf!».
- Sounds: «Balkon» in two ways, with a nasal end or with ng.
- Culture: none.
- Refs: 66 («damit», «sich freuen auf»), 74 («da-»), 76 («ob»), 75 (verbs with a preposition).

### 80 · B2 · 13 lines · ~155 words · Sehr geehrte Damen und Herren (Gentili signore e signori)
- Scene (text, a formal letter to a holiday farm): the writer, a guest from the city, thanks them for the quiet week, and complains about the cock: «da der Hahn jeden Morgen um vier Uhr kräht», she could not sleep; she has asked the farmer whether he could shut it in, he answered that the cock was there first; she is interested in a solution; she does not want her money back, she only asks them to think about the cock. A polite closing, a signature and a PS.
- Voices: f, one voice.
- Last line: «PS: Die Eier waren jedoch ausgezeichnet.»
- Grammar: explained: the formal letter: the date («Köln, den 12. Mai»), «Sehr geehrte Damen und Herren,» with a comma and then a small letter, «Mit freundlichen Grüßen», «Ihnen», «Ihr» with capitals; «da» = poiché, first in the sentence, more formal than «weil»; «jedoch», «trotzdem», «außerdem» as elements that hold the first place or stand in the middle; verbs with a preposition: sich beschweren über, sich interessieren für, bitten um.
- Words: der Hahn, ¨-e; das Ei, -er; der Bauernhof, ¨-e; der Gruß, ¨-e; die Lösung, -en; der Brief, -e; sich beschweren, beschwerte sich, hat sich beschwert; sich interessieren, interessierte sich, hat sich interessiert; bitten, bat, hat gebeten; krähen, krähte, hat gekräht; ausgezeichnet, jedoch. F: «bitten» = chiedere un favore, «fragen» = domandare.
- Notes: «Sehr geehrter Herr ..., Sehr geehrte Frau ...»; «Liebe ...» for people one knows; «Mit freundlichen Grüßen» in every office mail; «ausgezeichnet».
- Sounds: none.
- Culture: holidays on the farm (Ferien auf dem Bauernhof); the same formulas serve for a letter and for an office e-mail.
- Refs: 76 («ob»), 54 («weil»), 46 («trotzdem»), 25 («Ihr»), 22 (date).

### 81 · B2 · 16 lines · ~155 words · Sprich mit den Pflanzen! (Parla con le piante!)
- Scene (a flat full of plants, then a phone call two weeks later): «Kümmerst du dich um meine Pflanzen, wenn ich weg bin?» «Natürlich. Worauf muss ich achten?» «Auf das Wasser. Und du musst mit ihnen sprechen.» «Worüber denn?» «Über das Wetter. Die Rosen interessieren sich auch für Musik.» «Und der Kaktus?» «Der hat sich noch nie über etwas gefreut.» She rings from the holiday: «Und? Wie geht es ihnen?» «Gut. Die Rosen haben sich an mich gewöhnt.» «Und worüber habt ihr gesprochen?» «Über dich.» «Und sonst ist alles in Ordnung?»
- Voices: f opens, m ends.
- Last line: «Ja. Nur der Kaktus spricht nicht mehr mit mir!»
- Grammar: explained: asking with a preposition: «wo-» or «wor-» for a thing (worauf, worüber, womit, wofür), preposition + wen / wem for a person (über wen, mit wem); more verbs with a preposition: sich kümmern um, achten auf, sich interessieren für, sprechen über / mit; «selbst» = da solo, «selbstständig».
- Words: die Rose, -n; der Kaktus, die Kakteen; die Musik (no plural); sich kümmern, kümmerte sich, hat sich gekümmert; achten, achtete, hat geachtet; sprechen, spricht, sprach, hat gesprochen; sonst. F: «achten auf» = fare attenzione a, not aspettare.
- Notes: «Alles in Ordnung?» (30); «weg sein»; «noch nie» = non ... mai finora; «Und?».
- Sounds: «worüber», «worauf» on the second part.
- Culture: none.
- Aside: «worauf» looks heavy, but it is only "su che cosa" written in one word.
- Refs: 74 («da-»), 75, 79, 80 (verbs with a preposition), 24 («Pflanze»).

### 82 · B2 · 13 lines · ~155 words · Die Loreley (La Loreley)
- Scene (text, a boat trip on the Rhine): a rock, 132 metres high, in the narrowest and most dangerous part of the river, near Sankt Goarshausen. People said that a woman sat up there, combed her golden hair and sang; the boatmen looked up, forgot the rocks and sank. The poet Clemens Brentano invented her, Heinrich Heine made her famous: his poem became a song that everybody knew. Today signals warn the ships, and trains run on both banks.
- Voices: f, one voice.
- Last line: «Vielleicht singt sie noch immer. Aber die Güterzüge sind lauter.»
- Grammar: explained: the simple past throughout a text, with the strong verbs of 68 and 70 (saß, sang, sah, vergaß, sank); «träumen von», «erzählen von»; «werden» + adjective (es wurde dunkel); «man» and «die Leute» in legends; the genitive with a proper name («Heines Gedicht»). Recycle: relative clauses, superlative.
- Words: der Fels, -en; das Schiff, -e; der Fischer, -; das Gedicht, -e; der Dichter, -; das Lied, -er; das Ufer, -; singen, sang, hat gesungen; sinken, sank, ist gesunken; träumen, träumte, hat geträumt; golden, eng, gefährlich. F: «eng» = stretto; «der Fels» = roccia, not feltro.
- Notes: «noch immer» = ancora, more than «noch»; «es wurde still»; the opening of Heine's poem, «Ich weiß nicht, was soll es bedeuten», known by heart by generations; «der Güterzug».
- Sounds: «Loreley», with the stress the figure tool gives.
- Culture: a legend, told as one: the figure is Brentano's, 1801; Heine's poem is of 1824.
- Refs: 64, 68, 70 (simple past), 72, 73 (relative), 60 (superlative).

### 83 · B2 · 16 lines · ~155 words · Schwarzwälder Kirschtorte (Torta Foresta Nera)
- Scene (a video call): a grandmother dictates, her grandson bakes. «Bevor du anfängst, lies das ganze Rezept!» «Das habe ich schon gemacht, Oma.» «Nachdem du die Sahne geschlagen hast, stellst du sie kalt.» «Und das Kirschwasser?» «Das kommt auf den Boden. Probier es, bevor du es nimmst!» «Schmeckt gut!» «Falls es zu stark ist, nimm weniger.» «Ich probiere es noch einmal.» «Nachdem ich meine erste Torte gebacken hatte, hat Opa mich geheiratet.» «Prost, Opa!» «Junge? Wo sind die Kirschen?»
- Voices: f (grandmother) opens, m (grandson) ends.
- Last line: «Welche Kirschen? Das Kirschwasser habe ich schon fünfmal probiert!»
- Grammar: explained: «bevor» = prima che, prima di, with a verb («vor» with a noun); «nachdem» = dopo che, dopo aver, one tense further back («nachdem» + Perfekt with the present); the pluperfect: «hatte», «war» + participle («Nachdem ich gebacken hatte» = dopo aver cotto); «falls» = nel caso che; imperative of the strong verbs (Lies!, Nimm!).
- Words: das Rezept, -e; die Kirsche, -n; das Kirschwasser, ¨-; der Boden, ¨-; die Schokolade, -n; backen, backte, hat gebacken; schlagen, schlägt, schlug, hat geschlagen; probieren, probierte, hat probiert; heiraten, heiratete, hat geheiratet; falls. F: «das Rezept» = ricetta, of the cook and of the doctor; «das Kirschwasser» is a spirit, not water.
- Notes: «der Boden» of a cake; «kalt stellen» = mettere in frigo; «Prost!»; «heiraten» takes an accusative: sposare, sposarsi.
- Sounds: «Schwarzwälder»: take it in three pieces.
- Culture: the Black Forest cake, with cherries, cream, chocolate and Kirschwasser; who invented it, and where, is disputed.
- Refs: 59 (a clause first), 45, 46 («hatte», «war»), 33 (adjectives from places), 18 (vowel change).

### 84 · B2 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (the Swiss customs at Chiasso, thirty-five degrees): an officer and a driver on her way from Zurich to Sicily. «Haben Sie etwas zu verzollen?» «Nur Schokolade.» «Wie viel denn?» «Zwanzig Tafeln. Sie sind für meine Familie, die sich seit Wochen darauf freut.» «Seit wann stehen Sie hier?» «Seit zwei Stunden, in der Sonne.» «Bevor Sie weiterfahren, muss ich in den Kofferraum sehen.» «Bitte! Nachdem ich so lange gewartet habe ...» «Oh. Was ist denn das?»
- Voices: m (officer) opens, f (driver) ends.
- Last line: «Ich habe nichts mehr zu verzollen. Sie ist geschmolzen!»
- Sections: 1 the prepositions and their cases, complete, with the time prepositions vor, nach, seit, in, um, an (table); 2 the verbs with a preposition (table: verb, preposition, case, example); 3 «da-», «wo-», and the pronoun for a person; 4 the conjunctions that send the verb to the end: time, cause, purpose, condition, contrast (table); those that do not: und, aber, oder, denn, sondern; the adverbs that take the first place: deshalb, trotzdem, dann, jedoch; 5 the pluperfect (table); 6 «bei»; 7 the formal letter: the fixed phrases.
- Refs: 78–83, 66, 74, 75.

## Week 13

### 85 · B2 · 16 lines · ~155 words · Was wird aus der Flasche? (Che fine fa la bottiglia?)
- Scene (in front of the bottle machine of a supermarket): a small boy and his mother. «Mama, was macht die Maschine mit der Flasche?» «Die Flasche wird gezählt, und wir bekommen Geld.» «Und dann?» «Dann wird sie gewaschen.» «Und dann?» «Dann wird sie wieder gefüllt.» «Und die Dosen?» «Die werden gepresst. Daraus werden neue Dosen gemacht.» «Wird alles zweimal gebraucht?» «Fast alles.» «Und mein Zimmer? Wird das heute auch aufgeräumt?»
- Voices: m (child) opens, f (mother) ends.
- Last line: «Natürlich wird es aufgeräumt. Von dir!»
- Grammar: explained: the passive in the present: «werden» + participle at the end («Die Flasche wird gewaschen» = viene lavata, si lava): exactly the Italian venire + participle; the thing done is the subject, in the nominative; the three jobs of «werden» (diventare, future, passive). Seen: «von dir» (86); «Was wird aus ...?» = che fine fa.
- Words: die Flasche, -n; die Dose, -n; das Pfand, ¨-er; die Maschine, -n; waschen, wäscht, wusch, hat gewaschen; füllen, füllte, hat gefüllt; zählen, zählte, hat gezählt; aufräumen, räumte auf, hat aufgeräumt; pressen, presste, hat gepresst; fast. F: «die Dose» = lattina, barattolo, not dose.
- Notes: «Das macht man so» and «Das wird so gemacht»; «daraus»; «fast» = quasi; «zählen» and «zahlen».
- Sounds: «zählen» and «zahlen»: the dots change the verb.
- Culture: the deposit (Pfand): 25 cents on most throwaway bottles and cans, less on the ones that are refilled; the machine prints a slip for the till.
- Refs: 55 («werden»), 17 («man»), 36, 43 (participles), 74 («da-»).

### 86 · B2 · 16 lines · ~155 words · Eine kleine Rolle (Una piccola parte)
- Scene (a theatre rehearsal): the director and an actor. «Im ersten Akt werden Sie vom Gärtner ermordet.» «Gleich im ersten Akt?» «Nach drei Minuten. Dann werden Sie von der Köchin gefunden.» «Und was sage ich?» «Nichts. Es wird viel geweint, aber nicht von Ihnen.» «Werde ich im zweiten Akt noch gebraucht?» «Ja, Sie liegen auf dem Teppich. Sie helfen uns, indem Sie nicht atmen.» «Zwei Stunden?» «Zum Glück werden Sie durch einen Tisch verdeckt.» «Und werde ich am Ende gerettet?» «Nein, begraben.»
- Voices: f (director) opens, m (actor) ends.
- Last line: «Eine schöne Rolle! Und werde ich dafür auch bezahlt?»
- Grammar: explained: who does it: «von» + dative for people («vom Gärtner»), «durch» + accusative for a means or a cause; the passive with no subject: «Es wird viel geweint» = si piange molto, and with another word first the «es» goes («Hier wird nicht geraucht»); «indem» = with a gerund in Italian. Recycle: the future with «werden».
- Words: die Rolle, -n; der Akt, -e; das Theater, -; der Teppich, -e; die Köchin, -nen; finden, fand, hat gefunden; weinen, weinte, hat geweint; atmen, atmete, hat geatmet; retten, rettete, hat gerettet; bezahlen, bezahlte, hat bezahlt; kaum. F: «der Akt» = atto (theatre), «die Akte» = pratica, fascicolo.
- Notes: «gleich im ersten Akt» = già; «gebraucht werden»; «Hier wird nicht geraucht!» as an order; «kaum» = a malapena.
- Sounds: «Theater», three syllables, on the second.
- Culture: none.
- Refs: 85 (passive), 78 («bei» and the infinitive), 39 («von»), 33 («durch»).

### 87 · B2 · 13 lines · ~155 words · Eine ewige Baustelle (Un cantiere eterno)
- Scene (text, on Cologne Cathedral): the first stone was laid in 1248; the choir was finished in 1322; in the sixteenth century the work was stopped, there was no more money; for centuries a wooden crane stood on the unfinished south tower, and people got used to it as part of the view; in 1842 the building was taken up again, after the old plans, and in 1880 it was finished: 632 years. At that moment it was the tallest building in the world. The bones of the Three Kings are said to lie there. Something is always being repaired.
- Voices: f, one voice.
- Last line: «In Köln sagt man: Wenn der Dom fertig ist, geht die Welt unter.»
- Grammar: explained: the passive in the past: «wurde» + participle («Der Grundstein wurde 1248 gelegt» = fu posta), and in the Perfekt «ist ... worden», with «worden» and not «geworden»; «sollen» for what people say («Hier sollen die Heiligen Drei Könige liegen» = si dice che); long numbers and years read aloud.
- Words: der Dom, -e; der Turm, ¨-e; die Baustelle, -n; der Kran, ¨-e; das Jahrhundert, -e; das Gebäude, -; bauen, baute, hat gebaut; beenden, beendete, hat beendet; reparieren, reparierte, hat repariert; untergehen, ging unter, ist untergegangen; ewig. F: «der Dom» = duomo; «die Kuppel» = cupola.
- Notes: «im 16. Jahrhundert» = nel Cinquecento; «fertig werden»; «weder ... noch» again; «Heilige Drei Könige», 6 January.
- Sounds: none.
- Culture: the text itself.
- Refs: 85, 86 (passive), 64 (simple past), 51 (years), 31 («sollen»).

### 88 · B2 · 16 lines · ~155 words · Der Einbruch (Il furto)
- Scene (a phone call to the police): «Polizei, guten Abend.» «Guten Abend! Bei mir ist eingebrochen worden!» «Bleiben Sie ruhig. Was ist gestohlen worden?» «Nichts.» «Sind Schränke geöffnet worden?» «Ja, alle. Die Hemden sind gebügelt worden.» «Wie bitte?» «Das Bad ist geputzt worden, und der Müll ist weg.» «Können Sie mir sagen, wer einen Schlüssel hat?» «Es gibt nur meinen. Und den meiner Mutter, aber die ist auf Mallorca.» «Und was sollen wir jetzt tun?»
- Voices: f (police) opens, m ends.
- Last line: «Wenn Sie ihn finden: Er soll nächste Woche wiederkommen!»
- Grammar: explained: the passive in the Perfekt in full («Das Bad ist geputzt worden» = è stato pulito), beside the state «Das Bad ist geputzt» = è pulito; the polite indirect question («Können Sie mir sagen, wer ...?»); «es» holding the first place («Es ist nichts gestohlen worden»); «sollen» for an order through someone else («Er soll wiederkommen»); «tun» and «machen».
- Words: der Einbruch, ¨-e; die Polizei (no plural in use); das Hemd, -en; das Bad, ¨-er; einbrechen, bricht ein, brach ein, ist eingebrochen; stehlen, stiehlt, stahl, hat gestohlen; bügeln, bügelte, hat gebügelt; öffnen, öffnete, hat geöffnet; wiederkommen, kam wieder, ist wiedergekommen. F: «das Bad» is the bathroom and the bath.
- Notes: «Wie bitte?»; «ruhig» = calmo, tranquillo; «Polizei» takes a singular verb; the emergency numbers 110 (police) and 112 (fire, ambulance).
- Sounds: «worden» short, «wurden» short with u.
- Culture: none.
- Aside: the passive has many forms and one idea: the thing comes first, the person can stay out.
- Refs: 87 («worden»), 85, 86 (passive), 44 (indirect question), 31 («sollen»).

### 89 · B2 · 16 lines · ~155 words · Der Leuchtturmwärter (Il guardiano del faro)
- Scene (a radio studio on the North Sea coast): «Vierzig Jahre auf einem Leuchtturm! Woran denken Sie heute zuerst?» «An die Stille.» «Und worauf sind Sie stolz?» «Darauf, dass das Licht nie ausgegangen ist.» «Seit wann wird der Turm nicht mehr gebraucht?» «Das Licht wird jetzt von einem Computer gesteuert.» «Wovor hatten Sie Angst?» «Vor dem Einschlafen!» «Und wovon werden Sie als Rentner leben?» «Von meiner Rente und von Fisch.» «Was werden Sie als Erstes machen?»
- Voices: f (presenter) opens, m (keeper) ends.
- Last line: «Ich werde nachts das Licht ausmachen. Zum ersten Mal!»
- Grammar: explained: adjectives with a preposition: stolz auf, zufrieden mit, reich an; «darauf, dass ...» = del fatto che: «da-» announces a clause; «wo(r)-» questions again, all together; the future with «werden» for a plan; «worden», «geworden» compared once more.
- Words: der Leuchtturm, ¨-e; der Wärter, -; die Stille (no plural); der Rentner, -; die Küste, -n; der Computer, -; steuern, steuerte, hat gesteuert; leben, lebte, hat gelebt; ausgehen, ging aus, ist ausgegangen; stolz, zufrieden. F: «der Rentner» = pensionato.
- Notes: «ausgehen» = spegnersi and uscire; «als Erstes»; «Angst vor»; «die Nordsee», «die Ostsee».
- Sounds: «Leuchtturm»: two t's, one sound.
- Culture: none.
- Refs: 81 («worauf»), 65 («Angst vor»), 55 (future), 85 (passive).

### 90 · B2 · 16 lines · ~155 words · Der Antrag (La domanda)
- Scene (an office of the town hall): a citizen and an official. «Guten Tag! Ich möchte im Hof einen Baum pflanzen. Was muss ich tun?» «Der Antrag muss zuerst ausgefüllt werden.» «Und wo kann er abgegeben werden?» «Er darf nur montags abgegeben werden.» «Heute ist Montag!» «Ja, aber er muss vorher kopiert werden, dreimal.» «Und wann wird er geprüft werden?» «Das kann nicht gesagt werden.» «Worum geht es denn in dem Formular?» «Es geht darum, ein anderes Formular zu bekommen.» «Und wer ist dafür zuständig?»
- Voices: f (citizen) opens, m (official) ends.
- Last line: «Das Büro, das dafür zuständig ist, muss erst noch gegründet werden.»
- Grammar: explained: the passive with a modal: participle + «werden» at the very end («Der Antrag muss ausgefüllt werden» = va compilato, dev'essere compilato); the future passive, rare; «es geht um» = si tratta di, «worum geht es?»; «erst» and «erst noch» against «nur». Recycle: relative clause, «dafür».
- Words: der Antrag, ¨-e; das Formular, -e; das Rathaus, ¨-er; der Hof, ¨-e; ausfüllen, füllte aus, hat ausgefüllt; abgeben, gibt ab, gab ab, hat abgegeben; prüfen, prüfte, hat geprüft; gründen, gründete, hat gegründet; kopieren, kopierte, hat kopiert; zuständig. F: «das Formular» = modulo; «der Antrag» is a request to an office, and a proposal of marriage.
- Notes: «zuständig für» = competente per; «der Hof» = cortile; «vorher»; «Beamtendeutsch», the language of offices, and why it loves the passive.
- Sounds: none.
- Culture: in many towns a tree in one's own yard may not be cut without a permit; planting one is easier.
- Refs: 85–88 (passive), 30 («müssen»), 73 (relative), 81 («worüber»), 52 («erst»).

### 91 · B2 · revision · 16 lines · Wiederholung (Ripasso)
- Scene (the morning of an opening ceremony): the mayor's assistant and an engineer on a new bridge. «Ist die Brücke schon gestrichen worden?» «Ja, gestern Abend.» «Und wurden die Gäste eingeladen?» «Zweihundert. Die Musik wird um zehn geliefert.» «Geliefert?» «Es ist ein Klavier.» «Das rote Band muss noch aufgehängt werden.» «Wird gemacht!» «Darf man schon über die Brücke gehen?» «Ja, aber nur bis zur Mitte.» «Warum nur bis zur Mitte?»
- Voices: f (assistant) opens, m (engineer) ends.
- Last line: «Weil die andere Hälfte erst nächstes Jahr gebaut wird!»
- Sections: 1 the passive in every tense and with a modal (table, with the Italian venire, essere, andare); 2 the action and the state: «wird geöffnet», «ist geöffnet» (table); 3 the four ways to say the Italian "si": «man», the passive, «es wird ...», «sich lassen» («Das lässt sich machen», as a completion); 4 «von» and «durch»; 5 «werden» and its three jobs, «worden» and «geworden»; 6 «erst», «nur», «schon», «noch»; 7 «wo(r)-» and «da(r)-» with a clause.
- Refs: 85–90, 55, 74.

## Week 14

### 92 · B2 · 17 lines · ~155 words · Ich hätte gern ein Schnitzel (Vorrei una cotoletta)
- Scene (a restaurant in Vienna): a waiter and a guest with wishes. «Guten Abend! Was darf es sein?» «Ich hätte gern ein Wiener Schnitzel. Könnte ich es ohne Panade haben?» «Ohne Panade? Gewiss.» «Und wäre es möglich, statt der Kartoffeln Gurken zu bekommen?» «Natürlich.» «Dürfte ich Sie noch um etwas bitten? Ich hätte lieber kein Fleisch.» «Kein Fleisch.» «Könnten Sie mir dafür Tomaten bringen?» «Selbstverständlich. Und vielleicht ein paar Blätter?» «Das wäre wunderbar!»
- Voices: m (waiter) opens, m ends.
- Last line: «Ich verstehe. Die Dame hätte gern einen Salat.»
- Grammar: explained: the Konjunktiv II, the condizionale of German, first in polite requests: «ich hätte», «ich wäre», «ich könnte», «ich dürfte», «ich müsste», made from the simple past, with the Umlaut; «möchte» is one of them; «ich hätte gern» = vorrei; «statt» + genitive = invece di.
- Words: das Schnitzel, -; das Fleisch (no plural); der Salat, -e; das Blatt, ¨-er; die Panade, -n; der Wunsch, ¨-e; bitten, bat, hat gebeten; möglich, selbstverständlich, statt. F: «der Salat» is insalata, the dish and the plant.
- Notes: «Was darf es sein?»; «Dürfte ich ...?»; «gern» and «lieber» (62); «Zahlen, bitte!»; «Die Dame» said to the guest in Vienna.
- Sounds: «hatte» and «hätte», «konnte» and «könnte»: two dots between a fact and a wish.
- Culture: a Wiener Schnitzel is made of veal; if it is pork, the menu must say so («vom Schwein»).
- Refs: 1, 4 («möchte»), 8 («gern»), 65 (modals), 46 («hatte»), 80 («bitten»).

### 93 · B2 · 16 lines · ~155 words · Wenn ich im Lotto gewinnen würde (Se vincessi al lotto)
- Scene (a sofa, Saturday evening, the draw on television): a couple. «Was würdest du machen, wenn du im Lotto gewinnen würdest?» «Ich würde sofort aufhören zu arbeiten. Und du?» «Ich würde ein Haus am Meer kaufen.» «Am Meer? Ich hätte lieber eins in den Bergen.» «Wenn wir in den Bergen wohnen würden, wäre ich immer krank.» «Und wenn wir zwei Häuser hätten?» «Dann müssten wir zwei Häuser putzen!» «Wir könnten jemanden bezahlen.» «Mit meinem Geld?» «Still! Die Zahlen!» «Hast du überhaupt einen Schein gekauft?»
- Voices: f opens, m ends.
- Last line: «Natürlich nicht! Wenn ich Geld hätte, würde ich einen kaufen.»
- Grammar: explained: «würde» + infinitive for all other verbs («Ich würde kaufen» = comprerei); the unreal condition: the same form in both halves («Wenn ich Geld hätte, würde ich ...»), where Italian has congiuntivo and condizionale; hätte, wäre and the modals keep their own form; «überhaupt» in a question = ma poi.
- Words: das Lotto, -s; die Zahl, -en; der Schein, -e; das Haus, ¨-er; der Traum, ¨-e; gewinnen, gewann, hat gewonnen; aufhören, hörte auf, hat aufgehört; überhaupt. F: «der Schein» = biglietto, banconota, bagliore.
- Notes: «wenn» here is se, never quando; «eins in den Bergen»; «Still!» = zitto!; «aufhören zu» and «aufhören mit».
- Sounds: «würde» and «wurde».
- Culture: none.
- Refs: 92 (Konjunktiv II), 38 («wenn»), 76 («ob», «wenn»), 62 («lieber»).

### 94 · B2 · 16 lines · ~155 words · Hätte, hätte, Fahrradkette (Con i se e con i ma)
- Scene (the edge of a football pitch): a father and a mother after the final whistle. «Wenn er geschossen hätte, hätten wir gewonnen!» «Wenn der Schiedsrichter nicht geschlafen hätte, wäre es anders ausgegangen.» «Ich hätte links geschossen.» «An seiner Stelle wäre ich zuerst nach vorn gelaufen.» «Er hätte den Ball abgeben müssen!» «Hätte, hätte, Fahrradkette. Das Spiel ist vorbei.» «Und warum ist er stehen geblieben? Allein vor dem Tor!» «Weißt du es nicht?» «Nein! So etwas hätte es zu meiner Zeit nicht gegeben!»
- Voices: m opens, f ends.
- Last line: «Beruhige dich! Er ist fünf, und auf dem Ball saß ein Schmetterling.»
- Grammar: explained: the past of the unreal: «hätte» or «wäre» + participle («hätte geschossen» = avrebbe / avesse tirato), one form for both halves; «an seiner Stelle» + Konjunktiv II; the double infinitive with a modal («Er hätte abgeben müssen» = avrebbe dovuto).
- Words: das Tor, -e; das Spiel, -e; der Schiedsrichter, -; der Schmetterling, -e; die Kette, -n; die Stelle, -n; schießen, schoss, hat geschossen; sich beruhigen, beruhigte sich, hat sich beruhigt; vorbei, anders. F: «das Tor» = porta (di calcio), portone, gol; «die Tür» = porta di casa.
- Notes: the title, a rhyme with no sense that shuts down every "if"; «Das Spiel ist vorbei»; «so etwas»; «stehen bleiben» = fermarsi.
- Sounds: the rhyme Kette, hätte: e and ä short are the same sound.
- Culture: none.
- Aside: the past of the unreal is the last big form of the course.
- Refs: 93, 92 (Konjunktiv II), 43 (participles), 54 («weil»).

### 95 · B2 · 17 lines · ~155 words · Tun wir so, als ob! (Facciamo finta!)
- Scene (an open-plan office, Friday, four in the afternoon): two colleagues. «Der Chef kommt! Tu so, als ob du arbeiten würdest!» «Ich arbeite doch.» «Du spielst Karten.» «Ich tue so, als ob ich Karten spielen würde.» «Sieh mal, er telefoniert schon wieder.» «Er sieht aus, als wäre er sehr wichtig.» «Hätte ich das gewusst, wäre ich früher gekommen.» «Wärst du früher gekommen, wärst du jetzt noch müder.» «Er redet seit einer halben Stunde, als hätte er keine Zeit.» «Er tut nur so.» «Woher willst du das wissen?»
- Voices: f opens, f ends.
- Last line: «Das Telefon ist seit gestern kaputt!»
- Grammar: explained: «so tun, als ob» + Konjunktiv II = fare finta di; «als ob» with the verb at the end, «als» alone with the verb right after it («als wäre er wichtig»); «wenn» left out, the verb first («Hätte ich das gewusst, ...» = se l'avessi saputo; Italian can do it too: "avessi saputo"); «ich bin dran» = tocca a me.
- Words: der Chef, -s; die Chefin, -nen; das Büro, -s; der Kollege, -n; die Kollegin, -nen; tun, tat, hat getan; aussehen, sah aus, hat ausgesehen; wissen, wusste, hat gewusst; wichtig, kaputt. F: «der Chef» = capo; the chef of a kitchen is «der Koch».
- Notes: «Tu nicht so!»; «Woher willst du das wissen?» = e tu come lo sai?; «Sieh mal!»; «schon wieder».
- Sounds: «Chef» with an open e and š.
- Culture: none.
- Refs: 93, 94 (Konjunktiv II), 57 («als»), 61 («Büro»), 48 («Schon wieder!»).

### 96 · B2 · 17 lines · ~155 words · In der Zeitung steht … (Sul giornale c'è scritto…)
- Scene (a breakfast table): a wife reads the local paper aloud to her husband. «Hier steht, der Bürgermeister sei sehr zufrieden mit der Stadt.» «Das ist er auch.» «Die Straßen seien sauber, und es gebe keine Schulden.» «Schön geschrieben.» «Er habe immer Zeit für die Bürger.» «Das stimmt!» «Man könne ihn jederzeit anrufen.» «Das hat er nie gesagt!» «Doch, hier steht es: Er gehe jeden Morgen zu Fuß ins Rathaus.» «Und weiter?» «Zu Hause koche er jeden Abend selbst.» «Das steht da?» He puts down his cup.
- Voices: f opens, f ends.
- Last line: «Schwarz auf weiß! Und was kochst du heute, Herr Bürgermeister?»
- Grammar: explained: the Konjunktiv I of reported speech, in newspapers and on the news: «er sei», «er habe», «er könne», «er gehe»: the stem + «-e»; the writer passes on the words and does not vouch for them, a little like the Italian condizionale of the press; where it looks like the indicative, the Konjunktiv II takes its place («sie hätten»); in speech, «dass» or nothing and the indicative.
- Words: der Bürgermeister, -; der Bürger, -; die Schuld, -en; die Zeitung, -en; der Artikel, -; behaupten, behauptete, hat behauptet; erklären, erklärte, hat erklärt; jederzeit, zufrieden. F: «die Schuld» = colpa; «die Schulden» in the plural = debiti.
- Notes: «Hier steht ...» (5); «schwarz auf weiß» = nero su bianco; «zufrieden mit»; how to recognise the form without having to use it.
- Sounds: none.
- Culture: none.
- Refs: 5 («Hier steht»), 34 («dass»), 75 («Sie sagt, ...»), 92 (Konjunktiv II), 58 («Bürger»).

### 97 · B2 · 16 lines · ~155 words · Je müder, desto wacher (Più sono stanco, più sono sveglio)
- Scene (a kitchen, three in the morning): a couple. «Du bist ja noch wach!» «Wenn ich doch nur schlafen könnte!» «Hast du etwa wieder Kaffee getrunken?» «Na ja. Ich war eben müde.» «Je mehr Kaffee du trinkst, desto schlechter schläfst du.» «Und je schlechter ich schlafe, desto müder bin ich am Tag.» «Und dann trinkst du wieder Kaffee.» «Das ist halt so.» «Wie viele Tassen waren es denn?» «Sechs. Oder doch sieben?» «Wie dem auch sei: Trink doch mal einen Tee!»
- Voices: f opens, m ends.
- Last line: «Tee? Davon wird man doch nicht wach!»
- Grammar: explained: «je» + comparative, verb at the end, «desto» + comparative, verb second = più ... più; the wish with «doch nur» («Wenn ich doch nur schlafen könnte!» = se solo potessi); the little words of speech: doch, ja, mal, denn, eben, halt, etwa: what each adds, with the Italian mica, pure, dai, insomma, guarda; «Wie dem auch sei» = comunque sia.
- Words: die Tasse, -n; der Tee, -s; der Schlaf (no plural); die Uhrzeit, -en; schlafen, schläft, schlief, hat geschlafen; trinken, trank, hat getrunken; wach, eben, halt, etwa. F: «die Tasse» = tazza, not a tax (die Steuer).
- Notes: a sentence with and without its little word; never two strong ones together; «wach werden» = svegliarsi; «etwa» = circa, and in a question = mica.
- Sounds: the little words have no stress: the voice runs over them.
- Culture: none.
- Aside: tomorrow the last revision lesson.
- Refs: 57 (comparative), 92 (Konjunktiv II), 19, 32, 41, 45 (doch, denn, ja).

### 98 · B2 · revision · 17 lines · Wiederholung (Ripasso)
- Scene (a bus stop at dawn): a fairy with a briefcase and a man with a cold. «Guten Morgen! Sie haben drei Wünsche frei.» «Ich hätte gern einen Kaffee.» «Bitte sehr. Das war der erste.» «Moment! Hätte ich das gewusst, wäre ich vorsichtiger gewesen!» «Je länger Sie reden, desto weniger Wünsche haben Sie.» «Könnten Sie mir vielleicht helfen?» «Gern. Das war der zweite.» «Ach, wenn ich doch nur nichts gesagt hätte!»
- Voices: f (fairy) opens, f ends.
- Last line: «Erledigt! Guten Morgen! Sie haben drei Wünsche frei.»
- Sections: 1 the Konjunktiv II: hätte, wäre, the modals, würde + infinitive (table); 2 the real and the unreal condition, present and past (table, with the Italian periodo ipotetico); 3 «als ob», wishes, and the sentence without «wenn»; 4 the Konjunktiv I: how to recognise it (table: sein, haben, können, gehen); 5 «je ... desto»; 6 the little words (table: word, what it adds, an example of the course); 7 the false friends of the course (list with the lessons).
- Refs: 92–97, 16, 24, 40, 45, 65, 75.

## Week 15

### 99 · B2 · 14 lines · ~155 words · Übung macht den Meister (Con la pratica si diventa maestri)
- Scene (text, the course speaks to the learner): how to keep the German of this course alive: a little every day is worth more than much on Sundays; the news read slowly on the radio, series with German subtitles, a podcast on the way to work; children's books first, then a crime story, for it makes one want to turn the page; reading aloud; writing three lines a day, with the verb in its place; speaking with Germans, Austrians, Swiss, wherever one meets them, and not switching to English when they do; new nouns always with their article.
- Voices: f, one voice.
- Last line: «Übung macht den Meister. Und morgen üben wir noch einmal zusammen!»
- Grammar: recycle: um ... zu, je ... desto, relative clauses, verbs with a preposition. Nothing new.
- Words: die Übung, -en; der Meister, -; die Nachricht, -en; der Untertitel, -; das Kinderbuch, ¨-er; der Krimi, -s; üben, übte, hat geübt; lesen, liest, las, hat gelesen; zusammen. F: none.
- Notes: the proverb; «noch einmal»; «die Nachrichten» = il telegiornale; «auf Deutsch» and «ins Deutsche übersetzen».
- Culture: none.
- Refs: 97 («je ... desto»), 50 («um ... zu»), 3 (the article with the noun), 36 («lernen»).

### 100 · B2 · 14 lines · ~155 words · Auf Wiedersehen! (Arrivederci!)
- Scene (text, the course says goodbye): the first word of the course was a greeting, the last one is too; what the learner can do now; the second wave goes on: tomorrow lesson 52, then 53, up to 100: 49 days, one old lesson a day; the next course (Perfezionamento) can start at once, and its first lessons bring these back with them; the four cases are friends by now; whoever has read a letter, a tale and a newspaper in German can read the rest as well.
- Voices: m, one voice.
- Last line: «Wir sagen also nicht „Adieu“, sondern „Auf Wiedersehen“!»
- Grammar: recycle: the whole course. Nothing new.
- Words: der Abschied, -e; der Anfang, ¨-e; das Ende, -n; der Gruß, ¨-e; die Welle, -n; sich verabschieden, verabschiedete sich, hat sich verabschiedet; schaffen, schaffte, hat geschafft; weitermachen, machte weiter, hat weitergemacht. F: «der Abschied» = addio, commiato.
- Notes: «Auf Wiedersehen», word by word, as in lesson 1; «Mach's gut!»; «Bis bald!»; «Du hast es geschafft!» (29).
- Culture: none.
- Aside: thanks, and good luck: «Viel Erfolg!».
- Refs: 1 («Auf Wiedersehen»), 29 («schaffen»), 50 (second wave).
