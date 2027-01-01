// No console window behind the app on Windows (debug builds keep it for messages).
#![cfg_attr(all(windows, not(debug_assertions)), windows_subsystem = "windows")]

// The phone version leaves out what only a computer does (the checks of `--check`, recordings).
#![cfg_attr(target_arch = "wasm32", allow(dead_code))]

mod app;
mod appendix;
mod arabic;
#[cfg(not(target_arch = "wasm32"))]
mod audio;
#[cfg(target_arch = "wasm32")]
#[path = "web_audio.rs"]
mod audio;
mod editor;
mod format;
mod i18n;
mod keyboard;
#[cfg(test)]
mod layout;
mod model;
mod placement;
mod script;
mod practice;
mod session;
#[cfg(not(target_arch = "wasm32"))]
mod speech;
#[cfg(target_arch = "wasm32")]
#[path = "web_speech.rs"]
mod speech;
mod store;
mod theme;
#[cfg(not(target_arch = "wasm32"))]
mod update;
#[cfg(target_arch = "wasm32")]
mod web;

// A browser has no clock in `std`: the phone version reads it from the page.
#[cfg(not(target_arch = "wasm32"))]
use std::time;
#[cfg(target_arch = "wasm32")]
use web_time as time;

#[cfg(not(target_arch = "wasm32"))]
use std::path::PathBuf;

#[cfg(not(target_arch = "wasm32"))]
use eframe::egui;

/// `--check <file>...`: parse lesson files and list what is wrong in a
/// built-in lesson (`format::builtin_problems`) and what it still lacks
/// (`format::builtin_gaps`, lines with "gap:"). Exit code 1 when anything is listed.
#[cfg(not(target_arch = "wasm32"))]
fn check(files: &[String]) -> i32 {
    let mut code = 0;
    for f in files {
        let parsed = std::fs::read_to_string(f)
            .map_err(|e| e.to_string())
            .and_then(|s| format::parse_course(&s, ""));
        let problems = match &parsed {
            Ok(c) => c
                .lessons
                .iter()
                .flat_map(|l| [format::builtin_problems(c, l), format::builtin_gaps(c, l)].concat())
                .collect(),
            Err(e) => vec![e.clone()],
        };
        for p in &problems {
            println!("{f}: {p}");
        }
        match parsed {
            Ok(c) if problems.is_empty() => println!("{f}: ok, {} lessons", c.lessons.len()),
            _ => code = 1,
        }
    }
    code
}

/// The phone version, in a browser page (web/README.md).
#[cfg(target_arch = "wasm32")]
fn main() {
    web::start();
}

#[cfg(not(target_arch = "wasm32"))]
fn main() -> eframe::Result {
    let args: Vec<String> = std::env::args().collect();
    if let Some(i) = args.iter().position(|a| a == "--check") {
        std::process::exit(check(&args[i + 1..]));
    }
    if let Some(i) = args.iter().position(|a| a == "--speech-test") {
        std::process::exit(speech::self_test(&args[i + 1..]));
    }
    #[cfg(target_os = "linux")]
    store::refresh_old_launcher();
    let value = |flag: &str| args.iter().position(|a| a == flag).and_then(|i| args.get(i + 1)).cloned();
    let screenshot = value("--screenshot").map(PathBuf::from);
    let open = value("--open");

    // `--size 950x520` checks how a small or tiled window looks.
    let size = value("--size")
        .and_then(|s| s.split_once('x').and_then(|(w, h)| Some([w.parse().ok()?, h.parse().ok()?])))
        .unwrap_or([1280.0, 820.0]);
    let mut viewport = egui::ViewportBuilder::default()
        .with_title("Marea")
        // A screenshot run gets its own id, so a tiling compositor can be told
        // to float it at the requested size without touching the real app.
        .with_app_id(if screenshot.is_some() { "marea-shot" } else { "marea" })
        .with_inner_size(size)
        .with_min_inner_size([900.0, 600.0]);
    // The window and taskbar icon; the Windows exe and the macOS bundle carry
    // theirs from the build (build.rs, release.yml).
    if let Ok(icon) = eframe::icon_data::from_png_bytes(include_bytes!("../assets/icon-256.png")) {
        viewport = viewport.with_icon(icon);
    }
    if screenshot.is_some() {
        // A check must never steal focus from what the person is doing.
        viewport = viewport.with_active(false);
        if cfg!(windows) {
            viewport = viewport.with_window_level(egui::WindowLevel::AlwaysOnBottom);
        }
    }
    #[allow(unused_mut)]
    let mut options = eframe::NativeOptions {
        viewport,
        ..Default::default()
    };
    #[cfg(target_os = "macos")]
    if screenshot.is_some() {
        options.event_loop_builder = Some(Box::new(|b| {
            use winit::platform::macos::EventLoopBuilderExtMacOS;
            b.with_activate_ignoring_other_apps(false);
        }));
    }

    eframe::run_native(
        "Marea",
        options,
        Box::new(move |cc| {
            theme::setup(&cc.egui_ctx);
            Ok(Box::new(app::App::new(&cc.egui_ctx, screenshot, open)))
        }),
    )
}
