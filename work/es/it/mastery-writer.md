# Spanish for Italian speakers, Mastery: adding the Italian side

The Mastery course (100 lessons, C1 → C2, Spanish of Spain) was written for English speakers.
You add the Italian side to the existing lessons, as the Foundation and Perfectionnement
writers did: an adaptation for an Italian reader, made from the Spanish, not a translation of
the English side. The texts stay; notes, false friends, contrasts, tasks and rubrics are
rethought for Italians.

## Read first

1. work/es/it/perf-writer.md, and through it work/es/it/writer.md: everything in them applies
   (translations, register, notes rethought for Italians, Italian contrasts and false friends,
   the review checklist, every rule carried over), except pron.it, sounds and the figure tool.
   The rules most often broken are listed again at the end of this file.
2. content/FORMAT.md: `tasks:`, `task.X`, `rubric.X`, `refs:`.
3. work/es/en/mastery-writer.md, section "Shape": what a Mastery lesson is (the text, the
   notes headed "(sentence N)", ex1, ex2, the tasks, the revision lessons). You write no
   Spanish, but its rules on notes, tasks, references and blanks apply to your Italian.
4. The models: work/es/it/mastery/001.txt and 002.txt (the Italian side complete), and the
   finished Italian weeks before yours (at least the previous week).

## What you add, and where

- `title.it:` right after `title.en:`. Revision lessons: "Ripasso e note".
- `it:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `en:` (before
  `refs:`).
- `notes.it:` after the `notes.en:` block, with a blank line before it.
- `task.it:` right after `task.en:` and `rubric.it:` right after `rubric.en:`, for every
  task.
- `aside.it:` only where `aside.en:` exists (lesson 49: the Mastery wave is «l'onda della
  Padronanza»; from lesson 50 each lesson brings back the lesson n − 49, and the learner
  rewrites its Spanish from the Italian).
- No `pron.it`, `numeral.pron.it`, `sounds.it` or `culture.it` lines.
- Never touch the Spanish lines (the text, the exercise sentences, the task's model answer),
  `voices:`, `refs:`, `kind:` or any `en` line. Free text is never hard-wrapped.

## Translations (`it:`)

- Made from the Spanish, in natural Italian of Italy and in the register of the Spanish: an
  essay, a formal letter, a debate, a poem, a slangy chat each stay what they are. tú → tu,
  usted → Lei (La, Le, Suo, with a capital), vosotros → voi, ustedes → voi (Loro only in a
  very formal address, the same through the text); one form per speaker.
- An essay about tú and usted (lesson 1) speaks of «il tu» and «il Lei»: tratar de usted =
  dare del Lei, tutear = dare del tu.
- An idiom gets its real Italian idiom when Italy has one (sacar de quicio = far uscire dai
  gangheri); never an invented one. A literal sense in brackets only where the `en:` line has
  one: «(letteralmente: …)».
- ex1: from lesson 50 the learner rebuilds the Spanish from your Italian. Where the Italian
  cannot show whether Spanish has tú, usted, vosotros or ustedes (no verb or pronoun of
  address, or a voi that could be either vosotros or ustedes), end the line with «(a un
  amico)», «(a degli amici)» or «(formale)»; where the Italian shows tu or Lei, or the Spanish
  has no address at all, add nothing.
- ex2: the plain Italian sentence; it settles each blank.
- Quoted Spanish formulas the line is about stay Spanish in quotes (sus «le ruego» y sus
  «quedo»); other quoted Spanish is translated, and a quoted formal letter gets the Italian
  formulas (Estimado señor Medina = Gentile signor Medina; Un cordial saludo = Cordiali
  saluti; Le escribo para comunicarle = Le scrivo per comunicarLe). Headlines, signs and
  subject lines are translated.
- Places in their Italian form (see writer.md); people of history by the name Italians know;
  works by their Italian title only where you are sure of it (Don Chisciotte, Cent'anni di
  solitudine, La casa di Bernarda Alba), otherwise the Spanish title.
- Verse and songs (any poem, the Bécquer rhyme of lesson 65): one Italian line per Spanish
  line, meaning first; no rhyme hunting.

## Notes (`notes.it`)

- Numbered one to one with `notes.en` (notes and tasks cite "nota N"). Each starts with the
  same Spanish words and "(frase N)", "(frasi 11 e 15)", "(titolo)", "(ultima riga)".
- Rethink each note for an Italian; never translate the English one. English equivalents
  become Italian ones; English false friends become Italian ones (only real ones, checked in
  both directions) or go; English contrasts that Italian shares with Spanish become a short
  "qui spagnolo e italiano vanno d'accordo" where a learner would expect a difference.
- Many English-side contrasts are agreements for Italians: como si + congiuntivo = come se +
  congiuntivo; nada que + congiuntivo = niente che + congiuntivo; servir para que = servire
  perché; usted with the third person = Lei; en boca de = in bocca a; pretender ser =
  pretendere di essere; eventual = eventuale. Say so briefly.
- Italian traps to use when the text has them: haber where Italian has essere (hubiera
  llegado = fossi arrivato), no participle agreement; tardar en (tardare a), cosa de (roba
  da), cambiar de (cambiare), soñar con (sognare), casarse con (sposarsi con, sposare);
  pretender algo = mirare a, not pretendere qualcosa (exigir); rogar que + congiuntivo where
  Italian says pregare di + infinito; the Spanish le of courtesy written lower case where an
  Italian letter writes Le; Spanish letter formulas with no Italian twin (Estimado, Atentamente,
  Un cordial saludo, Quedo a la espera) and the Italian calques an Italian writes by mistake
  («Gentil señor», «Distintos saludos», «Egregio señor»); the subjunctive after cuando for
  the future; the preterite where Italian speech says passato prossimo.
- References: "(Foundation, lesson N)" → "(Fondamenti, lezione N)", "(Perfectionnement,
  lesson N, note M)" → "(Perfezionamento, lezione N, nota M)", "(lesson N, note M)" →
  "(lezione N, nota M)". Course names in Italian: Fondamenti, Perfezionamento, Padronanza
  ("questo corso"). Open every cited lesson in work/es/it/foundation/,
  work/es/it/perfectionnement/ or work/es/it/mastery/ and check that its text has the words
  and that nota M of its notes.it treats them (before those Italian sides exist, check the
  English note of the same number); a new reference you add follows the same check (grep).
- Notes are Italian: Spanish only in quoted examples and the Spanish tense names where they
  help (pretérito indefinido, pluscuamperfecto de subjuntivo) with the Italian tense beside
  them; "Attenzione:"; no first person; no remark on the plan, the brief or the lesson itself.
- Revision lessons (7, 14 … 98): `notes.it` is the Italian version of the recap: same
  sections, same tables with the same Spanish examples, Italian headings and meaning column;
  English-only remarks become the Italian point or go.

## Lines about English and English speakers

Mastery talks about English often: British visitors and their politeness (8), anglicisms and
English false friends (33–35), the sobremesa and vergüenza ajena against English (89), a
translator's diary from English (97), an English wedding letter (98), English characters
(Sophie in 63, Harriet and Richard in 98). These are content: translate them
as they stand, and let the Italian note say how Italian behaves where it helps and where you
are sure (eventual = eventuale agrees with Spanish; sobremesa has no one-word Italian
equivalent either; Italian, like Spanish, writes only the first word of a title with a
capital).

Two kinds of shared line are different, and you never translate them as they stand:

- a line that speaks to the reader as an English speaker (lesson 99: «tú lo reconstruyes
  desde el inglés»): report it, and the reviewer makes the Spanish neutral for every reader;
- a task whose model answer is about English (58: a test on being British; 63: a joke
  explained to an English friend; 65: an English poem compared with Bécquer; 98: an English
  story to translate; 99: what you will say when someone answers you in English). The model
  answer is shared: never change it. Word `task.it` so the model still fits ("un test
  sull'essere britannici, o italiani", "a un amico che non parla spagnolo", "una poesia che
  conosci, italiana o inglese"); in 98, `task.it` gives the same story in natural Italian,
  with the same facts and tenses, so the Spanish model still fits, and asks for the two
  choices "in italiano". Report each such task.

## Tasks (`task.it`, `rubric.it`)

- `task.it`: the same task, instructed for an Italian, in Italian. "in Spanish" → "in
  spagnolo", "to an English friend" → "a un amico italiano" (where the model allows it),
  word counts and forms unchanged.
- `rubric.it`: four or five checks separated by ";" (senso; registro; struttura; lessico;
  effetto), the same ones rethought: where the English warns against calques from English,
  the Italian warns against calques from Italian, with a real example where it helps: «dar
  del usted» for tratar de usted, «Gentil profesor», «Distintos saludos», «Egregio señor
  director», «tardar a», «es cosa da niños», «pretender» for exigir. Every calque example is a
  real Italian-speaker error and wrong in Spanish; never a pair that is the same in both
  languages, an anglicism, or Italian on both sides.

## Commands you may run

target/release/marea --check work/es/it/mastery/NNN.txt (must print only "ok, 1 lessons");
python3 -I work/tools/first_seen.py DIR 'words'; grep and reading files. Nothing else.

## Review checklist (each lesson)

1. Spanish, `voices:`, `refs:` and every `en` line unchanged.
2. Every it: line next to its Spanish: right sentence, every part translated, nothing added,
   the same speaker tag («Nuria:», «Il cameriere:») where the Spanish line has one.
3. notes.it numbered like notes.en, each rethought; no English and no Spanish word left
   (scan once only for: the, also, sin embargo, también, aquí, cuyo, todavía).
4. Every Italian claim and every false friend true; every "(lezione N)" and "nota M" opened.
5. task.it and rubric.it for every task, Italian-specific; the model answer untouched.
6. `--check` prints only "ok, 1 lessons".

## Report

Per lesson: notes replaced or rethought (one line each, why), Italian idioms chosen, task.it /
rubric.it changes against the English, the shared lines and tasks of the section above,
anything wrong on the Spanish or English side (do not edit it; lesson 1, note 13 of the
English side quotes «Nos deja más salida que esperar», which lacks its no), anything unsure.

## Rules carried over (French Mastery for Italians, weeks 1–14)

Translations
- Italian quotation marks and «…» have no inner spaces.
- Translate every part of the line; add nothing (no proverb after «Da noi è uguale», no
  explanation, no Spanish word, no stage hint in brackets).
- One Italian equivalent per expression across the text, notes and exercises of a lesson;
  keep the equivalents earlier lessons already chose.
- Euphony: «ed è», «ad andare»; never «e è». Elide articles before vowels: «l'oratrice».
- Congiuntivo where Italian wants it, also in exercises (penso che sia, si dice che sia
  stato, vorrei che tu venissi); after a past main verb Italian moves to the congiuntivo
  imperfetto, as Spanish does (quería que viniera = volevo che venisse).
- Lei, La, Le, Gli, Suo with a capital wherever they address someone, clitics included
  («La prego», «comunicarLe»); reflexives stay lowercase («non si preoccupi»).
- One past tense through a narration: passato remoto for a Spanish preterite narration,
  passato prossimo for a recent event in the perfect; never switch mid-text.
- A review lesson quotes earlier lessons: copy the Italian of the quoted line exactly as it
  stands in that lesson.
- Translate the Spanish sentence, not your own explanation, and the Spanish verb and tense,
  not a paraphrase; check every negation (no ... apenas, no ... sino).
- Lines quoting a Spanish error and its correction keep both in Spanish.
- Metalinguistic lines («Eventual» no significa…) keep the Spanish words in the translation.
- Use the real Italian fixed formula of the genre (lettere: Gentile signora, Cordiali
  saluti, In attesa di un Suo cortese riscontro; radio and phone: «passo la linea a»).
- Speaker tags: if the Spanish line starts with «Name:», the it: line starts with the same
  name, translated when it is a common noun («La abuela:» → «La nonna:»).

Notes
- English and Spanish words slip into Italian notes: the commonest error. Read every note once
  only for them.
- No invented contrast, no invented false friend; drop English-only ones (simpático,
  librería, actual, sensible, realizar, asistir, recordar, eventual agree with Italian).
- Comparisons with Italy true for Italy, not inherited from Britain.
- Before saying an image differs, check Italian; prefer the real idiom; never invent one; when
  an Italian idiom matches word for word, say so.
- Before saying a Spanish word does NOT mean something, check it; check the Spanish gender
  before saying it matches Italian.
- Before writing that Italian has no equivalent, think of the colloquial one.
- Grammar claims checked against the Spanish: no impossible forms; contractions only al and
  del; se lo for le lo; no ne and no ci in Spanish; si (if) never takes the future, Italian se
  can.
- A note comments only words of its own lesson and line; notes follow sentence order; a
  reference points to the note that really treats the word. If the English note comments a
  form not in the text, write the Italian on the real line and report.
- Spanish forms quoted in notes copied exactly from the text.
- Every note has a real example or none; Spanish tenses by their Spanish names where it helps,
  the Italian tense beside them.
- When an error or joke comes from an English character (an English speaker's calque), the
  Italian note says so, and says whether an Italian would fall into the same trap.
- Use the Italian technical name when one exists (il pendio scivoloso, l'uomo di paglia, il
  falso dilemma; amministratore di condominio).
- Do not explain your own choices in a note; state the fact only.
- If the English side states something false, write the Italian correctly and report it. If
  voices: contradicts the speaker's gender, report it on the first line of your report.
