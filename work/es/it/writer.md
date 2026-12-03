# Spanish for Italian speakers, Foundation: adding the Italian side

The Spanish Foundation course (100 lessons, Spanish of Spain as Madrid speaks it) was
written for English speakers. Your job is to ADD the Italian side to the existing lessons,
so that an Italian learner gets a course made for them. It is an adaptation, not a
translation of the English: every note, sound point and culture paragraph is rethought for
an Italian reader, and the Italian is made from the Spanish, never from the English. The
Spanish and the English stay exactly as they are.

Spanish and Italian are close, and that is the point of the Italian side: say plainly where
they agree, so the learner trusts the likeness, and warn where the likeness deceives (false
friends, genders, prepositions, ser / estar, the auxiliary haber). The English side's
problems (vowels never reduced, "it" with a gender, the dropped subject pronoun) are mostly
not an Italian's problems.

## Read first, in this order

1. content/FORMAT.md (the lesson format).
2. The key content/es/pronunciation.md, section "## Per chi parla italiano (Italian
   readers)". Learn its signs: sounds lines and notes quote sounds with exactly these
   (*stress*, θ, χ, gli, gn, c / ci for ch, ch for qu, gh, ss, i for y, k before θ and s).
3. The models: work/es/it/foundation/001.txt and 002.txt. Same layout, same kind of notes,
   same Italian.
4. Every lesson already finished in work/es/it/foundation/ (at least the two weeks before
   yours): reuse their Italian words for the same Spanish words, point back to their notes,
   match their voice.

Each file work/es/it/foundation/NNN.txt already holds the whole lesson with
`bases: en it`; `target/release/marea --check FILE` lists what the Italian side still lacks.

## What you add, and where

- `title.it:` right after `title.en:`. Revision lessons: "Ripasso e note".
- `it:` under every item of `dialogue:`, `ex1:` and `ex2:`, right after `en:` (after
  `pron.en:` where the item has one), before `refs:`.
- `sounds.it:` right after the `sounds.en` block, `notes.it:` after `notes.en`,
  `culture.it:` after `culture.en`, `aside.it:` after `aside.en`, each with a blank line
  before it. Add each one exactly where the English has it.
- `pron.it:` and `numeral.pron.it:`: never by hand; the tool adds them (see "Figured
  pronunciation").
- Never touch `voices:`, `refs:`, `kind:`, the Spanish lines, the `[blanks]` or any `en`
  line. Free text is never hard-wrapped: each note, sounds point, culture paragraph and aside
  is one line.

## Translations (`it:`)

- Made from the Spanish, not from the English. Natural, contemporary Italian of Italy, in the
  register of the Spanish:
  - tú → tu;
  - usted → Lei, with the verb in the third person exactly as in Spanish (¿Es usted
    española? → Lei è spagnola?; Aquí tiene → Ecco a Lei); Lei, La, Le, Suo with a capital
    whenever they address someone;
  - vosotros → voi (¿Sois de aquí? → Siete di qui?);
  - ustedes → voi in everyday Italian (¿Ustedes qué van a tomar? → Voi che cosa prendete?);
    Loro only where Italian service language would really use it (a head waiter to a table
    of guests: Loro desiderano?), and then the same through the lesson.
  One form per speaker through the lesson.
- The word-for-word sense goes in brackets at most where the English line has one, and only
  if Italian differs from the Spanish. Italian needs far fewer than English: ¿Cómo te
  llamas? = Come ti chiami?, Muchas gracias = Molte grazie, Me llamo Fiona = Mi chiamo
  Fiona: no brackets. Where it helps: "Buongiorno! (Buoni giorni!)", "Ecco a Lei. (Qui
  ha.)". The English square brackets ([you]) are not used in Italian. Brackets hold only
  Italian: never an explanation, never a Spanish word.
- Where the English line or exercise carries a hint for the speaker ("(a woman speaking)"),
  Italian uses "(lo dice una donna)", "(lo dice un uomo)", only where Italian hides what the
  Spanish shows: adjectives in -e (inglese, francese, felice) do not show who speaks, so
  "Sono scozzese (lo dice una donna)."
- Place names in their Italian form: Spagna, Siviglia, Saragozza, Cadice, Malaga, Valencia,
  Barcellona, Maiorca, Minorca, le Baleari, le Canarie, Andalusia, Catalogna, Galizia, i Paesi
  Baschi, Castiglia, Asturie, Santiago di Compostela, Londra, Edimburgo, Messico. Madrid,
  Toledo, Granada, Bilbao, Salamanca, Pamplona stay as they are. People of history by the
  name Italians know (Carlo V, Filippo II, Isabella la Cattolica, Cristoforo Colombo, il Don
  Chisciotte); personal names of the characters stay as they are (Javier, Lucía).
- Spanish names of streets and squares stay Spanish inside Italian prose (la Puerta del Sol,
  la Gran Vía, la plaza Mayor). Dishes and things with no Italian name (las tapas, los
  churros, la tortilla de patatas, el cocido) may be named in Spanish, with their accents,
  and explained once.
- A word keeps one translation in the dialogue, notes and exercises of a lesson.
- `ex2` `it:` is the full Italian sentence, a plain translation. It must settle the one
  answer of each blank. Italian hides things Spanish shows: vosotros and ustedes are both
  voi; ser and estar are both essere; the preterite and the perfect are often both the
  passato prossimo in speech. Where the blank depends on one of these, keep the word that
  decides it in the sentence (ieri, oggi, a degli amici) or add the hint in brackets.
- Lines said in English inside a Spanish dialogue (lessons 96 and 98: an English speaker
  speaks English): the `it:` line is that English line unchanged, so the tool gives it no
  figure, as the English side does; the note explains in Italian.
- No Spanish words used as Italian words in Italian prose ("ha preso il metro", never "ha
  preso el metro"; "l'appartamento", never "il piso"); quoted Spanish words are examples and
  keep their accents. No ¿ or ¡ in Italian lines.

## `sounds.it`

Where the English side has `sounds.en`, one to three points on the sounds of the same
lesson, written for Italian ears and quoting figures with the key's Italian signs (copy a
word's figure from its `pron.it` line, or run
`python3 -I work/tools/figure_es.py --base it --say "word"`). Compare with Italian words,
never English ones (the key's two exceptions stay: the th of think for θ, the ch of Bach for
χ).

Drop the English points that are no trouble for an Italian (vowels that are never reduced
to "uh", every e written é, p and t without a puff of air, the r as one tap like the tt of
"better"); put in their place what Italians really get wrong in the words of the lesson:

- θ (c before e, i, and z): never the Italian c of cena nor the z of zio; gracias →
  *gra*θias, cerveza → θer*be*θa;
- χ (j, and g before e, i): never the g of gente; Javier → χa*bier*, gente → *χen*te;
- ch is the Italian c dolce (mucho → *mu*cio), qu before e, i is the Italian ch (queso →
  *che*sso), gue, gui are ghe, ghi (guerra → *ghe*rra), ñ is gn (España → es*pa*gna);
- ll is gli (llamo → *glia*mo), though many Spaniards say it as the y; y before a vowel is
  the i of ieri (yo → io);
- v is b (vino → *bi*no): Spanish has no v sound at all;
- s is always sorda, as in sole, also between vowels, where many Italians of the North
  say the s of rosa: that is why the line writes ss (casa → *ca*ssa);
- no double consonants: efecto, botella, aceptar, inmediato are said with single
  consonants, against effetto, bottiglia, accettare, immediato;
- the stress: words ending in a consonant other than n or s are stressed on the last
  syllable (hablar → a*blar*, español → espa*gnol*), and many look-alikes are stressed
  differently from Italian: farmacia → far*ma*θia (farmacìa), democracia → demo*cra*θia
  (democrazìa), policía → poli*θi*a (polizìa, which agrees);
- the final consonants said clean, without the support vowel (hablar, not «ablare»); the
  final d barely heard (usted → us*te*).

Things Spanish and Italian share need no point: h silent, a e i o u, the single r of caro
and the strong r of carro, n before b and p said m.

## `notes.it`

Keep the Spanish points of `notes.en`, in the same order and with the same numbering where
that makes sense, but rethink each note for an Italian:

- Drop or replace what is only about English: "it" has a gender, the subject pronoun
  dropped, questions with no "do", the adjective after the noun, tener for age, the double
  negative, gustar "turned round": Italian does all of these as Spanish does (avere
  vent'anni, non ... niente, mi piacciono i churros). Say so in a few words where a learner
  would expect a difference, or drop the note's English half; never translate it.
- A dropped note leaves no gap: renumber 1, 2, 3...
- Where Spanish and Italian agree, say so briefly: "Qui spagnolo e italiano vanno d'accordo".
  Never invent a contrast; never state an Italian fact you are not sure of.
- Add what Italians really get wrong, when the lesson's Spanish shows it (list below).
- "(lezione N)" names the lesson where the quoted Spanish first appears in a dialogue line:
  check it with `python3 -I work/tools/first_seen.py work/es/it/foundation 'words'` before
  writing it. Keep the English note's lesson numbers when the reference is the same.
- Grammar terms in Italian: il pretérito indefinido (passato remoto), il pretérito perfecto
  (passato prossimo), l'imperfetto, il congiuntivo, il gerundio, l'ausiliare haber.

### Italian contrasts to use (when the lesson reaches them)

- ser and estar: Italian has essere for both. Ser for who and what (es médica, es de Madrid,
  es alto), estar for where and how (está en casa, está cansada); estar + gerund = stare +
  gerundio (estoy comiendo = sto mangiando), which agrees.
- haber is the only auxiliary: he ido (sono andato), me he levantado (mi sono alzato), ha
  llegado (è arrivato); the participle never agrees (las he visto = le ho viste).
- Preterite and perfect: in Spain the perfect for a time not over (hoy, esta semana: hoy he
  comido) and the preterite for a time that is (ayer comí). Many Italians, above all in the
  North, say ho mangiato in both cases: where Italian speech says «ieri ho mangiato», Spanish
  says ayer comí. The imperfect works as the Italian imperfetto.
- The a before a person who is the object: veo a Marta = vedo Marta. Italian has no
  preposition there.
- Possessives with no article: mi casa = la mia casa, mis hermanos = i miei fratelli (mi
  hermano = mio fratello, as in Italian).
- muy and mucho, both «molto»: muy before an adjective or adverb (muy bueno), mucho with a
  noun or verb (mucho trabajo, trabajo mucho).
- No ne and no ci: ¿Tienes hermanos? Tengo dos = ne ho due; ¿Vas a Madrid? Sí, voy = sì, ci
  vado. Never claim Spanish has them, and never claim Italian can do without ne.
- Pronouns: le / les + lo, la becomes se lo, se la (se lo doy = glielo do); Spanish joins
  pronouns to the infinitive, gerund and affirmative imperative as Italian does, but never
  doubles the consonant: dime (dimmi), dame (dammi), hazlo (fallo).
- Negative imperative with the subjunctive: no hables (non parlare), no lo hagas (non farlo).
- cuando + subjunctive for the future: cuando llegues (quando arriverai); si never takes the
  future (si tengo tiempo, voy = se ho tempo, vado; Italian can also say se avrò tempo).
- ir a + infinitive is the near future (voy a comer = sto per mangiare, mangio fra poco), not
  only Italian andare a + infinito, which says a movement.
- usted takes the third person like Lei; ustedes takes the third plural where Italian voi
  takes the second (¿Ustedes vienen? = Voi venite?).
- Contractions: only al and del; en el, con el, por el never contract (Italian nel, col,
  per il).
- tener que = dovere, hay que = bisogna, acabar de = avere appena (acabo de llegar = sono
  appena arrivato), volver a + infinitive = ri- / di nuovo (vuelvo a leerlo = lo rileggo),
  soler = di solito (suelo comer a las dos), llevar + time + gerund = da (llevo dos años
  estudiando = studio da due anni), hace + time = fa (hace dos años = due anni fa).
- Days with the article: el lunes = lunedì, los lunes = il lunedì.
- Genders that differ: la leche (il latte), la sal (il sale), la sangre (il sangue), la miel
  (il miele), la nariz (il naso), la flor (il fiore), la costumbre (l'abitudine; il costume),
  la señal (il segnale), la cárcel (il carcere), el mapa (la mappa), el origen (l'origine),
  el análisis (l'analisi); el agua, el aula take el but are feminine (el agua fría).

### False friends for Italians (checked; use them when the word comes)

| Spanish | means | not (the Italian look-alike) |
|---|---|---|
| burro | asino | burro (mantequilla) |
| salir | uscire | salire (subir) |
| subir | salire | subire (sufrir) |
| largo | lungo | largo (ancho) |
| embarazada | incinta | imbarazzata (avergonzada) |
| guardar | mettere via, conservare | guardare (mirar) |
| caldo | brodo | caldo (caliente) |
| aceite | olio | aceto (vinagre) |
| topo | talpa | topo (ratón) |
| vaso | bicchiere | vaso (jarrón, maceta) |
| oficina | ufficio | officina (taller) |
| éxito | successo | esito (resultado) |
| habitación | camera, stanza | abitazione (vivienda) |
| pronto | presto, tra poco | pronto (listo) |
| primo | cugino | primo (primero) |
| gamba | gambero | gamba (pierna) |
| espalda | schiena | spalla (hombro) |
| contestar | rispondere | contestare (protestar, impugnar) |
| acostarse | andare a letto | accostarsi (acercarse) |
| carta | lettera; il menù | carta (papel) |
| camino | cammino, strada | camino (chimenea) |
| negocio | affare, attività | negozio (tienda) |
| tienda | negozio; tienda de campaña, la tenda | tenda (cortina) |
| pelo | capelli (and pelo) | pelo only |
| guapo | bello | guappo |
| loro | pappagallo | loro (ellos) |
| todavía | ancora | tuttavia (sin embargo) |
| luego | poi, dopo | luogo (lugar) |
| seta | fungo | seta (seda) |
| rato | un po' di tempo | ratto (rata) |
| regular | così così | regolare (in the sense of normal) |
| molestar | dare fastidio | molestare (acosar) |
| constipado | raffreddato | costipato (in Italian above all stitico) |

Agree, not false friends (the English side warns against them; for an Italian they are
friends): simpático (simpatico), librería (libreria), actual (attuale), sensible
(sensibile), realizar (realizzare), asistir a (assistere a), recordar (ricordare), eventual
(eventuale). Say so briefly when they come. Any other false friend you cite: be sure of
both meanings, or leave it out.

## `culture.it` and `aside.it`

Adapted for an Italian reader, not word for word: the same facts about Spain, compared with
Italy where the comparison is true and useful (breakfast at the bar, as in Italy; lunch
around two and dinner around nine or ten, later than in Italy). Drop remarks centred on
Britain. Never invent a fact, a habit or a figure about Spain or Italy; when unsure, leave
the comparison out. The second wave is «la seconda onda», as in the app.

## Revision lessons (7, 14, 21 ...)

`notes.it` is the Italian version of the English recap: same sections, same tables with the
same Spanish examples, Italian headings and an Italian meaning column; the opening lines of
reassurance kept; figures in the tables with the key's Italian signs (lek*θion*, *glia*mo),
copied from `pron.it` lines or from `--say`. English-only remarks become the Italian point
or go; in tables of possessives, articles and auxiliaries, say where Spanish differs from
Italian (mis hermanos = i miei fratelli; he ido = sono andato).

## Figured pronunciation (`pron.it`)

Run `python3 -I work/tools/figure_es.py --base it work/es/it/foundation/NNN.txt --write`
after the Italian side is in, and again after any change. It rewrites every `pron.it` line
and `numeral.pron.it`: in lessons 1–28 the whole line (revision lessons 7, 14, 21, 28 too),
from lesson 29 only the words new in the lesson. Then compare each `pron.it` with the
`pron.en` above it: they differ only by the signs (é → e, ou → u, ss only between vowels, H
→ χ, c / ç → θ, y → i or gli, tch → c / ci, k → ch, gu → gh, ï → i, the final d not
written). If a word comes out wrong (a foreign name, a loan word, an x said as j), never
edit the line: name the word in the report, and the reviewer adds it to the tool's FIX_IT
table.

## Commands you may run

- `target/release/marea --check work/es/it/foundation/NNN.txt`: it must print only "ok, 1
  lessons" (no problem, no `gap:` line).
- `python3 -I work/tools/figure_es.py --base it work/es/it/foundation/NNN.txt --write`
- `python3 -I work/tools/figure_es.py --base it --say "Spanish words"`
- `python3 -I work/tools/first_seen.py work/es/it/foundation 'words'`
- grep and reading files.

Strict limits: edit only your own lesson files, and in them only the Italian lines. Never
touch src/, content/, work/tools/, this brief or any other file. Never run git or cargo.
Never open any PDF or reference course book.

## Review checklist (writer before finishing; reviewer after)

1. The Spanish, `voices:`, `refs:` and every `en` line are unchanged.
2. No English and no Spanish left in any Italian line (no ¿ ¡, no "the", no Spanish words
   used as Italian ones: aquí, pero, también, el piso, la tienda).
3. Every note was rethought for an Italian: no English-only point left, no «come in
   inglese» unless the line itself is about English.
4. Every false-friend claim is true in both languages; every "agree" claim too.
5. Every "(lezione N)" is true: the quoted Spanish is in a dialogue line of lesson N, and not
   earlier.
6. Every figure quoted in sounds.it, notes.it and tables is in the Italian signs (θ, χ, gli,
   no é, ou, H, ç, tch) and matches the `pron.it` lines exactly.
7. tu / Lei / voi as the Spanish gives them, the same through the lesson; Lei forms with a
   capital; ex2 Italian settles each blank.
8. Italian natural and correct: accents (è, perché, più), apostrophes, congiuntivo where
   Italian wants it, no calques from the English or the Spanish.
9. Culture and aside: no invented facts; comparisons with Italy true for Italy.
10. `--check` prints only "ok, 1 lessons"; the tool was run after the last change.

## Report

Briefly, per lesson: the checker output; the notes you dropped, replaced or added against
`notes.en` (one line each, with the reason); the false friends and Italian contrasts you
used; any word the tool figured wrongly; anything wrong you found on the Spanish or English
side (do not edit it); anything you were unsure of (a fact, a translation, a figure).

## Rules carried over from the French course for Italians (it→fr reviews, weeks 1–12)

The same writers made these mistakes on the Italian side of the French course; each is
restated for Spanish.

- Say "Qui spagnolo e italiano vanno d'accordo" only where a learner would expect a
  difference; never as a filler after every note.
- Keep a contrast of the English side when Italian has it too (ser / estar, the a before a
  person, haber as the only auxiliary); drop it when Italian works like Spanish (gustar and
  piacere both agree with the thing liked: mi piacciono, me gustan).
- Every grammar claim is checked against the Spanish; never write an impossible form as if
  it were Spanish ("le lo doy", "he venida").
- Comparisons with Italy must be true for Italy, not inherited from the British side (meal
  times, queues, tipping): if Italy does the same as Spain, say so or drop the comparison.
- Do not invent false friends that no Italian would confuse: a false-friend note needs a
  real Italian word that looks the same and means something else.
- Translations (it: lines) never carry notes or Spanish words in brackets; brackets hold only
  a literal sense in Italian, where the English side has one. No explanations after ex1 or
  ex2 translations.
- A sounds note describes only letters that are in the word.
- When a Spanish word looks like an Italian one, check the Spanish gender and use before
  saying they match (la leche / il latte, el mapa / la mappa).
- Every contrast must be a real difference.
- Place names: check what the speaker means, and translate the place, not its homonym.
- Before saying a Spanish word does NOT mean something, check it.
- Professions: prefer the common Italian usage (È medico?) even where Spanish has the
  feminine (es médica).
- A note only comments on words that are in its lesson; do not paste a false-friend remark
  into a lesson that does not use the word.
- If an English note comments on a form that is not in the dialogue, write the Italian note
  on the real line, and say so in the report.
- Typos in Spanish forms quoted in notes are errors too: copy them from the dialogue.
- English and Spanish words left in Italian notes are the commonest slip: read every note.it
  once only for English, and once only for Spanish words, before finishing.
- If the voices line says a speaker is a woman but the Spanish uses masculine forms for her
  (or the other way round), do not change the Italian alone: keep it consistent with the
  Spanish and report the mismatch.
- Drop English-only false-friend warnings (simpático, librería, actual, sensible, realizar,
  asistir, recordar): for an Italian they agree.

## Rules added after week 1

- Do not use a stock sentence such as «Qui spagnolo e italiano vanno d'accordo» or «come in italiano» as a filler: say once, plainly, what is the same or different, and only where it helps. At most once per lesson.
- If the English side cites a wrong lesson or quotes a line that is not there, write the right reference in Italian and list it in your report.
- Do not add facts (dates, places, customs) that the Spanish or English side does not already state.
- The Italian notes never mention English (no «l'inglese dice…»): compare Spanish with Italian only.
