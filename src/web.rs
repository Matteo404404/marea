//! The phone version: the same app in a browser page (web/README.md). What a
//! browser does its own way is here: the start, the course texts fetched one
//! language at a time, the files kept in the page's storage, and the progress
//! file taken to another device and back. The voices are in `web_audio.rs`;
//! the page's side of all this is `web/marea.js`.

use std::cell::RefCell;
use std::collections::BTreeSet;

use eframe::egui;
use eframe::web_sys;
use wasm_bindgen::prelude::*;
use wasm_bindgen_futures::spawn_local;

use crate::app::App;
use crate::i18n::{in_sentence, tr, trf};
use crate::model::{LANGS, lang_name};
use crate::store::{self, Saved};
use crate::theme::{self, BAD, GOOD, GOOD_SOFT, medium, muted};

#[wasm_bindgen(js_namespace = marea)]
extern "C" {
    /// The texts of these files of the site, or why they could not be fetched.
    #[wasm_bindgen(catch)]
    async fn texts(paths: Vec<String>) -> Result<JsValue, JsValue>;
    #[wasm_bindgen(catch)]
    fn write(name: &str, text: &str) -> Result<(), JsValue>;
    fn read(name: &str) -> Option<String>;
    fn remove(name: &str);
    fn names() -> Vec<String>;
    /// Hands a file to the person: the phone's share sheet, else a download.
    fn give(name: &str, text: &str);
    /// The text of a file the person chooses.
    #[wasm_bindgen(catch)]
    async fn choose() -> Result<JsValue, JsValue>;
    /// The app is drawn, or why it is not.
    fn started(error: Option<String>);
}

/// What web/build.py lists of `content/`: every lesson file with only its
/// lessons' numbers and titles, and the names of the books' files.
#[derive(Default, serde::Deserialize)]
struct Index {
    courses: Vec<(String, String)>,
    books: Vec<String>,
}

#[derive(Default)]
struct State {
    index: Index,
    /// The files asked for, the ones come and not yet read, the ones read.
    asked: BTreeSet<String>,
    come: Vec<(String, String)>,
    read: BTreeSet<String>,
    failed: Option<String>,
    /// A progress file chosen by the person, waiting for their yes.
    chosen: Option<Result<Box<Saved>, String>>,
}

thread_local! {
    static STATE: RefCell<State> = RefCell::default();
}

fn state<R>(f: impl FnOnce(&mut State) -> R) -> R {
    STATE.with(|s| f(&mut s.borrow_mut()))
}

fn words(e: JsValue) -> String {
    e.as_string().or_else(|| js_sys_message(&e)).unwrap_or_else(|| "?".into())
}

fn js_sys_message(e: &JsValue) -> Option<String> {
    e.dyn_ref::<web_sys::js_sys::Error>().map(|e| String::from(e.message()))
}

pub fn start() {
    spawn_local(async {
        started(run().await.err().map(words));
    });
}

async fn run() -> Result<(), JsValue> {
    let index = fetch(vec!["index.json".into()]).await?.remove(0);
    let index = serde_json::from_str(&index).map_err(|e| JsValue::from(e.to_string()))?;
    state(|s| s.index = index);
    let canvas = web_sys::window()
        .and_then(|w| w.document())
        .and_then(|d| d.get_element_by_id("canvas"))
        .ok_or("no canvas")?
        .dyn_into::<web_sys::HtmlCanvasElement>()?;
    eframe::WebRunner::new()
        .start(
            canvas,
            eframe::WebOptions::default(),
            Box::new(|cc| {
                theme::setup(&cc.egui_ctx);
                theme::touch(&cc.egui_ctx);
                Ok(Box::new(App::new(&cc.egui_ctx, None, None)))
            }),
        )
        .await
}

async fn fetch(paths: Vec<String>) -> Result<Vec<String>, JsValue> {
    let got = texts(paths).await?;
    Ok(web_sys::js_sys::Array::from(&got).iter().filter_map(|t| t.as_string()).collect())
}

/// The built-in lesson files as they are before a language is fetched.
pub fn index() -> Vec<(String, String)> {
    state(|s| s.index.courses.clone())
}

// ----------------------------------------------------------- course texts

/// The files a learner who reads `base` needs to study `lang`: its three
/// courses, which bring each other's lessons back, and their books.
fn files(s: &State, lang: &str, base: &str) -> Vec<String> {
    let mine = |f: &&String| f.split_once('/').is_some_and(|(l, _)| l == lang);
    let book = |f: &&String| f.ends_with(&format!(".{base}.txt"));
    let lessons = s.index.courses.iter().map(|(f, _)| f).filter(mine);
    lessons.chain(s.index.books.iter().filter(mine).filter(book)).cloned().collect()
}

/// The texts of `lang` are here.
pub fn here(lang: &str, base: &str) -> bool {
    state(|s| files(s, lang, base).iter().all(|f| s.read.contains(f)))
}

fn ask(ctx: &egui::Context, lang: &str, base: &str) {
    let missing = state(|s| {
        let v: Vec<String> = files(s, lang, base).into_iter().filter(|f| !s.asked.contains(f)).collect();
        s.asked.extend(v.iter().cloned());
        v
    });
    if missing.is_empty() {
        return;
    }
    let ctx = ctx.clone();
    spawn_local(async move {
        let got = fetch(missing.iter().map(|f| format!("content/{f}")).collect()).await;
        state(|s| match got {
            Ok(texts) => s.come.extend(missing.into_iter().zip(texts)),
            Err(e) => {
                s.asked.retain(|f| !missing.contains(f));
                s.failed = Some(words(e));
            }
        });
        ctx.request_repaint();
    });
}

impl App {
    /// Takes in the texts that came and asks for the ones still needed: the
    /// language studied, the one of an open level test, the ones with
    /// sentences in review. True when the language on screen is here.
    pub fn texts_here(&mut self, ctx: &egui::Context) -> bool {
        let come = state(|s| {
            let come = std::mem::take(&mut s.come);
            s.read.extend(come.iter().map(|(f, _)| f.clone()));
            come
        });
        let (books, lessons): (Vec<_>, Vec<_>) = come.into_iter().partition(|(f, _)| f.contains("/appendix-"));
        self.appendices.extend(books.iter().filter_map(|(_, t)| crate::appendix::parse(t).ok()));
        let (courses, problems) = store::merge_courses(&lessons);
        self.problems.extend(problems);
        for c in courses {
            if let Some(mine) = self.courses.iter_mut().find(|m| m.id == c.id) {
                mine.lessons = c.lessons;
            }
        }

        let base = self.base();
        let active = self.courses.get(self.active()).map(|c| c.lang.clone()).unwrap_or_default();
        let mut langs: BTreeSet<String> = self.saved.cards.keys().filter_map(|k| k.split(['-', '#']).nth(1)).map(String::from).collect();
        let shown = self.placement.as_ref().map_or(active, |p| p.lang.clone());
        langs.insert(shown.clone());
        if state(|s| s.failed.is_none()) {
            langs.iter().for_each(|l| ask(ctx, l, &base));
        }
        here(&shown, &base)
    }

    /// In the place of a screen whose texts are on their way.
    pub fn texts_screen(&mut self, ui: &mut egui::Ui) {
        ui.add_space(ui.available_height() * 0.3);
        ui.vertical_centered(|ui| {
            let Some(why) = state(|s| s.failed.clone()) else {
                ui.spinner();
                crate::script::label(ui, medium(tr("Fetching the lessons…")));
                return;
            };
            crate::script::label(ui, medium(tr("The lessons could not be fetched. The first time you open a language, the phone must be online; then it works offline.")));
            crate::script::label(ui, muted(why).size(13.0));
            ui.add_space(8.0);
            if ui.add(theme::primary(tr("Try again"))).clicked() {
                state(|s| s.failed = None);
            }
        });
    }

    // ------------------------------------------------------------ settings

    /// Settings: which languages this phone can read aloud, and the progress
    /// file, taken to another device or brought from one.
    pub fn phone_cards(&mut self, ui: &mut egui::Ui) {
        let base = self.base();
        theme::card().show(ui, |ui| {
            ui.set_width(ui.available_width());
            crate::script::label(ui, theme::display(tr("Voices")).size(18.0));
            crate::script::label(ui, muted(tr("The phone's own voices read the lessons: nothing to download here. An iPhone has one for every language of the courses. On Android, a language read with an English accent is still without its voice: download it in the phone's settings, Text-to-speech.")).size(14.0));
            ui.add_space(6.0);
            ui.horizontal_wrapped(|ui| {
                for l in LANGS.iter().filter(|l| self.courses.iter().any(|c| c.lang == l.code)) {
                    let name = lang_name(l.code, &base);
                    let (text, fg, bg) = if self.voices.ready(l.code) {
                        (name, GOOD(), GOOD_SOFT())
                    } else {
                        (trf("{0}: no voice", &[&name]), BAD(), theme::soft(BAD()))
                    };
                    let wide = theme::text_width(ui, text.as_str());
                    crate::script::room(ui, wide + 24.0);
                    theme::pill(ui, &text, fg, bg);
                }
            });
        });
        ui.add_space(4.0);

        theme::card().show(ui, |ui| {
            ui.set_width(ui.available_width());
            crate::script::label(ui, theme::display(tr("Your progress")).size(18.0));
            crate::script::label(ui, muted(tr("It is kept on this phone only. Export it to keep a copy or to go on elsewhere: on a computer it is the file progress.json in Marea's folder (Settings, Open the folder), the same one you can import here.")).size(14.0));
            ui.add_space(4.0);
            ui.horizontal_wrapped(|ui| {
                if ui.add(theme::secondary(tr("Export"))).clicked() {
                    match serde_json::to_string_pretty(&self.saved) {
                        Ok(text) => give("progress.json", &text),
                        Err(e) => self.say(e.to_string()),
                    }
                }
                if ui.add(theme::secondary(tr("Import"))).clicked() {
                    let ctx = ui.ctx().clone();
                    spawn_local(async move {
                        if let Ok(text) = choose().await {
                            let text = text.as_string().unwrap_or_default();
                            // Any other JSON would read as an empty progress: only ours has lessons.
                            let read = match Saved::parse(&text) {
                                Ok(_) if !text.contains("\"lessons\"") => Err("lessons?".to_string()),
                                read => read.map(Box::new).map_err(|e| e.to_string()),
                            };
                            state(|s| s.chosen = Some(read));
                            ctx.request_repaint();
                        }
                    });
                }
            });
            for p in &self.problems {
                crate::script::label(ui, egui::RichText::new(p).color(BAD()));
            }
            let Some(chosen) = state(|s| s.chosen.take()) else { return };
            match chosen {
                Err(e) => self.say(trf("This is not a progress file ({0}).", &[&e])),
                Ok(new) => {
                    let done = |s: &Saved| s.lessons.values().filter(|l| l.completed.is_some()).count();
                    crate::script::label(ui, medium(trf("The file has {0} finished lessons, this phone {1}. The file takes the place of what is on this phone.", &[&done(&new), &done(&self.saved)])));
                    let mut answer = None;
                    ui.horizontal_wrapped(|ui| {
                        if ui.add(theme::primary(tr("Replace"))).clicked() {
                            answer = Some(true);
                        }
                        if ui.add(theme::ghost(tr("Cancel"))).clicked() {
                            answer = Some(false);
                        }
                    });
                    match answer {
                        None => state(|s| s.chosen = Some(Ok(new))),
                        Some(false) => {}
                        Some(true) => {
                            self.stop_audio();
                            self.session = None;
                            self.saved = *new;
                            crate::script::hide_vowels(self.saved.hide_vowels);
                            self.mark_dirty();
                            self.say(tr("Progress imported."));
                        }
                    }
                }
            }
        });
        ui.add_space(4.0);
    }

    /// No voice for `lang` on this phone: where to get one.
    pub fn no_voice(&self, ui: &mut egui::Ui, lang: &str) {
        let name = in_sentence(&lang_name(lang, &self.base()));
        crate::script::label(ui, muted(trf("This phone has no voice for {0}: add one in its settings, then open Marea again. Meanwhile, read the sentences aloud yourself.", &[&name])).size(13.5));
    }
}

// ------------------------------------------------------------------ files

/// The few calls `store.rs` makes to `std::fs`, on the page's storage: a
/// file's path is its name there.
pub mod fs {
    use std::io::{Error, ErrorKind, Result};
    use std::path::{Path, PathBuf};

    fn name(path: &Path) -> std::borrow::Cow<'_, str> {
        path.to_string_lossy()
    }

    pub fn read_to_string(path: impl AsRef<Path>) -> Result<String> {
        super::read(&name(path.as_ref())).ok_or_else(|| ErrorKind::NotFound.into())
    }

    pub fn write(path: impl AsRef<Path>, text: impl AsRef<str>) -> Result<()> {
        super::write(&name(path.as_ref()), text.as_ref()).map_err(|e| Error::other(super::words(e)))
    }

    pub fn copy(from: impl AsRef<Path>, to: impl AsRef<Path>) -> Result<()> {
        write(to, read_to_string(from)?)
    }

    pub fn rename(from: impl AsRef<Path>, to: impl AsRef<Path>) -> Result<()> {
        copy(&from, to)?;
        super::remove(&name(from.as_ref()));
        Ok(())
    }

    pub fn create_dir_all(_: impl AsRef<Path>) -> Result<()> {
        Ok(())
    }

    pub struct Entry(PathBuf);

    impl Entry {
        pub fn path(&self) -> PathBuf {
            self.0.clone()
        }
    }

    pub fn read_dir(dir: impl AsRef<Path>) -> Result<impl Iterator<Item = Result<Entry>>> {
        let dir = dir.as_ref().to_path_buf();
        Ok(super::names().into_iter().map(PathBuf::from).filter(move |p| p.parent() == Some(&dir)).map(|p| Ok(Entry(p))))
    }
}
