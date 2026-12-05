//! Arabic on screen. egui joins Arabic letters and draws each Arabic word
//! right to left (it shapes with HarfBuzz), but lays the words of a line out
//! left to right. So before a line is drawn, its right-to-left runs get their
//! words in reverse order, and an Arabic sentence its runs too, as the
//! Unicode bidirectional algorithm would. The text itself (for speech,
//! answers and files) stays in its logical order.

use std::borrow::Cow;

use eframe::egui::RichText;

/// `RichText::new`, with Arabic words put in the order they are read.
pub fn rich(text: impl Into<String>) -> RichText {
    let text = text.into();
    match visual(&text) {
        Cow::Borrowed(_) => RichText::new(text),
        Cow::Owned(v) => RichText::new(v),
    }
}

/// Drawn with the Arabic font, so one run for egui: letters, vowel marks and
/// Arabic punctuation (، ؟ ؛).
fn is_arabic(c: char) -> bool {
    matches!(c, '\u{0600}'..='\u{06FF}' | '\u{FB50}'..='\u{FDFF}' | '\u{FE70}'..='\u{FEFF}')
}

/// The line as egui must lay it out left to right; text with no Arabic comes
/// back as it is.
pub fn visual(text: &str) -> Cow<'_, str> {
    if !text.chars().any(is_arabic) {
        return Cow::Borrowed(text);
    }
    Cow::Owned(text.split('\n').map(visual_line).collect::<Vec<_>>().join("\n"))
}

fn visual_line(line: &str) -> String {
    // Tokens: an Arabic word (egui keeps it whole and right to left), or one
    // other character. Each with its direction: Some(true) right to left,
    // Some(false) left to right (letters, digits), None neutral.
    let mut tokens: Vec<(String, Option<bool>)> = Vec::new();
    for c in line.chars() {
        if is_arabic(c) {
            match tokens.last_mut() {
                Some((t, Some(true))) => t.push(c),
                _ => tokens.push((c.to_string(), Some(true))),
            }
        } else {
            tokens.push((c.to_string(), c.is_alphanumeric().then_some(false)));
        }
    }
    let base_rtl = tokens.iter().find_map(|t| t.1).unwrap_or(false);
    // A neutral between two runs of one direction takes it, else the line's.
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
    let mut runs: Vec<(bool, Vec<String>)> = Vec::new();
    for ((t, _), rtl) in tokens.into_iter().zip(resolved) {
        match runs.last_mut() {
            Some((d, run)) if *d == rtl => run.push(t),
            _ => runs.push((rtl, vec![t])),
        }
    }
    if base_rtl {
        runs.reverse();
    }
    let mirror = |t: String| match t.as_str() {
        "(" => ")".to_string(),
        ")" => "(".to_string(),
        "«" => "»".to_string(),
        "»" => "«".to_string(),
        "[" => "]".to_string(),
        "]" => "[".to_string(),
        _ => t,
    };
    let mut out = String::new();
    for (rtl, run) in runs {
        if rtl {
            out.extend(run.into_iter().rev().map(mirror));
        } else {
            out.extend(run);
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn arabic_words_read_right_to_left() {
        // One word: egui draws it right to left by itself.
        assert_eq!(visual("سلام"), "سلام");
        assert_eq!(visual("Ciao"), "Ciao");
        // Two words: the second goes on the left.
        assert_eq!(visual("شكرا جزيلا"), "جزيلا شكرا");
        // A sentence with a name and a number in it, the stop at its end (left).
        assert_eq!(visual("أنا Marco، عمري 25 سنة."), ".سنة 25 عمري ،Marco أنا");
    }

    #[test]
    fn a_sentence_of_another_language_keeps_its_order() {
        assert_eq!(visual("Si dice شكرا جزيلا, alla lettera."), "Si dice جزيلا شكرا, alla lettera.");
        assert_eq!(visual("Due righe:\nشكرا جزيلا"), "Due righe:\nجزيلا شكرا");
    }
}
