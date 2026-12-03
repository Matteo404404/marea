# Spanish figured pronunciation key (pron.it, pron.en)

Variety: standard Peninsular (Castilian) Spanish, as spoken in Madrid: z and
ce/ci are said with the tongue between the teeth (distinción), ll and y are the
same sound (yeísmo), j and ge/gi are a rough throat sound. The Spanish course
takes only `pron.it` and `pron.en`.

## Rules for both readers

- Spell the whole sentence word by word, all lowercase, names included. Keep
  `. , ; : ? !`; Italian drops `¿ ¡`, English keeps them as the book does;
  drop quotation marks. Write nothing else on the line. In dialogue lines
  write numbers in words (figure_es.py stops on a digit).
- Spell numbers, abbreviations and letters as they are said: `2.º B` is
  segundo be, `Sr.` is señor.
- Foreign names are spelled as the Spanish speaker in the dialogue says them,
  with Spanish sounds.
- Stress position: a written accent marks it (aquí, días). Without one, a word
  ending in a vowel, n or s is stressed on the second-last syllable (perdona,
  hablan), any other word on the last (hablar, Madrid). Words in -mente keep two
  stresses (rápidamente): mark both.
- Mark stress on every word of two or more syllables, small words included
  (pero, para, hasta, desde, como). Never mark a one-syllable word (de, el, sí,
  tú, yo, muy, bien).
- Syllable count follows Spanish: i or u next to another vowel, unstressed,
  forms one syllable with it (bien, bueno, Bolonia = bo-lo-nia); a written
  accent on i or u splits them (dí-as, Lu-cí-a).

## Italian readers (pron.it)

### Suoni

| Spanish | pron.it | Example |
|---|---|---|
| a, i, u | a, i, u | casa → càsa |
| e, o | e, o (stressed é, ó, never è, ò) | todo → tódo |
| y alone, y at word end | i | hoy → oi |
| ai/ay, ei/ey, oi/oy, au, eu | ai, ei, oi, au, eu | seis → seis |
| ia, ie, io, iu, ua, ue, uo, ui/uy | same letters | bueno → buéno |
| b, v | b | vives → bìbes |
| c before a o u, k, qu before e i | ca, co, cu, che, chi | aquí → achì |
| c before e i, z | th | cena → théna |
| cc before e i | cth | acción → acthión |
| ch | ce, ci before e i; cia, cio, ciu before a o u | mucho → mùcio |
| d | d | nada → nàda |
| f, l, m, p, t | same | papel → papél |
| g before a o u, gu before e i | ga, go, gu, ghe, ghi | guerra → ghérra |
| gü before e i | gu | pingüino → pinguìno |
| g before e i, j, x in México | kh | gente → khénte |
| g before n, or before li | gh | ignorar → ighnoràr |
| h | not written (hie, hue: see ll and ue) | hola → óla |
| ll, y before a vowel, hie | j | llamo → jàmo |
| n | n | noche → nóce |
| n before b, v, p (also across words) | m | un poco → um póco |
| ñ | gn | España → espàgna |
| r between vowels, after consonants, before consonants, at word end | r | pero → péro |
| r at word start or after l, n, s; rr | rr | perro → pérro |
| s | s (always as in sole, never as in rosa) | casa → càsa |
| x | x (at word start: s) | taxi → tàxi |
| w | u | web → ueb |

Spanish has no double consonants: write single letters (only rr is double) and
never lengthen a consonant. No r is ever silent.

### Accento

Grave accent on the stressed vowel of every word of two or more syllables: à,
ì, ù; for e and o always é, ó (Spanish e and o are never open). Unstressed
vowels and one-syllable words carry no accent: buénos dìas, perdóna, si, tu.

### Simboli speciali

- `th`: punta della lingua tra i denti e soffia, senza voce: come th nell'inglese think.
- `kh`: una h raschiata in fondo alla gola, come la ch del tedesco Bach o la "hasa" toscana.
- `j`: come la i di ieri, ma più forte, con la lingua che sfrega il palato: jo, jàmo.

### Parole legate

- Words stay separated by spaces, each spelled on its own; there are no
  joining marks and no apostrophes.
- Read each phrase in one breath, as Italian does: a final consonant runs on to
  the next vowel (el otro sounds e-lo-tro) and two vowels that meet glide into
  one syllable (de España). The spelling does not change.
- n before b, v, p becomes m, also between words: un vaso → um bàso, en
  Barcelona → em barthelóna.
- b, d, g between vowels are soft (the lips or tongue do not fully close); d at
  the end of a word (Madrid, usted) is barely heard. Still write b, d, g.
- y (and) is i: y tú → i tu.

## English readers (pron.en)

Rewritten in November 2026 to follow Assimil's Spanish with Ease, the owner's
reference for this pair; the earlier hyphen-and-CAPITALS spelling is dropped.
The full key the learner sees is the "English readers" section of
content/es/pronunciation.md; work/tools/figure_es.py applies it and its
self-test (`python3 -I work/tools/figure_es.py --test`) holds an example of
every rule. In short:

- Lowercase, whole words, no hyphens; the stressed syllable in bold (`*...*`)
  in every word of two or more syllables; adverbs in -mente keep two stresses,
  joined by a hyphen (*ra*pida-*mén*té). Keep `¿ ¡ . , ; : ? !`.
- Vowels: a, é (every e), i, o, ou (u). A glide before the main vowel is i or
  ou (bién, *boué*no); after it, i/y is ï and u is ou (aï, séïss, oï, *aou*to).
- Consonants: b for b and v; c (k sound) and k before é, i (ké, a*ki*); c
  before é, i and ç elsewhere for the th of think (*cé*na, ça*pa*to, louç); kc
  for cc (lék*cion*); tch for ch; H for j and g before e, i (*Hén*té); gu
  before é, i for the hard g (*gué*rra), gou for gü; h not written (hie → yé,
  hue → oué); y for ll and y before a vowel (Madrid yeísmo); gn for ñ; r and
  rr as written (an initial r is rolled: said in the key, not written); s at
  the start of a word, ss elsewhere (never the z of rose); x is k + s between
  vowels, s elsewhere; w is ou.
- No linking is written: n before b, v, p stays n (the key says it sounds m).

What changed from the earlier English key, and why: stress in bold instead of
CAPITALS and no syllable hyphens (the book, and every other Lingua Onde key);
é, ou, ss, H, c/ç, gn, tch, ï instead of eh, oo, s, kh, th, ny, ch, y (the
book's signs); r and n written as spelled instead of rr and m (the book).
Kept against the book: ll is y, as Madrid says it today (the book still
describes an "ly" sound); no apostrophe after n (the book's en' guards French
readers against a nasal vowel, which English readers do not make).

## Examples

```
- Buenos días. Perdona, ¿vives aquí?
  it: Buongiorno. Scusa (perdona), abiti qui?
  en: Good morning. Excuse me (forgive), do you live here?
  pron.it: buénos dìas. perdóna, bìbes achì?
  pron.en: *boué*noss *di*ass. pér*do*na, ¿*bi*béss a*ki*?
- Sí, vivo en el tercero. Me llamo Lucía. ¿Y tú?
  it: Sì, abito al terzo piano (vivo nel terzo). Mi chiamo Lucía. E tu?
  en: Yes, I live on the third floor (I live in the third). My name is Lucía (I call myself Lucía). And you?
  pron.it: si, bìbo en el terthéro. me jàmo luthìa. i tu?
  pron.en: si, *bi*bo én él tér*cé*ro. mé *ya*mo lou*ci*a. ¿i tou?
- Yo soy Marco. Soy italiano, de Bolonia.
  it: Io sono Marco. Sono italiano, di Bologna.
  en: I'm Marco. I'm Italian, from Bologna.
  pron.it: jo soi màrco. soi italiàno, de bolónia.
  pron.en: yo soï *mar*co. soï ita*lia*no, dé bo*lo*nia.
```
