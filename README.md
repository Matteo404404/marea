# Marea

Marea is a desktop app for learning languages by assimilation: a short dialogue a
day, heard and repeated aloud, understood through your own language, with figured pronunciation, notes, two
exercises, a revision lesson every seven, and from lesson 50 an active wave
that rebuilds earlier lessons from your language. The voice reads each
dialogue in one go, as a recording does; the notes sit beside the dialogue,
the line they explain lit when you point at them. A ten-minute level test
(reading, listening, writing, speaking) can start you at the lesson that
fits what you already know, and after the last listening of each lesson the
app can check your pronunciation, sentence by sentence, with speech
recognition that runs offline. How it works is in [METHOD.md](METHOD.md).

![Course files and offline Piper voices feed the daily lesson, whisper.cpp checks pronunciation offline, and progress brings each lesson back as the active wave](docs/diagram.png)
*How it works, as of 17 Dec 2026. Source: [docs/diagram.html](docs/diagram.html).*

The first time it opens, the app asks which language to speak (Italiano,
English or Español, each written in its own language, with the courses ready
for its speakers); Settings changes it later.

Each language has three courses in a row: Foundation (first words to B2, 100
lessons), Perfectionnement (B2 to C1, 70 lessons) and Mastery (C1 to C2, 100
lessons). Since v1.16.1 the Foundation and Perfectionnement texts follow the reference
books' length lesson by lesson: they grow from about 35 words in Foundation
lesson 1 to about 150 by lesson 60 and stay there, and in Perfectionnement
from about 200 to about 320 by lesson 40, with a
literal word-for-word rendering in brackets where the language says it
differently, and exercises built from new sentences rather than the
dialogue's own. The built-in courses are original lessons written for this app
(English, Spanish, French, German, Dutch, Portuguese from Portugal, Mandarin
with pinyin, Latin with vowel lengths, Vietnamese, Russian with its stress
marks, and modern standard Arabic with its vowels and a transliteration).
Arabic is laid out right to left, long
paragraphs broken in reading order and set flush right; every text field with
Arabic, the lesson editor's included, shows it the same way, with the arrows,
clicks and selection working on what is drawn; the vowels can be hidden, and the
voice says a text with vowels as it is written.
The courses are being written one pair of languages at a time: English for Italian speakers first
(Foundation is complete: 100 lessons with translations and notes in Italian,
an introduction, and an appendix with the grammar, a grammar index, the words
both ways and the expressions; Perfectionnement is complete too: 70 lessons,
an introduction, and an appendix with the grammar, a grammar index and the
expressions; Mastery is complete too: 100 lessons with open tasks, an
introduction, and an appendix with style and grammar, an index and the
expressions),
then Vietnamese for Spanish speakers (Foundation is complete: 100 lessons of
northern Vietnamese with translations and notes in Spanish, figured
pronunciation respelled for Spanish readers with a tone arrow after each
syllable, high tones drawn on the upper row and low ones below, in lessons
1–14; an introduction and an
appendix; the interface is in Spanish too; Perfectionnement is complete too:
70 lessons, an introduction, and an appendix with the grammar, a grammar index
and the expressions; Mastery is complete too: 100 lessons with open tasks, an
introduction, and an appendix with style and grammar, an index and the
expressions; since v1.18.2 Vietnamese speaks to English speakers too:
Foundation is complete for them, with translations and notes rethought for
English readers, figured pronunciation respelled for English readers with the
same tone arrows, and its own book in English; since v1.18.3 Perfectionnement is
too: 70 lessons with English translations and notes, and its own book in English;
since v1.19.0 Mastery is too: 100 lessons with English translations, notes and
tasks, and its own book in English), then Dutch for Italian speakers (Foundation is complete: 100
lessons of the Dutch of the Netherlands with translations and notes in
Italian, figured pronunciation respelled for Italian readers, an introduction
and an appendix with the grammar, a grammar index, the words and the
expressions; Perfectionnement is complete too: 70 lessons, an introduction,
and an appendix with the grammar, a grammar index and the expressions;
Mastery is complete too: 100 lessons with open tasks, an introduction, and an
appendix with style and grammar, an index and the expressions). Since v1.17.1
Dutch speaks to English speakers too: Foundation is complete for them
(translations and notes rethought for English readers, figured pronunciation
respelled for English readers, and its own book in English); since v1.17.2
Perfectionnement is too (70 lessons with English translations and notes, and
its own book in English), and since v1.18.0 Mastery is too (100 lessons with
English translations, notes and tasks, and its own book in English).
Spanish (of Madrid) for English speakers is complete too (Foundation: 100
lessons with translations and notes in English, figured pronunciation for
English readers, an introduction
and an appendix with the grammar, a grammar index, the words and the
expressions; Perfectionnement: 70 lessons, an introduction, and an appendix
with the grammar, a grammar index and the expressions; Mastery: 100 lessons
with open tasks, an introduction, and an appendix with style and grammar, an
index and the expressions), and for Italian speakers too since v1.16.0: the
same 270 lessons with translations, notes and tasks rethought in Italian,
figured pronunciation for Italian readers, and an Italian book for each
course. Portuguese of Lisbon for Italian speakers has
Foundation complete (100 lessons with translations and notes in Italian,
figured pronunciation respelled for Italian readers, an introduction and an
appendix with the grammar, a grammar index, the words and the expressions)
and Perfectionnement complete (70 lessons from B2 to C1, an introduction, and
an appendix with the grammar, a grammar index and the expressions) and
Mastery complete (100 lessons from C1 to C2 with open tasks, an introduction,
and an appendix with style and grammar, an index and the expressions). Russian
(standard, of Moscow) for Italian speakers has Foundation complete since
v1.19.1 (100 lessons from A1 to B2 with translations and notes in Italian, a
stress mark on every Russian word of two or more syllables, figured
pronunciation respelled for Italian readers, and an appendix with the grammar,
an index, the words and the expressions), since v1.19.2 Perfectionnement
complete (70 lessons from B2 to C1 and an appendix with the grammar, an index
and the expressions) and, since v1.20.0, Mastery complete (100 lessons from C1
to C2 with open tasks, and an appendix with style and grammar, an index and
the expressions). German (standard, of Germany, with a few scenes in Austria
and Switzerland) for Italian speakers has Foundation complete since v1.20.2
(100 lessons from A1 to B2 with translations and notes in Italian, figured
pronunciation respelled for Italian readers, an introduction, and an appendix
with the grammar, an index, the words and the expressions), since v1.20.3
Perfectionnement complete (70 lessons from B2 to C1 and an appendix with the
grammar, an index and the expressions) and, since v1.21.0, Mastery complete
(100 lessons from C1 to C2 with open tasks, and an appendix with style and
grammar, an index and the expressions). Mandarin (Putonghua, simplified
characters) for Italian speakers has Foundation complete since v1.21.1 (100
lessons from A1 to B2, more than a thousand characters, with the pinyin of
every sentence and translations and notes in Italian, an introduction, and an
appendix with the grammar, an index, the words and the expressions), since
v1.21.2 Perfectionnement complete (70 lessons from B2 to C1 and an appendix
with the grammar, an index and the expressions) and, since v1.22.0, Mastery
complete (100 lessons from C1 to C2 with open tasks, and an appendix with style
and grammar, an index and the expressions); an answer may be typed in
characters or in pinyin. Modern standard Arabic for Italian speakers has
Foundation complete since v1.22.1 (100 lessons from A1 to B2, every inner vowel
written, the transliteration of every sentence, translations and notes in
Italian, an introduction, and an appendix with the grammar, an index, the words
and the expressions), since v1.22.2 Perfectionnement complete (70 lessons
from B2 to C1, eight of them read out with every ending, and an appendix with
the grammar, an index and the expressions) and, since v1.23.0, Mastery complete
(100 lessons from C1 to C2 with open tasks, and an appendix with style and
grammar, an index and the expressions); an answer may be typed in Arabic
letters or with Latin keys. French of
France for Spanish speakers has Foundation complete (100 lessons with
translations and notes in Spanish, figured pronunciation respelled for Spanish
readers, an introduction and an appendix with the grammar, a grammar index,
the words and the expressions) and Perfectionnement complete (70 lessons
from B2 to C1, an introduction, and an appendix with the grammar, a grammar
index and the expressions) and Mastery complete (100 lessons from C1 to C2
with open tasks, an introduction, and an appendix with style and grammar, an
index and the expressions). The same French lessons now also speak to Italian
speakers: Foundation is complete for them (translations, notes rethought for
Italian readers, figured pronunciation respelled for Italian readers, and its own
book in Italian), and so are Perfectionnement (the 70 lessons with Italian
translations and notes, and its book in Italian) and Mastery (the 100 lessons
with Italian translations, notes and tasks, and its book in Italian). Since
v1.16.8 they speak to English speakers too: Foundation is complete for them
(translations and notes rethought for English readers, figured pronunciation
respelled for English readers, and its own book in English); Perfectionnement is
complete for them since v1.16.9 too (the 70 lessons with English translations
and notes, and its book in English), and so is Mastery since v1.17.0 (the 100
lessons with English translations, notes and tasks, and its book in English):
the whole French course for English speakers. The other
languages have 13 sample
lessons (lessons 1–8, 26, 51 and 76 of Foundation, one lesson each of
Perfectionnement and Mastery), with translations and notes in Italian, English
and Spanish. The text has not been checked by a native
speaker.

This is private use only. You can build and run it for your own learning.
You cannot sell it or use it commercially. The full rules are in [LICENSE](LICENSE).

## Install

No programming tools needed. Lessons and fonts are inside the app. Voices
download from the app the first time you need them (that step uses `curl`
and `tar`, which are already on Linux, macOS and Windows 10). So does speech
recognition, which checks what you say aloud (about 195 MB, on request; it
needs a microphone, and runs on your computer: your voice is not sent
anywhere).

Updates install themselves (from v1.4.0): when a new version is out, the app
says so at the top of the screen; "Update now" downloads it, puts it in place
of the old one and restarts. Your progress is kept. Settings, Updates shows
the version and checks on request. Versions before v1.4.0 have to be
downloaded by hand once.

The downloads below exist once a version is published on
[Releases](https://github.com/Matteo404404/marea/releases). Until that
first release, use [Build from source](#build-from-source).

**Linux** (x86_64, Ubuntu 22.04 or newer, or a distro from about 2022 onward).
Paste this in a terminal, then open "Marea" from the app menu:

```
curl -fsSL https://raw.githubusercontent.com/Matteo404404/marea/main/packaging/install.sh | sh
```

The same command updates the app. To remove it and keep your progress:
`curl -fsSL https://raw.githubusercontent.com/Matteo404404/marea/main/packaging/install.sh | sh -s -- --uninstall`.

Sound works out of the box (PipeWire, PulseAudio or ALSA). Installing `mpv`
(`sudo apt install mpv`, `sudo dnf install mpv` or `sudo pacman -S mpv`) plays
your own MP3 recordings, with pause and rewind. The window uses the graphics libraries that come with
a normal desktop (Vulkan, Wayland or X11). The installer names anything that
is missing. On Ubuntu that is usually
`sudo apt install mesa-vulkan-drivers libxkbcommon0 libwayland-client0 libx11-6`.
The microphone goes through ALSA (`libasound.so.2`, part of every desktop's
sound system; `sudo apt install libasound2` if the installer names it).

**Windows** (10 or newer). Download `marea-setup-windows-x86_64.exe` from
[Releases](https://github.com/Matteo404404/marea/releases/latest) and
double-click it. If Windows warns about an unknown app, choose "More info",
then "Run anyway". The setup needs no administrator rights: it installs for
you only, adds Marea to the Start menu (and, if you tick it, the
desktop), and puts an uninstaller in Settings, Apps. Uninstalling asks
whether to delete your progress too; the answer "No" keeps it. If you prefer
no install, `marea-windows-x86_64.exe` is the same app as one file
that runs from any folder. The voices play out of the box, inside the app. To play your own MP3 recordings, download the Windows build from
https://mpv.io/installation/ and unzip it so `mpv.exe` and the other files
from that zip sit in the same folder as the app (with the setup, that is
`%LOCALAPPDATA%\Programs\Marea`).

**macOS (macOS 11 or newer).** Download `marea-macos-arm64.dmg` for
Apple silicon (M1 and later) or `marea-macos-x86_64.dmg` for Intel Macs
(Apple menu, About This Mac: "Chip" means Apple silicon, "Processor" Intel) from
[Releases](https://github.com/Matteo404404/marea/releases/latest),
open it and drag "Marea" onto the Applications folder beside it. (The
`.zip` files hold the same app; the updater uses them.) The first time, right-click
it and choose Open. If macOS still blocks it, open System Settings, Privacy
& Security, and choose Open Anyway. Sound works out of the box.
`brew install mpv` plays your own MP3 recordings, with pause and rewind. The first recording asks for the
microphone; if you said no, allow it in System Settings, Privacy & Security,
Microphone.

## Build from source

You need Rust 1.95 or newer (`edition = "2024"`). Install the current stable
toolchain from https://rustup.rs if `cargo` is missing. The voices play
inside the app; `mpv`, if installed, plays your own recordings with pause and rewind.
The first voice download uses `curl` and `tar`. On Linux the microphone
library needs ALSA's headers to build: `sudo apt install libasound2-dev
pkg-config` (Fedora: `alsa-lib-devel`, Arch: `alsa-lib`).

```
git clone https://github.com/Matteo404404/marea
cd marea
cargo run --release
```

The first release build takes a few minutes. Later starts are the binary in
`target/release/marea`. On Linux, `./packaging/install.sh` builds it
and adds it to the app launcher (`~/.local/bin/marea`, a menu entry and
an icon); `--uninstall` removes those three files and keeps your progress.

Push `main` first, then tag it. The installer script is read from `main`, and
the downloads are built from the tag:

```
git push origin main
git tag v1.0.0
git push origin v1.0.0
```

That runs `.github/workflows/release.yml`. The Linux build runs the tests
first. The release page gets the three downloads after all three builds
finish. "Run workflow" on the Actions tab builds the same files without
publishing them. "Check platforms" (also run by hand) downloads the voices
and speaks on Linux, Windows and macOS (Apple silicon and Intel): run it before the tag.

Progress is stored in `~/.local/share/marea/` (progress, your own
courses, downloaded voices). `MAREA_HOME` overrides that folder. Only languages whose Foundation is complete are offered; `MAREA_DRAFTS=1` shows the drafts too.

`--screenshot <file.png>` opens the window without focus, draws about 120
frames, saves a picture and exits. `--open welcome|home|courses|settings|guide|study[:step]|editor[:lesson]|review[:tab[:search]]|appendix[:page]` (0–6: introduction, pronunciation, lessons, grammar, index, words, expressions)
opens one screen directly (`welcome` is the first-launch language choice, `guide` the pronunciation guide), and `--size 950x520` sets the window size (a
narrow window shows the icon-only side bar). `--check <file>...` checks
lesson files against the built-in rules and prints what is missing.
`--speech-test LANG FILE.wav "expected sentence"` installs speech recognition
if needed, transcribes the file and prints what was heard, each word marked
`+` (heard) or `-`, and the score; it exits with 1 below 0.6.

Speech recognition is whisper.cpp's `whisper-cli` (v1.9.5), built for each
system by `packaging/build-whisper.sh` in the release workflow and attached
to every release as `marea-speech-<system>.tar.gz` (`.zip` on Windows);
the app downloads the one of its own version, with the multilingual
`ggml-small-q5_1.bin` model (181 MB) from Hugging Face, into the data folder's
`speech/`. A build from source has no version: it takes the latest release's,
or a `whisper-cli` on the PATH (`packaging/build-whisper.sh whisper.tar.gz`
builds one into that archive, with CMake and a C++ compiler; unpack it into
`speech/` or onto the PATH).

## The daily lesson

The full method, course by course, is in [METHOD.md](METHOD.md). In the app,
every lesson goes:

1. Listen without the text: the voice reads the whole dialogue in one go, as
   a recording does, and lights the sentence it is on. "Pause to repeat",
   ticked for a step, makes it wait after each sentence for you to repeat it
   aloud (sentence by sentence, as before).
2. The same, reading the translation in your language.
3. The same, reading the original.
4. Read the dialogue with the translation beside it, sentence by sentence as on the
   book's facing pages (below it on a narrow window; literal sense in brackets) and,
   the figured pronunciation for your language: the whole sentence in
   lessons 1–28, then the new words (the guide is under Notes,
   "Pronunciation guide").
5. Pronunciation observations, notes and, in some lessons, a cultural note,
   with the dialogue beside them (above them on a narrow window): pointing at
   a note lights the line it is about, found from the line it cites
   ("(sentence 3)") or the words it opens with; a click keeps it lit.
6. Exercise 1: translate. Exercise 2: fill in the missing words (one dot per
   letter; checked word by word, accents forgiven with a warning). In the
   Spanish courses a whole phrase is missing, as in the books: two or three
   words in the first lessons, most of the sentence later; the other languages
   still miss a word or two. Mastery adds open tasks.
   Above every answer field a row of the language's letters (é, ñ, ß…; shift for
   capitals; Vietnamese tone marks go on the vowel before the cursor) types what
   a plain keyboard lacks, and "Keyboard on screen" opens the country's whole
   keyboard to click (AZERTY for French, QWERTZ for German, ЙЦУКЕН for Russian,
   the Arabic layout; open by itself for another script). For Russian and
   Arabic the Latin keys also type the script phonetically (privet → привет,
   salaam → سلام). The app asks the system which keyboard is set (Windows,
   macOS; on Linux Hyprland, Sway, GNOME, KDE or X11): when it already types
   the language, the helpers step aside.
7. Read it again with the translation hidden.
8. Listen once more without the text; then, if you like, "Check your
   pronunciation": press Record, say each sentence, and see the words
   understood in green and the ones to try again in red (speech recognition,
   about 195 MB, downloaded on request, offline).
9. Read and listen to the two previous dialogues.
10. From lesson 50, the active wave: the lesson 49 places back (50 brings
    back 1), its dialogue and exercise 1 in your language only, to say (and
    optionally type) in the language you learn, then compare.

Starting a new language offers two ways in: "Start from the first lesson", or
"Find your level", also on each language's card in Courses at any time. The
level test takes about ten minutes and is built from the course's own
lessons. It starts at the middle level (B1 when A1–C2 exist), goes up after
a pass and down after a fail, and stops at the boundary: a passed level
under a failed one, the top passed, or A1 failed. A level holds twelve
questions, the skills taking turns: reading (a line and its meaning among
four; the wrong ones are lines of the same level whose meaning shares the
most words with the right one), listening (the same, only heard; from B1 a
dictation, the line heard and typed; it needs the voice, or can be skipped
and then does not count), writing (an exercise 2 sentence, accents
required, half right without them) and speaking (say a line aloud; it needs
speech recognition, offered there, or is left out). Every question has
"I don't know", which counts as wrong. A level is passed at 70% of the
questions that counted and ends as soon as that is settled, so a test is
usually 15–25 answers and never more than 40. The result gives the level,
each skill's share right with a tip for the weakest, and the lesson to start
at: the first lesson of the level above (A2 passed: Foundation 51; B2:
Perfectionnement 46; C1: Mastery 26), or a third of the way into it, at the
start of a week, when the level below was passed with 90% and that one
missed with at least 50% (B1: Foundation 57), within the courses written
for your language. The lessons before it are marked as
skipped, not studied: they never come back in the active wave or the reviews,
Courses counts them apart, and they can still be opened. Taking the test
again, or choosing the first lesson, takes the marks off.

Every 7th lesson is a revision lesson: a revision dialogue whose lines name
the lessons they come from, studied the same way, with the grammar of the
six lessons before in order in place of the notes, and no exercises.
At the end of a lesson you can choose to go over it again the next day.
One lesson a day is the rhythm: once it is done, Home says you are done for
today and offers the next lesson only through a quieter link. Review holds the
active wave and Search (any sentence of the language); a spaced daily
sentence review, an extra beside the method, can be turned on in Settings. The active
wave of lesson *n* comes due when you finish lesson *n + 49* (Settings,
"Second wave starts"), and after the last lesson the rest come back one a day,
also alongside the next course of the language, until every lesson you studied
has been rebuilt.

The book (side menu) is laid out like a course book: before the lessons
the introduction (how to study, the two waves) and, in Foundation, the
pronunciation key; then the list of lessons; and at the end a grammar summary,
a grammar index, the words in both directions (Foundation only) and the
expressions, each with the lessons where they are met. A new learner is taken through the
introduction before lesson 1 (with a link to skip it). The course at the
top of the side bar opens a list of every course, to switch from any screen;
Courses shows each language's three courses side by side. Light and dark
follow the system, or Settings, Appearance fixes one. The synthetic voice
is slower in Foundation's first lessons and reaches the natural pace at lesson
50, as the books' recordings do (Settings, "Gradual pace"). On a day without
time, Home offers the last dialogue to listen to and repeat.

## Audio

- Your recordings: Courses, "Recordings…" links a folder. Files are matched
  to lessons by the last number in their name (`Leccion 12.mp3`, `L012.mp3`).
  A lesson's own `audio:` line wins. For your own course, "A lesson for each
  recording" creates text-less lessons so you can study with a printed book
  you already own. Do not put someone else's course recordings into this repo.
- Voices: Settings and voices, "Download" fetches the free offline Piper
  engine (about 25 MB, once; on a Mac the release's own `marea-voice-macos-*`
  build, made by `packaging/build-piper.sh`, because upstream's Apple silicon
  download is an Intel program that needs Rosetta) and one voice per language (about 60 MB). Latin
  is read by the Italian voice with Latin pronunciation rules. French,
  Spanish, English, German, Italian and Russian dialogues are spoken by two
  voices, a woman's and a man's, as each lesson's `voices:` line says (fr:
  siwis and tom; es: davefx and sharvard's female speaker; en: cori and alan;
  de: thorsten and kerstin; it: paola and riccardo, a lower-quality voice, the
  only Italian man's; ru: irina and dmitri; Arabic has one, kareem); the second voice (about
  65 MB) comes with the first, and where the first is already there the app
  fetches it once in the background. In the
  listening steps the voice speaks every sentence once (cached), joins them
  into one WAV with a short silence between lines (a little longer after a
  question), and plays it in one go; the lit sentence follows from the
  sentences' lengths. "Pause to repeat" is kept per step.
- The voices need nothing installed: the app plays their WAV files itself on
  the default sound device (cpal), kept open from one sentence to the next, so
  a sentence starts within about 60 ms and the lit line follows the samples
  actually heard, with pause and rewind 5 s on every system. The first one
  waits up to 0.9 s with silence: Bluetooth headphones sleep when nothing
  plays, and take about half a second to wake, which used to cost the first
  words. The device is let go after a minute without a voice. Their speed, slower in Foundation's first lessons, is made by
  the voice engine itself. Your own recordings, and any file the app cannot
  play itself, go to `mpv` (pause, rewind 5 s and position on Linux and
  macOS), else `ffplay`, `afplay`, Windows' sound player, PipeWire,
  PulseAudio or ALSA. An outside player took up to a second to start, so the
  line lit up before the voice.
- Speech recognition: the 🎤 Record button records you from the default
  microphone (until Stop, or a few seconds more than the sentence needs).
  "Speak now" appears once the microphone really delivers sound, and the time
  counts from there; a third of a second is kept after Stop. Then
  whisper.cpp transcribes it offline, and the sentence comes back with the
  words heard in green and the others in red, and a score. Case,
  punctuation, accents and tone marks are forgiven, as is one letter in
  four in words of four letters or more; numbers written as digits count
  as the words (0–20; Chinese 0–99); Chinese is compared character by
  character, and 他, 她, 它 count as the same, since they sound the same. The recording is deleted once transcribed.
- Before a release, the "Check platforms" workflow (run by hand in GitHub
  Actions) downloads the voices and speaks on Linux, Windows and macOS, and
  transcribes two spoken sentences with the speech engine built there.

## Your material

My lessons: create or copy a course, then add lessons (type them, or paste the
dialogue and the translation line by line). Lessons are plain text files. The
format is in `content/FORMAT.md`.

## Where things are

- `src/main.rs` window, `--screenshot`, `--check`. `src/app.rs` navigation,
  home, courses, settings. `src/session.rs` the guided lesson, listening,
  review. `src/practice.rs` the active wave, Mastery's open tasks and the
  answer check. `src/placement.rs` the level test ("Find your level").
  `src/editor.rs` My lessons. `src/audio.rs` player, recordings, voices,
  the joined dialogue recording. `src/speech.rs` speech recognition:
  download, microphone, transcription, scoring and the Record button.
  `src/format.rs` lesson files and the built-in lesson rules.
  `src/arabic.rs` Arabic as the voice must be given it.
  `src/store.rs` data folder, progress, review schedule. `src/layout.rs`
  the test that every screen fits its window. `src/theme.rs`
  colours (each course is a metro line in its language's colour), fonts,
  the drawn icons, the logo, the line rail and the shared widgets;
  `DESIGN.md` describes the look, `PRODUCT.md` whom it is for. `src/i18n.rs` the interface in the
  learner's language, from `content/ui/<base>.txt` (Italian so far).
- `content/<lang>/<course>-<level>.txt` the built-in courses
  (`es/foundation-a1.txt` … `es/mastery-c2.txt`; the list is `BUILTIN` in
  `src/store.rs`), and `content/<lang>/pronunciation.md` the figured
  pronunciation key where one exists, `content/<lang>/appendix-<stage>.<base>.txt`
  a course's appendix (`src/appendix.rs`, "The book" in the app). `content/FORMAT.md` is the file format,
  `METHOD.md` the method.
- `AGENTS.md` how the courses are written with AI agents, one week at a
  time; `work/` holds its briefs, course plans, writer instructions and
  tools (`work/tools/cursor_week.sh`, `merge_stage.py`, `first_seen.py`…).
- `progress.json` in the data folder: the learner's progress, keyed by course
  id and lesson number, so updates that add lessons, courses or languages
  keep it. Never rename a course id (`Stage::course_id`). The last good file
  is copied to `progress.backup.json`; a file that cannot be read is set
  aside as `progress.unreadable-<time>.json`, never overwritten. Files from
  v1.0.0 (one 300-lesson course per language) are converted on load. A
  lesson the level test skipped has `placed` (a day) and no `completed`;
  `level_tests` holds each language's test or first-lesson choice. Older
  versions ignore both fields.
- `packaging/` the launcher entry, icon, `install.sh`, the Windows setup
  script `marea.iss` (Inno Setup) and `build-whisper.sh` (the speech
  engine); `.github/workflows/release.yml` builds the downloads (with the
  Windows setup, the macOS disk images and the speech engines),
  `.github/workflows/check-platforms.yml` checks the voices, sound and
  speech recognition on each system.
- `assets/NotoSans-*.ttf` is Noto Sans (Regular, Medium, Bold), under the SIL
  Open Font License in `assets/NotoSans-OFL.txt`; `assets/Archivo-*.ttf`
  (Bold, SemiBold: the titles) is Archivo, under the same license in
  `assets/Archivo-OFL.txt`; `assets/NotoSansSC-Regular.ttf` is Noto Sans SC
  cut to the 8,105 characters of the Chinese standard, under the same license
  in `assets/NotoSansSC-OFL.txt`. The app license does not replace those font
  licenses.

## Tests

`cargo test` checks the lesson format, every built-in course (complete in
Italian, English and Spanish, numbered inside its level's range, pinyin and
Latin vowel lengths where due), answer checking, the review schedule, the
joined dialogue recording and its timings, the lines notes refer to, the level
test (levels to lessons, the stop, placing and taking it back), and that every
interface text has its Italian and Spanish translation.
`every_screen_fits` (`src/layout.rs`) draws every screen off screen, with the
longest sentences and titles of every course, before and after an answer, in
the three interface languages and at window widths from 640 to 1920, and fails
on a word broken in the middle, a column a few letters wide, a text past the
edge or one over another. It takes about a minute on eight cores; one part
alone: `MAREA_LAYOUT=it:900 cargo test layout::part -- --ignored --nocapture`.
With network (and, for the listening test, mpv with a muted config:
`MPV_HOME` with `ao=null`):

```
cargo test -- --ignored
```

That also downloads voices, speaks, and runs the listening both ways
(sentence by sentence with pauses, and the whole dialogue as one
recording), makes two spoken sentences for speech recognition
(`speech_fixtures`), transcribes one (`recorded_format_transcribes`, which
needs the speech engine: a release's, or `whisper-cli` on the PATH) and opens
the microphone (`microphone_answers`). `voice_starts_at_once` plays a silent WAV
on the sound card and checks the start and the position.

## License

Personal use only. See [LICENSE](LICENSE). The Noto Sans font stays under
`assets/NotoSans-OFL.txt`.
