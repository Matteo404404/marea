//! The active side of the method: the active wave (rebuilding an earlier
//! lesson's dialogue and exercise 1 from your own language), Mastery's
//! whole-text recreation, open tasks with model answers, and the forgiving
//! answer check they share.

use std::collections::{HashMap, HashSet};

use eframe::egui::{self, RichText};

use crate::app::App;
use crate::i18n::{in_sentence, tr, trf};
use crate::model::{Item, Stage, lang_name, unstressed};
use crate::theme::{self, ACCENT, ACCENT_SOFT, BAD, GOOD, HIGHLIGHT, WARN, bold, caps, medium, muted};

// ------------------------------------------------------------ checking

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Verdict {
    Right,
    /// Every word is there; only accents or tone marks differ.
    Accents,
    Wrong,
}

#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Word {
    Right,
    Accent,
    Missing,
}

/// A typed answer set against the model sentence.
#[derive(Debug)]
pub struct Comparison {
    pub verdict: Verdict,
    /// The model's words, each marked by what the answer did with it.
    pub words: Vec<(String, Word)>,
    /// Typed words the model does not have.
    pub extra: Vec<String>,
}

/// Lowercase and without accents, tone marks or other diacritics.
pub fn fold(s: &str) -> String {
    const TABLE: &[(&str, &str)] = &[
        ("àáâãäåāăąạảấầẩẫậắằẳẵặǎ", "a"),
        ("èéêëēĕėęěẹẻẽếềểễệ", "e"),
        ("ìíîïĩīĭįıỉịǐ", "i"),
        ("òóôõöøōŏőơọỏốồổỗộớờởỡợǒ", "o"),
        ("ùúûüũūŭůűųưụủứừửữựǔǖǘǚǜ", "u"),
        ("ýÿŷỳỵỷỹ", "y"),
        ("çćĉċč", "c"),
        ("ñńņňŉ", "n"),
        ("śŝşšș", "s"),
        ("źżž", "z"),
        ("đď", "d"),
        ("ğ", "g"),
        ("ł", "l"),
        ("ř", "r"),
        ("ţťț", "t"),
        ("ḥẖ", "h"), // the signs of the Arabic transliteration: "sabah" finds ṣabāḥ
        ("ṣ", "s"),
        ("ḍḏ", "d"),
        ("ṭṯ", "t"),
        ("ẓ", "z"),
        ("ё", "е"),
        ("أإآٱ", "ا"),
        ("ؤ", "و"),
        ("ئى", "ي"),
        ("ة", "ه"),
    ];
    let mut out = String::new();
    for c in s.to_lowercase().chars() {
        match c {
            'ß' => out.push_str("ss"),
            'æ' => out.push_str("ae"),
            'œ' => out.push_str("oe"),
            // Arabic short vowels and other marks written over a letter.
            c if is_mark(c) => {}
            c => match TABLE.iter().find(|(set, _)| set.contains(c)) {
                Some((_, plain)) => out.push_str(plain),
                None => out.push(c),
            },
        }
    }
    out
}

/// A line's length in letters: a Chinese character says what three of them do.
pub fn length(s: &str) -> usize {
    s.chars().filter(|&c| !is_vowel_sign(c)).map(|c| if is_cjk(c) { 3 } else { 1 }).sum()
}

/// For a blank, as in the books: one dot for each missing letter, the words apart and their commas and apostrophes in place.
/// Arabic words follow each other from the right, and egui lays a hint out from the left.
pub fn dots(text: &str) -> String {
    let dot = |c: char| if c.is_alphanumeric() { "·".into() } else if c == ' ' { "   ".into() } else { c.to_string() };
    let dots = text.chars().filter(|&c| !is_mark(c)).map(dot);
    if crate::script::rtl(text) { dots.rev().collect() } else { dots.collect() }
}

/// The field for a blank, its dots where the writing starts.
pub fn blank_field<'a>(typed: &'a mut String, text: &str, width: f32) -> egui::TextEdit<'a> {
    egui::TextEdit::singleline(typed)
        .hint_text(dots(text))
        .horizontal_align(if crate::script::rtl(text) { egui::Align::Max } else { egui::Align::Min })
        .desired_width(width)
        .font(egui::FontId::proportional(18.0))
        .margin(egui::Margin::symmetric(8, 4))
}

/// The width of the field for a blank: room for its letters, never more than
/// the row (a whole sentence then scrolls inside its field).
pub fn field_width(ui: &egui::Ui, text: &str) -> f32 {
    (length(text) as f32 * 12.0 + 34.0).max(70.0).min(ui.max_rect().width() - 20.0)
}

/// A sign over or under an Arabic letter: a short vowel, sukūn, šadda, a small alif.
pub fn is_vowel_sign(c: char) -> bool {
    matches!(c, '\u{064b}'..='\u{065f}' | '\u{0670}')
}

pub fn is_cjk(c: char) -> bool {
    matches!(c, '\u{3400}'..='\u{9fff}' | '\u{f900}'..='\u{faff}')
}

/// A mark written over or under the letter before it (combining accents,
/// Arabic short vowels): part of the word, not a letter of its own.
fn is_mark(c: char) -> bool {
    matches!(c, '\u{0300}'..='\u{036f}') || is_vowel_sign(c)
}

/// Words, without punctuation; Chinese characters one by one.
pub fn tokens(s: &str) -> Vec<String> {
    let mut out = Vec::new();
    let mut word = String::new();
    for c in s.chars() {
        if (c.is_alphanumeric() || is_mark(c)) && !is_cjk(c) {
            word.push(c);
            continue;
        }
        if !word.is_empty() {
            out.push(std::mem::take(&mut word));
        }
        if is_cjk(c) {
            out.push(c.to_string());
        }
    }
    if !word.is_empty() {
        out.push(word);
    }
    out
}

/// Compares word by word, forgiving case and punctuation. Accents count
/// apart, so the learner sees them without being failed for them.
pub fn compare(answer: &str, model: &str) -> Comparison {
    let (a, m) = (tokens(answer), tokens(model));
    let fa: Vec<String> = a.iter().map(|t| fold(t)).collect();
    let fm: Vec<String> = m.iter().map(|t| fold(t)).collect();
    // German typed without the dots: "fuer" for "für" is an accent slip too, like "Strasse" for "Straße".
    let dots: Vec<String> = m.iter().map(|t| fold(&t.to_lowercase().replace('ä', "ae").replace('ö', "oe").replace('ü', "ue"))).collect();
    let same = |i: usize, j: usize| fa[i] == fm[j] || fa[i] == dots[j];
    // Longest common subsequence of the folded words.
    let mut dp = vec![vec![0u16; fm.len() + 1]; fa.len() + 1];
    for i in (0..fa.len()).rev() {
        for j in (0..fm.len()).rev() {
            dp[i][j] = if same(i, j) {
                dp[i + 1][j + 1] + 1
            } else {
                dp[i + 1][j].max(dp[i][j + 1])
            };
        }
    }
    // Arabic vowel marks and Russian stress marks are optional in writing:
    // with or without them is right.
    let bare = |s: &str| unstressed(&s.to_lowercase()).chars().filter(|&c| !is_vowel_sign(c)).collect::<String>();
    let (mut i, mut j) = (0, 0);
    let (mut words, mut extra) = (Vec::new(), Vec::new());
    while i < a.len() || j < m.len() {
        if i < a.len() && j < m.len() && same(i, j) {
            // So are the hamza on its alif, ة for ه and ي for ى, as people type Arabic.
            let w = if bare(&a[i]) == bare(&m[j]) || m[j].chars().any(crate::script::is_arabic) {
                Word::Right
            } else {
                Word::Accent
            };
            words.push((m[j].clone(), w));
            i += 1;
            j += 1;
        } else if j < m.len() && (i == a.len() || dp[i][j + 1] >= dp[i + 1][j]) {
            words.push((m[j].clone(), Word::Missing));
            j += 1;
        } else {
            extra.push(a[i].clone());
            i += 1;
        }
    }
    let verdict = if !extra.is_empty() || words.iter().any(|(_, w)| *w == Word::Missing) {
        Verdict::Wrong
    } else if words.iter().any(|(_, w)| *w == Word::Accent) {
        Verdict::Accents
    } else {
        Verdict::Right
    };
    Comparison { verdict, words, extra }
}

impl Comparison {
    /// The words right, out of how many: a word written for another costs one.
    pub fn score(&self) -> (u32, u32) {
        let missing = self.words.iter().filter(|(_, w)| *w == Word::Missing).count();
        let all = self.words.len();
        (all.saturating_sub(missing.max(self.extra.len())) as u32, all as u32)
    }
}

/// An answer in Latin letters to Chinese that has its pinyin.
fn in_pinyin(answer: &str, text: &str, item: &Item) -> bool {
    text.chars().any(is_cjk) && !answer.chars().any(is_cjk) && !item.pron.is_empty()
}

/// Compares pinyin: spaces and apostrophes do not count (beijing ren,
/// beijingren), nv is nü, ni3 hao3 is ni hao. Tones are not required, but
/// once some are typed a wrong one is shown.
fn compare_pinyin(answer: &str, model: &str) -> Comparison {
    let mut plain = String::new();
    for c in answer.to_lowercase().chars() {
        let tone = matches!(c, '1'..='5') && plain.ends_with(char::is_alphabetic);
        if !tone {
            plain.push(if c == 'v' { 'ü' } else { c });
        }
    }
    let toned = plain != fold(&plain).replace('v', "ü") && plain.chars().any(|c| "āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ".contains(c));
    let letters = |s: &str| tokens(&s.to_lowercase()).concat();
    let mut c = compare(&plain, model);
    if fold(&letters(&plain)) == fold(&letters(model)) {
        let wrong_tone = toned && letters(&plain) != letters(model);
        if !(wrong_tone && c.verdict == Verdict::Accents) {
            let mark = if wrong_tone { Word::Accent } else { Word::Right };
            c.words = tokens(model).into_iter().map(|w| (w, mark)).collect();
            c.extra.clear();
        }
        c.verdict = if wrong_tone { Verdict::Accents } else { Verdict::Right };
    } else if !toned {
        for (_, w) in c.words.iter_mut().filter(|(_, w)| *w == Word::Accent) {
            *w = Word::Right;
        }
    }
    c
}

/// Like `compare`, against the item's sentence; Chinese may be typed in pinyin.
pub fn compare_item(answer: &str, item: &Item) -> Comparison {
    if in_pinyin(answer, &item.text, item) { compare_pinyin(answer, &item.pron) } else { compare(answer, &item.plain()) }
}

/// An answer to blank `k` of an exercise 2 sentence; Chinese may be typed in pinyin.
pub fn compare_blank(answer: &str, item: &Item, k: usize) -> Comparison {
    let text = item.blanks().get(k).cloned().unwrap_or_default();
    match blank_pinyin(item, k).filter(|_| in_pinyin(answer, &text, item)) {
        Some(p) => compare_pinyin(answer, &p),
        None => compare(answer, &text),
    }
}

/// The syllables of a pinyin line: a new one starts at the consonant before a
/// vowel, for the others are kept apart by an apostrophe (Xī'ān).
fn syllables(pron: &str) -> Vec<String> {
    let mut out = Vec::new();
    for word in tokens(pron) {
        let letters: Vec<char> = word.chars().collect();
        let plain: Vec<char> = letters.iter().map(|c| fold(&c.to_string()).chars().next().unwrap_or(*c)).collect();
        let vowel = |i: usize| "aeiou".contains(plain[i]);
        let (mut from, mut seen) = (0, false);
        for i in 0..letters.len() {
            if vowel(i) && (i == 0 || !vowel(i - 1)) {
                if seen {
                    let start = if i >= 2 && plain[i - 1] == 'h' && "zcs".contains(plain[i - 2]) { i - 2 } else { i - 1 };
                    out.push(letters[from..start].iter().collect());
                    from = start;
                }
                seen = true;
            }
        }
        out.push(letters[from..].iter().collect());
    }
    out
}

/// The part of the sentence's pinyin that belongs to blank `k`; None when the
/// line has not one syllable for each character (a number in figures). The 儿
/// of 哪儿 has none of its own: it is the r of nǎr.
fn blank_pinyin(item: &Item, k: usize) -> Option<String> {
    let mut said = syllables(&item.pron).into_iter().peekable();
    let (mut blank, mut last, mut out) = (0, String::new(), String::new());
    for (text, is_blank) in item.parts() {
        for unit in tokens(&text) {
            let own = said.peek().is_some_and(|s| fold(s).starts_with("er"));
            if unit != "儿" || own || !last.ends_with('r') {
                last = said.next()?;
                if is_blank && blank == k {
                    out.push_str(&last);
                }
            }
        }
        blank += is_blank as usize;
    }
    (said.next().is_none() && !out.is_empty()).then_some(out)
}

pub fn show_comparison(ui: &mut egui::Ui, c: &Comparison) {
    let rtl = c.words.iter().any(|(w, _)| crate::script::rtl(w));
    let row = |ui: &mut egui::Ui| {
        ui.spacing_mut().item_spacing.x = 5.0;
        match c.verdict {
            Verdict::Right => {
                theme::icon_label(ui, theme::Icon::Check, medium(tr("Right")), 15.5, GOOD());
                return;
            }
            Verdict::Accents => theme::icon_label(ui, theme::Icon::Check, medium(tr("Right, check the accents:")), 15.5, WARN()),
            Verdict::Wrong => crate::script::label(ui, medium(tr("Compare:")).color(BAD())),
        };
        for (w, mark) in &c.words {
            let t = RichText::new(w).size(16.0);
            crate::script::label(ui, match mark {
                Word::Right => t.color(GOOD()),
                Word::Accent => t.color(WARN()).underline(),
                Word::Missing => t.color(BAD()).underline(),
            });
        }
        if !c.extra.is_empty() {
            crate::script::label(ui, muted(tr("· you added:")));
            for w in &c.extra {
                crate::script::label(ui, RichText::new(w).color(BAD()).strikethrough());
            }
        }
    };
    ui.scope(|ui| crate::script::wrapped(ui, rtl, row)).response.on_hover_text(tr("Green: right · orange: accents differ · red underlined: missing or different · struck: not in the original"));
}

// --------------------------------------------------------------- state

/// What the learner did on one practice screen: typed answers, revealed
/// sentences, ticked self-check criteria.
#[derive(Default, Clone)]
pub struct Practice {
    pub typed: HashMap<usize, String>,
    pub shown: HashSet<usize>,
    pub ticks: HashSet<(usize, usize)>,
    /// Mastery: the whole text recreated at once.
    pub whole: String,
    pub whole_shown: bool,
    pub by_sentence: bool,
}

/// Self-check for recreating a whole Mastery text.
fn mastery_rubric() -> [&'static str; 5] {
    [
        tr("Same meaning: nothing important missing, nothing added"),
        tr("Same register and tone (formal, ironic, warm, technical…)"),
        tr("Natural word order and idiom, not your language's sentences in disguise"),
        tr("The original's key expressions and collocations, or equally precise ones"),
        tr("The same effect on the reader or listener"),
    ]
}

fn ticklist(ui: &mut egui::Ui, items: &[String], ticks: &mut HashSet<(usize, usize)>, row: usize) {
    for (j, c) in items.iter().enumerate() {
        let mut on = ticks.contains(&(row, j));
        if ui.checkbox(&mut on, c.as_str()).changed() {
            if on {
                ticks.insert((row, j));
            } else {
                ticks.remove(&(row, j));
            }
        }
    }
    let n = (0..items.len()).filter(|j| ticks.contains(&(row, *j))).count();
    crate::script::label(ui, muted(trf("{0} of {1} — be honest; what is missing is next time's focus.", &[&n, &items.len()])).size(13.0));
}

fn answer_box(ui: &mut egui::Ui, lang: &str, text: &mut String, hint: &str, rows: usize, salt: usize) -> egui::Response {
    crate::keyboard::field(ui, lang, text, ("box", salt), |t| {
        egui::TextEdit::multiline(t)
            .desired_rows(rows)
            .desired_width(f32::INFINITY)
            .hint_text(hint)
            .font(egui::FontId::proportional(16.0))
    })
}

impl App {
    /// The active wave (Assimil's second wave): an earlier lesson's dialogue
    /// and its exercise 1, shown in the learner's language only. The learner
    /// says each sentence aloud in the language they learn (typing it is
    /// optional), then reveals it. A revision lesson also brings back its
    /// grammar. Mastery recreates the whole text, or goes sentence by sentence.
    pub(crate) fn reconstruct(&mut self, ui: &mut egui::Ui, ci: usize, wi: usize, p: &mut Practice) {
        let base = self.base();
        let course = &self.courses[ci];
        let (lang, stage) = (course.lang.clone(), course.stage);
        let lesson = course.lessons[wi].clone();
        let rec = self.recording(ci, wi);
        ui.horizontal_wrapped(|ui| {
            theme::badge(ui, lesson.level.name(), lesson.level.color());
            crate::script::label(ui, theme::display(trf("Lesson {0} · {1}", &[&lesson.number, &lesson.title])).size(18.0));
            crate::script::label(ui, muted(lesson.title_in(&base)));
        });
        if lesson.revision {
            theme::fold(medium(tr("The grammar of that week — read it again")))
                .id_salt("wave-recap")
                .show(ui, |ui| crate::session::notes(ui, lesson.notes_in(&base)));
        }
        let whole = stage == Some(Stage::Mastery) && !p.by_sentence;
        if stage == Some(Stage::Mastery) {
            let label = if p.by_sentence {
                tr("Recreate the whole text instead")
            } else {
                tr("Go sentence by sentence instead")
            };
            if ui.add(theme::ghost(label)).clicked() {
                p.by_sentence = !p.by_sentence;
            }
        }
        if whole {
            self.recreate_whole(ui, &lang, &lesson.dialogue, p);
        } else if !lesson.dialogue.is_empty() {
            crate::script::label(ui, caps(if lesson.revision { tr("The revision dialogue") } else { tr("The dialogue") }));
            self.rebuild_rows(ui, "wave-dlg", &lang, &lesson.dialogue, 0, p);
        }
        if !lesson.ex1.is_empty() {
            ui.add_space(6.0);
            crate::script::label(ui, caps(tr("Exercise 1 — now from your language")));
            self.rebuild_rows(ui, "wave-ex1", &lang, &lesson.ex1, lesson.dialogue.len(), p);
        }
        if !lesson.dialogue.is_empty() {
            self.original_context(ui, &lang, &lesson.dialogue, rec);
        }
    }

    /// Sentences shown in the learner's language, to be said (and optionally
    /// typed) in the target language, then revealed and compared. `offset`
    /// keeps the answers of several lists apart in one `Practice`.
    fn rebuild_rows(&mut self, ui: &mut egui::Ui, tag: &str, lang: &str, items: &[Item], offset: usize, p: &mut Practice) {
        let base = self.base();
        let target_ready = self.voices.ready(lang);
        ui.horizontal_wrapped(|ui| {
            let drilling = self.current(tag).is_some();
            let (label, icon) = if drilling { (tr("Stop"), theme::Icon::Stop) } else { (tr("Prompt and answer"), theme::Icon::Play) };
            let b = ui.add_enabled(target_ready, theme::secondary(theme::icon_room(label, false)));
            theme::button_icon(ui, &b, icon, if target_ready { theme::INK() } else { theme::MUTED() }, false);
            let b = b
                .on_hover_text(tr(
                    "The voice says each sentence in your language, waits while you say it, then says it in the language you learn",
                ))
                .on_disabled_hover_text(tr("Download this language's voice in Settings first"));
            if !target_ready {
                crate::script::label(ui, muted(tr("Download this language's voice in Settings first")).size(13.0));
            }
            if b.clicked() {
                if drilling {
                    self.stop_audio();
                } else {
                    let prompts: Vec<String> = items.iter().map(|i| i.tr(&base).to_string()).collect();
                    let answers = items.iter().map(|i| i.plain()).collect();
                    self.play_pairs(tag, &base, prompts, lang, answers);
                }
            }
            if !self.voices.ready(&base) && target_ready {
                crate::script::label(ui, 
                    muted(trf(
                        "(get the {0} voice in Settings to hear the prompts too)",
                        &[&in_sentence(&lang_name(&base, &base))],
                    ))
                    .size(13.0),
                );
            }
            if ui.add(theme::ghost(tr("Show all"))).clicked() {
                p.shown.extend(offset..offset + items.len());
            }
        });
        let cur = self.heard(tag);
        let mut play = None;
        crate::keyboard::bar(ui, lang);
        theme::card().inner_margin(8).show(ui, |ui| {
            ui.set_width(ui.available_width());
            for (i, it) in items.iter().enumerate() {
                let k = offset + i;
                let fill = if cur == Some(i) { ACCENT_SOFT() } else { egui::Color32::TRANSPARENT };
                egui::Frame::new()
                    .fill(fill)
                    .corner_radius(4)
                    .inner_margin(egui::Margin::symmetric(10, 8))
                    .show(ui, |ui| {
                        ui.set_width(ui.available_width());
                        ui.horizontal_top(|ui| {
                            theme::number(ui, i + 1, cur == Some(i));
                            ui.vertical(|ui| {
                                ui.spacing_mut().item_spacing.y = 5.0;
                                crate::script::label(ui, RichText::new(it.tr(&base)).size(18.0));
                                let typed = p.typed.entry(k).or_default();
                                if !p.shown.contains(&k) {
                                    ui.horizontal(|ui| {
                                        let w = (ui.available_width() - 120.0).max(160.0);
                                        let field = crate::keyboard::field(ui, lang, typed, ("row", k), |t| {
                                            egui::TextEdit::singleline(t)
                                                .desired_width(w)
                                                .hint_text(tr("say it aloud — and type it if you like"))
                                                .font(egui::FontId::proportional(16.0))
                                        });
                                        let enter = field.lost_focus() && ui.input(|i| i.key_pressed(egui::Key::Enter));
                                        if ui.add(theme::secondary(tr("Show"))).clicked() || enter {
                                            p.shown.insert(k);
                                            if target_ready {
                                                play = Some(i);
                                            }
                                        }
                                    });
                                } else {
                                    ui.horizontal_top(|ui| {
                                        if target_ready && theme::icon_ghost(ui, theme::Icon::Play, tr("Listen")).clicked() {
                                            play = Some(i);
                                        }
                                        ui.vertical(|ui| crate::script::label(ui, bold(it.shown()).size(18.0).color(ACCENT())));
                                    });
                                    self.pron_lines(ui, it);
                                    if !typed.trim().is_empty() {
                                        show_comparison(ui, &compare_item(typed, it));
                                    }
                                }
                            });
                        });
                    });
            }
        });
        if let Some(i) = play {
            self.play_seq(&format!("{tag}-one"), lang, items.iter().map(|i| i.plain()).collect(), i, true);
        }
    }

    /// The old dialogue as it was, with its audio: context for the active wave.
    fn original_context(&mut self, ui: &mut egui::Ui, lang: &str, items: &[Item], rec: Option<std::path::PathBuf>) {
        theme::fold(medium(tr("The original dialogue — listen and read it again")))
            .id_salt("wave-original")
            .show(ui, |ui| {
                self.listen_panel(ui, "wave-orig", lang, items, rec);
                self.dialogue_block(ui, "wave-orig", lang, items, true, true);
            });
    }

    /// Mastery's wave: the whole text in your language, recreated in the
    /// target language, then set against the original with a self-check.
    fn recreate_whole(&mut self, ui: &mut egui::Ui, lang: &str, items: &[Item], p: &mut Practice) {
        let base = self.base();
        theme::card().show(ui, |ui| {
            ui.set_width(ui.available_width());
            crate::script::label(ui, caps(tr("In your language")));
            let text: Vec<&str> = items.iter().map(|i| i.tr(&base)).collect();
            crate::script::label(ui, RichText::new(text.join(" ")).size(16.5));
        });
        crate::script::label(ui, muted(trf(
            "Recreate it in {0}: the same meaning, tone, register and effect — not word for word. Say it aloud, or write it here.",
            &[&in_sentence(&lang_name(lang, &base))],
        )));
        crate::keyboard::bar(ui, lang);
        answer_box(ui, lang, &mut p.whole, tr("Your version…"), 8, usize::MAX);
        if !p.whole_shown {
            if ui.add(theme::primary(tr("Show the original and the checklist"))).clicked() {
                p.whole_shown = true;
            }
            return;
        }
        theme::card().show(ui, |ui| {
            ui.set_width(ui.available_width());
            crate::script::label(ui, caps(tr("The original")));
            let text: Vec<String> = items.iter().map(|i| i.plain()).collect();
            crate::script::label(ui, RichText::new(text.join(" ")).size(16.5).color(ACCENT()));
            ui.add_space(6.0);
            crate::script::label(ui, caps(tr("Check your version")));
            let rubric: Vec<String> = mastery_rubric().iter().map(|s| s.to_string()).collect();
            ticklist(ui, &rubric, &mut p.ticks, usize::MAX);
        });
    }

    /// Mastery's open tasks: instruction, the learner's answer, then a model
    /// answer and a self-check list. There is no single right answer to mark.
    pub(crate) fn tasks_step(&mut self, ui: &mut egui::Ui, lang: &str, items: &[Item], p: &mut Practice) {
        let base = self.base();
        let can_play = self.voices.ready(lang);
        let mut play = None;
        for (i, it) in items.iter().enumerate() {
            theme::card().show(ui, |ui| {
                ui.set_width(ui.available_width());
                crate::script::label(ui, caps(&trf("Task {0}", &[&(i + 1)])));
                crate::script::label(ui, RichText::new(it.task_in(&base)).size(17.0));
                crate::keyboard::bar(ui, lang);
                answer_box(ui, lang, p.typed.entry(i).or_default(), tr("Your answer — or say it aloud"), 5, i);
                if !p.shown.contains(&i) {
                    if ui.add(theme::secondary(tr("Show a model answer and the checklist"))).clicked() {
                        p.shown.insert(i);
                    }
                    return;
                }
                theme::tinted(HIGHLIGHT()).show(ui, |ui| {
                    ui.set_width(ui.available_width());
                    ui.horizontal(|ui| {
                        crate::script::label(ui, caps(tr("A model answer")));
                        if can_play && theme::icon_ghost(ui, theme::Icon::Play, tr("Listen")).clicked() {
                            play = Some(i);
                        }
                    });
                    crate::script::label(ui, RichText::new(it.shown()).size(16.0).color(ACCENT()));
                    if !it.tr(&base).is_empty() {
                        theme::fold(muted(tr("In your language")))
                            .id_salt(("task-tr", i))
                            .show(ui, |ui| {
                                crate::script::label(ui, it.tr(&base));
                            });
                    }
                });
                crate::script::label(ui, caps(tr("Check your answer")));
                ticklist(ui, &it.rubric_in(&base), &mut p.ticks, i);
            });
        }
        if let Some(i) = play {
            self.play_seq("tasks", lang, items.iter().map(|i| i.plain()).collect(), i, true);
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn dots_keep_the_words_apart() {
        assert_eq!(dots("yo, no"), "··,   ··");
        assert_eq!(dots("l'été зна\u{301}ю"), "·'···   ····");
        assert_eq!(dots("أَنَا، نَعَمْ"), "···   ،···");
    }

    #[test]
    fn russian_stress_marks_are_not_typed() {
        // A typed answer, and an exercise 2 blank, without the marks are right.
        assert_eq!(compare("я не знаю", "Я не зна\u{301}ю.").verdict, Verdict::Right);
        assert_eq!(compare("знаю", "зна\u{301}ю").verdict, Verdict::Right);
        assert_eq!(compare("зна\u{301}ю", "зна\u{301}ю").verdict, Verdict::Right);
        // ё for е is only an accent slip.
        assert_eq!(compare("все", "всё").verdict, Verdict::Accents);
        // Word lookups and indexes fold the marks away; tokens keep the word whole.
        assert_eq!(tokens("Я зна\u{301}ю."), ["Я", "зна\u{301}ю"]);
        assert_eq!(fold("Зна\u{301}ю"), "знаю");
        assert_eq!(fold("ṣabāḥ, ẖubz, ʿaẓīm"), "sabah, hubz, ʿazim");
    }

    #[test]
    fn forgiving_but_precise() {
        assert_eq!(compare("hola, ¿qué tal?", "Hola, ¿qué tal?").verdict, Verdict::Right);
        assert_eq!(compare("HOLA QUE TAL", "Hola, ¿qué tal?").verdict, Verdict::Accents);
        let c = compare("ik woon Utrecht", "Ik woon in Utrecht.");
        assert_eq!(c.verdict, Verdict::Wrong);
        assert_eq!(c.words[2], ("in".to_string(), Word::Missing));
        let c = compare("je suis très très content", "Je suis très content.");
        assert_eq!(c.extra, ["très"]);
        assert_eq!(compare("", "Bien.").verdict, Verdict::Wrong);
        // An exercise 2 phrase counts by the word, an accent apart, a wrong word once.
        let score = |typed: &str| compare(typed, "echa de menos a sus").score();
        assert_eq!((score("echa de menos á sus"), score("echa de mas a sus"), score("echa a sus")), ((5, 5), (4, 5), (3, 5)));
        assert_eq!((score(""), score("echa muy de menos a sus")), ((0, 5), (4, 5)));
        assert_eq!(compare("Strasse", "Straße").verdict, Verdict::Accents);
        assert_eq!(compare("Fuer Muetter, schoene Gruesse", "Für Mütter, schöne Grüße.").verdict, Verdict::Accents);
        assert_eq!(compare("fur", "für").verdict, Verdict::Accents);
        assert_eq!(compare("neue Frauen", "neue Frauen").verdict, Verdict::Right);
        assert_eq!(compare("fuehr", "für").verdict, Verdict::Wrong);
        assert_eq!(compare("toi la nguoi Y", "Tôi là người Ý.").verdict, Verdict::Accents);
        assert_eq!(compare("l eau", "l'eau").verdict, Verdict::Right);
        // Other scripts: ё for е is an accent; Arabic vowel marks are optional
        // and never wrong, and so are the hamza, the dots of ة and those of ي.
        assert_eq!(compare("ещё", "Ещё.").verdict, Verdict::Right);
        assert_eq!(compare("еще", "Ещё.").verdict, Verdict::Accents);
        assert_eq!(compare("مرحبَ", "مرحب").verdict, Verdict::Right);
        for typed in ["اعرف القاهره في مستشفي", "أعرف القاهرة فى مستشفى", "أُعْرُفْ القاهِرَه فِي مُستشفًى"] {
            assert_eq!(compare(typed, "أَعْرِف القَاهِرَة فِي مُسْتَشْفًى.").verdict, Verdict::Right, "{typed}");
        }
        assert_eq!(compare("اعرف القاهر", "أَعْرِف القَاهِرَة").verdict, Verdict::Wrong);
        assert_eq!(compare("مرحبا بك", "مرحبا").verdict, Verdict::Wrong);
    }

    #[test]
    fn chinese_by_character_or_pinyin() {
        let it = Item {
            text: "我是学生。".into(),
            pron: "Wǒ shì xuésheng.".into(),
            ..Default::default()
        };
        assert_eq!(compare_item("我是学生", &it).verdict, Verdict::Right);
        assert_eq!(compare_item("wo shi xuesheng", &it).verdict, Verdict::Right);
        let c = compare_item("我学生", &it);
        assert_eq!(c.words[1], ("是".to_string(), Word::Missing));
        // Spaces, apostrophes, ü as v and tones as figures do not matter; a wrong tone mark is shown.
        for typed in ["wo shi xue sheng", "woshixuesheng", "wo3 shi4 xue2sheng5", "Wǒ shì xuésheng"] {
            let c = compare_item(typed, &it);
            assert!(c.verdict == Verdict::Right && c.extra.is_empty(), "{typed}: {c:?}");
        }
        assert_eq!(compare_item("wó shì xuésheng", &it).verdict, Verdict::Accents);
        let c = compare_item("wo xuesheng", &it);
        assert_eq!((c.verdict, c.words[1].clone()), (Verdict::Wrong, ("shì".to_string(), Word::Missing)));
    }

    #[test]
    fn chinese_blanks_in_pinyin() {
        assert_eq!(syllables("Zhōngguórén qù Xī'ān, zhèr."), ["Zhōng", "guó", "rén", "qù", "Xī", "ān", "zhèr"]);
        let it = |text: &str, pron: &str| Item { text: text.into(), pron: pron.into(), ..Default::default() };
        let a = it("我[女儿]在[哪儿]？她[不想]去。", "Wǒ nǚ'ér zài nǎr? Tā bù xiǎng qù.");
        for (k, typed) in [(0, "女儿"), (0, "nǚ'ér"), (0, "nver"), (1, "哪儿"), (1, "nar"), (2, "bu xiang"), (2, "bùxiǎng")] {
            assert_eq!(compare_blank(typed, &a, k).verdict, Verdict::Right, "{typed}");
        }
        assert_eq!(compare_blank("búxiǎng", &a, 2).verdict, Verdict::Accents);
        assert_eq!(compare_blank("nali", &a, 1).verdict, Verdict::Wrong);
        assert_eq!(compare_blank("", &a, 1).verdict, Verdict::Wrong);
        // A number in figures: no syllable for each character, so only the characters are taken.
        assert_eq!(blank_pinyin(&it("12点[走]。", "Shí'èr diǎn zǒu."), 0), None);
        // Other languages as before.
        assert_eq!(compare_blank("bien", &it("Muy [bien], [gracias].", ""), 0).verdict, Verdict::Right);
    }
}
