# Vietnamese for English speakers, Mastery: adding the English side

The Mastery course (100 lessons, C1 → C2) was written for Spanish speakers, its only base. You
add the English side to the existing lessons, as the Foundation and Perfectionnement writers do:
an adaptation for an English-speaking reader, not a translation of the Spanish side. The texts
stay; notes, contrasts, tasks and rubrics are rethought for English speakers.

## Read first

1. work/vi/en/perf-writer.md, and through it work/vi/en/writer.md: everything in them applies
   (translations, address words, notes rethought for English speakers, English contrasts and
   look-alikes, the review checklist, the carried-over rules, every section "Rules added after
   week N"), except pron.en, sounds and the figure tool.
2. content/FORMAT.md: `tasks:`, `task.X`, `rubric.X`, `refs:`.
3. work/vi/es/mastery-writer.md, sections "Shape" and "Rules": what a Mastery lesson is (the
   text, the notes, ex1, ex2, the tasks, the revision lessons with refs:, the regional lessons).
   You write no Vietnamese, but its rules on notes, tasks and references apply to your English.
4. The models: work/vi/en/mastery/001.txt and 002.txt (the English side complete), and the
   finished English weeks before yours (at least the previous week).
5. work/vi/en/shared.md: the shared lines already made neutral for every reader, the tasks whose
   English instruction must be rethought, and the lines the gate rejects unless written
   carefully. Do not report them again.

## What you add, and where

- `title.en:` right after `title.es:`. Revision lessons: "Revision".
- `en:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `es:` (before `refs:`).
- `notes.en:` after the `notes.es:` block, with a blank line before it.
- `task.en:` right after `task.es:` and `rubric.en:` right after `rubric.es:`, for every task.
  The task's model answer (the item's Vietnamese text) is shared and has no translation line,
  except where it has an `es:` line (lesson 8): then add `en:` after it.
- `aside.en:` only where `aside.es:` exists (lesson 49): "Tomorrow the Mastery wave begins: each
  lesson brings back an earlier text (lesson n minus 49). You read the English and rewrite the
  Vietnamese with the same sense, tone and effect, then compare. If you came from
  Perfectionnement, its active wave goes on at the same time."
- No `pron.en`, `numeral.pron.en`, `sounds.en` or `culture.en` lines.
- Never touch the Vietnamese lines (the text, the exercise sentences, the task's model answer),
  `voices:`, `refs:`, `kind:` or any `es` line. Free text is never hard-wrapped.

## Translations (`en:`)

- Made from the Vietnamese, in natural English and in the register of the Vietnamese: an essay, an
  official đơn, a debate, a poem, a chat between close friends each stay what they are. British
  spelling; words both British and American readers understand.
- Address words are "you", "I", "he", "she" in English. ex1: from lesson 50 the learner rebuilds
  the Vietnamese from your English. Where the Vietnamese sentence uses an address word or a
  self-word other than tôi (ông, bà, bác, chú, cô, anh, chị, em, cháu, con, bạn, cậu / tớ, mày /
  tao…), end the line with a bracket that lets the learner choose it: "(to an older man)", "(to a
  woman a little older)", "(to a younger person)", "(between close friends)", "(a grandchild to
  Grandma)", because English never shows it; where the sentence has none, add nothing. Before
  lesson 50 add nothing in ex1. ex2: the plain English sentence; it settles each blank, with the
  same hints where the blank depends on the address.
- An idiom gets its real English idiom when English has one; never an invented one. A literal
  sense in round brackets only where the `es:` line has one: "(literally: …)" or, as in the
  models, the literal words alone.
- Quoted Vietnamese formulas the line is about stay Vietnamese ("kính gửi" when the line is about
  the formula); other quoted Vietnamese is translated. Headlines, signs, notices and subject
  lines are translated.
- Places in their English form (writer.md); people of history by the name English uses (Ho Chi
  Minh, the Trưng Sisters); works by their English title only where you are sure of it,
  otherwise the Vietnamese title.
- Verse (lục bát, ca dao, songs): one English line per Vietnamese line, meaning first; no rhyme
  hunting.
- Quotation marks "…"; speaker tags as in the es: line, a common noun translated. No ¿ or ¡ in
  any English line, also where the Vietnamese quotes Spanish (shared.md).

## Notes (`notes.en`)

- Numbered one to one with `notes.es` (notes and tasks cite "note N"). Each starts with the same
  Vietnamese words as the Spanish note, exactly as the text has them, then a colon.
- Rethink each note for an English speaker; never translate the Spanish one. Spanish equivalents
  become English ones (only real ones, checked); Spanish-only points (tú / usted, Spanish
  subjunctive, "en España") become an English point only where it holds, or go.
- English-speaker points to use when the text has them: address and its shifts (ông ấy against
  bác ấy, mày / tao between friends, anh / em between partners, the self-word that changes with
  the listener), which English cannot show; the official register of a đơn, a notice or a speech
  (Kính gửi, Căn cứ, kính đề nghị, Trân trọng) and its English counterpart; Sino-Vietnamese
  against native words (phụ nữ / đàn bà, phu nhân / vợ) as English sets Latin against Germanic
  words only where the comparison holds; bị and được, the unwelcome and the welcome passive,
  against the one English passive; time words in narration where English needs tenses; final
  particles (ạ, nhé, nhỉ, chứ, mà, đấy); classifiers in literary use; reduplication (đo đỏ,
  "reddish"); indirectness (nói khéo, nói tránh), which an English speaker knows as tact but
  not always in the Vietnamese places.
- References: "(Fundamentos, lección N)" → "(Foundation, lesson N)", "(Perfeccionamiento, lección
  N, nota M)" → "(Perfectionnement, lesson N, note M)", "(lección N, nota M)" → "(lesson N, note
  M)". Course names in English: Foundation, Perfectionnement, Mastery ("this course"). Open every
  cited lesson in content/vi/ or work/vi/en/ and check that its text has the words and that note
  M treats them; a new reference you add follows the same check.
- Notes are English: Vietnamese only in quoted examples; no first person; no remark on the plan,
  the brief, the lesson or the translation's own wording; never "English has the same …" unless
  checked word for word.
- Revision lessons (7, 14 … 98): `notes.en` is the English version of the recap: same sections,
  same tables with the same Vietnamese examples, English headings and meaning column; a table
  "Form" column holds Vietnamese forms only, the meaning column translates them, and one true
  sentence under the table says where English differs. A revision line quoting an earlier lesson
  copies that lesson's English exactly (open it).

## Tasks (`task.en`, `rubric.en`)

- `task.en`: the same task, instructed for an English speaker; a task that asks for Vietnamese
  says "in Vietnamese". State the word count of the model answer, counted (`wc -w` on the model
  line counts Vietnamese syllables, as the Spanish ranges do): "in about 60 words (the model has
  63)". The tasks that mention Spain, Spanish or a Spanish text are listed in shared.md with how
  to word them.
- `rubric.en`: four or five checks separated by ";", the same ones rethought: where the Spanish
  warns against calques from Spanish, the English warns against calques from English, with a
  real example where it helps («Tôi là mệt» for "I'm tired", «Tôi là hai mươi tuổi» for "I'm
  twenty", «bạn» to an elder for "you", «nó» for a person one respects, for "he" or "she",
  «Cảm ơn bạn rất nhiều» to a teacher, «làm một quyết định» for "make a decision", «… thân mến»
  for "Dear …" in a formal letter). A calque example must be a real error an English speaker
  makes, wrong in Vietnamese, and never a form the model answer already shows correctly.
  Vietnamese quoted in task.en and rubric.en uses "…".
- The model answer is shared: never change it. If it no longer fits the English task, word
  `task.en` so it still fits and report it.

## Characters, stories and regional speech

The Spanish characters and stories keep their Spanish: Lucía, Javier, Carlos Rivera, Pablo, the
family in Valencia (54, 56), the translators and interpreter of 34–35 and 96–98. When a line, an
error or a joke comes from Spanish (gato and ga tô, usted and the kinship words), the English
note names the Spanish source, then says whether an English speaker falls into the same trap.
Lesson 33 (false friends) is about Spanish speakers, as its first sentence says: its English
notes explain the Spanish words it quotes and add, where true, what the same Vietnamese word
does to an English speaker (pin: an English pin; ga tô: a gateau). Regional lessons (Huế,
Nghệ, the south): each regional word is named as regional with its northern equivalent, as
notes.es does; never present it as general Vietnamese. If you find another Vietnamese line
written for the Spanish reader, do not translate it as it stands: report it.

## Commands you may run

target/release/marea --check work/vi/en/mastery/NNN.txt (must print only "ok, 1 lessons");
python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing else.

## Review checklist (each lesson)

1. Vietnamese, `voices:`, `refs:` and every `es` line unchanged.
2. Every en: line next to its Vietnamese: right sentence, every part translated, every negation
   kept, nothing added; address hints in ex1 from lesson 50 and in ex2 where needed.
3. notes.en numbered like notes.es, each rethought; no Spanish left (no ¿ ¡ in any en: line).
4. Every English claim and every look-alike true; every "(lesson N)" and "note M" opened.
5. task.en and rubric.en for every task, English-specific, with the model's word count; en:
   under a task model that has es:.
6. `--check` prints only "ok, 1 lessons".

## Report

Per lesson: notes replaced or rethought (one line each, why), English idioms chosen, task.en /
rubric.en changes against the Spanish, anything wrong on the Spanish or Vietnamese side (do not
edit it), anything unsure. A voices: line that contradicts the speaker's gender goes on the
first line.

## Rules carried over from the earlier English sides (fr/en and nl/en Mastery)

Translations
- Translate every part of the line and every negation; add nothing: no explanation, no
  Vietnamese word, no stage hint in the text, no "in fact", "very", "so" or "then" the
  Vietnamese lacks.
- One English equivalent per expression across the text, notes, exercises and the next revision;
  two Vietnamese words never share one; reuse the English of earlier lessons for the same
  Vietnamese.
- Translate the Vietnamese verb and its time, not a paraphrase; one past tense through a
  narration; a finished event is the English simple past.
- Translate the thing, not the word, and use the English formula where one exists: letter
  openings and closings, notices, phone and shop formulas, official headings (Cộng hòa xã hội
  chủ nghĩa Việt Nam = Socialist Republic of Vietnam).
- Metalinguistic lines ("Chữ duyên nghĩa là …") keep the Vietnamese words; never put the English
  gloss in brackets.
- A pronoun for a speaker, a role or an animal stays the same through the lesson; never invent
  "he" or "she" for a role the Vietnamese leaves open (the candidate, a reader): use "they" or
  the role. Tôi of a narrator has no gender: never give one unless the text does.
- A speaker's gender decides the voices line: check every self-description and address word
  before relying on it, and report a contradiction on the first line.

Notes
- No invented contrast, no invented look-alike; drop Spanish-only ones. Before saying an image
  differs, check English; before using an English idiom, check that it means the same.
- Use the English technical name when one exists (phatic communion, the straw man, enjambment,
  parallelism, euphemism).
- Notes follow sentence order; a note comments only on words of its own text; a reference points
  to the note that really treats the word.
- Do not explain your own choices or the translation's wording in a note; state the fact only.
- If the Spanish side states something false, write the English correctly and report it.
- A revision table's meaning column translates the form column only, never a grammar gloss; the
  sentence under it is true of every row.
- A word-count range in rubric.en must fit the task's model answer (counted).

## Continuity with the English Foundation and Perfectionnement

The learner arrives from the English Foundation and Perfectionnement (merged into
content/vi/foundation-*.txt and content/vi/perfectionnement-*.txt, with their English books
content/vi/appendix-foundation.en.txt and appendix-perfectionnement.en.txt): one path.
- Use the same English names for grammar points and the same translations of recurring words,
  formulas and idioms as the earlier English sides (grep them before naming a point).
- Never re-explain what the earlier courses taught: refer to them ("(Perfectionnement, lesson N,
  note M)", "(Foundation, lesson N)") and add the C1–C2 layer (literary and official registers,
  rhetoric, regional and historical colour, Sino-Vietnamese against native words, fine
  distinctions between near-synonyms).
- The first lessons bridge from the end of Perfectionnement (C1); the tasks and rubrics then
  rise towards C2.

## Rules added after week 1 (lessons 3–7)

- dạ is not "Yes" before a statement or a figure ("Dạ, em xin theo chính sách": "I'll go with…"); keep "Yes" only where it answers or accepts. Never write that dạ or ạ "has no English word": say what the frame does. A "thưa chị" vocative is "Ms Hương", never the bare first name.
- Add nothing the Vietnamese lacks ("just", "also", "sincerely" for trân trọng, "the question of", "sound" technician) and keep one English per Vietnamese word through the lesson: nhân sự is "human resources" everywhere; chăn màn is "blankets and mosquito nets" in dialogue, notes and ex1; quý is "valued"; ly is "glass", chén "small cup", cốc "cup"; rửa bát is "wash up".
- Translate the thing: a mic test is "Testing, testing", dô is "cheers", đầu bạc răng long is "to grow old together (grey head, loose teeth)". Narration keeps one tense (past from the first particular event), also in a revision line.
- Notes carry no remark on the translation's own wording ("English turns mình into my", "English keeps I the whole time") and no unchecked claim: Hoa sữa is not osmanthus; "tầng 12 is the eleventh floor", "English has no title", "English has the same question at a door" go. When a Spanish note is wrong (006 and 007: the mother calls herself em and her husband anh, not "le dice em"), write the English right and report it.
- A literal bracket goes before the final ? or !; a calque example in a rubric must be wrong Vietnamese the model does not show ("tôi" to one's parents when the model says con).

## Rules added after week 2 (lessons 8–14)

- A line that discusses a Vietnamese word ("She means: … the word sơ sài", "bright is a safer word than new") keeps that word in Vietnamese (sáng sủa, mới, may, vụng, tạm ổn) and never glosses it with an English adjective that reads as the word itself; ex1 and ex2 lines that must settle a blank keep the English.
- Task counts: `task.en` says "in about N words (the model has N)", N the counted model (`wc -w`); never "about as long as the model", and never a range the model falls outside (120–150 against 153). Every `rubric.en` gets one real calque from English that the model does not show («là» before an adjective: «Giá là cao» for "the price is high"; «bạn» to an older person for "you").
- Translate the unit and the formula: cân is "kilo", chắc chắn is "certainly" (not "bound to"), chén is "small cup", mâm are "trays" everywhere, and "bác" without a stated sex is an "elder relative" who "takes it", never "he". Keep Mum/Dad/Grandma for mẹ/bố/bà in narration and ex1, as in lessons 1–7.
- Notes state no unchecked comparison with English and no remark on the translation: cut "the same dryness in English", "not bad means good", "the name stays in Vietnamese", "the translation loses the symmetry", and any regional claim you cannot confirm ("trượt is the northern word"). Quote the Vietnamese sentence before its English when a note cites it.
- A revision table's Vietnamese form column is copied exactly from the es table (Không đến nỗi tệ, not Không đến nỗi), and its meaning column is checked against the lesson it cites ("honesty with a date that does not exist yet", not "without a date"; a "surplus" is "superfluous"; the water in lesson 9 is on the third step, not at the ankles).

## Rules added after week 3 (lessons 15–21)

- English quoted in an en: line is in "…" (speech, a translated slogan or title, a calque's English); «…» stays only around Vietnamese, also inside a "…" quote (single quotes for an English quote inside an English quote). Vietnamese formulas named in task.en and rubric.en use "…".
- Every note starts with the Vietnamese words the Spanish note starts with, exactly (ellipses and colon included, e.g. "Cách thứ sáu… nói thiệt hại nếu nhận:"). A note never says what is "the nearest word" in English, never keeps a Spanish claim the lines do not show (a "recapitulation", "when the gentler ways have run out", "out of pity", "the sales target" for the wrong word), and a colour or object from an earlier lesson is checked there (the cốm green bin of 013 is the recycling bin, not food waste).
- One English per Vietnamese word through the week: hấp dẫn "tempting", hội thảo "seminar" (not "debate", which is tranh luận), vào "go into", thùng đá "box of ice", nồi "cooker", chứng kiến "witness"; one tense through a narrated scene (past), and a bare noun takes no possessive; streets keep their Vietnamese name (phố Hàng Ngang, Hàng Bông), not "… street".
- A task.en that has a detailed task.es (020) keeps its three cases; a revision line quoting an earlier lesson keeps that lesson's English ("some time when I'm free, OK?", "a bit tight"), and a sentence under a revision table makes only claims true of the lessons it cites.

## Rules added after week 4 (lessons 22–28)

- Read the Vietnamese before giving a role a sex or a name: bác cả in 027 is Uncle Tư's anh trai, so "the eldest uncle", not "the eldest relative"; a speaker's reply in brackets is third person about "Uncle" (chú hỏi ông ấy = "Uncle asked him"), never an imperative. Never leave a working thought ("Hmm — …") in a note.
- A revision lesson's tables copy the es form column exactly (kể xuôi, ngôi vật (ô), tin (đầy khách, không trả gươm)), keep the es columns and headings, and translate every es sentence of the section; a line quoting an earlier lesson uses that lesson's English and Vietnamese only (no "door of", no "the owner" the line does not have). Khay is "platter" (mâm stays "tray"); lời xen is "interruptions", not "interjections"; "unreliable narrator" is the technical name.
- Kinship claims must be true: cô is the father's younger sister (not "wife of an uncle", that is thím); a birth-order name is not "the fourth child" unless checked. Place names lose their diacritics (Ba Kieu Temple, Ngoc Son Temple, The Huc Bridge, Hoan Kiem Lake), except where the line explains the name itself (Hoàn Kiếm: returning the sword).
- Rubric calques are «…» Vietnamese with the English in "…", real errors the model does not show («Ngôi nhà là rất nhỏ» for "The house was very small"); one tense and one wording for the same Vietnamese through a lesson (nhà is "the family" in 027, not "the house"; "through action", not "with action" and "by its actions").

## Rules added after week 5 (lessons 29–35)

- Reuse the earlier courses' English for the same Vietnamese (grep first): mất is "passed" (Perfectionnement, lesson 54), qua đời "passed away", từ trần "departed this life", đi xa "gone far away", khuất núi "hidden behind the mountain"; two Vietnamese words never share one English ("gone", "died" and "passed away" for three different verbs), and sang is "refined" in every lesson.
- A note's head is the Vietnamese words of the text it comments on, never a Spanish heading or a Spanish phrase copied from notes.es ("ya estaba en el verso anterior", «matadas», "(a secas)", "ga ... y ga ..."): take the Vietnamese from the dialogue ("Tôi thử «bờ»… sông đã có ở câu trước:"). Where notes.es has an all-Spanish head, quote the Vietnamese sentence it comments on.
- chữ is "word" (syllable only for the metre of a verse line); a note holds no remark on "the lesson", "the week's thesis" or "the task". In an ex2 line the English «…» never encloses English: write "about", "safe" in "…".
- Lessons about Spanish speakers (33) follow shared.md: task.en keeps the Spanish-speaking classmate; the Spanish words the Vietnamese quotes stay, and the English note says what the same word does to an English speaker only where it is true (gateau, pin, chemise). "A pin for clothes", never "clothes pin" (a peg in American English).
- Read the Vietnamese before translating a clause: "Để tâm vào việc khác với đau tim…" is "paying attention to a matter is not the same as heart pain", not "a different matter"; "Em lắc" is "shook his head", not "gave a small shake".

## Rules added after week 6 (lessons 36–42)

- Write only the `en` lines and `notes.en`: never replace an `es` line or a `notes.es` note (036 note 16 es was overwritten with English); diff against HEAD for removed lines before finishing.
- A Vietnamese phrase quoted inside a line is translated in "…", with no «…» plus bracketed gloss ("«hơi cao» (a little high)", "«thôi nôi» (…)"); keep Vietnamese, without a gloss, only for a word the line defines or corrects (address words, "the word «mặc cả»"). A word-only quote in an ex2 line takes the plain English the blank needs.
- Translate what the Vietnamese says and no more: tầng ba is "third floor" (no counting from the ground), no "only", "whole", "of the workers", "just" the Vietnamese lacks; nhắc is "remind", báo trước is "notice"; the same Vietnamese word keeps one English (thực tế "reality", ngủ trưa "midday nap" not "siesta", mờ "hazy", phủ lớp "coating", củng cố "strengthen", kiện toàn "consolidate").
- A revision table copies the es form column exactly, translates every es meaning column (also where es has Vietnamese there), and has one true sentence under it about English; a note says nothing about "the lesson" or the translation ("English keeps one I", "closes the lesson").

## Rules added after week 7 (lessons 43–49)

- A note head is the Vietnamese words of the text, in the text's order, never a gloss, an arrow or a phrase only notes.es uses ("đường cơ bản" for "đường cao độ cơ bản", "Hỏi và ngã" for "Thanh hỏi và thanh ngã", "tránh cứng hóa", "«có bát, không công thức»"); where the es head is not in the text, quote the text. No Spanish word in a note ("autoinforme"), no "(lesson N)" repeated, and a "note M" reference is opened: a Nôm difficulty is Perfectionnement 59 note 6, not note 2.
- Inside an English quotation use single quotes ("I am not studying 'the tastiest dish'"); one narration tense, the past, also at the start of a scene ("sat up straight", not "sits"); a speaker with no stated sex gets no "his" or "her" (Tuấn bowed, not "bowed his head").
- One English per Vietnamese word across the week and the course: hội thảo is "seminar" (never "congress"), đặc giọng "timbre" against chất giọng "voice quality", từ láy "reduplicated word", hồ "lake" (also "shallow lakes"), bờ "bank", quán "place" where it is not a stall; a Vietnamese «…» quote in a revision line is translated, not left bare.
- A revision lesson's notes.en puts one true sentence under every table, as the earlier weeks do; table cells use English figures ("the seventeenth century", never "XVII"), and a revision line that quotes an earlier lesson keeps that lesson's wording ("please read the limits section" only where the Vietnamese has "phần").
- Do not add "people", "draft", "chapter" or "section" the Vietnamese lacks (phỏng vấn về quyền lấy nước, Bản thông cáo, mắt phương pháp), and translate a Vietnamese sentence as itself: "Bài này không dạy «hát» sáu thanh" is "does not teach how to 'sing' the six tones". When a replacement string occurs in both notes.es and notes.en, edit the English one only.

## Rules added after week 8 (lessons 50–56)

- Narrate in the past from the first event of the scene, also in a revision line ("sat", "laughed", "typed"), and keep the present only for a general statement; never leave "sits", "opens", "says" in a narrated scene. English place names carry no diacritics in prose (Hue, Nghe An, Ha Tinh, Dong Ba, Kim Lien), except in a line that explains the name itself.
- Never touch an `es` line or `task.es` (051 and 053 lost words from theirs), and never put Spanish in `task.en`. A Spanish word the Vietnamese line quotes (hoy, panadería, paté de hígado, no se salte) stays bare as the text has it; «…» is for Vietnamese only, and English quoted in a line takes "…".
- One English per Vietnamese word through the week: chén "small cup", khay "platter" (mâm "tray"), kho "stock", ký tự "characters" against chữ cái "letters" and chữ "words", giấy tờ "paperwork", thích "like", kém "weak", khách "visitor". dạ before a statement or after a question that is not yes-or-no is not "Yes" (050, 051), and giọng is always "accent".
- A revision lesson and a note say only what the lines show: the Saigon sister-in-law is not a "cousin" (056 notes), Hương does not translate, the narrator does; a sex the Vietnamese gives (anh kỹ sư) is "he", a role it leaves open is "they". Translate a Vietnamese line as it stands and report an error in it (a bracketed "=)))" called "three equals signs" in 055 and 056) rather than correcting it in the English.
- Count the model with `wc -w` on the whole model line, slashes and labels included (056: 27, not 25), and do not put a Vietnamese phrase in «…» plus an English gloss in the same line: translate it in "…" ("provincial" for quê, "correcting the accent" for sửa giọng).

## Rules added after week 9 (lessons 57–63)

- Narrate in the past from the first event of a scene, also in the bulletin and office-satire lessons (062: "set a record", "took place", "sent a reminder") and in revision lines; keep the present only for a general statement. An answer to a riddle or a word used as an answer is translated in "…" ("wind", "smell", "water", "school"), and «…» stays only where the line discusses the Vietnamese word (đi, ai cũng, kết thúc).
- Never add what the Vietnamese lacks: chắp tay is "clasped his hands" (not "in respect"), sai is "ordered", a daughter-in-law's bà is not "Grandma" unless the Spanish gives it; one English per Vietnamese word through the week (người ở "live-in servant", người làm "workers", bà phú hộ "the rich woman" in dialogue, notes and ex1, never "landlady" or "madam"; biết đi "knows how to walk"; đau "in pain", not "sick").
- An ex1 line whose Vietnamese has anh, bà, cô as a third person takes the bracket too ("a woman speaking of an older woman", "a man a little older"), and the English subject follows the Vietnamese (anh hỏi is "he asks", not "you ask"). In a revision lesson a table's two columns of English meaning are written in English; only a form column holds Vietnamese.
- A note carries no comparison with English you have not checked word for word (no "English riddles turn on verbs in the same way", no "English speakers use the same device") and no remark on the text or the narrator ("the text says"); state the fact. For ạ say what it does (adds respect to an older or higher person), never that English lacks a word.
- Translate a proverb as a whole sentence in the same shape everywhere it recurs (dialogue, ex2, revision): "Grind iron with effort and one day it becomes a needle", and its bent form in the same words.

## Rules added after week 10 (lessons 64–70)

- Narrate in the past through the whole scene, not past in some lines and present in others (067, 069, 070 mixed "He says" with "I paid"); the present stays only for a general statement and for the text of a quoted poem or lyric. A "has been / is" in the frame ("is writing", "was the refrain") follows the same tense as the first event.
- One English per Vietnamese word through the week and the revision: chén is "small cup" also in a poem and in the tea lines, từ láy is "reduplicated word" (never "doubled"), tiếng tàu điện is "the tram's clang" everywhere, sew is "sews" (not "stitches up") in 064 and in its revision line, and a greeting formula (Kính chào quý vị và các bạn) has the same English in the dialogue, ex2 and the revision. Do not add "dear listeners", "I would like to" or "very" the Vietnamese lacks, and keep "mới" ("did not come back until six").
- A place in its English form: Văn Miếu is "the Temple of Literature" in a line, kept in Vietnamese only in the note that explains the name. A "(Perfectionnement, lesson N, note M)" points to the note that really treats the word (the lục bát note of Perfectionnement 16 is note 4, not 3), and a "(lesson N)" is not repeated in the same note.
- Do not give the narrator's child or a role a sex the Vietnamese lacks ("speaking to her daughter" for mẹ and tôi), and do not claim what the lines do not show (a "young" presenter, "two different gourds" for bầu and bí, "the same at the start of each definition" when one là is mid-line).
- Count the task model with `wc -w` on the model without its leading "- " (068: 308, not 309), and put "in about N words (the model has N)" right after the verb of the instruction, never at the end of an unrelated clause. A revision table's English meaning column keeps "has not come back yet" where the lesson says chưa về.

## Rules added after week 11 (lessons 71–77)

- Narrate in the past through the whole scene, headline lists and revision lines included ("The fifth put the colon…", "He circled…", "Tùng decided: the photo would be…"); "has talked" for a news standfirst, never a pluperfect ("had talked", "had looked"). Present only for a general statement or a quoted text.
- One English per Vietnamese word through the week and the revision: người dân "residents" (the official formula "citizens" only in "put the citizens at the centre"), lập luận "reasoning", lỗi "error" (not "fault"), tiểu thương "small traders", quán "shop", khách "customers", lối thoát hiểm "escape route", câu "sentence" (not "line"), cụ thể "concrete", vơ đũa cả nắm "tar everyone with the same brush". A revision line or an ex2 line copies the English of the lesson it quotes (ex2 and dialogue disagreed in 074 and 075).
- Translate the Vietnamese headline, not the Spanish one: "Đề xuất cấm…" is a proposal, not a verb with no subject; lùi thời hạn is "pushes back deadline"; "Không chặt cây khỏe" takes no "We will". Add nothing the Vietnamese lacks ("to English", "will not", "emergency lane" for a route, "almost a native" for chuẩn như người bản ngữ, "his" for a Sơn or Tâm whose sex the line does not give), and keep a question a question (có nóng không is "will it be hot", not "will it not be hot").
- Notes: no claim copied from the Spanish that the lines do not show (language-centre slogans, "parenting forums", "no shared language", "em would sound paternal", "when they have the means"); no remark on the translation's own wording ("English takes the past"); a note on a term the exercises use (giật tít) must exist in notes.en if notes.es has it.
- Address brackets in ex1 follow the earlier form "(speaking of an elderly woman)", "(speaking of an older man)"; a calque in a rubric is a real English-speaker error the model does not show («Các tiểu thương là lo lắng»), and Vietnamese words named in a rubric take "…".

## Rules added after week 12 (lessons 78–84)

- Never add what the Vietnamese lacks: no "sorry" for «Dạ vâng ạ» (084), no "then", "help", "my dear" for cháu ạ (081, 083), no "tourists" for khách Tây (Western customers), no sex for a role the Vietnamese leaves open (ex1 brackets "a young relative to an elder relative", not "a niece"; "an elder relative", not "Uncle", for bác). Translate the Vietnamese verb: tắt máy "ended the call" against cúp máy "hang up", gọi "call" (not "ring"), đầu ngõ "entrance to the lane" everywhere in the week.
- A revision line quoting an earlier lesson copies its English word for word ("remember to come back and tell her…", "death anniversary", "called", "A hundred and forty-seven messages"); an exercise or revision line has the same English as the dialogue line it repeats (kê "set out", căng bạt "put up", "Remember to keep warm").
- Check who is who before writing a note or a revision sentence: Hằng is Bin's mother (not "his aunt"), the vegetable seller sits at the entrance to the lane (not "the market"), the Friday scene is an evening (not "afternoon"). A note says no "the English idiom keeps the rat" and no "the English leaves these words out": state the fact.
- Quoted Vietnamese phrases that only report speech are translated in "…" ("that's all", "nothing's wrong"), «…» stays where the line defines the word; an English quote never sits inside "…" with «…» around it (praised it: «Diện quá!»).
- A rubric calque is correct English for its gloss ("these greens are good", not "this greens"), and a calque that mixes address words by accident («Bạn đừng gọi cháu thế») is replaced by a real one («Bạn có hiểu chữ này không?»).

## Rules added after week 13 (lessons 85–91)

- A Spanish word or phrase the Vietnamese quotes (estaba escrito, el destino, tiene gracia, deber, lealtad, gratitud, amor, cariño) stays bare in the en: line, with "…" quotes; the note says what it means. A Vietnamese word the line leaves bare (duyên, tình, nghĩa, vô duyên) gets no «…» in en: keep «…» only where the Vietnamese has them. In a có duyên không phận line duyên is the bond, never "charm".
- Add nothing the Vietnamese lacks: thân mến is "Dear" (no "My dear"), cháu chào bác ạ is "Hello, sir" (no "evening"), nhờ Bình is "asked Bình" (no "his"), the proverb has no "whole" parcel, vẫn về is "come back all the same", and mừng thọ in a verb position is "celebrate … long life", not "birthday". A revision line copies the earlier English (Grandad, long-life feast, "into your own hands", "Miss you").
- Narration is past from the first event, also for the funeral address of 085 ("read the funeral address"); the mother's habitual saying may stay present. Chat lines follow the Vietnamese form: no capitals or stops where the Vietnamese has none.
- A note head is the es head exactly, never a longer or shorter stretch of the text (089 notes 6, 8, 10–14); a "(lesson N, note M)" is opened (lesson 6 note 5 is the microphone joke, not note 2). A note says nothing about the translation's wording ("the English formula is", "English keeps it as"), never "the nearest English word", and no claim the Vietnamese does not make (Người Việt tin, hoặc nói như là tin is about Vietnamese people, not the narrator).
- ex1 brackets: every third-person ông, bà, cô, anh, chị, ông bà ấy takes one ("speaking of a young woman", "speaking of an elderly couple"), a bracket goes before the final ? or !, and its direction is right (anh used to a man a little older is "to a man a little older"). A rubric calque is wrong Vietnamese for a real English sentence ("I am very proud of you" → «Bố là rất tự hào về con»), not a phrase the model shows.

## Rules added after week 14 (lessons 92–98)

- Give no sex the Vietnamese lacks, and none that only the Spanish gives: cháu is "grandchild" (not "grandson", "the boy"), cụ cố is "great-grandparent", Khải and kẻ viết bài này are named or "the writer" (never "he"), and a speaker's own words are in the speaker's person ("He said my sentences…", not "your", when Ngọc reports Hùng's em). Add no speaker tag the Vietnamese lacks ("Hùng said:").
- Translate the Vietnamese noun, not the Spanish one: áo is "garments", "dress" or "clothes" (never "jackets", "blouse"), tờ quảng-cáo is "advertisement", tiến độ is "schedule" in dialogue and in the revision, thư is "message", câu is "sentence", and a gloss the Vietnamese does not give ("a library" after «thư viện») goes. A line carries "back then", "your", "within" and "listening" where the Vietnamese has hồi ấy, của anh, trong, nghe.
- Narrate in the past in every scene, also at a tram stop, a ticket check and a revision line ("The tram pulled in", "climbed on"); keep the present only for a general statement or Ngọc's rule ("does not get through… come through intact").
- «…» only where the Vietnamese has «…», bare where it does not (the revision's tình trong như đã, mặt ngoài còn e is translated in "…"; «mong», «để», «giá mà», «một người bạn», «tôi – cô» keep «»); a Spanish word quoted in Vietnamese stays Spanish ("señores"), and no Spanish word (maestra, y luego) is left in an en cell or note.
- A revision table copies every Vietnamese cell of the es table, including the "where both agree" column; only meaning columns are English, and each quotes the lesson's English. An ex1 bracket ends with its own full stop after the bracket and says who speaks to whom with the right direction ("a woman to an older person" when she says em and is called chị).
