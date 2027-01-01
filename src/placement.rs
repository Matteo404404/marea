//! Find your level: a short test of reading, listening, writing and speaking
//! built from the language's own lessons. It starts at the middle level, goes
//! up after a pass and down after a fail until it finds the boundary, and
//! starts the learner at the lesson that fits; the lessons before it are
//! marked as placed (passed by, not studied).

use std::collections::HashSet;
use crate::time::{SystemTime, UNIX_EPOCH};

use eframe::egui::{self, RichText};

use crate::app::{App, Screen};
use crate::audio::Player;
use crate::i18n::{tr, trf};
use crate::model::{Course, Item, Lesson, Level, lang_name};
use crate::practice::{Verdict, Word, compare_blank, compare_item, fold, length, tokens};
use crate::store::{LevelTest, day_key, today};
use crate::theme::{self, ACCENT, ACCENT_SOFT, BAD, GOOD, INK, LINE, caps, medium, muted};

use crate::speech;

/// Questions a level holds, shared among the skills; most levels are decided
/// before the last one.
const PER_LEVEL: usize = 12;
/// A level is passed with this share of the items that counted.
const PASS: f32 = 0.7;
/// The most answers a test asks, however the levels go.
pub const MOST: usize = 40;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Skill {
    Reading,
    Listening,
    Writing,
    Speaking,
}

impl Skill {
    pub const ALL: [Skill; 4] = [Skill::Reading, Skill::Listening, Skill::Writing, Skill::Speaking];

    pub fn name(self) -> &'static str {
        match self {
            Skill::Reading => tr("Reading"),
            Skill::Listening => tr("Listening"),
            Skill::Writing => tr("Writing"),
            Skill::Speaking => tr("Speaking"),
        }
    }
}

/// The lessons a level takes in one course (`Stage::plan`), when that
/// course has lessons there.
#[derive(Clone, Copy, PartialEq, Debug)]
pub struct Band {
    pub level: Level,
    pub course: usize,
    pub from: u32,
    pub to: u32,
}

/// Every band the courses `of` (one language's, in stage order) have
/// lessons in: Foundation A1 1–25 ... Mastery C2 26–100.
pub fn bands(courses: &[Course], of: &[usize]) -> Vec<Band> {
    let mut out = Vec::new();
    for &ci in of {
        let c = &courses[ci];
        let Some(stage) = c.stage else { continue };
        for level in Level::ALL {
            if let Some((from, to)) = stage.plan(level)
                && c.lessons.iter().any(|l| (from..=to).contains(&l.number))
            {
                out.push(Band { level, course: ci, from, to });
            }
        }
    }
    out
}

/// Where a learner who passed `passed` starts: the first band of a higher
/// level, else the last band there is.
pub fn start_band(bands: &[Band], passed: Option<Level>) -> Option<Band> {
    bands.iter().find(|b| passed.is_none_or(|p| b.level > p)).or(bands.last()).copied()
}

#[derive(Clone, Debug)]
pub enum Kind {
    /// A line, read or heard, and its meaning among four translations.
    Choice { text: String, options: Vec<String>, answer: usize },
    /// An exercise 2 sentence and its missing words.
    Blank(Item),
    /// A line heard, to be written down.
    Dictation(Item),
    /// A line to say aloud.
    Say(Item),
}

#[derive(Clone, Debug)]
pub struct Question {
    pub skill: Skill,
    pub kind: Kind,
    /// The lesson it comes from: (course index, lesson number); the
    /// calibration tests read it.
    #[cfg_attr(not(test), allow(dead_code))]
    pub from: (usize, u32),
}

/// The test: questions level by level, from the middle level up or down.
pub struct Test {
    pub levels: Vec<Level>,
    questions: Vec<Vec<Question>>,
    /// The level being asked (index in `levels`) and the question in it.
    pub level: usize,
    pub at: usize,
    /// Each answered question's skill and score, by level; None: it did not count.
    scores: Vec<Vec<(Skill, Option<f32>)>>,
    /// Each level's outcome once asked: passed or not.
    result: Vec<Option<bool>>,
    /// Skills that do not count: listening without a voice, speaking without
    /// the speech module.
    pub off: Vec<Skill>,
    pub done: bool,
}

impl Test {
    pub fn new(courses: &[Course], bands: &[Band], base: &str, seed: u64, speaking: bool) -> Test {
        let mut rng = Rng(seed | 1);
        let mut levels: Vec<Level> = bands.iter().map(|b| b.level).collect();
        levels.sort();
        levels.dedup();
        let questions: Vec<Vec<Question>> = levels
            .iter()
            .map(|&level| {
                let lessons: Vec<(usize, &Lesson)> = bands
                    .iter()
                    .filter(|b| b.level == level)
                    .flat_map(|b| {
                        courses[b.course]
                            .lessons
                            .iter()
                            .filter(move |l| !l.revision && (b.from..=b.to).contains(&l.number))
                            .map(move |l| (b.course, l))
                    })
                    .collect();
                level_questions(&lessons, level, base, &mut rng, speaking)
            })
            .collect();
        let n = levels.len();
        let mut test = Test {
            scores: vec![Vec::new(); n],
            result: vec![None; n],
            levels,
            questions,
            // The middle level (B1 of A1–C2): the walk up or down from there is short either way.
            level: n.saturating_sub(1) / 2,
            at: 0,
            off: if speaking { Vec::new() } else { vec![Skill::Speaking] },
            done: n == 0,
        };
        test.settle();
        test
    }

    /// Asks `q` now, in place of the test's own question.
    #[cfg(test)]
    pub fn put(&mut self, q: Question) {
        self.questions[self.level][self.at] = q;
    }

    pub fn current(&self) -> Option<&Question> {
        if self.done {
            return None;
        }
        self.questions.get(self.level)?.get(self.at)
    }

    /// (this question's number, questions) in the level being asked.
    pub fn progress(&self) -> (usize, usize) {
        let n = self.questions.get(self.level).map_or(0, Vec::len);
        (self.at + 1, n)
    }

    /// The score of the current question (0 to 1), then the next one.
    pub fn answer(&mut self, score: f32) {
        if let Some(skill) = self.current().map(|q| q.skill) {
            self.scores[self.level].push((skill, Some(score.clamp(0.0, 1.0))));
            self.at += 1;
            self.settle();
        }
    }

    /// From now on this skill's questions are left out and do not count.
    pub fn turn_off(&mut self, skill: Skill) {
        if !self.off.contains(&skill) {
            self.off.push(skill);
        }
        self.settle();
    }

    /// The answers that counted so far.
    pub fn asked(&self) -> usize {
        self.scores.iter().flatten().filter(|(_, s)| s.is_some()).count()
    }

    /// Passes over questions that do not count; once a level is decided,
    /// goes up after a pass or down after a fail, and ends the test at the
    /// boundary: the level there already asked, or none there.
    fn settle(&mut self) {
        while !self.done {
            match self.current().map(|q| q.skill) {
                Some(skill) if self.off.contains(&skill) => {
                    self.scores[self.level].push((skill, None));
                    self.at += 1;
                }
                Some(_) if !self.decided() && self.asked() < MOST => break,
                _ => {
                    let pass = passed(&self.scores[self.level]);
                    self.result[self.level] = Some(pass);
                    let next = if pass { self.level + 1 } else { self.level.wrapping_sub(1) };
                    if self.result.get(next) == Some(&None) && self.asked() < MOST {
                        self.level = next;
                        self.at = 0;
                    } else {
                        self.done = true;
                    }
                }
            }
        }
    }

    /// Whether the level's outcome no longer depends on the questions left.
    fn decided(&self) -> bool {
        let got: Vec<f32> = self.scores[self.level].iter().filter_map(|(_, s)| *s).collect();
        let left = self.questions[self.level][self.at..].iter().filter(|q| !self.off.contains(&q.skill)).count();
        let need = PASS * (got.len() + left) as f32 - 1e-4;
        let got: f32 = got.iter().sum();
        got >= need || got + (left as f32) < need
    }

    /// The highest level passed; the walk leaves none failed below it.
    pub fn reached(&self) -> Option<Level> {
        self.levels.iter().zip(&self.result).rev().find(|(_, r)| **r == Some(true)).map(|(l, _)| *l)
    }

    /// The share right at a level asked.
    fn score(&self, level: Level) -> Option<f32> {
        let i = self.levels.iter().position(|&l| l == level)?;
        mean(self.scores[i].iter().filter_map(|(_, s)| *s))
    }

    /// The share right in one skill over the whole test; None when it never counted.
    pub fn skill_score(&self, skill: Skill) -> Option<f32> {
        mean(self.scores.iter().flatten().filter(|(s, _)| *s == skill).filter_map(|(_, s)| *s))
    }

    /// The skill that did worst, when the skills that counted did not all do the same.
    pub fn weakest(&self) -> Option<Skill> {
        let s: Vec<(Skill, f32)> = Skill::ALL.into_iter().filter_map(|k| Some((k, self.skill_score(k)?))).collect();
        let low = s.iter().min_by(|a, b| a.1.total_cmp(&b.1))?;
        s.iter().any(|x| x.1 > low.1).then_some(low.0)
    }

    /// The band the learner starts in: the first above the level passed, its
    /// `from` a third of the way in (at the start of a week) when that level
    /// was passed well and this one nearly.
    pub fn start(&self, bands: &[Band]) -> Option<Band> {
        let passed = self.reached();
        let mut b = start_band(bands, passed)?;
        let well = passed.and_then(|p| self.score(p)).is_some_and(|s| s >= 0.9);
        if well && self.score(b.level).is_some_and(|s| (0.5..PASS).contains(&s)) {
            let third = b.from + (b.to - b.from + 1) / 3;
            // Lessons 7k+1 open a week, right after a revision lesson.
            b.from = ((third + 2) / 7 * 7 + 1).clamp(b.from, b.to);
        }
        Some(b)
    }

    /// What the voice will say in the listening questions.
    fn heard(&self) -> Vec<String> {
        self.questions
            .iter()
            .flatten()
            .filter(|q| q.skill == Skill::Listening)
            .filter_map(|q| match &q.kind {
                Kind::Choice { text, .. } => Some(text.clone()),
                Kind::Dictation(item) => Some(item.plain()),
                _ => None,
            })
            .collect()
    }
}

fn mean(v: impl Iterator<Item = f32>) -> Option<f32> {
    let v: Vec<f32> = v.collect();
    (!v.is_empty()).then(|| v.iter().sum::<f32>() / v.len() as f32)
}

/// At least `PASS` of the scores that counted (and some counted).
fn passed(scores: &[(Skill, Option<f32>)]) -> bool {
    let counted: Vec<f32> = scores.iter().filter_map(|(_, s)| *s).collect();
    !counted.is_empty() && counted.iter().sum::<f32>() >= PASS * counted.len() as f32 - 1e-4
}

/// A dialogue line with its meaning in the learner's language, its lesson
/// and the meaning's words, folded, sorted and each once.
type Line<'a> = (&'a Item, String, (usize, u32), Vec<String>);

/// One level's questions from its lessons: reading and listening from the
/// dialogues (from B1 up, listening is a dictation), writing from exercise 2,
/// speaking from the dialogues.
fn level_questions(lessons: &[(usize, &Lesson)], level: Level, base: &str, rng: &mut Rng, speaking: bool) -> Vec<Question> {
    // Lines with their meaning in the learner's language, not too short to
    // tell apart, not too long for one screen.
    let lines: Vec<Line> = lessons
        .iter()
        .flat_map(|&(c, l)| l.dialogue.iter().map(move |it| (it, (c, l.number))))
        .filter_map(|(it, from)| {
            let tr = clean(it.tr.get(base)?);
            ((12..=140).contains(&length(&it.plain())) && !tr.is_empty()).then(|| (it, tr.clone(), from, words(&tr)))
        })
        .collect();
    let mut order: Vec<usize> = (0..lines.len()).collect();
    rng.shuffle(&mut order);
    let mut order = order.into_iter();
    let per = PER_LEVEL.div_ceil(if speaking { 4 } else { 3 });
    let short = |i: &usize| length(&lines[*i].0.plain()) <= 80;
    let ask = |skill, kind, i: usize| Question { skill, kind, from: lines[i].2 };
    let mut chosen = |skill, order: &mut std::vec::IntoIter<usize>| -> Vec<Question> {
        order.filter_map(|i| choice(&lines, i, rng).map(|kind| ask(skill, kind, i))).take(per).collect()
    };
    let reading = chosen(Skill::Reading, &mut order);
    let listening = if level >= Level::B1 {
        order.by_ref().filter(short).take(per).map(|i| ask(Skill::Listening, Kind::Dictation(lines[i].0.clone()), i)).collect()
    } else {
        chosen(Skill::Listening, &mut order)
    };
    let mut blanks: Vec<(&Item, (usize, u32))> = lessons
        .iter()
        .flat_map(|&(c, l)| l.ex2.iter().map(move |it| (it, (c, l.number))))
        .filter(|(it, _)| it.tr.contains_key(base) && (1..=3).contains(&it.blanks().len()))
        .collect();
    rng.shuffle(&mut blanks);
    let writing: Vec<Question> = blanks
        .into_iter()
        .take(per)
        .map(|(it, from)| Question { skill: Skill::Writing, kind: Kind::Blank(it.clone()), from })
        .collect();
    let saying: Vec<Question> = if speaking {
        order.filter(short).take(per).map(|i| ask(Skill::Speaking, Kind::Say(lines[i].0.clone()), i)).collect()
    } else {
        Vec::new()
    };
    // The skills take turns, so a level decided early has heard from each.
    let mut groups = [reading, listening, writing, saying].map(Vec::into_iter);
    let mut out = Vec::new();
    loop {
        let before = out.len();
        for g in &mut groups {
            out.extend(g.next());
        }
        if out.len() == before {
            return out;
        }
    }
}

/// Line `i` and its meaning among three others of the level: those sharing
/// the most words with it, so that they are plausible, then those of about
/// its length.
fn choice(lines: &[Line], i: usize, rng: &mut Rng) -> Option<Kind> {
    let (item, answer, _, words) = &lines[i];
    let mut seen = HashSet::from([words]);
    let mut others: Vec<(usize, usize, &String)> = lines
        .iter()
        .filter(|l| seen.insert(&l.3))
        .map(|(_, t, _, w)| {
            let shared = w.iter().filter(|x| words.binary_search(x).is_ok()).count();
            (shared, t.chars().count().abs_diff(answer.chars().count()), t)
        })
        .collect();
    if others.len() < 3 {
        return None;
    }
    others.sort_by_key(|&(shared, diff, _)| (std::cmp::Reverse(shared), diff));
    let mut options: Vec<String> = others[..3].iter().map(|o| o.2.clone()).collect();
    let at = rng.below(4);
    options.insert(at, answer.clone());
    Some(Kind::Choice {
        text: item.plain(),
        options,
        answer: at,
    })
}

fn words(t: &str) -> Vec<String> {
    let mut w = tokens(&fold(t));
    w.sort();
    w.dedup();
    w
}

/// A translation without its literal sense in brackets and the [ ] around
/// words the original leaves out.
fn clean(tr: &str) -> String {
    let mut out = String::new();
    let mut depth = 0u32;
    for c in tr.chars() {
        match c {
            '(' => depth += 1,
            ')' => depth = depth.saturating_sub(1),
            '[' | ']' => {}
            c if depth == 0 => out.push(c),
            _ => {}
        }
    }
    let out = out.split_whitespace().collect::<Vec<_>>().join(" ");
    [",", ".", "?", "!", ":", ";"].iter().fold(out, |s, p| s.replace(&format!(" {p}"), p))
}

/// Each missing word right, or right but for an accent (half), over the words.
fn blank_score(item: &Item, typed: &[String]) -> f32 {
    let (mut got, mut all) = (0.0, 0);
    for k in 0..item.blanks().len() {
        let c = compare_blank(typed.get(k).map_or("", String::as_str), item, k);
        let (right, words) = c.score();
        let accents = c.words.iter().filter(|(_, w)| *w == Word::Accent).count();
        got += (right as f32 - 0.5 * accents as f32).max(0.0);
        all += words;
    }
    got / all.max(1) as f32
}

/// What to do more of when `skill` is the weakest.
fn advice(skill: Skill) -> &'static str {
    match skill {
        Skill::Reading => tr("To read better: read each lesson's notes and pronunciation observations."),
        Skill::Listening => tr("To hear better: play each lesson's whole dialogue, eyes off the text, before reading it."),
        Skill::Writing => tr("To write better: do exercise 2 by typing the missing words, then check them."),
        Skill::Speaking => tr("To speak better: after each lesson, use Check your pronunciation and say every sentence aloud."),
    }
}

/// A dictation: right 1, right but for accents half, else half the share of
/// the words right, so a near miss never beats a missing accent.
fn dictation_score(typed: &str, line: &Item) -> f32 {
    let c = compare_item(typed, line);
    match c.verdict {
        Verdict::Right => 1.0,
        Verdict::Accents => 0.5,
        Verdict::Wrong => {
            let right = c.words.iter().filter(|(_, w)| *w != Word::Missing).count();
            0.5 * right as f32 / (c.words.len() + c.extra.len()).max(1) as f32
        }
    }
}

/// A small random generator (xorshift): the test's lines change from one
/// try to the next.
struct Rng(u64);

impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }

    fn below(&mut self, n: usize) -> usize {
        (self.next() % n.max(1) as u64) as usize
    }

    fn shuffle<T>(&mut self, v: &mut [T]) {
        for i in (1..v.len()).rev() {
            let j = self.below(i + 1);
            v.swap(i, j);
        }
    }
}

// ------------------------------------------------------------------ screen

/// The level test screen: the start choice, one question at a time, the result.
#[derive(Default)]
pub struct LevelState {
    pub lang: String,
    pub test: Option<Test>,
    choice: Option<usize>,
    typed: Vec<String>,
    /// The question last played aloud, as (level, question).
    played: Option<(usize, usize)>,
    attempt: Option<speech::Attempt>,
}

/// What the learner asked for on the screen.
enum Act {
    None,
    Back,
    First(Option<Level>),
    Find,
    Stop,
    Answer(f32),
    /// Listening without a voice, speaking without recognition: no longer asked.
    Skip(Skill),
    Start(usize, usize, Option<Level>),
}

impl App {
    /// The built-in courses of a language written for the learner's
    /// language and with lessons, in order.
    fn level_courses(&self, lang: &str) -> Vec<usize> {
        let base = self.base();
        self.stages_of(lang)
            .into_iter()
            .filter(|&i| self.courses[i].speaks(&base) && !self.courses[i].lessons.is_empty())
            .collect()
    }

    pub fn level_bands(&self, lang: &str) -> Vec<Band> {
        bands(&self.courses, &self.level_courses(lang))
    }

    /// A built-in language with nothing done in it yet: starting it offers
    /// the first lesson or the level test.
    pub fn offer_placement(&self, ci: usize) -> bool {
        let c = &self.courses[ci];
        let ids: Vec<&str> = self.stages_of(&c.lang).iter().map(|&i| self.courses[i].id.as_str()).collect();
        c.builtin
            && !self.saved.level_tests.contains_key(&c.lang)
            && !self.saved.lessons.keys().any(|k| k.split_once('#').is_some_and(|(id, _)| ids.contains(&id)))
            && !self.level_bands(&c.lang).is_empty()
    }

    /// The start choice for `lang`: its first lesson, or the level test.
    pub fn open_placement(&mut self, lang: &str) {
        self.placement = Some(LevelState {
            lang: lang.to_string(),
            ..Default::default()
        });
        self.go(Screen::Placement);
    }

    fn unplace(&mut self, lang: &str) {
        let ids: Vec<String> = self.stages_of(lang).iter().map(|&i| self.courses[i].id.clone()).collect();
        self.saved.unplace(&ids);
    }

    /// The first lesson chosen: the last test's marks come off and lesson 1
    /// (or the introduction before it) comes next.
    pub(crate) fn first_lesson(&mut self, lang: &str, level: Option<Level>) {
        self.unplace(lang);
        let day = day_key(today());
        self.saved.level_tests.insert(lang.to_string(), LevelTest { day, level, start: None });
        // The first course with a lesson still to study: someone further on keeps their place.
        let courses = self.level_courses(lang);
        if let Some(ci) = courses.iter().copied().find(|&ci| self.next_lesson(ci).is_some()).or(courses.first().copied()) {
            self.saved.active_course = self.courses[ci].id.clone();
        }
        self.placement = None;
        self.mark_dirty();
        self.go(Screen::Study);
    }

    /// Starts the learner at lesson `li` of course `ci`: every lesson of the
    /// language before it is placed, none is marked as studied.
    pub fn place_at(&mut self, ci: usize, li: usize, level: Option<Level>) {
        let lang = self.courses[ci].lang.clone();
        self.unplace(&lang);
        let stage = self.courses[ci].stage.map(|s| s as u8);
        let mut keys = Vec::new();
        for si in self.stages_of(&lang) {
            let c = &self.courses[si];
            let before = if si == ci {
                li
            } else if c.stage.map(|s| s as u8) < stage {
                c.lessons.len()
            } else {
                0
            };
            keys.extend(c.lessons[..before].iter().map(|l| c.lesson_key(l.number)));
        }
        let day = day_key(today());
        self.saved.place(&keys, &day);
        let start = Some(self.courses[ci].lesson_key(self.courses[ci].lessons[li].number));
        self.saved.level_tests.insert(lang, LevelTest { day, level, start });
        self.saved.active_course = self.courses[ci].id.clone();
        // The introduction belongs before lesson 1; the book still has it.
        self.saved.read_intro.insert(self.courses[ci].id.clone());
        self.mark_dirty();
    }

    /// A new test, with new lines, for the language on the screen.
    pub fn start_level_test(&mut self) {
        let Some(lang) = self.placement.as_ref().map(|st| st.lang.clone()) else { return };
        let bands = self.level_bands(&lang);
        let seed = SystemTime::now().duration_since(UNIX_EPOCH).map_or(1, |d| d.as_nanos() as u64);
        // Speaking counts wherever recognition knows the language; its download starts with the test.
        let test = Test::new(&self.courses, &bands, &self.base(), seed, speech::supported(&lang));
        // The voice gets the listening lines ready while the reading ones are asked.
        self.voices.prepare(&lang, &test.heard());
        self.placement = Some(LevelState {
            lang,
            test: Some(test),
            ..Default::default()
        });
    }

    /// The course and lesson a band starts at.
    fn band_start(&self, b: Band) -> Option<(usize, usize)> {
        let li = self.courses[b.course].lessons.iter().position(|l| l.number >= b.from)?;
        Some((b.course, li))
    }

    pub fn placement_screen(&mut self, ui: &mut egui::Ui) {
        let Some(mut st) = self.placement.take() else {
            self.screen = Screen::Home;
            return;
        };
        let act = theme::page(ui, 760.0, |ui| match st.test.as_ref().map(|t| t.done) {
            None => self.level_choice(ui, &st),
            Some(false) => self.level_question(ui, &mut st),
            Some(true) => self.level_result(ui, &st),
        });
        let lang = st.lang.clone();
        self.placement = Some(st);
        let reset = |st: &mut LevelState| {
            st.choice = None;
            st.typed.clear();
            st.attempt = None;
        };
        match act {
            Act::None => {}
            Act::Back => {
                self.placement = None;
                self.go(Screen::Home);
            }
            Act::First(level) => self.first_lesson(&lang, level),
            Act::Find => self.start_level_test(),
            Act::Stop => {
                self.stop_audio();
                if let Some(st) = self.placement.as_mut() {
                    st.test = None;
                }
            }
            Act::Answer(score) => {
                self.stop_audio();
                if let Some(st) = self.placement.as_mut() {
                    reset(st);
                    if let Some(t) = st.test.as_mut() {
                        t.answer(score);
                    }
                }
            }
            Act::Skip(skill) => {
                if let Some(st) = self.placement.as_mut() {
                    reset(st);
                    if let Some(t) = st.test.as_mut() {
                        t.turn_off(skill);
                    }
                }
            }
            Act::Start(ci, li, level) => {
                self.place_at(ci, li, level);
                self.placement = None;
                self.start_session(ci, li);
            }
        }
    }

    /// The two ways to start a language.
    fn level_choice(&mut self, ui: &mut egui::Ui, st: &LevelState) -> Act {
        let base = self.base();
        let mut act = Act::None;
        if theme::icon_button(ui, theme::ghost(theme::icon_room(tr("Back"), false)), theme::Icon::Back, theme::MUTED(), false).clicked() {
            act = Act::Back;
        }
        theme::page_title(
            ui,
            &trf("{0}: where do you start?", &[&lang_name(&st.lang, &base)]),
            tr("From the very first lesson, or from the lesson that fits what you already know. You can take the test again any time from Courses."),
        );
        let card = |ui: &mut egui::Ui, title: &str, text: &str, button: theme::Btn| -> bool {
            ui.with_layout(egui::Layout::top_down(egui::Align::Min), |ui| {
                theme::card()
                    .show(ui, |ui| {
                        ui.set_width(ui.available_width());
                        ui.set_min_height(190.0);
                        crate::script::label(ui, theme::display(title).size(20.0));
                        crate::script::label(ui, muted(text).size(14.5));
                        ui.add_space(8.0);
                        ui.add(button).clicked()
                    })
                    .inner
            })
            .inner
        };
        let first = |ui: &mut egui::Ui| {
            card(
                ui,
                tr("Start from the first lesson"),
                tr("The course takes you from your very first words, one lesson a day."),
                theme::secondary(tr("Start from the first lesson")),
            )
        };
        let find = |ui: &mut egui::Ui| {
            card(
                ui,
                tr("Find your level"),
                tr("About ten minutes of reading, listening, writing and speaking. It starts in the middle, moves up or down with your answers, and you start at the lesson that fits."),
                theme::primary(tr("Find your level")),
            )
        };
        let (mut a, mut b) = (false, false);
        if ui.available_width() >= 600.0 {
            ui.columns(2, |cols| {
                a = first(&mut cols[0]);
                b = find(&mut cols[1]);
            });
        } else {
            a = first(ui);
            b = find(ui);
        }
        let ids: Vec<String> = self.stages_of(&st.lang).iter().map(|&i| self.courses[i].id.clone()).collect();
        let placed = self
            .saved
            .lessons
            .iter()
            .filter(|(k, p)| p.placed.is_some() && k.split_once('#').is_some_and(|(c, _)| ids.iter().any(|i| i == c)))
            .count();
        if placed > 0 {
            ui.add_space(6.0);
            crate::script::label(ui, muted(trf("Lessons skipped by your last level test: {0}. Choosing the first lesson takes them back; what you studied stays.", &[&placed])).size(13.5));
        }
        if a {
            act = Act::First(None);
        }
        if b {
            act = Act::Find;
        }
        act
    }

    /// One question, with the level and how far it is.
    fn level_question(&mut self, ui: &mut egui::Ui, st: &mut LevelState) -> Act {
        let base = self.base();
        let lang = st.lang.clone();
        let Some(test) = st.test.as_ref() else { return Act::None };
        let Some(q) = test.current().cloned() else { return Act::None };
        let (k, n) = test.progress();
        let at = (test.level, test.at);
        let levels = test.levels.clone();
        let results = test.result.clone();
        let mut act = Act::None;
        // Speech recognition comes on its own while the first questions are
        // asked; a failed download is not retried here (the Say question offers it).
        if !test.off.contains(&Skill::Speaking) && !speech::available(&lang) && speech::status().is_empty() {
            speech::prepare(ui.ctx());
        }

        ui.horizontal(|ui| {
            crate::script::label(ui, theme::display(tr("Find your level")).size(if theme::phone() { 19.0 } else { 24.0 }));
            ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                if ui.add(theme::ghost(tr("Stop the test"))).clicked() {
                    act = Act::Stop;
                }
            });
        });
        theme::flow(ui, |ui| {
            for (i, l) in levels.iter().enumerate() {
                let color = match results[i] {
                    Some(true) => GOOD(),
                    _ if i == at.0 => l.color(),
                    _ => LINE(),
                };
                theme::badge(ui, l.name(), color);
            }
            crate::script::label(ui, muted(trf("Level {0} · {1} · question {2} of {3}", &[&levels[at.0].name(), &q.skill.name(), &k, &n])));
        });
        theme::bar(ui, (k - 1) as f32 / n.max(1) as f32, ui.available_width(), theme::mark(levels[at.0].color()));
        ui.add_space(10.0);

        // Listening needs a voice and a player; without them it can only be skipped.
        let no_sound = q.skill == Skill::Listening && !(Player::available() && self.voices.ready(&lang));
        // Speaking needs recognition: while it downloads, the question waits or is skipped.
        let no_speech = matches!(q.kind, Kind::Say(_)) && !speech::available(&lang);
        let mut score = None;
        theme::card().inner_margin(22).show(ui, |ui| {
            ui.set_width(ui.available_width());
            let heard = match &q.kind {
                Kind::Dictation(item) => Some((tr("Listen, then write what you hear."), &item.plain())),
                Kind::Choice { text, .. } if q.skill == Skill::Listening => Some((tr("Listen, then choose what it means."), text)),
                _ => None,
            };
            if let Some((ask, text)) = heard {
                crate::script::label(ui, medium(ask).size(17.0));
                if !Player::available() {
                    crate::script::label(ui, RichText::new(tr("No player found: install mpv to hear audio")).color(BAD()));
                } else if !self.voices.ready(&lang) {
                    crate::script::label(ui, muted(tr("The listening questions need the voice of this language.")).size(14.5));
                    self.get_voice(ui, &lang);
                } else {
                    if st.played != Some(at) {
                        st.played = Some(at);
                        self.play_seq("level-test", &lang, vec![text.clone()], 0, true);
                    }
                    let playing = self.current("level-test").is_some();
                    ui.horizontal(|ui| {
                        let glyph = if playing { theme::Icon::Speaker } else { theme::Icon::Play };
                        if theme::round_button(ui, glyph, 46.0, ACCENT()).on_hover_text(tr("Listen again")).clicked() {
                            self.play_seq("level-test", &lang, vec![text.clone()], 0, true);
                        }
                        crate::script::label(ui, muted(if playing { tr("listen…") } else { tr("Listen again") }));
                    });
                }
                if no_sound && ui.add(theme::secondary(tr("Skip the listening questions"))).clicked() {
                    act = Act::Skip(Skill::Listening);
                }
            }
            match &q.kind {
                Kind::Choice { text, options, answer } => {
                    if q.skill != Skill::Listening {
                        crate::script::label(ui, medium(tr("What does it mean?")).size(17.0));
                        crate::script::label(ui, RichText::new(text).size(22.0));
                    }
                    if !no_sound {
                        ui.add_space(8.0);
                        for (i, o) in options.iter().enumerate() {
                            let on = st.choice == Some(i);
                            let b = egui::Button::new(RichText::new(o).size(16.0).color(INK()))
                                .wrap()
                                .corner_radius(4)
                                .min_size(egui::vec2(ui.available_width(), 44.0));
                            // Only the chosen answer is fixed; the others keep the hover step.
                            let b = if on { b.fill(ACCENT_SOFT()).stroke(egui::Stroke::new(2.0, ACCENT())) } else { b };
                            if ui.add(b).clicked() {
                                st.choice = Some(i);
                            }
                        }
                        score = st.choice.map(|c| if c == *answer { 1.0 } else { 0.0 });
                    }
                }
                Kind::Dictation(item) => {
                    if !no_sound {
                        if st.typed.len() != 1 {
                            st.typed = vec![String::new()];
                        }
                        ui.add_space(8.0);
                        crate::keyboard::bar(ui, &lang);
                        let w = ui.available_width();
                        crate::keyboard::field(ui, &lang, &mut st.typed[0], "dictation", |t| {
                            egui::TextEdit::singleline(t)
                                .desired_width(w)
                                .font(egui::FontId::proportional(18.0))
                                .margin(egui::Margin::symmetric(8, 4))
                        });
                        if !st.typed[0].trim().is_empty() {
                            score = Some(dictation_score(&st.typed[0], item));
                        }
                    }
                }
                Kind::Blank(item) => {
                    crate::script::label(ui, medium(tr("Write the missing words.")).size(17.0));
                    crate::script::label(ui, muted(clean(item.tr(&base))).size(15.5));
                    let blanks = item.blanks().len();
                    if st.typed.len() != blanks {
                        st.typed = vec![String::new(); blanks];
                    }
                    crate::keyboard::bar(ui, &lang);
                    crate::script::wrapped(ui, crate::script::rtl(&item.plain()), |ui| {
                        let mut b = 0;
                        for (text, blank) in item.parts() {
                            if !blank {
                                crate::script::label(ui, RichText::new(crate::script::shown(&text)).size(19.0));
                                continue;
                            }
                            let dots = crate::practice::dots(&text);
                            let width = crate::practice::field_width(ui, &text);
                            crate::script::room(ui, width + 16.0);
                            crate::keyboard::field(ui, &lang, &mut st.typed[b], ("blank", b), |t| {
                                egui::TextEdit::singleline(t)
                                    .hint_text(dots)
                                    .desired_width(width)
                                    .font(egui::FontId::proportional(18.0))
                                    .margin(egui::Margin::symmetric(8, 4))
                            });
                            b += 1;
                        }
                    });
                    if st.typed.iter().any(|t| !t.trim().is_empty()) {
                        score = Some(blank_score(item, &st.typed));
                    }
                }
                Kind::Say(item) => {
                    crate::script::label(ui, medium(tr("Say the sentence aloud.")).size(17.0));
                    crate::script::label(ui, RichText::new(item.shown()).size(22.0));
                    crate::script::label(ui, muted(clean(item.tr(&base))).size(15.0));
                    ui.add_space(6.0);
                    // The Record button draws the heard words itself.
                    if let Some(a) = speech::check_button(ui, &lang, &item.plain()) {
                        st.attempt = Some(a);
                    }
                    if no_speech && ui.add(theme::secondary(tr("Skip the speaking questions"))).clicked() {
                        act = Act::Skip(Skill::Speaking);
                    }
                    if let Some(a) = &st.attempt {
                        score = Some(a.score);
                    }
                }
            }
        });
        ui.add_space(10.0);
        if !no_sound && !no_speech {
            ui.horizontal(|ui| {
                // A question not known counts as wrong.
                if ui.add(theme::ghost(tr("I don't know"))).clicked() {
                    act = Act::Answer(0.0);
                }
                ui.with_layout(egui::Layout::right_to_left(egui::Align::Center), |ui| {
                    if ui.add_enabled(score.is_some(), theme::big_primary(tr("Next"))).clicked() {
                        act = Act::Answer(score.unwrap_or(0.0));
                    }
                });
            });
        }
        act
    }

    /// The level found, skill by skill, and the lesson to start at.
    fn level_result(&mut self, ui: &mut egui::Ui, st: &LevelState) -> Act {
        let base = self.base();
        let Some(test) = st.test.as_ref() else { return Act::None };
        let level = test.reached();
        let start = test.start(&self.level_bands(&st.lang)).and_then(|b| self.band_start(b));
        let mut act = Act::None;
        crate::script::label(ui, theme::display(tr("Find your level")).size(24.0));
        ui.add_space(6.0);
        theme::card().inner_margin(22).show(ui, |ui| {
            ui.set_width(ui.available_width());
            crate::script::label(ui, caps(tr("Your level")));
            theme::flow(ui, |ui| match level {
                Some(l) => {
                    theme::badge(ui, l.name(), l.color());
                    crate::script::label(ui, theme::display(l.describe()).size(24.0));
                }
                None => {
                    crate::script::label(ui, theme::display(tr("A fresh start: the first lesson is the right one")).size(22.0));
                }
            });
            ui.add_space(6.0);
            let skills: Vec<String> = Skill::ALL
                .iter()
                .filter_map(|&s| Some(format!("{} {:.0}%", s.name(), test.skill_score(s)? * 100.0)))
                .collect();
            crate::script::label(ui, medium(skills.join("   ·   ")).size(16.0));
            if let Some(s) = test.weakest() {
                crate::script::label(ui, muted(advice(s)).size(14.5));
            }
            if test.off.contains(&Skill::Speaking) && speech::supported(&st.lang) {
                crate::script::label(ui, muted(tr("The speaking questions were skipped: they do not count.")).size(13.5));
            }
            if test.off.contains(&Skill::Listening) {
                crate::script::label(ui, muted(tr("The listening questions were skipped: they do not count.")).size(13.5));
            }
            ui.add_space(10.0);
            if let Some((ci, li)) = start {
                let l = &self.courses[ci].lessons[li];
                crate::script::label(ui, caps(tr("You start at")));
                theme::flow(ui, |ui| {
                    theme::badge(ui, l.level.name(), l.level.color());
                    crate::script::label(ui, theme::display(format!("{} · {}", self.course_label(ci), trf("Lesson {0}", &[&l.number]))).size(18.0));
                });
                crate::script::label(ui, medium(format!("{} · {}", l.title, l.title_in(&base))));
                if li > 0 || self.level_courses(&st.lang).first() != Some(&ci) {
                    crate::script::label(ui, 
                        muted(tr("The lessons before it are marked as skipped, not as studied: they never come back in the active wave or in the reviews, and you can still open them. Taking the test again, or choosing the first lesson, takes the marks off."))
                            .size(13.5),
                    );
                }
            }
        });
        ui.add_space(10.0);
        ui.horizontal_wrapped(|ui| {
            if let Some((ci, li)) = start
                && ui.add(theme::big_primary(tr("Start here"))).clicked()
            {
                act = Act::Start(ci, li, level);
            }
            if level.is_some() && ui.add(theme::secondary(tr("Start from the first lesson instead"))).clicked() {
                act = Act::First(level);
            }
        });
        act
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::model::Stage;

    /// A built-in course of `stage` whose lessons `numbers` each have four
    /// dialogue lines and two exercise 2 sentences, with Italian translations.
    fn course(stage: Stage, numbers: std::ops::RangeInclusive<u32>) -> Course {
        let lessons = numbers
            .map(|n| Lesson {
                number: n,
                level: Level::ALL.into_iter().find(|&l| stage.plan(l).is_some_and(|(a, b)| (a..=b).contains(&n))).unwrap(),
                revision: n % 7 == 0,
                dialogue: (0..4)
                    .map(|k| Item {
                        text: format!("Line {k} of lesson {n} in {}", stage.code()),
                        tr: [("it".to_string(), format!("Riga {k} della lezione {n}{} (alla lettera)", "!".repeat(k)))].into(),
                        ..Default::default()
                    })
                    .collect(),
                ex2: (0..2)
                    .map(|k| Item {
                        text: format!("The [answer] {k} of lesson {n}."),
                        tr: [("it".to_string(), "La risposta.".to_string())].into(),
                        ..Default::default()
                    })
                    .collect(),
                ..Default::default()
            })
            .collect();
        Course {
            id: stage.course_id("xx"),
            lang: "xx".into(),
            stage: Some(stage),
            lessons,
            builtin: true,
            ..Default::default()
        }
    }

    #[test]
    fn levels_map_to_lessons() {
        let all = vec![
            course(Stage::Foundation, 1..=100),
            course(Stage::Perfectionnement, 1..=70),
            course(Stage::Mastery, 1..=30),
        ];
        let b = bands(&all, &[0, 1, 2]);
        let got: Vec<(Level, usize, u32, u32)> = b.iter().map(|b| (b.level, b.course, b.from, b.to)).collect();
        use Level::*;
        assert_eq!(
            got,
            vec![
                (A1, 0, 1, 25),
                (A2, 0, 26, 50),
                (B1, 0, 51, 75),
                (B2, 0, 76, 100),
                (B2, 1, 1, 45),
                (C1, 1, 46, 70),
                (C1, 2, 1, 25),
                (C2, 2, 26, 100),
            ]
        );
        let start = |passed| start_band(&b, passed).map(|b| (b.course, b.from));
        assert_eq!(start(None), Some((0, 1)), "nothing passed: lesson 1");
        assert_eq!(start(Some(A2)), Some((0, 51)));
        assert_eq!(start(Some(B2)), Some((1, 46)), "B2 passed: Perfectionnement 46");
        assert_eq!(start(Some(C1)), Some((2, 26)), "C1 passed: Mastery 26");
        assert_eq!(start(Some(C2)), Some((2, 26)), "the top: the last band");
        // A language with only Foundation: past B2 there is nowhere higher.
        let one = bands(&all, &[0]);
        assert_eq!(start_band(&one, Some(B2)).map(|b| b.from), Some(76));
        // A course whose lessons stop at 60 has no B2 band; one with none, no band.
        let short = vec![course(Stage::Foundation, 1..=60), Course::default()];
        assert_eq!(bands(&short, &[0, 1]).last().map(|b| (b.level, b.from)), Some((B1, 51)));
    }

    /// The indices of a language's built-in courses written for `base`, in stage order.
    fn courses_of(all: &[Course], lang: &str, base: &str) -> Vec<usize> {
        let mut of: Vec<usize> = (0..all.len()).filter(|&i| all[i].lang == lang && all[i].speaks(base) && !all[i].lessons.is_empty()).collect();
        of.sort_by_key(|&i| all[i].stage.map(|s| s as u8));
        of
    }

    #[test]
    fn test_walks_from_the_middle_to_the_boundary() {
        use Level::*;
        let all = vec![course(Stage::Foundation, 1..=100)];
        let b = bands(&all, &[0]);
        let t = Test::new(&all, &b, "it", 7, false);
        assert_eq!(t.levels, vec![A1, A2, B1, B2]);
        assert_eq!(t.levels[t.level], A2, "the middle of four");
        assert_eq!(t.progress(), (1, 12));
        // The skills take turns; every question comes from its level's lessons, none from a revision lesson.
        let skills: Vec<Skill> = t.questions[1].iter().take(6).map(|q| q.skill).collect();
        assert_eq!(skills, [Skill::Reading, Skill::Listening, Skill::Writing].repeat(2));
        for q in t.questions[1].iter().chain(&t.questions[2]) {
            let text = match &q.kind {
                Kind::Choice { text, options, answer } => {
                    assert_eq!(options.len(), 4);
                    assert!(!options[*answer].contains('('), "the literal sense is left out");
                    text.clone()
                }
                Kind::Blank(it) | Kind::Say(it) | Kind::Dictation(it) => it.plain(),
            };
            let n: u32 = text.split_whitespace().find_map(|w| w.trim_end_matches('.').parse().ok().filter(|n| *n > 3)).unwrap();
            assert_eq!(q.from, (0, n));
            assert!((26..=75).contains(&n) && n % 7 != 0, "{text}");
            // Below B1 listening is a choice, from B1 a dictation.
            if q.skill == Skill::Listening {
                assert_eq!(matches!(q.kind, Kind::Dictation(_)), n > 50, "{text}");
            }
        }

        // All right: A2, B1, B2 each decided after 9 of 12, and B2 is the top.
        let mut t = Test::new(&all, &b, "it", 7, false);
        while t.current().is_some() {
            t.answer(1.0);
        }
        assert_eq!((t.reached(), t.asked()), (Some(B2), 27));
        assert_eq!(t.start(&b).map(|b| b.from), Some(76), "the top: the last band");
        // Nothing known: A2 then A1 fail after 4 each.
        let mut t = Test::new(&all, &b, "it", 7, false);
        while t.current().is_some() {
            t.answer(0.0);
        }
        assert_eq!((t.reached(), t.asked()), (None, 8));
        assert_eq!(t.start(&b).map(|b| b.from), Some(1));

        // A2 right, B1 at two out of three (67%): B1 starts a third in, at a week's start.
        let near = |pattern: &dyn Fn(usize) -> f32| {
            let mut t = Test::new(&all, &b, "it", 3, false);
            while t.current().is_some() {
                let s = if t.level == 1 { 1.0 } else { pattern(t.at) };
                t.answer(s);
            }
            (t.reached(), t.start(&b).map(|b| b.from))
        };
        assert_eq!(near(&|at| if at % 3 == 2 { 0.0 } else { 1.0 }), (Some(A2), Some(57)));
        assert_eq!(near(&|_| 0.0), (Some(A2), Some(51)), "far from passing: the band's start");

        // Without a voice, listening is left out and the rest decides.
        let mut t = Test::new(&all, &b, "it", 9, false);
        t.turn_off(Skill::Listening);
        for _ in 0..6 {
            assert_ne!(t.current().map(|q| q.skill), Some(Skill::Listening));
            t.answer(1.0);
        }
        assert_eq!(t.levels[t.level], B1, "6 of 8 counted: A2 passed");
        assert_eq!(t.skill_score(Skill::Listening), None);
        while t.current().is_some() {
            t.answer(if t.current().unwrap().skill == Skill::Reading { 1.0 } else { 0.0 });
        }
        assert_eq!(t.reached(), Some(A2));
        assert_eq!(t.weakest(), Some(Skill::Writing));
    }

    #[test]
    fn wrong_options_share_words_with_the_answer() {
        let it = Item::default();
        let lines: Vec<Line> = [
            "Il gatto dorme sul divano.",
            "Il gatto mangia.",
            "Il cane dorme sul letto.",
            "Buongiorno a tutti.",
            "Che ore sono adesso?",
            "il gatto dorme sul divano",
            "Domani piove molto.",
        ]
        .iter()
        .map(|t| (&it, t.to_string(), (0, 1), words(t)))
        .collect();
        let Some(Kind::Choice { options, answer, .. }) = choice(&lines, 0, &mut Rng(5)) else { panic!() };
        assert_eq!(options[answer], "Il gatto dorme sul divano.");
        let mut others: Vec<&str> = options.iter().map(String::as_str).filter(|o| *o != options[answer]).collect();
        others.sort();
        assert_eq!(others, ["Che ore sono adesso?", "Il cane dorme sul letto.", "Il gatto mangia."], "the same line differently written is left out");
    }

    /// A learner who knows Foundation up to lesson N (or everything) answers
    /// what comes from those lessons and says "I don't know" to the rest.
    #[test]
    fn placement_lands_where_the_learner_is() {
        let (all, _) = crate::store::builtin_courses();
        for (lang, base) in [("en", "it"), ("es", "en")] {
            let b = bands(&all, &courses_of(&all, lang, base));
            assert_eq!((b[0].level, b[b.len() - 1].level), (Level::A1, Level::C2), "{lang}: full courses");
            let foundation = b[0].course;
            for knows in [Some(10), Some(40), Some(60), Some(90), None] {
                let mut seen = Vec::new();
                for seed in 1..=12 {
                    let mut t = Test::new(&all, &b, base, seed, false);
                    while let Some(q) = t.current() {
                        let (c, n) = q.from;
                        t.answer(if knows.is_none_or(|k| c == foundation && n <= k) { 1.0 } else { 0.0 });
                    }
                    let at = t.start(&b).unwrap();
                    let got = b.iter().position(|x| (x.course, x.level) == (at.course, at.level)).unwrap();
                    let home = match knows {
                        Some(k) => b.iter().position(|x| x.course == foundation && (x.from..=x.to).contains(&k)).unwrap(),
                        None => b.len() - 1,
                    };
                    assert!(got == home || (knows.is_some() && got == home + 1), "{lang} knows {knows:?}: placed at {at:?}");
                    seen.push((at.course == foundation, at.from, t.asked()));
                }
                seen.sort();
                seen.dedup();
                eprintln!("{lang}/{base} knows {knows:?}: (Foundation?, lesson, answers) {seen:?}");
            }
        }
    }

    #[test]
    fn a_test_never_asks_more_than_most() {
        let (all, _) = crate::store::builtin_courses();
        let b = bands(&all, &courses_of(&all, "es", "en"));
        let mut rng = Rng(99);
        let mut most = 0;
        for seed in 1..=60 {
            for speaking in [false, true] {
                let mut t = Test::new(&all, &b, "en", seed, speaking);
                // Learners right from never to always, borderline ones included.
                let right = rng.below(11);
                while t.current().is_some() {
                    t.answer(if rng.below(10) < right { 1.0 } else { 0.5 * rng.below(2) as f32 });
                }
                assert!(t.done && t.asked() <= MOST, "{} answers", t.asked());
                most = most.max(t.asked());
            }
        }
        eprintln!("most answers asked: {most}");
    }

    #[test]
    fn placing_starts_the_learner_without_inventing_history() {
        // SAFETY: the only other reader of this variable is in ignored tests.
        unsafe { std::env::set_var("MAREA_HOME", std::env::temp_dir().join("marea-test-home")) };
        let mut app = App::new(&egui::Context::default(), None, None);
        app.saved = crate::store::Saved {
            base: "en".into(),
            ..Default::default()
        };
        let ci = app.course_index("core-es").unwrap();
        let key = |app: &App, c: usize, n: u32| app.courses[c].lesson_key(n);
        assert!(app.offer_placement(ci), "a new language offers the choice");
        let bands = app.level_bands("es");

        // Passed B2: Perfectionnement 46, everything before it placed.
        let (pc, pli) = app.band_start(start_band(&bands, Some(Level::B2)).unwrap()).unwrap();
        assert_eq!((app.courses[pc].id.as_str(), app.courses[pc].lessons[pli].number), ("core-es-perfectionnement", 46));
        app.place_at(pc, pli, Some(Level::B2));
        assert_eq!(app.saved.active_course, "core-es-perfectionnement");
        assert_eq!(app.next_lesson(pc), Some(pli));
        assert_eq!(app.next_lesson(ci), None, "Foundation is behind the learner");
        assert!(app.saved.is_passed(&key(&app, ci, 100)) && !app.saved.is_done(&key(&app, ci, 100)));
        assert!(app.wave2_pending(pc).is_empty() && app.wave2_left(pc) == 0, "no active wave for skipped lessons");
        assert!(!app.offer_placement(ci));

        // Taken again, passed A2: Foundation 51; Perfectionnement is free again.
        let (sc, li) = app.band_start(start_band(&bands, Some(Level::A2)).unwrap()).unwrap();
        assert_eq!((sc, app.courses[sc].lessons[li].number), (ci, 51));
        app.place_at(sc, li, Some(Level::A2));
        assert_eq!(app.next_lesson(ci), Some(li));
        assert_eq!(app.next_lesson(pc), Some(0));
        assert_eq!(app.done_count(ci), 0, "nothing counts as studied");
        assert!(app.saved.lessons.values().all(|p| p.completed.is_none() && p.wave2.is_none() && p.times == 0));
        assert_eq!(app.saved.level_tests["es"].start.as_deref(), Some("core-es#51"));

        // Lessons 51–100 studied: only they come back in the active wave.
        for n in 51..=100 {
            let k = key(&app, ci, n);
            app.saved.lessons.entry(k).or_default().completed = Some("2026-01-01".into());
        }
        let due = app.wave2_due(ci);
        assert!(!due.is_empty() && due.iter().all(|&i| app.courses[ci].lessons[i].number >= 51), "{due:?}");
        // Lesson 51's partner, lesson 2, was skipped: another studied one comes instead.
        assert!(app.wave2_for(ci, li).is_some_and(|(c, w)| c == ci && app.courses[ci].lessons[w].number > 51));
        assert!(app.wave2_open(ci).iter().all(|&i| app.courses[ci].lessons[i].number >= 51));

        // The first lesson instead: the marks come off, what was studied stays.
        app.unplace("es");
        assert_eq!(app.next_lesson(ci), Some(0));
        assert_eq!(app.done_count(ci), 50);
        assert!(app.saved.lessons.values().all(|p| p.placed.is_none()));
    }

    /// Every screen of the test is drawn once, off screen: the choice, each
    /// question, the result.
    #[test]
    fn test_screens_draw() {
        // SAFETY: the only other reader of this variable is in ignored tests.
        unsafe { std::env::set_var("MAREA_HOME", std::env::temp_dir().join("marea-test-home")) };
        let ctx = egui::Context::default();
        theme::setup(&ctx);
        let mut app = App::new(&ctx, None, None);
        app.saved = crate::store::Saved {
            base: "en".into(),
            ..Default::default()
        };
        let draw = |app: &mut App| {
            ctx.run_ui(Default::default(), |ui| app.placement_screen(ui)).textures_delta.clear();
        };
        app.open_placement("es");
        draw(&mut app);
        app.start_level_test();
        let mut asked = 0;
        while app.placement.as_ref().and_then(|s| s.test.as_ref()).is_some_and(|t| !t.done) {
            draw(&mut app);
            let t = app.placement.as_mut().and_then(|s| s.test.as_mut()).unwrap();
            t.answer(if t.levels[t.level] < Level::B1 { 1.0 } else { 0.0 });
            asked += 1;
        }
        draw(&mut app);
        // B1 failed after 4, A2 passed after 9, with or without speaking
        assert_eq!(asked, 13);
        assert!(app.placement.is_some(), "the result waits for the learner's choice");
        app.stop_audio();
    }

    #[test]
    fn written_answers_need_their_accents() {
        let it = Item {
            text: "Está [aquí] [mismo].".into(),
            ..Default::default()
        };
        let s = |a: &str, b: &str| blank_score(&it, &[a.to_string(), b.to_string()]);
        assert_eq!(s(" Aquí ", "mismo."), 1.0);
        assert_eq!(s("aqui", "mismo"), 0.75, "a missing accent is half right");
        assert_eq!(s("alli", ""), 0.0);
        let phrase = Item { text: "[Está aquí mismo], Ana.".into(), ..Default::default() };
        let p = |typed: &str| blank_score(&phrase, &[typed.to_string()]);
        assert_eq!((p("está aquí mismo"), p("esta aquí mismo"), p("está aquí"), p("está allí mismo")), (1.0, 2.5 / 3.0, 2.0 / 3.0, 2.0 / 3.0), "by the word");
        let d = |typed: &str| dictation_score(typed, &Item { text: "Está aquí mismo.".into(), ..Default::default() });
        assert_eq!((d("está aquí mismo"), d("Esta aqui mismo."), d("Está aquí")), (1.0, 0.5, 0.5 * 2.0 / 3.0));
        assert_eq!(clean("Ecco a lei (qui lei è). Una [bella] tazza ."), "Ecco a lei. Una bella tazza.");
    }
}
