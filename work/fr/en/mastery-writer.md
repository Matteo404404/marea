# French for English speakers, Mastery: adding the English side

The Mastery course (100 lessons, C1 → C2) was written for Spanish speakers and has an Italian
side. You add the English side to the existing lessons, as the Foundation and Perfectionnement
writers do: an adaptation for an English-speaking reader, not a translation of the Spanish or
Italian side. The texts stay; notes, false friends, contrasts, tasks and rubrics are rethought
for English speakers.

## Read first

1. work/fr/en/perf-writer.md, and through it work/fr/en/writer.md: everything in them applies
   (translations, notes rethought for English speakers, English contrasts and false friends,
   the review checklist, the carried-over rules, every section "Rules added after week N"),
   except pron.en, sounds and the figure tool.
2. content/FORMAT.md: `tasks:`, `task.X`, `rubric.X`, `refs:`.
3. work/fr/es/mastery-writer.md, sections "Shape" and "Rules": what a Mastery lesson is (the
   text, the notes headed "(frase N)", ex1, ex2, the tasks, the revision lessons). You write no
   French, but its rules on notes, tasks and references apply to your English.
4. The models: work/fr/en/mastery/001.txt and 002.txt (the English side complete), and the
   finished English weeks before yours (at least the previous week).
5. work/fr/en/shared.md and work/fr/it/mastery-shared.md: the shared lines already made neutral
   for every reader. Do not report them again.

## What you add, and where

- `title.en:` right after `title.it:`. Revision lessons: "Revision".
- `en:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `it:` (before `refs:`).
- `notes.en:` after the `notes.it:` block, with a blank line before it.
- `task.en:` right after `task.it:` and `rubric.en:` right after `rubric.it:`, for every task.
  Where a task's model answer has `es:` and `it:` lines (lessons 8, 63, 79, 80, 96, 98: the
  explanation in the learner's language), add `en:` after `it:`: the same answer written for an
  English speaker, with English comparisons where the Spanish has Spanish ones.
- `aside.en:` only where `aside.es:` exists (34, 49, 76). Lesson 49 announces the Mastery wave,
  as the English Spanish course words it: "Tomorrow the Mastery wave begins: from lesson 50
  each lesson brings back the lesson 49 places earlier, and you rebuild its French from the
  English, with the same meaning, tone and effect, before you compare it with the original."
  Say also what the Italian aside says about the Perfectionnement wave.
- No `pron.en`, `numeral.pron.en`, `sounds.en` or `culture.en` lines.
- Never touch the French lines (the text, the exercise sentences, the task's model answer),
  `voices:`, `refs:`, `kind:` or any `es` or `it` line. Free text is never hard-wrapped.

## Translations (`en:`)

- Made from the French, in natural English and in the register of the French: an essay, a
  formal letter, a debate, a poem, a slangy dialogue each stay what they are. British spelling;
  words both British and American readers understand.
- tu and vous are both "you". ex1: from lesson 50 the learner rebuilds the French from your
  English. Where the French sentence has tu or vous (a verb, a pronoun or a possessive of
  address, an imperative), end the line with "(to a friend)", "(formal)" or "(to several
  people)", because English never shows it; where the French has no tu or vous, add nothing.
  Before lesson 50 add nothing in ex1. ex2: the plain English sentence; it settles each blank,
  with the same hints where the blank depends on tu or vous.
- An idiom gets its real English idiom when English has one (parler comme un livre: "talk like
  a book", "sound like a textbook"); never an invented one. A literal sense in round brackets
  only where the `es:` or `it:` line has one: "(literally: …)".
- Quoted French formulas the line is about stay French in quotes ("Cordialement" is correct;
  "Viens-tu?" when the line is about the inversion); other quoted French is translated.
  Headlines, signs and email subject lines are translated.
- Places in their English form (Paris, Lyon, Marseille, Brussels, Geneva, Lausanne, Liège,
  Quebec, Montreal, Ivory Coast); people of history by the name English uses (Louis XIV, Joan of
  Arc); works by their English title only where you are sure of it (The Flowers of Evil),
  otherwise the French title.
- Verse and songs (lessons 64–70, any poem): one English line per French line, meaning first;
  no rhyme hunting.
- Quotation marks "…" with no inner spaces; speaker tags as in the es: line ("Hortense:", "A
  reader:", a common noun translated).

## Notes (`notes.en`)

- Numbered one to one with `notes.es` (notes and tasks cite "note N"). Each starts with the
  same French words and "(sentence N)", "(sentences 11 and 15)", "(title)", "(last line)".
- Rethink each note for an English speaker; never translate the Spanish or Italian one.
  Spanish or Italian equivalents become English ones (quisiera, vorrei → "I would like");
  Spanish or Italian false friends become English ones (only real ones, checked in both
  directions) or go; "en España", "in Italia" become an English-speaking country only where
  the point holds and you are sure of it.
- Many contrasts are agreements for English speakers: say so briefly where a learner would
  expect a difference (quand + futur where English has the present: quand il viendra = when he
  comes, a real difference; après que + indicatif; si + imparfait = if + past, an agreement).
- English traps to use when the text has them: the subjunctive after il faut que, vouloir que,
  bien que, pour que, where English has an infinitive or nothing (je veux qu'il vienne = I want
  him to come); quand and dès que + futur where English has the present; depuis and il y a ...
  que + present where English has the present perfect; the passé simple of writing against the
  passé composé of speech, both "did" in English; the ne explétif (avant qu'il ne parte, à moins
  qu'il ne vienne), never translated as a negation; on, which is "we", "people", "they", never
  the formal "one"; vous of courtesy, which English "you" hides; letter formulas with no English
  twin (Je vous prie d'agréer..., Veuillez agréer..., Madame, Monsieur), and English ones with
  no French twin (Dear Sir or Madam, Yours sincerely, Kind regards); Cher / Chère only to someone
  you know, where English writes "Dear" to anyone; prepositions never at the end (la personne à
  qui je parle = the person I'm talking to); actuellement (currently), éventuellement
  (possibly), prétendre (to claim), demander (to ask), assister à (to attend), sensible
  (sensitive), la librairie (bookshop).
- References: "(Fundamentos, lección N)" → "(Foundation, lesson N)", "(Perfeccionamiento,
  lección N, nota M)" → "(Perfectionnement, lesson N, note M)", "(lección N, nota M)" →
  "(lesson N, note M)". Course names in English: Foundation, Perfectionnement, Mastery ("this
  course"). Open every cited lesson in work/fr/en/foundation/, work/fr/en/perfectionnement/ or
  work/fr/en/mastery/ and check that its text has the words and that note M treats them (its
  notes.es, until the English is written); a new reference you add follows the same check.
- Notes are English: French only in quoted examples and the French tense names (passé simple,
  passé antérieur, futur antérieur, plus-que-parfait, ne explétif, subjonctif); "Watch out:",
  never "F:"; no first person; no remark on the plan, the brief or the lesson itself.
- Revision lessons (7, 14 … 98): `notes.en` is the English version of the recap: same
  sections, same tables with the same French examples, English headings and meaning column; a
  table "Form" column holds French forms only. A review lesson quoting an earlier line copies
  that lesson's English exactly (open it).

## Tasks (`task.en`, `rubric.en`)

- `task.en`: the same task, instructed for an English speaker. "en español" → "in English", "a
  un amigo español" → "to an English-speaking friend", "una canción española" → "a song in
  English". Where `task.es` gives a Spanish text to translate or correct (31, 96, 98), `task.en`
  gives the same text in natural English, with the same facts and tenses, so the French model
  answer still fits it. Where the task belongs to the story (33: a Spanish colleague of the
  interpreter; 34: the translator's note on a Spanish word), keep the story's Spanish.
- `rubric.en`: four or five checks separated by ";", the same ones rethought: where the Spanish
  warns against calques from Spanish, the English warns against calques from English, with a
  real example where it helps («Qui tu parles avec ?» for "who are you talking with?", «je suis
  vingt» for "I'm twenty", «Cher Monsieur» to a stranger for "Dear Sir", «Sincèrement» as a
  sign-off, «je veux toi venir» for "I want you to come", «il est un médecin» for "he is a
  doctor", «actuellement» for "actually"); "el español es de España" → "the English is natural";
  word counts and forms unchanged. A calque example must be a real error an English speaker
  makes, wrong in French: never a pair that is the same in both languages.
- The model answer is shared: never change it. If it no longer fits the English task (lesson
  67 compares Trenet with Serrat's «Mediterráneo»), word `task.en` so it still fits ("a song in
  English or from another country") and report it.

## Characters and stories

Lucía (37), Íñigo (56), Tomás (31), the interpreter (33), Constance and her Spanish novel
(34–35), the translator's diary (96), the Retirada (97), Julián (98), the siesta debate (17):
their Spanish stays. When a line, an error or a joke comes from Spanish (Chers messieurs =
Estimados señores), the English note names the Spanish source, then says whether an English
speaker would fall into the same trap. Lessons that mention English (31: English quotation
marks and the decimal point; 52: STOP signs) speak straight to an English reader: the note can
say so. If you find another French line written for the Spanish or Italian reader, do not
translate it as it stands: report it.

## Commands you may run

target/release/marea --check work/fr/en/mastery/NNN.txt (must print only "ok, 1 lessons");
python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing else.

## Review checklist (each lesson)

1. French, `voices:`, `refs:` and every `es` and `it` line unchanged.
2. Every en: line next to its French: right sentence, every part translated, every negation
   kept, nothing added; tu / vous hints in ex1 from lesson 50 and in ex2 where needed.
3. notes.en numbered like notes.es, each rethought; no Spanish or Italian word left.
4. Every English claim and every false friend true; every "(lesson N)" and "note M" opened.
5. task.en and rubric.en for every task, English-specific; en: under every task model with es:.
6. `--check` prints only "ok, 1 lessons".

## Report

Per lesson: notes replaced or rethought (one line each, why), English idioms chosen, task.en /
rubric.en changes against the Spanish, anything wrong on the Spanish, Italian or French side
(do not edit it), anything unsure. A voices: line that contradicts the speaker's gender goes on
the first line.

## Rules carried over from the Italian weeks (fr/it Mastery, 2026-12-01)

Translations
- Translate every part of the line, every negation (il n'y avait guère = there was hardly
  any); add nothing: no explanation, no French word, no stage hint in the dialogue.
- One English equivalent per expression across the text, notes and exercises; reuse the
  English of earlier lessons for the same French.
- Translate the French verb and tense, not a paraphrase: «il a toujours trouvé» is "he has
  always found"; «il faudrait» is "we / you would have to"; «sa voiture» is "his car" or "her
  car" as the French says, even when the dialogue was about a van.
- One past tense through a narration; a narration in the past keeps its tense in the main
  clause.
- Translate the thing, not the word: titre (d'accès) = ticket, formellement interdit =
  strictly forbidden; le rédacteur en chef = the editor (of a newspaper).
- Metalinguistic lines («Éluder» veut dire «esquiver») keep the French words: never put the
  English gloss in brackets.
- Connectors by their sense in context: dès lors is often "consequently"; du moment que is
  "as long as"; sans doute is "probably", sans aucun doute "without a doubt".
- Radio, phone and journalism formulas get the English formula: «je vous passe X» = "over to
  X"; after a quote, "…," she explained.
- French «X, lui, …» (dislocation) is not English "X, him, …": write "X, for his part," or
  drop the pronoun.
- Impersonal il reste, il y a, il manque stay singular in French; English agrees with the
  plural: «il m'en reste deux» = "I have two left". Say so in a note when it occurs.

Notes
- No invented contrast, no invented false friend; drop Spanish-only and Italian-only ones.
- Before saying an image differs, check English; before using an English idiom, check that it
  means the same; where an English idiom matches the French almost word for word, say so.
- Use the English technical name when one exists (the slippery slope, the straw man, the false
  dilemma; Frankish for le francique).
- Notes follow sentence order, one note per sentence group; a note comments only on words of
  its own text, and a reference points to the note that really treats the word.
- French forms quoted in notes are copied exactly from the text; French tenses by their French
  names, the English tense beside them.
- French keeps the present subjunctive after a past main verb (je voulais qu'il vienne), where
  English has "I wanted him to come": say so in the note.
- «Si» answering a negative question is the French "yes, it is" / "yes, I do": English has no
  single word for it; say so when it occurs.
- Do not explain your own choices in a note; state the fact only.
- If the Spanish side states something false, write the English correctly and report it.

## Continuity with the English Foundation and Perfectionnement (user, 2026-12-06)

The learner arrives from the English Foundation and Perfectionnement (work/fr/en/foundation/,
work/fr/en/perfectionnement/, books content/fr/appendix-foundation.en.txt and
appendix-perfectionnement.en.txt): one path, as Assimil's courses follow one another.
- Use the same English names for grammar points and the same translations of recurring words,
  formulas and idioms as the earlier English sides (grep them before naming a point).
- Never re-explain what the earlier courses taught: refer to them ("(Perfectionnement, lesson N,
  note M)") and add the C1–C2 layer (literary and formal registers, rhetoric, regional and
  historical colour, fine distinctions between near-synonyms).
- The first lessons bridge from the end of Perfectionnement (C1); the tasks and rubrics then
  rise towards C2.

## Rules added after week 1 (lessons 3–7, 2026-12-06)

- Translate the French word and add nothing: plutôt is "instead" (we eat a brioche instead), coupez is "cut" (no "go ahead and"), the sentence that has no "in it" or "so" gets none; depuis with the present in a subjunctive clause is still "have remained for three days". Never "the queen" for a role the French gives no article (je suis reine: "I'm queen").
- One English word per French word, and two French words never share one: mot d'excuse is "excuse note" everywhere, rapporter "bring back" and rendre "return", justifier "justify" (not "explain"), la loge "the porter's lodge". Il faudrait que nous écrivions is "we would have to write", not "we should".
- Do not copy a Spanish remark into English: "hall is not a hotel lobby", "carnet is not a card", "du in jouer du piano is a partitive" (it is de + le; cite Foundation, lesson 47, note 7), "English has no name for X" without checking (ancienne is "longest-standing", not "oldest" or "ancient"). Say what the French means and stop.
- A revision table's Meaning column holds the English translation of the row ("Are you coming?", "Yours faithfully", "may ... , a wish"), never a grammar remark; put the remark in one true sentence under the table, saying where English differs. A table with no meaning column gets that sentence too.
- A note must agree with the revision table and the task that use the same line (Nadia's refusal in lesson 3 hides that she dislikes the galette), and a note on a line cites every sentence that holds the form (tu n'en reprends pas and je n'en reprendrai pas: 12 and 13). A depuis or cela fait ... que with the present or the imparfait gets its English tense ("have been living", "had been") in the note of its sentence.

## Rules added after week 2 (lessons 8–14, 2026-12-06)

- Check every claim against the French sentence it comments on, not against the Spanish note: "voir son nom publié" has the offender, not son nom, as the subject of voir; Varin is not called an estate agent anywhere; the reported future becomes the conditional (se débrouillera → se débrouillerait), not the present; Paul's vous in lesson 11 is plural. Write no "joke" or "nobody complained" the text does not hold.
- A formula or word the line is about stays French in the translation (the formula in lesson 12, "Pas mal", "un de ces quatre"), with its meaning in the note. Translate the rest by the French word and add nothing: déclarer "declared", racontez "recount", réponse "answer", assimilé à "equated with", entre en vigueur à compter de "as from", il est demandé "asked", lui and moi, je with no "for its part" or "for my part" where it adds a contrast; one English word per French word through the lesson, the revision table and the exercises (plate, grasse is "flat, fatty" everywhere).
- A revision table's Meaning column translates the row ("it's charming!", "you shouldn't have!"), with no remark such as "the host's reply" or "(concession)"; the sentence under the table must be true of every row, so name the exceptions (a rhetorical question needs no subjunctive).
- A "(lesson N, note M)" must hold the exact form: Veuillez agréer is in lesson 6, note 15, and Je vous prie d'agréer in lesson 2, note 7. A task for French says "in French", and a rubric's calque is an error English speakers really make in that task («il y a potentiel» without du, «si il», «a tombé»), never a stock example.
- Do not call an English look-alike a false friend, or an English word "the same", without checking: English "contretemps" is a minor quarrel, "intimate" can describe a cosy room, "etiquette" keeps only one sense of étiquette, and le menu is a set meal while la carte is the English "menu".

## Rules added after week 3 (lessons 15–21, 2026-12-06)

- One English word per French word, and two French words never share one: rayonnages "shelving" and étagères "shelves", Permettez-moi "Allow me" in every line (not "Let me"), retenir "remember" and se souvenir "recall", quoique "although" and encore que "though", admettons "let us grant" and soit "very well", la publicité "advertising" and l'annonce "the advert". A revision dialogue copies the English of the earlier lesson (open it).
- Translate the verb, the tense and the subject, and add nothing: "propose to make" means "intend", so je vous propose de faire is "I propose that you make"; il reste à is "it remains to" (no "only"); on that stands for "you" or "we" is not "nobody"; il faut is "we must" or "you must", never "one must"; a reported pluperfect stays "had marked"; the passé composé of an event is "fell asleep", not "has fallen asleep".
- A speaker's gender decides the voices line: the mayor of lesson 15 says "heureux", so the whole speech is m. A pronoun refers to something: il for a retailer is "The retailer", not "It" or "He". A French title (garde des Sceaux) becomes the English office (Minister of Justice).
- Every claim must be true of the sentence it comments on: "tenir en" is "fit into", not "come to"; a French date has no preposition where English has "on", so never call that "the same split"; do not call a formula "of the court", do not name a service (Bloctel) or say "English has no single term" unchecked; a magistrat is not a British "magistrate" (lay judge).
- A revision table's Meaning column translates the Form column ("Une médiathèque, c'est" is "A media library is"), and the sentence under it names the devices and says where English differs. A quoted French formula in an English line takes English quotation marks "…", never « » with inner spaces. A rubric calque is an error English speakers really make in that task («sur le 13 janvier», «quoique … est»), never one copied from the Italian rubric.

## Rules added after week 4 (lessons 22–28, 2026-12-06)

- A hearsay conditional (Zidane aurait marqué, tout le monde se serait tu) is "allegedly" or "reportedly" with the simple past, never a literal "would have scored"; à l'en croire is "if he is to be believed" and soi-disant is "so-called" before a noun, "supposedly" alone. One word per French word through the lesson and the revision table.
- Pendant with the passé composé is a closed period: "she said nothing for forty years"; the present perfect goes with depuis and the present (Foundation, lesson 16). Translate the French verb and add nothing: l'ont repris is "corrected", autrefois "in the past", a quote's "she said" goes outside the quotation marks ("…," she would say, "…").
- Do not state a claim about an English look-alike you cannot check: English "pension" is not also a boarding house, "sordid" is mostly moral, "controller" is not a ticket inspector, and "avare" is not a gendered word in English. Cut stock "false friends" nobody makes (gare / race, lessive / leçon, histoire / tale), and name the one that exists (bibliothèque / librairie).
- A note comments on what the sentence holds: the chemist's voice (not the customer's) reaches Adèle, passé simple forms are quoted as in the text (s'en souvint), and every sentence with the expression is cited (il est des: 6, 25 and 31).
- A revision table's Meaning column translates the row (the example in English for a tense row), the Form column holds French only, and the sentence under the table is true of every row; a rubric's calque is an error English speakers really make in that task («il réalisa que», «les gens mangent», «elle était ennuyée»).

## Rules added after week 5 (lessons 29–35, 2026-12-06)

- Do not copy a Spanish or Italian claim into English without checking it: "a witness does not déclarer in court" is false (le témoin a déclaré is ordinary French), English "vase" does not mean mud, four ellipsis points are not wrong in English, and "English has no split" is false when English has "thanks to" against "because of". When English has no mood, do not write "takes the indicative, as in English"; say which form follows (the indicative: était fermé) and name the English equivalent.
- A line about French words keeps those words French: Prétendre, Reconnaître, Déclarer are the headwords, with "claim", "acknowledge", "declare" in the rest of the sentence, so the note on the false friend still has something to point at. A quote's tag goes outside the quotation marks: "…," he states.
- One English word per French word across the week's lessons and the revision: Justement is "Precisely" and Exactement "Exactly"; juste is "right" (not "correct" in one line and "right" in the next); a passé composé of an event is "arrived", not "have arrived"; plutôt is "instead"; a Spanish-side remark ("English has no gender", "the English reader makes this mistake") needs the English fact behind it or goes.
- In a revision lesson the Meaning column translates the Form column ("say", "thanks to", "the latter", "19th"), never a gloss of the grammar, and the sentence under the table is true of every row and names where English differs or agrees. A French line quoted in the dialogue copies the English of its lesson, including a term kept French there (an espace, as printers say).
- A rubric's calque is an error English speakers make in that task («la Cité de la Lumière», «Mme.» with a full stop, «la réunion est postposée»), never the error the task text already contains; a task that asks for French writing says "in French".

## Rules added after week 6 (lesson 36 only, 2026-12-06)

- A place name is written in English order: "the Acacias municipal swimming pool", not "the pool des Acacias"; piscine is "swimming pool" and bassin "pool", never both "pool".
- Do not use "neither … nor" after a negative subject ("Nobody stops, either here or there"), and do not match a French formula to an English idiom of another sense: le cas échéant is "where applicable" or "should the case arise", not "if need be" (that is "if necessary").
- A note states the fact and stops: no "the English translation writes…", no "English has no contraction there", no remark on the note's own wording; do not add an American-English variant you have not checked.

## Rules added after week 7 (lessons 43–49, 2026-12-07)

- Do not claim a French form is "the same in English" or an English word "the same word" without checking, and never write "takes the indicative, as in English": a verb like explique has the same form in the indicative and the subjunctive, so state only what the sentence shows. The passé composé of être is "a été" (avoir), not "with être".
- One English word per French word across the notes, the exercises and the revision: donc is "therefore" (not "so" in one line), arranger "tweak", tient à "comes down to", bout "end", monnaie "currency" (and "change" for the coins given back). A French "en" is named by what it stands for ("against rabies"), not left as "it".
- A revision lesson copies the English of the earlier lesson exactly, including after you correct that lesson: reopen it. The Meaning column translates the Form column only (no ": a concession", ": a polite request"); a conference title is translated, a headword stays French.
- A note comments on the sentence it names and in sentence order: move a formula cited out of order to its own sentence's note; do not re-explain a point already treated (cite "lesson 43, note 15"); no remark such as "the English gives the meaning, not the syllables".
- A rubric calque is an English-speaker's real error that the task text does not already model («la vitesse de lumière», «font de l'oxygène»); a task that asks the learner to write says "Write", not "Ask".

## Rules added after week 8 (lessons 50–56, 2026-12-07)

- A radio formula gets the English formula: «je vous passe Yvette» is "Over to Yvette". A French idiom with an English one is translated by it ("no need to make a fuss about it" for en faire une maladie, not a literal "make an illness of it"), and the literal sense goes in the note. A quoted French text that is not the topic of the line (an article of the Constitution) is translated, not left in French.
- Translate the French tense and add nothing: pendant que tu étais parti is "while you were gone" (never "had left"), pendant longtemps with the passé composé is "were separated" (a closed period), «tu sais que» is "do you know that", il y a longtemps que is "it has been a long time since", ce qu'on fait is "what we do", Parisians "have everything in haste" for ont tout en hâte; no "in fact", "very" or "us" the French lacks; Tiens, regarde is "Hey, look", never dropped. Dislocated «Lui, non» is "Not him"; «toi» after a verb is dropped, not "you do".
- A word keeps one English word through the lesson and the next revision: serpillière and panosse are a "floor cloth" (not "mop": it has no handle), garagiste a "mechanic" in the notes too, chez nous "back home" for every speaker, maintenant "now". A table's Meaning column translates the Form column (votées en 1881 et 1882 is "passed in 1881 and 1882"), and the sentence under it names a true English fact (British "cornet" is the cone, English "spoil" is close to gâter), never "the table gives…".
- Check each English claim: «noter» is "record", «déranger» is "bother" (English "derange" is another word, a real false friend), English "chum" is a friend, "blonde" a fair-haired woman, "presently" is "soon" in British use. Keep a note's verb true to the sentence it cites: «les» in «on les repère» stands for the Midi speakers, not the Parisians. Cite every sentence that holds the form (s'encoubler: 7, 8 and 27; dépanneur: 12 and 13), and never write a note about the title's or the translation's own wording.
- A rubric's calque is an error English speakers really make in that task («magasin de convenance» for "convenience store", «ça fait du sens», «un accent épais», «Es-tu venant ?», «l'uni» for «l'unif»), never a stock example the task does not touch. An idiom exercise whose English idiom cannot settle the blank (maladie) is reported, not forced into a literal.

## Rules added after week 9 (lessons 57–63, 2026-12-07)

- Check each English claim before writing it: English has no word "sortie" for an exit ("exit"), "phlegm" is mucus (the calm word is "phlegmatic"), laisse-moi has moi, not toi, and toujours in je ne sais toujours pas stands between sais and pas. A false friend or a "same word" remark that you cannot check goes.
- Keep the hearsay conditional in every line and exercise: «aurait été rédigé» is "was reportedly drafted", never a bare past. Translate the verb the French has and add nothing ("Would you like a complaint?", not "to make a complaint"; "at the end" with no "good"; no "then" the French lacks), and use the English word for a gloss rather than a French word in prose ("the laziness", not "the flemme").
- A speaker's gender decides the voices line even in an aside: «Je suis seul» makes lesson 58 masculine throughout. In ex1 the (formal) or (to several people) hint goes after the closing quotation mark and also covers a vous imperative in the opening sentence (Prenez cinq mots).
- A revision lesson's note must describe the earlier lesson truly (the third time the voice says "Recalcul", not "the mother's third complaint"), and the Meaning column translates the Form column only ("offence", not "offence against the rules of the road"). A task model's `en:` quotes the French sentence and then gives the English equivalent.
- A rubric's calque is an error English speakers really make in that task («commenter sur les rumeurs»). After a past main verb the conditional is the future of the past (ont demandé qui siégerait), not the conditional of information: say which.

## Rules added after week 10 (lessons 64–70, 2026-12-07)

- A poem without punctuation (lesson 68) keeps its form in English: lowercase line starts, no commas, no added full stops, while exercises with a French full stop get one. Translate vers as "verse" or "line" by the sense ("without verse", not "without lines"), respiration as "breath" in every lesson, ressembler as "resemble" (not "look like"), and ce qu'on croise as "what we come across".
- A French "non plus" sentence is "Nor is a chanson à texte", never "A chanson à texte either"; depuis with the present is "has taken place every March since 1999"; tenir à for a cause is "come down to" (not "depend on"), as in week 7; a French present stays present ("I begin", not "I'll begin").
- In a revision table the Meaning column translates the Form column only (la césure: "caesura"); the sentence under the table is true of every row and says where English differs (masculine and feminine rhyme are defined by stress in English). Cite a lesson's items by that lesson's own word: "line" for lesson 66, "sentence" for the others.
- Check every English claim about a look-alike: "interpreter" is a person who translates speech aloud, "les ventes" is not the English "the sales" (les soldes), "a poem about" is a calque of «à propos de», and English enjambment, anaphora and simile are the same terms. A note never comments on the translation's own wording ("the title stays in French").
- A rubric's calque is a real English-speaker's error in that task («le train laisse la gare», «je marche sur la rue», «la chanson est à propos de»), not «faire un titre» or another line copied from the Italian rubric.

## Rules added after week 11 (lessons 71–77, 2026-12-07)

- Keep the gender of a French title of address recoverable in English: «Madame la députée» is "Madam Deputy" and «Monsieur le député» "Mr Deputy" (not "Honourable Member" for both, which leaves ex1 ambiguous), «Mes chers collègues» is "Dear colleagues", «La parole est à» "The floor goes to", «Très bien !» in the chamber "Hear, hear!"; a pronoun for a speaker or an animal stays the same through the lesson (the cow is "she" in lesson 77).
- Say "conditional of hearsay" (lesson 27, note 9), never "conditional of reported news"; name French tenses by their French names (passé composé, imparfait, plus-que-parfait), never "perfect", "imperfect" or "pluperfect"; a verb that looks the same in the indicative and the subjunctive (signalent, trouvent) is not "the subjunctive" in the note.
- One English word per French word across the dialogue, notes, exercises and revision table: commentaire "comment", inquiétude "worries" and soucis "cares", rubrique "section", phrase "sentence" (not "line"), célébrer l'union "celebrated the union" in the dialogue and the headline, déclarer "declared" (not "said" or "did however state"), la bête "the beast". A revision line copies the English of its lesson after corrections: reopen it.
- Do not claim an English look-alike is "the same word" without checking ("hemicycle", "brouhaha" = uproar, "fugue" is only music, "pedigree" is not «de race»); never write a note about the translation's own wording ("the title stays in French").
- A revision table's Meaning column translates the Form column only ("nominal headline"), and the sentence under it is true of every row. A rubric's calque is a real English-speaker's error in that task («la guerre algérienne», «demander une question», «un item de nouvelles»), never a gender slip such as «la marché» or a stock example.

## Rules added after week 12 (lessons 78–84, 2026-12-07)

- Dislocation is "Me, I…", "My sister, she…", "Your parents, do they…?", and "for his part" only for lui; never "for my part" for moi, and never a tag that changes the sense (hein is "you know", not "am I?"). A French present stays present ("I'm showing you", "I'm not going to keep you long", "Do you want to know…"), and aller + infinitive stays "going to". Add nothing: "grabbed", "starting to", "special".
- Market and shop formulas get the English formula: «je vous fais un prix» is "I'll do you a price", «qu'est-ce que je vous mets ?» "what can I get you?", cher "expensive" (not "dear"), célèbre "famous" against connu "known", "at the table" (not "at table"). One English phrase per French phrase across the dialogue, the exercises, the notes and the revision table; the revision lesson copies the corrected line.
- Never call English "familiar" for familier: it is "informal", and a rubric's register check says so. A model answer with es: and it: lines (lesson 80) needs its en: line; the pluperfect of reported speech is "had seen", never "saw".
- A calque in a rubric is a real error an English speaker makes in that task («riant à haute voix» for "LOL", «peleur» for "peeler", «je te fais un appel»), never a word that is already French («lol») or a nonsense one («un chameau»). Impersonal il reste / il en reste gets a note: English agrees with the plural.
- A revision table's sentence must be true of every row ("English has a filler for each of the six"), the Meaning column translates the Form column only, and a note never comments on the translation's own wording ("the title uses it").

## Rules added after week 13 (lessons 85–91, 2026-12-07)

- The narrator's gender decides the voices line: «j'ai été nerveux», «je suis sorti» make lessons 89 and 90 masculine throughout; check every participle before copying a voices line. Never touch an es or it line, not even a headword in notes.es.
- Translate the verb the French has: souvenir "recall" (not "remember"), mette des lunettes "wear", faire plaisir "please", même si "even if", revenir sur "come back to", s'énerver "get worked up", réglé "settled" (sort out stays arranger); add nothing ("once", "so", "now", "one rule", "work to do"). One English word per French word: désagréments "unpleasantness" against incommodés "inconvenienced", s'en sortir "cope" against se débrouiller "get by".
- «on» with a generic sense is "you" or "people", never "nobody" or "they"; when the dialogue speaks to a "you" (the grandfather), use "people" so the pronoun stays clear. A quoted formula the line is about stays French in English quotation marks ("Je vous prie de m'excuser" comes up twice), never « ».
- In notes: a verb form identical in the indicative and the subjunctive (conduisiez, arrêtiez) is not shown as "the subjunctive"; never write "both languages take the indicative"; name tenses by their French names (plus-que-parfait, conditionnel passé, imparfait). A false friend or an English claim you cannot check (réentrée, "the term insurers use", "English has no word") goes; "Sincerely" is American, British "Yours faithfully" goes with Dear Sir or Madam.
- In a revision table the Meaning column copies every word of the Form (aussi gives "also") and the sentence under it is true of every row (name the idioms and the subjunctive rows, never "almost word for word"). A rubric's calque is a real English-speaker error in that task («le meilleur homme» for best man, «Cher Madame», «la réentrée»), never a claim about vœux or désirer you cannot check.

## Rules added after week 14 (lessons 92–98, 2026-12-07)

- A task model with `es:` and `it:` lines always gets its `en:` line (lessons 96 and 98 had none): the French text, then the decisions with the English equivalents. A rubric's calque is the preposition or order an English speaker really copies («attendre pour deux heures», «dans son nom» for "in his name"), never «à son nom».
- Where the French contrasts Spanish "tú" and "usted", write "the informal "you"" and "the formal "you"", never "the "tu" form" (that is French); keep "tu" and "vous" only where the line speaks of French. Name the Spanish source of a trap (soler, llevar, echar de menos), then say what English does: "used to" and "went every morning" for habit, "has been living" for depuis.
- Notes never comment on the translation's own wording ("English 'was drawing' gives the same sense", "English 'still' says the same") and never state an unchecked look-alike: "attainment" is not a false friend of atteinte, "eulogy" does not exclude éloge, "comrade" is not a false friend of camarade, "English has no circumflex" is false for loanwords. A sentence under a revision table must be true of every row ("French says au with a century and en with a year; English says in for both").
- One English word per French word: rectifications (not "revisions"), séjourner "stayed" (never "lodged"), rappelle "reminds us", elle dislocated "for its part"; a place with à is "in Collioure"; the passé composé of an event is the simple past ("he died", "she sent for"), and generic on is "people", never "they". Copy the corrected English of the earlier lesson into the revision dialogue.
- A narrator's «il» for a role (the newly elected member) stays "he", "his", "him" through the lesson; do not switch to "they" in the next sentence.

## Rules added after week 15 (lessons 99–100, 2026-12-07)

- One English phrase per French phrase between the dialogue and ex1 (articles de presse "press articles", sous-titres en français "subtitles in French"), and the generic verb English really uses: faire un compliment is "pay a compliment". A quoted line from Foundation takes that lesson's English ("Hello, madam. A coffee?"), and a note names the right sentence of it (the waiter's line is sentence 2, not the opening line).
- Do not claim a French tense "is the same" as an English one by loose wording: the imparfait of ne voulait pas faire is "did not mean to", and the futur antérieur is matched by the English future perfect, with a reference to where it was taught (Perfectionnement, lesson 2, note 1).
- souhaiter is "wish" and espérer "hope": say that souhaiter takes the subjunctive and espérer the indicative, even where the line is translated "I hope".
- A rubric's calque is an error English speakers really make with the task's own structures («bien que je fais des fautes», «je souhaite que cette année me donnera»), never an unrelated preposition («intéressée à»).
