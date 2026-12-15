# Vietnamese for English speakers, Foundation: adding the English side

The Vietnamese Foundation course (100 lessons, northern Vietnamese as Hanoi speaks it, A1 → B2)
was written for Spanish speakers: its only base is Spanish. Your job is to ADD the English side
to the existing lessons, so that an English speaker gets a course made for them. It is an
adaptation, not a translation of the Spanish: every note, sound point and culture paragraph is
rethought for an English reader, made from the Vietnamese. The Vietnamese and the Spanish stay
exactly as they are.

English and Vietnamese share more than an English speaker expects: the basic order subject +
verb + object (Tôi uống trà = I drink tea), no grammatical gender, prepositions before the noun
(ở Hà Nội = in Hanoi). The real work is what English speakers trip on: the tones, the address
words that replace "you" and "I", classifiers, verbs and nouns that never change form, the
describing word after the noun. And dropping everything the Spanish side says only for
Spaniards (tú / usted, Spanish vowels and letters, Spanish false friends).

## Read first, in this order

1. content/FORMAT.md (the lesson format).
2. The key content/vi/pronunciation.md, section "## For English speakers (English readers)".
   Learn its signs: sounds lines and notes quote sounds with exactly these: the arrows → ↑ ✓ ↓
   and the two rows; a, ă, eh, ay, ee, O, oh, ơ, oo, ư, eeơ, ooơ, ươ; ï and w closing a
   vowel, ow for ao; b, k, kw, ch, z, d, g, h, χ, l, m, n, ñ, ng, f, s, t, tʰ, v, p.
3. work/vi/es/writer.md and the plan work/vi/es/foundation.md (your lessons' blocks): what each
   lesson teaches and the rules the course keeps exact (tone names, northern words, address).
4. The models: work/vi/en/foundation/001.txt and 002.txt. Same layout, same kind of notes, same
   English.
5. Every lesson already finished in work/vi/en/foundation/ (at least the two weeks before yours):
   reuse their English for the same Vietnamese words, point back to their notes, match their
   voice.
6. work/vi/en/shared.md: the shared lines already made neutral for every reader, and the lines
   that stay about Spain on purpose.

Each file work/vi/en/foundation/NNN.txt already holds the whole lesson with `bases: es en`;
`target/release/marea --check FILE` lists what the English side still lacks.

## What you add, and where

- `title.en:` right after `title.es:`: the English of the Vietnamese title (`title:`), never a new
  title. Revision lessons: "Revision".
- `en:` under every item of `dialogue:`, `ex1:` and `ex2:`, after the `es:` line and its
  `pron.es:` (before `refs:` where an item has one).
- `sounds.en:` right after the `sounds.es:` block, `notes.en:` after `notes.es:`, `culture.en:`
  after `culture.es:`, `aside.en:` after `aside.es:`, each with a blank line before it. Add each
  one exactly when the Spanish has it (the checker does not flag a missing culture.en or
  aside.en).
- `pron.en:` and `numeral.pron.en:`: never by hand; the tool adds them in lessons 1–14 (see
  "Figured pronunciation").
- Never touch `voices:`, `refs:`, `kind:`, the Vietnamese lines, the `[blanks]` or any `es` line.
  Free text is never hard-wrapped: each note, sounds point, culture paragraph and aside is one
  line.

## Translations (`en:`)

- Made from the Vietnamese, not from the Spanish. Natural, contemporary English in the register
  of the Vietnamese. Spelling is British (colour, realise, neighbour, programme), as in all of
  Marea's English; words are ones British and American readers both understand. Where the two
  differ (a flat / an apartment, a mobile / a cell phone, the pavement / the sidewalk, trousers /
  pants, petrol / gas, a queue / a line), the translation takes the British word and a note gives
  the American one once, in brackets.
- Address words. Vietnamese has no single "you" and "I": the speakers use kinship words (ông,
  bà, bác, chú, cô, anh, chị, em, cháu, con) or tôi, bạn, mình. Translate them as English says it:
  "you", "I", "me", "he", "she". Use "sir", "miss" or "madam" only where English would really say
  it to a stranger (lessons 1–2: Good morning, sir!), and a title before a name as English does
  (ông Nam = Mr Nam, bà Lan = Mrs Lan; anh Minh, chị Hoa = Minh, Hoa). Never "older brother",
  "aunt" or "uncle" for a word used as "you". A kinship word used for the relation itself is the
  relation: bố = Dad, mẹ = Mum, anh trai = (my) elder brother, ông bà = grandparents.
- In `ex2`, where the blank is an address word (ông, bà, bác, chú, cô, anh, chị, em, cháu, con,
  tôi, mình…) or depends on one, the English must settle it: use the English the lesson already
  gives (sir, miss, Mr Nam) or end the line with one bracket naming the person spoken to or the
  speaker: "(to an older man)", "(to a young woman)", "(to a younger person)", "(to a friend of
  the same age)", "(a child to its mother)". The hint must fit one word only: if two words could
  fit, name the relation the dialogue gives. Nothing else goes in brackets after an `ex1` or `ex2`
  translation.
- Time: Vietnamese verbs never change. Use the English tense the situation needs: Vâng, tôi chờ
  ông is "Yes, I'll wait for you"; Anh ăn sáng chưa? is "Have you had breakfast?"; a story told
  of yesterday is the English past. Where the Vietnamese has đã, đang, sẽ, rồi, chưa, vừa or sắp,
  the English shows it (had, -ing, will, already, not yet, just, about to).
- The word-for-word sense goes in round brackets at most where the `es:` line has one, and only
  if English differs from the Vietnamese: "Who are you looking for (miss look-for who)?",
  "This is orange juice (this is water orange)". Keep it where it shows how Vietnamese builds the
  sentence (the question word in place, the title as "you", no tense, a classifier, the
  describing word after the noun); drop it where the English is the same word for word. It goes
  inside the question or exclamation, before its mark. Brackets hold only that literal sense, in
  English: never a note, a grammar label or a Vietnamese word. Never use square brackets in an
  `en:` line (some es lines do).
- Place names: Hanoi, Ho Chi Minh City (Saigon where the text says Sài Gòn), Hue, Da Nang, Hai
  Phong, Ha Long Bay, Hoi An, Sa Pa, the Mekong Delta, the Red River, West Lake (Hồ Tây), Hoan
  Kiem Lake, the Old Quarter (phố cổ). Other places, streets and lanes keep their Vietnamese
  spelling with its marks (phố Hàng Bông, ngõ 12). Personal names keep their marks (Hương, Tư).
  Dishes keep their Vietnamese names and marks (phở, bún chả, bánh mì, nem rán), with their
  English sense in a note the first time.
- A word keeps one translation in the dialogue, notes and exercises of a lesson, and two
  Vietnamese words never share one English word in a lesson.
- `ex2` `en:` is the full English sentence, a plain translation. It must settle the one answer of
  each blank.
- No Vietnamese words used as English words in English prose, beyond names of things English has
  no word for (phở, áo dài, Tết, đàn bầu), each explained once. Quoted Vietnamese words are
  examples.
- English quotation marks are "…". No ¿ or ¡ in any English line: the gate rejects them.

## `sounds.en`

One to three points, the same Vietnamese sounds and tones as `sounds.es` and in the same order,
written for English ears and quoting figures with the key's English signs (copy a word's figure
from its `pron.en` line, or run `python3 -I work/tools/figure_vi.py --base en --say "word"`).
Compare with English words, never Spanish ones. What English speakers need:

- the tone is part of the word: ma, mà, má, mả, mã, mạ are six words. English uses pitch for the
  whole sentence (the rise of a question, surprise, the fall at the end); in Vietnamese a rising
  sắc ↑ is not a question and a falling huyền is not the end of a statement; a question keeps the
  tones of its words. The row tells high from low (→ and ✓ appear on both);
- no word stress: every syllable has the same weight and a full vowel, where English makes one
  syllable loud and swallows the others ("uh");
- the vowels English lacks: ư (say oo with the lips spread), ơ (close to British bird with no r;
  â is the same, shorter), ă (a cut short); ê is ay and ô is oh held still, where English slides
  (day, go); o is the open O, e is eh; a is the a of father, never the a of cat;
- consonants read wrongly: d, gi and r are z (in the north), đ is d; x is s; ph is f; th is tʰ,
  a t with a puff of air, never the th of think, while t, k (c, k, q), ch and tr have no puff;
  kh is χ, as in Scottish loch; g is soft; nh (ñ) and ng also start words (ngon → ngOn→);
- the ends of syllables: p, t, k (written p, t, c, ch) are closed and not released; after o, ô,
  u the final ng and k close the lips (không, học); anh and ach are aïñ, aïk; inh, ich are eeñ,
  eek;
- syllables are not linked: cảm ơn is cảm + ơn, never "ca-mơn".

## `notes.en`

Keep the Vietnamese points of `notes.es`, in the same order and with the same numbering where
that makes sense, but rethink each note for an English speaker:

- Drop or replace what is only about Spanish: the tú / usted mapping (ông = "usted, señor"),
  Spanish vowels and letters as reference (the e of perro, the j of jamón, the ñ of niño as a
  Spanish letter), ser / estar, Spanish articles and gender, Spanish false friends, "como en
  español". Do not translate them.
- Spain in a note becomes Britain, Ireland, the United States... only when the point still holds
  and you are sure of it; otherwise rewrite the note without the comparison. A dropped note
  leaves no gap: renumber 1, 2, 3...
- Where Vietnamese and English agree, say so in a few words, where a learner would expect a
  difference (Tôi uống trà = I drink tea; luôn before the verb, as "always" is). Never as a
  filler after every note; never invent a contrast; never state an English fact you are not sure
  of.
- Add what English speakers really get wrong, when the lesson's Vietnamese shows it (list
  below). A note comments only on words of its own lesson.
- "(lesson N)" names the lesson where the quoted Vietnamese first appears in a dialogue line:
  check it with `python3 -I work/tools/first_seen.py work/vi/en/foundation 'words'` before
  writing it (for a short word, grep -w the dialogue lines). The Spanish "(lección N)" numbers
  are not reliable, and a note never points forward ("lo veremos", "we will see it in lesson
  20"): drop the promise.
- Tone names: no mark = ngang, à huyền, á sắc, ả hỏi, ã ngã, ạ nặng; check every tone you name
  against the mark of the word (là and trà are huyền, rộng and học are nặng, cũng is ngã).
- Grammar terms in English: the tone names above, address words (kinship terms), classifiers,
  time words (đã, đang, sẽ, rồi, chưa, vừa, sắp), final particles (ạ, nhé, nhỉ, à, đi),
  the question frames có … không? and … chưa?, Sino-Vietnamese words.
- Notes never speak in the first person, never promise, and never comment on the brief, the plan
  or your choices.

### English contrasts to use (when the lesson reaches them)

- No forms to learn: a verb never changes for the person or the time (tôi đi, anh ấy đi = I go,
  he goes; hôm qua tôi đi = yesterday I went); time comes from the context or from đã (past,
  often left out when the time is clear), đang (in progress, like -ing), sẽ (future), rồi
  (already, done), chưa (not yet; in a question "yet?"), vừa / mới (just), sắp (about to). A noun
  never changes for the plural (một con mèo, hai con mèo = one cat, two cats); những and các mark
  a plural when it matters.
- No "a" or "the": một is "one", said where the number counts; này (this), ấy, đó (that, the one
  we spoke of) do much of the work of "the".
- Classifiers: after a number or before này, ấy, kia a noun usually takes a classifier: hai con
  mèo (two cats), một cái bàn (a table), ba quyển sách (three books). English has the idea only
  for some nouns ("two cups of tea", "a piece of paper", "a pair of shoes"). Learn each noun with
  its classifier: con for animals (and some things: con dao, con đường), cái for most objects,
  quyển or cuốn for books, chiếc for vehicles and single items, tờ for sheets and newspapers,
  quả for fruit (northern).
- Address words: the kinship word goes by age and relation (ông, bà, bác, chú, cô, anh, chị, em,
  cháu, con), and the speaker calls themselves by the matching word (cháu to bác, em to anh, con
  to mẹ), or says tôi (neutral, polite with strangers); with ấy they mean "he", "she" (anh ấy,
  chị ấy); friends of the same age say bạn / mình or cậu / tớ, and only close friends mày / tao.
  English has one "you" and one "I" for all of it. nó is "it"; for a person it is "he, she" only
  for a child, a younger relative or a close friend in familiar talk, or with contempt.
- Politeness words with no English word: ạ (respect to someone older, at the end), vâng and dạ
  (a polite "yes"), thưa (formal address), nhé (a softener, "OK?"), nhỉ ("isn't it?"), à / hả
  (surprise), đi (urging: "go on").
- The describing word comes after the noun: nhà to (a big house), cà phê sữa (coffee with milk),
  áo dài đỏ (a red áo dài); the owner too: nhà tôi (my house), bạn của anh ấy (his friend).
- An adjective needs no "is": Tôi mệt = I'm tired, Nhà này đẹp = this house is beautiful; là only
  links two nouns (Tôi là người Anh = I'm English, "I am person England"). «Tôi là mệt» is wrong.
- Questions keep the order of the statement, the question word where the answer goes (Cô tìm
  ai? Anh đi đâu?); yes-or-no questions use có … không? (Cô có mệt không?) or … chưa?, and are
  often answered by repeating the verb or adjective (Có. Mệt. Chưa.) rather than "yes" or "no".
- không before the verb is "not", with no "do": Tôi không biết = I don't know; đừng is "don't!"
  in a command; chưa is "not yet".
- Comparing: the adjective + hơn (đắt hơn = more expensive, dearer), + nhất (đẹp nhất = the most
  beautiful), bằng (as … as).
- Numbers: mười một (11), hai mươi (20), hai mươi mốt (21), hai mươi tư (24), mười lăm (15),
  một trăm linh năm (105; lẻ in the south), nghìn for a thousand in the north (ngàn in the
  south). Dates put the day first, as British English does (ngày mười tháng mười một = 10
  November); the days are numbered (thứ hai, "the second", is Monday; chủ nhật is Sunday). Time:
  hai giờ rưỡi = half past two; ba giờ kém mười lăm = a quarter to three.
- Chào is hello and goodbye at any hour; Ăn cơm chưa? (have you eaten?) is a greeting more than a
  question, like "How are you?".

### Words that look like English or French (checked; use them when the word comes)

| Vietnamese | means | not |
|---|---|---|
| Anh, tiếng Anh, người Anh | England or Britain, English, an English person | anh, "elder brother", "you" to a man a little older |
| bạn | friend, and "you" to someone of your age | — |
| pin | battery (from French pile) | a pin (cái ghim) |
| xăng | petrol (American: gas) | — |
| ô tô | car (from French auto) | — |
| ô (northern) | umbrella | — |
| phô mai | cheese (from French fromage) | — |
| áo sơ mi | shirt (from French chemise) | — |

Many everyday words came from French and are easy to recognise once heard: cà phê, bia, sô cô
la, ga (station), ban công: say so briefly when they come, with how Vietnamese says them. Any
other look-alike you cite: be sure of both meanings, or leave it out.

## `culture.en` and `aside.en`

Adapted for an English-speaking reader, not word for word: the same facts about Vietnam,
compared with Britain, Ireland or North America only where the comparison is true and useful.
English speakers live in many countries: never generalise about "the British" or "Americans"
beyond what you are sure of. Drop remarks centred on Spain ("como en España", the Spanish
siesta). Never invent a fact, a habit or a figure; when unsure, leave the comparison out.

## Revision lessons (7, 14, 21 ...)

`notes.en` is the English version of the Spanish recap: same sections, same tables with the
same Vietnamese examples (tones with their arrows and rows, address words by age, classifiers,
numbers, time words), English headings and an English meaning column; figures in the tables
with the key's English signs, copied from `pron.en` lines or from `--say` (lesson 7's Spanish
table has two wrong figures: followups.md). Spanish-only remarks go or become the English point.
A table states, once, where Vietnamese differs from English (or agrees where a learner would
doubt it), and the claim fits every row.

## Figured pronunciation (`pron.en`)

Run `python3 -I work/tools/figure_vi.py --base en work/vi/en/foundation/NNN.txt --write` after
the English side is in. In lessons 1–14 it adds `numeral.pron.en` and a `pron.en` after the
`en:` of every item that has a `pron.es`, and nowhere else: each is the `pron.es` line converted
to the English signs, so it shows the same words and keeps any hand correction of the Spanish
line. It only adds missing lines. Never write or edit a `pron.en` line by hand. If a figure
looks wrong to you (an arrow, a sound), leave both lines and name the word in your report.
Reading a Spanish figure quoted in `notes.es`: è = eh, e = ay, i = ee (ï after a vowel), ò = O,
o = oh, u = oo (w for the glide before a vowel and after a vowel), au = ow, c and qu = k, j = χ,
th = tʰ, iơ = eeơ, uơ = ooơ; but never convert one by hand: take the English figure from
`pron.en` or `--say`. From lesson 15 there is no 🔈 line; a sound quoted in sounds.en or notes.en
then takes its figure from `--say`.

## Commands you may run

- `target/release/marea --check work/vi/en/foundation/NNN.txt`: it must print only
  "ok, 1 lessons" (no problem, no `gap:` line).
- `python3 -I work/tools/figure_vi.py --base en work/vi/en/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_vi.py --base en --say "Vietnamese words"`
- `python3 -I work/tools/first_seen.py work/vi/en/foundation 'words'`
- grep and reading files.

Strict limits: edit only your own lesson files, and in them only the English lines. Never touch
src/, content/, work/tools/, this brief or any other file. Never run git or cargo. Never open any
PDF or reference course book.

## Review checklist (writer before finishing; reviewer after)

1. The Vietnamese, `voices:`, `refs:` and every `es` line are unchanged.
2. No Spanish left in any English line (no Spanish words, señor / señorita, usted, ¿ ¡, "as in
   Spanish", Spanish place names such as Hanói), no Vietnamese used as English.
3. Every note was rethought for an English speaker: no Spanish-only contrast left.
4. Every look-alike and "agree" claim is true in both languages; every "English has no X"
   checked (English has measure words such as "a cup of", the -ing form, "always" before the
   verb).
5. Every "(lesson N)" is true: the quoted Vietnamese is in a dialogue line of lesson N, and not
   earlier (first_seen.py); no forward reference.
6. Every tone named matches the mark; every figure quoted in sounds.en, notes.en and tables is in
   the English signs (no plain e, è, i, ò, o, u, c, j or th of the Spanish figure) and matches the
   `pron.en` lines or `--say`.
7. Address hints in ex2 wherever the blank needs them, nowhere else; ex2 English settles each
   blank.
8. English natural and correct, British spelling, no calques from the Spanish.
9. Culture and aside: no invented facts; comparisons true.
10. `--check` prints only "ok, 1 lessons".

## Report

Briefly, per lesson: the checker output; the notes you dropped, replaced or added against
`notes.es` (one line each, with the reason); the contrasts and look-alikes you used; any figure
that looked wrong; anything wrong on the Spanish or Vietnamese side (do not edit it); anything you
were unsure of (a fact, a translation, a figure). Mismatches between `voices:` and the speaker's
gender in the Vietnamese (an address word or a self-description that makes the speaker a man or a
woman) go on the first line.

## Rules carried over from the earlier English sides (fr/en, nl/en, 2026-12-06 to 08)

These came out of the weekly reviews of English→French and English→Dutch; each holds here.

Translations
- Translate what the Vietnamese says, adding nothing: no "so", "then", "just", "still", "now",
  "really", "always", no modal and no possessive the Vietnamese lacks. A whole Vietnamese
  question stays one English question.
- The English is natural English first: the tense English needs for the situation (a plan is
  "I'll", a finished event the past, "yet" and "for … now" the present perfect), never "Then I
  go" for a future. Where natural English hides the construction the lesson teaches, the literal
  rendering goes in brackets once (where the es line has a bracket); never make the main line
  literal to show a grammar point.
- One English word per Vietnamese word through dialogue, notes, exercises and revision tables,
  and two Vietnamese words never share one English word; the dialogue line and the ex1 / ex2
  line of the same Vietnamese use the same English; reuse the English of earlier lessons. A
  preference, never a reason for unidiomatic English.
- An `ex2` translation keeps the structure of the Vietnamese blank (đây là is "this is", có is
  "there is" or "have" as the line means), and never gives the answer away in a Vietnamese word.
- Write idiom, not a calque: a set phrase gets its English equivalent; use words British and
  American readers both know, with the American word once in brackets in a note.
- Never calque the Spanish into English. Watch for Spanish words (señor, señorita, barrio, pueblo,
  plaza, paseo), Spanish structures ("I have twenty years", "since two years", "take a coffee",
  "make a question", "the people is") and Spanish false friends that slip into English
  ("actually" for actualmente: currently; "eventually" for eventualmente: possibly; "sensible"
  for sensible: sensitive; "assist" for asistir: attend; "library" for librería: bookshop;
  "parents" for parientes: relatives; "discuss" for discutir: argue; "embarrassed" for
  embarazada: pregnant; "carpet" for carpeta: folder; "realise" for realizar: carry out).
  Translate from the Vietnamese and the trap disappears.
- A word that is plural in English takes "they" and "them" (glasses, trousers).
- A line said in another language inside the Vietnamese dialogue still needs its en: line.

Notes
- A note comments only on words of its own lesson, quoted exactly as the dialogue has them; if
  `notes.es` comments on a form that is not in the dialogue, write the English note on the real
  line and say so in the report.
- "(lesson N)" is the lesson of the exact quoted form: check each one with first_seen.py; a form
  seen only in an exercise is "the exercises of lesson N", one seen only in a revision "the
  lesson 14 revision".
- Never write "English has no X", "English does the same" or "as in English" without checking
  both words; if Vietnamese and English agree, say nothing or say so once where a learner would
  doubt it. Never claim a word is or is not related to an English one without checking.
- A look-alike needs a real English word that looks the same and means something else; never
  invent one nobody would confuse.
- A sound note names the exact letters said and silent and quotes the figure of the sound said,
  copied from `--say`; no spelling remark.
- A grammar claim fits every example it covers, and a revision table's English column translates
  its row, never a grammar remark; the rule goes in one true sentence under the table.
- If the Spanish side states something false about the Vietnamese (a tone, a sound, a word, a
  count, a reference), write the English side correctly and report it; never inherit it.
- Comparisons with English-speaking countries must be true, not inherited from the Spanish
  side's comparison with Spain; never state a statistic the Spanish side gives without checking
  it.
- If `voices:` says a speaker is a woman but the Vietnamese makes her a man (or the reverse),
  keep the English consistent with the Vietnamese and report it on the first line; never let a
  voices letter decide a pronoun the text contradicts.
- Never retitle a lesson: title.en is the English of `title:`.
- Never strip the other language a lesson is about: where a Vietnamese line quotes Spanish or a
  Spanish character speaks (Foundation 4, 20, 25; see shared.md), keep the Spanish the line
  quotes, explain it for the English reader, and write it without ¿ or ¡.

## Rules added after week 1 (lessons 3–7)

- Never quote a Vietnamese form in a note that the lesson's dialogue does not have (ông ấy in lesson 5 is first in a dialogue in lesson 15); name only the form of the lesson, such as cô ấy.
- Spanish-only sound contrasts stay out: "never a b" for v, "the h is not silent". Say what the sound is (the v of very) and compare with English only where English speakers really err.
- Do not carry "the adjective never changes for gender or number" into English: English adjectives do not change either. The point for English readers is that là is not put before an adjective (Tôi là mệt is wrong).
- Do not repeat a Spanish claim the dialogue does not support (the lake being Hoan Kiem, the motorbike sleeping "every night"); say only what the lines say.
- The same Vietnamese greeting keeps the same English across lessons (Chào cô! = Good morning, miss! in lessons 1–7), and an address word that closes a question (…, ông?) is translated ("sir") with its literal in the bracket.

## Rules added after week 2 (lessons 8–14)

- A literal bracket repeats the Vietnamese words only: "(you have like phở no)", never "like it" or "stall of it"; it goes inside the sentence, before its ? or !, even when it covers two sentences.
- Do not stack "Shall we … , OK?": nhé already asks, so "Let's go out, OK?". Keep each set phrase to its sense: chúc đi vui vẻ is "Have a good trip", not "Have a nice day".
- "(lesson N)" is the first dialogue line: vâng is lesson 1 (lesson 5 only explains it), cũng is lesson 4, not 6 as in notes.es. Revision tables quote only forms the dialogues of lessons 1–13 have (ông ấy is first in lesson 15).
- Sound notes name the sign and its English figure (final nh is ï + ñ, ươ is ư gliding into ơ), never a spelling remark or an unchecked "softer"; a nặng tone is "the nặng tone", not "one is nặng".
- Keep the order of the file: aside.en goes after aside.es. A twist line names the speaker the dialogue gives (voices m: "he"), and a revision intro says "address by age", not between siblings.

## Rules added after week 3 (lessons 15–21)

- Add nothing the Vietnamese lacks: no "everything", "just", "can see", "and" between ex2 clauses ("wants them finished", not "wants everything done"). Two Vietnamese words never share one English word: buồn quá is "how sad" (tiếc quá is "what a pity"), tin is "word" where nhắn is "message", and đóng and diễn get different English in the text and in the brackets.
- A literal bracket goes before the final ? or !, holds the Vietnamese words only, and has no ?, ! or "eh" of its own: "Is he really that good (good really)?", "I hate slow clocks (I hate clock slow)!". Drop nhỉ in a musing line ("What time is it already, I wonder?"), keep "isn't it" for agreement.
- A lesson-19-style measure word keeps one English word through dialogue, exercises and culture (cốc is "cup" throughout, never "glass" in one place); a title never carries a bare Vietnamese address word ("I'm sorry!", not "Sorry, chị!").
- A note quotes the form the dialogue has (uống ba cốc rồi, not uống rồi) and names only forms of its own lesson (no tiếng Anh, no gọi bằng); a revision never promises what comes next ("tomorrow, lesson 22", "come later in the course").
- Culture sentences keep the facts and drop the Spanish joke's wording: say plainly what the watch or the owner does.

## Rules added after week 4 (lessons 22–28)

- Two Vietnamese words never share one English word, and one word keeps one English word through a lesson: nấu is "cook" in dialogue, notes and exercises (not "make" in one place); lửa is "flame" everywhere; a classifier line with no noun in the Vietnamese (sáu quả) is "six pieces", not "six mangoes". Never turn a Vietnamese noun-less line into one with the noun.
- A line that the es side reads from a speaker keeps that speaker: when es says "aún no me sale", a reply by the learner is "I haven't got it yet", not "you". The Vietnamese has no subject, so check es and the voices line for who speaks.
- A revision table's English column translates the row ("200 (trăm is "hundred")", "50,000 dong"), and a rule such as "nhiều goes before the noun" must fit every example (việc nhiều has it after). Examples quoted in a table or note come from the dialogues of the lessons cited, not from an exercise (ngon lắm, not đẹp lắm; no lạnh in a lesson-25 note).
- A note names only forms of its own lesson, never a choice of the course ("here we keep cái"); a borrowed word is spelled as English does (pâté, never paté), and a culture claim that the Spanish side gives as a joke or a habit (a seller's "half" is not exactly five, a dish is "the breakfast of the city") is left out unless sure.

## Rules added after week 5 (lessons 29–35)

- One English word per Vietnamese word, also across near-synonyms: khỏi is "recover" and đỡ "feel better"; vậy is "so" and thế thì "then"; sau đó is "after that" and rồi "then"; ừ is "yeah" and vâng "yes". Never "better" for both.
- Add nothing the Vietnamese lacks: no "Excuse me" for a bare Cụ ơi, "really", "single", "always" for hôm nào cũng (every day), "your" for thuốc, "then" for a plain à? question. A note never states what the lines do not show (the doctor "lets him go").
- A twist note says what the dialogue says, in both branches ("if he does meet someone, it takes an hour"); a note never claims "English has no equivalent" (for ạ), and cuts a contrast it cannot check (lúc đó / hồi đó).
- A revision table quotes only forms of the dialogues of the lessons it cites (or of its own dialogue): ra and sang are not in any dialogue before 36, so they stay out; "(a chục)" is Vietnamese as English, write "(ten)".
- A culture line takes the fact, not the Spanish wording ("en cada barrio", "puentes largos"): say "all over the city", "long holidays".

## Rules added after week 6 (lessons 36–42)

- Check who speaks before choosing a pronoun: a speaker who calls herself chị or anh says "me" (bố hay lo cho chị is "worries about me"), and the speaker of "Thế em nghĩ sao?" is the one who calls the other em. Add no vocative the Vietnamese lacks ("Yes, Grandma" for a bare Vâng ạ).
- Final thế is "this" or has no word ("this late", "What form is it?"), never ", then" or "so"; initial thế is "so", thế thì "then", trước tiên "to start with", trước "first", đã "first" only at the end of a clause, mong "wish" and hy vọng "hope" in every lesson.
- Keep phải ("Why do you have to hide it?"), the fixed English of each word (sạch is "clean", đường is "road" in culture too, đi bộ is "walk", mê is "love") and add nothing: no "Please" next to nhé, no "that's all" for thôi, no "always" for hay, no "can you" for a bare request.
- A note quotes only forms of its own lesson (no tại sao or vì sao in lesson 40), does not call a hybrid pair a single English word (hết is "completely", not "through"), and never states a Spanish joke as a custom (big nem "disappear first", a "ritual").

## Rules added after week 7 (lessons 43–49)

- Check who "both" and "you" refer to: a speaker's ô của cả hai người is "for both of us", not "of you"; a title is English that reads as English ("A window for sleeping", not "to sleep").
- Keep each verb's fixed English: quên is "forget" (never "left"), and give every "(lesson N)" the first dialogue line (mang 18, vẫn 34, quên 18), not the Spanish number.
- Never write "English has no equivalent" for ạ, and leave out a Spanish joke about a city's people (Hanoi "silence in the lift") unless the dialogue says it; say what the lines say.
- Revision table examples come from the dialogues of the lessons cited (Đây ạ, Cho áo vào vali đi!, Cả hai.), not from exercises or a form with an ellipsis; no airline or travel statistic unless sure.

## Rules added after week 8 (lessons 50–56)

- A note never explains a form the dialogue lacks (đúng alone, nói rằng, bảo em ngồi, tại vì, phòng hiện đại): the Spanish claim goes, only the quoted dialogue form is explained. Every "(lesson N)" is checked with first_seen.py: sao is not "why" in lesson 9, áo is lesson 18, hỏi is lesson 31, bao giờ is lesson 30.
- Two Vietnamese words never share one English word, and one structure keeps one English: làm is "do" and việc a "thing to do" (not both "work"); được is "fine" and thôi "well"; "give up work" for nghỉ làm everywhere (never "quit work"); nếu giàu … sẽ is "If I were rich, I'd" in dialogue and exercises; làm ơn is "please", never "Excuse me".
- Add nothing the Vietnamese lacks: no "So" for a final vậy, "clean and tidy" for sạch sẽ, "though" for a plain clause, "puts his cigarette down" in a twist note. A singular áo is "garment" (never "these clothes"), and a twist note names the speaker the voices line gives (he asks where it is sewn).
- A revision table row quotes only forms of the dialogues of the lessons it cites, uses the English of the earlier lesson (quý is "fond of", bớt "knock some off") and carries no Spanish grammar leftover ("no subjunctive", "nói rằng").

## Rules added after week 9 (lessons 57–63)

- để quên is "leave behind", để lại "leave", quên "forget": never "forget" for để quên. An opening đúng rồi is "That's right", not "Yes, it's mine"; hay is "often" (never "sometimes"); trả giúp is "pay for" everywhere (never "helped pay"); a bare Vietnamese noun takes no possessive ("the wallet", "the plane").
- "(lesson N)" is the first dialogue line of the exact sense: cho "give" is lesson 25 (lesson 19 is "to"), mong is 37, không hứa được is 27. A revision example must be a line of the dialogues cited (no invented "Anh mong em được đi!"), and a row's meaning must fit its example (mất "take (time)", not "lose").
- A note never explains a form the dialogue lacks (muốn + được), and thảo nào opens the effect, the thing explained by what was just said. Do not translate a đi of suggestion as "go on" when English says "let's" ("Then let's decide to eat out!").
- Culture drops the Spanish tourist joke and any "cốc or ly" order claim as a habit; state only the fact (a cốc in the north, a ly in the south).

## Rules added after week 10 (lessons 64–70)

- toàn is "all", "nothing but", never "nearly all" (the Spanish "casi todos"); a bare Vietnamese verb of state keeps its sense (thấy khá mệt is "I feel quite tired", not "find it tiring"), and mà between clauses is "but" ("taught me many times, but I still don't know how"), never "and".
- A twist or closing note says only what the lines show and carries no Spanish grammar leftover ("no subjunctive") or comment on the brief; a note never says "kept in English as a name" for a word it explains.
- Check the voices line against who the address words make the speaker (066 line 12 is the man: "tháng trước anh mượn của em"), and give the tense the scene needs ("I'm glad we came to the sea", not "we're going", when they are already there). Use the English an earlier lesson fixed: xe "vehicle" (lesson 10), hay quá "How nice" (lesson 11), never "great" or "car" for them.
- A revision table example comes from the dialogue of the lesson its heading cites (nhỉ is lesson 15, not 33; không thể and có lẽ use lesson 64's own lines), and a rule under a table fits every row.
- Place names in culture and notes follow the brief too: Da Nang, never Đà Nẵng, in English prose.

## Rules added after week 11 (lessons 71–77)

- A note never explains a form the dialogue lacks (Nếu bố về sớm in lesson 72 is only in an exercise), and a revision example comes from a dialogue (Nếu mai em đến is lesson 27, Tôi tự cắt is lesson 71), never an exercise or a form with an ellipsis; drop Spanish grammar leftovers ("the verb does not change" after miễn là, "no subjunctive").
- Two Vietnamese words never share one English word: luôn is "always" and lúc nào cũng "all the time"; cả hai is "both" and đều is not; vui keeps one English ("happy") in dialogue, exercises and culture. A bare cụ is "the elderly", never "old men"; add no "that" or "your" the Vietnamese lacks (a nice couple, not "that nice couple").
- Do not invent a sense for a word (đám in đám cưới is not "crowd"; Tây Ban Nha is not a note for Tây "Western"), and keep an address word's role as the lines show it: check who says em and anh before choosing "I" or "you" in ex2.
- A concession line about the future is "even if" (Even if it rains, we come too), about the past or present "although" or "even though"; football is British "football" with the American word once in brackets (soccer, bangs, field, zipper).
- Culture states only the fact: drop "midday is sacred", "part of the ritual", "a café is always nearby" style Spanish jokes and unsure generalisations; say "in some offices", "often".

## Rules added after week 12 (lessons 78–84)

- A note quotes only words of its own lesson: no nhờ in lesson 78, no gọi … là in lesson 81, no mặc cả in lesson 83, and a quoted form is exact (đi xe đạp ở đây phải… dũng cảm, not a shortened one). A revision row's example is a real dialogue line, not a clause cut short (Cái tôi cần là kỳ nghỉ dài).
- trẻ con is "children" and bạn a bare "friends" (never "a child", "your friend"); đông is "crowded", not "people"; add no "please" for đi, no "that's right" for dạ vâng, no "us" for a bare họ báo.
- Keep the tense of đã … rồi in the present ("the price is already clearly written"); a verb the Vietnamese has (xem in xem xong phim, phải chuẩn bị) stays in the English; xin is "ask for" in dialogue, notes and exercises.
- Revision rules fit every row (chứ and cơ are particles, so "none of them asks" is false), and a closing line invents no object the lessons lack (no doorbell). A twist note says what the lines show (the guests stay longer, so they sleep less; nobody "stares").

## Rules added after week 13 (lessons 85–91)

- run is "shake" in every lesson (lesson 61), never "tremble"; kính gửi is "Dear Sir or Madam" (never "Dear Sirs", a calque of "muy señores míos"); chắc chắn is "bound to", never "definitely" in one lesson and "bound to" in another.
- Add nothing the Vietnamese lacks ("isn't it?", "so" for a bare line, "some", "just"), and give a bare mà its sense ("but my head is in a muddle", not "and"); an address word that has no English use (Chúc chị may mắn, with chị spoken of in the next line) is dropped, not kept as "to you".
- A note names no claim it cannot check ("a small craft for the bay", "it is said before an exam"), and a word keeps its fixed sense: do is "due to", việc "job" or "task", nghỉ "rest" or "take time off".
- A revision table's examples are copied from the English of the dialogue as it stands after the review, and its rule never says "never change form" of a pattern that does (hết + noun). A speaker's line in a revision (refs) keeps the speaker the address words give (Em biết cháo của anh is "You know my porridge", said by anh).

## Rules added after week 14 (lessons 92–98)

- Never change a Vietnamese or Spanish line, even one that looks wrong (096 line 3 is "bánh bảo" on purpose, the learner repeating his mistake; 098 notes.es has "như lại"): check the diff of every non-English line.
- A bracket holds the literal Vietnamese only, never an English gloss of a quoted word ("(where)", "(but)"): write the sense in the sentence ('"Mô" is close to "where"'). Quote a Vietnamese proverb or saying in "…" in the English line too.
- Translate a proverb or phrase as it is built (nên kim is "become a needle", not "make a needle"; mà between clauses is "but"), and use no English idiom with another meaning ("wipe the smile off", "lifted to the skies").
- A revision table example is a line of the dialogues the heading cites (check each with first_seen.py), with the English of that line; the rule under the table fits every row (mà sits between two parts, not at the end), and keep one English word for a Vietnamese word across the week (thường is "usually", hay "often", giọng "accent", nho nhỏ "smallish").
- Claims about words and Vietnamese places are cut when not sure (bảo "look after", "harsher to Hanoi ears", "love held back", "songs travel everywhere"); má is "cheek" everywhere and "Mum" in the south, never "cheek in the north".

## Rules added after week 15 (lessons 99–100)

- A repeated Vietnamese phrase keeps the English of its first lesson: ôn is "revise" (lesson 39), nghỉ một chút "have a short break" (lesson 19), quán "place" or "restaurant", never "review", "rest a little" or "stall"; nhắn is "send a message", so nhắn tin is "text".
- English must be right in its own words: vui is "fun" for a trip, not "happy"; "up to lesson one hundred", not "lesson a hundred"; đi đâu mất is "disappear", not "go missing".
- Add no possessive the Vietnamese lacks ("your friends", "yourself"), and cite the lesson of the exact sense: không … đâu "anywhere" is lesson 12, not the "where" of lesson 5.
