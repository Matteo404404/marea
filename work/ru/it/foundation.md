# Russian for Italian speakers · Foundation plan (100 lessons)

Standard Russian as it is spoken in Moscow today (the pronunciation, words
and spelling of the dictionaries; ё always written). Everyday modern life:
cafés, the metro, flats, offices, shops, the dacha, phones and video calls.
Translations, notes and everything else in Italian. Levels: A1 1–25, A2
26–50, B1 51–75, B2 76–100.

This plan applies `work/PATTERNS.md` (how Assimil builds a course, measured
in the books) to Russian for Italians. Read it first, then `work/BRIEF.md`
and `work/ru/it/writer.md`. The order of the grammar steps comes from our
notes on the Assimil Russian book (`work/analysis/russe-01-35.md`,
`work/analysis/russe-36-end.md`; the book itself is never opened). Its 70
lessons reach about B1; ours are 100 and reach B2, so its path is stretched,
never compressed: its lessons 1–35 (the passive phase) become our 1–49, its
36–70 our 50–90, and 91–98 add what B2 needs. Pronunciation key:
`content/ru/pronunciation.md` (Italian section). Stress convention:
`content/FORMAT.md`, "Russian".

## How to read a lesson block

- Header: `### N · level · lines · ~words · Russian title (Italian
  title)`. Words = words of Russian text in the dialogue, the aim of the
  length curve (`python3 -I work/tools/lengthen_check.py --target
  foundation N` prints aim, minimum, maximum and the line cap). Russian
  has no articles and no present "to be", so its lines carry more words'
  worth of meaning: reach the aim with more or fuller lines, never with
  padding.
- **Scene**: a small scene complete in itself, its people and its last
  line. The twist is the idea to keep; sharpen the wording, keep it
  gentle. Voices are mostly unnamed; a name in a block belongs to that
  lesson only. Lessons 1–5 end plainly; humour starts at 6. No continuing
  story, no recurring cast. Russian quoted in a block shows the sense;
  rewrite it freely, keeping the grammar step and the twist.
- **Grammar**: *seen* = appears in the dialogue for the first time as a
  fixed phrase; its note says only what it is and that it will come back
  ("lo vedremo più avanti / nella lezione di ripasso"). *Explained* = a
  note explains it properly. *Recycle* = earlier forms to use again. A
  revision lesson lists its sections: the first full tables.
- **Words**: the lesson's vocabulary field; **F** = a false friend or a
  trap for Italians to note.
- **Sounds**: pronunciation observations (`sounds.it`). In lessons 1–13
  they also teach the Cyrillic letters, a few at a time, in the order the
  dialogues bring them; lessons 7 and 14 give the whole alphabet in a
  table.
- **Culture**: the cultural note's subject, or none.
- **Aside**: the author's words (`aside.it`), when there are some.

Throughout: no articles; no "to be" in the present (я студе́нт); the
pronoun subject is normally said (я зна́ю), but the verb ending already
tells the person; вы is both voi and the Italian lei, and takes a plural
verb; the past tense agrees in gender, not in person (я был / я была́),
so every past and every short adjective must match the speaker's voice
letter. The great Italian traps come back again and again in notes
("ricorda: ...", "come nella lezione N"): the cases where Italian uses
prepositions, aspect against passato prossimo and imperfetto, the motion
verbs (andare is four Russian verbs), ты and вы against tu and lei, the
sounds ы, х, ш, щ, ж, the soft consonants, the unstressed о said a, and
the stress that moves inside a word. From lesson 76 forms already met are
no longer annotated; each lesson adds one to three constructions and many
expressions, with more texts without speakers.

## The grammar path at a glance

| Topic | Seen | Explained | Table (revision) |
|---|---|---|---|
| No articles, no present "to be" | 1–2 | 1, 2 | 7 |
| ты / вы | 1 | 2, 9 | 7 |
| Present, 1st and 2nd conjugation | 3 | 3, 5, 9, 11 | 7 (first look), 14 |
| Gender of nouns, мой / моя́ / моё | 2 | 8 | 14 |
| Prepositional (в/на + -е) | 5 | 9 | 14, 35 |
| Possession (у меня́ есть), нет + genitive | 10 | 10, 23 | 28 |
| Past tense (gender) | 12 | 12 | 14 |
| Dative (мне нра́вится) | 2 | 13, 26 | 28 |
| Accusative of direction (в Москву́) | 15 | 18 | 21 |
| Short adjectives (рад, свобо́ден, до́лжен) | 16 | 16 | 21, 35 |
| Future with бу́ду | 17 | 17 | 21 |
| Instrumental (с + -ом/-ой) | 1 | 19, 39, 47 | 35, 42 |
| Imperative | 1 | 20, 61 | 21, 63 |
| The six cases as a map | 1 | 21 | 21 |
| Genitive (нет, quantity, из, у) | 2 | 23, 24 | 28 |
| Numbers and the noun after them (1 / 2–4 / 5+) | 6 | 25 | 28, 56 |
| Perfective future (куплю́, пода́рим) | 26 | 26 | 35 |
| Aspect: imperfective / perfective | 26 | 33, 48 | 35, 49 |
| Adjectives in the cases | 10 | 30, 34 | 35, 42 |
| Prefixed motion verbs (при-, у-, пере-, вы́-) | 31 | 31, 43 | 35, 42, 56 |
| Going and going about (идти́/ходи́ть, е́хать/е́здить) | 15, 27 | 40 | 42 |
| Negation with ни- | 11 | 41 | 42 |
| -нибудь / -то | 33 | 45 | 49 |
| стать + instrumental | 47 | 47 | 49 |
| Telling the time | 32 | 52 | 56 |
| Genitive plural | 6 | 54 | 56 |
| Motion prefixes: perfective with идти́, imperfective with -ходи́ть | 31 | 55 | 56 |
| Seasons, months, comparatives | 57 | 57, 59 | 63 |
| Dative, instrumental, prepositional plural | 39 | 59, 60 | 63 |
| что́бы + infinitive, aspect in the imperative | 61 | 61 | 63 |
| Putting and carrying verbs | 65 | 65, 66 | 70 |
| Conditional with бы, кото́рый | 67 | 67, 68 | 70 |
| Dates and years | 70 | 75 | 77 |
| е́сли бы, мне хо́чется, gerund говоря́ | 71 | 71–74 | 77 |
| Animate accusative plural | 79 | 79 | 84 |
| Participles and gerunds | 80 | 80–85 | 84, 91 |
| Reported speech, что́бы + past, -ся passive | 86 | 86–88 | 91 |
| Cause and concession, diminutives | 89 | 89, 90 | 91 |
| Particles, numerals in every case, prefixes, register | 93 | 93–97 | 98 |

## Week 1

### 1 · A1 · 10 lines · ~32 words · Ко́фе, пожа́луйста (Un caffè, per favore)
- Scene: a café counter in Moscow. A customer (f) greets the barista (m),
  asks for one coffee, «С молоко́м?» «Да, с молоко́м и с са́харом.», asks
  «Ско́лько с меня́?», pays, «До свида́ния!». Plain ending. Written: model
  lesson 001.txt.
- Grammar: seen: с молоко́м (endings change: cases, much later); Ско́лько
  с меня́? (fixed phrase); две́сти рубле́й (the noun after numbers: lesson
  25). Explained: no articles; пожа́луйста as per favore, ecco and prego;
  вы to strangers (lesson 2).
- Words: до́брый день, слу́шаю вас, оди́н, ко́фе, молоко́, са́хар, да, и,
  вот, ваш, хорошо́, спаси́бо, ско́лько, рубль, до свида́ния. F: ко́фе is
  masculine (ваш ко́фе) and never changes.
- Sounds: the stress mark and the bold syllable; unstressed о said a
  (молоко́); letters that look Latin and are not: В, Р, С, Н, У, Х.
- Culture: tea in Russia, coffee shops in the cities; the rouble and the
  kopeck.
- Aside: welcome; the Cyrillic alphabet is learnt in two weeks.

### 2 · A1 · 9 lines · ~40 words · Как вас зову́т? (Come si chiama?)
- Scene: a reception. Olga (f) and Luca (m) introduce themselves: names,
  «О́чень прия́тно!» «Мне то́же.», where from, what work; she ends «А я
  учи́тельница!». Plain. Written: model lesson 002.txt.
- Grammar: seen: меня́ / вас (pronoun forms: lessons 7 and 14); из
  Ита́лии, из Москвы́ (из + a new ending); мне то́же (мне: lesson 13).
  Explained: no "to be" in the present (я учи́тель); не before the word; а
  against и; вы as voi and lei, with a plural verb; masculine and feminine
  words for people (студе́нт / студе́нтка, италья́нец / италья́нка).
- Words: здра́вствуйте, как, зову́т, о́чень прия́тно, то́же, я, вы, нет,
  не, из, студе́нт(ка), учи́тель(ница), инжене́р, италья́нец.
- Sounds: ы (вы, Москвы́); з = the s of rosa; я ю е ё, and е/я weakened to
  i outside the stress (меня́ mi*nia*); ч = c of ciao.
- Culture: first name, patronymic, surname; diminutives (О́ля, Са́ша).

### 3 · A1 · 9 lines · ~40 words · Вы говори́те по-ру́сски? (Lei parla russo?)
- Scene: a street in Moscow. An Italian tourist (m) asks a woman (f) for
  help: «Извини́те, вы говори́те по-италья́нски?» «Нет. А вы говори́те
  по-ру́сски?» «Немно́го. Я понима́ю, но говорю́ пло́хо.» «Вы хорошо́
  говори́те!» «Спаси́бо. Ме́дленно, пожа́луйста.» He asks how to say
  something in Russian («Как по-ру́сски ...?»). Plain ending.
- Grammar: explained: говори́ть: я говорю́, ты говори́шь, вы говори́те
  (the endings tell the person; first look at the 2nd conjugation);
  понима́ть: я понима́ю, вы понима́ете (1st conjugation); по-ру́сски,
  по-италья́нски (how you speak, never "in russo"); a question is a
  statement with the voice rising on the key word: no inversion, no extra
  word.
- Words: извини́те, говори́ть, понима́ть, по-ру́сски, по-италья́нски,
  немно́го, хорошо́, пло́хо, ме́дленно, ещё раз, но. F: «Как по-ру́сски
  ...?» = come si dice in russo.
- Sounds: ш (хорошо́, χara*šo*), a darker sc of scena, always hard; щ
  (ещё, i*scio*), a long soft sc; the soft sign ь as an apostrophe
  (говори́ть).
- Culture: none.

### 4 · A1 · 10 lines · ~42 words · Где метро́? (Dov'è la metro?)
- Scene: a crossroads. A man (m) asks a passer-by (f) the way: «Где
  метро́?» «Метро́? Там, пря́мо и напра́во.» «Э́то далеко́?» «Нет,
  бли́зко. Пять мину́т.» He then asks for a museum; «Музе́й — вон там. Но
  сего́дня он закры́т.» «А метро́ откры́то?» «Метро́ всегда́ откры́то.»
  Plain.
- Grammar: seen: закры́т / откры́то (short forms: lesson 16). Explained:
  где; э́то (questo, questa, ciò: one form, as a subject); still no "to
  be" (Где метро́? = dov'è la metro?); он / она́ / оно́ for things, by
  gender (музе́й → он, метро́ → оно́).
- Words: где, там, здесь, пря́мо, напра́во, нале́во, далеко́, бли́зко,
  мину́та, метро́, музе́й, сего́дня, всегда́. F: метро́ is neuter and
  never changes.
- Sounds: э (э́то), the open e; й (музе́й), a short i after a vowel;
  сего́дня said si*vod*nia, the first exception to spelling.
- Culture: the Moscow metro: its big M sign, its stations under the
  centre, very frequent trains at peak hours.

### 5 · A1 · 11 lines · ~45 words · Вы живёте в Москве́? (Abita a Mosca?)
- Scene: a train between Moscow and St Petersburg. Two travellers: «Вы
  живёте в Москве́?» «Нет, в Петербу́рге. А вы?» «А я в Ри́ме. Но рабо́таю
  здесь, в Москве́.» «Вам нра́вится Москва́?» «О́чень. Большо́й, краси́вый
  го́род. Но до́рого.» «Как Рим!» Plain.
- Grammar: seen: в Москве́, в Петербу́рге, в Ри́ме (в + the place takes
  -е: the case comes in lesson 9); вам нра́вится (lesson 13). Explained:
  жить: живу́, живёшь, живёт, живём, живёте, живу́т (stress on the
  ending); рабо́тать: рабо́таю, рабо́таете; adjectives agree with the noun
  (большо́й го́род, краси́вая у́лица: first look).
- Words: жить, рабо́тать, го́род, большо́й, краси́вый, до́рого, как, но,
  здесь. F: «Петербу́рг» for short, never "Pietroburgo" in Russian mouths.
- Sounds: ж (живёте), the j of abat-jour, always hard; ё always stressed
  (живёт); final consonants made voiceless: го́род said *go*rat.
- Culture: the high-speed train between Moscow and St Petersburg, about
  four hours; the two capitals.

### 6 · A1 · 11 lines · ~48 words · Матрёшка (La matrioska)
- Scene: a souvenir stall. A tourist (f) asks the seller (m) «Ско́лько
  сто́ит матрёшка?» «Пять ты́сяч.» «Пять ты́сяч? Э́то о́чень до́рого!»
  Counting down the prices of smaller dolls... Twist: «Почему́ до́рого?
  Здесь пять матрёшек. Ты́сяча за ка́ждую!» (he opens the doll: five dolls
  inside each other).
- Grammar: seen: пять матрёшек, пять ты́сяч (genitive plural after 5:
  lesson 25 and 54). Explained: numbers 1–10; ско́лько сто́ит?; почему́?
  and потому́ что.
- Words: ско́лько сто́ит, ты́сяча, numbers 1–10, до́рого, дёшево, почему́,
  потому́ что, ка́ждый, здесь. F: none.
- Sounds: ё always stressed (матрёшка); ы again (ты́сяча); the numbers
  with their stress (оди́н, четы́ре, во́семь, де́вять, де́сять).
- Culture: the matryoshka, a Russian toy since the end of the nineteenth
  century; souvenir stalls on the Arbat.
- Aside: tomorrow a revision lesson: nothing new, everything in order.

### 7 · revision · 10 lines
- Recap scene: two strangers at a café table. One asks for help with the
  menu in careful Russian, the other answers slowly, they say where they
  live and work, they count their roubles; twist: at the end both say «Я
  италья́нец» / «Я италья́нка»: two Italians speaking Russian to each
  other all along.
- Sections: 1 the Cyrillic alphabet: the 33 letters in a table (print
  letter, figured sound, an example met), the ones not met yet marked as
  coming; 2 stress: one syllable per word, marked in this course and never
  by Russians, and the unstressed vowels (о → a, е/я → i); 3 hard and soft
  consonants: я ё ю е и and ь (apostrophe in the figured line); 4 no
  articles, no "to be"; 5 personal pronouns я, ты, он, она́, оно́, мы, вы,
  они́ and when to use ты and вы; 6 the verbs met: говори́ть, понима́ть,
  рабо́тать, жить (the forms met, completed for я, ты, вы); 7 numbers 1–10
  and ско́лько сто́ит. Encouragement at the start, a closing line.

## Week 2

### 8 · A1 · 11 lines · ~54 words · Семе́йное фо́то (La foto di famiglia)
- Scene: two colleagues (f, f) look at photos on a phone. «Кто э́то?»
  «Э́то моя́ ма́ма, а э́то мой па́па.» «А э́то твой брат?» «Нет, э́то мой
  сын.» Every person named with мой/моя́. «А где твой муж?» Twist: «Мой
  муж — фото́граф. Его́ никогда́ нет на фо́то.»
- Grammar: seen: его́ нет (genitive after нет: lesson 23); на фо́то (на +
  place). Explained: gender by the ending (consonant masculine, -а/-я
  feminine, -о/-е neuter; па́па and мужчи́на masculine though in -а); мой
  / моя́ / моё, твой / твоя́ / твоё; кто? and что?; ты among colleagues of
  the same age.
- Words: семья́, ма́ма, па́па, брат, сестра́, сын, дочь, муж, жена́,
  фо́то, фото́граф, кто, никогда́. F: фами́лия = cognome, never famiglia
  (семья́).
- Sounds: soft and hard consonants: брат (hard t) against брать (soft t',
  the apostrophe); я after a consonant (моя́, ma*ia*).
- Culture: none.

### 9 · A1 · 12 lines · ~57 words · Где ты рабо́таешь? (Dove lavori?)
- Scene: a playground. An adult (m) asks a small boy (m) where everyone
  works: «Где рабо́тает твой па́па?» «В ба́нке.» «А твоя́ ма́ма?» «В
  больни́це. Она́ врач.» «А сестра́?» «На по́чте.» «А ты? Где ты
  рабо́таешь?» Twist: «Я? В де́тском саду́. Там о́чень мно́го рабо́ты!»
- Grammar: seen: в де́тском саду́ (an -у place form: lesson 62); мно́го
  рабо́ты (lesson 23). Explained: the prepositional: в / на + place ends
  in -е (в ба́нке, на по́чте, в шко́ле, в больни́це), -и after -ия and for
  feminines in -ь (в Ита́лии, на пло́щади); в for inside, на for open
  places, events and a few fixed words (на по́чте, на рабо́те); ты to a
  child; рабо́тать: the whole present.
- Words: банк, больни́ца, врач, по́чта, шко́ла, заво́д, магази́н, рабо́та,
  мно́го. F: по́чта is the post office as well as the post; на по́чте, not
  "in".
- Sounds: ц (больни́це, bal'*ni*tse), the z of zio, always hard.
- Culture: none.

### 10 · A1 · 12 lines · ~61 words · Кварти́ра с балко́ном (Un appartamento con balcone)
- Scene: a flat viewing. An estate agent (m) shows a flat to a young woman
  (f): «Кварти́ра больша́я?» «Не о́чень. Но ку́хня больша́я и о́кна
  больши́е.» «А балко́н есть?» «Есть.» «А лифт?» «Ли́фта нет.» «Нет? А
  како́й эта́ж?» «Пя́тый.» Twist: «Пя́тый эта́ж без ли́фта — э́то не
  кварти́ра, э́то спортза́л!» «Зато́ спортза́л беспла́тный.»
- Grammar: seen: ли́фта нет (lesson 23); с балко́ном (lesson 19); пя́тый
  (ordinals: lesson 52). Explained: есть = c'è, there is; у меня́ есть =
  ho (lit. "presso di me c'è"), a first look; adjectives agree: большо́й /
  больша́я / большо́е / больши́е, како́й / кака́я; the plural in -ы / -и
  (ко́мнаты), and in -а for neuters (о́кна): completions in lesson 14.
- Words: кварти́ра, ко́мната, ку́хня, окно́, балко́н, лифт, эта́ж,
  большо́й, ма́ленький, но́вый, ста́рый, есть, како́й. F: кварти́ра =
  appartamento, not quartiere (райо́н); пе́рвый эта́ж = piano terra, so
  their пя́тый is our quarto.
- Sounds: ф (лифт, спортза́л): rare, mostly in loanwords; final в said f
  (when it comes).
- Culture: most city dwellers live in flats in large blocks; the floors
  are counted from the ground floor, which is the first.
- Aside: a third of the alphabet left: you already read most words.

### 11 · A1 · 12 lines · ~64 words · Что ты де́лаешь ве́чером? (Cosa fai stasera?)
- Scene: a phone call between friends (m, f). «Что ты де́лаешь ве́чером?»
  «Ничего́. Отдыха́ю.» «Отли́чно! Пойдём в кино́?» «Нет. Ве́чером я
  ничего́ не де́лаю. И в кино́ я то́же ничего́ не де́лаю.» Twist:
  «Хорошо́. Тогда́ я приду́ к тебе́ и мы бу́дем ничего́ не де́лать
  вме́сте.»
- Grammar: seen: ве́чером, у́тром (a time word in -ом: lesson 19); пойдём
  (lesson 29); бу́дем (lesson 17); ничего́ не (double negation: lesson
  41). Explained: the 1st conjugation complete: де́лать (де́лаю, де́лаешь,
  де́лает, де́лаем, де́лаете, де́лают), the same for знать, чита́ть,
  отдыха́ть.
- Words: де́лать, знать, чита́ть, отдыха́ть, ве́чером, у́тром, днём,
  ничего́, кино́, тогда́, вме́сте. F: «Пойдём в кино́?» = andiamo al
  cinema? (a proposal, not a future).
- Sounds: -ого / -его said -ava / -iva: ничего́ (nici*vo*), его́ (i*vo*);
  что said što.
- Culture: none.

### 12 · A1 · 12 lines · ~68 words · Выходны́е (Il fine settimana)
- Scene: Monday morning, two colleagues (f, m). «Что ты де́лала в
  суббо́ту?» «Убира́ла кварти́ру, гото́вила, стира́ла.» «А в
  воскресе́нье?» «В воскресе́нье я отдыха́ла.» «Молоде́ц! А что де́лал
  твой муж?» Twist: «Он рабо́тал: убира́л, гото́вил, стира́л. В
  воскресе́нье — его́ день.»
- Grammar: explained: the past tense: the stem + -л, -ла, -ло, -ли; it
  agrees with the subject's gender and number, not the person (я рабо́тал
  for a man, я рабо́тала for a woman); был / была́ / бы́ло / бы́ли. The
  voices line follows the endings.
- Words: суббо́та, воскресе́нье, убира́ть, гото́вить, стира́ть, молоде́ц,
  был. F: молоде́ц = bravo (to a man or a woman, even a child), not
  "giovanotto".
- Sounds: л hard (был, была́: before а, о, у, ы, a consonant and at the
  end; tongue hollowed, darker than ours) against л soft (before е, и, ь:
  де́лали).
- Culture: the weekend; many families spend summer weekends at the dacha
  (first mention, the dacha comes back later).

### 13 · A1 · 12 lines · ~71 words · Вам нра́вится? (Le piace?)
- Scene: a modern art gallery. A visitor (m) and a guard (f). «Вам
  нра́вится э́та карти́на?» «О́чень! Каки́е цвета́! Како́й свет!» «А мне
  не нра́вится. Я её не понима́ю.» ... He goes on praising the light and
  the view. Twist: «Мне то́же нра́вится. Э́то окно́.»
- Grammar: explained: нра́вится = piace, built as in Italian: мне, тебе́,
  вам нра́вится + the thing liked (in the plural нра́вятся); мне, тебе́,
  ему́, ей, нам, вам, им as "a me, a te..." (the dative, named in lesson
  21); её (la) as an object; э́тот / э́та / э́то (questo).
- Words: нра́виться, карти́на, цвет, свет, вид, э́тот, совреме́нный,
  иску́сство, ей, ему́. F: none.
- Sounds: -тся said tsa (нра́вится, *nra*vitsa); э always an open e (э́та,
  э́то).
- Culture: the Tretyakov Gallery and the Pushkin Museum in Moscow, the
  Hermitage in St Petersburg (names and city only).

### 14 · revision · 12 lines
- Recap scene: a young couple choose a flat online. Rooms, floors, the
  lift, prices, what each likes; twist: the perfect flat with a big
  balcony and a lift turns out to be the one they live in now (the ad is
  their own landlord's).
- Sections: 1 the alphabet complete (every letter now met), with ъ and its
  use; 2 gender of nouns and the plural nominative (-ы/-и, -а, -и after к,
  г, х, ж, ш, ч, щ: the spelling rule, a completion); 3 possessives мой,
  твой, наш, ваш (table, three genders and plural) and его́, её, их that
  never change; 4 adjectives in the nominative (table: -ый/-ой, -ий, -ая,
  -ое/-ее, -ые/-ие); 5 the prepositional singular (-е, -и) after в and на,
  with the в / на list met; 6 the two conjugations: де́лать and говори́ть
  in full (table), жить; 7 the past tense (table with the speakers'
  gender); 8 personal pronouns: nominative, the object forms (меня́,
  тебя́, его́, её, нас, вас, их) and мне, тебе́ ... (a first table).

## Week 3

### 15 · A1 · 13 lines · ~78 words · Куда́ ты идёшь? (Dove vai?)
- Scene: two neighbours (m, f) in the lift at 8 a.m. «Куда́ ты идёшь?» «На
  рабо́ту. А ты?» «В магази́н, пото́м в апте́ку.» ... she asks why he is
  so elegant, he says there is a meeting at nine. Twist: «Сего́дня
  суббо́та.» «...Тогда́ я иду́ в магази́н с тобо́й.»
- Grammar: seen: на рабо́ту, в магази́н (в / на + where you go: lesson
  18); с тобо́й (lesson 19). Explained: идти́: иду́, идёшь, идёт, идём,
  идёте, иду́т (going on foot, now, in one direction); куда́? (where to)
  against где? (where); Italian "andare" will be four Russian verbs: this
  is the first.
- Words: идти́, куда́, магази́н, апте́ка, пото́м, сего́дня, встре́ча, в
  де́вять. F: магази́н = negozio, never magazzino (склад); апте́ка =
  farmacia.
- Sounds: the soft д and т before е, и (идёт, i*diot*).
- Culture: none.

### 16 · A1 · 13 lines · ~80 words · Вы свобо́дны в суббо́ту? (È libero sabato?)
- Scene: an office. A boss (f) asks an employee (m) «Вы свобо́дны в
  суббо́ту?» He thinks she is inviting him: «Свобо́ден! Соверше́нно
  свобо́ден. Я о́чень рад.» «Вы не за́няты? Вы не должны́ ничего́
  де́лать?» «Нет, нет, я гото́в.» Twist: «Отли́чно. Зна́чит, в суббо́ту вы
  рабо́таете.»
- Grammar: explained: short adjectives: свобо́ден / свобо́дна / свобо́дны,
  за́нят / занята́ / за́няты, рад / ра́да, гото́в / гото́ва, до́лжен /
  должна́ / должны́ + infinitive (devo): they agree with the person, like
  the past (voices!); with вы they are plural even for one person (вы
  свобо́дны), and the answer is singular (я свобо́ден): a trap for an
  Italian used to "lei è libero".
- Words: свобо́ден, за́нят, рад, гото́в, до́лжен, соверше́нно, зна́чит,
  отли́чно. F: зна́чит = quindi, allora, not only "significa".
- Sounds: the short form's stress may move: за́нят, занята́.
- Culture: none.

### 17 · A1 · 14 lines · ~82 words · О́тпуск (Le ferie)
- Scene: two friends (m, m) before the holidays. «Что ты бу́дешь де́лать в
  о́тпуске?» «Бу́ду спать. До обе́да.» «А пото́м?» «Пото́м бу́ду обе́дать.
  А по́сле обе́да бу́ду отдыха́ть.» «А на мо́ре ты пое́дешь?» «Пое́ду.»
  Twist: «И что ты бу́дешь де́лать на мо́ре?» «Бу́ду спать. Но на мо́ре.»
- Grammar: seen: я хочу́ (хоте́ть: lesson 21); пое́ду (lesson 18).
  Explained: the future of imperfective verbs: бу́ду, бу́дешь, бу́дет,
  бу́дем, бу́дете, бу́дут + infinitive; до and по́сле + a new ending (до
  обе́да: the genitive, lesson 23).
- Words: о́тпуск, спать, обе́д, обе́дать, мо́ре, до, по́сле, пото́м. F:
  обе́д = pranzo (the main meal at midday), not cena (у́жин).
- Sounds: final -д said t (обе́д, a*biet*); the b of бу́ду.
- Culture: holidays: the sea in the south, or the dacha.

### 18 · A1 · 14 lines · ~85 words · На вокза́ле (Alla stazione)
- Scene: a platform in Moscow. A woman (f) asks a man (m) «Вы е́дете в
  Петербу́рг?» «Да. А вы?» «Я то́же. Вы там живёте?» «Нет, я живу́ в
  Москве́, а рабо́таю в Петербу́рге.» «И ка́ждую неде́лю е́дете туда́ на
  по́езде? Э́то же далеко́!» Twist: «Далеко́? Мой брат живёт в Москве́, а
  рабо́тает во Владивосто́ке.»
- Grammar: explained: е́хать: е́ду, е́дешь ... (going by vehicle) against
  идти́ (on foot); в / на + the accusative for "where to": в Москве́
  (dove) / в Москву́ (verso dove): feminines in -а take -у, masculines and
  neuters do not change; домо́й (home, where to) / до́ма (at home); на
  по́езде (by train: на + prepositional).
- Words: е́хать, вокза́л, по́езд, туда́, домо́й, до́ма, ка́ждый день,
  то́лько, понеде́льник, пя́тница. F: вокза́л = stazione ferroviaria (the
  word has nothing to do with "vocale").
- Sounds: е after a vowel or at the start of a word said ie (е́ду,
  *ie*du).
- Culture: Moscow has several railway terminals, each named after its
  direction (Leningradsky for St Petersburg, Kazansky for Kazan).

### 19 · A1 · 14 lines · ~88 words · С кем ты идёшь? (Con chi vai?)
- Scene: two flatmates (f, f). «Что ты де́лаешь ве́чером?» «Смотрю́ фильм
  с дру́гом.» «С каки́м дру́гом? С Ива́ном?» «Нет.» «С Анто́ном?» «Нет. С
  Баро́ном.» «Кто тако́й Баро́н?» Twist: «Мой пёс. Он всегда́ смо́трит
  фи́льмы со мной. Осо́бенно про соба́к.»
- Grammar: explained: the instrumental, a new case: с + -ом (с дру́гом),
  -ой (с ма́мой), -ем / -ей; с кем? (with whom); now you know why с
  молоко́м (lesson 1) and why ве́чером, у́тром (lesson 11) end in -ом; с
  тобо́й, с ним, с ней, с на́ми (pronouns: table in lesson 35).
- Words: друг, подру́га, пёс, соба́ка, смотре́ть, фильм, осо́бенно, кто
  тако́й. F: подру́га = amica (also girlfriend, by context).
- Sounds: assimilation: с before a voiced consonant said z (с дру́гом,
  *zdru*gam).
- Culture: none.

### 20 · A1 · 14 lines · ~90 words · Уро́к та́нцев (Lezione di ballo)
- Scene: a dance teacher (f) and a student (m). Commands: «Вста́ньте
  пря́мо! Иди́те вперёд. Раз, два, три. Тепе́рь напра́во. Улыба́йтесь! Не
  смотри́те вниз!» He obeys, struggles... Twist: «А когда́ мы бу́дем
  танцева́ть?» «Мы уже́ танцу́ем. Э́то вальс.»
- Grammar: explained: the imperative: from the present stem, -й(те) after
  a vowel (чита́й, улыба́йтесь), -и(те) after a consonant (иди́те,
  смотри́те); -те for вы; не + imperative (non guardate); улыба́ться (-ся
  verbs: lesson 22). Recycle: идти́, бу́дем.
- Words: танцева́ть (танцу́ю), улыба́ться, смотре́ть, вперёд, вниз,
  тепе́рь, уже́, раз, вальс. F: раз in counting = one (раз, два, три).
- Sounds: the dark л before a consonant (вальс, val's); ё always stressed
  (вперёд).
- Culture: none.
- Aside: three weeks done; the next revision puts the six cases in a map.

### 21 · revision · 12 lines
- Recap scene: a father (m) on the phone with his teenage daughter (f):
  where she is, where she is going, with whom, when she will be home; he
  orders, she answers; twist: she is in the next room, phoning to ask for
  money for the cinema.
- Sections: 1 the six cases: a map (what each does, the questions кто? /
  кого́? / кому́? / кем? / о ком?, which we have met, the Italian
  prepositions they replace); 2 где? and куда́?: в / на + prepositional /
  accusative (table), with до́ма / домо́й, здесь / сюда́, там / туда́; 3
  идти́ and е́хать in full, and хоте́ть (хочу́, хо́чешь, хо́чет, хоти́м,
  хоти́те, хотя́т: mixed, a completion); 4 the future with бу́ду (table);
  5 the imperative (how to form it, table); 6 short adjectives (table by
  gender: рад, гото́в, свобо́ден, за́нят, до́лжен); 7 the instrumental
  singular first look (-ом / -ой / -ем / -ей).

## Week 4

### 22 · A1 · 14 lines · ~94 words · Не повезло́ (Che sfortuna)
- Scene: two friends (m, f) check a lottery ticket. He reads his numbers
  aloud: оди́ннадцать, пятна́дцать, девятна́дцать...; she reads the
  winning ones: двена́дцать, шестна́дцать, два́дцать. «Мне не повезло́.»
  «Ничего́, ты почти́ вы́играл: ка́ждый твой но́мер на оди́н ме́ньше.»
  Twist (his faulty logic): «Зна́чит, в сле́дующий раз я возьму́ те же
  номера́ плюс оди́н.»
- Grammar: seen: вы́играл (lesson 43); возьму́ (lesson 29). Explained:
  numbers 11–20 (the pattern -на́дцать); мне повезло́ / не повезло́
  (lucky, unlucky: the dative again, a past in -о with no subject); -ся
  verbs: учи́ться, улыба́ться, нра́виться (-ся after a consonant, -сь
  after a vowel), the past of a -ся verb (улыба́лся / улыба́лась).
- Words: лотере́я, биле́т, но́мер, почти́, ме́ньше, бо́льше, сле́дующий
  раз, други́е, numbers 11–20. F: биле́т = biglietto (also for the lottery
  and the exam: экзаменацио́нный биле́т).
- Sounds: the soft т' in -дцать said ts (двена́дцать, dvi*na*tsat').
- Culture: none.

### 23 · A1 · 14 lines · ~96 words · Нет молока́ (Non c'è latte)
- Scene: a kitchen, a husband (m) and wife (f) at breakfast. «Где
  молоко́?» «Молока́ нет.» «А хлеб?» «Хле́ба то́же нет.» «А сыр?» «Сы́ра
  нет.» «А что есть?» «Есть чай. Без са́хара.» He decides to go shopping
  and makes a list; she asks what he will eat now. Twist: «Ничего́. Я пью
  чай без са́хара и ду́маю о бутербро́де.»
- Grammar: explained: the genitive singular, first rules: нет + genitive
  (молока́, хле́ба, сы́ра: -а / -я; воды́, ча́шки: -ы / -и); без +
  genitive; есть (eat) and пить: ем, ешь, ест, еди́м, еди́те, едя́т; пью,
  пьёшь, пьёт, пьём, пьёте, пьют; о + prepositional (ду́мать о).
- Words: хлеб, сыр, ма́сло, я́йца, чай, вода́, есть, пить, без,
  бутербро́д, ду́мать, спи́сок. F: бутербро́д = any open sandwich, usually
  bread with butter, cheese or sausage (from German, not "burro").
- Sounds: ть at the end, soft (есть, iest'); е after a vowel or at the
  start of a word said ie.
- Culture: the Russian breakfast: ка́ша, бутербро́ды, tea.

### 24 · A1 · 14 lines · ~98 words · В рестора́не (Al ristorante)
- Scene: a restaurant. A woman (f) orders, the waiter (m) takes notes:
  «Буты́лку воды́, пожа́луйста. Сала́т, борщ, котле́ты с карто́шкой.» «А
  на десе́рт?» «Кусо́к шокола́дного то́рта. И ча́шку ча́я.» «Хлеб
  принести́?» Twist: «Нет, спаси́бо. Хле́ба не на́до: я на дие́те.»
- Grammar: explained: the genitive of quantity: буты́лка воды́, ча́шка
  ча́я, кусо́к то́рта, стака́н со́ка; хоте́ть in the plural (мы хоти́м, вы
  хоти́те, они́ хотя́т); на десе́рт; да́йте / принеси́те (polite
  imperatives).
- Words: буты́лка, стака́н, ча́шка, кусо́к, торт, сала́т, борщ, котле́та,
  карто́шка, десе́рт, дие́та, поэ́тому, принести́. F: котле́та is a
  minced-meat patty, not our cotoletta (отбивна́я).
- Sounds: щ again (борщ, borsc'); сч said like щ (when it comes).
- Culture: the Russian meal: soup first (борщ, щи, соля́нка), then the
  second course; bread with everything.

### 25 · A1 · 15 lines · ~100 words · Ско́лько тебе́ лет? (Quanti anni hai?)
- Scene: a little girl (f) and her grandmother (f). «Ба́бушка, ско́лько
  тебе́ лет?» «Мно́го.» «Сто?» «Нет!» «Девяно́сто?» «Нет.» «Се́мьдесят?»
  «Шестьдеся́т пять.» «Ого́! А де́душке?» «Ему́ се́мьдесят оди́н год.»
  Twist: «А мне шесть лет. Зна́чит, я то́же уже́ немно́го ба́бушка.» (keep
  the logic childish and kind).
- Grammar: explained: age: мне / тебе́ / ему́ + number + год / го́да / лет
  (1 год, 2–4 го́да, 5–20 лет; the last word of the number decides:
  два́дцать оди́н год, два́дцать два го́да); the dative again (де́душке);
  numbers 20–100 by tens (два́дцать ... девяно́сто, сто).
- Words: ба́бушка, де́душка, год, лет, ого́, numbers by tens. F: none.
- Sounds: шестьдеся́т: the д voices the сть before it (quote the figure the
  tool gives, šyzd'di*ssiat*).
- Culture: grandmothers, ба́бушки, who often look after the grandchildren.
- Aside: a quarter of the course done; from tomorrow the dialogues grow a
  little.

### 26 · A2 · 15 lines · ~102 words · Пода́рок для па́пы (Un regalo per papà)
- Scene: a brother (m) and a sister (f) choose a birthday present for
  their father. «Что мы пода́рим па́пе?» «Га́лстук.» «У него́ сто
  га́лстуков.» «Кни́гу?» «Он не чита́ет.» «Та́почки?» «Уже́ подари́ли.»
  ... Twist: «Я зна́ю! Пода́рим ему́ тишину́: в суббо́ту мы уе́дем на
  да́чу.» «А он?» «А он оста́нется до́ма. Оди́н!»
- Grammar: seen: уе́дем (lesson 31). Explained: the dative after дать /
  подари́ть / купи́ть кому́ (па́пе, ма́ме: -е; бра́ту: -у); у него́
  (lesson 10 completed: у + him); a first word on aspect: пода́рим, куплю́
  are perfectives, and their present form means the future (we will give);
  the full story in lesson 33.
- Words: пода́рок, подари́ть, купи́ть, га́лстук, кни́га, та́почки, да́ча,
  тишина́, оста́ться, оди́н (alone). F: none.
- Sounds: the stress of подари́ть / пода́рим moves: stress belongs to the
  form, not to the word.
- Culture: the dacha: the country house with a garden, for weekends and
  summers.

### 27 · A2 · 15 lines · ~104 words · Бассе́йн (La piscina)
- Scene: two colleagues (f, m). «Ты ка́ждый день хо́дишь в бассе́йн?» «Да:
  в понеде́льник, в сре́ду и в пя́тницу.» «Э́то не ка́ждый день.» «Ну, и в
  суббо́ту.» «Ты хорошо́ пла́ваешь?» Twist: «Пла́вать я не уме́ю. Я хожу́
  в са́уну. Она́ в бассе́йне.»
- Grammar: seen: хожу́, хо́дишь (going regularly: lesson 40). Explained:
  the days of the week, в + accusative (в сре́ду, в пя́тницу, в суббо́ту),
  по + dative plural for "every" (по суббо́там: seen); уме́ть (be able, of
  a skill) against мочь (lesson 32).
- Words: бассе́йн, пла́вать, уме́ть, са́уна, every day of the week,
  ка́ждый. F: уме́ть = saper fare (я не уме́ю пла́вать = non so nuotare).
- Sounds: the ending -ться (пла́вать has none; учи́ться does: tsa).
- Culture: the banya (ба́ня) and the birch switch (ве́ник): well-known
  facts only.

### 28 · revision · 13 lines
- Recap scene: a grandson (m) phones his grandmother (f) to ask what to
  bring for her birthday; she needs nothing: she has milk, bread, tea, a
  new flat with a lift; he insists; twist: «Ничего́ не покупа́й. Приезжа́й
  с друзья́ми: я пригото́вила обе́д на два́дцать челове́к.» (adapt the
  words to those met).
- Sections: 1 the genitive singular (table: -а / -я, -ы / -и; pronouns:
  меня́, тебя́, его́, её, нас, вас, их) and its uses so far (у, нет, без,
  из, до, по́сле, quantity, ско́лько); 2 the dative singular (table; мне
  нра́вится, мне повезло́, age, дать кому́); 3 numbers 1–100 (table) and
  the noun after them: 1 / 2–4 / 5–20 (год, рубль, раз); 4 есть, пить,
  дать (дам, дашь, даст, дади́м, дади́те, даду́т: a completion), хоте́ть;
  5 -ся verbs (table); 6 the days of the week and в + accusative.

## Week 5

### 29 · A2 · 15 lines · ~108 words · Дава́й погуля́ем! (Facciamo una passeggiata!)
- Scene: a couple (f, m) on a Sunday. «Дава́й погуля́ем в па́рке!» «Дождь
  идёт.» «Ну и что? Возьмём зонт.» «Хорошо́. А пото́м?» «Пото́м поси́дим в
  кафе́.» «А пото́м?» «Пото́м пое́дем домо́й и посмо́трим фильм.» Twist:
  «Тогда́ дава́й сра́зу посмо́трим фильм. Парк и кафе́ — в фи́льме.»
- Grammar: explained: дава́й / дава́йте + the perfective's "we" form
  (let's: дава́й погуля́ем), + infinitive for imperfectives (дава́й
  гуля́ть); по- makes a short perfective (погуля́ть, посиде́ть,
  посмотре́ть); дождь идёт (it rains: "rain goes").
- Words: гуля́ть, погуля́ть, парк, дождь, зонт, взять (возьмём),
  посиде́ть, сра́зу, фильм. F: none.
- Sounds: from lesson 29 the figured line gives only the new words: how to
  read it.
- Culture: Moscow parks: Gorky Park, Sokolniki (names only).

### 30 · A2 · 15 lines · ~110 words · Я вас провожу́ (L'accompagno)
- Scene: late evening. A man (m) insists on walking a woman (f) home: «Я
  вас провожу́!» «Спаси́бо, не на́до.» «Нет, нет, уже́ темно́. Где вы
  живёте?» «В большо́м до́ме на углу́.» «На како́м углу́?» They walk; he
  talks about the dangers of the dark street. Twist: «Ну вот, мы пришли́.
  Мой дом.» «Как? Э́то же дом напро́тив кафе́. Мы бы́ли в двух шага́х.»
  «Да. Но вы так интере́сно расска́зывали.»
- Grammar: seen: в двух шага́х (lesson 63). Explained: adjectives in the
  prepositional (в большо́м до́ме, на ти́хой у́лице: -ом / -ой) and the
  accusative (в но́вую кварти́ру: -ую); проводи́ть (провожу́); на углу́
  (another -у place).
- Words: проводи́ть, темно́, у́гол, напро́тив, рассказа́ть, расска́зывать,
  на́до, интере́сно, ти́хий. F: none.
- Sounds: the hard л at the end (провожу́ has none; у́гол, *u*gal).
- Culture: none.

### 31 · A2 · 16 lines · ~112 words · Он уже́ ушёл (È già uscito)
- Scene: an office. A visitor (f) asks the secretary (m) for the director.
  «Ива́н Петро́вич пришёл?» «Пришёл. И ушёл.» «Когда́ он придёт?» «Он
  сказа́л, что придёт в три.» «А сейча́с два. Я подожду́.» ... At three:
  «Он пришёл?» «Нет. Он позвони́л: прие́дет за́втра.» Twist: «За́втра
  суббо́та.» «Вот поэ́тому он так и сказа́л.»
- Grammar: explained: при- (arrive) and у- (leave) with идти́ / е́хать:
  прийти́ (приду́, придёшь), уйти́ (уйду́), прие́хать, уе́хать; the past
  of идти́ and its family: шёл, шла, шло, шли (пришёл, пришла́, ушёл,
  ушла́); сказа́л, что ... (che: что).
- Words: прийти́, уйти́, прие́хать, уе́хать, подожда́ть, позвони́ть,
  сказа́ть, дире́ктор, секрета́рь. F: дире́ктор = direttore and also the
  head of a school or a firm.
- Sounds: шёл, ушла́: ш always hard, so шё said šo.
- Culture: name and patronymic at work (Ива́н Петро́вич): never "signor
  Ivanov".

### 32 · A2 · 16 lines · ~113 words · Зубно́й врач (Il dentista)
- Scene: a patient (m) phones a dental clinic; the receptionist (f) offers
  dates: «Че́рез неде́лю, в сре́ду.» «А ра́ньше нельзя́? У меня́ боли́т
  зуб.» «Тогда́ за́втра, в семь.» «Ве́чера?» «Утра́.» «В семь утра́? Я в
  семь утра́ ещё сплю.» Twist: «Зна́чит, зуб у вас боли́т не о́чень.»
- Grammar: explained: че́рез + accusative (in a week), наза́д (ago), в +
  hours (в семь, в три часа́: first look; the full time in lesson 52);
  утра́, ве́чера (of the morning, of the evening); у меня́ боли́т + thing
  (my ... hurts); мочь: могу́, мо́жешь, мо́гут; нельзя́ / мо́жно.
- Words: зуб, боле́ть (боли́т), че́рез, наза́д, ра́ньше, по́зже, мо́жно,
  нельзя́, мочь, спать (сплю). F: none.
- Sounds: зубно́й, зуб: з said s at the end (zup).
- Culture: none.

### 33 · A2 · 16 lines · ~114 words · Чита́л, но не прочита́л (L'ho letto, ma non finito)
- Scene: a mother (f) and her teenage son (m). «Ты сде́лал уро́ки?» «Я их
  де́лал.» «Сде́лал?» «Де́лал. Два часа́.» «А сде́лал?» «Нет.» «А кни́гу
  ты прочита́л?» «Я её чита́л.» ... Twist: «Ты что́-нибудь сего́дня
  сде́лал до конца́?» «Да. Я посмотре́л весь сериа́л.»
- Grammar: explained: aspect, properly: each verb comes in a pair; the
  imperfective tells an action in progress, a habit or simply that it
  happened (де́лал, чита́л); the perfective one finished action with its
  result (сде́лал, прочита́л); Italian trap: чита́л is not always
  "leggevo": "ho letto (ma non finito)" too; pairs met: де́лать /
  сде́лать, чита́ть / прочита́ть, смотре́ть / посмотре́ть, писа́ть /
  написа́ть, дари́ть / подари́ть; the perfective has no present (its
  present form is a future: lesson 26).
- Words: уро́ки, сде́лать, прочита́ть, посмотре́ть, сериа́л, до конца́,
  весь. F: уро́ки = homework (also lessons): уро́к is a school lesson.
- Sounds: none.
- Culture: none.
- Aside: this is the most important lesson of the course so far: reread
  its notes tomorrow.

### 34 · A2 · 16 lines · ~116 words · Но́вые сосе́ди (I nuovi vicini)
- Scene: a couple (f, m) who just moved in. «Кто живёт над на́ми?» «Над
  на́ми живёт пиани́ст.» «А под на́ми?» «Под на́ми — бараба́нщик.» «А
  ря́дом?» «Ря́дом — учи́тельница пе́ния.» «А мы?» Twist: «А мы ме́жду
  ни́ми. Без тишины́, но с му́зыкой. Кста́ти, я купи́л тебе́ беру́ши.»
  (earplugs).
- Grammar: explained: над, под, ме́жду, пе́ред, ря́дом с + instrumental
  (над на́ми, под ни́ми); от and без + genitive; the instrumental of the
  pronouns (мной, тобо́й, ним, ней, на́ми, ва́ми, ни́ми); adjectives in
  the accusative (но́вую, но́вого for living beings: first look).
- Words: сосе́д, над, под, ме́жду, ря́дом, пиани́ст, бараба́нщик, пе́ние,
  му́зыка, кста́ти, беру́ши. F: none.
- Sounds: none.
- Culture: life in a block of flats: noise rules at night (quiet hours
  exist in law, regional details vary: no numbers).

### 35 · revision · 14 lines
- Recap scene: an Italian (m) describes his new flat in Moscow to a
  Russian colleague (f): the floor, the neighbours above and below, the
  shops nearby, when he arrived; twist: she knows the building: she lives
  there, on the floor above (she is the "pianist").
- Sections: 1 the six cases in the singular: the full noun table
  (masculine, neuter, feminine in -а and -ь); 2 adjectives in the singular
  (nominative, accusative, prepositional, instrumental: table); 3 the
  personal pronouns in every case (table); 4 prepositions and their cases
  (table: в / на, из, у, без, от, до, по́сле, к, по, с, над, под, ме́жду,
  пе́ред, о); 5 aspect: what it is, the pairs met, how a pair is made
  (prefix: с-, про-, по-, на-; other suffix: дава́ть / дать); 6 при- and
  у-: the motion verbs met with prefixes; 7 time words: че́рез, наза́д, в
  + day, the accusative of duration (два часа́, всю неде́лю).

## Week 6

### 36 · A2 · 16 lines · ~119 words · Что наде́ть? (Cosa mi metto?)
- Scene: a wife (f) dresses her husband (m) for an important meeting:
  «Наде́нь си́ний костю́м.» «А руба́шку?» «Бе́лую.» «А га́лстук?»
  «Кра́сный. Нет, лу́чше зелёный.» «А брю́ки?» Twist: «Брю́ки не на́до. У
  тебя́ видеозвоно́к.»
- Grammar: explained: наде́ть (put on: наде́нь) against одева́ться (get
  dressed: одева́юсь) and носи́ть (wear habitually); adjectives in the
  accusative feminine (бе́лую руба́шку) and masculine inanimate (кра́сный
  га́лстук, unchanged); colours.
- Words: наде́ть, одева́ться, костю́м, руба́шка, брю́ки, ю́бка, пла́тье,
  си́ний, голубо́й, бе́лый, чёрный, кра́сный, зелёный, лу́чше,
  видеозвоно́к. F: си́ний = dark blue, голубо́й = light blue: Russian has
  two colours where Italian says "blu / azzurro" loosely.
- Sounds: none.
- Culture: colours: си́ний and голубо́й as two different colours, not
  shades.

### 37 · A2 · 16 lines · ~120 words · Инстру́кция (Le istruzioni)
- Scene: two flatmates (m, f) assemble a bookcase. «Ты не зна́ешь, где
  ма́ленькая дета́ль?» «Не зна́ю. Посмотри́ в инстру́кции.» «Здесь не
  напи́сано, ну́жна ли она́.» ... At the end the bookcase stands. Twist:
  «Гото́во! Но одна́ дета́ль оста́лась.» «Зна́чит, она́ была́ ли́шняя.»
  «И́ли шкаф сейча́с упадёт.»
- Grammar: explained: ли for "if / whether" in indirect questions (не
  зна́ю, ну́жна ли она́: never е́сли, which is "if" of conditions); ну́жен
  / нужна́ / ну́жно (needed: a short adjective); пере- (redo: переде́лать)
  as a first non-motion prefix.
- Words: шкаф, дета́ль, инстру́кция, ну́жен, ли́шний, упа́сть,
  переде́лать, гото́во. F: е́сли = if of a condition, ли = whether.
- Sounds: none.
- Culture: none.

### 38 · A2 · 16 lines · ~122 words · У врача́ (Dal medico)
- Scene: a doctor (f) and a patient (m). «Как вы себя́ чу́вствуете?»
  «Пло́хо. У меня́ боли́т голова́, и мне всё вре́мя хо́лодно.» «Вы мно́го
  рабо́таете?» «О́чень мно́го.» «Вам ну́жно ме́ньше рабо́тать и бо́льше
  спать.» Twist: «До́ктор, а вы мо́жете э́то написа́ть? Для моего́
  нача́льника.»
- Grammar: explained: себя́ (oneself: чу́вствовать себя́); impersonal
  dative states: мне хо́лодно, мне пло́хо, мне лу́чше; вам ну́жно +
  infinitive; моего́ (мой in the genitive: a first look).
- Words: чу́вствовать, голова́, боле́ть, хо́лодно, тепло́, лека́рство,
  реце́пт, нача́льник, температу́ра. F: реце́пт = prescription and recipe;
  кабине́т = the doctor's consulting room or a study, not a cabinet.
- Sounds: чу́вствовать: the first в is silent (*ciust*vavat').
- Culture: the "больни́чный": a sick note from the doctor for the
  employer.

### 39 · A2 · 16 lines · ~124 words · Чем ты занима́ешься? (Cosa fai nel tempo libero?)
- Scene: a first date (f, m). «Чем ты занима́ешься в свобо́дное вре́мя?»
  «Я занима́юсь спо́ртом.» «Каки́м?» «Ша́хматами.» «Э́то спорт?»
  «Коне́чно. Я ду́маю три часа́, и пото́м о́чень хочу́ есть.» She says she
  runs, swims, does yoga. Twist: «А ты чем увлека́ешься?» «Я?
  Спортсме́нами.»
- Grammar: explained: занима́ться and увлека́ться + instrumental
  (спо́ртом, му́зыкой, ша́хматами: the instrumental plural first seen);
  чем? (with what, the instrumental of что).
- Words: занима́ться, увлека́ться, свобо́дное вре́мя, спорт, ша́хматы,
  йо́га, бе́гать, коне́чно. F: занима́ться спо́ртом = fare sport (not
  "occuparsi").
- Sounds: коне́чно said ka*nieš*na.
- Culture: chess in Russia: clubs, parks, a game taught at school.

### 40 · A2 · 16 lines · ~125 words · Бе́гать и бежа́ть (Correre)
- Scene: in the morning, a woman (f) meets a neighbour (m) running. «Ты
  бе́гаешь ка́ждое у́тро?» «Ка́ждое у́тро. Я бе́гаю в па́рке, два ра́за в
  неде́лю е́зжу на велосипе́де.» «Молоде́ц! А сейча́с куда́ бежи́шь?»
  Twist: «На авто́бус. Я опа́здываю на рабо́ту!»
- Grammar: explained: the pairs of motion verbs: one direction, now
  (идти́, е́хать, бежа́ть, лете́ть) against going about, habit, there and
  back (ходи́ть, е́здить, бе́гать, лета́ть); бежа́ть: бегу́, бежи́шь,
  бегу́т; е́здить: е́зжу, е́здишь.
- Words: бе́гать, бежа́ть, е́здить, велосипе́д, авто́бус, опа́здывать, раз
  в неде́лю. F: none.
- Sounds: е́зжу: зж is one long ž (*ie*zžu).
- Culture: none.

### 41 · A2 · 16 lines · ~126 words · Кто съел торт? (Chi ha mangiato la torta?)
- Scene: an office the morning after a party. A manager (f) and an
  employee (m). «Кто съел торт?» «Никто́.» «А где торт?» «Никто́ не
  зна́ет.» «Кто́-то же его́ съел!» «Я ничего́ не ви́дел. Я никогда́ не ем
  сла́дкое.» Twist: «Хорошо́. Тогда́ почему́ у кота́ на носу́ крем?» «Кот
  то́же ничего́ не ви́дел.»
- Grammar: explained: never one negation: никто́ не, ничего́ не, никогда́
  не, нигде́ не (the double negative is the rule, as in "non ho visto
  niente"); кто́-то (someone: seen); съесть (съел: perfective of есть).
- Words: съесть, никто́, ничего́, никогда́, нигде́, кот, нос, крем,
  сла́дкое, ви́деть. F: none (Italian has the double negation too: Russian
  goes further: никто́ никогда́ ничего́ не ...).
- Sounds: съел: ъ keeps с hard before е (siel).
- Culture: none.

### 42 · revision · 14 lines
- Recap scene: two neighbours (f, m) at the bus stop: who goes where,
  every morning or now, on foot or by bus; nobody has seen the bus; twist:
  the bus never comes because today the route is closed, and both knew it
  (each thought the other did not).
- Sections: 1 the motion verbs: the pairs in a table (идти́ / ходи́ть,
  е́хать / е́здить, бежа́ть / бе́гать, лете́ть / лета́ть, плыть /
  пла́вать) with their present; 2 when to use which (now, one way; habit,
  round trip, ability) with examples from the lessons; 3 the prefixes met:
  при-, у-, пере-, про-, под- (table of meanings); 4 the instrumental:
  nouns, adjectives, pronouns, and its uses (с, над, под, ме́жду,
  занима́ться, the time words); 5 negation with ни- (table); 6 себя́; 7 ли
  and е́сли.

## Week 7

### 43 · A2 · 16 lines · ~128 words · Вы́играл! (Ha vinto!)
- Scene: a man (m) tells his wife (f) he has won a prize at a company
  quiz. «Я вы́играл!» «Что?» «Пое́здку на дво́их на мо́ре!» «Когда́?» «Мы
  вы́летим в пя́тницу.» «В пя́тницу я рабо́таю.» He reads the details: a
  week on the Black Sea. Twist: «Ничего́. Пое́ду с ма́мой.» «С твое́й
  ма́мой?» «Нет, с твое́й. Она́ уже́ собрала́ чемода́н.»
- Grammar: explained: вы- (out, and doing something through: вы́йти,
  вы́играть, вы́пить, вы́учить; the stress always on вы́ in the
  perfective); ста́ло + dative state (мне ста́ло лу́чше: seen if used).
- Words: вы́играть, пое́здка, на дво́их, вы́лететь, верну́ться, чемода́н,
  Чёрное мо́ре. F: none.
- Sounds: вы́-: a stressed prefix.
- Culture: the Black Sea resorts, Sochi (name only).

### 44 · A2 · 16 lines · ~129 words · Неуже́ли? (Davvero?)
- Scene: two friends (f, f) gossip. «Ты зна́ешь, На́стя вы́шла за́муж!»
  «Неуже́ли? За кого́?» «За Ди́му.» «За како́го Ди́му?» «За своего́
  бы́вшего му́жа.» «А он?» «Он то́же о́чень рад. Он жени́лся на ней
  второ́й раз.» Twist: «Тогда́ пода́рок я не покупа́ю: в про́шлый раз я им
  уже́ подари́ла холоди́льник.»
- Grammar: explained: marrying depends on who: a woman вы́шла за́муж за +
  accusative, a man жени́лся на + prepositional, a couple пожени́лись;
  за́мужем / жена́т (married); неуже́ли (really?); свой (one's own: a
  first look).
- Words: вы́йти за́муж, жени́ться, за́мужем, жена́т, бы́вший, сва́дьба,
  неуже́ли, свой. F: Italian "sposarsi" is three Russian expressions.
- Sounds: none.
- Culture: weddings: the registry office (ЗАГС) and the celebration.

### 45 · A2 · 16 lines · ~130 words · Мне кто́-нибудь звони́л? (Mi ha chiamato qualcuno?)
- Scene: a man (m) comes home; his teenage daughter (f) has been at home
  all day. «Мне кто́-нибудь звони́л?» «Кто́-то звони́л.» «Кто?» «Не зна́ю.
  Он не сказа́л.» «Он что́-нибудь переда́л?» «Сказа́л, что позвони́т ещё
  раз.» «А что́-нибудь ещё?» «Да: что ты до́лжен ему́ ты́сячу рубле́й.»
  Twist: «Тогда́, е́сли он позвони́т, меня́ нет до́ма.»
- Grammar: explained: -нибудь (anyone at all, in questions and requests)
  against -то (someone, but I don't know who): кто́-нибудь / кто́-то,
  что́-нибудь / что́-то; переда́ть (pass on a message).
- Words: звони́ть, позвони́ть, переда́ть, ещё раз, до́лжен (owing money).
  F: none.
- Culture: none.

### 46 · A2 · 16 lines · ~131 words · Говоря́т... (Si dice...)
- Scene: two employees (f, m) at the coffee machine. «Говоря́т, у нас
  бу́дет но́вый дире́ктор.» «Кто говори́т?» «Все говоря́т.» «И како́й он?»
  «Говоря́т, о́чень стро́гий. Он не лю́бит, когда́ опа́здывают.» Twist: «А
  ещё говоря́т, что он лю́бит ко́фе.» «Да. Я как раз иду́ за ко́фе. Я ваш
  но́вый дире́ктор.»
- Grammar: explained: the "they" form with no subject for "si dice",
  "dicono" (говоря́т, пи́шут): Italian does the same; когда́ (when) in a
  sentence; за + instrumental for fetching (иду́ за ко́фе: seen, lesson
  61).
- Words: говоря́т, все, стро́гий, опа́здывать, как раз, когда́. F:
  стро́гий = severo, never "strano" (стра́нный).
- Sounds: none.
- Culture: none.

### 47 · A2 · 16 lines · ~132 words · Кем ты бу́дешь? (Cosa farai da grande?)
- Scene: a kindergarten teacher (f) asks a little girl (f) what her
  friends will be. «Кем ста́нет Ми́ша?» «Ми́ша ста́нет космона́втом.» «А
  Ма́ша?» «Ма́ша бу́дет врачо́м.» «А Пе́тя?» «Пе́тя бу́дет по́варом: он
  всё вре́мя ест.» Twist: «А ты?» «А я ста́ну ба́бушкой. Ба́бушка ничего́
  не де́лает, и все её лю́бят.»
- Grammar: explained: стать / быть + instrumental for what someone becomes
  or will be (ста́ну космона́втом, бу́дет врачо́м); кем? (as what).
- Words: стать (ста́ну), космона́вт, по́вар, врач, лётчик, учи́тель, кем.
  F: none.
- Sounds: none.
- Culture: Yuri Gagarin, the first man in space, 1961.

### 48 · A2 · 14 lines · ~133 words · Сообще́ние от ма́мы (Un messaggio della mamma)
- Scene: a voicemail, one voice (f): a mother tells her grown-up son what
  she will do and what he must do: «Я позвоню́ ве́чером. За́втра я бу́ду
  рабо́тать весь день. Купи́ хлеб, позвони́ ба́бушке...», a long list in
  imperfective and perfective futures. Twist at the end: «И не забу́дь:
  за́втра твой день рожде́ния. С днём рожде́ния, сыно́к!»
- Grammar: explained: the two futures: бу́ду рабо́тать (in progress, all
  day) against позвоню́, куплю́ (once, done): the same choice as in the
  past (lesson 33); не забу́дь (perfective imperative); с днём рожде́ния.
- Words: сообще́ние, позвони́ть, забы́ть, день рожде́ния, сыно́к, весь
  день. F: none.
- Sounds: none.
- Culture: birthdays: the person celebrating invites and pays.
- Aside: tomorrow a revision lesson, then the second wave: read its
  instructions.

### 49 · revision · 15 lines
- Recap scene: a husband (m) and wife (f) plan the weekend at the dacha:
  what each will do, who will drive, who has already done what; twist:
  after the whole plan she reminds him that the car is at the mechanic's
  until Monday.
- Sections: 1 aspect, the whole picture: past, future, infinitive,
  imperative (table, with examples met); 2 aspect against Italian: passato
  prossimo, imperfetto, futuro (table: what each Russian form covers); 3
  how pairs are made (prefix; -ыва- / -ива- / -а- suffixes; different
  words: говори́ть / сказа́ть, брать / взять); 4 стать and быть +
  instrumental; 5 -нибудь and -то (table); 6 the dative states and
  impersonal sentences (мне хо́лодно, мне ну́жно, мне повезло́, ста́ло
  лу́чше); 7 the "they" form for "si". Aside: the second wave starts
  tomorrow.

## Week 8

### 50 · A2 · 16 lines · ~135 words · Собесе́дование (Il colloquio)
- Scene: a job interview at a bookshop. The manager (f) and a candidate
  (m). «Сади́тесь, пожа́луйста. Расскажи́те о себе́.» «Я о́чень люблю́
  кни́ги. Я чита́ю ка́ждый день.» «У вас есть о́пыт?» «Я чита́ю уже́
  два́дцать лет.» «Я име́ю в виду́ о́пыт рабо́ты в магази́не.» «Нет. Но я
  бы́стро учу́сь.» «Каки́е кни́ги вы бу́дете продава́ть?» Twist:
  «Продава́ть? Я ду́мал, я бу́ду их чита́ть.»
- Grammar: explained: aspect in polite requests: сади́тесь, расскажи́те,
  проходи́те (the imperfective imperative invites: please, go ahead; the
  perfective asks for one thing); уже́ + present for "da" (я чита́ю уже́
  два́дцать лет = leggo da vent'anni: the Italian present matches); о
  себе́.
- Words: собесе́дование, о́пыт, име́ть в виду́, учи́ться, продава́ть,
  сади́ться, бы́стро. F: none.
- Sounds: none.
- Culture: none.
- Aside: the second wave starts today: with each new lesson, take lesson 1
  again (tomorrow lesson 2...): read its Italian, say the Russian aloud,
  then compare. Instructions in full here.

### 51 · B1 · 16 lines · ~136 words · Бланк (Il modulo)
- Scene: a hotel reception. The receptionist (f) fills in a form for a
  guest (m). «Ва́ше и́мя?» «Ива́н.» «О́тчество?» «Ива́нович.» «Фами́лия?»
  «Ивано́в.» «Ме́сто рожде́ния?» «Ива́ново.» «Вы шу́тите?» «Нет. Шучу́ я
  ре́дко.» Twist: «Зато́ бланк вы заполня́ете бы́стро.» «Да. Моя́ жена́
  то́же. Она́ Ивано́ва.»
- Grammar: explained: neuter nouns in their cases (ме́сто, окно́, по́ле)
  and the ten in -мя: и́мя, вре́мя (и́мени, вре́мени); the patronymic
  formed (-ович / -овна, -евич / -евна); шути́ть (шучу́).
- Words: бланк, и́мя, о́тчество, фами́лия, ме́сто рожде́ния, вре́мя,
  шути́ть, заполня́ть. F: фами́лия again (cognome).
- Sounds: none.
- Culture: Ivanovo, a real city northeast of Moscow, known for its textile
  industry.

### 52 · B1 · 16 lines · ~138 words · Полови́на второ́го (L'una e mezza)
- Scene: two friends (m, f) arrange to meet: «Встре́тимся в полови́не
  второ́го?» «Хорошо́. В полвторо́го у метро́.» At half past two he
  phones: «Ты где?» «До́ма. А ты?» «У метро́. Уже́ час жду.» Twist:
  «Полови́на второ́го — э́то же полтора́ часа́ наза́д!» «Как? Второ́й час
  — э́то два!» (he understood "second" as two o'clock).
- Grammar: explained: telling the time: час, два / три / четы́ре часа́,
  пять часо́в; в + accusative (в два часа́); half past is "half of the
  next hour" (полови́на второ́го = 1:30, a trap for Italians); без пяти́
  два (five to two); ordinal numbers first look (пе́рвый ... деся́тый);
  the reflexive future (встре́тимся).
- Words: полови́на, полтора́, без, ждать (жду), встре́титься, у метро́,
  ordinals 1–10. F: "l'una e mezza" is полови́на второ́го.
- Sounds: none.
- Culture: none.

### 53 · B1 · 17 lines · ~140 words · В гостя́х (Ospiti)
- Scene: guests (f) arrive at a host's (m) flat. «Проходи́те,
  раздева́йтесь! Вот та́почки.» «Спаси́бо. У вас всегда́ так чи́сто?»
  «Нет, то́лько когда́ у нас го́сти.» The host offers tea, talks about the
  flat, «об э́том мы поговори́м пото́м». Twist: «Тогда́ приходи́те к нам
  ча́ще: у вас бу́дет чи́сто ка́ждую неде́лю.» (the guest's line).
- Grammar: explained: у + genitive for "at someone's place" (у нас до́ма,
  у ба́бушки, у врача́); э́тот and тот in every case (об э́том, в э́том, к
  тому́); проходи́те, раздева́йтесь (imperfective invitations, lesson 50);
  ча́ще (more often: comparatives in lesson 59).
- Words: го́сти, в гостя́х, раздева́ться, та́почки, чи́сто, поговори́ть,
  ча́сто. F: none.
- Sounds: none.
- Culture: guests take off their shoes and get slippers; never shake hands
  across the threshold (a common superstition).

### 54 · B1 · 17 lines · ~141 words · Мно́го дете́й (Tanti bambini)
- Scene: a stationery shop before 1 September. The shop assistant (f) and
  a father (m) with a list: «Пять тетра́дей, де́сять ру́чек, три пена́ла,
  шесть пар носко́в...» «Носко́в? У нас нет носко́в.» «Ой, э́то друго́й
  спи́сок.» «У вас мно́го дете́й?» «Пять.» «А ско́лько лет ста́ршей
  до́чери?» «Двена́дцать.» «А мла́дшему?» Twist: «Три. Он в шко́лу не
  хо́дит, но рису́ет во всех тетра́дях.»
- Grammar: explained: the genitive plural (after мно́го, ма́ло, ско́лько,
  5 and more): -ов / -ев (носко́в, пена́лов), -ей after a soft consonant
  or ж, ш, ч, щ (тетра́дей, враче́й), no ending for most -а and -о nouns
  (книг, ру́чек, мест), and the irregulars (люде́й, дете́й, лет); дочь and
  мать: до́чери, ма́тери in every case but the nominative and accusative.
- Words: тетра́дь, ру́чка, пена́л, носки́, па́ра, ста́рший, мла́дший,
  рисова́ть. F: ру́чка = penna and handle; пена́л = pencil case (no
  penalty).
- Sounds: none.
- Culture: 1 September, the start of the school year (День зна́ний), with
  flowers for the teacher.

### 55 · B1 · 17 lines · ~142 words · На рыба́лке (A pesca)
- Scene: two friends (m, m) by a lake at dawn. They wait for fish, the
  bait, the cold. «Ты пришёл сюда́ в пять утра́ — заче́м?» «Ры́ба
  просыпа́ется ра́но.» «А когда́ мы уйдём?» «Когда́ ры́ба уйдёт.» They
  walk round the lake, cross a bridge, go up to the road and come back.
  Twist: «Ну что, ры́бы нет. Пойдём домо́й?» «Пойдём. А ры́бу ку́пим в
  магази́не: жена́ не узна́ет.»
- Grammar: explained: the motion prefixes as a system: with идти́ they
  make perfectives (прийти́, уйти́, вы́йти, зайти́, перейти́, пройти́,
  подойти́: once, done), with -ходи́ть imperfectives (приходи́ть,
  уходи́ть, выходи́ть...: habit, process); the same with е́хать /
  -езжа́ть; the future of -ся verbs (просну́ться, просну́сь).
- Words: рыба́лка, ры́ба, о́зеро, мост, доро́га, просыпа́ться, ра́но,
  узна́ть, обойти́. F: none.
- Sounds: none.
- Culture: fishing, also on the ice in winter.

### 56 · revision · 15 lines
- Recap scene: an Italian (f) tries to arrange a dinner with three Russian
  friends by phone: times, places, who comes at what time; twist: after
  all the half-past-the-next-hour confusion, everybody arrives at
  different times and the only one on time is the Italian.
- Sections: 1 the genitive plural (table of endings, the irregulars met);
  2 numbers with nouns, complete (1, 2–4, 5–20, 21, 22, 25...); 3 telling
  the time (table: hours, half, quarter, to and past); 4 the neuter nouns,
  and и́мя, вре́мя, мать, дочь (tables); 5 the motion prefixes: perfective
  with идти́ / е́хать, imperfective with -ходи́ть / -езжа́ть (table of
  seven prefixes with their meanings); 6 э́тот, тот, весь in every case
  (table); 7 imperatives that invite (imperfective) and that ask
  (perfective).

## Week 9

### 57 · B1 · 17 lines · ~146 words · Зима́ (L'inverno)
- Scene: an Italian student (m) and a Muscovite (f) in December. «Ты
  ката́ешься на конька́х?» «Нет. В Ита́лии я не ката́лся.» «Зимо́й в
  Москве́ все ката́ются: на конька́х, на лы́жах, на са́нках.» «А что вы
  де́лаете ле́том?» «Ле́том мы ждём зи́му.» She talks about the cold,
  minus twenty. Twist: «А когда́ здесь весна́?» «В ма́е. Е́сли повезёт.»
- Grammar: explained: seasons and times of day in the instrumental
  (зимо́й, ле́том, весно́й, о́сенью) as in lesson 11; ката́ться на +
  prepositional (skate, ski, sledge: going about for pleasure); the two
  conjugations compared once more, with the verbs that change consonant
  (ката́ться is regular; ходи́ть → хожу́, ви́деть → ви́жу).
- Words: зима́, весна́, ле́то, о́сень, ката́ться, коньки́, лы́жи, са́нки,
  моро́з, ми́нус, гра́дус. F: none.
- Sounds: none.
- Culture: the Russian winter: the skating rinks in the parks, the frost
  that makes snow creak.

### 58 · B1 · 17 lines · ~147 words · Помоги́ мне! (Aiutami!)
- Scene: a friend (f) asks a neighbour (m) to look after her cat. «Ты
  мо́жешь мне помо́чь? Я уезжа́ю на неде́лю.» «Куда́?» «В командиро́вку, в
  Каза́нь. С пе́рвого по седьмо́е ма́рта.» She gives instructions: feed
  him twice a day, he often hides, he sometimes sleeps in the wardrobe.
  Twist: «А как его́ зову́т?» «Ника́к. Он не отвеча́ет, когда́ его́
  зову́т.»
- Grammar: explained: помо́чь + dative (помоги́ мне, помогу́ тебе́); на +
  accusative for a planned length (уезжа́ю на неде́лю) against the plain
  accusative (жила́ там неде́лю); быва́ть (to happen, to be from time to
  time); the months (в ма́рте; с ... по ... for dates).
- Words: помо́чь, уезжа́ть, командиро́вка, корми́ть, пря́таться, быва́ть,
  шкаф, the twelve months. F: командиро́вка = a business trip (no
  "commando").
- Sounds: none.
- Culture: Kazan, the capital of Tatarstan on the Volga.

### 59 · B1 · 17 lines · ~148 words · Лу́чше по́здно (Meglio tardi)
- Scene: a couple (m, f) in a shop comparing two flats' prices or two
  phones: «Э́тот деше́вле, но тот лу́чше.» «Тот доро́же.» «Зато́ он
  быстре́е и бо́льше.» They compare everything; «Чем доро́же, тем лу́чше?»
  «Не всегда́.» Twist: they decide to wait for next year's model: «Он
  бу́дет ещё лу́чше.» «И ещё доро́же.» «Зато́ мы бу́дем ста́рше и умне́е.»
- Grammar: explained: the comparative: -ее / -ей (быстре́е, умне́е) and
  the irregulars (лу́чше, ху́же, бо́льше, ме́ньше, доро́же, деше́вле,
  ста́рше); чем (than) or the genitive; чем ..., тем (the more ..., the
  more); the prepositional plural (в магази́нах, на телефо́нах: -ах).
- Words: деше́вле, доро́же, лу́чше, ху́же, быстре́е, бо́льше, ме́ньше,
  ста́рше, умне́е, зато́, моде́ль. F: none.
- Sounds: none.
- Culture: none.

### 60 · B1 · 17 lines · ~150 words · Пусть игра́ют! (Lasciali giocare!)
- Scene: a mother (f) and father (m) watch their three children in the
  snow. «Они́ уже́ два часа́ на у́лице.» «Пусть игра́ют.» «Они́
  замёрзнут.» «Пусть замёрзнут. Зато́ бу́дут здоро́выми.» «Когда́ я была́
  ма́ленькой, я то́же так игра́ла.» Twist: «А где ты была́ ма́ленькой?» «В
  Со́чи.» (where it hardly snows).
- Grammar: explained: пусть + the third person (let them, may he); быть +
  instrumental in the past and future (была́ ма́ленькой, бу́дут
  здоро́выми) against the nominative (она́ ма́ленькая); the dative and
  instrumental plural (де́тям, с детьми́: -ам, -ами; the irregular
  детьми́, людьми́).
- Words: пусть, игра́ть, замёрзнуть, здоро́вый, снег, де́ти, де́тство. F:
  none.
- Sounds: none.
- Culture: children play outside in winter: a Russian conviction that the
  cold is healthy.

### 61 · B1 · 17 lines · ~150 words · Сходи́ за хле́бом (Vai a prendere il pane)
- Scene: a mother (f) sends her son (m) to the shop. «Сходи́ за хле́бом,
  пожа́луйста.» «Сейча́с.» «Не сейча́с, а сра́зу. И не забу́дь молоко́.»
  «Что́бы не забы́ть, напиши́ спи́сок.» She dictates a long list. Twist:
  «Ты всё записа́л?» «Да. А тепе́рь что́бы я ничего́ не забы́л, пойдём
  вме́сте.»
- Grammar: explained: за + instrumental for fetching (за хле́бом, за
  ко́фе: lesson 46); что́бы + infinitive (in order to: что́бы не забы́ть);
  aspect in the imperative: one thing to do now is perfective (сходи́,
  напиши́), a ban is imperfective (не опа́здывай), and a warning "mind you
  don't" keeps the perfective (не забу́дь); сходи́ть (go and come back).
- Words: сходи́ть, что́бы, забы́ть, забыва́ть, записа́ть, спи́сок, сра́зу.
  F: none.
- Sounds: none.
- Culture: none.

### 62 · B1 · 17 lines · ~151 words · В аэропорту́ (All'aeroporto)
- Scene: a phone call between a wife (f) in the arrivals hall and her
  husband (m). «Ты где?» «В аэропорту́.» «Я то́же в аэропорту́. Где
  и́менно?» «У вы́хода, о́коло кафе́.» «Како́го кафе́? Здесь три кафе́.»
  «Иди́ пря́мо, пото́м нале́во.» «Я иду́...» Twist: «Подожди́, а в како́м
  ты аэропорту́?» «В Шереме́тьеве.» «А я во Вну́кове.»
- Grammar: explained: the prepositional in -у after в / на for some
  masculine nouns (в аэропорту́, в саду́, в лесу́, на мосту́, в шкафу́, на
  углу́: lesson 9 and 30); в како́м часу́ / во второ́м часу́ (between one
  and two); imperatives of motion verbs (иди́, иди́те; не ходи́!).
- Words: аэропо́рт, вы́ход, о́коло, и́менно, ждать, лес, сад. F: none.
- Sounds: none.
- Culture: Moscow's airports: Sheremetyevo, Vnukovo, Domodedovo.

### 63 · revision · 15 lines
- Recap scene: a grandfather (m) shows his granddaughter (f) a map and
  tells her where he skated, fished and walked when he was young, with
  comparisons to today; twist: she shows him that the lake on his map is
  now a shopping centre, and he says the skating there was better anyway.
- Sections: 1 the plural cases: dative, instrumental, prepositional (-ам,
  -ами, -ах: one ending for every gender; table); 2 the comparative (table
  regular and irregular; чем; чем ..., тем); 3 the imperative and aspect
  (do / don't table); 4 seasons, months, dates first look (с ... по ..., в
  ма́рте); 5 что́бы + infinitive; 6 the prepositional in -у (list); 7
  numbers declined, first look (с двумя́, о пяти́, в двух шага́х).
- Aside: you have now met every case in the singular and the plural.

## Week 10

### 64 · B1 · 17 lines · ~152 words · Добро́ пожа́ловать! (Benvenuti!)
- Scene: arrivals: a driver (m) with a name sign meets a businesswoman (f)
  after a delay. «Наш рейс заде́ржали на три часа́. Вы жда́ли?» «Ничего́,
  я ждал.» «Мы вы́летели из Ри́ма в де́сять, а прилете́ли в два.» They
  walk out, he carries her case, he looks around the car park. Twist: «Вы
  так до́лго жда́ли...» «Да. Так до́лго, что тепе́рь не по́мню, где
  поста́вил маши́ну.»
- Grammar: explained: вы- / при- / у- with лете́ть (вы́лететь, прилете́ть,
  улете́ть); на + accusative for a delay (опозда́ть на час, заде́ржан на
  три часа́); заде́ржан, закры́т (short passive forms: seen since lesson
  4, a first explanation).
- Words: рейс, заде́ржать, вы́лететь, прилете́ть, табли́чка, чемода́н,
  води́тель, добро́ пожа́ловать. F: none.
- Sounds: none.
- Culture: none.

### 65 · B1 · 17 lines · ~152 words · Чемода́н (La valigia)
- Scene: a couple (f, m) pack before a holiday. «Куда́ ты положи́л
  па́спорт?» «В карма́н.» «В како́й карма́н?» «В тот, кото́рый ...» She
  puts the shoes in the case, stands the bottle upright, hangs his shirt;
  he lays things on the bed. Twist: «Па́спорт лежи́т в карма́не, руба́шка
  виси́т в шкафу́... а где чемода́н?» «Стои́т в маши́не. В маши́не,
  кото́рую мы прода́ли вчера́.»
- Grammar: explained: Italian "mettere" is three verbs: класть / положи́ть
  (lay), ста́вить / поста́вить (stand), ве́шать / пове́сить (hang); and
  being somewhere: лежа́ть, стоя́ть, висе́ть; кото́рый seen (lesson 68).
- Words: положи́ть, поста́вить, пове́сить, лежа́ть, стоя́ть, висе́ть,
  па́спорт, карма́н, чемода́н, буты́лка, прода́ть. F: none.
- Sounds: none.
- Culture: none.

### 66 · B1 · 17 lines · ~153 words · Перее́зд (Il trasloco)
- Scene: friends help a couple move. A man (m) carries boxes, a woman (f)
  directs: «Неси́ э́ту коро́бку на ку́хню.» «Я её несу́ уже́ час. Кто её
  вёз?» «Её везли́ в маши́не, а тепе́рь ты её несёшь.» She leads the
  child, the dog is led... Twist: «Что в э́той коро́бке? Она́ тяжёлая.»
  «Кни́ги. Мы их перево́зим уже́ четвёртый раз и ни ра́зу не чита́ли.»
- Grammar: explained: carrying verbs, with the same pairs as going: нести́
  / носи́ть (carry on foot), вести́ / води́ть (lead), везти́ / вози́ть
  (carry by vehicle); with prefixes: принести́, перевезти́, отвести́.
- Words: перее́зд, коро́бка, нести́, везти́, вести́, тяжёлый, ни ра́зу,
  отвести́. F: none.
- Sounds: none.
- Culture: none.

### 67 · B1 · 17 lines · ~154 words · Но́мер на двои́х (Una camera doppia)
- Scene: a guest (m) phones a hotel (f). «Я хоте́л бы заказа́ть но́мер.»
  «На ско́лько челове́к?» «Нас тро́е: я, жена́ и сын.» «Вы могли́ бы
  сказа́ть, на каки́е числа́?» «С деся́того по пятна́дцатое.» «Есть но́мер
  на двои́х и дополни́тельная крова́ть.» Twist: «А для соба́ки?» «Соба́ки
  у нас не живу́т.» «Она́ не бу́дет жить, она́ бу́дет спать.»
- Grammar: explained: бы + past for polite wishes and requests (я хоте́л
  бы, вы могли́ бы); collective numbers for people (дво́е, тро́е, на
  двои́х); челове́к after numbers (пять челове́к); dates with ordinals in
  the genitive (с деся́того).
- Words: заказа́ть, но́мер, челове́к, дво́е, тро́е, число́, крова́ть,
  дополни́тельный. F: но́мер = hotel room as well as number.
- Sounds: none.
- Culture: none.

### 68 · B1 · 17 lines · ~154 words · Пойдём в теа́тр (Andiamo a teatro)
- Scene: a couple (f, m) at the theatre. «Не опа́здывай: в гардеро́бе
  всегда́ о́чередь.» He wants to keep his coat; «В зал в пальто́ нельзя́.»
  «Тогда́ сходи́ в буфе́т, а я сдам пальто́.» They talk about the play and
  the actor кото́рый plays the lead. After the play: «Тебе́ понра́вился
  спекта́кль?» Twist: «О́чень. Осо́бенно буфе́т.»
- Grammar: explained: кото́рый (who, which) in its cases (актёр, кото́рый
  игра́ет; теа́тр, в кото́ром...); нельзя́ + imperfective (not allowed) /
  + perfective (not possible: нельзя́ войти́, the door is locked);
  сходи́ть / съе́здить (go there and back).
- Words: теа́тр, гардеро́б, о́чередь, пальто́, буфе́т, спекта́кль, акт,
  актёр, сдать. F: арти́ст = any performer (actor, singer), not only a
  painter or an artist.
- Sounds: none.
- Culture: the theatre cloakroom: coats are always left there; the theatre
  buffet in the interval.

### 69 · B1 · 17 lines · ~154 words · Не та сва́дьба (Il matrimonio sbagliato)
- Scene: a man (m) arrives at a wedding restaurant with a present; a woman
  (f) welcomes him. «Вы от неве́сты и́ли от жениха́?» «От жениха́. Мы
  вме́сте учи́лись.» «Как интере́сно! А где?» «В Каза́ни.» «Жени́х из
  Новосиби́рска и никогда́ не был в Каза́ни.» Twist: «Зна́чит, я попа́л не
  на ту сва́дьбу.» «Оста́ньтесь! Ока́зывается, вы еди́нственный, кто
  принёс пода́рок.»
- Grammar: explained: попа́сть (end up, get in: попа́л не туда́);
  оказа́ться / ока́зывается (turn out); тако́й же, как; тот / не тот (the
  right one / the wrong one).
- Words: сва́дьба, неве́ста, жени́х, попа́сть, оказа́ться, еди́нственный,
  тако́й же. F: неве́ста = the bride, not "neve".
- Sounds: none.
- Culture: none.

### 70 · revision · 16 lines
- Recap scene: two strangers (f, m) in a hotel lobby compare their trips:
  flights delayed, cases packed, rooms booked; twist: both have booked the
  same room for the same nights, and the only other free room is the
  bridal suite.
- Sections: 1 putting and position verbs (table: класть / положи́ть,
  ста́вить / поста́вить, ве́шать / пове́сить; лежа́ть, стоя́ть, висе́ть);
  2 carrying verbs (table, with going verbs beside them); 3 the prefixes
  до-, с- / со-, за-, от-, об- (meanings with going and carrying verbs); 4
  кото́рый in every case (table); 5 dates: ordinals, the genitive for the
  day (пе́рвое ма́я, пе́рвого ма́я); 6 бы: polite wishes; 7 the short
  passive forms (откры́т, закры́т, заде́ржан), first look.

## Week 11

### 71 · B1 · 17 lines · ~155 words · Не спи́тся (Non riesco a dormire)
- Scene: a husband (m) and wife (f) at three in the morning. «Тебе́ не
  спи́тся?» «Не спи́тся. Мне хо́чется есть.» «В три часа́ но́чи?» «Мне
  всегда́ хо́чется есть, когда́ не спи́тся.» He starts to cook, she starts
  to read. Twist: at four the neighbour rings: «Вам то́же не спи́тся?
  Мо́жно к вам? У вас так вку́сно па́хнет.»
- Grammar: explained: impersonal -ся with the dative: мне не спи́тся, мне
  хо́чется (I feel like); стать + imperfective infinitive (began: он стал
  гото́вить).
- Words: хоте́ться, спа́ться, вку́сно, па́хнуть, звони́ть в дверь, но́чью.
  F: none.
- Sounds: none.
- Culture: none.

### 72 · B1 · 17 lines · ~155 words · Е́сли бы... (Se...)
- Scene: two friends (m, f) on a bench: «Е́сли бы я был бога́тым, я бы
  купи́л дом у мо́ря.» «А е́сли бы я была́ бога́той, я бы не рабо́тала.»
  They dream on. Twist: «А что бы ты сде́лал пре́жде всего́?» «Купи́л бы
  тебе́ моро́женое.» «А сейча́с ты мо́жешь?» «Сейча́с я не бога́тый.»
- Grammar: explained: е́сли бы + past, and бы + past in the main clause:
  one form for the Italian congiuntivo imperfetto and condizionale (se
  fossi ricco, comprerei): a great simplification; the real condition
  (е́сли бу́дет дождь, мы оста́немся) with a future.
- Words: бога́тый, бе́дный, мечта́ть, пре́жде всего́, моро́женое,
  скаме́йка. F: none.
- Sounds: none.
- Culture: ice cream, eaten all year round, also in winter on the street.

### 73 · B1 · 17 lines · ~155 words · Одна́жды (Una volta)
- Text, one voice (m): a man tells how once, twice, three times he lost
  his keys in the same week, and where he found them each time. «Одна́жды
  я потеря́л ключи́...» Twist: the third time they were in the door: he
  had left them there in the morning, and nobody had come in: «Хоро́ший у
  нас дом. Ста́рый, но че́стный.»
- Grammar: explained: одна́жды, два́жды, три́жды; the narrative past with
  both aspects (the background imperfective, the events perfective: what
  Italian splits into imperfetto and passato prossimo or remoto); short
  adjectives for a state (он бо́лен, за́нят, свобо́ден) against long ones
  for a quality (больно́й челове́к).
- Words: одна́жды, потеря́ть, найти́, ключ, дверь, че́стный. F: none.
- Sounds: че́стный said *cie*snyi (т silent).
- Culture: none.

### 74 · B1 · 17 lines · ~155 words · Говоря́ че́стно (A dire il vero)
- Scene: two colleagues (f, m) after a presentation. «Ну, как?» «Говоря́
  че́стно, ску́чно.» «Ску́чно?» «Слу́шая тебя́, я ду́мала о у́жине.» «А
  остальны́е?» «Остальны́е спа́ли.» Twist: «Зна́чит, я хоро́ший ора́тор:
  все отдохну́ли.» Also colloquial short answers: «Ты куда́?» «Я домо́й.»
- Grammar: explained: the present gerund: -я / -а (говоря́, слу́шая,
  чита́я: while doing); говоря́ че́стно (to be honest) and other set
  phrases; ху́же / ху́дший; colloquial dropping of the verb (Ты куда́? Я
  домо́й.).
- Words: ску́чно, остальны́е, ора́тор, презента́ция, у́жин, че́стно. F:
  none.
- Sounds: ску́чно said *sku*šna.
- Culture: none.

### 75 · B1 · 14 lines · ~155 words · Моско́вское метро́ (La metropolitana di Mosca)
- Text, no speakers: the Moscow metro: opened in 1935, stations built like
  halls with marble and mosaics, the long escalators, the ring line, the
  recorded announcements (male voice towards the centre, female away from
  it, on the ring line by direction), the trains every minute or two at
  peak hours. Plain ending.
- Grammar: explained: years: в ты́сяча девятьсо́т три́дцать пя́том году́
  (the ordinal for the last number, prepositional); hundreds (две́сти,
  три́ста, четы́реста, пятьсо́т ... девятьсо́т).
- Words: ста́нция, эскала́тор, ли́ния, кольцо́, мра́мор, моза́ика,
  объявле́ние, постро́ить. F: ли́ния = the metro line.
- Culture: the text itself.
- Aside: three quarters of the course behind you.

### 76 · B2 · 16 lines · ~155 words · Я обожа́ю жи́вопись (Adoro la pittura)
- Scene: in the Tretyakov Gallery a guide (f) and a visitor (m). «Э́та
  карти́на напи́сана в девятна́дцатом ве́ке.» He asks about each painter;
  she answers precisely, he admires each canvas. Twist: «А э́та, в
  золото́й ра́ме? Кто здесь?» «Э́то зе́ркало. Здесь вы.»
- Grammar: recycle: dates, centuries (в девятна́дцатом ве́ке); explained:
  the short passive -н / -т (напи́сана, со́здана, откры́та) to describe
  works.
- Words: жи́вопись, худо́жник, карти́на, портре́т, пейза́ж, зе́ркало,
  ра́ма, век, колле́кция. F: none.
- Sounds: none.
- Culture: the Tretyakov Gallery: the merchant Pavel Tretyakov's
  collection, given to the city of Moscow in 1892.

### 77 · revision · 16 lines
- Recap scene: a couple (f, m) dream aloud about a perfect evening in
  Moscow: the theatre, the metro, dinner; twist: everything they describe
  is what happened last night: they had a perfect evening without
  noticing.
- Sections: 1 word families: one root, many words (ход: ходи́ть, вы́ход,
  вход, перехо́д; пис: писа́ть, письмо́, писа́тель; чит: чита́ть,
  чита́тель); 2 numbers 100–1000 and years (table); 3 dates (table); 4
  е́сли and е́сли бы (table); 5 the present gerund (how to form it); 6
  impersonal sentences: хо́чется, спи́тся, повезло́, ну́жно, нельзя́; 7
  the narrative past: aspect in a story.

## Week 12

### 78 · B2 · 17 lines · ~155 words · Тест (Il test)
- Scene: a woman (f) reads her husband (m) a personality test from a
  magazine. «Вы гото́вы к переме́нам?» «Нет.» «Вы скло́нны к ри́ску?»
  «Нет.» «Вы ча́сто заду́мываетесь о смы́сле жи́зни?» «Ка́ждый
  понеде́льник у́тром.» She counts the points. Twist: «Результа́т: вы
  челове́к споко́йный, надёжный и о́чень ску́чный.» «Дай журна́л. Я
  тепе́рь отве́чу за тебя́.»
- Grammar: explained: short adjectives with к + dative (гото́в к, скло́нен
  к, привы́к к); заду́мываться о; the long form for a quality, the short
  form for a state or a judgement (он споко́йный / он споко́ен).
- Words: тест, переме́на, риск, смысл, жизнь, споко́йный, надёжный,
  ску́чный, журна́л, результа́т. F: журна́л = magazine (rivista); a
  newspaper is газе́та.
- Sounds: none.
- Culture: none.

### 79 · B2 · 16 lines · ~155 words · Анекдо́ты (Barzellette)
- Three short jokes told by two friends (m, f) in turn, each with its own
  last line: a man who sees doctors everywhere; a teacher and a pupil who
  loves animals («Я люблю́ всех звере́й. Осо́бенно котле́ты.»); a
  fisherman who caught nobody's fish. Original jokes, gentle, no politics,
  no ethnic jokes.
- Grammar: explained: the accusative plural of living beings is the
  genitive plural (я ви́жу студе́нтов, люблю́ дете́й, всех звере́й; things
  stay as the nominative: ви́жу дома́).
- Words: анекдо́т, зверь, живо́тное, учени́к, сосе́д, лови́ть, пойма́ть.
  F: анекдо́т = barzelletta (a short joke), not an anecdote about real
  people.
- Sounds: none.
- Culture: the анекдо́т as a Russian genre: told at the table, often
  starting «Встреча́ются два ...».

### 80 · B2 · 14 lines · ~155 words · Сле́дующая ста́нция (Prossima fermata)
- Text, recorded announcements and a passenger's thoughts (one voice f):
  «Уважа́емые пассажи́ры! ...» the doors, the next station, the passengers
  who are leaving and those entering, a lost-property notice for a man
  carrying a black bag. Twist: she realises the black bag described is the
  one on her lap: her husband's.
- Grammar: explained: the present active participle -щий (выходя́щие
  пассажи́ры, входя́щий, живу́щий): who is doing; formed from the "they"
  form (выхо́дят → выходя́щий); a written and official register, used in
  speech in set phrases.
- Words: пассажи́р, уважа́емый, сле́дующий, вход, вы́ход, осторо́жно,
  забы́тый, су́мка. F: none.
- Sounds: none.
- Culture: the metro's recorded phrase «Осторо́жно, две́ри закрыва́ются».

### 81 · B2 · 15 lines · ~155 words · Блины́ (I blini)
- Text, a recipe told by a grandmother to her granddaughter on a video
  call (f, f): mix, pour, turn... «Разби́в я́йца, доба́вь молоко́...»
  Twist: «А ско́лько блино́в получа́ется?» «Два́дцать. Пе́рвый всегда́
  ко́мом, остальны́е съест де́душка, пока́ ты печёшь.»
- Grammar: explained: the past gerund -в (разби́в, доба́вив, сде́лав):
  having done; set against the present gerund (lesson 74: while doing);
  the proverb «Пе́рвый блин ко́мом».
- Words: блин, мука́, яйцо́, доба́вить, смеша́ть, сковорода́, печь,
  получа́ться, сме́тана, варе́нье. F: none.
- Sounds: none.
- Culture: Maslenitsa (Ма́сленица), the week of blini before Lent.

### 82 · B2 · 16 lines · ~155 words · Бюро́ нахо́док (L'ufficio oggetti smarriti)
- Scene: a lost-property office. A clerk (m) and a woman (f): «Вы
  потеря́ли зонт?» «Да. Чёрный, большо́й.» «У нас сто чёрных зонто́в,
  забы́тых в метро́.» He describes the umbrellas brought in by people who
  found them. Twist: she chooses the best umbrella: «Вот э́тот! То есть
  ... мой был ху́же, но э́тот бо́льше похо́ж на мой.»
- Grammar: explained: the past active participle -вший / -ший (челове́к,
  наше́дший зонт; пассажи́р, забы́вший су́мку): who did; and the passive
  past -нный / -тый already met (забы́тый).
- Words: бюро́ нахо́док, потеря́ть, найти́ (нашёл), похо́ж, то есть,
  принести́. F: none.
- Sounds: none.
- Culture: none.

### 83 · B2 · 16 lines · ~155 words · Подаро́к к юбиле́ю (Il regalo per il compleanno tondo)
- Scene: two colleagues (f, m) choose a gift for their boss's sixtieth
  birthday. «Чита́я его́ стра́ницу, я по́нял, что он лю́бит ры́бу.»
  «Слу́шая его́ ка́ждый день, я поняла́, что он лю́бит говори́ть.» They go
  through ideas. Twist: «Подари́м ему́ микрофо́н.» «И у́дочку. Пусть
  выбира́ет: говори́ть и́ли лови́ть ры́бу.»
- Grammar: explained: the present gerund as a whole sentence part (чита́я,
  слу́шая, идя́ по у́лице); one subject for gerund and verb (a trap);
  юбиле́й (a round anniversary or birthday).
- Words: юбиле́й, страни́ца, поня́ть, микрофо́н, у́дочка, выбира́ть. F:
  юбиле́й = any round birthday or anniversary (50, 60), not only the
  church jubilee.
- Sounds: none.
- Culture: the юбиле́й: round birthdays at work, with speeches and a
  collective present.

### 84 · revision · 16 lines
- Recap scene: two strangers in a train compartment tell each other where
  they are going and why, read the announcements, share food; twist: they
  discover they are going to the same юбиле́й, of the same person,
  bringing the same present.
- Sections: 1 the four participles (active present -щий, active past
  -вший, passive present -емый / -имый, passive past -нный / -тый):
  formation, meaning, register (table); 2 the two gerunds (-я, -в) and the
  one-subject rule; 3 the plural declension of nouns complete (table, with
  the animate accusative); 4 short and long adjectives (meaning, table); 5
  adjectives with к + dative; 6 the анекдо́т and other set openings.

## Week 13

### 85 · B2 · 14 lines · ~155 words · Се́верная столи́ца (La capitale del Nord)
- Text, no speakers: St Petersburg: founded by Peter the Great in 1703 on
  the Neva, capital of Russia for about two hundred years, its canals and
  bridges raised at night, from spring to autumn, to let the ships
  through, the white nights in June, the Hermitage in the Winter Palace.
  Plain ending.
- Grammar: explained: the passive past participle -нный / -тый in full
  (осно́ванный, постро́енный, разведённый: long form in a sentence part,
  short form as predicate: го́род был осно́ван); the present passive -емый
  / -имый (люби́мый, уважа́емый) as words.
- Words: основа́ть, постро́ить, кана́л, мост, разводи́ть, бе́лые но́чи,
  дворе́ц, столи́ца. F: none.
- Culture: the text itself.

### 86 · B2 · 16 lines · ~155 words · Он сказа́л, что... (Ha detto che...)
- Scene: a wife (f) reports to her husband (m) what his mother said on the
  phone: «Она́ сказа́ла, что прие́дет в суббо́ту. Она́ спроси́ла, есть ли
  у нас свобо́дная ко́мната. Она́ сказа́ла, что́бы ты встре́тил её на
  вокза́ле.» He asks for details. Twist: «И ещё она́ сказа́ла, что
  оста́нется на ме́сяц.» «Она́ так сказа́ла?» «Нет. Э́то я так поняла́.»
- Grammar: explained: reported speech: Russian keeps the tense of the
  original words (она́ сказа́ла, что прие́дет: "che verrà", where Italian
  says "che sarebbe venuta"): no sequence of tenses; questions with ли;
  orders with что́бы + past.
- Words: спроси́ть, отве́тить, сказа́ть, переда́ть, ме́сяц, свекро́вь,
  встре́тить. F: свекро́вь (the husband's mother) and тёща (the wife's
  mother): two words for "suocera".
- Sounds: none.
- Culture: none.

### 87 · B2 · 16 lines · ~155 words · Я хочу́, что́бы... (Voglio che...)
- Scene: a teenage daughter (f) and her father (m) negotiate. «Я хочу́,
  что́бы ты купи́л мне но́вый телефо́н.» «А я хочу́, что́бы ты убрала́
  ко́мнату.» «Я хочу́, что́бы ты не входи́л в мою́ ко́мнату.» «А я хочу́,
  что́бы в твое́й ко́мнате мо́жно бы́ло войти́.» Twist: they agree: she
  tidies, he buys; «Тогда́ я хочу́, что́бы телефо́н был тако́й же, как у
  тебя́.» «А я хочу́, что́бы мой был тако́й же, как бу́дет у тебя́.»
- Grammar: explained: хоте́ть, что́бы + past (the Italian congiuntivo
  after volere, when the subjects differ); one subject: хоте́ть +
  infinitive; что́бы after проси́ть, сказа́ть, ва́жно.
- Words: убра́ть, входи́ть, договори́ться, ва́жно, проси́ть. F: none.
- Sounds: none.
- Culture: none.

### 88 · B2 · 14 lines · ~155 words · Наш двор (Il nostro cortile)
- Text, one voice (m), a resident describes the courtyard of his block: a
  playground is being built, the trees are being cut back, a new car park
  is being planned; everything is discussed in the building's chat. Plain
  but warm ending: the bench where the grandmothers sit is not being
  touched: nobody would dare.
- Grammar: explained: the passive with -ся for things that are being done
  (стро́ится, обсужда́ется, реша́ется) against the "they" form (стро́ят)
  and the participle (постро́ен).
- Words: двор, де́тская площа́дка, стро́ить, обсужда́ть, реша́ть, жи́тели,
  скаме́йка, чат. F: двор = courtyard (and the yard of a block), not a
  "door".
- Culture: the courtyard (двор) of Russian blocks of flats as a little
  community.

### 89 · B2 · 16 lines · ~155 words · Из-за дождя́ (Per colpa della pioggia)
- Scene: a couple (m, f) after a failed day out. «Из-за дождя́ мы не
  пое́хали на да́чу.» «Благодаря́ дождю́ мы весь день смотре́ли фи́льмы.»
  «Хотя́ я хоте́л рабо́тать в саду́...» «Несмотря́ на дождь, ты всё-таки
  вы́шел.» Twist: «Да. Благодаря́ мне у тебя́ есть хлеб.» «А из-за тебя́
  мо́крый пол.»
- Grammar: explained: cause: из-за + genitive (because of, bad),
  благодаря́ + dative (thanks to, good), потому́ что, поэ́тому;
  concession: хотя́ (although), несмотря́ на + accusative (despite),
  всё-таки.
- Words: из-за, благодаря́, хотя́, несмотря́ на, всё-таки, мо́крый, пол.
  F: пол = floor (and sex, gender); a chicken is ку́рица.
- Sounds: none.
- Culture: none.

### 90 · B2 · 16 lines · ~155 words · У ба́бушки (Dalla nonna)
- Scene: a grandmother (f) welcomes her grandson (m): «Са́шенька,
  проходи́! Сади́сь на сту́льчик, вот тебе́ ча́шечка ча́ю, бли́нчики,
  варе́ньице...» He is thirty and two metres tall. Twist: «Ба́бушка, мне
  три́дцать лет.» «Для меня́ ты всегда́ Са́шенька. Ку́шай, ку́шай.»
- Grammar: explained: diminutives: -ик / -чик (сту́льчик, до́мик), -очка /
  -ечка (ча́шечка), -енька for names (Са́шенька); tenderness more than
  size; ча́ю (the partitive -у, a little tea); ку́шать (eat, said politely
  or to children).
- Words: стул, сту́льчик, ча́шечка, бли́нчик, варе́нье, ку́шать,
  ма́ленький. F: none.
- Sounds: none.
- Culture: the grandmother who feeds: «Ешь, ешь!».

### 91 · revision · 16 lines
- Recap scene: a mother (f) reports to her son (m) what the doctor, the
  neighbour and the grandmother said; who wants what of whom; twist:
  everyone wanted him to phone his grandmother, and he did, an hour ago:
  she phoned everybody to make sure he would.
- Sections: 1 reported speech: statements, questions, orders (table: what
  Russian keeps and Italian changes); 2 что́бы: + infinitive, + past
  (table); 3 the -ся passive, the "they" form, the participle: three ways
  to say "si costruisce / è stato costruito"; 4 cause and concession
  (table of words and their cases); 5 diminutives (suffixes, examples
  met); 6 participles and gerunds: a short repetition.

## Week 14

### 92 · B2 · 14 lines · ~155 words · Ру́сский язы́к (La lingua russa)
- Text, no speakers: the Russian language: an East Slavic language,
  written in Cyrillic, which takes its name from Saint Cyril; the alphabet
  reformed under Peter the Great and again in 1918; one of the six
  official languages of the United Nations; the literary language shaped
  in the nineteenth century, with Pushkin; words that came from Italian
  (опе́ра, сона́та, макаро́ны) and words Russian gave the world (спу́тник,
  самова́р). Plain ending.
- Grammar: recycle: participles, passive.
- Words: язы́к, а́збука, бу́ква, рефо́рма, официа́льный, литерату́рный,
  заи́мствование. F: none.
- Culture: the text itself.

### 93 · B2 · 16 lines · ~155 words · Ведь я же говори́л! (Te l'avevo detto!)
- Scene: a husband (m) and wife (f) lost in the car with the navigator.
  «Ведь я же говори́л: напра́во!» «Ну́-ка, дай телефо́н.» «Вот ви́дишь,
  тут ведь мост.» «Да ла́дно!» They argue with particles. Twist: the
  navigator's voice says they have arrived: they are in front of their own
  house: they had set the route "home".
- Grammar: explained: the particles of spoken Russian: же (insisting),
  ведь (after all, you know), -ка (softening an order: да́й-ка), вот, ну,
  да ла́дно; their tone, hard to translate, with Italian equivalents
  (mica, pure, ecco, dai).
- Words: навига́тор, маршру́т, ведь, же, -ка, ла́дно, прие́хать. F: none.
- Sounds: intonation: the voice on the particle.
- Culture: none.

### 94 · B2 · 14 lines · ~155 words · Транссиби́рская магистра́ль (La Transiberiana)
- Text, no speakers: the Trans-Siberian railway from Moscow to
  Vladivostok: about nine thousand three hundred kilometres, about a week
  on the train, seven hours of time difference, boiling water for tea at
  the end of every carriage, the stations where people sell food on the
  platform. Plain ending.
- Grammar: explained: numerals in every case: о двух, с тремя́, к пяти́,
  о́коло девяти́ ты́сяч, на семи́ (table in lesson 98).
- Words: магистра́ль, часово́й по́яс, ваго́н, купе́, проводни́к,
  платфо́рма, киломе́тр. F: купе́ = sleeping compartment, not a coupé;
  проводни́к = the carriage attendant.
- Culture: the text itself.

### 95 · B2 · 16 lines · ~155 words · Ло́жные друзья́ (Falsi amici)
- Scene: an Italian (m) in Moscow and a Russian friend (f). He tells his
  week: he went to a магази́н to buy a журна́л (wanting a newspaper), told
  a colleague she was симпати́чная (meaning nice in character), looked for
  the кабине́т of the doctor thinking it was the toilet, and called a joke
  an "aneddoto" of his life. She corrects him gently, word by word. Twist:
  «Но одно́ сло́во ты понима́ешь пра́вильно: твой ру́сский о́чень
  симпати́чный.» «В како́м смы́сле?» «В обо́их.»
- Grammar: no new grammar; false friends together (фами́лия, магази́н,
  журна́л, кабине́т, анекдо́т, симпати́чный, кварти́ра, ба́нка, ма́рка,
  арти́ст, реце́пт, пол).
- Words: симпати́чный, ба́нка, ма́рка, кабине́т. F: the whole lesson.
- Culture: none.

### 96 · B2 · 14 lines · ~155 words · Байка́л (Il Bajkal)
- Text, no speakers: Lake Baikal in Siberia: the deepest lake in the
  world, more than one and a half kilometres, about a fifth of the world's
  fresh surface water, frozen in winter so that people drive and walk on
  the ice, the endemic seal (не́рпа). Plain ending.
- Grammar: explained: word formation with prefixes on non-motion verbs:
  раз- (apart), до- (to the end), пере- (again, over), недо- (not enough),
  за- (start) with examples (разда́ть, дописа́ть, перечита́ть,
  недосмотре́ть, заговори́ть).
- Words: о́зеро, глубо́кий, лёд, пре́сная вода́, тюле́нь, не́рпа, Сиби́рь.
  F: none.
- Culture: the text itself.

### 97 · B2 · 16 lines · ~155 words · Дава́йте на ты (Diamoci del tu)
- Scene: two colleagues (f, m) of different age after a year of work
  together: «Мари́я Серге́евна, мо́жет, дава́йте перейдём на ты?» «С
  удово́льствием. Тогда́ про́сто Ма́ша.» They try ты and keep slipping
  back to вы. Twist: «Ты не могли́ бы ...» «Вот ви́дите... то есть
  ви́дишь.» «Дава́йте лу́чше обра́тно на вы: так быстре́е.»
- Grammar: explained: ты and вы as relationship: переходи́ть на ты, the
  first name and patronymic, the short name; how it differs from tu and
  lei in Italy (no "signora" with the surname in Russian everyday
  address).
- Words: переходи́ть на ты, удово́льствие, обра́тно, вот ви́дишь. F: none.
- Culture: forms of address in Russia today.
- Aside: three lessons to go.

### 98 · revision · 16 lines
- Recap scene: an Italian (f) asks a Russian stranger (m) the way in very
  careful, very formal Russian (вы не могли́ бы, бу́дьте добры́,
  разреши́те); twist: he answers in Italian.
- Sections: 1 the tenses and aspect together, each beside its Italian
  (present; past imperfective and perfective; the two futures; the
  conditional; что́бы + past); 2 participles and gerunds (table); 3
  numerals in every case (table); 4 prefixes: their meanings with going
  verbs and others (table); 5 the particles (list); 6 false friends
  (list); 7 ты and вы.

## Week 15

### 99 · B2 · 15 lines · ~155 words · Не забыва́йте ру́сский (Non dimenticare il russo)
- Text, the author to the learner: how to keep Russian alive: the news and
  the radio, podcasts, films and series with Russian subtitles, children's
  books and short stories first, then the classics; reading aloud;
  speaking Russian with Russian speakers wherever you meet them; and
  stress: keep reading with the marks in mind until you no longer need
  them.

### 100 · B2 · 15 lines · ~155 words · До свида́ния! (Arrivederci!)
- Text: advice for the second wave, which goes on after lesson 100: from
  tomorrow, one earlier lesson a day (52, 53 ... 100), 49 days more; the
  next course (Perfectionnement) can start at once, and each of its first
  lessons brings one of these back with it, so the two never pile up;
  practise every day; goodbye: до свида́ния, и уда́чи!
