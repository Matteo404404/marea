//! Sound in the phone version, in the place of `audio.rs`: the phone's own
//! voices, through the browser's speech synthesis (web/marea.js). A browser
//! gives no sound file, so a "file" here is only the name of something to
//! say, and sentences are spoken one at a time.

use std::cell::Cell;
use std::collections::BTreeMap;
use std::path::{Path, PathBuf};

use eframe::egui;
use wasm_bindgen::prelude::*;

use crate::i18n::trf;
use crate::model::voice_of;
use crate::time::Duration;

#[wasm_bindgen(js_namespace = marea)]
extern "C" {
    fn has_voice(lang: &str) -> bool;
    /// `sex`: "f" or "m" for a dialogue's speaker, else empty.
    fn speak(text: &str, lang: &str, sex: &str, rate: f32);
    fn speaking() -> bool;
    fn hush();
    /// Why the last sentence was not spoken, once.
    fn speech_error() -> Option<String>;
}

#[derive(Default)]
pub struct Player {
    pub controllable: bool,
    pub paused: bool,
    pub file: Option<PathBuf>,
    pub lead: Duration,
}

impl Player {
    pub fn available() -> bool {
        true
    }

    /// Says what `Voices::speech_file` named.
    pub fn play(&mut self, file: &Path, _speed: f32) -> Result<(), String> {
        let name = file.to_string_lossy();
        let mut parts = name.splitn(3, '|');
        if let (Some(code), Some(rate), Some(text)) = (parts.next(), parts.next(), parts.next()) {
            speak(text, &locale(code), code.split_once('+').map_or("", |(_, sex)| sex), rate.parse().unwrap_or(1.0));
        }
        Ok(())
    }

    pub fn busy(&mut self) -> bool {
        speaking()
    }

    pub fn stop(&mut self) {
        hush();
    }

    pub fn wake(&mut self) -> bool {
        true
    }

    pub fn rest(&mut self) -> Option<Duration> {
        None
    }

    pub fn toggle_pause(&mut self) {}

    pub fn seek(&mut self, _secs: f64) {}

    pub fn position(&mut self) -> (f64, f64) {
        (0.0, 0.0)
    }
}

/// "it-IT" for the voice code "it" or "it+f", from its desktop voice's path
/// ("it/it_IT/paola/..."); Latin is read by the Italian voice here too.
fn locale(code: &str) -> String {
    let code = code.split('+').next().unwrap_or(code);
    let path = voice_of(code).map_or("", |(path, ..)| path);
    path.split('/').nth(1).unwrap_or(code).replace('_', "-")
}

pub struct Voices {
    speed: Cell<f32>,
}

impl Voices {
    pub fn new(_dir: PathBuf, _ctx: egui::Context) -> Voices {
        Voices { speed: Cell::new(1.0) }
    }

    pub fn ready(&self, code: &str) -> bool {
        has_voice(&locale(code))
    }

    pub fn set_speed(&self, speed: f32) {
        self.speed.set(speed.clamp(0.5, 2.0));
    }

    pub fn speech_file(&self, code: &str, text: &str) -> Option<PathBuf> {
        Some(format!("{code}|{:.2}|{}", self.speed.get(), text.replace(['[', ']'], "")).into())
    }

    pub fn take_failure(&self, _code: &str) -> Option<String> {
        speech_error().map(|e| trf("The phone's voice did not speak ({0}).", &[&e]))
    }

    pub fn joined(&self, _parts: &[(String, String)]) -> Option<Result<(PathBuf, Vec<f64>), String>> {
        None
    }

    pub fn prepare(&self, _code: &str, _texts: &[String]) {}

    pub fn fetch_second(&self, _ctx: &egui::Context) {}
}

pub fn sentence_at(_starts: &[f64], _secs: f64) -> usize {
    0
}

/// Recordings are linked on a computer only.
pub fn scan_audio_dir(_dir: &Path) -> BTreeMap<u32, PathBuf> {
    BTreeMap::new()
}
