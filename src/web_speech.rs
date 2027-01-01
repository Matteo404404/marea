//! Speech recognition in the phone version, in the place of `speech.rs`:
//! whisper.cpp cannot run there, so no language is known and every screen
//! leaves its pronunciation check out, as it does for a language whisper
//! does not know.

use eframe::egui;

pub struct Attempt {
    pub score: f32,
}

pub fn supported(_lang: &str) -> bool {
    false
}

pub fn available(_lang: &str) -> bool {
    false
}

pub fn status() -> String {
    String::new()
}

pub fn recording() -> bool {
    false
}

pub fn prepare(_ctx: &egui::Context) {}

pub fn offer(_ui: &mut egui::Ui, _lang: &str) {}

pub fn check_button(_ui: &mut egui::Ui, _lang: &str, _expected: &str) -> Option<Attempt> {
    None
}
