# Dutch for English speakers, Mastery: adding the English side

The Mastery course (100 lessons, C1 → C2) was written for Italian speakers, its only base. You
add the English side to the existing lessons, as the Foundation and Perfectionnement writers do:
an adaptation for an English-speaking reader, not a translation of the Italian side. The texts
stay; notes, false friends, contrasts, tasks and rubrics are rethought for English speakers.

## Read first

1. work/nl/en/perf-writer.md, and through it work/nl/en/writer.md: everything in them applies
   (translations, notes rethought for English speakers, English contrasts and false friends,
   the review checklist, the carried-over rules, every section "Rules added after week N"),
   except pron.en, sounds and the figure tool.
2. content/FORMAT.md: `tasks:`, `task.X`, `rubric.X`, `refs:`.
3. work/nl/it/mastery-writer.md, sections "Shape" and "Rules": what a Mastery lesson is (the
   text, the notes headed "(frase N)", ex1, ex2, the tasks, the revision lessons, the Flemish
   lessons). You write no Dutch, but its rules on notes, tasks and references apply to your
   English.
4. The models: work/nl/en/mastery/001.txt and 002.txt (the English side complete), and the
   finished English weeks before yours (at least the previous week).
5. work/nl/en/shared.md: the shared lines already made neutral for every reader, and the tasks
   whose English instruction must be rethought. Do not report them again.

## What you add, and where

- `title.en:` right after `title.it:`. Revision lessons: "Revision".
- `en:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `it:` (before `refs:`).
- `notes.en:` after the `notes.it:` block, with a blank line before it.
- `task.en:` right after `task.it:` and `rubric.en:` right after `rubric.it:`, for every task.
  The task's model answer (the item's Dutch text) is shared and has no translation line.
- `aside.en:` only where `aside.it:` exists (lesson 49): "Tomorrow the Mastery wave begins:
  from lesson 50 the exercise sentences start from the English, and you rebuild their Dutch."
- No `pron.en`, `numeral.pron.en`, `sounds.en` or `culture.en` lines.
- Never touch the Dutch lines (the text, the exercise sentences, the task's model answer),
  `voices:`, `refs:`, `kind:` or any `it` line. Free text is never hard-wrapped.

## Translations (`en:`)

- Made from the Dutch, in natural English and in the register of the Dutch: an essay, a formal
  letter, a debate, a poem, a slangy dialogue each stay what they are. British spelling; words
  both British and American readers understand.
- u, je / jij and jullie are all "you". ex1: from lesson 50 the learner rebuilds the Dutch from
  your English. Where the Dutch sentence has u, je / jij or jullie (a pronoun, a possessive, an
  imperative with u), end the line with "(formal)", "(to a friend)" or "(to several people)",
  because English never shows it; where it has none, add nothing. Before lesson 50 add nothing
  in ex1. ex2: the plain English sentence; it settles each blank, with the same hints where the
  blank depends on the address.
- An idiom gets its real English idiom when English has one; never an invented one. A literal
  sense in round brackets only where the `it:` line has one: "(literally: …)".
- Quoted Dutch formulas the line is about stay Dutch in quotes ("Met vriendelijke groet" when
  the line is about the formula); other quoted Dutch is translated. Headlines, signs and email
  subject lines are translated.
- Places in their English form (The Hague, Flanders, Brussels, Antwerp, Ghent, Bruges, Leuven
  stays Leuven); people of history by the name English uses (William of Orange); works by their
  English title only where you are sure of it, otherwise the Dutch title.
- Verse and songs: one English line per Dutch line, meaning first; no rhyme hunting.
- Quotation marks "…"; speaker tags as in the it: line ("Franca:", "A reader:", a common noun
  translated).

## Notes (`notes.en`)

- Numbered one to one with `notes.it` (notes and tasks cite "note N"). Each starts with the
  same Dutch words and "(sentence N)", "(sentences 11 and 15)", "(title)", "(last line)".
- Rethink each note for an English speaker; never translate the Italian one. Italian
  equivalents become English ones; Italian false friends become English ones (only real ones,
  checked in both directions) or go; "in Italia", "da noi" become an English-speaking country
  only where the point holds and you are sure of it.
- Many contrasts are agreements for English speakers: say so briefly where a learner would
  expect a difference (Dutch and English both strand a preposition: Waar denk je aan? = What
  are you thinking of?), and name the real differences (the verb at the end, er, the perfect
  for a finished event, al / sinds + present, zou of hearsay).
- English traps to use when the text has them: the word order of long subordinate clauses with
  several verbs at the end (dat hij het niet had kunnen weten = that he could not have known);
  the infinitive at the end where English puts it early; er in all its uses; the perfect where
  English has the simple past; al / sinds + present where English has the present perfect; zou
  of hearsay; u and je where English has one "you", and the drift towards je (banks and shops
  that say je); letter formulas with no English twin (Geachte heer / mevrouw, Met vriendelijke
  groet, Hoogachtend) and English ones with no Dutch twin; the false friends of writer.md
  (eventueel, actueel, brutaal, slim, raar, de chef, de map, de room); Dutch directness, which an
  English ear can hear as rudeness, and English understatement ("not bad", "quite good"), which
  a Dutch ear can take literally.
- References: "(Fondamenti, lezione N)" → "(Foundation, lesson N)", "(Perfezionamento, lezione
  N, nota M)" → "(Perfectionnement, lesson N, note M)", "(lezione N, nota M)" → "(lesson N, note
  M)". Course names in English: Foundation, Perfectionnement, Mastery ("this course"). Open every
  cited lesson in content/nl/ or work/nl/en/ and check that its text has the words and that
  note M treats them; a new reference you add follows the same check.
- Notes are English: Dutch only in quoted examples; "Watch out:", never "Attenzione:"; no first
  person; no remark on the plan, the brief, the lesson or the translation's own wording.
- Revision lessons (7, 14 … 98): `notes.en` is the English version of the recap: same sections,
  same tables with the same Dutch examples, English headings and meaning column; a table "Form"
  column holds Dutch forms only, the meaning column translates them, and one true sentence under
  the table says where English differs. A revision line quoting an earlier lesson copies that
  lesson's English exactly (open it).

## Tasks (`task.en`, `rubric.en`)

- `task.en`: the same task, instructed for an English speaker. "in italiano" → "in English",
  "a un amico italiano" → "to an English-speaking friend", "una canzone italiana" → "a song in
  English". A task that asks for Dutch says "in Dutch". Where `task.it` gives an Italian text to
  translate or interpret (95, 96), `task.en` gives the same text in natural English, with the
  same facts and tenses, so the Dutch model answer still fits it. Where `task.it` asks to
  explain in Italian (79), `task.en` asks to explain in English.
- `rubric.en`: four or five checks separated by ";", the same ones rethought: where the Italian
  warns against calques from Italian, the English warns against calques from English, with a
  real example where it helps («Morgen ik ga» for "tomorrow I go", «ik wil gaan morgen» for "I
  want to go tomorrow", «ik heb gewerkt gisteren» for "I worked yesterday", «ik woon hier voor
  twee jaar» for "I've lived here for two years", «ik ben koud» for "I'm cold", «eventueel» for
  "eventually"). A calque example must be a real error an English speaker makes, wrong in Dutch: never a pair that is the same
  in both languages.
- The model answer is shared: never change it. If it no longer fits the English task, word
  `task.en` so it still fits and report it (shared.md lists the known cases: 33, 58, 65, 74, 80,
  97).

## Characters, stories and Flemish

The Italian characters and stories keep their Italian: the interpreter and translators of
95–96, the Dutch traveller's guide to Italy (97), Franca (98). When a line, an error or a joke
comes from Italian, the English note names the Italian source, then says whether an English
speaker would fall into the same trap. Lesson 33 (false friends) is framed in shared.md as a
list for Italian speakers: the English notes explain the Italian words it quotes and add, where
true, what the same Dutch word does to an English speaker (college is a university lecture,
not a college). Flemish lessons (50, 55, 56, 69): each Flemish word is named as Flemish with
its Netherlands equivalent, as notes.it does; never present it as general Dutch. If you find
another Dutch line written for the Italian reader, do not translate it as it stands: report it.

## Commands you may run

target/release/marea --check work/nl/en/mastery/NNN.txt (must print only "ok, 1 lessons");
python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing else.

## Review checklist (each lesson)

1. Dutch, `voices:`, `refs:` and every `it` line unchanged.
2. Every en: line next to its Dutch: right sentence, every part translated, every negation
   kept, nothing added; address hints in ex1 from lesson 50 and in ex2 where needed.
3. notes.en numbered like notes.it, each rethought; no Italian word left.
4. Every English claim and every false friend true; every "(lesson N)" and "note M" opened.
5. task.en and rubric.en for every task, English-specific.
6. `--check` prints only "ok, 1 lessons".

## Report

Per lesson: notes replaced or rethought (one line each, why), English idioms chosen, task.en /
rubric.en changes against the Italian, anything wrong on the Italian or Dutch side (do not edit
it), anything unsure. A voices: line that contradicts the speaker's gender goes on the first
line.

## Rules carried over from the English side of French (fr/en Mastery, 2026-12-06 and 07)

Translations
- Translate every part of the line and every negation (nauwelijks = hardly); add nothing: no
  explanation, no Dutch word, no stage hint in the text, no "in fact", "very", "so" or "then"
  the Dutch lacks.
- One English equivalent per expression across the text, notes, exercises and the next revision;
  two Dutch words never share one (vervelend "annoying" against irritant "irritating"); reuse
  the English of earlier lessons for the same Dutch.
- Translate the Dutch verb and tense, not a paraphrase; one past tense through a narration;
  a narration in the past keeps its tense in the main clause; the perfect of a finished event is
  the English simple past.
- Translate the thing, not the word, and use the English formula where one exists: radio and
  phone formulas, market and shop formulas, chamber formulas, letter openings and
  closings.
- Metalinguistic lines ("Gedogen betekent ...") keep the Dutch words; never put the English
  gloss in brackets.
- zou of hearsay is "reportedly", "allegedly", "is said to", in every line and exercise.
- A pronoun for a speaker, a role or an animal stays the same through the lesson.
- A speaker's gender decides the voices line: check every self-description (ik ben lerares, de
  nieuwe voorzitter, zij) before relying on it, and report a contradiction on the first line.

Notes
- No invented contrast, no invented false friend; drop Italian-only ones. Before saying an
  image differs, check English; before using an English idiom, check that it means the same;
  never claim an English look-alike is "the same word" without checking.
- Use the English technical name when one exists (the slippery slope, the straw man, enjambment,
  anaphora).
- Notes follow sentence order; a note comments only on words of its own text and cites every
  sentence that holds the form; a reference points to the note that really treats the word.
- Do not explain your own choices or the translation's wording in a note; state the fact only.
- If the Italian side states something false, write the English correctly and report it.
- A revision table's meaning column translates the form column only, never a grammar gloss;
  the sentence under it is true of every row.
- A rubric's calque is an error English speakers really make in that task, never a stock
  example, a word that is already Dutch, or an error the task text already models.

## Continuity with the English Foundation and Perfectionnement

The learner arrives from the English Foundation and Perfectionnement (merged into
content/nl/foundation-*.txt and content/nl/perfectionnement-*.txt, with their English books
content/nl/appendix-foundation.en.txt and appendix-perfectionnement.en.txt): one path.
- Use the same English names for grammar points and the same translations of recurring words,
  formulas and idioms as the earlier English sides (grep them before naming a point).
- Never re-explain what the earlier courses taught: refer to them ("(Perfectionnement, lesson N,
  note M)", "(Foundation, lesson N)") and add the C1–C2 layer (literary and formal registers,
  rhetoric, regional and historical colour, Flemish beside Netherlands Dutch, fine distinctions
  between near-synonyms).
- The first lessons bridge from the end of Perfectionnement (C1); the tasks and rubrics then
  rise towards C2.

## Rules added after week 1 (lessons 3–7)

- A Dutch indicative after alsof is the English subjunctive in every line, exercise and note ("as if it were nothing", "as if she already knew it", "as if he had"); als keeps one word through a lesson ("if" in all, or "when" in all).
- A pronoun for a role or an unnamed speaker is never invented: no "he" for the speaker of a toast, no "themselves" for de trainer (rephrase: "has become resigned"), no "father-in-law" for Henk when the Dutch only says Henk.
- Never write "English does the same", "has the same flatness / irony / formula" or "English keeps the same stiffness" for a note's point unless the exact sentence is checked; cut the sentence instead. A note never explains the translation's own word ("pop is translated figure"): use the English term (a doll, a cash machine) and state the fact.
- One English verb per Dutch verb, also for achten ("regard") against beschouwen ("consider"), ergens voor staan ("stand for") against ergens achter staan ("stand behind"), gesprek ("talk" everywhere, title included); do not add "so", "went on", "company", "whole" the Dutch lacks.
- A revision table's "Lesson" column names the lesson where the quoted words first stand: a quote that exists only in the revision's own dialogue is "7", not the lesson of the idea; a sentence under the table says only what holds for every row.

## Rules added after week 2 (lessons 8–14)

- Two Dutch words never share one English word: bijeenkomst "gathering" against vergadering "meeting", vastgesteld "determined" against vaststaat "settled", verzoeken "request" against vragen "ask", praten "talk" against spreken, kaart/menu both "menu" only where no second word is at stake; a single Dutch word keeps one English through the lesson (schaal "bowl", wieg "cradle", gesprek "talk", appeltaart "apple pie").
- A revision table's "Lesson" column names the lesson where the quoted words first stand (14 for a quote that exists only in the revision's own dialogue), never the lesson of the idea; section headings list the idea lessons as notes.it does. A table row copies the English of the lesson exactly, so a changed line in lesson 13 changes lesson 14 too.
- Letter formulas are English ones: "I am writing to express …" for Hierbij wil ik … uiten; the note names the Dutch formula and says that English opens differently, never "hereby I wish".
- No pronoun for an unnamed role (medewerker, buurtcoördinator): rephrase instead of "he"; a note never explains the translation's own word ("sat nav", "cross", "they") and never claims "English does the same" without checking.
- A rubric's calque is a word-order or verb error the task text can provoke (verb second after an opening phrase, separable prefix at the end), not «voor vier dagen» or «voor een half uur» again.

## Rules added after week 3 (lessons 15–21)

- A line never carries a word the Dutch lacks or a loose reading of one: ook in "hoe graag ... ook" is not "too" (however much ... would like that); "gewicht krijgen" is "carry weight", never "gain weight"; "kloppen" is "be right"; "straks" is "soon", not "later"; keep Dutch quotes of the lesson in "…" and copy the English of the lesson that holds them. Before a Dutch idiom or reading is unsure (erom vragen, slecht ter been), choose the plain English that the sentence and the ex2 blank both fit.
- One English word per Dutch word also across look-alikes: parkeergarage "multi-storey car park" against parkeerplaats "car park", bus "van" against bestelbus "delivery van", toets "assessment" against proefwerk "test", toch "surely" against vast "surely" (give toch "isn't it" or "after all"); and ex2 repeats the lesson's English of the same Dutch phrase ("concede that you are right" for gelijk geven in both lines).
- A note never claims "English keeps / has the same …" or "…keeps the same tone", and never explains the translation's own word ("surely keeps the sense of vast"): state the Dutch fact, or cut. A false-friend or idiom claim is checked in both directions (Dutch agenda also means a meeting agenda; the Dutch sticker and English "No junk mail" are not twins).
- A revision table has a Dutch "Form" column and a "Meaning" column that only translates it, with the exact English of the lesson that holds the quote; the figure's name goes in its own first column, and the sentence under the table is true of every row.
- A rubric's calque must really be wrong in Dutch: after echter the verb may stay second, so «echter ik vind» is no error; use verb-second after weliswaar or daarom, or a verb at the end after omdat or al. Nothing already shown by the task's model answer.

## Rules added after week 4 (lessons 22–28)

- A grammar sentence under a revision table is checked row by row against the Dutch and English quotes: never "the word order is the same" or "the English keeps the tense" unless every row proves it; name the real difference (verb at the end, al / dan after the verb, plain present against the English continuous).
- Bare opa / oma are "Grandad" / "Grandma" in every line, speaker tag, exercise and revision row (not "my grandfather", "Dad" for the father speaking to opa); a revision row copies the English of the lesson that holds the quote, so a fix in lesson 27 changes lesson 28 too. Opa stond ... is "Grandad stood ...", never "he".
- Past tense with al / sinds is "had kept ... for three days", "had been raining since midday", "and had been for twelve years" (not "twelve years on"); zou ... misschien is "would perhaps", not "might perhaps"; a state (was bevroren) is "was frozen", not "had frozen".
- A note never says what the translation's own word does ("English keeps the order", "the maid names that role", "both names stay Dutch", "bak is barge"): state the Dutch fact. Check every claim about a Dutch word: staan in "op elke derde staan" is not "stair", hij after niemand is not "one".
- A task or rubric uses the lesson's English term for the thing (tocht "tour", not "race") and its model answer's own words: a rubric's calque is never a form the model already shows correctly (wachten op), and "no Italian words" becomes "no English words".

## Rules added after week 5 (lessons 29–35)

- A revision table's Form column quotes the lesson's own Dutch words and its Lesson column the lesson where they first stand (run first_seen.py): common words (omdat, want, zeggen, buren, lezing) first stand in an earlier lesson, so quote the lesson's sentence («Omdat ik ziek ben, blijf ik thuis») and copy its English exactly, single quotes included; the meaning column holds the translation only, never "too strong when …"; no row is added that notes.it lacks.
- An English look-alike is checked in both directions before a note uses it: "victims" is not only the dead and injured, duperen is not "to deceive" (gedupeerden have lost out), "calamity" is grand where calamiteit is official, "in principle" is not "agreed in theory", and "English snap takes no that-clause" is false. Cut the claim when unsure.
- In the false-friends lesson 33 the lines quote Italian words: translate them in the line ('avvocato' → "lawyer", pagella → "school report"), and let the note name the Italian word and say whether an English speaker falls into the same trap. Its task.en follows shared.md ("a friend who speaks Italian").
- Words for one Dutch word stay one English word, and a plain English word is chosen where the first one is stiff: overlijden "pass away" (never "deceased" as a verb), vervelend "annoying" (never "unpleasant"), doodgaan "die", toekomen aan "get round to" in dialogue and exercise alike; a state with stond / zat is "was cold", not "had gone cold"; vannacht spoken at night is "tonight".
- A word-count range in rubric.en must fit the task's model answer (counted): lessons 30 (33 words) and 35 (38 words) give ranges that exclude their own model, and the Italian rubrics say the same; check every range against the model before copying it.

## Rules added after week 6 (lessons 36–42)

- A note never says "English has the same word / phrase / formula", never explains the translation's own choice ("the nearest word", "keeps the verb whole"), and every false-friend claim is checked in both directions: the Dutch codicil is narrower than the English one, English "concept" is not a draft, "come to anything" is not "never happened", English "support" does carry the weight image. State the Dutch fact or cut.
- A Dutch word that is a formal term gets the English formal term in line, exercise and note alike: vaststellen of regulations is "adopt" (not "set" for a document), ontwikkelpunt is "area for development" (the English HR term the note cites), signaal is "signal", rekening is "bill" where debts are meant and "account" where a bank account is meant. Dutch quotation marks around a letter or a speech are kept in the English line, including in a revision lesson.
- A revision table quotes the Dutch phrase whose English the lesson gives, never a bare word (indien, behoudens) or a Latin name in the Form column; first_seen gives the Lesson column, and the sentence under the table is true of every row (codicil and percentage are the same word in both languages, testament and stichting are not).
- A note's sentence numbers list every sentence that holds the word (draagvlak also stands in sentence 20, het bestuur in 19) and quote the Dutch exactly: er is er één was a misquote of is er één.
- A rubric's calque is a word-order or verb error an English speaker makes in that very task (verb second after omdat or tot, infinitive early in a modal clause), never a gender error (het stichting) or an error the text cannot provoke; a word-count range must fit the model (41's model has 90 words, 42's too).

## Rules added after week 7 (lessons 43–49)

- A note never says "English has / keeps / gives the same …", "English 'post' keeps that vagueness" or "English 'plaque' is the word": most notes of week 7 ended that way and were rewritten. State the Dutch fact and add a real English-speaker point (a separable verb, er and waar-compounds, the unit that stays singular after a number, an -e ending, a split infinitive with te) or cut.
- One English word per Dutch word across look-alikes: ernst "earnestness" against serieus "seriously", terecht "justified" against rechtvaardigen "warrant", voorzichtig "cautious" (not "careful"), onderzoeken "investigate" against onderzoek "study" or "research", stad "city" in every line, bewijs "proof", ongeveer / hooguit as the text has them. Hooggeleerde / Zeergeleerde opponent is "Distinguished opponent, esteemed opponent" in every line, task and revision row.
- A Dutch quoted word the line does not discuss is translated, not kept: zocht diertjes is "looked for little animals", and the last word "die" is "that" in the English line. A role without a stated gender (the candidate, a reader) takes "they" through the whole lesson, in lines, exercises and notes.
- A revision row copies the English of the lesson and the Dutch words of its dialogue or exercise (first_seen), the meaning column holds the translation only ("little animals", not "with an affectionate tone"), and the sentence under the table names a real difference that holds for every row, never "each row copies lesson N".
- A task or rubric quotes Dutch words in "…", not «…»; a note's sentence numbers list every sentence that holds the word (hagelslag also in 7, proefschrift also in 23).

## Rules added after week 8 (lessons 50–56)

- A note or the sentence under a revision table never describes the translation ("the English gives one 'you'", "the English line says spotless", "English gives only the sense"). State the Dutch fact and a real English-speaker point (ge / gij / u all "you", -ke against "little", even against English "even", proper against English "proper").
- Dutch words the Dutch line leaves unquoted stay unquoted in the English line (like a hok, tijd, the wide ei, schoon, gewoon), so no nested quotes; a metalinguistic line keeps its Dutch words ("Proper? Do you mean schoon?", "Ff is effe, so even"), and a revision row quotes the whole Dutch phrase including hè, with the English of that exact phrase.
- One English word per Dutch word through the week: ambetant and vervelend "annoying" (never "a pain"), goesting and zin "feel like", content and tevreden "satisfied", jullie "you" (never "you lot"), mooi "beautiful" against schoon "lovely" in the Flemish lessons; a changed line in 50 changes its revision row in 56.
- Count the model answer before copying a word count or a condition from the Italian task: week 8 models have 20, 67, 49, 12, 41 and 80 words (Italian said 40, 100, 80, 20, 80 and 100), and 54's model uses none of the "lesson words" its task demanded; word task.en and the rubric range so the model fits.
- A note never repeats an Italian claim the dialogue contradicts (Bas says "blokken zeggen wij ook", so blokken is not only Flemish) and never gives a Flemish example it cannot vouch for (nen auto); ex1 hints "(to a friend)" go on every line with je, generic je included.

## Rules added after week 9 (lessons 57–63)

- A Dutch idiom takes the English idiom the earlier courses gave (de kat uit de boom kijken "wait and see", water bij de wijn doen "compromise", ex2 included), and the literal image only where the line is about the mixture itself (ga de kat bij de hoorns vatten); never "fell through the basket" or a nonsense "watching the cat out of the tree". doorhebben is "get it", not "get the hang of"; a Dutch zin is "sentence" (not "saying"), fout "mistake", nadeel "disadvantage" in every line.
- examen is "exam" through a lesson (title, lines, notes, rubric), never "test" for one and "exam" for the other; regel of a sign is a "rule" and the English says "It says so in the first rule", never "on the first rule"; toezeggen "I promise" idiomatically ("Sure thing, I promise"), never "I'll promise it".
- People of history take the English spelling (Cruyff for Cruijff) in lines and prose; the note heading may keep the Dutch spelling and says so once.
- A revision table's meaning column translates the quoted Dutch only ("the bike sees it better than I do"), never an explanation of the joke or "in the circle"; the sentence under it names a Dutch-versus-English difference that holds for every row (dan ik against "than I do", "a temporary one" against een tijdelijke), never "each row quotes the lesson's words" or "the joke sits in the wording". A revision line copies the English of the lesson after that lesson's fixes: change both together.
- Dutch with er ... bij or a reduced phrase keeps its meaning ("one more bike park", "to look" without an invented "round it"); a reference to a custom the earlier courses taught names the lesson ("Foundation, lesson 19"), and every idiom note cites the lesson and note that first explained it.

## Rules added after week 10 (lessons 64–70)

- A Dutch word, formula or title the line itself names or discusses ("Het woord gewoonte", "Kort maar krachtig, dat was de slogan", "Met man en macht? Dat klinkt als een verhuisbedrijf") stays Dutch in the English line, in the dialogue and in the revision lesson alike; a formula used as a plain phrase is translated. Never "feet first" or "its own trek" for a poem line: translate the poem line once ("its own appetite") and copy it in every later quote.
- A note never states a fact about "the English term" or "English has the same" ("The English term is free verse", "English has the fixed pair …"); a note about an Italian-only contrast (subjunctive after alsof, "pendolare") is rewritten for English ("as if they knew"), never kept with Italian in it. Check each claim about a Dutch word in the note against the line: "er" in "de wekker is er" is the "there" of zijn, "weten de weg" is the feet as subject, not a gloss from Italian.
- A revision table's Form column holds the Dutch quote of the lesson, in plain text, and the Meaning column its exact English; never a grammar gloss ("eight syllables, stresses on the even ones") or an interpretation ("poetry is the feeling of one person"); the sentence under it is true of every row (verb second, no article, a look-alike that means something else).
- Quotation marks of a Dutch line with a quotation are kept in the English line (lines 17–18 of lesson 70 had none); a quotation the Dutch leaves unquoted is not nested in quotes (begins with Een nieuwe lente …).
- An English idiom is checked: "makes neither head nor tail" is not English for kant noch wal raken; "feet first" in English suggests a corpse carried out; use the plain sense and report the Dutch-side oddity (lesson 69 ex1: "niet honger, maar zin" contradicts the dialogue's "honger of zin").

## Rules added after week 11 (lessons 71–77)

- A Dutch possessive or pronoun fixes the English one: "zijn papieren" is "his papers", never "their papers"; "zei het zelf" of a man is "said it himself", never "themselves"; a Dutch "zijn blocnote" is never dropped ("his notepad"). "They" is only for a role the Dutch leaves open.
- British words throughout ("queue", "car park", "diary"), one English word per Dutch word (geregeld "arranged" against rond "settled", Engelstalig "English-medium" in every lesson of the week); a Dutch word the line itself names stays Dutch ("the name is also stropopredenering"), one it merely uses is translated ("on the steps", not "on the bordes"), and a job title is the English one ("social affairs editor", not "society editor").
- A note quotes the Dutch exactly (the whole phrase "een meerderheid van de zetels gehaald"), cites the lesson and note that taught an idiom or a formula (water bij de wijn doen: Perfectionnement, lesson 60, note 10; Geachte: lesson 5, note 1 and lesson 13, note 1), and gives a real English-speaker point (het in "het met iemand eens zijn", over / voor in clock times, bedoelen against betekenen, the perfect for a finished event) instead of describing the translation.
- The sentence under a revision table is checked row by row: "the English 'the' stands in the same place" and "English keeps the Dutch tense" were false for «van het debat» / "of debate" and for «gaat over tot» / "moves on"; state one difference that holds for every row (a different English verb, an article English drops).
- task.en states the word count of the model answer (counted: 103, 102, 60, 101, 77, 107, 103 in week 11, against "about 120" in the Italian) and its rubric range contains it; the rubric's calque is a real English-speaker error in that task ("een besluit maken", "het neemt maanden", verb after dat or omdat not at the end), and Dutch quotations in task and rubric use "…", not «…».

## Rules added after week 12 (lessons 78–84)

- toch of a tag question is "aren't you / is it / don't you", never "surely" (that is vast: "no doubt"); hè is "right?" in every line and revision row; joh is "Come on" in every line, table and exercise; bellen is "phone" through a lesson; a note never says "English says surely here" or "is the English word for it".
- A title that is a Dutch formula the lesson explains (Met mij) takes its English ("It's me"); a Dutch word the lesson names (app) keeps its English word in lines and title alike (the family app, not chat).
- Keep what the Dutch says: "Echt wel" answering a claim is "She really did"; "ik kijk naar de bus" is "I'm looking at the bus"; "Ff kijken" is "Quick look", not "let's see"; "we zien het wel" is "we'll see", no "about that"; a present with u as an instruction is explained as that, not as a future.
- A revision table's Meaning column holds the exact English of the lesson line for the quoted Dutch (add the quote column), and a true sentence under each table (verb second, no finite verb) says what holds for every row; no row is a bare "haha | haha".
- A rubric's calque is never the form the model answer already shows (al twintig jaar, dat + verb last): use «voor twintig jaar», «Toen oma het las, ik lachte», «of je kunt komen zaterdag»; never call a valid declarative question («Je hebt zaterdag tijd?») an error. A note never invents an English contrast ("grof is not lelijk", "like English darn").

## Rules added after week 13 (lessons 85–91)

- A rubric's calque is never the form the model answer already shows (85, 86 and 90 quoted their own model's correct sentence): use a real English-speaker error that the model does not contain («Ik ben sorry», «In groep drie ik leerde lezen», «Op vrijdag jij nam cake mee»).
- A note never says "English has / keeps the same ...", "is the nearest phrase" or "English 'Love' is warmer than ..." and never explains the translation's own word; give a Dutch fact an English speaker needs (spijten takes me, wat after niets and het eerste, het zijn before a plural, zou of intention against hearsay, hem for a de-word, quantitative er, double infinitive).
- Read the Dutch line for what it says: "van ons heengegaan", "het wordt makkelijker" (will get easier), "even naar buiten gaan" (for a moment), "van het leven houden" (love, not enjoy), "kreeg van hem" (not a passive); keep the Dutch tense (had beloofd = had promised) and add no "have to", "now", "with us", "just".
- One English word per Dutch word and the lesson's earlier English: appeltaart "apple pie", gezellig "cosy" (room, evening) and "convivial" (gathering), gezelligheid "conviviality", pardon "excuse me", Groetjes "All the best" against Groet "Regards", toestaan "permit" against toelaten "allow", bepalen "determine"; a Dutch word the lesson names (uitwaaien) stays Dutch in the exercise too.
- Check every cross-reference against first_seen: gezellig first stands in Foundation lesson 72, not 79; a note's sentence numbers follow the sentence that holds the word (uitwaaien is in sentences 9 and 11), and a revision table's meaning column copies the lesson's English after these fixes.

## Rules added after week 14 (lessons 92–98)

- A pronoun for a named role is never invented: Sanne the interpreter is "the interpreter" or "Sanne" in notes, never "she"; "he" only where the Dutch has hij or zijn for a named man (Willem, Haverkamp). Dutch words the Dutch line leaves unquoted (wisconst, jij, u) stay unquoted in the English line.
- Check each Dutch word against its English look-alike before a note or line uses it: sympathie is "goodwill, kindly" (not "sympathy"), excuses are "apologies", lust is "delight" (not "lust"), de chef alone is "boss" (the cook is chef-kok), consequent is "consistent", caravan is British (American "trailer"). Cut a claim you cannot check; "English has / serves the same purpose" is still not allowed.
- One English word per Dutch word through a lesson and its revision: pot "jar" (jam and stroop), tot op de cent "down to the cent" everywhere, kiezen "choose", eerstvolgende "very next" against volgende "next", gezellig "cosy"; let op is "Note:", not "Watch out" (that is for a danger).
- task.en must fit its Dutch model word for word: "My grandfather" (model: Mijn grootvader), "the granddaughter", "I might want to look at it again"; a rubric item written for an Italian trap (subjunctive, "Seicento", "no Italian words") becomes the English one ("the seventeenth century", "no English words", a dat-clause with the verb last).
- A revision table has Form | In the text | Meaning: the quote must contain the form (a stroopwafel row quotes the sentence with stroopwafel), the Meaning column is the exact English of the lesson line after its fixes, a quote that only the revision's own dialogue holds is tagged (lesson 98), and the sentence under it names a Dutch-versus-English difference true of every row (old form against today's, word order), never a description of the translation.

## Rules added after week 15 (lessons 99–100)

- A note never says "the text gives no gender, so the English says they", "English also says …", "English 'master' covers both", "tact is also an English word" or "the English question is …": state the Dutch fact (zich beheersen, kop also "head" and "cup", tip against fooi, hoeven takes te) or cut.
- Check each grammar claim against the sentence: aansluiten bij in the imperative puts aan after je, zelf after a noun is emphasis not a reflexive, and a note quotes the Dutch exactly (het moment waarop, not "in het moment"); a letter is not "the essay".
- Where the Dutch line names the word it explains (Beheersen betekent …), the English keeps it Dutch; add no adjective the Dutch lacks ("a short thank-you"); ook before a noun phrase is "even" when it means "also to a play you don't know".
- task.en states the word count of the model answer (110 and 80 in week 15), and a rubric's calque is never the form the model already shows ("Elke week lees ik", "Vorige week hoorde ik"): use an infinitive placed early after a modal or the verb second after omdat.
- The sentence numbers of a note list every sentence that holds the word (bedoelt in 9, 14, 19 and 29).
