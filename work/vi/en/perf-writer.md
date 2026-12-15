# Vietnamese for English speakers, Perfectionnement: adding the English side

The Perfectionnement (70 lessons, B2 → C1) was written for Spanish speakers, its only base. You
add the English side to existing lessons, exactly as the Foundation writers do.

## Read first

1. work/vi/en/writer.md, the Foundation brief: ALL of it applies (translations, address words,
   notes rethought for English speakers, English contrasts and look-alikes, culture, the review
   checklist, the carried-over rules and every section "Rules added after week N"), except what
   it says about pron.en, sounds and the figure tool.
2. content/FORMAT.md, the lesson format.
3. work/vi/es/perf-writer.md: what a Perfectionnement lesson is (the text, the notes, the
   expression list of word lessons, ex1, ex2, the revision lessons with their tables) and the
   rules the course keeps exact (xưng hô, northern words, idioms in their real sense, tone names,
   verse forms). You write no Vietnamese, but its rules on notes and references apply to your
   English.
4. The model: work/vi/en/perfectionnement/001.txt (the English side complete), and the finished
   English weeks before yours.
5. work/vi/en/shared.md: the shared lines already made neutral.

## What is different in Perfectionnement

- No figured pronunciation, no sounds, no culture: never add pron.en, sounds.en or culture.en
  lines, never run figure_vi.py. Add `title.en:` after `title.es:`, `en:` after every `es:` of
  the text, ex1 and ex2, `notes.en:` after `notes.es:`, and `aside.en:` only where `aside.es:`
  exists (lesson 49: "Tomorrow this course's active wave begins: each lesson brings back a piece
  of an earlier one (lesson n minus 49). If you came here from Foundation, that wave goes on at
  the same time; if you started here, this one is yours.").
- Revision lessons (7, 14 … 70) have no dialogue: `notes.en` is the English version of the
  recap, with the same sections and tables (see writer.md, "Revision lessons"); ex1 and ex2 as
  usual.
- Lessons are long (14–25 lines) and notes are many (8–15, word lessons more). notes.en keeps the
  numbering of notes.es one to one, because notes cite each other ("as in note 7") and the
  expression list cites them. Each note starts with the same Vietnamese words as the Spanish
  note, exactly as the text has them, then a colon, and is rethought for an English reader,
  never translated from the Spanish.
- References: "(Fundamentos, lección 86)" becomes "(Foundation, lesson 86)"; "(lección N, nota
  M)" becomes "(lesson N, note M)", "(frase N)" "(sentence N)". The course names in English are
  Foundation, Perfectionnement, Mastery. Check that every cited lesson really has the cited words
  in a dialogue line (`python3 -I work/tools/first_seen.py work/vi/en/foundation 'words'`, or
  grep the lesson) and that the cited note treats them. A Spanish reference that points forward
  ("lo verás en la lección 22") is dropped.
- Word lessons end their notes with the expression list. In English its heading line is
  "Expressions of this lesson, with the sentence and the note:" and each list line keeps the
  Vietnamese expression with "(sentence N, note M)", "(sentences 2 and 14, notes 2 and 14)".
- Idioms (thành ngữ, tục ngữ): the real sense first, then the literal image; then the English
  equivalent if there is one, and whether the image matches. Checked: nước đổ đầu vịt = like
  water off a duck's back (the same bird); con sâu làm rầu nồi canh = one bad apple spoils the
  barrel (literally "one worm spoils the pot of soup"); tai vách mạch rừng = walls have ears
  (literally "the wall has ears, the forest has veins"); ăn cháo đá bát = to bite the hand that
  feeds you (literally "eat the rice porridge, kick the bowl"). Never invent an English idiom;
  when none fits, give the plain sense.
- Registers: the B2–C1 texts include letters, notices, articles, speeches, portraits, stories,
  folk verse. Translate in the same register (an official letter is official English: Kính gửi
  = To: / Dear …, Trân trọng = Yours faithfully / Yours sincerely), and keep verse lines as
  lines.
- Address words in a long text: one English per speaker relation through the lesson (bà Tư is
  "Mrs Tư" in every line; ông Tư "Mr Tư"); a shift of address that the text makes on purpose
  (ông ấy → bác ấy) is explained in the note, since the English cannot show it.
- Places: the Spanish names (Hanói, Saigón, la bahía de Ha Long) become English or stay
  Vietnamese, as writer.md says.

## Commands you may run

target/release/marea --check work/vi/en/perfectionnement/NNN.txt (must print only "ok, 1
lessons"); python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing else.

## Report

Per lesson: notes rethought or replaced (and why), English idiom equivalents chosen, anything
wrong you found on the Spanish or Vietnamese side (do not edit it), anything you were unsure of.
A voices: line that contradicts the speaker's gender goes on the first line.

## Rules carried over from the earlier English sides (fr/en and nl/en Perfectionnement)

- Translate every part of the line, and add nothing: no proverb after "it's the same here", no
  explanation, no stage hint such as "(to a friend)" in the text (ex2 hints follow writer.md).
- Keep one English equivalent per expression across a lesson, its exercises and its revision
  table; reuse the English of the Foundation side for the same Vietnamese.
- After writing ex1 and ex2, read each Vietnamese sentence next to its en: line: neighbouring
  exercise translations have been swapped before.
- A reference points to the note that really treats the word (open it); never attach it to a
  different word, never add facts the cited note does not contain, never invent a Foundation
  quotation (check it with first_seen.py).
- A proverb is translated by its English proverb alone, if one with the same sense exists;
  explain the Vietnamese wording in the note. Book, film and song titles in English only where
  you are sure of the English title; otherwise the Vietnamese title.
- Use the English term when one exists (the People's Committee for Ủy ban nhân dân, the ward for
  phường, the residential group for tổ dân phố, the National Assembly for Quốc hội); never
  invent an English word for a Vietnamese official term: say what English speakers use, and
  translate the line by its sense.
- Before saying the English image differs, or that "English has no word / no image", check
  English; when a Vietnamese idiom is figurative, give the English idiom for that sense.
- Lines that quote a Vietnamese error and its correction keep both in Vietnamese in the
  translation.
- One tense for a narration: English simple past throughout a story told in the past; a
  narration in the present stays present.
- Every note has a real Vietnamese example with its English, or none: never a placeholder.
- The sentence numbers of a note and of the expression list list every sentence that holds the
  expression: count the Vietnamese lines; the Spanish numbers can be wrong.
- No leftover from the Spanish notes ("como en español", "el español dice…", "en España…",
  "usted"): cut it.
- In a revision table the meaning column translates each row, and the sentence under it is true
  of every row and says once where English differs.
- Use the course's English terms for the same point: address words, classifiers, time words,
  final particles, the tone names; never "imperfect" or "conjugation" for Vietnamese verbs.

## Continuity with the English Foundation

The learner arrives here from the English Foundation just finished (merged into
content/vi/foundation-*.txt, with its English book content/vi/appendix-foundation.en.txt): one
course, not two, as a Perfectionnement follows its Foundation book.
- Use the same English names for grammar points and the same translations of recurring words
  and formulas as the Foundation English side (grep content/vi/foundation-*.txt for `en:` and
  `notes.en:` before naming a point).
- Do not explain again what Foundation taught: point back to it, "(Foundation, lesson N)", and
  go one step further (the nuance, the register, the exception, the written form).
- Grow gradually: the first ten lessons bridge from the end of Foundation (B2), with short
  reminders of what is known; from there notes get denser and finer (register, style, idiom,
  word choice, Sino-Vietnamese against native words) up to C1. The English of translations and
  notes follows the Vietnamese in register.

## Rules added after week 1 (lessons 2–7)

- Keep notes.en one to one with notes.es: when the Spanish note 11 treats a line, the English note 11 treats that line, and a point the Spanish skips goes inside a neighbouring note, never in a note of its own that shifts the numbers.
- A claim about a Vietnamese word must come from the text: no accent for chuẩn, no "heard across the country" for cải lương, no "English has no set phrase" or "a word English shares" (cao su is "rubber", nothing more). A note that says "Foundation, lesson N" is checked with a word-boundary search of the dialogue lines (chú and bác first appear in the lesson 21 revision, not in a dialogue; ạ in lesson 16, thưa in lesson 50, hãy in lesson 29).
- Add nothing the Vietnamese lacks and give each construction its fixed English: no "so" before a plain clause, no "sorry" for thưa, no "But" for riêng, no "once" for chưa bao giờ; gắp is one verb in every line of a lesson; "no sooner … than" keeps the subject the Vietnamese has (no "the door had opened" for a subject-less vừa mở cửa).
- A foreign title that the lesson teaches stays quoted only in the line that quotes it; elsewhere give the English (giờ cao su is "the rubber hour" in text, notes and exercises, with the title "Elastic time").
- An ex2 line must not give the answer in Vietnamese or in a word that names it ("Hàng Bạc" for a blank Hàng, "bác" for a blank bác): describe the relation instead ("the silver street", "the word for a man older than one's parents"), and give the exercise the same English as the dialogue (thought, wrongly = tưởng; convoy = đoàn xe).

## Rules added after week 2 (lessons 8–14)

- Add nothing the Vietnamese lacks and keep each construction's fixed English: no vocative or "love" for a bare line (cháu chơi đàn cho bà nghe is "for you", hay "nice", thích "like"), no "into someone's bowl" for gắp, no "put down" for dừng đũa; mà between clauses is "but", ừ "yeah", hay là "how about", thôi thì "all right then" in every line, note and table; a quoted speech keeps its quotation marks (Còn chú chỉ bên bố …).
- A Vietnamese word keeps one sense through the week: chơi dại is "act foolishly" (not "recklessly"), cay "spicy", quán "place", ngại "shy" or "awkward" as the line needs, never an unchecked "embarrassed"; a note never claims what the text does not show ("meant to hurt", "a senior never says it", "very common when asking a favour", "the money held against damage"), and bạn "you" is not the bạn "friend" of Foundation lesson 4.
- A note quotes only what its lesson has and treats the right word: nơi opens a clause, it does not place the river; chơi vơi begins with the syllable chơi, it does not "share a sound"; hóa ra introduces the discovery; the notes of a lesson use the same English as its lines (tiền nhà "the rent", tách trà nguội "a cup of cold tea").
- A revision table's meaning column is English for every row (no Vietnamese phrase left as the sense), a revision never promises what comes next ("they come back in other texts", "the weeks that follow"), and the table's terms start in capitals or not as the Vietnamese does, the same way in table and text.
- In ex2 a hint bracket describes the relation and never repeats the answer or gives it in English with the very word the lesson teaches; give the hint once per blank and keep ex1 and ex2 English identical to the dialogue's (the father's / the mother's, not "your").

## Rules added after week 3 (lessons 15–21)

- Every note starts with the Vietnamese words the Spanish note starts with, exactly as the text has them, then a colon (never an English sentence first, never a bare first word); never touch an `es:` line, and a closing » stays on the `es:` line (never moved to the `en:` line).
- Add nothing the Vietnamese lacks (no "who would have thought it" for không ngờ, no "one hand … as she went", no "evening" for xin kính chào, no "turning" for se lạnh), and a dangling "Along with …" is a clause: "It comes with drizzle …". One fixed English per word through the week: dự kiến "expect", giảm "fall", ùn tắc "jam", bản tin "news bulletin", dặn "instruct", điện thoại "mobile", máy "phone", thuộc lòng "know by heart".
- A quoted Foundation line is checked with a word-boundary grep of the dialogues (hóa ra is lesson 98, chào ông lesson 3; để tôi nướng is "let me", not purpose); a note never invents an excuse the lines lack ("from crying", "not about ugliness") and cuts a grammar claim it cannot check (về takes a field, với a thing).
- A revision table keeps the English of its lessons ("expected", "comes with") and the claims under it stay true of every row; an ex2 line with no subject uses the name its dialogue gives (Minh), identical in dialogue, exercise and revision.

## Rules added after week 4 (lessons 22–28)

- Decide who speaks from the address words and the alternation of the lines before choosing a pronoun: a husband who says "chỉ có mình anh đi" is "only I went" (022 line 9), not "you"; a bare máy is "phone" in every line of a lesson (026), never "console" or "device" there, and cầm is "hold".
- One English per Vietnamese word through lines, notes, ex1, ex2 and the revision: ly is "cup" like cốc (Foundation, lesson 19), nghe lời is "obey" (never "listen"), đủ thứ is "all sorts of" (never the khắp nơi "all over the place"), giành is "compete for" and đánh nhau "fight", and a hint such as "Tết" or "đám cưới" is never left in an ex2 line whose blank it is (say "the lunar New Year").
- A claim about a word comes from the lines: no "tấm … or a board", no "pork patty", no "same syllable as the tone ngang, a different word", no "used in neighbourhood talk", no example (xe cộ đi lại) the lesson lacks; "(Foundation, lesson N)" is the first dialogue line of that sense (Tết as New Year and bánh chưng are lesson 69, not 37; từng "once" is in no Foundation dialogue).
- Keep one tense for a legend and its aftermath ("from then on … has raised"), do not turn a Vietnamese noun-less phrase into a noun it lacks, and keep Vietnamese words used as English only for dishes and titles: thuốc Bắc is "herbal medicine" in a line, never left in Vietnamese.

## Rules added after week 5 (lessons 29–35)

- Name the thing as it is: lòng lợn is "pig's offal" (tripe is only the stomach), bánh trôi a "dumpling" in every line (never "cake"), áo ấm a "warm coat", sương mù "fog" (lesson 20), một mai "one day"; and keep one English for each Vietnamese word through lines, notes, ex1, ex2 and the revision (nghĩa "meaning" never "sense", đĩa "plate" and món "dish", vui lòng "gladly" in a narration, tanh "rank").
- Add nothing the Vietnamese lacks: no "I tell you" for đấy, "that's all" for chỉ … thôi, "as hard as he could" for thật mạnh, "ever", "stall", "board" or "the price" in a note; give the exact scope of a clause (nhìn mà … is not a subject added, vừa ra cửa is "had just gone out", "if" is not hễ: use "whenever").
- A note never keeps a Spanish claim it cannot check from the lines ("a salesman's gesture", "a detail of the workshop", "the takings", "in leaf or bag", "with more finality"), nor an example from another lesson (ăn, chơi, mặt, đi are not in lesson 33); cut it.
- In a revision table, quote the dialogue line exactly (đúng, ông, trong quán stay in), and under a table state only what fits every row ("the first, third and fifth syllables are free", not "the odd ones"); name từ láy "doubled words", as lesson 17 does, never "word pairs".
- Check the sentence numbers a note cites by counting the Vietnamese lines (mặt đỏ is sentence 10 and đỏ mặt 15, rét first in 9), and give an expression list every sentence that holds it.

## Rules added after week 6 (lessons 36–42)

- Check each "(lesson N)" and "(Foundation, lesson N)" against the dialogues and quote the Foundation English: đói is Foundation lesson 8 (not 18), theo bụng is "I go by my stomach!" there, trà đá is lesson 15, được ghi nhớ is in no earlier dialogue, ngại "mind" is Foundation lesson 59; the Spanish numbers are often wrong.
- Reuse the Foundation English of a construction: đâu phải is "it's hardly …", chẳng lẽ "surely … not" (here "Surely you can't have failed to see …" when the speaker means "you saw"), ti vi "TV", cũng được "that's fine"; a quoted Vietnamese phrase that the line answers with (Cũng được, Vậy hả?) is translated, not left in Vietnamese.
- One English per Vietnamese word through lines, notes, ex and table: nhiều khi "frequently" (hay "often", thường "usually"), khó chịu "out of sorts", gắp "pick up", hàng "goods" (never "stall"), ách đô hộ "the yoke of domination", chống "against" (chống trả "fight back", kháng chiến "resistance"), bạn khác "the other classmates", keo kiệt "stingy" (never "miser").
- Add nothing the Vietnamese lacks (no "Miss" for Dạ, biết ạ, no "defer" or "inclination" for a verb the lines translate otherwise) and cut Spanish claims the lines do not show ("ritual", "the usual opening of a spoken joke", "the flan", "the intention of the moment" for có bụng … từ nhỏ); keep a bare noun bare ("watch football"), and tenses uniform in a narration.
- A revision meaning column is English for every row (hông / vô / nha), and a row's English matches its lesson after the review (chống "against", có bụng "to be inclined to").

## Rules added after week 7 (lessons 43–49)

- Never move a closing » from an `es:` line to its `en:` line, and never edit an `es:` line (046: ten es lines lost their »; check `git diff` shows no removed es line). Keep one English for đơn "letter" (đơn kiến nghị "petition letter") and kiến nghị "petition" through dialogue, ex and table; mong is "wish" (not "hope"), đề nghị "propose", làm ơn "please" (never "Excuse me"), cười and ho khan keep one English in a lesson.
- A subject-less aside or twist takes the speaker the es side gives (049 and 047 closing parenthesis is the narrator: "She taught …"); a quoted two-syllable answer such as «Làm dâu» stays in Vietnamese with its English after it, never "exactly two syllables" for an English phrase of more.
- Add nothing the Vietnamese lacks ("permitted" for a bare khung giờ, "little" for quán, "your" for a bare kiến nghị, "jackets" for kéo khóa áo, a "that's that" explanation) and give each Vietnamese structure its English grammar ("I wish your office to examine", "propose that the contractor keep", "Come home" in a wife's message).
- A "(lesson N)" is the first dialogue line of that sense: bảo + person + verb is lesson 5, not 17; a Foundation quotation is checked (Kính gửi and Trân trọng are Foundation, lesson 89, "Dear Sir or Madam" and "Yours faithfully").
- A revision table quotes only forms of the dialogues it cites (được phép is a permission, not the passive được + verb: use được ghi nhận, được nhắc nhở), and a sentence under it never invents a link the lessons lack (thống nhất is not in the letters).

## Rules added after week 8 (lessons 50–56)

- A revision keeps every row and paragraph of the Spanish tables (the money row of the euphemism table was dropped in 056): translate them, cutting only a claim the lessons do not show ("se oye en la escuela", "almost never means all done"). A revision never swaps in Foundation numbers it has not checked: hóa ra is Foundation lesson 58, người Việt ở nước ngoài lesson 97 (not 39), chùa first appears in Chùa Cầu (lesson 18).
- An ex2 line must not give the blank in Vietnamese ("heaven is thiên", "called Việt kiều"): describe it ("heaven (trời) and earth (đất) each have a learned word of their own").
- Keep one English per word and the same wording of line and note: kháng chiến "resistance", sâu rộng "deeply and widely", chan "pour", bàn nhỏ "talk in low voices", rộng "big" (not "bigger"), ra hồn "decent" (never "worthy of the name"), nháp "rough draft" against bản thảo "draft".
- Do not add a gender the Vietnamese lacks (một người "a person … their name", "the author", "the grandson's" only because the es line says nieto) or a possessive for a bare noun (cất điện thoại "put the mobile away"); gắp is "pick up", never "put in someone's bowl"; a dish name (bóng, chả) is kept and not glossed with a claim the lessons lack.
- Check the sentence numbers of an expression list by counting the Vietnamese lines: ra mắt is also in sentence 16 (053).

## Rules added after week 9 (lessons 57–63)

- A literal rendering of an animal idiom stays literal in every line, note, ex and table of a lesson, because the animal is the point ("a cat that sees lard", "a dog yawns and catches a fly", "a frog sitting at the bottom of a well"); never swap in an English saying with another animal in one place only, and give a real English equivalent only in the note, saying whether the image matches ("casting pearls before swine", "tarred with the same brush").
- Add nothing the Vietnamese lacks or loses: no "Please" next to nhé, "far" for quá, "behind me", "a bit" for khá hơn; keep "only … left" for còn có, "I'll say it tomorrow" for mai hãy nói, "you" (not "we") when the teacher says mình to the class, phải ("have to"), and mà between clauses as "but".
- One English per Vietnamese word through the week: bà con "the neighbours" against cư dân "residents", trách "blame", nhắc "remind", cười "smile" for the teacher, tranh nhau "vie", bếp "kitchen" (stove only in tắt bếp), cúng "make an offering", nhanh lên "hurry up", khiêng "carry"; a same-sentence ex1 and ex2 pair (kiêng) gets the same English.
- A note quotes the form its dialogue has (Phải kiêng, đừng mở cửa trước, not "kiêng mở cửa trước"; phát triển, not "được phát triển") and says only what the lines show: cut "the tone is sharp" where the line says nhắc nhẹ, "often in a low sense", "the verbs for passing a message on".
- A revision's meaning column translates each row in the English of its lesson ("a greeting is worth more than a feast", "the writing of most people" for số đông, nói thật "to mean it"), and the intro never says "look at the tables again" next to "read them once".

## Rules added after week 10 (lessons 64–70)

- Keep one tense through a present-tense narration (066 had "asks", "said" and "declared" mixed) and one English per Vietnamese word through lines, notes, ex and table (áo phơi "clothes", cầu thang "staircase", "family" for họ, not "clan" except dòng họ); add nothing the Vietnamese lacks (no "Mastery" for a bare khóa tiếp theo, "loud" for «oạch», "back" for lên gác, "sir" for Dạ, no "Yes, not necessarily").
- An ex2 hint never gives the blank in Vietnamese (068/064: phin, nồm ẩm): describe it ("the little metal filter that sits on the cup"); a note says "the Vietnamese word stays", never "English has no word" (phin); tầng một is "ground floor", not "first floor".
- Each note starts with the exact Vietnamese words of the Spanish note, then a colon ("Kính lão:", "Bùi Xuân Phái (1920–1988):"); a note cites the Foundation or earlier lesson of the exact sense (thắp hương 54, xấu hổ 45, khuyên 60, mong Foundation 37).
- A revision never promises what comes next ("they come back in the wave and in Mastery") and never repeats a Spanish register claim the lessons do not show ("song sounds a notch more formal" than tuy nhiên); a row's English is that of its lesson (lạnh toát "a chill"), and a stray second "(lesson 23)" is cut.
