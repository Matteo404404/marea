//! Typing a language the keyboard lacks. Above the answer fields, a row of the
//! language's letters (shift for capitals); Vietnamese tone marks go on the
//! vowel before the cursor. For another script (Russian, Arabic) the Latin keys
//! type it phonetically, while a keyboard already set to that script is left
//! alone: the app reads what the keys produce, so it follows whatever layout
//! the computer has, with no setting to choose.

use eframe::egui;
use egui::text::{CCursor, CCursorRange};

use crate::i18n::tr;

/// The letters offered above the fields; empty for a language a plain
/// keyboard already types (English) or whose answers it accepts in Latin
/// letters (Chinese, through pinyin).
pub fn letters(lang: &str) -> &'static [&'static str] {
    match lang {
        "es" => &["á", "é", "í", "ó", "ú", "ü", "ñ", "¿", "¡"],
        "fr" => &["à", "â", "ç", "é", "è", "ê", "ë", "î", "ï", "ô", "ù", "û", "œ", "«", "»"],
        "de" => &["ä", "ö", "ü", "ß"],
        "pt" => &["á", "à", "â", "ã", "ç", "é", "ê", "í", "ó", "ô", "õ", "ú"],
        "nl" => &["é", "ë", "è", "ï", "ö", "ü"],
        "it" => &["à", "è", "é", "ì", "ò", "ù"],
        "la" => &["ā", "ē", "ī", "ō", "ū", "ȳ"],
        "vi" => &["ă", "â", "đ", "ê", "ô", "ơ", "ư", TONES[1], TONES[2], TONES[3], TONES[4], TONES[5]],
        "ru" => &["ж", "ч", "ш", "щ", "ц", "х", "ы", "э", "ю", "я", "ё", "й", "ь", "ъ"],
        "ar" => &[
            "ا", "ب", "ت", "ث", "ج", "ح", "خ", "د", "ذ", "ر", "ز", "س", "ش", "ص", "ض", "ط", "ظ", "ع", "غ", "ف", "ق",
            "ك", "ل", "م", "ن", "ه", "و", "ي", "ء", "أ", "إ", "آ", "ؤ", "ئ", "ة", "ى",
        ],
        _ => &[],
    }
}

/// How the Latin keys type the language, for the line under the letters.
pub fn layout_hint(lang: &str) -> Option<&'static str> {
    match lang {
        "ru" => Some("sh ш · shh щ · ch ч · zh ж · c ц · kh x х · y ы · j й · ja я · ju ю · jo ё · e' э · ' ь · '' ъ"),
        "ar" => Some("aa ا · ii ي · uu و · th ث · kh 5 خ · dh ذ · sh ش · g 3' غ · 2 ء · 3 ع · 7 H ح · 6 T ط · 9 S ص · 8 q ق · D 9' ض · Z 6' ظ · h' ة · y' ى · a2 أ"),
        "vi" => Some(tr("Tone marks go on the vowel just before the cursor.")),
        _ => None,
    }
}

// Vietnamese: each vowel with its five tones, in the order of TONES.
const TONES: [&str; 6] = ["", "◌̀", "◌́", "◌̉", "◌̃", "◌̣"];
const VI_VOWELS: [&str; 12] = [
    "aàáảãạ", "ăằắẳẵặ", "âầấẩẫậ", "eèéẻẽẹ", "êềếểễệ", "iìíỉĩị", "oòóỏõọ", "ôồốổỗộ", "ơờớởỡợ", "uùúủũụ", "ưừứửữự",
    "yỳýỷỹỵ",
];

/// Puts tone `t` (1–5) on the last vowel of `s`; the same tone again takes it off.
fn put_tone(s: &str, t: usize) -> String {
    let mut chars: Vec<char> = s.chars().collect();
    for c in chars.iter_mut().rev() {
        let upper = c.is_uppercase();
        let low = c.to_lowercase().next().unwrap_or(*c);
        if let Some(row) = VI_VOWELS.iter().find(|r| r.contains(low)) {
            let row: Vec<char> = row.chars().collect();
            let now = row.iter().position(|&x| x == low).unwrap_or(0);
            let v = row[if now == t { 0 } else { t }];
            *c = if upper { v.to_uppercase().next().unwrap_or(v) } else { v };
            break;
        }
    }
    chars.into_iter().collect()
}

/// Latin keys to the language's own letters (Russian, Arabic); every other
/// character, including letters already in that script, stays as typed.
pub fn retype(lang: &str, s: &str) -> String {
    let (single, pairs): (Keys, Pairs) = match lang {
        "ru" => (RU, RU_PAIRS),
        "ar" => (AR, AR_PAIRS),
        _ => return s.to_string(),
    };
    let mut out: Vec<char> = Vec::new();
    for c in s.chars() {
        if !(c.is_ascii_alphanumeric() || c == '\'') {
            out.push(c);
            continue;
        }
        // Russian ignores case for its keys and gives it back; Arabic uses it.
        let key = if lang == "ru" { c.to_ascii_lowercase() } else { c };
        let prev = out.last().copied();
        let prev_low = prev.map(|p| p.to_lowercase().next().unwrap_or(p));
        if lang == "ar" && "aiueo".contains(key) && !prev.is_some_and(is_arabic) {
            // A vowel at the start of a word sits on an alif.
            out.push('ا');
            continue;
        }
        if let Some(&(_, _, to)) = pairs.iter().find(|(p, k, _)| Some(*p) == prev_low && *k == key) {
            let upper = prev.is_some_and(char::is_uppercase);
            out.pop();
            out.push(if upper { to.to_uppercase().next().unwrap_or(to) } else { to });
        } else if let Some(&(_, to)) = single.iter().find(|(k, _)| *k == key) {
            // A short vowel shows only while it may still become long (aa, ii, uu);
            // the next letter drops it, as Arabic spelling does.
            if out.last().is_some_and(|&p| SHORT.contains(&p)) && !SHORT.contains(&to) {
                out.pop();
            }
            out.push(if c.is_ascii_uppercase() && lang == "ru" { to.to_uppercase().next().unwrap_or(to) } else { to });
        } else {
            out.push(c);
        }
    }
    if lang == "ar" {
        // and so does a space or a stop (not the end: the next key may lengthen it).
        let mut i = 0;
        while i < out.len() {
            if SHORT.contains(&out[i]) && out.get(i + 1).is_some_and(|&n| !is_arabic(n)) {
                out.remove(i);
            } else {
                i += 1;
            }
        }
    }
    out.into_iter().collect()
}

const SHORT: [char; 3] = ['\u{064E}', '\u{0650}', '\u{064F}'];

fn is_arabic(c: char) -> bool {
    ('\u{0600}'..='\u{06FF}').contains(&c)
}

/// A key and its letter; a letter, the key after it and the letter they make.
type Keys = &'static [(char, char)];
type Pairs = &'static [(char, char, char)];

const RU: &[(char, char)] = &[
    ('a', 'а'), ('b', 'б'), ('v', 'в'), ('w', 'в'), ('g', 'г'), ('d', 'д'), ('e', 'е'), ('z', 'з'), ('i', 'и'),
    ('j', 'й'), ('k', 'к'), ('l', 'л'), ('m', 'м'), ('n', 'н'), ('o', 'о'), ('p', 'п'), ('r', 'р'), ('s', 'с'),
    ('t', 'т'), ('u', 'у'), ('f', 'ф'), ('h', 'х'), ('x', 'х'), ('c', 'ц'), ('y', 'ы'), ('\'', 'ь'),
];
const RU_PAIRS: &[(char, char, char)] = &[
    ('с', 'h', 'ш'), ('ш', 'h', 'щ'), ('ц', 'h', 'ч'), ('з', 'h', 'ж'), ('к', 'h', 'х'), ('й', 'a', 'я'), ('й', 'u', 'ю'),
    ('й', 'o', 'ё'), ('ы', 'a', 'я'), ('ы', 'u', 'ю'), ('ы', 'o', 'ё'), ('е', '\'', 'э'), ('ь', '\'', 'ъ'),
];
const AR: &[(char, char)] = &[
    ('a', '\u{064E}'), ('e', '\u{0650}'), ('i', '\u{0650}'), ('u', '\u{064F}'), ('o', '\u{064F}'), ('A', 'ا'), ('b', 'ب'), ('t', 'ت'), ('T', 'ط'), ('j', 'ج'), ('H', 'ح'), ('x', 'خ'), ('d', 'د'),
    ('D', 'ض'), ('r', 'ر'), ('z', 'ز'), ('Z', 'ظ'), ('s', 'س'), ('S', 'ص'), ('g', 'غ'), ('f', 'ف'), ('q', 'ق'),
    ('k', 'ك'), ('l', 'ل'), ('m', 'م'), ('n', 'ن'), ('h', 'ه'), ('w', 'و'), ('y', 'ي'), ('2', 'ء'), ('3', 'ع'), ('5', 'خ'), ('6', 'ط'), ('7', 'ح'), ('8', 'ق'), ('9', 'ص'),
];
const AR_PAIRS: &[(char, char, char)] = &[
    ('\u{064E}', 'a', 'ا'), ('\u{0650}', 'i', 'ي'), ('\u{0650}', 'e', 'ي'), ('\u{064F}', 'u', 'و'), ('\u{064F}', 'o', 'و'),
    ('ت', 'h', 'ث'), ('ك', 'h', 'خ'), ('د', 'h', 'ذ'), ('س', 'h', 'ش'), ('ع', '\'', 'غ'), ('ط', '\'', 'ظ'),
    ('ص', '\'', 'ض'), ('ه', '\'', 'ة'), ('ي', '\'', 'ى'), ('ا', '2', 'أ'), ('ا', '\'', 'إ'), ('ي', '2', 'ئ'),
    ('و', '2', 'ؤ'), ('أ', '\'', 'آ'),
];

fn pending_id() -> egui::Id {
    egui::Id::new("keyboard-pending")
}
fn last_id() -> egui::Id {
    egui::Id::new("keyboard-last-field")
}

/// An answer field in `lang`, made by `build`: takes a letter clicked in the
/// row above it, and turns Latin keys into the language's script. `salt`
/// names the field among its neighbours.
pub fn field(
    ui: &mut egui::Ui,
    lang: &str,
    text: &mut String,
    salt: impl std::hash::Hash + std::fmt::Debug,
    build: impl for<'a> FnOnce(&'a mut String) -> egui::TextEdit<'a>,
) -> egui::Response {
    let id = ui.id().with(("answer", salt));
    let ctx = ui.ctx().clone();
    if let Some((target, key)) = ctx.data(|d| d.get_temp::<(egui::Id, String)>(pending_id()))
        && target == id
    {
        ctx.data_mut(|d| d.remove::<(egui::Id, String)>(pending_id()));
        let mut state = egui::TextEdit::load_state(&ctx, id).unwrap_or_default();
        let len = text.chars().count();
        let at = state.cursor.char_range().map_or(len, |r| r.primary.index.0.min(len));
        let (head, tail): (String, String) = (text.chars().take(at).collect(), text.chars().skip(at).collect());
        let head = match TONES.iter().position(|t| !t.is_empty() && *t == key) {
            Some(t) => put_tone(&head, t),
            None => head + &key,
        };
        state.cursor.set_char_range(Some(CCursorRange::one(CCursor::new(head.chars().count()))));
        egui::TextEdit::store_state(&ctx, id, state);
        *text = head + &tail;
        ctx.memory_mut(|m| m.request_focus(id));
    }
    let out = build(text).id(id).show(ui);
    if out.response.changed() && matches!(lang, "ru" | "ar") {
        // Convert what is left of the cursor, so the cursor stays after it.
        let len = text.chars().count();
        let at = out.cursor_range.map_or(len, |r| r.primary.index.0.min(len));
        let head: String = text.chars().take(at).collect();
        let new = retype(lang, &head);
        if new != head {
            let tail: String = text.chars().skip(at).collect();
            let mut state = out.state;
            state.cursor.set_char_range(Some(CCursorRange::one(CCursor::new(new.chars().count()))));
            egui::TextEdit::store_state(&ctx, id, state);
            *text = new + &tail;
        }
    }
    if out.response.has_focus() {
        ctx.data_mut(|d| d.insert_temp(last_id(), id));
    }
    out.response.response
}

/// The row of letters for the fields below it; a click types the letter in
/// the field used last (shift for a capital).
pub fn bar(ui: &mut egui::Ui, lang: &str) {
    let keys = letters(lang);
    if keys.is_empty() {
        return;
    }
    ui.horizontal_wrapped(|ui| {
        ui.spacing_mut().item_spacing.x = 4.0;
        let shift = ui.input(|i| i.modifiers.shift);
        for key in keys {
            let shown = if shift { key.to_uppercase() } else { key.to_string() };
            let b = ui.add(egui::Button::new(egui::RichText::new(&shown).size(16.0)).min_size(egui::vec2(30.0, 28.0)));
            if b.clicked()
                && let Some(target) = ui.ctx().data(|d| d.get_temp::<egui::Id>(last_id()))
            {
                ui.ctx().data_mut(|d| d.insert_temp(pending_id(), (target, shown)));
                ui.ctx().request_repaint();
            }
        }
    });
    if let Some(hint) = layout_hint(lang) {
        ui.label(crate::theme::muted(hint).size(13.0));
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn latin_keys_type_russian() {
        assert_eq!(retype("ru", "privet"), "привет");
        assert_eq!(retype("ru", "shhi"), "щи");
        assert_eq!(retype("ru", "Zhenja"), "Женя");
        assert_eq!(retype("ru", "e'to"), "это");
        assert_eq!(retype("ru", "chto"), "что");
        assert_eq!(retype("ru", "skhema"), "схема");
        // Already Cyrillic (a Russian keyboard): untouched, and typing on goes on.
        assert_eq!(retype("ru", "привет"), "привет");
        assert_eq!(retype("ru", "приве") + "", "приве");
        assert_eq!(retype("ru", "с") + "h", "сh");
        assert_eq!(retype("ru", "сh"), "ш");
        assert_eq!(retype("ru", "Hello?"), "Хелло?");
    }

    #[test]
    fn latin_keys_type_arabic() {
        assert_eq!(retype("ar", "salaam"), "سلام");
        assert_eq!(retype("ar", "kitaab"), "كتاب");
        assert_eq!(retype("ar", "3arabii"), "عربي");
        assert_eq!(retype("ar", "mar7abaa"), "مرحبا");
        assert_eq!(retype("ar", "ahlan wa sahlan"), "اهلن و سهلن");
        // Typing on: the short vowel stays until the next key decides.
        assert_eq!(retype("ar", "sa").chars().count(), 2);
        assert_eq!(retype("ar", &(retype("ar", "sa") + "a")), "سا");
        assert_eq!(retype("ar", "مرحبا"), "مرحبا");
        assert_eq!(retype("es", "nino"), "nino");
    }

    /// Runs one frame of a field holding `text`, with `events` typed into it.
    fn frame(ctx: &egui::Context, lang: &str, text: &mut String, events: Vec<egui::Event>) -> egui::Id {
        let mut id = egui::Id::NULL;
        let input = egui::RawInput { events, ..Default::default() };
        let _ = ctx.run_ui(input, |ui| {
            id = ui.id().with(("answer", 0));
            field(ui, lang, text, 0, |t| egui::TextEdit::singleline(t));
        });
        id
    }

    #[test]
    fn a_clicked_letter_and_latin_keys_reach_the_field() {
        let ctx = egui::Context::default();
        let mut text = "caf".to_string();
        let id = frame(&ctx, "fr", &mut text, vec![]);
        ctx.data_mut(|d| d.insert_temp(pending_id(), (id, "é".to_string())));
        frame(&ctx, "fr", &mut text, vec![]);
        assert_eq!(text, "café");
        // The field kept the focus, so typing goes on after the letter.
        frame(&ctx, "fr", &mut text, vec![egui::Event::Text("s".into())]);
        assert_eq!(text, "cafés");

        let mut ru = String::new();
        let id = frame(&ctx, "ru", &mut ru, vec![]);
        ctx.memory_mut(|m| m.request_focus(id));
        for key in ["p", "r", "i", "v", "e", "t"] {
            frame(&ctx, "ru", &mut ru, vec![egui::Event::Text(key.into())]);
        }
        assert_eq!(ru, "привет");
    }

    #[test]
    fn tones_go_on_the_last_vowel() {
        assert_eq!(put_tone("Vie", 4), "Viẽ");
        assert_eq!(put_tone("tô", 2), "tố");
        assert_eq!(put_tone("tố", 2), "tô");
        assert_eq!(put_tone("Ă", 5), "Ặ");
        assert_eq!(put_tone("nh", 1), "nh");
    }
}
