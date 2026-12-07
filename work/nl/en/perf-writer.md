# Dutch for English speakers, Perfectionnement: adding the English side

The Perfectionnement (70 lessons, B2 → C1) was written for Italian speakers, its only base. You
add the English side to existing lessons, exactly as the Foundation writers do.

## Read first

1. work/nl/en/writer.md, the Foundation brief: ALL of it applies (translations, notes rethought
   for English speakers, English contrasts and false friends, culture, the review checklist,
   the carried-over rules and every section "Rules added after week N"), except what it says
   about pron.en, sounds and the figure tool.
2. content/FORMAT.md, the lesson format.
3. work/nl/it/perf-writer.md, sections "The lesson" and "Rules": what a Perfectionnement lesson
   is (the text, the notes headed "(frase N)", the expression list, ex1, ex2, the revision
   lessons). You write no Dutch, but its rules on notes and references apply to your English.
4. The model: work/nl/en/perfectionnement/001.txt (the English side complete), and the finished
   English weeks before yours.
5. work/nl/en/shared.md: the shared lines already made neutral.

## What is different in Perfectionnement

- No figured pronunciation, no sounds, no culture: never add pron.en, sounds.en or culture.en
  lines, never run figure_nl.py. Add `title.en:` after `title.it:`, `en:` after every `it:` of
  the text, ex1 and ex2, `notes.en:` after `notes.it:`, and `aside.en:` only where `aside.it:`
  exists (lesson 49: from lesson 50 each new lesson brings back the lesson 49 places earlier,
  so 50 brings back 1 and 51 brings back 2).
- Lessons are long (14–25 lines) and notes are many (8–15, word lessons more). notes.en keeps
  the numbering of notes.it one to one, because notes cite each other ("as in note 7") and the
  expression list cites them. Each note starts with the same Dutch words and "(sentence N)",
  "(sentences 11 and 17)", "(title)", and is rethought for an English reader, never translated
  from the Italian.
- References: "(Fondamenti, lezione 86)" becomes "(Foundation, lesson 86)"; "(lezione N, nota
  M)" becomes "(lesson N, note M)", "(frase N)" "(sentence N)". The course names in English are
  Foundation, Perfectionnement, Mastery. Check that every cited lesson really has the cited
  words (`python3 -I work/tools/first_seen.py work/nl/en/foundation 'words'`, or grep the
  lesson) and that the cited note treats them.
- Word lessons end their notes with the expression list. In English its heading line is
  "Expressions of this lesson, with the sentence and the note:" and each list line keeps the
  Dutch expression with "(sentence N, note M)".
- Idioms: where the Italian note says the image is the same in Italian, check English: some
  are the same in English too (door de bomen het bos niet meer zien = not to see the wood for
  the trees), some nearly (de koe bij de hoorns vatten = to take the bull by the horns), others
  not (een appeltje te schillen hebben = to have a bone to pick; op zwart zaad zitten = to be
  broke; het regent pijpenstelen = it's raining cats and dogs). Give the real English
  equivalent and say whether the image matches. Never invent an English idiom.
- laten + infinitive is English "have / get something done", with the object in another place
  (ik laat mijn fiets repareren = I'm having my bike repaired): say so where it comes.
- zou / zouden of hearsay (de minister zou hebben gezegd) is "reportedly", "is said to",
  "apparently", never a literal "would".
- Registers: the B2–C1 texts include letters, articles, speeches, portraits, stories. Translate
  in the same register (a formal letter is formal English: Geachte heer = Dear Sir, Met
  vriendelijke groet = Kind regards / Yours sincerely), and keep verse lines as lines.
- Places: the Italian names (Groninga, Zelanda, L'Aia, Anversa, Gand, Fiandre) become English or
  stay Dutch: Groningen, Zeeland, The Hague, Antwerp, Ghent, Flanders.

## Commands you may run

target/release/marea --check work/nl/en/perfectionnement/NNN.txt (must print only "ok, 1
lessons"); python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing else.

## Report

Per lesson: notes rethought or replaced (and why), English idiom equivalents chosen, anything
wrong you found on the Italian or Dutch side (do not edit it), anything you were unsure of.
A voices: line that contradicts the speaker's gender goes on the first line.

## Rules carried over from the English side of French (fr/en Perfectionnement, 2026-12-06)

- Translate every part of the line, and add nothing: no proverb after "It's the same here", no
  explanation, no stage hint such as "(to a friend)" in the text (ex2 hints follow writer.md).
- Keep one English equivalent per expression across a lesson, its exercises and its revision
  table; reuse the English of the Foundation side for the same Dutch.
- After writing ex1 and ex2, read each Dutch sentence next to its en: line: neighbouring
  exercise translations have been swapped before.
- A reference points to the note that really treats the word (open it); never attach it to a
  different word, never add facts the cited note does not contain, never invent a Foundation
  quotation (check it with first_seen.py).
- A proverb is translated by its English proverb alone, if one with the same sense exists;
  explain the Dutch wording in the note. Book and film titles in English only where you are
  sure of the English title; otherwise the Dutch title.
- Use the English term when one exists (a polder, a dyke, the House of Representatives for de
  Tweede Kamer, the municipality for de gemeente); never invent an English word for a Dutch
  official term: say what English speakers use and translate the line by its sense.
- Before saying the English image differs, or that "English has no word / no image", check
  English; when a Dutch idiom is figurative, give the English idiom for that sense.
- Lines that quote a Dutch error and its correction keep both in Dutch in the translation.
- One tense for a narration: English simple past throughout a story told in the past; a Dutch
  present narration stays present.
- A pronoun has a referent: hij for a de-word thing is "it", never "he".
- Every note has a real Dutch example with its English, or none: never a placeholder, never an
  English-only sentence.
- The sentence numbers of a note list every sentence that holds the expression: count the Dutch
  lines, the Italian numbers can be wrong.
- No leftover from the Italian notes ("niente a che vedere con...", "the Italian says...",
  "the Italian image is different"): cut it. A dialogue false friend (eventueel, actueel,
  brutaal, slim) goes into the note of its own sentence, so notes.en keeps the numbering of
  notes.it.
- In a revision table the meaning column translates each row, and the sentence under it is true
  of every row and says once where English differs.

## Continuity with the English Foundation

The learner arrives here from the English Foundation just finished (merged into
content/nl/foundation-*.txt, with its English book content/nl/appendix-foundation.en.txt): one
course, not two, as a Perfectionnement follows its Foundation book.
- Use the same English names for grammar points and the same translations of recurring words
  and formulas as the Foundation English side (grep content/nl/foundation-*.txt for `en:` and
  `notes.en:` before naming a point).
- Do not explain again what Foundation taught: point back to it, "(Foundation, lesson N)", and
  go one step further (the nuance, the register, the exception, the written form).
- Grow gradually: the first ten lessons bridge from the end of Foundation (B2), with short
  reminders of what is known; from there notes get denser and finer (register, style, idiom,
  word choice) up to C1. The English of translations and notes follows the Dutch in register.

## Rules added after week 1

- Never write that English "keeps the verbs at the end" or "does the same" for a Dutch verb-final clause (zodat je hem kunt lezen); say that Dutch sends the verbs to the end and English keeps them after the subject. Do not add claims English "does as well" (a superlative as noun) that the Dutch note does not need.
- Use the course's grammar terms: "simple past" and "past perfect", never "imperfect" or "pluperfect", in notes and revision tables.
- A note's example is the real form it names: alweer alone needs its own example (Hij is alweer te laat), not a line that has ook alweer; a verb is quoted as in its line (bleef, not bleven). Never state a word's position ("mee goes to the end") without looking at the line: met hem mee has mee after the pronoun.
- Translate werden + comparative as "became" or "were made" (the dikes were made higher), and give every sound or style claim that came from the Italian note ("in speech waarvan") a check, or cut it.

## Rules added after week 2

- Dutch present with future sense ("ik laat het niemand zien", "morgen koop ik") is English "I won't show it", "I'm buying"; never leave a literal present. Examples in notes must be good English ("the rain is stopping", never "it's stopping raining").
- One English equivalent per expression in lines, notes and exercises (rekening houden met = "take into account" everywhere; Hou je taai = "Hang in there"). Reuse the Foundation English for quoted Foundation lines (a little table for two, a little bill).
- A "(lesson N, note M)" reference must point to a note that treats the very point cited: zit te wachten does not explain te between a separable prefix and the verb (vol te houden). Do not copy agreement or register claims from the Italian note (noch ... noch "agrees with the nearer item") unless you can check them.
- In a revision lesson the expression list repeats the lesson's own form "(lesson N, note M)", and the English column of a table translates the row as a phrase (naar verwachting = "according to the forecast", not "is expected to").
- A note's sentence numbers list every sentence that holds the expression (volhouden is in sentences 3 and 16), and a dialogue line that glosses a word for Italian readers (kaartje, kaart) glosses it for English readers too.

## Rules added after week 3

- Never leave a word of another base in an English note ("an own goal is an autorete"), and never claim "the English image is different" without checking: English also says "to score an own goal", "empty-handed", "to jump the gun".
- Two Dutch words never share one English word and none stays Dutch in a line: veer is "ferry service" and pont "ferry" (never "the crew of the pont"); a source phrase like "Sanne is always a step behind the facts" is put in real English ("one step behind").
- Keep a quote's structure as in the Dutch: Wanneer de politie weg is, zegt Sanne ...: "Alles liep op rolletjes." has the quotation after the colon, not around the whole sentence.
- A headline in a lesson or table keeps the Dutch headline form in English (no article the Dutch lacks: "Traffic: traffic jam cleared again"), and a Dutch present with a future sense in a weather or news line is "is coming ... will become", never mixed.
- A note's explanation of a Dutch word is checked, not inherited: no "palace" for the Mauritshuis, no "set phrase in bulletins", no "takes over with its subject"; give the plain sense or cut it.

## Rules added after week 4

- Translate zal wel as "probably" or "I suppose", never "may well" (Foundation, lesson 82: "That'll probably be the boss"); an ex or note example must show the very form it names (waar komt die geur vandaan? for ergens vandaan, not a line without vandaan).
- Say where Dutch differs from English only when it is true for every row: mocht has no "if" in English either ("should"), and the real contrast is the verb before the subject after dan (dan zou ik, dan praten we), not "English needs an extra word".
- Do not say a de-word "takes" a pronoun, that a subject "comes between" a separable verb's parts when the line has it first (de feestdagen komen daar nog bij), or that a compound is "a name that stays Dutch"; give the plain sense of the Dutch.
- A Foundation reference is checked for the exact form: men zegt is lesson 65 (not 81), and "Wat bedoel je eigenlijk?" is not in Foundation (eigenlijk: lesson 29); cut a reference you cannot find.
- Natural English for the Dutch construction: "had been cut through" for waren doorgestoken, "as though a storm had swept" after alsof, zelf is "themselves" (not "too"), sinds 2019 mag niet is "haven't been allowed since 2019", and a perfect in an exercise ("heeft verdreven") is the simple past.

## Rules added after week 5

- Use the Foundation English for the same Dutch: koekje is "biscuit" (cookie only in a bracket for American readers); keep one verb for a Dutch phrase (het toch halen = "make it after all" in the line, notes and exercises).
- A Dutch word quoted inside an English line stays out of it ("just say bye", never "just say dag"), and a title like Ja zuster, nee zuster is not described as a name that "stays Dutch".
- Check every claim that English "has the same image / the same beat / the same song" (voor de neus, "For he's a jolly good fellow" as the birthday song) or "no particle" (English has phrasal verbs); cut it when unsure. Do not call a verse form "subjunctive" or "not subjunctive" without a source: say what English says.
- A "(lesson N)" quotation must be the quoted words, not another line of the lesson: Zeeland is first in lesson 4, not 2; and a revision table has no Italian ("Italian uses the subjunctive every day") left in its intro.
- Idiomatic English for a reflexive or poetic phrase: zich iets in het hoofd halen is "put it into one's head", wind in mijn rug "at my back", haal je die trein nog? "will you still catch that train?"; never "taken into his head now".

## Rules added after week 6

- An English idiom is never carried over from the Italian note's "same image": "two left hands" is not English (it is "all thumbs"), "to stand to reason" fits only a that-clause (otherwise "obvious"), and van de hand doen has a hand in English ("get it off one's hands"). Put the literal sense in brackets once where the lesson's joke needs it.
- had niet hoeven is "needn't have" (done and unneeded), hoefde niet te "didn't need to" (plain fact); say they are kept apart in English, never that "didn't have to" serves for both. A modal gives "needn't have braked", not "didn't need to brake".
- A note's example must be true English for its Dutch ("Ik begrijp het pas nu" is "I understand it only now", not "until now"; "Het lezen is leuk" is not "fun": leuk is "nice"), and a grammar claim (ordinals "take -e before a noun") is checked against the Dutch word before it is copied.
- A heading's sentence numbers list every sentence with the word (dagboek 7, 16, 19; achterhuis 10, 17, 19; dan 3, 5, 10, 20; rechts and links 20 to 23), and the expression list repeats them; one English word per Dutch noun (back annex everywhere).
- Do not add words the Dutch lacks ("UNESCO's" in ex2, "you hear" for klinken, "I'm sure"), and check the voices letters against the speakers (lesson 38 had Lotte's and Rik's lines 20 and 21 swapped).

## Rules added after week 7

- A note's sentence numbers and heading follow the dialogue only ("(sentence 12)", never "and the exercises"), and each note keeps the Dutch heading words of notes.it in the same place (note 13 is gij, 14 the -ke diminutive, never a new note such as "men"); a "Remember lesson N (sentences ...)" note lists the sentences of its own lesson, not those of lesson N.
- Translate the Dutch verb and tense: "kende het huis uit het hoofd" is "knew the house by heart", a Dutch present with future sense (Over hem praten we vanavond) is "we'll talk", and a past career (ik ben lerares geweest) is "I was a teacher"; add nothing the Dutch lacks (a "Max Havelaar" before "label", "quickly" for even).
- Two Dutch words never share one English word: handhavingsambtenaar is "enforcement officer" and handhaver "the officer"; begrip hebben voor is "appreciate" when begrijpen is "understand"; keurmerk is "label" everywhere. Use the English name of a historic figure (Charles V) and keep one verb for ergens achter staan ("stand behind") in the lines, notes and exercises.
- Natural English for an idiom line: "Dan maar zonder pak" is "Then it'll have to be without a suit"; "keken ook al vreemd" is "were already giving odd looks too"; "een maat groter" is "a size bigger". Never "looking strange".
- A revision table's paragraph must be true of every row and say where English differs (verb after a signal word, plain against official word, the one idiom with the same image); never "English letters keep this order" or "English keeps the stand" without a check.

## Rules added after week 8

- A note heading keeps the Dutch words only: "Of en als", "Updaten en geüpdatet", "Wiens en wier", never the Italian "e" or a headword in English ("Of and als"); a revision table's first column and its paragraph have no Italian word left (afrikaans, grazie / negazione become "Afrikaans, thank you / negation").
- A claim that English has or lacks an image or sense is checked: "to spar" means arguing (not a light exchange), English does say "raise / sound the alarm", and "English took the word from Dutch" only where true (trek, veld, landscape). Cut "English has no bell / no shoes here" and "not a rope".
- Natural English for a craving or a wish: trek in een stoel is "what I feel like most of all is a chair", never "I feel like a chair"; zich weinig aantrekken van is "care little about", not "take to heart very little"; lekker is "nice" or "tasty", never "lovely" for wine.
- A revision table's English column repeats the lesson's English word for word (Western Scheldt, "a coffee", "in later times"), and its paragraph is true of every row (not "which" for waarbij, not "a matter for Dutch alone" when the rows are different words).
- A false friend in a dialogue line (slim = clever) goes into the note of that sentence, and a note sentence list counts every line with the word (slijpen is in sentences 4 and 16).

## Rules added after week 9

- A Dutch title or object keeps its Dutch sense and the English title where you are sure: Lof der zotheid is "In Praise of Folly" in the line; velgen are "wheel rims" (never "alloy wheels"); a proverb that has an English one of the same sense gets it ("Honesty is the best policy" for Eerlijk duurt het langst).
- Do not write "the image is not the same" or "the animals change" unless you checked: a mountain is not an animal, "a fish out of water" is not vreemde eend in de bijt ("the odd one out"), and "boven water komen" needs no claim at all. Say what the English words are, once.
- Two Dutch idioms never share one English phrase: een slag in het water is "a washout", in het water vallen is "fall through" (never "washed out"); keep the same English in the lines, notes, exercises and the revision table.
- A Dutch present with future sense is English future ("Otherwise we'll saw it in two"); "try with an iron bar whether" becomes "try an iron bar to see if"; "tired of" and "tired from" are not the same (moe van zijn werk is "tired from his work").
- Revision paragraphs claim only what is true of every row: no "its verbs have no t or d", no "afloat or at the bottom", no repeated intro ("most are figurative" twice); a table's sense column repeats the English of the lessons.

## Rules added after week 10

- A revision table's English column repeats the lesson's English word for word (Unlike in Amsterdam, there are few old houses), and each table gets one true sentence under it; never "English says only for all four rows" when pas is "not until".
- A "Where" reference is the lesson that holds the note (op zwart zaad zitten is lesson 1, note 7, not 7), and a "(lesson N, note M)" in a note reads "as in lesson 22 (note 6)"; check each with grep on the working folder.
- Translate a quote's closing marks once (trump card."), and use one English verb per Dutch verb across lines and exercises (bellen is "phone" in every line; hartelijke groet "warm regards" against vriendelijke groet "kind regards").
- A passive in ex2 reads as a passive ("It gets closed at ten o'clock", not "is closed"); never a note claim that English "has no word" or "says by bike" for op de fiets without checking: it is "on the bike".
