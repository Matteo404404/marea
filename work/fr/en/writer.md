# French for English speakers, Foundation: adding the English side

The French Foundation course (100 lessons) was written for Spanish speakers and already has an
Italian side. Your job is to ADD the English side to existing lessons, so that an English
speaker gets a course made for them. It is an adaptation, not a translation of the Spanish or
the Italian: every note, sound point and culture paragraph is rethought for an English reader,
made from the French. The French, the Spanish and the Italian stay exactly as they are.

## Read first, in this order

1. content/FORMAT.md (the lesson format).
2. The key content/fr/pronunciation.md, section "## For English speakers (English readers)".
   Learn its signs: sounds lines and notes quote sounds with exactly these (*stress*, a, ay,
   eh, ë, ee, oh, O, oo, ü, ø, œ, aⁿ, ehⁿ, oⁿ, œⁿ, ‣, y, ï, w, ss, z, sh, ž, g, ñ, k, ‿, (ë)).
3. The models: work/fr/en/foundation/001.txt and 002.txt. Same layout, same kind of notes,
   same English.
4. Every lesson already finished in work/fr/en/foundation/ (at least the two weeks before
   yours): reuse their English for the same French words, point back to their notes, match
   their voice.
5. work/fr/en/shared.md: the shared lines already made neutral for every reader.

Each file work/fr/en/foundation/NNN.txt already holds the whole lesson with `bases: es it en`;
`target/release/marea --check FILE` lists what the English side still lacks.

## What you add, and where

- `title.en:` right after `title.it:`. Revision lessons: "Revision".
- `en:` under every item of `dialogue:`, `ex1:` and `ex2:`, after the `it:` line and its
  `pron.it:` (before `refs:` where an item has one).
- `sounds.en:` right after the `sounds.it:` block, `notes.en:` after `notes.it:`, `culture.en:`
  after `culture.it:`, `aside.en:` after `aside.it:`, each with a blank line before it. Add each
  one exactly when the Spanish has it.
- `pron.en:` and `numeral.pron.en:`: never by hand; the tool adds them (see "Figured
  pronunciation").
- Never touch `voices:`, `refs:`, `kind:`, the French lines, the `[blanks]` or any `es` or `it`
  line. Free text is never hard-wrapped: each note, sounds point, culture paragraph and aside
  is one line.

## Translations (`en:`)

- Made from the French, not from the Spanish or the Italian. Natural, contemporary English in
  the register of the French. Spelling is British (colour, realise, neighbour, programme), as
  in all of Marea's English; words are ones British and American readers both understand.
  Where the two differ (a lie-in / sleeping in, to queue / to stand in line, a flat / an
  apartment, a mobile / a cell phone, the underground / the subway), the translation takes the
  British word and the note gives the American one once, in brackets.
- tu and vous are both "you": English cannot show which. In the dialogue add nothing. In `ex2`,
  where the blank depends on tu or vous (tu es / vous êtes, ton / votre, te / vous, an
  imperative), end the line with "(to a friend)", "(formal)" or "(to several people)"; where
  the speaker's gender decides the blank (française, allée), "(a woman speaking)" or "(a man
  speaking)". Nothing else goes in brackets after an `ex1` or `ex2` translation.
- The word-for-word sense goes in round brackets at most where the `es:` or `it:` line has
  one, and only if English differs from the French: "My name is Claire (I call myself
  Claire)", "Pleased to meet you (enchanted)". Brackets hold only that literal sense, in
  English: never a note, a grammar label or a French word. Never use square brackets in an
  `en:` line.
- Place names in their English form: Paris, Lyon, Marseille, Bordeaux, Nice, Strasbourg,
  Toulouse, Normandy, Brittany, Burgundy, Corsica, Brussels, Geneva; Seville, London (Londres),
  Valencia (Valence said by a Spaniard). French street and square names stay French (place du
  Tertre); a place name that is a common noun gets its meaning (aux Puces = at the flea market).
  Personal names stay as they are.
- A word keeps one translation in the dialogue, notes and exercises of a lesson.
- `ex2` `en:` is the full English sentence, a plain translation. It must settle the one answer
  of each blank: English hides gender, number and tu / vous, so add the hint above where the
  blank needs it.
- No French words used as English words in English prose, beyond those English has adopted
  with the same sense (café, croissant, baguette; not menu, see the false friends). Quoted
  French words are examples and keep their accents.
- English quotation marks are "…", without the French inner spaces; the French spacing stays
  only in French lines and in French quoted inside a note («Bonjour», « Vous venez ? »).

## `sounds.en`

One to three points, the same French sounds as `sounds.es` and in the same order, written for
English ears and quoting figures with the key's English signs (copy a word's figure from its
`pron.en` line, or run `python3 -I work/tools/figure_fr.py --base en --say "word"`). Compare
with English words, never Spanish or Italian ones. What English speakers need:

- the stress on the last syllable, light and even, against the English habit of stressing the
  first syllable (Paris pa*ree*, not "PA-ris"; restaurant rehstoh*raⁿ*); unstressed vowels keep
  their full sound: only ë is weak (English madam swallows its second a, French ma*dam* does
  not); written accents (é, è, à) never mark the stress;
- pure vowels: ay and oh stay still, never "ay-ee", "oh-oo" (café ka*fay*, beau boh);
- the letters not said, the h never said (hôtel oh*tehl*), no th (thé tay);
- ü against oo (vu vü / vous voo, rue rü / roue roo), eu (ø, œ), the mute e (ë), the nasal
  vowels (no n, no ng: bon is boⁿ, not "bong");
- ay against eh (les lay, lait leh); O for the open o;
- the r in the throat, and always said after a vowel, where many English speakers drop it (mère
  meh‣r); j and ge as ž, the s of pleasure, never the j of jam; ch as sh; qu as k, never kw;
  gn as ñ; p, t, k with no puff of air; the clear l of leaf, never the dark l of milk;
- s against z between vowels (poisson pwa*ssoⁿ*, poison pwa*zoⁿ*) and the ss sign; liaison (‿),
  a little like the n of "an apple"; elision, required, like I'm and don't.

## `notes.en`

Keep the French points of `notes.es`, in the same order and with the same numbering where
that makes sense, but rethink each note for an English speaker:

- Drop or replace what is only about Spanish or Italian: ser / estar, the personal a, usted and
  Lei, Spanish or Italian false friends (embarazada, salir / salire, gara...), "como en
  español", Italian double consonants, comparisons with Spanish or Italian words. Do not
  translate them.
- Spain or Italy in a note become Britain, Ireland, the United States... only when the point
  still holds and you are sure of it; otherwise rewrite the note without the comparison. A
  dropped note leaves no gap: renumber 1, 2, 3...
- Where French and English agree, say so in a few words, so the learner trusts the likeness
  (the subject is always said, as in English; "turn a deaf ear" has the same image). Only where
  a learner would expect a difference: never as a filler after every note. Never invent a
  contrast; never state an English fact you are not sure of.
- Add what English speakers really get wrong, when the lesson's French shows it (list below).
  A note comments only on words of its own lesson.
- "(lesson N)" names the lesson where the quoted French first appears in a dialogue line:
  check it with `python3 -I work/tools/first_seen.py work/fr/en/foundation 'words'` before
  writing it. Keep the Spanish note's lesson numbers when the reference is the same.
- Grammar terms in English: the partitive, the auxiliary, the subjunctive, the past
  participle, liaison, elision. French tenses by their French names, the English tense beside
  them: the passé composé, the imparfait, the plus-que-parfait (past perfect), the futur
  proche, the passé simple.
- Notes never speak in the first person and never comment on the brief, the plan or your
  choices.

### English contrasts to use (when the lesson reaches them)

- Gender: every noun is masculine or feminine, things too (un café, une eau); "it" is il or
  elle. Learn each noun with its article. Adjectives agree in gender and number (une voiture
  verte, des livres verts), where English adjectives never change; the plural is often only
  heard in the article (le livre / les livres).
- Articles where English has none: general statements (j'aime le café = I like coffee, les
  chats = cats), abstract nouns (la vie), languages (le français), days for a habit (le lundi =
  on Mondays). No article for a job after être: il est médecin = he is a doctor.
- Partitive: du, de la, des = "some", "any" or nothing in English, but never left out: je bois
  du café = I drink coffee; de after a negation (pas de lait = no milk) and after a quantity
  (beaucoup de pain = a lot of bread).
- tu and vous for one "you": tu for a friend, a child, a relative; vous for a stranger, at work,
  in a shop, and for any group; the verb and the possessive change (tu es / vous êtes, ton /
  votre). When in doubt, vous.
- Subject pronouns always said, as in English (agree). But on is the everyday "we" (on y va =
  shall we go?), and also "people", "you", "they"; it is not the formal English "one".
- ne ... pas around the verb, around the auxiliary in the passé composé (je n'ai pas vu); ne pas
  together before an infinitive; speech drops the ne. No "do" in French: je ne parle pas = I
  don't speak; est-ce que tu parles ? = do you speak?
- The present covers the English simple and continuous forms: je mange = I eat, I'm eating.
- depuis and ça fait ... que with the present, where English uses the present perfect: j'habite
  ici depuis deux ans = I have lived here for two years. Never the passé composé there.
- The passé composé covers the English simple past and present perfect (hier, j'ai mangé =
  yesterday I ate). Auxiliary être with the verbs of moving and becoming (aller, venir,
  arriver, partir, entrer, sortir, monter, descendre, rester, tomber, naître, mourir, devenir,
  revenir, retourner) and all reflexive verbs, with the participle agreeing with the subject
  (elle est partie); avoir otherwise, with the participle agreeing with a direct object placed
  before (les photos que j'ai prises). The imparfait for "was ...ing" and "used to".
- Object pronouns before the verb: je le vois = I see him; me, te, nous, vous before le, la,
  les, but le, la, les before lui, leur (je la lui prête). en and y have no English word: j'en
  veux deux = I want two (of them), j'y vais = I'm going (there).
- avoir where English says "to be": j'ai vingt ans (I'm twenty), avoir faim, soif, froid,
  chaud, peur, raison, tort. Weather with faire: il fait froid = it is cold.
- Subjunctive after il faut que, je veux que, pour que, bien que, avant que, where English
  often has an infinitive: je veux que tu viennes = I want you to come (never «je veux toi
  venir»). si takes the present or the imparfait, never the future or the conditional (si
  j'avais = if I had), as in English.
- Possessives agree with the thing owned, not the owner: sa mère = his mother or her mother;
  son livre = his book or her book.
- Prepositions never at the end: avec qui tu parles ? (who are you talking to?), never «qui tu
  parles avec ?». à / en / au with places: à Paris, en France, au Canada.
- No capitals for days, months, languages and nationality adjectives: lundi, janvier, le
  français, un livre français (but un Français, a Frenchman).
- Most adjectives after the noun (une voiture rouge); a few short ones before (beau, bon,
  grand, petit, jeune, vieux, nouveau, joli).
- savoir (a fact, how to) and connaître (a person, a place) for one "know"; jouer à (a game)
  and jouer de (an instrument) for one "play".

### False friends for English speakers (checked; use them when the word comes)

| French | means | not |
|---|---|---|
| actuellement | currently, at the moment | actually (en fait) |
| la librairie | the bookshop | the library (la bibliothèque) |
| assister à | to attend | to assist (aider) |
| attendre | to wait (for) | to attend (assister à) |
| rester | to stay | to rest (se reposer) |
| sensible | sensitive | sensible (raisonnable) |
| la location | renting, hire | a location (un endroit) |
| éventuellement | possibly, if need be | eventually (finalement) |
| blesser | to injure, to hurt | to bless (bénir) |
| la journée | the day, its length | a journey (un voyage, un trajet) |
| le coin | the corner | a coin (une pièce) |
| le crayon | the pencil | a wax crayon (un crayon de cire) |
| le préservatif | the condom | a preservative (un conservateur) |
| la monnaie | change, a currency | money (l'argent) |
| gentil | kind, nice | gentle (doux) |
| prétendre | to claim | to pretend (faire semblant) |
| demander | to ask | to demand (exiger) |
| la lecture | reading | a lecture (un cours, une conférence) |
| large | wide | large (grand) |
| la cave | the cellar | a cave (une grotte) |
| le car | the coach | a car (une voiture) |
| la phrase | the sentence | a phrase (une expression) |
| le raisin | grapes | raisins (les raisins secs) |
| la prune | the plum | a prune (un pruneau) |
| la déception, déçu | disappointment, disappointed | deception, deceived (tromper) |
| passer un examen | to sit, to take an exam | to pass it (réussir un examen) |
| supporter | to put up with, to bear | to support (soutenir) |
| le stage | the internship, the training course | a stage (une scène, une étape) |
| le collège | lower secondary school | college, university (l'université) |
| le menu | the set menu, a fixed-price meal | the list of dishes (la carte) |

Words English took from French with the same sense (rendez-vous for a meeting, déjà vu,
voilà, café, croissant) agree: say so briefly when they come. Any other false friend you cite:
be sure of both meanings, or leave it out.

## `culture.en` and `aside.en`

Adapted for an English-speaking reader, not word for word: the same facts about France,
compared with Britain, Ireland or North America only where the comparison is true and useful
(service is included in French prices; Ascension Day is not a holiday in Britain or the United
States). English speakers live in many countries: never generalise about "the English" or
"Americans" beyond what you are sure of. Drop remarks centred on Spain or Italy. Never invent a
fact, a habit or a figure; when unsure, leave the comparison out.

## Revision lessons (7, 14, 21 ...)

`notes.en` is the English version of the Spanish recap: same sections, same tables with the
same French examples, English headings and an English meaning column; figures in the tables
with the key's English signs, copied from `pron.en` lines or from `--say`. Spanish-only remarks
(ser / estar...) become the English point or go. A table always states where French differs
from English (mes neveux = my nephews: no capital, plural heard only in the article).

## Figured pronunciation (`pron.en`)

Run `python3 -I work/tools/figure_fr.py --base en work/fr/en/foundation/NNN.txt --write` after
the English side is in. It adds `numeral.pron.en` and a `pron.en` under every item that has a
`pron.es`, and nowhere else: each is the `pron.es` line converted to the English signs, so it
shows the same words and keeps every hand correction of the Spanish line (tous said tu or tus,
plus said plü or plüs). Never write or edit a `pron.en` line by hand. If a `pron.es` line looks
wrong to you (a word figured against the key), leave both lines and name the word in your
report. Reading a Spanish figure quoted in `notes.es`: e = ay, è = eh, i = ee, o = oh, u = oo
(w before a vowel), y = y (ï after a vowel with none following), èⁿ = ehⁿ, s after a vowel = ss,
gu before e or i = g; the other signs are the same.

## Commands you may run

- `target/release/marea --check work/fr/en/foundation/NNN.txt`: it must print only
  "ok, 1 lessons" (no problem, no `gap:` line).
- `python3 -I work/tools/figure_fr.py --base en work/fr/en/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_fr.py --base en --say "French words"`
- `python3 -I work/tools/first_seen.py work/fr/en/foundation 'words'`
- grep and reading files.

Strict limits: edit only your own lesson files, and in them only the English lines. Never
touch src/, content/, work/tools/, this brief or any other file. Never run git or cargo. Never
open any PDF or reference course book.

## Review checklist (writer before finishing; reviewer after)

1. The French, `voices:`, `refs:` and every `es` and `it` line are unchanged.
2. No Spanish or Italian left in any English line (no ¿ ¡, usted, Lei, "as in Spanish",
   Spanish or Italian words, Spanish or Italian city names).
3. Every note was rethought for an English speaker: no Spanish-only or Italian-only contrast
   left.
4. Every false-friend claim is true in both languages; every "agree" claim too.
5. Every "(lesson N)" is true: the quoted French is in a dialogue line of lesson N, and not
   earlier (first_seen.py).
6. Every figure quoted in sounds.en, notes.en and tables is in the English signs (no plain e,
   è, i, u or o of the Spanish figure) and matches the `pron.en` lines or `--say`.
7. tu / vous hints and gender hints in ex2 wherever the blank needs them, nowhere else; ex2
   English settles each blank.
8. English natural and correct, British spelling, no calques from the Spanish or Italian.
9. Culture and aside: no invented facts; comparisons true.
10. `--check` prints only "ok, 1 lessons".

## Report

Briefly, per lesson: the checker output; the notes you dropped, replaced or added against
`notes.es` (one line each, with the reason); the false friends and English contrasts you used;
any `pron.es` word that looked wrong; anything you were unsure of (a fact, a translation, a
figure). Mismatches between `voices:` and the speaker's French gender go on the first line.

## Rules carried over from the Italian weeks (fr/it, 2026-12-01)

These were added to the Italian briefs after their weekly reviews; they hold for English too.

- If the Spanish side states something false about the French (a sound, a gender, a form),
  write the English side correctly and say so in your report. Every grammar claim is checked
  against the French: no impossible forms ("ne est pas"); cette is the feminine of ce.
- French forms quoted in notes are copied exactly from the dialogue (jouait, not joueait).
- If a Spanish note comments on a form that is not in the dialogue, write the English note on
  the real line and say so in your report.
- Comparisons with English-speaking countries must be true, not inherited from the Spanish
  side's comparison with Spain.
- le café as a place is "the café" (aller au café = to go to the café); un café as a drink is
  "a coffee", an espresso.
- aller + infinitive is the futur proche, like "going to" (je vais manger = I'm going to eat):
  here French and English agree.
- French contractions are only au, aux, du, des: sur le, dans le, pour le never contract.
- Before saying a French word does NOT mean something, check it (enfin is also "in short",
  "well").
- Translate the place the speaker means: Valence said by a Spaniard is Valencia, Londres is
  London.
- Drop sound points that are no problem for English speakers (the b / v of Spanish, the
  Italian double consonants): do not keep them as filler. English has v, z, sh and the sound
  of ž inside words.
- Professions: write the job as English says it (she is a doctor), and explain the French
  feminine (la médecin, l'avocate) only where the dialogue has it.
- Do not invent false friends nobody would confuse: a false-friend note needs a real English
  word that looks the same and means something else.
- If the voices: line says a speaker is a woman but the French uses masculine forms for her
  (Tout seul, je suis allé), keep the English consistent with the French and report it on the
  first line.
- Spanish or Italian false-friend warnings (verre / vaso, gara / gare) have no place in English
  notes: keep only traps English speakers have.

## Rules added after week 1

- A literal bracket goes inside the question, before its mark: "How are you (that goes)?", "Anything else (and with that)?", never after the "?".
- An `ex2` translation uses the same structure as the French blank: c'est is "it's", never "there is"; the dialogue line and the ex2 line of the same French use the same English.
- Name the exact letter or word in a sound note ("the final e of j'habite is not said", not "the e of je"), and say what a form does only if it is true of it (des does not show gender).
- Do not copy the Spanish "(lesson N)" for two things at once: check each quoted form with first_seen.py (c'est is lesson 1, je m'appelle lesson 2).
- When a word English has borrowed comes up (croissant, baguette), say so in one short sentence, as the brief asks.
- A French form quoted in a note agrees like the French would: Chère Claire, Cher Pierre (checked by the coordinator after week 1).

## Rules added after week 2

- Check every "(lesson N)" with first_seen.py, also for words like aussi (lesson 1, not 6) and beaucoup de (lesson 3, not 9): the Spanish numbers are not reliable, and an exercise sentence is not a dialogue line.
- A note comments on the real dialogue line: un peu stands alone in lesson 12, so un peu de farine is introduced as the exercise form, not as a dialogue quote.
- Check grammar claims before writing them: du and de la both become de l' before a vowel; do not say de l' works "as du does".
- Translate what the French says, adding nothing (des verres is "glasses", not "glasses clinking"), and keep one English word per French word across dialogue and exercises (la cuisine = cooking in both).
- Do not claim a false friend or a national comparison you cannot verify (English bureau, British mealtimes): cut it. Use the same British word for the same thing everywhere, with the American one once in brackets (dessert needs none).

## Rules added after week 3

- A "(lesson N)" for a form is the lesson of that exact form: grand is lesson 10 but grande is lesson 17, aux is lesson 18 (au is lesson 6), pourquoi is lesson 3; a word seen only in a revision or an exercise (mon amie) is cited as "the lesson 14 revision", not as a dialogue.
- A figure quoted in a sounds point is copied from `--say`, not typed from memory (anniversaire is aneevehr*seh‣r*, profond is proh*foⁿ*).
- Two French words never share one English word in a lesson (content = pleased, heureux = happy); an English sentence must read naturally ("The bus goes past, next to the school", "Are you having a coffee?"), not word by word.
- A note comments only on words of its own lesson: no faire les courses in a note on aux Puces. Never write an English contrast you cannot check ("You're going when?"); say that English keeps the question word first.
- Give the American word once in brackets when a British one is used (cinema, mobile); say what is written and what is said about a silent letter (the d of attend is written, not said).

## Rules added after week 4

- A sound note names what is said as well as what is silent: the -es of chaussures is silent but its r is said (shoh*ssü‣r*); never "the final s is not said" for a word that ends in r.
- Cite the lesson of the exact form quoted (prends is lesson 8, prenez lesson 16; je ne peux pas is lesson 18, not 27), and never say a form "is as in lesson N" without checking it in first_seen.py.
- A note never promises ("we will come back to it") and never adds a fact that is not in the lesson (a letter is une lettre, la livre is a pound): comment on the lesson's own words.
- Translate the tense the French uses (on arrive fatigués is "we arrive tired", not "we'd arrive"), and use a plain British phrase for the weather ("The weather's nice", not "It's nice out").
- When a dialogue verb is a false friend from the table (rester, attendre), write a note for it; a sound point must be a real English difficulty (toujours: the final r), not a spelling remark such as a double letter.

## Rules added after week 5

- A sound note quotes the figure of the sound said, not the spelling (the -ille of Séville is eel, not "il"), and names the real letters (the oû of août); never a double-letter remark, and never a point already made in the same lesson.
- Translate the verb the French has: je cherche dans mon agenda is "I'm looking in my diary"; il a son téléphone is "he has his phone", with nothing added ("on him").
- An ex2 blank that depends on tu or vous needs the hint even when the French subject shows it (Tu regardes [ton] écran: "(to a friend)"); possessives ton, ta, tes agree with the thing owned.
- A note names only the words of its own lesson (no seasons in a lesson on August, no personne before it appears) and never makes up an English contrast (maintenant / maintain, "What do you do?"); do not add a filler "as in English" where nothing would be expected to differ.
- A dialogue word from the false-friend table (attendre, journée) gets its note in that lesson; a borrowed word (week-end, rendez-vous) is named in one short sentence.

## Rules added after week 6

- Never state a contrast that does not exist ("French puts no article before mon" when English "my" has none either; "sur le never contracts"): if English and French agree, say nothing or say so once where a learner would doubt it.
- content is "pleased" in every lesson (heureux is "happy"); boire is "to drink" and répondre "to answer"; a French sentence keeps the same English word in the dialogue and in ex1 / ex2 (répondre à: "answer", not "reply").
- depuis with the present is the English present perfect, usually continuous: "I've been closing on Mondays since last year", never "I have closed". Translate the verb the French has: Vous prenez quelque chose ? is "Are you having something?", not "Would you like something?".
- A dialogue word from the false-friend table (rester) needs its note in that lesson; a false friend must be a real English word that is the same (do not invent désolé / desolate). A sound note names the letters said and silent exactly (the p and s of -temps; -ending -ment is one nasal, not two) and the figure must be from --say.
- Cite the real lesson of the exact quoted French (papa aime les petits cadeaux, not "les cadeaux"); a si used as "yes" after a negative question gets a note when the dialogue has it; a revision note never promises ("will come by itself").

## Rules added after week 7

- A note that explains a French word never says it is "not" an English word it is not confused with (taper is "to type" or "to tap" as well as "to press"): say what it means in the lesson, nothing more. Do not add a false friend nobody would confuse (d'occasion / occasion).
- Translate the French word, adding nothing: posés is "placed", not "propped"; "Celle de ma voisine" answers "My neighbour's", not "From my neighbour's"; no "so" for a French sentence that has none (il reste au lit, donc: "then", once). A whole French question stays one English question ("Has it done a lot of kilometres, and does it make a noise...?").
- A note comments only on words the lesson uses: no détester, ceux-ci or other forms that are not in the dialogue or exercises. Never claim "English does the same" unless it is true of both words (English "the one" can stand alone); never claim "outside France" or "on British homes" for a habit you cannot check.
- A grammar claim in a revision table must fit every example in the table (devoir + être is a guess in il doit être malade and an obligation in je dois être à Lyon); a sound note names the figure of the sound said (-ss- is ss), never "double ss".

## Rules added after week 8

- A dialogue word from the false-friend table (gentil, rester) gets its short note in that lesson, referring back to the lesson where it was first explained; a new British word (maths, hob) gets its American word once, unless an earlier lesson already gave it.
- Never put a participle gloss like "could" or "managed" on a participle: pu is "been able to", fallu is "to be necessary" (il a fallu is impersonal, so the ex2 line is "It was necessary to ...", not "He had to").
- Translate quand même as "all the same" once, never with an extra "still"; keep a question's own subject (qu'est-ce que tu prépares ?, not tu prépares), and add no "up", "there" or "so" the French does not have.
- Check a savoir, devoir or similar lesson number with first_seen.py on the exact form (je sais is lesson 9), not the Spanish number; do not add a comment on forms the lesson lacks (dû).
- A revision table that has no English contrast needs one true sentence on how French differs (quel / what never changes; faire for the weather).

## Rules added after week 9

- Never claim a word is unrelated to an English one without checking (couch comes from coucher): say what the French word means and stop. Never write "as English does" for a French feature English lacks (si for "yes" after a negative question).
- tout à l'heure is "earlier" or "a little while ago", never "just now" (that is venir de). Cite the lesson of the exact quoted form (je me lève is lesson 3, toute la journée lesson 30, "pense à moi" is not in any dialogue), and never say a stress pronoun means more than it does (lui after a preposition is "him" only).
- A dialogue word from the false-friend table (journée, demander, rester) gets its short note in that lesson, pointing back to the first lesson; a borrowed word (week-end) is named in one sentence, with the American form of a British word once (jumper / sweater, at weekends / on weekends).
- Explain avoir for age and fear (j'avais six ans, j'ai peur) and verbs where the English subject differs (ça me plaît) in a note when the dialogue has them; a sound note names the letters said and silent exactly (vient: -en is the nasal, t silent).
- A revision table never repeats an example row; a note about la carte says "list of dishes" (menu is the set meal), and "ne ... pas goes round the auxiliary" needs no "as in English".

## Rules added after week 10

- Name tenses by their French name (the imparfait, the futur simple), and call a form by its true stem: viendrai is the stem viendr- + -ai, not "venir + -ai".
- Do not invent a note that adds a false friend nobody would confuse (envie / envy) or an English claim you cannot check ("English says 14 July with no article": spoken English says "the fourteenth of July").
- A French word keeps its own English word: voulais is "wanted" (never "was after"), le pain is "the bread", chantier and travail get two different words; use "straight away" for tout de suite, as lesson 57 does.
- Cite the lesson where a grammar point was first met (dont is lesson 65, not 68), a form seen only in exercises as "the exercises of lesson N", and add a short note when the dialogue has plaire (ça me plaît, ça nous plaisait) or an impersonal il (il fallait).
- In a revision table, translate the French subject of the row (il était en colère is "he was angry") and say in the text where French and English differ, without false claims.

## Rules added after week 11

- A revision table's English column holds the English meaning of the row (the apples you sold me), never a grammar remark; put the rule in the text under the table. Translate the row's own subject (la ville avait été allemande: the city had been German).
- Never carry over a Spanish remark into English ("never le la", "il is it" claims): if a point only concerns Spanish, drop it. A note about the negative imperative quotes a real imperative (ne le notez pas), not ne le vois pas.
- Never write "never" for an English pattern that has exceptions ("If you will finish"): say what English does ("If you finish, you'll have...").
- A dialogue word from the false-friend table (attendre, rester) or a word already explained (agenda, lesson 30) gets a short note pointing back; une histoire is "a story" in one lesson and "history" in another, say which.
- Do not add a literal bracket that the es or it line does not have as a round bracket; keep tous les samedis and chaque samedi both "every Saturday" and ex1, ex2 and the dialogue on one English phrase.

## Rules added after week 12

- Quote in a note the exact dialogue form (Molière est né à Paris, not Il est né), and give a job after être its article rule where the dialogue has it (était tapissier = "was the king's upholsterer").
- An imparfait of repeated action is "made" or "used to make" in English, not "were making"; the passé composé of a question is "you didn't think about it", not "you haven't thought".
- Translate what the French says: tant mieux pour vous is "so much the better for you" (not "lucky"); le bleu is "the blue cheese"; une odeur particulière is "a distinctive smell".
- Never state an English habit you cannot check ("a company is it", "beddy-byes"); cut it. In a revision table the English column translates the row's own sentence (sont fermés depuis trois jours: "are closed"), and a rule about on or the passive quotes an example that is in the table.
- A new British word (le linge = the washing) gets its American word once in a note.

## Rules added after week 13

- Cite the lesson of the exact quoted form with first_seen.py, never the Spanish number (Vous êtes seul is lesson 38; depuis with the present is lesson 16).
- A French sentence with no "now", "still" or "do" gets none in English (Je comprends mieux sa plainte: "I understand his complaint better"); a conditional of hearsay (il s'agirait) is "it seems to be" or "apparently it's", never a literal "it would be".
- Two French words never share one English word (émouvants and bouleversante: "moving" and "overwhelming"); keep one singular or plural (une réplique: "my line").
- Do not call a word a false friend when no English reader would confuse it (l'essence); a note on si after a negative question says French needs si, never oui, and does not claim English does the same.
- In a sound note, quote the letters said (sc before e is one ss sound) and not a comparison the word cannot support; a note on avoir l'air, avoir peur and depuis + present is due when the dialogue has them.

## Rules added after week 14

- Every French word keeps its own English word: la carte is "the list of dishes" and le menu "the set menu" (never both "menu"); faire plaisir is "make happy" in the dialogue and in the notes ("that makes me very happy", not "pleases me"); sans doute is "probably", never "no doubt".
- Translate the whole French line: Et vous payez comment ? needs "And how are you paying?" before the answer; add no "in" or "so" (dormir is "sleep", not "sleep in"; Tu tricherais, alors ? is "You'd cheat, then?"); aimer courir is "like running" as in the earlier lessons.
- A note never claims a French form comes from the ils stem when it does not (fass-, veuill- are irregular), and never says what English "just", "after" or "addition" cannot do without checking ("English often uses the present perfect after after").
- A Spanish-centred lesson (false friends, words passed into Spanish) gets an English note on what the English reader sees: say only what is true of English (constipé and embarrassé are the same words), and cite no etymology you cannot check.
- A dialogue line whose French is in Spanish still needs its en: line (098, Burgos); run --check before finishing.

## Rules added after week 15

- Translate the French verb, not what the situation suggests: parlent is "talk" (not "broadcast"); a set phrase gets a natural English equivalent, never a word-by-word calque (Bonne continuation is "All the best for what comes next", not "Good luck with carrying on"), the same in the dialogue and in ex2.
- A note names only words of its own lesson (no commissaire in a note on Maigret) and never claims what English "information" or another English word cannot do; say what the French word means here and stop.
- A false friend (ancienne / ancient) is stated as what each word means ("earlier" against "very old"), never as "a different word in English".
- Quote the dialogue form in a grammar note (le français ne s'arrête pas, not the exercise sentence), and cite a pronoun by the lesson where it first appears in a dialogue (en: 59).
