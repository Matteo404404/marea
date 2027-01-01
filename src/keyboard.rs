//! Typing a language the keyboard lacks. Above the answer fields, a row of the
//! language's letters (shift for capitals) and, on request, a whole keyboard
//! on screen; Vietnamese tone marks go on the vowel before the cursor. For
//! another script (Russian, Arabic) the Latin keys type it phonetically. The
//! app asks the system which keyboard is set (Windows, macOS, and on Linux
//! Hyprland, Sway, GNOME, KDE or X11): when it already types the language, the
//! helpers step aside; whatever the system says, letters already in the
//! language's script are always left as typed.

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
fn first_id() -> egui::Id {
    egui::Id::new("keyboard-first-field")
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
            None if key == BACKSPACE => head.chars().take(head.chars().count().saturating_sub(1)).collect(),
            None => head + &key,
        };
        state.cursor.set_char_range(Some(CCursorRange::one(CCursor::new(head.chars().count()))));
        egui::TextEdit::store_state(&ctx, id, state);
        *text = head + &tail;
        ctx.memory_mut(|m| m.request_focus(id));
    }
    // egui would lay Arabic words out left to right: its own text, cursor and
    // selection are hidden, and script::finish_field draws them in reading order.
    let rtl = lang == "ar" || text.chars().any(crate::script::is_arabic);
    let moves = if rtl { crate::script::take_arrows(ui, id) } else { Vec::new() };
    let out = if rtl {
        ui.scope(|ui| {
            let v = ui.visuals_mut();
            v.text_cursor.stroke.color = egui::Color32::TRANSPARENT;
            v.selection.bg_fill = egui::Color32::TRANSPARENT;
            build(text).id(id).text_color(egui::Color32::TRANSPARENT).show(ui)
        })
        .inner
    } else {
        build(text).id(id).show(ui)
    };
    // A phone's keyboard may hold a word open while it is typed, and changes it
    // itself until it gives it: converted only then, or when the field is left.
    let held = ui.input(|i| i.events.iter().any(|e| matches!(e, egui::Event::Ime(egui::ImeEvent::Preedit { text, .. }) if !text.is_empty())));
    if (out.response.changed() && !held || out.response.lost_focus()) && matches!(lang, "ru" | "ar") {
        // Convert what is left of the cursor, so the cursor stays after it.
        let len = text.chars().count();
        let at = out.cursor_range.map_or(len, |r| r.primary.index.0.min(len));
        let head: String = text.chars().take(at).collect();
        let new = retype(lang, &head);
        if new != head {
            let tail: String = text.chars().skip(at).collect();
            let mut state = out.state.clone();
            state.cursor.set_char_range(Some(CCursorRange::one(CCursor::new(new.chars().count()))));
            egui::TextEdit::store_state(&ctx, id, state);
            *text = new + &tail;
        }
    }
    if rtl {
        crate::script::finish_field(ui, &out, id, text, &moves);
    }
    // A phone's keyboard has just taken half of the screen: the field stays in sight.
    if crate::theme::phone() && out.response.has_focus() {
        let (seen, now) = (egui::Id::new("keyboard-field-in-sight"), (id, ctx.content_rect().height() as i32));
        if ctx.data(|d| d.get_temp(seen)) != Some(now) {
            ctx.data_mut(|d| d.insert_temp(seen, now));
            out.response.scroll_to_me(Some(egui::Align::Center));
        }
    }
    // The letters go to the field used last while it is on screen, else to the
    // first field of the screen (a search box is never their target).
    if !letters(lang).is_empty() {
        let frame = ctx.cumulative_frame_nr();
        let focused = out.response.has_focus();
        ctx.data_mut(|d| {
            d.insert_temp(id.with("drawn"), frame);
            if d.get_temp::<(egui::Id, u64)>(first_id()).is_none_or(|(_, f)| f != frame) {
                d.insert_temp(first_id(), (id, frame));
            }
            if focused {
                d.insert_temp(last_id(), id);
            }
        });
    }
    out.response.response
}

const BACKSPACE: &str = "\u{8}";

fn type_key(ctx: &egui::Context, key: String) {
    let frame = ctx.cumulative_frame_nr();
    let target = ctx.data(|d| {
        let last = d.get_temp::<egui::Id>(last_id()).filter(|id| d.get_temp::<u64>(id.with("drawn")).is_some_and(|f| f + 1 >= frame));
        last.or_else(|| d.get_temp::<(egui::Id, u64)>(first_id()).map(|(id, _)| id))
    });
    if let Some(target) = target {
        ctx.data_mut(|d| d.insert_temp(pending_id(), (target, key)));
        ctx.request_repaint();
    }
}

/// A key of the row or of the on-screen keyboard.
fn key(ui: &mut egui::Ui, label: &str, width: f32, on: bool) -> egui::Response {
    let fill = if on { crate::theme::ACCENT_SOFT() } else { crate::theme::CARD() };
    ui.add(
        egui::Button::new(egui::RichText::new(label).size(17.0).color(crate::theme::INK()))
            .fill(fill)
            .stroke(egui::Stroke::new(1.0, crate::theme::line_track()))
            .corner_radius(6)
            .min_size(egui::vec2(width, 36.0)),
    )
}

/// The on-screen keyboard's letter rows, as the country's keyboard has them.
fn rows(lang: &str) -> &'static [&'static [&'static str]] {
    match lang {
        "ru" => &[
            &["ё", "й", "ц", "у", "к", "е", "н", "г", "ш", "щ", "з", "х", "ъ"],
            &["ф", "ы", "в", "а", "п", "р", "о", "л", "д", "ж", "э"],
            &["я", "ч", "с", "м", "и", "т", "ь", "б", "ю"],
        ],
        "ar" => &[
            &["ض", "ص", "ث", "ق", "ف", "غ", "ع", "ه", "خ", "ح", "ج", "د"],
            &["ش", "س", "ي", "ب", "ل", "ا", "ت", "ن", "م", "ك", "ط"],
            &["ئ", "ء", "ؤ", "ر", "ى", "ة", "و", "ز", "ظ", "ذ"],
        ],
        "fr" => &[
            &["a", "z", "e", "r", "t", "y", "u", "i", "o", "p"],
            &["q", "s", "d", "f", "g", "h", "j", "k", "l", "m"],
            &["w", "x", "c", "v", "b", "n"],
        ],
        "de" => &[
            &["q", "w", "e", "r", "t", "z", "u", "i", "o", "p", "ü"],
            &["a", "s", "d", "f", "g", "h", "j", "k", "l", "ö", "ä"],
            &["y", "x", "c", "v", "b", "n", "m", "ß"],
        ],
        "es" => &[
            &["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
            &["a", "s", "d", "f", "g", "h", "j", "k", "l", "ñ"],
            &["z", "x", "c", "v", "b", "n", "m"],
        ],
        "pt" => &[
            &["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
            &["a", "s", "d", "f", "g", "h", "j", "k", "l", "ç"],
            &["z", "x", "c", "v", "b", "n", "m"],
        ],
        "it" => &[
            &["q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "è"],
            &["a", "s", "d", "f", "g", "h", "j", "k", "l", "ò", "à", "ù"],
            &["z", "x", "c", "v", "b", "n", "m"],
        ],
        _ => &[
            &["q", "w", "e", "r", "t", "y", "u", "i", "o", "p"],
            &["a", "s", "d", "f", "g", "h", "j", "k", "l"],
            &["z", "x", "c", "v", "b", "n", "m"],
        ],
    }
}

/// Above the answer fields: the language's letters (or a word that the
/// computer's keyboard already types it), the phonetic keys, and the
/// on-screen keyboard when it is open. Its keys type in the field used last.
pub fn bar(ui: &mut egui::Ui, lang: &str) {
    let keys = letters(lang);
    if keys.is_empty() {
        return;
    }
    let ctx = ui.ctx().clone();
    // A phone has a keyboard on screen already, and another over it would leave no room.
    let phone = crate::theme::phone();
    if phone && let (Some(hint), "ru" | "ar") = (layout_hint(lang), lang) {
        crate::script::label(ui, crate::theme::muted(tr("With your usual keyboard, write the sounds: they become the letters of the language. Or add its keyboard in the phone's settings.")).size(13.0));
        crate::script::label(ui, crate::theme::muted(hint).size(13.0));
        return;
    }
    if system_lang() == Some(lang) {
        crate::script::label(ui, crate::theme::muted(tr("Your keyboard is set to this language: type directly.")).size(13.0));
        return;
    }
    // Open by itself for another script; a click on its key keeps the choice.
    let open_id = egui::Id::new(("keyboard-open", lang));
    let mut open = ctx.data(|d| d.get_temp::<bool>(open_id)).unwrap_or(!phone && matches!(lang, "ru" | "ar"));
    let shift_id = egui::Id::new("keyboard-shift");
    let shift = ctx.data(|d| d.get_temp::<bool>(shift_id).unwrap_or(false)) || ui.input(|i| i.modifiers.shift);
    let case = |s: &str| if shift { s.to_uppercase() } else { s.to_string() };
    let mut typed = false;
    ui.horizontal_wrapped(|ui| {
        ui.spacing_mut().item_spacing.x = 4.0;
        // With the keyboard open, only the letters it does not have.
        for k in keys.iter().filter(|k| !open || !rows(lang).iter().any(|r| r.contains(k))) {
            if key(ui, &case(k), 34.0, false).clicked() {
                type_key(&ctx, case(k));
                typed = true;
            }
        }
        if phone {
            return;
        }
        ui.add_space(8.0);
        let label = if open { tr("Hide the keyboard") } else { tr("Keyboard on screen") };
        let room = crate::theme::text_width(ui, egui::RichText::new(format!("⌨  {label}")).size(17.0)) + 20.0;
        crate::script::room(ui, room);
        if key(ui, &format!("⌨  {label}"), 0.0, open).clicked() {
            open = !open;
            ctx.data_mut(|d| d.insert_temp(open_id, open));
        }
    });
    if let Some(hint) = layout_hint(lang) {
        crate::script::label(ui, crate::theme::muted(hint).size(13.0));
    }
    if open {
        crate::theme::card().inner_margin(8).show(ui, |ui| {
            ui.set_width(ui.available_width());
            ui.spacing_mut().item_spacing = egui::vec2(4.0, 4.0);
            // The keys share the row, so a letter needs no room of its own around it.
            ui.spacing_mut().button_padding.x = 2.0;
            let gap = 4.0;
            let widest = rows(lang).iter().map(|r| r.len()).max().unwrap_or(10).max(10) as f32;
            let w = ((ui.available_width() - gap * (widest - 1.0)) / widest).clamp(20.0, 48.0);
            let line = |ui: &mut egui::Ui, n: f32, add: &mut dyn FnMut(&mut egui::Ui)| {
                ui.horizontal(|ui| {
                    ui.add_space(((ui.available_width() - n * (w + gap)) / 2.0).max(0.0));
                    add(ui);
                });
            };
            for row in rows(lang) {
                line(ui, row.len() as f32, &mut |ui| {
                    for k in *row {
                        if key(ui, &case(k), w, false).clicked() {
                            type_key(&ctx, case(k));
                            typed = true;
                        }
                    }
                });
            }
            line(ui, 9.0, &mut |ui| {
                if lang != "ar" && key(ui, "⇧", w * 1.5, shift).clicked() {
                    ctx.data_mut(|d| d.insert_temp(shift_id, !shift));
                }
                if key(ui, tr("space"), w * 5.0, false).clicked() {
                    type_key(&ctx, " ".into());
                }
                if key(ui, "←", w * 1.5, false).on_hover_text(tr("Delete")).clicked() {
                    type_key(&ctx, BACKSPACE.into());
                }
            });
        });
    }
    // A capital from the on-screen shift is for one letter, as on a phone.
    if typed {
        ctx.data_mut(|d| d.insert_temp(shift_id, false));
    }
}

// ------------------------------------------------------- the computer's keyboard

/// The language the computer's keyboard types now, when the system tells.
/// Asked at most every two seconds; on Linux by a helper program, off the
/// drawing thread.
pub fn system_lang() -> Option<&'static str> {
    use std::sync::Mutex;
    use crate::time::{Duration, Instant};
    static NOW: Mutex<(Option<Instant>, Option<&'static str>, bool)> = Mutex::new((None, None, false));
    let mut now = NOW.lock().unwrap_or_else(|e| e.into_inner());
    if now.0.is_none_or(|t| t.elapsed() > Duration::from_secs(2)) && !now.2 {
        now.0 = Some(Instant::now());
        if cfg!(target_os = "linux") {
            now.2 = true;
            std::thread::spawn(|| {
                let found = system_layout().and_then(|s| lang_of(&s));
                let mut now = NOW.lock().unwrap_or_else(|e| e.into_inner());
                (now.1, now.2) = (found, false);
            });
        } else {
            now.1 = system_layout().and_then(|s| lang_of(&s));
        }
    }
    now.1
}

/// A layout's name or code ("Russian", "ru", "com.apple.keylayout.French")
/// to the language it types.
fn lang_of(layout: &str) -> Option<&'static str> {
    const NAMES: &[(&str, &str)] = &[
        ("russian", "ru"), ("ru", "ru"), ("arabic", "ar"), ("ara", "ar"), ("spanish", "es"), ("es", "es"),
        ("latam", "es"), ("french", "fr"), ("fr", "fr"), ("german", "de"), ("de", "de"), ("portuguese", "pt"),
        ("pt", "pt"), ("dutch", "nl"), ("nl", "nl"), ("italian", "it"), ("it", "it"), ("english", "en"),
        ("us", "en"), ("gb", "en"), ("abc", "en"), ("vietnamese", "vi"), ("vn", "vi"), ("chinese", "zh"),
        ("pinyin", "zh"), ("cn", "zh"),
    ];
    let low = layout.to_lowercase();
    let words: Vec<&str> = low.split(|c: char| !c.is_ascii_alphanumeric()).filter(|w| !w.is_empty()).collect();
    words.iter().find_map(|w| NAMES.iter().find(|(n, _)| n == w).map(|(_, code)| *code))
}

#[cfg(target_os = "windows")]
fn system_layout() -> Option<String> {
    #[link(name = "user32")]
    unsafe extern "system" {
        fn GetKeyboardLayout(thread: u32) -> isize;
    }
    // The low word is the language id; its low ten bits the language.
    let hkl = unsafe { GetKeyboardLayout(0) };
    let code = match (hkl & 0x3ff) as u16 {
        0x01 => "ar",
        0x04 => "zh",
        0x07 => "de",
        0x09 => "en",
        0x0a => "es",
        0x0c => "fr",
        0x10 => "it",
        0x13 => "nl",
        0x16 => "pt",
        0x19 => "ru",
        0x2a => "vi",
        _ => return None,
    };
    Some(code.to_string())
}

#[cfg(target_os = "macos")]
fn system_layout() -> Option<String> {
    use std::ffi::{c_char, c_void};
    #[link(name = "Carbon", kind = "framework")]
    unsafe extern "C" {
        fn TISCopyCurrentKeyboardInputSource() -> *mut c_void;
        fn TISGetInputSourceProperty(source: *mut c_void, key: *const c_void) -> *const c_void;
        static kTISPropertyInputSourceID: *const c_void;
    }
    #[link(name = "CoreFoundation", kind = "framework")]
    unsafe extern "C" {
        fn CFStringGetCString(s: *const c_void, buf: *mut c_char, size: isize, encoding: u32) -> u8;
        fn CFRelease(cf: *const c_void);
    }
    // e.g. "com.apple.keylayout.Russian"; asked on the drawing (main) thread.
    unsafe {
        let source = TISCopyCurrentKeyboardInputSource();
        if source.is_null() {
            return None;
        }
        let id = TISGetInputSourceProperty(source, kTISPropertyInputSourceID);
        let mut buf = [0 as c_char; 256];
        let ok = !id.is_null() && CFStringGetCString(id, buf.as_mut_ptr(), buf.len() as isize, 0x0800_0100) != 0;
        CFRelease(source);
        ok.then(|| std::ffi::CStr::from_ptr(buf.as_ptr()).to_string_lossy().into_owned())
    }
}

#[cfg(target_os = "linux")]
fn system_layout() -> Option<String> {
    use std::process::Command;
    let run = |cmd: &str, args: &[&str]| -> Option<String> {
        let out = Command::new(cmd).args(args).output().ok()?;
        out.status.success().then(|| String::from_utf8_lossy(&out.stdout).into_owned())
    };
    let env = |k: &str| std::env::var_os(k).is_some();
    if env("HYPRLAND_INSTANCE_SIGNATURE") {
        let v: serde_json::Value = serde_json::from_str(&run("hyprctl", &["devices", "-j"])?).ok()?;
        let keyboards = v["keyboards"].as_array()?;
        let main = keyboards.iter().find(|k| k["main"] == true).or(keyboards.first())?;
        return main["active_keymap"].as_str().map(String::from);
    }
    if env("SWAYSOCK") {
        let v: serde_json::Value = serde_json::from_str(&run("swaymsg", &["-t", "get_inputs", "-r"])?).ok()?;
        return v.as_array()?.iter().find(|i| i["type"] == "keyboard")?["xkb_active_layout_name"].as_str().map(String::from);
    }
    // GNOME: the source in use is the first of the recently used ones.
    if let Some(s) = run("gsettings", &["get", "org.gnome.desktop.input-sources", "mru-sources"])
        .filter(|s| s.contains('('))
        .or_else(|| run("gsettings", &["get", "org.gnome.desktop.input-sources", "sources"]).filter(|s| s.contains('(')))
    {
        return s.split("'").nth(3).map(String::from);
    }
    // KDE: the index in use, in the list of kxkbrc.
    if let Some(i) = ["qdbus6", "qdbus"].iter().find_map(|q| run(q, &["org.kde.keyboard", "/Layouts", "getLayout"])) {
        let rc = std::fs::read_to_string(std::env::var("HOME").ok()? + "/.config/kxkbrc").ok()?;
        let list = rc.lines().find_map(|l| l.strip_prefix("LayoutList="))?;
        return list.split(',').nth(i.trim().parse().ok()?).map(String::from);
    }
    // X11: the first layout (which one is active needs a helper X does not ship).
    let q = run("setxkbmap", &["-query"])?;
    q.lines().find_map(|l| l.strip_prefix("layout:")).and_then(|l| l.trim().split(',').next()).map(String::from)
}

#[cfg(not(any(target_os = "windows", target_os = "macos", target_os = "linux")))]
fn system_layout() -> Option<String> {
    None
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
        ctx.run_ui(input, |ui| {
            id = ui.id().with(("answer", 0));
            field(ui, lang, text, 0, |t| egui::TextEdit::singleline(t));
        }).textures_delta.clear();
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
        // The on-screen backspace takes the letter before the cursor.
        ctx.data_mut(|d| d.insert_temp(pending_id(), (id, BACKSPACE.to_string())));
        frame(&ctx, "ru", &mut ru, vec![]);
        assert_eq!(ru, "приве");
    }

    // macOS answers on the main thread only; the app asks from there.
    #[test]
    #[cfg(not(target_os = "macos"))]
    fn the_system_names_its_keyboard_or_stays_silent() {
        let found = system_layout();
        println!("system keyboard: {found:?} -> {:?}", found.as_deref().and_then(lang_of));
    }

    #[test]
    fn arrows_move_on_what_an_arabic_field_shows() {
        let ctx = egui::Context::default();
        let mut text = "سلام عليكم".to_string();
        let len = text.chars().count();
        let id = frame(&ctx, "ar", &mut text, vec![]);
        ctx.memory_mut(|m| m.request_focus(id));
        frame(&ctx, "ar", &mut text, vec![]);
        let key = |k| egui::Event::Key { key: k, physical_key: None, pressed: true, repeat: false, modifiers: egui::Modifiers::NONE };
        let at = |ctx: &egui::Context| egui::TextEdit::load_state(ctx, id).and_then(|s| s.cursor.char_range()).map(|r| r.primary.index.0);
        // The end of an Arabic line is on its left: the right arrow goes back.
        frame(&ctx, "ar", &mut text, vec![key(egui::Key::ArrowRight)]);
        let back = at(&ctx).unwrap();
        assert!(back < len, "{back}");
        frame(&ctx, "ar", &mut text, vec![key(egui::Key::ArrowLeft)]);
        assert_eq!(at(&ctx), Some(len));
        assert_eq!(text, "سلام عليكم");
    }

    #[test]
    fn layouts_name_their_language() {
        assert_eq!(lang_of("English (US)"), Some("en"));
        assert_eq!(lang_of("Russian"), Some("ru"));
        assert_eq!(lang_of("com.apple.keylayout.Russian-Phonetic"), Some("ru"));
        assert_eq!(lang_of("com.apple.keylayout.Italian-Pro"), Some("it"));
        assert_eq!(lang_of("ara"), Some("ar"));
        assert_eq!(lang_of("Spanish (Latin American)"), Some("es"));
        assert_eq!(lang_of("com.apple.keylayout.ABC"), Some("en"));
        assert_eq!(lang_of("keylayout"), None);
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
