# French for Italian speakers, Mastery: adding the Italian side

The Mastery course (100 lessons, C1 → C2) was written for Spanish speakers. You add the Italian
side to the existing lessons, as the Foundation and Perfectionnement writers did: an adaptation
for an Italian reader, not a translation of the Spanish side. The dialogues stay; notes, false
friends, contrasts, tasks and rubrics are rethought for Italians.

## Read first

1. work/fr/it/perf-writer.md, and through it work/fr/it/writer.md: everything in them applies
   (translations, notes rethought for Italians, Italian contrasts and false friends, the review
   checklist, every section "Rules added after week N"), except pron.it, sounds and the figure
   tool. The rules most often broken are listed again at the end of this file.
2. content/FORMAT.md: `tasks:`, `task.X`, `rubric.X`, `refs:`.
3. work/fr/es/mastery-writer.md, sections "Shape" and "Rules": what a Mastery lesson is (the
   text, the notes headed "(frase N)", ex1, ex2, the tasks, the revision lessons). You write no
   French, but its rules on notes, tasks, references and Spanish apply to your Italian.
4. The models: work/fr/it/mastery/001.txt and 002.txt (the Italian side complete), and the
   finished Italian weeks before yours (at least the previous week).
5. work/fr/it/mastery-shared.md: the shared lines already made neutral for every reader. Do not
   report them again.

## What you add, and where

- `title.it:` right after `title.es:`. Revision lessons: "Ripasso".
- `it:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `es:` (before `refs:`).
- `notes.it:` after the `notes.es:` block, with a blank line before it.
- `task.it:` right after `task.es:` and `rubric.it:` right after `rubric.es:`, for every task.
  Where a task's model answer has an `es:` line (lessons 8, 63, 79, 80, 96, 98: the explanation
  in the learner's language), add `it:` after it: the same answer written for an Italian,
  with Italian comparisons where the Spanish has Spanish ones.
- `aside.it:` only where `aside.es:` exists (lesson 49: the Mastery wave is «l'onda della
  Padronanza», as in work/pt/it/mastery/049.txt; the lesson n − 49 comes back and the learner
  rewrites the French from the Italian).
- No `pron.it`, `numeral.pron.it`, `sounds.it` or `culture.it` lines.
- Never touch the French lines (the text, the exercise sentences, the task's model answer),
  `voices:`, `refs:`, `kind:` or any `es` line. Free text is never hard-wrapped.

## Translations (`it:`)

- Made from the French, in natural Italian of Italy and in the register of the French: an essay,
  a formal letter, a debate, a poem, a slangy dialogue each stay what they are. tu → tu, vous to
  one person → Lei (Le, La, Sua), vous to several → voi; one form per speaker.
- An idiom gets its real Italian idiom when Italy has one (parler comme un livre = parlare come
  un libro stampato); never an invented one. A literal sense in brackets only where the `es:`
  line has one: «(letteralmente: …)».
- ex1: from lesson 50 the learner rebuilds the French from your Italian. Where the Italian cannot
  show whether French has tu or vous (no verb or pronoun of address), end the line with
  «(a un amico)» or «(formale)»; where the Italian shows tu, Lei or voi, or the French has no tu or
  vous at all, add nothing, even when the `es:` line has a hint (see the week-1 rule).
- ex2: the plain Italian sentence; it settles each blank.
- Quoted French formulas the line is about stay French in quotes («Cordialement» è corretto);
  other quoted French is translated. Headlines, titles of signs and subject lines are translated.
- Places in their Italian form (Parigi, Lione, Bordeaux, Strasburgo, Perpignano, Ginevra, Losanna,
  Bruxelles, Liegi, Québec, Montréal, Costa d'Avorio); people of history by the name Italians know
  (Luigi XIV, Giovanna d'Arco); works by their Italian title only where you are sure of it
  (I fiori del male, Madame Bovary), otherwise the French title.
- Verse and songs (lessons 64–70, any poem): one Italian line per French line, meaning first; no
  rhyme hunting.

## Notes (`notes.it`)

- Numbered one to one with `notes.es` (notes and tasks cite "nota N"). Each starts with the same
  French words and "(frase N)", "(frasi 11 e 15)", "(titolo)", "(ultima riga)".
- Rethink each note for an Italian; never translate the Spanish one. Spanish equivalents become
  Italian ones (quisiera → vorrei); Spanish false friends become Italian ones (only real ones,
  checked in both directions) or go; "en España" becomes Italy only where the point holds.
- Many Spanish contrasts are agreements for Italians: say so briefly where a learner would expect
  a difference (quand + futur = quando + futuro; bien que + subjonctif = benché + congiuntivo;
  après que + indicatif = dopo che + indicativo; soutenu = registro sostenuto).
- Italian traps to use when the text has them: apprendre qqch à qqn = insegnare; venir +
  infinitive without à (venir manger = venire a mangiare); je pense / je crois que + indicatif
  where Italian has the congiuntivo; espérer que + indicatif (spero che + congiuntivo); after a
  past main verb French uses the subjonctif présent (je voulais qu'il vienne = volevo che venisse:
  never «qu'il vînt» in speech, while the Italian congiuntivo imperfetto is alive); si +
  imparfait (se + congiuntivo); the ne explétif, close to the Italian «non» pleonastico (avant
  qu'il ne parte, prima che non parta; à moins qu'il ne vienne, a meno che non venga), and never
  translated as a negation; vous of courtesy with the verb in the 2nd plural, never the 3rd like
  Lei; on vs the Italian «si»; Italian letter formulas with no French twin (Gentile, Egregio,
  Distinti saluti, In attesa di un Suo cortese riscontro); prétendre (sostenere) / pretendere
  (exiger); relancer qqn (sollecitare) / rilanciare; the passé simple of writing against the
  living passato remoto.
- References: "(Fundamentos, lección N)" → "(Fondamenti, lezione N)", "(Perfeccionamiento,
  lección N, nota M)" → "(Perfezionamento, lezione N, nota M)", "(lección N, nota M)" → "(lezione N,
  nota M)". Course names in Italian: Fondamenti, Perfezionamento, Padronanza ("questo corso").
  Open every cited lesson in work/fr/it/foundation/, work/fr/it/perfectionnement/ or
  work/fr/it/mastery/ and check that its dialogue has the words and that nota M of its notes.it
  treats them; a new reference you add follows the same check (grep).
- Notes are Italian: French only in quoted examples and the French tense names (passé simple,
  passé antérieur, futur antérieur, plus-que-parfait, ne explétif, subjonctif); "Attenzione:",
  never "F:"; no first person; no remark on the plan, the brief or the lesson itself.
- Revision lessons (7, 14 … 98): `notes.it` is the Italian version of the recap: same sections,
  same tables with the same French examples, Italian headings and meaning column; Spanish-only
  remarks become the Italian point or go.

## Tasks (`task.it`, `rubric.it`)

- `task.it`: the same task, instructed for an Italian. "en español" → "in italiano", "a un amigo
  español" → "a un amico italiano", "una canción española" → "una canzone italiana". Where
  `task.es` gives a Spanish text to translate or correct (31, 96, 98), `task.it` gives the same
  text in natural Italian (or with Italian punctuation), with the same facts and tenses, so the
  French model answer still fits it. Where the task belongs to the story (33: a Spanish colleague
  of the interpreter; 34: the translator's note on a Spanish word), keep the story's Spanish.
- `rubric.it`: four or five checks separated by ";", the same ones rethought: where the Spanish
  warns against calques from Spanish, the Italian warns against calques from Italian, with a real
  example where it helps («Gentille Madame» per «Gentile Signora»; «Vient ton frère ?»; vous con il
  verbo alla terza persona); "el español es de España" → "l'italiano è naturale"; word counts and
  forms unchanged.
- The model answer is shared: never change it. If it no longer fits the Italian task (lesson 67
  compares Trenet with a Spanish song), word `task.it` so it still fits ("una canzone italiana o
  di un altro paese") and report it.

## Characters and stories

Lucía (37), Íñigo (56), Tomás (31), the interpreter (33), Constance and her Spanish novel (34–35),
the translator's diary (96), the Retirada (97), Julián (98), the siesta debate (17): their Spanish
stays. When a line, an error or a joke comes from Spanish, the Italian note says so, so the
Italian reader understands it. If you find another French line written for the Spanish reader,
do not translate it as it stands: report it.

## Commands you may run

target/release/marea --check work/fr/it/mastery/NNN.txt (must print only "ok, 1 lessons");
grep and reading files. Nothing else.

## Review checklist (each lesson)

1. French, `voices:`, `refs:` and every `es` line unchanged.
2. Every it: line next to its French: right sentence, every part translated, nothing added.
3. notes.it numbered like notes.es, each rethought; no Spanish word left (scan once only for
   Spanish: cuyo, aquí, sin, como, ya no, recurso, también).
4. Every Italian claim and every false friend true; every "(lezione N)" and "nota M" opened.
5. task.it and rubric.it for every task, Italian-specific; it: under every task model with es:.
6. `--check` prints only "ok, 1 lessons".

## Report

Per lesson: notes replaced or rethought (one line each, why), Italian idioms chosen, task.it /
rubric.it changes against the Spanish, anything wrong on the Spanish or French side (do not edit
it), anything unsure.

## Rules carried over (Foundation and Perfectionnement reviews)

Translations
- Italian quotation marks have no inner spaces: «È casa Sua?»; the French spacing stays only in French lines.
- Translate every part of the line; add nothing (no proverb after «Da noi è uguale», no explanation, no French word, no stage hint in brackets).
- One Italian equivalent per expression across the text, notes and exercises of a lesson.
- Euphony: «ed è», «ad andare»; never «e è».
- Congiuntivo where Italian wants it, also in exercises (penso che bisogni, si dice che sia stato, vorrei che tu venissi); agreements checked.
- le café as a place is «il bar», also in poems; un café as a drink «un caffè». ancien before a noun is «ex».
- rêver de = sognare (la città che sogno). Pas du tout answering «Ça pose un problème ?» = «Nessun problema».
- In a story, «le vendredi» is that Friday: «venerdì», not «il venerdì». One tense for a historical narration (passato remoto throughout).
- A proverb by its Italian proverb alone. Film and book titles checked (Bienvenue chez les Ch'tis = Giù al Nord); if unsure, the French title.
- Never invent an Italian word for a French term (hashtag, brainstorming as Italians say them).
- Lines quoting a French error and its correction keep both in French.
- French place names that are common nouns get their Italian meaning (aux Puces = al mercato delle pulci); French street and square names stay French in prose (place du Tertre).

Notes
- Spanish words slip into Italian notes: the commonest error. Read every note once only for Spanish.
- No invented contrast, no invented false friend (regarder/regalare): a false friend needs a real Italian look-alike. Drop Spanish-only ones (verre/vaso, embarazada).
- "Qui francese e italiano vanno d'accordo" only where a learner would expect a difference.
- Comparisons with Italy true for Italy, not inherited from Spain (meal times, habits).
- Before saying an image differs, check Italian (un colpo di spugna, reggere il moccolo, gettare un'occhiata, a piè fermo, fatto con i piedi, vedere di cattivo occhio); prefer the real idiom (farne di tutti i colori). Never invent one.
- Before saying a French word does NOT mean something, check it; check the French gender before saying it matches Italian (un agenda, le métro / la metro).
- Grammar claims checked against the French: no impossible forms; contractions only au, aux, du, des; me/te/nous/vous before le/la/les, but le/la/les before lui/leur; si (if) never takes the future, Italian se can; Italian needs «ne» with a bare number (ne ho tre).
- No Spanish contrast in disguise (ser/estar, the a personal, comí/he comido): give the Italian point (auxiliary, passé composé for the passato remoto of speech) or the French point alone.
- A note comments only words of its own lesson and line; a reference points to the note that really treats the word. If the Spanish note comments a form not in the text, write the Italian on the real line and report.
- French forms quoted in notes copied exactly from the text (possible, not possibile; jouait).
- Every note has a real example or none; French tenses by their French names (passé simple), the Italian tense beside them.
- When an error or joke comes from a Spanish character (carrera, contestar, subir), the Italian note says so; the characters stay who they are (a Spanish student's «chez nous» is Spain).
- If the Spanish side states something false, write the Italian correctly and report it. If voices: contradicts the speaker's French gender, report it.

## Rules added after week 1

- Never add «(a un amico)» or «(formale)» to a translation whose French sentence has no tu or vous: in week 1 they were on sentences addressed to nobody. Where Italian shows the address by the verb, no hint either.
- Lei, La, Le, Suo always with a capital when they address the reader of a letter or the person spoken to: «Lei sa com'è», «è Lei la regina», «Il Suo telefono».
- Rubric calque examples must be real calques from Italian into French, wrong in French: «on se sent demain» (ci sentiamo), «avoir la courtoisie de» (avere la cortesia), «méchant» for a dish (cattivo). Never a pair that is the same in both languages (avoir peur), an anglicism, or Italian on both sides.
- Keep the Italian equivalents already used in earlier lessons: pas donné = non è regalato, pas terrible = scarso (not «cattivo»), la fondue stays fondue (the fonduta is another dish).
- Check every negation in the translations against the French (il n'y avait guère = non c'era quasi): week 1 dropped one.
- French puns on a word (mot = parola and biglietto) are explained in the note, which says that Italian has no such double sense.

## Rules added after week 2

- Read every note.it once only for Spanish words before finishing: week 2 had «guiso» in an Italian note.
- Check institutional facts about Italy before stating them: Italy has prefetture but no sottoprefetture.
- Use the real Italian fixed formula of the genre: «fino a esaurimento scorte», «Detto chiaro» or «In parole povere» (not «In chiaro»), «Gentile signora / i sensi della mia più alta considerazione».
- French menu/carte is a false friend for Italians: le menu is the fixed-price meal, la carte is the list (Italian «menù»). Say so whenever a lesson has them.
- If the voices: line contradicts the speaker's gender (a male letter-writer read by f), report it on the first line of your report.

## Rules added after week 3

- Metalinguistic lines («Éluder» veut dire «esquiver») keep the French words in the translation: never put the Italian gloss in brackets.
- s'il est vrai que …, il n'en reste pas moins que … = «se è vero che …, resta il fatto che …» (keep the «se»).
- Before writing «l'immagine resta francese», look for the Italian image: botter en touche = buttare la palla in tribuna.
- le rédacteur en chef is «il direttore» of a newspaper (the caporedattore is another role).
- Check gender claims: avare, facile, pauvre-type adjectives in -e have one form for both genders.

## Rules added after week 4

- Italian spelling: «coniugato», never «conjugato» (Spanish spelling).
- Before calling a word a false friend, check the Italian construction too: «pretendere di» + infinitive does mean «claim» (pretende di aver visto tutto); only «pretendere qualcosa» means exiger.
- Italian «sentire» is used for whoever perceives a smell (sento odore di pane); for the thing that gives off a smell Italian says «odorare di», «sapere di».
- du moment que = purché, basta che (or dal momento che when causal); never «finché».
- A rubric calque must start from an Italian expression that is really used: «dare un esame» → «donner un examen», «pretendere una risposta» → «il prétend une réponse»; not invented Italian («mettere una siepe»), and not French that is actually correct («faire une réponse»).

## Rules added after week 5

- Lessons with a Spanish character (Lucía, Tomás, the translator Constance) contain Spanish calques on purpose (Chers messieurs = Estimados señores, je me dirige vers vous = me dirijo a ustedes, sans autre particulier = sin otro particular): the Italian note names the Spanish source, then says whether an Italian would fall into the same trap.
- Speaker tags: if the es: lines start with «Name:», the it: lines start with the same name in Italian form (Hortense:, Il papà:). Week 5 left all of lesson 31 untagged.
- Metalinguistic dialogue (a corrector showing spaces or quotes) keeps the French examples as written: « Vous venez ? », « Bonjour ».
- Translate the thing, not the word: titre (d'accès) = biglietto, titulaire d'un master = ho conseguito un master, formellement interdit = severamente vietato.
- No false-friend note that contradicts itself: say once what the French word means and once what the Italian look-alike means.

## Rules added after week 6

- sans doute = probabilmente (not «senza dubbio»); the certainty is sans aucun doute.
- Italian notes do not compare with Spanish unless a Spanish character or a Spanish calque is in the text.
- Translate positions in a scene precisely: Je roulais (sur le rond-point) = «giravo nella rotatoria», not «andavo verso».

## Rules added after week 7

- Read notes for Spanish words again: week 7 had «cucurucho» in an Italian note (cono, cartoccio).
- Use the natural Italian phrase, not a calque of the Spanish note: les anciens francs = i vecchi franchi; n'a pu être vu = non si è potuto vedere.

## Rules added after week 8

- French «X, lui/elle, …» (dislocation) is not Italian «X, lui, …»: write «X, invece, …» or drop the pronoun. Never start an Italian sentence with lowercase «lei»; for «she» drop the subject or write «Lei, invece,».
- Impersonal «il reste», «il y a», «il manque» stay singular in French; the Italian verb agrees with the plural: «il m'en reste deux» → «me ne restano due». Say so in a note when it occurs.
- Before using an Italian idiom, check that it means the same: «changer la donne» is not «cambiare le carte in tavola» (cheating on the rules); «au bout d'une phrase» is «dopo una frase», not «dopo qualche frase».
- Notes follow sentence order, one note per sentence group, no two notes on the same sentence. Do not copy a Spanish note that cites a line not in the dialogue: write the note on the real line.
- Radio and phone formulas get the Italian formula, not a literal one: «je vous passe X» → «passo la linea a X» or «ecco X».
- Where an Italian idiom matches the French almost word for word («en faire une maladie» / «farne una malattia»), say so in the note: it is the easiest help for an Italian.

## Rules added after week 9

- A review lesson quotes earlier lessons: copy the Italian of the quoted line exactly as it stands in that lesson (open it), never a fresh translation.
- Keep one past tense through a narration: passato prossimo for French passé composé; never switch to passato remoto mid-text.
- Translate the French sentence, not your own explanation: the it: line of a dialogue or text says what the French says, even when a note adds more.
- False friends to flag when they occur: «la flemme» (laziness) / «flemma» (calm); «tenir à» (depend on) / «tenere a»; «prévenir» (warn) / «prevenire».
- Italian journalism drops the subject after a quote: «», ha spiegato.» not «ha spiegato lui».

## Rules added after week 10

- No Spanish words in Italian notes: «con bombo» is Spanish; Italian is «in pompa magna» or «con clamore».
- Table «Forma» columns hold French forms only («la voyelle nasale»), never an Italian word.
- Check what a connector means in context before translating: «dès lors» is often «di conseguenza», not «da allora».
- Prefer the Italian image closest to the French when it exists: «reprendre la main» → «riprendere in mano»; «le chapeau» of an article → «il cappello».
- Do not add facts a cited lesson does not contain: open the cited note and quote only what it says.

## Rules added after week 11

- Lei forms are capitalised everywhere they address someone, including clitics: «Le restano», «La prego», «non La riguarda», «la Sua richiesta», «ai Suoi uffici».
- Use the Italian textbook term for a named concept: «il pendio scivoloso» (not «la china»), «l'uomo di paglia», «il falso dilemma».
- «Si» answering a negative sentence is «e invece sì» in Italian; say so in a note when it occurs.
- Translate the French verb and tense, not a paraphrase: «il a toujours trouvé» is «ha sempre trovato»; «il faudrait» is «bisognerebbe»; if the French says «sa voiture», the Italian says «la sua macchina», even when the dialogue was about a van.
- When an Italian idiom matches a colloquial French one, prefer it: «c'est là que ça coince» → «è lì che casca l'asino».
- Do not explain your own choices in a note («resta in francese perché non si è sicuri…»): state the fact only.

## Rules added after week 12

- Capital Lei only on pronouns and possessives of address (Lei, La, Le, Gli, Suo); reflexives stay lowercase: «non si creda», «abbia cura di sé».
- Before writing that Italian has no equivalent, think of the colloquial one: «cavolo» is the Italian euphemism pair of «mince»; «che io sappia» is «que je sache»; Italian SMS has «cmq», «xké», «nn».
- Italian question word order: «quanti ne restano?», not «ne restano quanti?»; «se si taglia», not «se succede di tagliarsi».
- Elide articles before vowels: «l'oratrice», never «la oratrice».
- A narration in the past keeps its tense in the main clause: «voleva dire che eri contento», not «vuol dire».

## Rules added after week 13

- Check that an Italian negation keeps the French sense: «ne vient pas de nulle part» is «non nasce dal nulla»; «non viene da nessuna parte» says the opposite.
- French keeps the present subjunctive after a past main verb; Italian moves to the imperfect: «sans que je la conduise» after a past → «senza che la guidassi». Say so in the note.
- Use the Italian technical name when one exists: «le francique» → «il francone»; dictionary marks «fam.», «lett.», «disus.».
- A review table glosses formulas with the exact Italian of the lesson it cites, including Lei forms («Le porgo», «il Suo dolore»).
- Rubric calque examples must be real Italian-speaker errors: «je te manque» for «mi manchi», «Gentille Madame» for «Gentile Signora»; never «avoir la courtoisie de» or «je vous embrasse», which are correct French.

## Rules added after week 14

- Every it: line of a dialogue carries the same speaker tag as the es: line above it, translated when it is a common noun («Un lecteur» → «Un lettore»).
- Italian lines use «…» with no inner spaces; French quotations inside notes keep their own spacing.
