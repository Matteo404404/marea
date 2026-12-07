# Dutch for English speakers, Foundation: adding the English side

The Dutch Foundation course (100 lessons, Netherlands Dutch, A1 → B2) was written for Italian
speakers: its only base is Italian. Your job is to ADD the English side to the existing lessons,
so that an English speaker gets a course made for them. It is an adaptation, not a translation
of the Italian: every note, sound point and culture paragraph is rethought for an English reader,
made from the Dutch. The Dutch and the Italian stay exactly as they are.

English and Dutch are close Germanic cousins: many words and structures agree (water, warm,
koffie, ik kom, the stress on the first syllable of the root), and an English reader trusts what
is the same. The real work is the contrasts English speakers trip on (below), and dropping
everything the Italian side says only for Italians.

## Read first, in this order

1. content/FORMAT.md (the lesson format).
2. The key content/nl/pronunciation.md, section "## For English speakers (English readers)".
   Learn its signs: sounds lines and notes quote sounds with exactly these (*stress*, ‣, a, a‣,
   eh, ay, ay‣, ë, i, ee, O, oh, oh‣, oo, œ, ü, ø, ehï, œï, ow, ï, eew, χ, sχ, y, w, ss, sh, ch,
   ng, ñ).
3. work/nl/it/writer.md and the plan work/nl/it/foundation.md (your lessons' blocks): what each
   lesson teaches and the grammar truths the course keeps exact.
4. The models: work/nl/en/foundation/001.txt and 002.txt. Same layout, same kind of notes, same
   English.
5. Every lesson already finished in work/nl/en/foundation/ (at least the two weeks before yours):
   reuse their English for the same Dutch words, point back to their notes, match their voice.
6. work/nl/en/shared.md: the shared lines already made neutral for every reader, and the lines
   that stay about Italy on purpose.

Each file work/nl/en/foundation/NNN.txt already holds the whole lesson with `bases: it en`;
`target/release/marea --check FILE` lists what the English side still lacks.

## What you add, and where

- `title.en:` right after `title.it:`. Revision lessons: "Revision".
- `en:` under every item of `dialogue:`, `ex1:` and `ex2:`, after the `it:` line and its
  `pron.it:` (before `refs:` where an item has one).
- `sounds.en:` right after the `sounds.it:` block, `notes.en:` after `notes.it:`, `culture.en:`
  after `culture.it:`, `aside.en:` after `aside.it:`, each with a blank line before it. Add each
  one exactly when the Italian has it.
- `pron.en:` and `numeral.pron.en:`: never by hand; the tool adds them (see "Figured
  pronunciation").
- Never touch `voices:`, `refs:`, `kind:`, the Dutch lines, the `[blanks]` or any `it` line.
  Free text is never hard-wrapped: each note, sounds point, culture paragraph and aside is one
  line.

## Translations (`en:`)

- Made from the Dutch, not from the Italian. Natural, contemporary English in the register of
  the Dutch. Spelling is British (colour, realise, neighbour, programme), as in all of Marea's
  English; words are ones British and American readers both understand. Where the two differ
  (a flat / an apartment, a mobile / a cell phone, chips / fries, crisps / chips, the
  pavement / the sidewalk, a queue / a line), the translation takes the British word and a note
  gives the American one once, in brackets.
- u, je / jij and jullie are all "you": English cannot show which. In the dialogue add nothing.
  In `ex2`, where the blank depends on the address (bent u / ben je, uw / je / jouw, jullie, an
  imperative with u), end the line with "(formal)", "(to a friend)" or "(to several people)".
  Nothing else goes in brackets after an `ex1` or `ex2` translation.
- The word-for-word sense goes in round brackets at most where the `it:` line has one, and only
  if English differs from the Dutch: "How are you (how goes it)?", "I like drinking coffee (I
  drink coffee gladly)". Brackets hold only that literal sense, in English: never a note, a
  grammar label, an explanation or a Dutch word. Never use square brackets in an `en:` line.
  Many Italian brackets exist only because Italian differs (een kopje koffie, "una tazzina
  caffè"): English "a cup of coffee" needs none.
- Place names in their English form: the Netherlands (never "Holland" for the country: Holland
  is two provinces, North and South Holland), The Hague (Den Haag), Flanders, Brussels,
  Antwerp, Ghent, Bruges, the North Sea, the Wadden Sea; Amsterdam, Rotterdam, Utrecht, Leiden,
  Delft, Groningen, Maastricht, Friesland, Limburg, Zeeland stay as they are. Italian places in
  their English form (Milan, Rome, Naples, Venice, Florence). Street names stay Dutch.
  Personal names stay as they are.
- A word keeps one translation in the dialogue, notes and exercises of a lesson, and two Dutch
  words never share one English word in a lesson.
- `ex2` `en:` is the full English sentence, a plain translation. It must settle the one answer
  of each blank: add the address hint above where the blank needs it.
- No Dutch words used as English words in English prose, beyond those English has with the
  same sense (a cookie, a boss, a yacht). Quoted Dutch words are examples.
- English quotation marks are "…".

## `sounds.en`

One to three points, the same Dutch sounds as `sounds.it` and in the same order, written for
English ears and quoting figures with the key's English signs (copy a word's figure from its
`pron.en` line, or run `python3 -I work/tools/figure_nl.py --base en --say "word"`). Compare
with English words, never Italian ones. What English speakers need:

- χ for g and ch, in the throat as in Scottish loch, never the g of go: goed χoot, graag χra‣χ,
  also at the end of a word; sch is sχ, never sk or sh (school sχoh‣l);
- long against short vowels, which change the meaning (man / maan, man / ma‣n; bed / beet);
  the short a is dark, never the a of cat; ‣ only in the stressed syllable;
- the vowels English lacks: ü (nu nü), œ (bus bœss), ø (deur dø‣r), the diphthong œï (huis
  hœïss), and ehï for ij / ei (mijn mehïn) kept apart from ay‣ (zee zay‣);
- oe is oo (goed χoot), ie is ee (ziet zeet), ou / au is ow (oud owt): Dutch letters an English
  reader reads wrongly;
- j is y (ja ya‣), never the j of jam; w is a soft v with the lower lip, never the rounded w of
  we (wat wat); v often half an f;
- b and d said p and t at the end of a word (heb hehp, goed χoot), where English keeps them
  voiced; p, t, k with no puff of air;
- the r always said, also after a vowel, where many English speakers drop it (vier vee‣r);
- -en said ë (maken *ma‣*kë); the weak words (een ën, de dë, het ët) like English a and the in
  a sentence; sounds joining across words (ik ben ig behn, op vakantie Op fa*kan*see).

## `notes.en`

Keep the Dutch points of `notes.it`, in the same order and with the same numbering where that
makes sense, but rethink each note for an English speaker:

- Drop or replace what is only about Italian: Italian articles and genders (il / lo / la, "senza
  maschile e femminile" compared with Italian), "come in italiano", "il nostro ...", Italian
  double consonants, Italian vowels, the Lei of courtesy compared with u (keep the u / je point,
  rewritten for English), the congiuntivo, Italian false friends (kamer / camera, firma, attento,
  tentamen / tentativo, slim / furbo as an Italian trap). Do not translate them.
- Italy in a note becomes Britain, Ireland, the United States... only when the point still holds
  and you are sure of it; otherwise rewrite the note without the comparison. A dropped note
  leaves no gap: renumber 1, 2, 3...
- Where Dutch and English agree, say so in a few words, so the learner trusts the likeness
  (ik kom = I come; the stress on the first syllable of the root; "Waar praat je over?" ends with
  its preposition, like "What are you talking about?"). Only where a learner would expect a
  difference: never as a filler after every note. Never invent a contrast; never state an
  English fact you are not sure of.
- Add what English speakers really get wrong, when the lesson's Dutch shows it (list below).
  A note comments only on words of its own lesson.
- "(lesson N)" names the lesson where the quoted Dutch first appears in a dialogue line: check
  it with `python3 -I work/tools/first_seen.py work/nl/en/foundation 'words'` before writing it.
  The Italian "(lezione N)" numbers are not reliable.
- Grammar terms in English: the perfect (ik heb gewerkt), the simple past (ik werkte), the past
  perfect (ik had gewerkt), the infinitive, the past participle, the auxiliary, separable verbs,
  the diminutive, de-words and het-words, the main clause, the subordinate clause.
- Notes never speak in the first person, never promise ("we will see it later", the Italian
  "lo vedremo più avanti": drop it), and never comment on the brief, the plan or your choices.

### English contrasts to use (when the lesson reaches them)

- Word order, verb second: in a main clause the finite verb is the second element; when
  something other than the subject comes first, the subject follows the verb: Morgen ga ik =
  tomorrow I go (never «Morgen ik ga»). English keeps this only in a few set patterns ("Here
  comes the bus").
- Verb last in a subordinate clause (after dat, omdat, als, toen, of, wanneer, die / dat as
  relatives): ik denk dat hij morgen komt = I think he's coming tomorrow.
- The infinitive or participle at the end: Ik wil morgen koffie drinken = I want to drink
  coffee tomorrow; Ik heb gisteren hard gewerkt = I worked hard yesterday. A modal takes a bare
  infinitive, as in English (I can come, ik kan komen), but at the end of the clause.
- No "do": Werk je hier? = Do you work here?; Ik werk niet = I don't work. Questions turn verb
  and subject round, and after je / jij the -t drops: werk je?, but werkt u?
- The present covers the English simple and continuous forms: ik werk = I work, I'm working;
  aan het + infinitive stresses the action: ik ben aan het koken = I'm (busy) cooking.
- al and sinds with the present, where English uses the present perfect: ik woon hier al twee
  jaar = I've been living here for two years.
- The perfect is the everyday past for a finished event, where English uses the simple past:
  gisteren heb ik gewerkt = yesterday I worked. It takes zijn for a change of place or state
  (ik ben gegaan, hij is gegroeid), where English always has "have"; hebben otherwise.
- de and het for one "the": two kinds of noun, de-words and het-words; every diminutive is a
  het-word and every plural takes de. Learn each noun with its article. A thing that is a
  de-word is hij in Dutch, but "it" in English: Waar is de fiets? Hij staat buiten = Where's the
  bike? It's outside.
- The adjective takes -e, except before a het-noun with een, geen or no article: een groot
  huis, het grote huis. English adjectives never change.
- geen for "not a", "no", "not any": ik heb geen auto = I haven't got a car; niet goes late in
  the sentence.
- u, je / jij, jullie for one "you": u to strangers, in shops and offices, to older people;
  je / jij to friends, family, colleagues, children; jullie for several people.
- er has no single English word: there (er is = there is), it after a preposition (erover =
  about it), of them with a number (ik heb er twee = I've got two (of them)).
- Separable verbs are like English phrasal verbs (ring up, get up), but the particle goes to the
  end of the main clause and joins the verb in a subordinate clause and the participle: ik bel
  je op, als ik je opbel, ik heb je opgebeld.
- The diminutive -je, -tje, -pje, -etje is everywhere, not only for small things: een kopje
  koffie, een biertje, een momentje; English has only a few (-let, -ie).
- graag has no English word: ik drink graag koffie = I like drinking coffee; ja, graag = yes,
  please.
- half drie is half past two, not half past three: Dutch counts towards the next hour, where
  British "half three" is 3.30.
- Numbers put the units first: eenentwintig = twenty-one (one-and-twenty).
- Days and months have no capital (maandag, januari); languages and nationalities have one, as
  in English (Engels, Nederlands).
- willen is "want", never "will": ik wil koffie = I want coffee; the future uses zullen or gaan
  (ik ga morgen werken = I'm going to work tomorrow).

### False friends for English speakers (checked; use them when the word comes)

| Dutch | means | not |
|---|---|---|
| eventueel | possibly, if need be | eventually (uiteindelijk) |
| actueel | current, topical | actual (werkelijk, eigenlijk) |
| brutaal | cheeky, rude | brutal (wreed) |
| slim | clever, smart | slim (slank) |
| raar | strange, odd | rare (zeldzaam) |
| ik wil | I want | I will (ik zal) |
| worden | to become, to get (and the passive: het wordt gedaan) | — |
| komen | to come | to become (worden) |
| ook | also, too | — (als is "if", "when", "as", "like", never "also") |
| door | through, by | a door (een deur) |
| de chef | the boss | a chef (een kok) |
| de room | cream | a room (een kamer) |
| de map | the folder | a map (een kaart) |
| de fabriek | the factory | fabric (de stof) |
| stout | naughty | stout, sturdy (dik, stevig) |
| de chips | crisps (British; American chips) | chips (patat, friet) |
| bellen | to ring, to phone | a bell (een bel) |

nu is now, as in English (nou is "well"); de bank is the bank and also the sofa; de prijs is
the price and the prize; de agenda is the diary as well as a meeting's agenda. Words English took
from Dutch (cookie, boss, yacht, skipper, landscape) and Dutch words taken from English (sorry,
weekend, oké, cool, laptop) agree: say so briefly when they come, with how Dutch says them if it
differs. Any other false friend you cite: be sure of both meanings, or leave it out.

## `culture.en` and `aside.en`

Adapted for an English-speaking reader, not word for word: the same facts about the Netherlands,
compared with Britain, Ireland or North America only where the comparison is true and useful.
English speakers live in many countries: never generalise about "the British" or "Americans"
beyond what you are sure of. Drop remarks centred on Italy ("the Italian espresso", "come da
noi"). Never invent a fact, a habit or a figure; when unsure, leave the comparison out.

## Revision lessons (7, 14, 21 ...)

`notes.en` is the English version of the Italian recap: same sections, same tables with the
same Dutch examples, English headings and an English meaning column; figures in the tables with
the key's English signs, copied from `pron.en` lines or from `--say`. Italian-only remarks go
or become the English point. A table always states, once, where Dutch differs from English (or
agrees where a learner would doubt it), and the claim fits every row.

## Figured pronunciation (`pron.en`)

Run `python3 -I work/tools/figure_nl.py --base en work/nl/en/foundation/NNN.txt --write` after
the English side is in. It adds `numeral.pron.en` and a `pron.en` after the `en:` of every item
that has a `pron.it`, and nowhere else: in lessons 1–28 the whole line, from lesson 29 exactly
the words its `pron.it` figures, so both lines show the same words. Never write or edit a
`pron.en` line by hand. If a `pron.it` or `pron.en` figure looks wrong to you (a stress, a
sound), or the two disagree on a sound, leave both lines and name the word in your report.
Known: in lessons 10, 13 and 22 a `pron.it` line lacks the line's last sentence (the `pron.en`
line is complete), and in lesson 59 the `pron.it` of "Zoet, altijd…" has words of another line:
leave them. Never convert an Italian figure quoted in `notes.it` by hand: take the English
figure from `pron.en` or `--say`.

## Commands you may run

- `target/release/marea --check work/nl/en/foundation/NNN.txt`: it must print only
  "ok, 1 lessons" (no problem, no `gap:` line).
- `python3 -I work/tools/figure_nl.py --base en work/nl/en/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_nl.py --base en --say "Dutch words"`
- `python3 -I work/tools/first_seen.py work/nl/en/foundation 'words'`
- grep and reading files.

Strict limits: edit only your own lesson files, and in them only the English lines. Never touch
src/, content/, work/tools/, this brief or any other file. Never run git or cargo. Never open any
PDF or reference course book.

## Review checklist (writer before finishing; reviewer after)

1. The Dutch, `voices:`, `refs:` and every `it` line are unchanged.
2. No Italian left in any English line (no Italian words, "as in Italian", Lei, Italian city
   names in Italian form), no Dutch used as English.
3. Every note was rethought for an English speaker: no Italian-only contrast left.
4. Every false-friend claim is true in both languages; every "agree" claim too; every "English
   has no X" checked (English has phrasal verbs, a few diminutives, inversion in set patterns).
5. Every "(lesson N)" is true: the quoted Dutch is in a dialogue line of lesson N, and not
   earlier (first_seen.py).
6. Every figure quoted in sounds.en, notes.en and tables is in the English signs (no è, I, u, èi,
   œi, au, sc or c of the Italian figure) and matches the `pron.en` lines or `--say`.
7. Address hints in ex2 wherever the blank needs them, nowhere else; ex2 English settles each
   blank.
8. English natural and correct, British spelling, no calques from the Italian.
9. Culture and aside: no invented facts; comparisons true.
10. `--check` prints only "ok, 1 lessons".

## Report

Briefly, per lesson: the checker output; the notes you dropped, replaced or added against
`notes.it` (one line each, with the reason); the false friends and English contrasts you used;
any figure that looked wrong; anything wrong on the Italian side (do not edit it); anything you
were unsure of (a fact, a translation, a figure). Mismatches between `voices:` and the speaker's
gender in the Dutch (een lerares, a feminine noun said of oneself) go on the first line.

## Rules carried over from the English side of French (fr/en, 2026-12-06 and 07)

These came out of the weekly reviews of English→French; each holds for Dutch.

Translations
- Translate what the Dutch says, adding nothing: no "so", "then", "up", "there", "still",
  "now" or "just" the Dutch lacks; the Dutch verb and tense, not what the situation suggests. A
  whole Dutch question stays one English question; a literal bracket goes inside the question,
  before its mark: "How are you (how goes it)?".
- One English word per Dutch word through dialogue, notes and exercises, and two Dutch words
  never share one; the dialogue line and the ex1 / ex2 line of the same Dutch use the same
  English. Reuse the English of earlier lessons for the same Dutch.
- An `ex2` translation keeps the structure of the Dutch blank: het is is "it's", er is "there
  is", never swapped.
- Translate the place the speaker means (Milaan is Milan) and the thing, not the word.
- Use a plain British phrase where one exists, with the American word once in brackets in a
  note (a mobile (a cell phone), the washing).
- An Italian line inside a Dutch dialogue (an Italian character speaking Italian) still needs
  its en: line.

Notes
- A note comments only on words of its own lesson, quoted exactly as the dialogue has them; if
  `notes.it` comments on a form that is not in the dialogue, write the English note on the real
  line and say so in the report.
- "(lesson N)" is the lesson of the exact quoted form (ben and bent can be two lessons): check
  each one with first_seen.py; a form seen only in an exercise is "the exercises of lesson N",
  one seen only in a revision "the lesson 14 revision".
- Never write "English has no X", "English does the same" or "as in English" without checking
  both words; if Dutch and English agree, say nothing or say so once where a learner would
  doubt it. Never claim a word is unrelated to an English one without checking.
- A false friend needs a real English word that looks the same and means something else; a
  dialogue word from the table gets its short note in that lesson, pointing back to the lesson
  that first explained it. Never invent one nobody would confuse.
- A sound note names the exact letters said and silent and quotes the figure of the sound said,
  copied from `--say`; no spelling remark (double letters are single in English too).
- A grammar claim fits every example it covers, and a revision table's English column
  translates its row, never a grammar remark; the rule goes in one true sentence under the
  table.
- If the Italian side states something false about the Dutch (a sound, a de / het, a form, a
  count), write the English side correctly and report it; never inherit it.
- Comparisons with English-speaking countries must be true, not inherited from the Italian
  side's comparison with Italy.
- If voices: says a speaker is a woman but the Dutch makes her a man (or the reverse), keep the
  English consistent with the Dutch and report it on the first line.

## Rules added after week 1

- Copy every figure quoted in sounds.en and notes.en letter for letter from the `pron.en` line
  (`*stroh‣p*wafëls`, not `*wa‣*fëls`); never add a length sign or stress that line lacks.
- A revision table's "(N)" is the lesson where the quoted word first stands in a dialogue line
  (groot is 6, grote 3; ver is 2): run first_seen.py on every word of the table.
- Drop a remark that only fits Italian (a subject pronoun is never dropped, a vowel "short",
  "a third of nouns"): English drops it too, or the claim is not checked. When unsure, cut it.
- A note explains an adjective ending, a plural or a gender only from words of its own lesson
  (een grote: the coffee, de koffie), and geen means "no" or "not any", never "takes the place
  of een" (it also stands before plurals).
- Dutch words that English took (koekje, cookie) get a one-clause note; the American word in
  brackets only for words English did not take from Dutch.

## Rules added after week 2

- Describe a sound only with the key's row for it (œï is "the œ gliding into a quick y", never "lips as for oo"); quote only words whose figure stands in the lesson's `pron.en` lines (houdt howt, not houden).
- Never state a statistic the Italian side gave without checking it (part-time "nearly half"): say "very common" or cut it.
- Explain a word order from the real Dutch: in "Een roze fiets steelt niemand" niemand is the subject, the object is fronted. A note that says "toch asks for agreement" must fit the line it comments on (toch maar is "anyway").
- A translation of "op" with a view is "over", not "a sea view" / "in" (it must still answer the question before it); an Italian remark on a Dutch word English shares (café) is rewritten for English, not translated.
- Revision tables: one English word per Dutch word even across a table (wonen "to live", leven "to be alive"), no "one" for een, and never a sentence like "de fiets is hij".

## Rules added after week 3

- A note never points forward ("lesson 19", "lesson 20 has more") or comments on a word or line that is not in its own lesson (jarig, weer, kennen); cut it.
- "(lesson N)" for a sound letter pair (ij, ei, ou) is the lesson of the first dialogue word with it (ij is 1, fijn); check with grep -w, not first_seen on a short string (uur, uw, nu match inside other words).
- Never say a rule is "as in English" unless it is true word for word (English keeps the verb next to "must", Dutch sends the second verb to the end; "hele" is not only before a noun that has no adjective); state the one real contrast.
- Never calque an Italian word into English prose (pasta gialla "yellow paste", barella "stretcher"); never keep a mass-noun or statistic claim the Italian gave (milk and bread take no "a", "more advice than prescriptions") unchecked.
- A revision table states, once under it, where Dutch differs from English (word order, one "you", "know", -de / -ste), and a position column fits its own example (ook after the verb, nog before the noun).

## Rules added after week 4

- Two Dutch verbs never share one English phrase: uitdoen is "turn off", uitzetten "switch off"; wat kosten is "what do ... cost" when hoeveel kosten is "how much"; dan is "then" (never "so"); vasthouden is "hold" in the dialogue, the notes and the exercises.
- Translate the Dutch tense and mood as it stands, adding no modal: "Nemen we de kat mee?" is "Are we taking the cat with us?", not "Shall we"; "en niet loslaten" is "and not let go"; naar buiten is "outside" (going out is uitgaan).
- A -t-drop example must show a verb that loses it (woon je, wil je, drink je); kun je does not. A "(lesson N)" never points at a later lesson, and a note quotes the exact dialogue form (want ik wil niet betalen, not "Ik wil niet betalen").
- Never write "English says the same", "has no X" or "does not change with the person" unchecked: English verbs do change (he wants), "going to" is not the same place as Dutch's final infinitive, and "can" is only informally permission.
- A sound note about split verbs or sounds not in the lesson's `pron.en` takes its figure from `--say` (*œït*doon, *may‣*naymë), and a revision paragraph is true sentence by sentence, with no calques ("the heart of this scene").

## Rules added after week 5

- Two Dutch words never share one English word, also across the lesson's exercises: geweest is "been", gegaan is "gone" or "went" (never "I've been to the bank" for naar de bank gegaan); mooi, leuk, lekker and heerlijk each keep their own word (mooi "beautiful", leuk "nice", lekker "lovely", as in lessons 1–11).
- A perfect with "all day" or "all evening" is the English simple past (he cooked all evening); "has cooked all evening" and "How has he got home?" are not English.
- A claim about when a verb takes zijn or hebben must be one you know: vergeten takes hebben and zijn both, so say so instead of inheriting a split from the Italian side. Never write that English "drops it" or "says" something about a Dutch pattern without checking (morgen is het zaterdag: state only the verb-second order).
- A note comments only on words of its own lesson, with the real sense of the line (iets is "anything" in a question); no remark that has no content for English (prepositions "take de or het"), no "as on the British sign", and no American word where British and American agree (fridge).
- A revision table keeps the Italian table's columns and rows (infinitive, jij, u), with English meanings; where a row's word is not in a dialogue, say nothing false about its lesson.

## Rules added after week 5 (coordinator)

- Rule "The perfect is the everyday past" applies to every dialogue line: a finished weekend, evening or trip is the English simple past (What did you do this weekend? I stayed at home. I tidied the kitchen), never "What have you done this weekend? I've stayed at home". Reviewers: check every en: line with a Dutch perfect against this.

## Rules added after week 6

- Never write that English "does the same", "keeps the verb in place" or "has the same split" without checking the exact sentence: jij takes was where English has "you were"; eigenlijk goes at the end of the Dutch clause, not mid-sentence like "actually"; a yes/no question (Gaat het regenen?) has the verb first, never "second".
- Add no modal or possessive the Dutch lacks: "Dan neemt u er twee" is "Then you take two of them" (not "you'll"), "met de vrienden" is "with the friends" (not "our"), "En uw beste" is "And your best" (not "yours is the best").
- vroeger is "in the old days", never "long ago"; a revision table or note says so everywhere it quotes vroeger.
- A sound note quotes a figure from `--say` and explains it (had is figured hat because final d is said t); never an unexplained figure that looks like the English word.
- A revision table's rule paragraph states once where Dutch differs from English (participle -ed against ge- + -t / -d; -er / -st on long adjectives; nog for "still" and "yet"), and the revision never speaks in the first person ("We end the week").

## Rules added after week 7

- Never let two Dutch words share one English word, also toen and dan: toen is "at that point" in a story (En toen? "And at that point?"), dan is "then"; lastig is "difficult" when zwaar is "hard"; goed is "good" (never "fine") in niet goed uit; lekker keeps "well" in ik voel me lekker.
- Add nothing the Dutch lacks: "it's sure to get", "there's no spot left" (not "there'll be"), "When I'm tired" in an ex that the note glosses as "when"; wel is "I do know", not "of course".
- A word that is plural in English takes "they" and "them" (bril: where are my glasses? Have you lost them?), and the note says so; never "it".
- A note quotes only a dialogue form of its lesson: gaan is last in "als we naar het strand gaan", but "dat het gaat regenen" ends in regenen, so it is no example; "Weet jij waar mijn tas is?" is not a dialogue line (waar: "Waar is die?", lesson 24).
- A revision table row carries no remark about itself ("filmpje is not in these lessons"); its heading lists only the lessons whose forms it quotes; claims such as "not 'I have cooked'" or "English drops the pronoun" are softened or cut unless checked.
- Add culture.en and aside.en wherever the Italian has them; the checker does not flag a missing culture.en.

## Rules added after week 8

- zou + willen is "would you be willing to", never "would you like to"; a Dutch present with al (al de hele middag, al jaren) is the English present perfect ("it's been cold all afternoon, for years"), and graag gedaan is "You're welcome (gladly done)".
- A note on a split verb says only what the Dutch line shows: in "het raam dicht willen doen" dicht stands before willen and doen is last, so it is not "whole"; quote an illustration from a dialogue line of the lesson (net: Die heb ik net uitgelaten, not an ex1 line; er is: Is er een douche?).
- Never put the Dutch order backwards: in "zul je mij ook missen" mij stands before the final missen; never write "zijn takes zijn", "it never stands for een", or "English says 'that' for all relatives" (who, which, or no pronoun).
- Two Dutch words never share one English word inside a lesson's exercises: zetten (put on) is not maken (make); lusten is "like", so graag takes "happy to" or "would like", never a second "like".
- A sound figure quoted for a long word comes from --say; if --say splits a syllable oddly (sollicitatie), quote the stressed syllable with its -tie from the word's own figure (*ta‣*tsee) and say so; an unstressed aa is a, not a short "a of cat".

## Rules added after week 9

- A preposition at the end is not "as in English" when the pronoun comes first: "Daar denk ik nooit aan" is "about that" split in two, English keeps "about that" together; "Waar denk je aan?" is the case that matches.
- Translate only what the Dutch has: "Er loopt een man" has no "past", "op een vrije dag ... rustig zijn" is "calm", not "take it easy", "ook al" keeps its "also", "met een kop koffie erbij" adds no "me", and "wel" is "I do believe", never "I'm sure".
- One English phrase per Dutch verb across dialogue, notes and exercises: afwassen is "wash up" everywhere (never "do the washing up"), zitten te is "sitting working" (no added "here"); "A crane came" for kwam, never "arrived".
- A fixed phrase for a sound or a place is checked: quote vastgezet from `--say` and name the right letter (the g of gezet, not a ch); gemeente is the municipality, the town hall is the gemeentehuis; a drop-in "te zien" row is "to be seen".
- A grammar note may not say English "puts to" or "does the same" unless it holds for the exact example ("allowed to smile" has to, "may I smile?" none); revision paragraphs avoid "densest" or other opinions the Dutch does not support.

## Rules added after week 10

- One English word per Dutch word, also for small words: als is "when" in all three of Door wie, als het museum dicht is / ook als / als hij slaapt, or "if" in all; echt is "really" (never "not at all"); mooi and goed as interjections keep "Good" and "All right" apart in a lesson.
- A result passive with zijn is "has been" in English (has been drained, has already been made); an ex2 line for a blank that needs wordt or is must not read as the other (A lot of reading is done here).
- Add nothing the Dutch lacks: "powered by", "and" between two Dutch clauses, "when" for als in a note that says "if"; an er-clause keeps "there came" in the dialogue and the exercise.
- "(lesson N)" of al "already" is the lesson of the first al of that sense (Het is al laat, 20), never the Italian number; a note never explains bureau, kantoor or dragen with a claim you have not checked ("only in compounds", "heavy").
- A revision table's rule paragraph states where Dutch differs from English once per table (wordt / is, the verbs after nadat, heb + two infinitives, years in hundreds), and its extra row is "new example", never a calque such as "completion".

## Rules added after week 11

- A present tense stays present: "then I see the sea", "Then I also leave at five", "I'm taking two of them"; no "I'll" for the Dutch present, and no "I do think", "and" or "for a moment" the Dutch lacks (wel with is is "indeed", not an added clause).
- One English word per Dutch word across the lesson, also small ones: bij ons "with us" and voor ons "for us"; a verb never swaps (staan, pakken, meenemen each keep their own English), and the same Dutch thing keeps one word (the file is a "traffic jam" everywhere).
- toch in a question is "surely", not "after all"; tegenwind is "headwind" in the dialogue, notes and table; an ex2 blank settles the number (geen lot is "a lottery ticket", not "any lottery tickets").
- A revision paragraph's grammar claim fits its example sentence: "the same last word" and "English puts would and if in the same places" were false (Dutch inverts: zou ik, had ik; English does not); state the real contrast in one sentence.
- Never state an unchecked fact in culture.en (the bikes of the NK "are all the same"); no claim that English "says" or "needs" a form unless the exact sentence shows it ("Had I known that!" is not everyday English).

## Rules added after week 12

- A Dutch present stays present, also for hij zal / wordt / vieren-type future sense: "Then I buy a bigger cake", "Then we rent a hall", "it becomes a borrel", "it gets cosy"; no "I'll" or "we'll" unless the Dutch has zullen.
- Add nothing the Dutch lacks ("a bit" in "That seems a bit strong", "right" in "right in the middle", "and" between two clauses); translate er ("there") and lang geleden faithfully, and render an idiom like dat lijkt me sterk by its sense ("seems unlikely to me").
- A passive exercise line must show the passive: Er wordt veel gewerkt is "A lot of work is being done", never "There's a lot of work"; als is "if" or "when" in every line of one lesson.
- Translate a Dutch festival word the line explains (pakjesavond is "parcel evening"), and use "cookie" for koekje as the course does (kruidenkoekjes "spiced cookies").
- A "(lesson N)" in a revision table is the lesson of the exact form (Gaat u zitten is 50, not 78); a note never invents a false friend (veilig / sure) or says English "does the same" without checking, and a table paragraph states the real contrast.

## Rules added after week 12 (coordinator: overrides the tense rules of weeks 11 and 12)

- The English is natural English first, as in lessons 1–2. A Dutch present with a future sense ("Dan koop ik een grotere taart", "Het wordt gezellig") is the English future: "Then I'll buy a bigger cake", "It'll be cosy"; "Then I buy", "it becomes", "we hold the party" are not what an English speaker says. Keep the Dutch present only where English also uses the present (timetables, "I leave tomorrow" with a fixed plan).
- Where the natural English hides the Dutch construction the lesson teaches, add the literal rendering in brackets once: "Then it'll be a borrel (then it becomes a borrel)". Never make the main line literal to show a grammar point.
- "One English word per Dutch word" is a preference, never a reason for unidiomatic English (vieren een feest is "have a party", komen er nooit is "never go there").

## Rules added after week 13

- Write idiom, not a calque of the Dutch frame: "Dat kan zo niet" is "That won't do", "Het overleg staat op het punt te beginnen" is "about to start (is on the point of starting)", "goud waard" is "worth her weight in gold", "de meneer" is "the man", "de bedoeling van het overleg" is "the idea behind the meeting".
- Use words British and American readers both know: "a piece of cake", never "a doddle". "Hereby" for hierbij and "kind regards" for the letter closing, in the dialogue, exercises and tables alike.
- zoet of water is "fresh" (zoet water is "fresh water"); a Dutch indicative after alsof is the English subjunctive ("as if the dike were a park").
- An ex2 line never gives the answer in the Dutch word: "say "je" to everyone" for a [je] blank becomes "address everyone informally".
- A revision table keeps no Italian words ("in fondo", "vicino al participio"); a note never explains a word the lesson does not have (zich vervelen).

## Rules added after week 14

- A false-friend dialogue keeps the confusion alive in English: when a speaker mistakes raar for "rare", write "raar" and "rare" (never "strange" twice), and let slank be "slim" and slim "clever" in the dialogue, notes and revision alike.
- A revision table's English column holds an English tense or form that fits every example (nooit with the perfect is "I've never thought of that", not the simple past); never write that the Dutch object becomes the English subject, and never "agree with English" for the imperfect: the Dutch label is "simple past".
- A revision list keeps every row of the Italian list that holds for English (afsluiten), and drops only the Italian-only ones (prima, duur).
- Never claim two spellings "share a sound" (yacht is not yaχt in English) or that a landmark is a cathedral without checking (the Dom is a tower; its church is no longer the cathedral).
- A false-friend or table note for a dialogue word English also has (folder: leaflet, the computer kind is a map) is added where the word first stands.

## Rules added after week 15

- als and ook als keep one word through a lesson ("if" in Als je ... mist, Ook als Nederlanders ..., the exercises); never "when" in one line and "if" in another.
- A Dutch present with a future sense is the English future in the dialogue, the exercises and the aside alike (morgen neem je les 52 is "tomorrow you'll take"); a present with nu is "you're reading", not "you read".
- nog before a number is "more" or "another" (nog negenenveertig dagen is "forty-nine more days"), never "still"; British English says "last but one" or "penultimate", never "second-to-last".
- A split-phrase note says exactly where the particle or preposition stands: in "als je er ... tijd voor maakt" voor stays before the final verb, it is not at the end of the clause.
