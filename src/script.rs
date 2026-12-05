//! Arabic on screen. egui joins Arabic letters and draws each Arabic word
//! right to left (it shapes with HarfBuzz), but lays the words of a line out
//! left to right. So a text with Arabic is first broken into lines in its
//! logical order, as the Unicode bidirectional algorithm asks, and then each
//! line gets its right-to-left runs (and in an Arabic paragraph the runs
//! themselves) in reverse order; an Arabic paragraph is set flush right. The
//! text itself (for speech, answers and files) keeps its logical order.

use std::sync::Arc;

use eframe::egui::{self, Align, Color32, FontId, Layout, TextWrapMode, Ui, WidgetText};
use egui::text::LayoutJob;

/// Drawn with the Arabic font, so one shaped run for egui: letters, vowel
/// marks and Arabic punctuation (، ؟ ؛).
pub fn is_arabic(c: char) -> bool {
    matches!(c, '\u{0600}'..='\u{06FF}' | '\u{FB50}'..='\u{FDFF}' | '\u{FE70}'..='\u{FEFF}')
}

/// A paragraph whose first letter is Arabic reads right to left.
pub fn rtl(text: &str) -> bool {
    text.chars().find(|c| c.is_alphanumeric()).is_some_and(is_arabic)
}

/// `ui.label`, with Arabic laid out right: lines broken in reading order,
/// words of each line in drawing order, an Arabic paragraph flush right.
pub fn label(ui: &mut Ui, text: impl Into<WidgetText>) -> egui::Response {
    let text = text.into();
    if !text.text().chars().any(is_arabic) {
        return ui.label(text);
    }
    let job = text.into_layout_job(ui.style(), egui::FontSelection::Default, ui.text_valign());
    // Several formats in one text (none of ours mixes them with Arabic).
    if job.sections.len() != 1 {
        return ui.label(WidgetText::LayoutJob(job));
    }
    let format = job.sections[0].format.clone();
    let width = if ui.wrap_mode() == TextWrapMode::Extend { f32::INFINITY } else { ui.available_width() };
    let lines = lines(ui, &job.text, format.font_id.clone(), width);
    let align = if rtl(&job.text) { Align::Max } else { Align::Min };
    ui.with_layout(Layout::top_down(align), |ui| {
        ui.spacing_mut().item_spacing.y = 0.0;
        let mut out: Option<egui::Response> = None;
        for line in lines {
            let row = Arc::new(LayoutJob::single_section(line.text, format.clone()));
            let r = ui.add(egui::Label::new(WidgetText::LayoutJob(row)).wrap_mode(TextWrapMode::Extend));
            out = Some(match out {
                Some(o) => o.union(r),
                None => r,
            });
        }
        out.unwrap_or_else(|| ui.label(""))
    })
    .inner
}

/// A row of pieces (words, answer fields) that wraps, from the right for a
/// right-to-left sentence.
pub fn wrapped<R>(ui: &mut Ui, rtl: bool, add: impl FnOnce(&mut Ui) -> R) -> R {
    if rtl {
        ui.with_layout(Layout::right_to_left(Align::Center).with_main_wrap(true), add).inner
    } else {
        ui.horizontal_wrapped(add).inner
    }
}

/// One drawn line: its text in drawing order, and for each of its characters
/// the index of that character in the logical text.
pub struct Line {
    pub text: String,
    pub from: Vec<usize>,
}

/// The width `s` takes on one line in `font`.
pub fn width(ui: &Ui, s: &str, font: &FontId) -> f32 {
    if s.is_empty() {
        return 0.0;
    }
    ui.ctx().fonts_mut(|f| f.layout_job(LayoutJob::simple_singleline(s.to_owned(), font.clone(), Color32::PLACEHOLDER)).size().x)
}

/// `text` broken at `width` between words, in logical order (so the first
/// line holds the beginning), each line then put in drawing order.
pub fn lines(ui: &Ui, text: &str, font: FontId, width_limit: f32) -> Vec<Line> {
    let chars: Vec<char> = text.chars().collect();
    let mut out = Vec::new();
    let mut start = 0;
    loop {
        let end = chars[start..].iter().position(|&c| c == '\n').map_or(chars.len(), |i| start + i);
        let para: String = chars[start..end].iter().collect();
        let base_rtl = rtl(&para);
        let (mut from, mut used, mut i) = (start, 0.0, start);
        while i < end {
            // A word with the spaces after it.
            let mut j = i;
            while j < end && chars[j] != ' ' {
                j += 1;
            }
            while j < end && chars[j] == ' ' {
                j += 1;
            }
            let w = width(ui, &chars[i..j].iter().collect::<String>(), &font);
            if used + w > width_limit && i > from {
                out.push(line(&chars, from..i, base_rtl));
                (from, used) = (i, 0.0);
            }
            used += w;
            i = j;
        }
        out.push(line(&chars, from..end, base_rtl));
        if end == chars.len() {
            return out;
        }
        start = end + 1;
    }
}

fn line(chars: &[char], range: std::ops::Range<usize>, base_rtl: bool) -> Line {
    let drawn = order(chars, range, base_rtl);
    // A bracket in a right-to-left run shows its mirror, as the reader expects.
    let text = drawn.iter().map(|&(i, rtl)| if rtl { mirror(chars[i]) } else { chars[i] }).collect();
    Line { text, from: drawn.into_iter().map(|(i, _)| i).collect() }
}

/// Where, from the left of `line` drawn in `font`, the cursor stands before
/// logical character `c` (or after `c - 1` when `c` is not on the line);
/// None when neither is on it.
pub fn cursor_x(ui: &Ui, line: &Line, c: usize, font: &FontId) -> Option<f32> {
    let drawn: Vec<char> = line.text.chars().collect();
    let (p, after) = match line.from.iter().position(|&i| i == c) {
        Some(p) => (p, false),
        None => (line.from.iter().position(|&i| Some(i) == c.checked_sub(1))?, true),
    };
    let x = |k: usize| width(ui, &drawn[..k].iter().collect::<String>(), font);
    if !is_arabic(drawn[p]) {
        return Some(x(if after { p + 1 } else { p }));
    }
    // An Arabic word is drawn right to left: from its right edge, minus the
    // letters that come before the cursor.
    let mut s = p;
    while s > 0 && is_arabic(drawn[s - 1]) {
        s -= 1;
    }
    let mut e = p;
    while e < drawn.len() && is_arabic(drawn[e]) {
        e += 1;
    }
    let read = &drawn[s..if after { p + 1 } else { p }];
    Some(x(e) - width(ui, &read.iter().collect::<String>(), font))
}

fn mirror(c: char) -> char {
    match c {
        '(' => ')',
        ')' => '(',
        '«' => '»',
        '»' => '«',
        '[' => ']',
        ']' => '[',
        c => c,
    }
}

/// The characters of `range` in drawing order, each with its direction. Tokens: an Arabic word (egui
/// keeps it whole and right to left) or one other character; a neutral
/// between two runs of one direction takes it, else the paragraph's.
fn order(chars: &[char], range: std::ops::Range<usize>, base_rtl: bool) -> Vec<(usize, bool)> {
    let mut tokens: Vec<(std::ops::Range<usize>, Option<bool>)> = Vec::new();
    for i in range {
        let c = chars[i];
        if is_arabic(c) {
            if let Some((r, Some(true))) = tokens.last_mut() {
                r.end = i + 1;
                continue;
            }
            tokens.push((i..i + 1, Some(true)));
        } else {
            tokens.push((i..i + 1, c.is_alphanumeric().then_some(false)));
        }
    }
    let resolved: Vec<bool> = (0..tokens.len())
        .map(|i| {
            tokens[i].1.unwrap_or_else(|| {
                let before = tokens[..i].iter().rev().find_map(|t| t.1);
                let after = tokens[i + 1..].iter().find_map(|t| t.1);
                match (before, after) {
                    (Some(a), Some(b)) if a == b => a,
                    _ => base_rtl,
                }
            })
        })
        .collect();
    let mut runs: Vec<(bool, Vec<std::ops::Range<usize>>)> = Vec::new();
    for ((r, _), rtl) in tokens.into_iter().zip(resolved) {
        match runs.last_mut() {
            Some((d, run)) if *d == rtl => run.push(r),
            _ => runs.push((rtl, vec![r])),
        }
    }
    if base_rtl {
        runs.reverse();
    }
    let mut out = Vec::new();
    for (rtl, mut run) in runs {
        if rtl {
            run.reverse();
        }
        for r in run {
            out.extend(r.map(|i| (i, rtl)));
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    fn visual(s: &str) -> String {
        let chars: Vec<char> = s.chars().collect();
        order(&chars, 0..chars.len(), rtl(s)).into_iter().map(|(i, _)| chars[i]).collect()
    }

    #[test]
    fn arabic_words_read_right_to_left() {
        // One word: egui draws it right to left by itself.
        assert_eq!(visual("سلام"), "سلام");
        assert_eq!(visual("Ciao"), "Ciao");
        // Two words: the second goes on the left.
        assert_eq!(visual("شكرا جزيلا"), "جزيلا شكرا");
        // A sentence with a name and a number in it, the stop at its end (left).
        assert_eq!(visual("أنا Marco، عمري 25 سنة."), ".سنة 25 عمري ،Marco أنا");
        // A sentence of another language keeps its order.
        assert_eq!(visual("Si dice شكرا جزيلا, alla lettera."), "Si dice جزيلا شكرا, alla lettera.");
    }

    #[test]
    fn long_arabic_breaks_in_reading_order() {
        let ctx = egui::Context::default();
        let text = "كلمة أولى ثم كلمة ثانية ثم كلمة ثالثة ثم كلمة رابعة";
        let _ = ctx.run_ui(egui::RawInput::default(), |ui| {
            let lines = lines(ui, text, FontId::proportional(20.0), 150.0);
            assert!(lines.len() > 1, "the text should need several lines");
            // The first line drawn holds the beginning of the text, its words
            // right to left: the first word ("كلمة", 0–3) is drawn last.
            assert!(lines[0].from.ends_with(&[0, 1, 2, 3]));
            // Every character is drawn once, the lines in reading order.
            let all: Vec<usize> = lines.iter().flat_map(|l| { let mut f = l.from.clone(); f.sort_unstable(); f }).collect();
            assert_eq!(all, (0..text.chars().count()).collect::<Vec<_>>());
            // The cursor after the whole text stands at the left end of the last line.
            let last = lines.last().unwrap();
            assert!(cursor_x(ui, last, text.chars().count(), &FontId::proportional(20.0)).unwrap() < 1.0);
        });
    }
}
