You prepare the German target course for Italian speakers (standard German of Germany; the only base is Italian) in the
repository in the current directory. This is part A: pronunciation key, figure tool, checks, course files. Part B (plan,
briefs, model lessons, runner config) is done later by another run: do not write lessons or plans.

Read first, only what you need: work/HANDOFF.md section 3d (how Russian was done), content/FORMAT.md, content/ru/pronunciation.md
and content/nl/pronunciation.md (the Italian sections: the model for tone, tables and signs), work/tools/figure_nl.py and
figure_ru.py (interface FILES --write, --say, --test), work/de/pron-key.md (an early German key: a draft, correct it), the
"Pronunciation" lines of work/analysis/german-ease-01-50.md, src/model.rs (entry "de"), src/audio.rs, src/speech.rs.
`git show 363de48` is the same step for Russian. Use `graphify query "<question>"` before grepping the source.

Never open the PDFs or any book, never download a book, never copy a book's text. Never run cargo fmt. No commit, no push, no
git add: the coordinator does that. Do not touch the other languages' content. Do not start other agents.

Produce:
1. content/de/pronunciation.md: the key, with an Italian section "Per chi parla italiano". Same signs as the Italian keys already
   in the app for the same sounds (bold stress marked with *…*, χ for the ach sound as in Russian, one sign for each of the ich
   sound, ö, ü, long and short vowels where the difference changes the word). What the key must teach an Italian: long and short
   vowels, final b d g s hardening, ich and ach, h at the start, r and -er, the glottal stop, sp/st/sch, z, ß and ss, umlauts,
   compound stress, stress of separable and inseparable prefixes, -tion and foreign words.
2. work/tools/figure_de.py: writes pron.it lines from the German line, same interface as the other figure tools, with an exceptions
   table for loans and irregular stress, and --test with real assertions. Words whose stress or vowel length cannot be known from
   the spelling must be reported, not guessed in silence.
3. work/tools/check_de.py: a deterministic check of the German lines and of the German quoted in «» in the notes, against a
   dictionary, so that no error depends on a model's memory: noun gender and plural stated by a note or a table ("die Tür, -en"),
   article + noun agreement where the form allows only one reading, noun capitals, spelling (reformed, ß/ss of Germany), auxiliary
   haben/sein stated for a verb. Source: the German entries of https://kaikki.org/dictionary/German/ (Wiktionary, CC BY-SA); data
   in ~/.local/share/marea-german, never in the repository, with --build, --test, --unknown and --say as in stress_ru.py. curl with
   a generic User-Agent, nothing personal in a request. Prefer no finding to a false one: print only what is certain, and list the
   unsure words with --unknown.
4. content/de/*.txt: they hold old drafts for three bases, never offered to learners (a language is shown only when its Foundation has
   100 lessons). Move those drafts to work/de/old-drafts/ and leave the eight stage files with only their header, bases: it, as in the
   first Russian setup, so that the app hides German until it is ready. Course ids stay core-de, core-de-perfectionnement,
   core-de-mastery. Register pronunciation.md if the app needs it, and add "de" to the language lists of the work/tools scripts that
   have one (extra_checks, audit, progression, lengthen_check, ex_unmet, voices).
5. Voices and speech: check that the German voices in src/model.rs exist and that number words and the answer check accept German
   (ß typed as ss, ä typed as ae: see how the other languages treat typed variants). Change only what is missing.

Check: figure_de.py --test, check_de.py --test, cargo build --release --locked, cargo test --release --locked. If a test names German
drafts, adapt the test to the new state without weakening it.

Finish with a short report: files written, decisions on the signs (with the reason), what the checks can and cannot see, anything you
are not sure of. Say plainly what you did not verify.
