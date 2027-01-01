//! Arabic on screen. egui joins Arabic letters and draws each Arabic word
//! right to left (it shapes with HarfBuzz), but lays the words of a line out
//! left to right. So a text with Arabic is first broken into lines in its
//! logical order, as the Unicode bidirectional algorithm asks, and then each
//! line gets its right-to-left runs (and in an Arabic paragraph the runs
//! themselves) in reverse order; an Arabic paragraph is set flush right. The
//! text itself (for speech, answers and files) keeps its logical order.

use std::sync::Arc;
use std::sync::atomic::{AtomicBool, Ordering};

use eframe::egui::{self, Align, Color32, FontId, Layout, TextWrapMode, Ui, WidgetText};
use egui::text::{LayoutJob, TextFormat};

/// Drawn with the Arabic font, so one shaped run for egui: letters, vowel
/// marks and Arabic punctuation (، ؟ ؛).
pub fn is_arabic(c: char) -> bool {
    matches!(c, '\u{0600}'..='\u{06FF}' | '\u{FB50}'..='\u{FDFF}' | '\u{FE70}'..='\u{FEFF}')
}

/// A paragraph whose first letter is Arabic reads right to left, but not a note
/// that opens with an Arabic word, nor an Arabic word with its transliteration.
pub fn rtl(text: &str) -> bool {
    let letters = |arabic: bool| text.chars().filter(|&c| c.is_alphabetic() && is_arabic(c) == arabic && !crate::practice::is_vowel_sign(c)).count();
    text.chars().find(|c| c.is_alphabetic()).is_some_and(is_arabic) && letters(false) * 3 < letters(true) * 2
}

/// The learner's choice (`Saved::hide_vowels`): Arabic sentences are shown as
/// they are printed, without the short vowels.
static HIDE_VOWELS: AtomicBool = AtomicBool::new(false);

pub fn hide_vowels(on: bool) {
    HIDE_VOWELS.store(on, Ordering::Relaxed);
}

/// A sentence as the learner wants to see it: Arabic with its vowels, or without
/// them. The voice, the checks and the notes always have the full text.
pub fn shown(text: &str) -> String {
    if HIDE_VOWELS.load(Ordering::Relaxed) { unvowelled(text) } else { text.to_string() }
}

/// Without fatḥa, ḍamma, kasra, sukūn and the small alif; šadda, the endings
/// in -an, -un, -in, hamza and madda stay, as an Arabic book prints them.
fn unvowelled(text: &str) -> String {
    text.chars().filter(|c| !matches!(c, '\u{064E}'..='\u{0650}' | '\u{0652}' | '\u{0670}')).collect()
}

/// Arabic letters are small for their type size, and their vowels smaller:
/// they are drawn this much larger than the Latin text around them.
const ARABIC: f32 = 1.3;

/// `ui.label`, with Arabic laid out right: lines broken in reading order,
/// words of each line in drawing order, an Arabic paragraph flush right.
pub fn label(ui: &mut Ui, text: impl Into<WidgetText>) -> egui::Response {
    let text = text.into();
    if !text.text().chars().any(is_arabic) {
        return ui.label(chinese(ui, text));
    }
    let job = text.into_layout_job(ui.style(), egui::FontSelection::Default, ui.text_valign());
    let chars: Vec<char> = job.text.chars().collect();
    // Each character's format: the text may have several (a bold word in a note).
    let of: Vec<TextFormat> = job
        .text
        .char_indices()
        .map(|(at, c)| {
            let section = job.sections.iter().find(|s| s.byte_range.contains(&at.into())).unwrap_or(&job.sections[0]);
            let mut format = section.format.clone();
            if is_arabic(c) {
                format.font_id.size *= ARABIC;
            }
            format.valign = Align::Center;
            format
        })
        .collect();
    let drawn = |ids: &mut dyn Iterator<Item = (usize, char)>| {
        let mut row = LayoutJob::default();
        for (i, c) in ids {
            match row.sections.last_mut() {
                Some(last) if last.format == of[i] => {
                    row.text.push(c);
                    last.byte_range.end = row.text.len().into();
                }
                _ => row.append(&c.to_string(), 0.0, of[i].clone()),
            }
        }
        row
    };
    let width = if ui.wrap_mode() == TextWrapMode::Extend { f32::INFINITY } else { ui.available_width() };
    // In a `wrapped` row the text goes on where the row does.
    let piece = ui.layout().prefer_right_to_left() && ui.layout().main_wrap();
    let first = if piece { ui.available_size_before_wrap().x } else { width };
    let lines = broken(&chars, first, width, |r| {
        let word = drawn(&mut r.map(|i| (i, chars[i])));
        ui.ctx().fonts_mut(|f| f.layout_job(word)).size().x
    });
    let align = if rtl(&job.text) { Align::Max } else { Align::Min };
    // In its place among the others of a row (a title, a number before a sentence), not at the far edge.
    let in_place = piece || lines.len() == 1 && ui.layout().is_horizontal() && !ui.layout().main_wrap();
    let add_lines = |ui: &mut Ui| {
        let mut out: Option<egui::Response> = None;
        for line in lines {
            let row = Arc::new(drawn(&mut line.from.iter().copied().zip(line.text.chars())));
            // The room is exactly the row's. Centred or flush right, egui measures from the first glyph, which in «ق» is a dot over the middle.
            let r = ui.add(egui::Label::new(WidgetText::LayoutJob(row)).wrap_mode(TextWrapMode::Extend).halign(Align::LEFT));
            out = Some(match out {
                Some(o) => o.union(r),
                None => r,
            });
        }
        out.unwrap_or_else(|| ui.label(""))
    };
    if in_place {
        return add_lines(ui);
    }
    ui.with_layout(Layout::top_down(align), |ui| {
        ui.spacing_mut().item_spacing.y = 0.0;
        add_lines(ui)
    })
    .inner
}

/// A paragraph of a note or a table's cell: `label`, wrapped wherever it stands.
pub fn paragraph(ui: &mut Ui, text: impl Into<WidgetText>) -> egui::Response {
    let text = text.into();
    if text.text().chars().any(is_arabic) { label(ui, text) } else { ui.add(egui::Label::new(chinese(ui, text)).wrap()) }
}

/// Signs that cannot start a line of Chinese, and those that cannot end one.
/// egui breaks after any character and knows only some of them.
const CLOSING: &str = "，。、！？：；）”’》…—·";
const OPENING: &str = "（“‘《";

/// A text to be wrapped in `ui`, with the lines of Chinese that would start
/// with a comma (or end with an opening bracket) broken one character earlier.
pub fn chinese(ui: &Ui, text: impl Into<WidgetText>) -> WidgetText {
    let text = text.into();
    if !text.text().chars().any(crate::practice::is_cjk) || ui.wrap_mode() == TextWrapMode::Extend {
        return text;
    }
    let mut job = LayoutJob::clone(&text.into_layout_job(ui.style(), egui::FontSelection::Default, ui.text_valign()));
    // The room egui's label will have, after what is already on the row.
    let width = ui.available_width();
    let mut start = 0;
    while let Some(at) = misplaced(ui, &job, width, start) {
        job.text.insert(at, '\n');
        for s in &mut job.sections {
            s.byte_range = s.byte_range.start + (s.byte_range.start > at.into()) as usize..s.byte_range.end + (s.byte_range.end > at.into()) as usize;
        }
        start = at + 1;
    }
    WidgetText::LayoutJob(Arc::new(job))
}

/// The byte where the first badly broken line at or after byte `start` should break instead.
fn misplaced(ui: &Ui, job: &LayoutJob, width: f32, start: usize) -> Option<usize> {
    let mut trial = job.clone();
    trial.wrap.max_width = width;
    if ui.layout().main_wrap() && let Some(first) = trial.sections.first_mut() {
        first.leading_space = width - ui.available_size_before_wrap().x;
    }
    let galley = ui.ctx().fonts_mut(|f| f.layout_job(trial));
    let chars: Vec<(usize, char)> = job.text.char_indices().collect();
    let mut end = 0;
    for row in &galley.rows {
        let first = end;
        end += row.char_count_including_newline().0;
        if row.ends_with_newline || end >= chars.len() {
            continue;
        }
        let mut p = end;
        while p > first + 1 && (CLOSING.contains(chars[p].1) || OPENING.contains(chars[p - 1].1)) {
            p -= 1;
        }
        if p < end && p > first + 1 && chars[p].0 >= start {
            return Some(chars[p].0);
        }
    }
    None
}

/// A row of pieces (words, answer fields) that wraps, from the right for a
/// right-to-left sentence.
pub fn wrapped<R>(ui: &mut Ui, rtl: bool, add: impl FnOnce(&mut Ui) -> R) -> R {
    if rtl {
        // One row high at first: centred in all the height left, the pieces would stand at different heights.
        let size = egui::vec2(ui.available_width(), ui.spacing().interact_size.y);
        ui.allocate_ui_with_layout(size, Layout::right_to_left(Align::Center).with_main_wrap(true), add).inner
    } else {
        ui.horizontal_wrapped(add).inner
    }
}

/// In a `wrapped` row: goes to the next one when `width` does not fit here (egui would squeeze a field into what is left).
pub fn room(ui: &mut Ui, width: f32) {
    if ui.available_size_before_wrap().x < width {
        ui.end_row();
    }
}

/// A short text for a one-line place (a tooltip, a button) in drawing order.
pub fn one_line(text: &str) -> String {
    if !text.chars().any(is_arabic) {
        return text.to_string();
    }
    let chars: Vec<char> = text.chars().collect();
    line(&chars, 0..chars.len(), rtl(text)).text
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

/// The width of `word` as `label` draws it, Arabic larger.
pub fn word_width(ui: &Ui, word: &str, mut font: FontId) -> f32 {
    if word.chars().any(is_arabic) {
        font.size *= ARABIC;
    }
    width(ui, word, &font).ceil() + 1.0
}

/// `text` broken at `width` between words, in logical order (so the first
/// line holds the beginning), each line then put in drawing order.
pub fn lines(ui: &Ui, text: &str, font: FontId, width_limit: f32) -> Vec<Line> {
    let chars: Vec<char> = text.chars().collect();
    broken(&chars, width_limit, width_limit, |r| width(ui, &chars[r].iter().collect::<String>(), &font))
}

/// The same, with another limit for the first line, and the width of a stretch
/// of characters given by `measure`.
fn broken(chars: &[char], first: f32, width_limit: f32, measure: impl Fn(std::ops::Range<usize>) -> f32) -> Vec<Line> {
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
            let w = measure(i..j);
            let limit = if out.is_empty() { first } else { width_limit };
            if used + w > limit && i > from {
                out.push(line(chars, from..i, base_rtl));
                (from, used) = (i, 0.0);
            }
            used += w;
            i = j;
        }
        out.push(line(chars, from..end, base_rtl));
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

/// The left or right edge of drawn character `p` of `line`: the edge
/// before it in reading order, or (`after`) the one after it.
fn edge(ui: &Ui, line: &Line, p: usize, after: bool, font: &FontId) -> f32 {
    let drawn: Vec<char> = line.text.chars().collect();
    let x = |k: usize| width(ui, &drawn[..k].iter().collect::<String>(), font);
    if !is_arabic(drawn[p]) {
        return x(if after { p + 1 } else { p });
    }
    // An Arabic word is drawn right to left: from its right edge, minus the
    // letters read before this point.
    let mut s = p;
    while s > 0 && is_arabic(drawn[s - 1]) {
        s -= 1;
    }
    let mut e = p;
    while e < drawn.len() && is_arabic(drawn[e]) {
        e += 1;
    }
    let read: String = drawn[s..if after { p + 1 } else { p }].iter().collect();
    x(e) - width(ui, &read, font)
}

/// Where, from the left of `line`, the cursor stands before logical
/// character `c` (or after `c - 1` when `c` is not on the line); None when
/// neither is on it.
pub fn cursor_x(ui: &Ui, line: &Line, c: usize, font: &FontId) -> Option<f32> {
    if let Some(p) = line.from.iter().position(|&i| i == c) {
        return Some(edge(ui, line, p, false, font));
    }
    let p = line.from.iter().position(|&i| Some(i) == c.checked_sub(1))?;
    Some(edge(ui, line, p, true, font))
}

// ------------------------------------------------------------ text fields

/// Arrow keys a right-to-left field handles itself: taken before the field
/// sees them (left moves left on screen, whatever the reading order).
pub fn take_arrows(ui: &Ui, id: egui::Id) -> Vec<(bool, bool)> {
    if !ui.ctx().memory(|m| m.has_focus(id)) {
        return Vec::new();
    }
    let mut moves = Vec::new();
    ui.input_mut(|i| {
        for shift in [false, true] {
            let m = if shift { egui::Modifiers::SHIFT } else { egui::Modifiers::NONE };
            while i.consume_key(m, egui::Key::ArrowLeft) {
                moves.push((true, shift));
            }
            while i.consume_key(m, egui::Key::ArrowRight) {
                moves.push((false, shift));
            }
        }
    });
    moves
}

/// A field that shows Arabic right, after its (hidden) egui `TextEdit` has
/// run: arrows and clicks move the cursor on what is drawn, the selection is
/// painted, then the text flush right in reading order and the cursor.
pub fn finish_field(ui: &Ui, out: &egui::text_edit::TextEditOutput, id: egui::Id, text: &str, moves: &[(bool, bool)]) {
    let ctx = ui.ctx();
    let rect = out.text_clip_rect;
    let font = out.galley.job.sections.first().map_or(FontId::proportional(16.0), |s| s.format.font_id.clone());
    let rtl_par = text.is_empty() || rtl(text);
    let len = text.chars().count();
    let row_h = ctx.fonts_mut(|f| f.row_height(&font));
    // A one-line field does not wrap: its line scrolls to keep the cursor seen.
    let one_line = !out.galley.job.wrap.max_width.is_finite();
    let lines = lines(ui, text, font.clone(), if one_line { f32::INFINITY } else { rect.width() });
    let widths: Vec<f32> = lines.iter().map(|l| width(ui, &l.text, &font)).collect();
    let start = |k: usize| if rtl_par { rect.right() - widths[k] } else { out.galley_pos.x };
    let shift_for = |c: usize| -> f32 {
        if !one_line || widths[0] <= rect.width() {
            return 0.0;
        }
        let x = start(0) + cursor_x(ui, &lines[0], c, &font).unwrap_or(0.0);
        if x < rect.left() + 2.0 {
            rect.left() + 2.0 - x
        } else if x > rect.right() - 2.0 {
            rect.right() - 2.0 - x
        } else {
            0.0
        }
    };
    let top = |k: usize| out.galley_pos.y + row_h * k as f32;
    let line_of = |c: usize| lines.iter().position(|l| l.from.contains(&c) || (c > 0 && l.from.contains(&(c - 1)))).unwrap_or(0);
    // Every cursor place on a line, with its x on screen.
    let places = |k: usize, shift: f32| -> Vec<(usize, f32)> {
        let l = &lines[k];
        let (lo, hi) = (l.from.iter().min().copied().unwrap_or(0), l.from.iter().max().map_or(0, |m| m + 1));
        (lo..=hi.max(lo)).filter_map(|c| cursor_x(ui, l, c, &font).map(|x| (c, start(k) + shift + x))).collect()
    };
    let mut state = egui::TextEdit::load_state(ctx, id).unwrap_or_else(|| out.state.clone());
    let range = state.cursor.char_range();
    let (mut primary, mut secondary) = range.map_or((len, len), |r| (r.primary.index.0.min(len), r.secondary.index.0.min(len)));
    let shift = shift_for(primary);
    let mut moved = false;
    if len > 0 {
        for &(to_left, shift) in moves {
            let k = line_of(primary);
            let here = places(k, 0.0).into_iter().find(|(c, _)| *c == primary).map_or(0.0, |p| p.1);
            let next = places(k, 0.0).into_iter().filter(|(_, x)| if to_left { *x < here - 0.5 } else { *x > here + 0.5 });
            let best = if to_left { next.max_by(|a, b| a.1.total_cmp(&b.1)) } else { next.min_by(|a, b| a.1.total_cmp(&b.1)) };
            if let Some((c, _)) = best {
                primary = c;
                if !shift {
                    secondary = c;
                }
                moved = true;
            }
        }
        // A click or a drag: the place nearest the pointer on the line under it.
        let r = &out.response;
        if (r.clicked() || r.drag_started() || r.dragged())
            && let Some(p) = r.interact_pointer_pos()
        {
            let k = (((p.y - out.galley_pos.y) / row_h).floor().max(0.0) as usize).min(lines.len() - 1);
            if let Some((c, _)) = places(k, shift).into_iter().min_by(|a, b| (a.1 - p.x).abs().total_cmp(&(b.1 - p.x).abs())) {
                primary = c;
                if !r.dragged() || r.drag_started() {
                    secondary = c;
                }
                moved = true;
            }
        }
    }
    if moved {
        let mut range = egui::text::CCursorRange::two(egui::text::CCursor::new(secondary), egui::text::CCursor::new(primary));
        range.h_pos = None;
        state.cursor.set_char_range(Some(range));
        egui::TextEdit::store_state(ctx, id, state);
    }
    let shift = shift_for(primary);
    let left = |k: usize| start(k) + shift;
    let painter = ui.painter_at(rect);
    let visuals = ui.visuals();
    // The selection, letter by letter.
    let (a, b) = (primary.min(secondary), primary.max(secondary));
    for (k, l) in lines.iter().enumerate() {
        for (p, &c) in l.from.iter().enumerate() {
            if c >= a && c < b {
                let (x1, x2) = (edge(ui, l, p, false, &font), edge(ui, l, p, true, &font));
                let span = egui::Rect::from_x_y_ranges(left(k) + x1.min(x2)..=left(k) + x1.max(x2), top(k)..=top(k) + row_h);
                painter.rect_filled(span, 0.0, visuals.selection.bg_fill);
            }
        }
        painter.text(egui::pos2(left(k), top(k)), egui::Align2::LEFT_TOP, &l.text, font.clone(), visuals.text_color());
    }
    if out.response.has_focus() {
        let k = line_of(primary);
        let x = if len == 0 { left(0) + widths[0] } else { left(k) + cursor_x(ui, &lines[k], primary, &font).unwrap_or(0.0) };
        painter.line_segment([egui::pos2(x, top(k)), egui::pos2(x, top(k) + row_h)], visuals.text_cursor.stroke);
    }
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
/// between two runs of one direction takes it, else the paragraph's. In a note
/// «» are the note's own quotes: «كَـ», «كَمَا kamā» are two quotations, in that order.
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
            let ours = !base_rtl && matches!(c, '«' | '»');
            tokens.push((i..i + 1, (c.is_alphanumeric() || ours).then_some(false)));
        }
    }
    let resolved: Vec<bool> = (0..tokens.len())
        .map(|i| {
            tokens[i].1.unwrap_or_else(|| {
                let before = tokens[..i].iter().rev().find_map(|t| t.1);
                let after = tokens[i + 1..].iter().find_map(|t| t.1);
                match (before, after) {
                    (Some(a), Some(b)) if a == b => a,
                    _ => base_rtl || ends_arabic(chars, tokens[i].0.start),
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

/// In a text of ours, a sign that belongs to the Arabic beside it: the stop of a
/// sentence quoted in «» («نَعَمْ. Naʿam.») or alone in a table's cell, “ ” around
/// it, and ! or … after it anywhere. The full stop after an Arabic word is ours.
fn ends_arabic(chars: &[char], at: usize) -> bool {
    let sign = |c: char| !c.is_whitespace() && !c.is_alphanumeric() && !"«»()|".contains(c);
    if !sign(chars[at]) {
        return false;
    }
    let before = chars[..at].iter().rev().find(|c| !sign(**c));
    let after = chars[at..].iter().find(|c| !sign(**c));
    if before.is_some_and(|c| is_arabic(*c)) && !after.is_some_and(|c| c.is_alphanumeric()) {
        let quoted = match chars[..at].iter().rev().find(|c| "«»".contains(**c)) {
            Some(c) => *c == '«',
            None => chars.iter().find(|c| c.is_alphanumeric()).is_some_and(|c| is_arabic(*c)),
        };
        return quoted || "!…”".contains(chars[at]);
    }
    after.is_some_and(|c| is_arabic(*c)) && chars[at] == '“'
}

#[cfg(test)]
mod tests {
    use super::*;

    fn visual(s: &str) -> String {
        let chars: Vec<char> = s.chars().collect();
        order(&chars, 0..chars.len(), rtl(s)).into_iter().map(|(i, _)| chars[i]).collect()
    }

    #[test]
    fn a_word_is_drawn_inside_its_room() {
        let ctx = egui::Context::default();
        crate::theme::setup(&ctx);
        let _ = ctx.run_ui(Default::default(), |_| {});
        for word in ["يَلْقَ", "الهَاتِف", "كِتَاب"] {
            let mut room = egui::Rect::NOTHING;
            let out = ctx.run_ui(Default::default(), |ui| room = wrapped(ui, true, |ui| label(ui, word)).rect);
            let egui::Shape::Text(t) = &out.shapes.last().unwrap().shape else { panic!("no text") };
            let ink = t.galley.mesh_bounds.translate(t.pos.to_vec2());
            assert!(ink.left() > room.left() - 2.0 && ink.right() < room.right() + 2.0, "{word}: {ink:?} in {room:?}");
        }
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
    fn the_stop_of_a_quoted_sentence_is_arabic() {
        assert_eq!(visual("«نعم. Naʿam.»"), "«.نعم Naʿam.»");
        assert_eq!(visual("«هل تعرف؟ Hal taʿrif?» è"), "«تعرف؟ هل Hal taʿrif?» è");
        assert_eq!(visual("«قال: “نعم!” Qāla»"), "«”!نعم“ :قال Qāla»");
        assert_eq!(visual("نعم. Naʿam."), ".نعم Naʿam.");
        assert_eq!(visual("Come: «كـ», «كما kamā», «نعم»"), "Come: «كـ», «كما kamā», «نعم»");
        assert_eq!(visual("La parola كتاب. Poi"), "La parola كتاب. Poi");
        assert_eq!(visual("1. نعم."), ".نعم .1");
        assert!(rtl("نعم، أنا كريم.") && !rtl("وَالمَاء wa l-mā'") && !rtl("«كتاب kitāb» è una parola"));
    }

    #[test]
    fn hidden_vowels_leave_what_a_book_prints() {
        assert_eq!(unvowelled("أَعْرِف مَطْعَمًا مُمْتَازًا، سَيَّارَة، الآن، هٰذَا."), "أعرف مطعمًا ممتازًا، سيّارة، الآن، هذا.");
        assert_eq!(unvowelled("Voilà, perché"), "Voilà, perché");
    }

    #[test]
    fn chinese_lines_do_not_start_with_a_comma() {
        let ctx = egui::Context::default();
        let text = "你好，你好！我们（今天）去，看看。你说：“好，走吧！”他也去，她呢？";
        ctx.run_ui(egui::RawInput::default(), |ui| {
            for width in 60..200 {
                ui.set_max_width(width as f32);
                let WidgetText::LayoutJob(job) = chinese(ui, egui::RichText::new(text).size(18.0)) else { panic!("a layout job") };
                assert_eq!(job.text.replace('\n', ""), text);
                let mut job = LayoutJob::clone(&job);
                job.wrap.max_width = ui.available_width();
                for row in &ui.ctx().fonts_mut(|f| f.layout_job(job)).rows {
                    let row = row.text();
                    assert!(!row.starts_with(|c| CLOSING.contains(c)) && !row.ends_with(|c| OPENING.contains(c)), "{width}: {row}");
                }
            }
        }).textures_delta.clear();
    }

    #[test]
    fn long_arabic_breaks_in_reading_order() {
        let ctx = egui::Context::default();
        let text = "كلمة أولى ثم كلمة ثانية ثم كلمة ثالثة ثم كلمة رابعة";
        ctx.run_ui(egui::RawInput::default(), |ui| {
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
        }).textures_delta.clear();
    }
}
