export const meta = {
  name: 'lingua-onde-review',
  description: 'Review every generated Lingua Onde lesson for language errors and fix them in place',
  phases: [{ title: 'Review', detail: 'batches of 20 lessons per reviewer', model: 'sonnet' }],
}

// args: list of language codes to review, in order.
const NAMES = { es: 'Spanish', fr: 'French', de: 'German', nl: 'Dutch', pt: 'Portuguese (Brazil)', zh: 'Mandarin Chinese', la: 'Latin', vi: 'Vietnamese' }
const FOCUS = {
  es: 'Spain Spanish: accents, ¿ ¡, agreement, ser/estar, por/para, subjunctive, vosotros where informal plural, natural Peninsular usage.',
  fr: 'France French: accents, agreement (including past participles), subjunctive, prepositions, a space before ? ! : ; and inside « », natural register.',
  de: 'German: cases and articles, gender, adjective endings, verb position (V2, verb-final), separable verbs, capitalisation, ß/ss, „…“ quotes.',
  nl: 'Netherlands Dutch: de/het, adjective -e, word order (V2, verb-final, verb clusters), separable verbs, er, spelling (ij, tussen-n, dt), natural usage.',
  pt: 'Brazilian Portuguese: spelling and accents, crase, você/a gente, pronoun placement as Brazilians speak and write, natural Brazilian vocabulary.',
  zh: 'Mandarin: simplified characters, measure words, 了/过/着, word order, full-width punctuation; the pinyin must match every character with correct tones, written as the course does (tone changes of 一 and 不, neutral tones), and include the blank words in ex2.',
  la: 'Classical Latin: cases, agreement, verb forms, sequence of tenses, idiom; every pron line must mark long vowels with macrons correctly (check each vowel quantity) and be the sentence itself letter for letter; the sentence has no macrons.',
  vi: 'Northern Vietnamese: every tone mark and vowel diacritic, classifiers, kinship pronouns fitting the speakers, word order, natural Hanoi usage.',
}
const LEVELS = [['A1', 1, 25], ['A2', 26, 50], ['B1', 51, 75], ['B2', 76, 150], ['C1', 151, 200], ['C2', 201, 300]]
const EXISTING = [1, 2, 3, 4, 5, 6, 7, 8, 26, 51, 76, 151, 201]

function batches(lang) {
  const out = []
  for (const [lvl, a, b] of LEVELS) {
    const todo = []
    for (let n = a; n <= b; n++) if (lang === 'nl' || !EXISTING.includes(n)) todo.push(n)
    const k = Math.ceil(todo.length / 20)
    const size = Math.ceil(todo.length / k)
    for (let i = 0; i < todo.length; i += size) out.push({ lang, lvl, nums: todo.slice(i, i + size) })
  }
  return out
}

const RESULT = {
  type: 'object',
  properties: {
    reviewed: { type: 'array', items: { type: 'integer' } },
    fixed: { type: 'array', items: { type: 'object', properties: { number: { type: 'integer' }, what: { type: 'string' } }, required: ['number', 'what'] } },
    missing: { type: 'array', items: { type: 'integer' } },
  },
  required: ['reviewed', 'fixed', 'missing'],
}

function prompt(b) {
  const { lang, lvl, nums } = b
  return `In /home/plugga404/Documents/VS_files/personal/projects/lingua-onde, review ${NAMES[lang]} (\`${lang}\`) lessons ${nums.join(', ')} (level ${lvl}) in work/${lang}/lessons/NNN.txt. Read work/BRIEF.md first, and the plan lines for these lessons in work/${lang}/syllabus.md.

Read every sentence of every lesson as a strict native-speaker editor and fix real errors in place with the Edit tool:
1. The ${NAMES[lang]} text. ${FOCUS[lang]} Fix anything a careful native writer would not write.
2. The it/en/es translations: wrong meaning, missing nuance, unnatural phrasing, wrong literal glosses in parentheses.
3. The notes in each language: false statements, notes about words not in the lesson, errors in the note language itself.
4. ex1 and ex2: correct sentences; each [blank] must be the only right answer given the translation.
5. Below B2, grammar far beyond the plan's level.

Fix errors only: keep everything that is right, keep the format, change no lesson number or level. After editing a file run work/tools/lo-check on it until it prints ok. Skip numbers whose file does not exist and list them in "missing".

Return the numbers you reviewed, each fix as {number, what} (one short line per real fix), and the missing numbers.`
}

const langs = args
const work = langs.flatMap(batches)
const results = (await parallel(work.map(b => () =>
  agent(prompt(b), { phase: 'Review', label: `review ${b.lang} ${b.nums[0]}–${b.nums[b.nums.length - 1]}`, model: 'sonnet', effort: 'medium', schema: RESULT })
    .then(r => r && { lang: b.lang, ...r }),
))).filter(Boolean)
const out = {}
for (const r of results) {
  const o = (out[r.lang] = out[r.lang] || { reviewed: 0, fixes: 0, missing: [], examples: [] })
  o.reviewed += r.reviewed.length
  o.fixes += r.fixed.length
  o.missing.push(...r.missing)
  o.examples.push(...r.fixed.slice(0, 2).map(f => `${f.number}: ${f.what}`))
}
for (const o of Object.values(out)) o.examples = o.examples.slice(0, 12)
return out
