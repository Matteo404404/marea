//! Every screen drawn off screen, at several window sizes and in each
//! interface language, with the longest texts of the courses, and its texts
//! looked at: no word broken in the middle, no column a few letters wide, no
//! text past the edge or over another one.
//!
//! The interface's language and colours are one per process, so each part runs
//! in a process of its own (`part`, started by `every_screen_fits`).

use std::collections::BTreeSet;

use eframe::App as _;
use eframe::egui::{self, Pos2, Rect, Shape, vec2};

use crate::app::{App, Screen};
use crate::model::{Item, Level};
use crate::placement::{Kind, Question, Skill};
use crate::practice::is_cjk;
use crate::speech;

/// A phone (the web version), then a window below the size the app opens at: a
/// tile of half a screen, a third.
const PARTS: [&str; 13] = ["it:360", "it:390", "es:360", "en:360", "it:640", "it:760", "it:900", "it:1280", "it:1920", "es:640", "es:1280", "en:640", "en:1280"];

struct Text {
    clip: Rect,
    /// One rectangle and text per row.
    rows: Vec<(Rect, String)>,
    broken: Option<String>,
}

fn texts(shape: &Shape, clip: Rect, out: &mut Vec<Text>) {
    match shape {
        Shape::Vec(v) => v.iter().for_each(|s| texts(s, clip, out)),
        Shape::Text(t) if t.angle == 0.0 => {
            let rows: Vec<(Rect, String)> = t
                .galley
                .rows
                .iter()
                .map(|r| {
                    let text: String = r.glyphs.iter().map(|g| g.chr).collect();
                    // From its first letter to its last: a row that goes on after other words starts with their room.
                    let ends = r.glyphs.first().zip(r.glyphs.iter().rfind(|g| !g.chr.is_whitespace())).map_or((0.0, 0.0), |(a, z)| (a.pos.x, z.pos.x + z.advance_width));
                    let rect = Rect::from_x_y_ranges(ends.0..=ends.1, 0.0..=r.size.y).translate(r.pos.to_vec2() + t.pos.to_vec2());
                    (rect, text)
                })
                .collect();
            let word = |c: Option<char>| c.is_some_and(|c| c.is_alphanumeric() && !is_cjk(c));
            let broken = t.galley.rows.windows(2).zip(rows.windows(2)).find_map(|(r, s)| {
                (!r[0].ends_with_newline && word(s[0].1.chars().last()) && word(s[1].1.chars().next())).then(|| format!("{}|{}", s[0].1, s[1].1))
            });
            out.push(Text { clip, rows, broken });
        }
        _ => {}
    }
}

/// What is wrong with the texts of one frame; `over`: a window or a menu lies over the page.
fn faults(out: &egui::FullOutput, over: bool) -> BTreeSet<String> {
    let mut all = Vec::new();
    for s in &out.shapes {
        texts(&s.shape, s.clip_rect, &mut all);
    }
    let short = |s: &str| s.chars().take(60).collect::<String>();
    let mut bad = BTreeSet::new();
    for t in &all {
        let seen = |r: &Rect| r.bottom() > t.clip.top() + 1.0 && r.top() < t.clip.bottom() - 1.0;
        if !t.rows.iter().any(|(r, _)| seen(r)) {
            continue;
        }
        if let Some(b) = &t.broken {
            bad.insert(format!("word broken: {}", short(b)));
        }
        let wide = t.rows.iter().map(|(r, _)| r.width()).fold(0.0, f32::max);
        let whole = || t.rows.iter().map(|(_, s)| s.as_str()).collect::<Vec<_>>().join("/");
        if t.rows.len() >= 5 && wide < 40.0 {
            bad.insert(format!("column {wide:.0} wide, {} rows: {}", t.rows.len(), short(&whole())));
        }
        for (r, s) in t.rows.iter().filter(|(r, s)| seen(r) && !s.trim().is_empty()) {
            if r.right() > t.clip.right() + 1.5 || r.left() < t.clip.left() - 1.5 {
                bad.insert(format!("cut at the edge ({:.0}..{:.0} in {:.0}..{:.0}): {}", r.left(), r.right(), t.clip.left(), t.clip.right(), short(s)));
            }
        }
    }
    if over {
        return bad;
    }
    let rows: Vec<(Rect, &str)> = all
        .iter()
        .flat_map(|t| t.rows.iter().map(|(r, s)| (r.intersect(t.clip), s.as_str())))
        .filter(|(r, s)| r.is_positive() && !s.trim().is_empty())
        .collect();
    let mut order: Vec<usize> = (0..rows.len()).collect();
    order.sort_by(|&a, &b| rows[a].0.top().total_cmp(&rows[b].0.top()));
    for (k, &i) in order.iter().enumerate() {
        for &j in &order[k + 1..] {
            if rows[j].0.top() > rows[i].0.bottom() {
                break;
            }
            let both = rows[i].0.intersect(rows[j].0);
            let least = rows[i].0.area().min(rows[j].0.area());
            if both.is_positive() && both.area() > 0.25 * least {
                bad.insert(format!("one over the other: {} / {}", short(rows[i].1), short(rows[j].1)));
            }
        }
    }
    bad
}

struct Look {
    app: App,
    ctx: egui::Context,
    width: f32,
    found: Vec<String>,
    frames: usize,
}

impl Look {
    /// The screen as it is, in a window tall enough to show it all; a lesson
    /// and a window, which fit themselves to the height, in a small one too.
    fn at(&mut self, what: &str) {
        let over = self.app.key_open || self.app.switcher_open;
        let heights: &[f32] = if over || self.app.screen == Screen::Study { &[600.0, 9000.0] } else { &[9000.0] };
        for &height in heights {
            let mut last = None;
            for _ in 0..3 {
                let input = egui::RawInput {
                    screen_rect: Some(Rect::from_min_size(Pos2::ZERO, vec2(self.width, height))),
                    time: Some(self.frames as f64 / 4.0),
                    ..Default::default()
                };
                self.app.toast = None;
                let mut frame = eframe::Frame::_new_kittest();
                let mut out = self.ctx.run_ui(input, |ui| self.app.ui(ui, &mut frame));
                out.textures_delta.clear();
                last = Some(out);
                self.frames += 1;
            }
            for f in faults(&last.unwrap(), over) {
                self.found.push(format!("{}x{height} {what}: {f}", self.width));
            }
        }
    }

    fn study(&mut self, ci: usize, li: usize) {
        self.app.start_session(ci, li);
        let steps = self.app.session.as_ref().unwrap().steps.clone();
        for (i, step) in steps.iter().enumerate() {
            let s = self.app.session.as_mut().unwrap();
            s.step = i;
            s.checked = false;
            let name = format!("{}#{} {step:?}", self.app.courses[ci].id, self.app.courses[ci].lessons[li].number);
            self.at(&name);
            use crate::session::Step;
            if *step == Step::ListenTarget {
                let (lang, lines) = (self.app.courses[ci].lang.clone(), self.app.courses[ci].lessons[li].dialogue.clone());
                self.app.pretend_playing("dlg", &lang, &lines);
                self.at(&format!("{name}, playing"));
                self.app.stop_audio();
            }
            if !matches!(step, Step::Ex1 | Step::Ex2 | Step::Tasks | Step::SecondWave | Step::FinalListen) {
                continue;
            }
            let s = self.app.session.as_mut().unwrap();
            s.checked = true;
            s.shown.extend(0..40);
            if *step == Step::FinalListen {
                let c = &self.app.courses[ci];
                for i in &c.lessons[li].dialogue {
                    speech::pretend(&c.lang, &i.plain(), Ok(&i.plain()));
                }
            }
            let s = self.app.session.as_mut().unwrap();
            for p in [&mut s.wave, &mut s.tasks] {
                p.shown.extend(0..40);
                p.whole_shown = true;
            }
            self.at(&format!("{name}, answered"));
        }
    }

    /// The level test, each kind of question with the course's longest lines.
    fn level_test(&mut self, lang: &str) {
        self.app.open_placement(lang);
        self.at(&format!("{lang} placement"));
        self.app.start_level_test();
        let Some(ci) = (0..self.app.courses.len()).find(|&i| self.app.courses[i].lang == lang && self.app.courses[i].speaks(&self.app.base())) else { return };
        let base = self.app.base();
        let mut lines: Vec<Item> = self.app.courses[ci].lessons.iter().flat_map(|l| l.dialogue.clone()).collect();
        lines.sort_by_key(|i| std::cmp::Reverse(i.plain().chars().count()));
        let mut blanks: Vec<Item> = self.app.courses[ci].lessons.iter().flat_map(|l| l.ex2.clone()).collect();
        blanks.sort_by_key(|i| std::cmp::Reverse(i.plain().chars().count()));
        for item in lines.iter().take(1).chain(lines.last()) {
            let text = item.plain();
            let options = lines.iter().take(4).map(|i| i.tr(&base).to_string()).collect();
            let choice = Kind::Choice { text: text.clone(), options, answer: 0 };
            for (skill, kind) in [
                (Skill::Reading, choice.clone()),
                (Skill::Listening, choice),
                (Skill::Listening, Kind::Dictation(item.clone())),
                (Skill::Writing, Kind::Blank(blanks[0].clone())),
                (Skill::Speaking, Kind::Say(item.clone())),
            ] {
                let test = self.app.placement.as_mut().unwrap().test.as_mut().unwrap();
                test.put(Question { skill, kind: kind.clone(), from: (ci, 1) });
                let name = format!("{lang} level test, {skill:?}, {} letters", text.chars().count());
                self.at(&name);
                if let Kind::Say(_) = kind {
                    // What the microphone heard: all of it, a long wrong sentence, nothing, a failure.
                    let twice = format!("{text} {text}");
                    for heard in [Ok(text.as_str()), Ok(&twice), Ok(""), Err("The microphone cannot be opened: the device is busy with another program")] {
                        speech::pretend(lang, &text, heard);
                        self.at(&format!("{name}, heard {} letters", heard.map_or(0, |h| h.chars().count())));
                    }
                }
            }
        }
        let mut score = 1.0;
        while let Some(t) = self.app.placement.as_mut().and_then(|p| p.test.as_mut()).filter(|t| !t.done) {
            score = if t.levels[t.level] < Level::B2 { 1.0 } else { score * 0.5 };
            t.answer(score);
        }
        self.at(&format!("{lang} level test, result"));
    }
}

/// `MAREA_LAYOUT=<base>:<width>`: that part of `every_screen_fits`.
#[test]
#[ignore]
fn part() {
    let Some((base, width)) = std::env::var("MAREA_LAYOUT").ok().and_then(|v| v.split_once(':').map(|(b, w)| (b.to_string(), w.parse().unwrap()))) else { return };
    let ctx = egui::Context::default();
    crate::theme::setup(&ctx);
    if width < 560.0 {
        crate::theme::touch(&ctx);
    }
    let mut app = App::new(&ctx, None, Some("courses".into()));
    app.saved.base = base.clone();
    app.voices = crate::audio::pretend_voices(&ctx);
    speech::pretend_ready();
    let mut look = Look { app, ctx, width, found: Vec::new(), frames: 0 };
    let courses: Vec<usize> = (0..look.app.courses.len()).filter(|&i| look.app.courses[i].speaks(&base) && !look.app.courses[i].lessons.is_empty()).collect();
    assert!(courses.len() >= 3, "no courses for {base}");

    for (screen, name) in [(Screen::Home, "home"), (Screen::Courses, "courses"), (Screen::Settings, "settings")] {
        look.app.screen = screen;
        look.at(name);
    }
    look.app.new_course_open = true;
    look.app.screen = Screen::Courses;
    look.at("a new course");
    look.app.new_course_open = false;
    look.app.open_editor(None);
    look.at("editor");
    look.app.edit_lesson(0);
    look.at("editor, a lesson");
    look.app.welcome = true;
    look.at("welcome");
    look.app.welcome = false;
    let mut langs = BTreeSet::new();
    for &ci in &courses {
        let c = &look.app.courses[ci];
        let (id, lang) = (c.id.clone(), c.lang.clone());
        let most = |f: &dyn Fn(&crate::model::Lesson) -> usize| (0..c.lessons.len()).max_by_key(|&i| f(&c.lessons[i])).unwrap();
        let lessons: BTreeSet<usize> = [
            most(&|l| l.dialogue.iter().map(|i| i.plain().chars().count()).max().unwrap_or(0)),
            most(&|l| l.title.chars().count() + l.title_in(&base).chars().count()),
            most(&|l| if l.revision { l.number as usize } else { 0 }),
        ]
        .into();
        look.app.saved.active_course = id.clone();
        look.app.screen = Screen::Home;
        look.at(&format!("{id} home"));
        for li in lessons {
            look.study(ci, li);
        }
        look.app.session = None;
        for tab in 0..3 {
            look.app.screen = Screen::Review;
            look.app.review.tab = tab;
            look.at(&format!("{id} review {tab}"));
        }
        for page in 0..7 {
            look.app.screen = Screen::Appendix;
            look.app.appendix_ui.tab = page;
            look.at(&format!("{id} book {page}"));
        }
        if langs.insert(lang.clone()) {
            look.level_test(&lang);
        }
    }
    // Last what lies over the page: the pronunciation guide, then the menu, which stays open.
    look.app.placement = None;
    look.app.screen = Screen::Home;
    for menu in [false, true] {
        (look.app.key_open, look.app.switcher_open) = (!menu, menu);
        for &ci in &courses {
            look.app.saved.active_course = look.app.courses[ci].id.clone();
            look.at(&format!("{} {}", look.app.courses[ci].id, if menu { "course menu" } else { "guide" }));
        }
    }
    for f in &look.found {
        println!("FAULT {f}");
    }
    println!("LOOKED {} frames", look.frames);
}

#[test]
fn every_screen_fits() {
    let home = std::env::temp_dir().join(format!("marea-layout-{}", std::process::id()));
    let next = std::sync::atomic::AtomicUsize::new(0);
    let found = std::sync::Mutex::new(Vec::new());
    let hands = std::thread::available_parallelism().map_or(2, |n| n.get()).clamp(1, 8);
    std::thread::scope(|s| {
        for _ in 0..hands {
            s.spawn(|| {
                while let Some(part) = PARTS.get(next.fetch_add(1, std::sync::atomic::Ordering::Relaxed)) {
                    let out = std::process::Command::new(std::env::current_exe().unwrap())
                        .args(["--ignored", "--exact", "layout::part", "--nocapture"])
                        .env("MAREA_LAYOUT", part)
                        .env("MAREA_HOME", home.join(part.replace(':', "-")))
                        .output()
                        .unwrap();
                    let text = String::from_utf8_lossy(&out.stdout);
                    let mut all = found.lock().unwrap();
                    if !out.status.success() || !text.contains("LOOKED") {
                        all.push(format!("{part} stopped: {}", String::from_utf8_lossy(&out.stderr)));
                    }
                    all.extend(text.lines().filter_map(|l| l.split_once("FAULT ").map(|(_, f)| format!("{part} {f}"))));
                }
            });
        }
    });
    let _ = std::fs::remove_dir_all(&home);
    let found = found.into_inner().unwrap();
    assert!(found.is_empty(), "{} faults:\n{}", found.len(), found.iter().take(60).cloned().collect::<Vec<_>>().join("\n"));
}
