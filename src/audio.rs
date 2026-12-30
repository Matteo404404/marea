//! Sound: plays the voices (16-bit WAV) inside the app, recordings with mpv
//! (pause, rewind and position over its IPC socket), else with a player the
//! system already has, and speaks text with downloaded Piper voices. Nothing
//! has to be installed: when the app cannot open the sound card, Windows plays
//! the voices with its own sound player, Linux desktops with PipeWire,
//! PulseAudio or ALSA, macOS with afplay.

use std::cell::Cell;
use std::collections::{BTreeMap, HashMap};
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::process::{Child, ChildStdin, ChildStdout, Command, Stdio};
use std::sync::mpsc::{Receiver, Sender, channel};
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant};

use cpal::traits::{DeviceTrait, HostTrait, StreamTrait};
use eframe::egui;

use crate::i18n::{tr, trf};
use crate::model::{LANGS, lang, voice_of};

/// A command for a helper program that opens no console window on Windows
/// (the app is a window program; every child would otherwise flash one).
pub fn command(program: impl AsRef<std::ffi::OsStr>) -> Command {
    #[allow(unused_mut)]
    let mut c = Command::new(program);
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        const CREATE_NO_WINDOW: u32 = 0x0800_0000;
        c.creation_flags(CREATE_NO_WINDOW);
    }
    c
}

/// A program on the PATH, or next to this app (so `mpv.exe` can simply be
/// dropped beside the app on Windows).
pub fn find_program(name: &str) -> Option<PathBuf> {
    let exe = if cfg!(windows) { format!("{name}.exe") } else { name.to_string() };
    let beside = std::env::current_exe().ok().and_then(|p| p.parent().map(|d| d.to_path_buf()));
    let path = std::env::var_os("PATH")
        .map(|p| std::env::split_paths(&p).collect::<Vec<_>>())
        .unwrap_or_default();
    // An app opened from the Dock gets only the system's folders: Homebrew's
    // (mpv installed with brew) are looked in too.
    let brew = if cfg!(target_os = "macos") { vec![PathBuf::from("/opt/homebrew/bin"), PathBuf::from("/usr/local/bin")] } else { Vec::new() };
    beside.into_iter().chain(path).chain(brew).map(|d| d.join(&exe)).find(|p| p.is_file())
}

// ---------------------------------------------------------------- player

pub struct Player {
    child: Option<Child>,
    sock: PathBuf,
    /// mpv can pause and rewind; the fallback players only play and stop.
    pub controllable: bool,
    pub paused: bool,
    pub started: Option<Instant>,
    pub file: Option<PathBuf>,
    pos: (f64, f64),
    last_poll: Option<Instant>,
    sound: Option<Sound>,
}

impl Default for Player {
    fn default() -> Self {
        let sock = std::env::temp_dir().join(format!("marea-{}.sock", std::process::id()));
        Player {
            child: None,
            sock,
            controllable: false,
            paused: false,
            started: None,
            file: None,
            pos: (0.0, 0.0),
            last_poll: None,
            sound: None,
        }
    }
}

impl Player {
    pub fn available() -> bool {
        // The app plays voices itself (Sound) wherever there is a sound card;
        // looked up once, as this is asked every frame.
        static INSIDE: std::sync::LazyLock<bool> = std::sync::LazyLock::new(|| cpal::default_host().default_output_device().is_some());
        cfg!(windows)
            || *INSIDE
            || ["mpv", "ffplay", "afplay", "pw-play", "paplay", "aplay"]
                .iter()
                .any(|p| find_program(p).is_some())
    }

    pub fn play(&mut self, file: &Path, speed: f32) -> Result<(), String> {
        self.stop();
        let speed = speed.clamp(0.5, 2.0);
        // An outside player takes up to a second to make a sound; the line
        // lit up would run ahead of the voice. Other speeds keep their pitch in
        // mpv; without a player that changes speed, the voice plays at its own.
        let speeds = ["mpv", "ffplay", "afplay"].iter().any(|p| find_program(p).is_some());
        if ((speed - 1.0).abs() < 0.01 || !speeds)
            && let Ok(s) = Sound::open(file)
        {
            self.sound = Some(s);
            self.controllable = true;
            self.paused = false;
            self.started = Some(Instant::now());
            self.file = Some(file.to_path_buf());
            return Ok(());
        }
        let (mut cmd, controllable) = if let Some(mpv) = find_program("mpv") {
            let mut c = command(mpv);
            c.args([
                "--no-video",
                "--no-terminal",
                "--force-window=no",
                "--keep-open=no",
                "--idle=no",
                "--save-position-on-quit=no",
                "--resume-playback=no",
                "--audio-file-auto=no",
            ])
            .arg(format!("--speed={speed:.2}"))
            .arg(format!("--input-ipc-server={}", self.sock.display()))
            .arg("--")
            .arg(file);
            (c, cfg!(unix))
        } else if let Some(ffplay) = find_program("ffplay") {
            let mut c = command(ffplay);
            c.args(["-nodisp", "-autoexit", "-loglevel", "quiet"])
                .arg("-af")
                .arg(format!("atempo={speed:.2}"))
                .arg(file);
            (c, false)
        } else if let Some(afplay) = find_program("afplay") {
            let mut c = command(afplay);
            c.arg("-r").arg(format!("{speed:.2}")).arg(file);
            (c, false)
        } else if let Some(c) = system_player(file) {
            // Voices are WAV files, which these players all read; the voice's
            // speed is set when it is made, so they need no speed control.
            (c, false)
        } else {
            return Err(tr("No audio player found. Install mpv to hear your own recordings.").into());
        };
        cmd.stdin(Stdio::null()).stdout(Stdio::null()).stderr(Stdio::null());
        let child = cmd.spawn().map_err(|e| trf("could not start the audio player: {0}", &[&e]))?;
        self.child = Some(child);
        self.controllable = controllable;
        self.paused = false;
        self.started = Some(Instant::now());
        self.file = Some(file.to_path_buf());
        self.pos = (0.0, 0.0);
        self.last_poll = None;
        Ok(())
    }

    pub fn stop(&mut self) {
        self.sound = None;
        if let Some(mut c) = self.child.take() {
            let _ = c.kill();
            let _ = c.wait();
        }
        self.started = None;
        self.file = None;
        self.paused = false;
    }

    /// Still playing (or paused)?
    pub fn busy(&mut self) -> bool {
        let finished = match (self.sound.as_ref(), self.child.as_mut()) {
            (Some(s), _) => s.position() >= s.secs,
            (None, None) => return false,
            (None, Some(c)) => !matches!(c.try_wait(), Ok(None)),
        };
        if finished {
            self.sound = None;
            self.child = None;
            self.started = None;
            self.file = None;
        }
        !finished
    }

    pub fn toggle_pause(&mut self) {
        if let Some(s) = &self.sound {
            let mut c = s.clock.lock().unwrap_or_else(|e| e.into_inner());
            c.paused = !c.paused;
            self.paused = c.paused;
        } else if self.ipc(r#"["cycle","pause"]"#).is_some() {
            self.paused = !self.paused;
        }
    }

    pub fn seek(&mut self, secs: f64) {
        if let Some(s) = &self.sound {
            let mut c = s.clock.lock().unwrap_or_else(|e| e.into_inner());
            c.next = (c.next + secs * s.rate).clamp(0.0, s.secs * s.rate);
            c.frame = c.next;
            c.at = Some(Instant::now());
            return;
        }
        self.ipc(&format!(r#"["seek",{secs},"relative"]"#));
    }

    /// (position, duration) in seconds, polled at most four times a second.
    pub fn position(&mut self) -> (f64, f64) {
        if let Some(s) = &self.sound {
            return (s.position(), s.secs);
        }
        if self.controllable && self.child.is_some() && self.last_poll.is_none_or(|t| t.elapsed() > Duration::from_millis(250)) {
            self.last_poll = Some(Instant::now());
            let num = |v: Option<serde_json::Value>| v.and_then(|v| v.as_f64());
            if let Some(p) = num(self.ipc(r#"["get_property","time-pos"]"#)) {
                self.pos.0 = p;
            }
            if let Some(d) = num(self.ipc(r#"["get_property","duration"]"#)) {
                self.pos.1 = d;
            }
        }
        self.pos
    }

    #[cfg(unix)]
    fn ipc(&self, command: &str) -> Option<serde_json::Value> {
        use std::os::unix::net::UnixStream;
        if !self.controllable || self.child.is_none() {
            return None;
        }
        let mut s = UnixStream::connect(&self.sock).ok()?;
        s.set_read_timeout(Some(Duration::from_millis(150))).ok()?;
        writeln!(s, r#"{{"command":{command},"request_id":7}}"#).ok()?;
        for line in BufReader::new(s).lines() {
            let v: serde_json::Value = serde_json::from_str(&line.ok()?).ok()?;
            if v.get("request_id").and_then(|r| r.as_i64()) == Some(7) {
                return if v["error"] == "success" { Some(v["data"].clone()) } else { None };
            }
        }
        None
    }

    // shortcut: Windows mpv uses a named pipe; pause/rewind are left out there for now.
    #[cfg(not(unix))]
    fn ipc(&self, _command: &str) -> Option<serde_json::Value> {
        None
    }
}

impl Drop for Player {
    fn drop(&mut self) {
        self.stop();
        let _ = std::fs::remove_file(&self.sock);
    }
}

// ------------------------------------------------------- in-app sound

/// A 16-bit WAV played on the default output device. It starts at once and
/// knows where it is to the millisecond, so the line lit up is the one heard.
struct Sound {
    _stream: cpal::Stream,
    clock: Arc<Mutex<Clock>>,
    rate: f64,
    secs: f64,
}

#[derive(Default)]
struct Clock {
    /// The source frame the last buffer started at, when it was asked for,
    /// and how long its samples take to reach the speakers.
    frame: f64,
    at: Option<Instant>,
    lag: f64,
    /// The frame the next buffer starts at.
    next: f64,
    paused: bool,
}

impl Sound {
    fn open(file: &Path) -> Result<Sound, String> {
        let bytes = std::fs::read(file).map_err(|e| e.to_string())?;
        let (fmt, data) = wav_parts(&bytes)?;
        if u16::from_le_bytes([fmt[14], fmt[15]]) != 16 {
            return Err("not 16-bit".into());
        }
        let ch = u16::from_le_bytes([fmt[2], fmt[3]]).max(1) as usize;
        let rate = u32::from_le_bytes([fmt[4], fmt[5], fmt[6], fmt[7]]).max(1) as f64;
        let samples: Arc<Vec<f32>> = Arc::new(data.as_chunks::<2>().0.iter().map(|&b| i16::from_le_bytes(b) as f32 / 32768.0).collect());
        let secs = (samples.len() / ch) as f64 / rate;
        let device = cpal::default_host().default_output_device().ok_or("no output device")?;
        let supported = device.default_output_config().map_err(|e| e.to_string())?;
        let config = supported.config();
        let clock: Arc<Mutex<Clock>> = Arc::default();
        let (s, c) = (samples, clock.clone());
        let stream = match supported.sample_format() {
            cpal::SampleFormat::I8 => output::<i8>(&device, &config, s, ch, rate, c),
            cpal::SampleFormat::I16 => output::<i16>(&device, &config, s, ch, rate, c),
            cpal::SampleFormat::I32 => output::<i32>(&device, &config, s, ch, rate, c),
            cpal::SampleFormat::U8 => output::<u8>(&device, &config, s, ch, rate, c),
            cpal::SampleFormat::U16 => output::<u16>(&device, &config, s, ch, rate, c),
            cpal::SampleFormat::F32 => output::<f32>(&device, &config, s, ch, rate, c),
            cpal::SampleFormat::F64 => output::<f64>(&device, &config, s, ch, rate, c),
            other => return Err(format!("{other:?}")),
        }
        .map_err(|e| e.to_string())?;
        stream.play().map_err(|e| e.to_string())?;
        Ok(Sound { _stream: stream, clock, rate, secs })
    }

    /// Seconds heard so far: where the last buffer started, plus the time
    /// since, minus the time a sample takes to reach the speakers.
    fn position(&self) -> f64 {
        let c = self.clock.lock().unwrap_or_else(|e| e.into_inner());
        let Some(at) = c.at else { return 0.0 };
        // Paused, the sound stops once what was already sent has played.
        let secs = if c.paused { c.next / self.rate } else { c.frame / self.rate + at.elapsed().as_secs_f64() - c.lag };
        secs.clamp(0.0, self.secs)
    }
}

/// An output stream playing `samples` (`ch` channels at `rate`) at the
/// device's own rate, by linear interpolation; silence once they end.
fn output<T>(
    device: &cpal::Device,
    config: &cpal::StreamConfig,
    samples: Arc<Vec<f32>>,
    ch: usize,
    rate: f64,
    clock: Arc<Mutex<Clock>>,
) -> Result<cpal::Stream, cpal::Error>
where
    T: cpal::SizedSample + cpal::FromSample<f32>,
{
    let out_ch = (config.channels as usize).max(1);
    let step = rate / (config.sample_rate as f64).max(1.0);
    let frames = samples.len() / ch;
    device.build_output_stream(
        *config,
        move |out: &mut [T], info: &cpal::OutputCallbackInfo| {
            let mut c = clock.lock().unwrap_or_else(|e| e.into_inner());
            let t = info.timestamp();
            c.lag = t.playback.duration_since(t.callback).as_secs_f64();
            c.at = Some(Instant::now());
            c.frame = c.next;
            let mut f = c.next;
            for frame in out.chunks_mut(out_ch) {
                let i = f as usize;
                for (o, s) in frame.iter_mut().enumerate() {
                    let v = if c.paused || i >= frames {
                        0.0
                    } else {
                        let k = o.min(ch - 1);
                        let a = samples[i * ch + k];
                        let b = if i + 1 < frames { samples[(i + 1) * ch + k] } else { a };
                        a + (b - a) * (f - i as f64) as f32
                    };
                    *s = <T as cpal::FromSample<f32>>::from_sample_(v);
                }
                if !c.paused {
                    f += step;
                }
            }
            c.next = f;
        },
        |_| {},
        None,
    )
}

// ---------------------------------------------------------- recordings

const AUDIO_EXT: [&str; 8] = ["mp3", "ogg", "opus", "m4a", "aac", "wav", "flac", "wma"];

/// The last number in a file name: "Leccion 12.mp3" → 12, "L012.mp3" → 12.
/// The player every system already has, for WAV files: Windows' own sound
/// player through PowerShell, else PipeWire, PulseAudio or ALSA on Linux.
fn system_player(file: &Path) -> Option<Command> {
    if cfg!(windows) {
        let wav = file.extension().is_some_and(|e| e.eq_ignore_ascii_case("wav"));
        if !wav {
            return None;
        }
        let path = file.display().to_string().replace('\'', "''");
        let mut c = command("powershell");
        c.args(["-NoProfile", "-NonInteractive", "-Command"])
            .arg(format!("(New-Object Media.SoundPlayer '{path}').PlaySync()"));
        return Some(c);
    }
    ["pw-play", "paplay", "aplay"].iter().find_map(|p| {
        let mut c = command(find_program(p)?);
        if *p == "aplay" {
            c.arg("-q");
        }
        c.arg(file);
        Some(c)
    })
}

fn last_number(stem: &str) -> Option<u32> {
    let mut last = None;
    let mut cur = String::new();
    for ch in stem.chars().chain(std::iter::once(' ')) {
        if ch.is_ascii_digit() {
            cur.push(ch);
        } else if !cur.is_empty() {
            last = cur.parse().ok();
            cur.clear();
        }
    }
    last
}

/// Audio files in a folder (and below), by the lesson number in their name.
pub fn scan_audio_dir(dir: &Path) -> BTreeMap<u32, PathBuf> {
    let mut out = BTreeMap::new();
    let mut stack = vec![dir.to_path_buf()];
    let mut seen = 0;
    while let Some(d) = stack.pop() {
        let Ok(rd) = std::fs::read_dir(&d) else { continue };
        let mut entries: Vec<PathBuf> = rd.flatten().map(|e| e.path()).collect();
        entries.sort();
        for p in entries {
            seen += 1;
            if seen > 20_000 {
                return out;
            }
            if p.is_dir() {
                stack.push(p);
            } else if p
                .extension()
                .and_then(|e| e.to_str())
                .is_some_and(|e| AUDIO_EXT.contains(&e.to_ascii_lowercase().as_str()))
            {
                let stem = p.file_stem().unwrap_or_default().to_string_lossy();
                if let Some(n) = last_number(&stem) {
                    out.entry(n).or_insert(p);
                }
            }
        }
    }
    out
}

// ---------------------------------------------------------------- voices

const VOICE_BASE: &str = "https://huggingface.co/rhasspy/piper-voices/resolve/v1.0.0";

fn engine_url() -> Option<String> {
    let file = match (std::env::consts::OS, std::env::consts::ARCH) {
        ("linux", "x86_64") => "piper_linux_x86_64.tar.gz",
        ("linux", "aarch64") => "piper_linux_aarch64.tar.gz",
        // Upstream's macOS downloads lack their libraries, and its "aarch64"
        // one is an Intel build; release.yml builds the engine for each Mac.
        ("macos", arch) => {
            let file = if arch == "aarch64" { "marea-voice-macos-arm64.tar.gz" } else { "marea-voice-macos-x86_64.tar.gz" };
            let repo = crate::update::REPO;
            // A build from source has no version: the latest release's engine.
            return Some(match crate::update::current() {
                Some(tag) => format!("https://github.com/{repo}/releases/download/{tag}/{file}"),
                None => format!("https://github.com/{repo}/releases/latest/download/{file}"),
            });
        }
        ("windows", _) => "piper_windows_amd64.zip",
        _ => return None,
    };
    Some(format!("https://github.com/rhasspy/piper/releases/download/2023.11.14-2/{file}"))
}

/// FNV-1a: a stable name for cached speech files.
fn fnv(text: &str) -> u64 {
    text.bytes()
        .fold(0xcbf29ce484222325u64, |h, b| (h ^ b as u64).wrapping_mul(0x100000001b3))
}

struct Job {
    lang: String,
    text: String,
    out: PathBuf,
    /// Speaking speed, 1.0 natural; the engine's length scale is its inverse.
    speed: f32,
}

pub struct Voices {
    pub dir: PathBuf,
    /// Per language: what the download is doing ("" = idle).
    pub status: Arc<Mutex<BTreeMap<String, String>>>,
    jobs: Sender<Job>,
    /// The speed new speech is made at (the learner's setting, slower in the
    /// first lessons), in steps of 0.05 so a lesson reuses its files.
    speed: Cell<f32>,
    /// Per language: why the engine could not speak, until it is read.
    failed: Arc<Mutex<BTreeMap<String, String>>>,
}

impl Voices {
    pub fn new(dir: PathBuf, ctx: egui::Context) -> Voices {
        let (tx, rx) = channel::<Job>();
        let worker_dir = dir.clone();
        let failed: Arc<Mutex<BTreeMap<String, String>>> = Arc::default();
        let worker_failed = failed.clone();
        std::thread::spawn(move || speech_worker(worker_dir, rx, ctx, worker_failed));
        Voices {
            dir,
            status: Arc::default(),
            jobs: tx,
            speed: Cell::new(1.0),
            failed,
        }
    }

    /// Why the engine could not speak `code` (once: the next sentence tries again).
    pub fn take_failure(&self, code: &str) -> Option<String> {
        self.failed.lock().unwrap_or_else(|e| e.into_inner()).remove(code)
    }

    fn piper_bin(dir: &Path) -> PathBuf {
        dir.join("piper").join(if cfg!(windows) { "piper.exe" } else { "piper" })
    }

    /// Speech made from now on is spoken at `speed` (1.0 natural).
    pub fn set_speed(&self, speed: f32) {
        self.speed.set(((speed.clamp(0.5, 2.0) * 20.0).round() / 20.0).max(0.5));
    }

    pub fn engine_ready(&self) -> bool {
        engine_installed(&self.dir)
    }

    fn files(dir: &Path, code: &str) -> Option<(PathBuf, PathBuf)> {
        let (path, espeak, _) = voice_of(code)?;
        let name = path.rsplit('/').next()?;
        let model = dir.join(format!("{name}.onnx"));
        let config = match espeak {
            Some(_) => dir.join(format!("{code}-{name}.onnx.json")),
            None => dir.join(format!("{name}.onnx.json")),
        };
        Some((model, config))
    }

    pub fn ready(&self, code: &str) -> bool {
        self.engine_ready() && Self::files(&self.dir, code).is_some_and(|(m, c)| m.is_file() && c.is_file())
    }

    pub fn status_of(&self, code: &str) -> String {
        self.status
            .lock()
            .map(|s| s.get(code).cloned().unwrap_or_default())
            .unwrap_or_default()
    }

    /// Megabytes downloaded so far for a running download.
    pub fn partial_mb(&self, code: &str) -> Option<f64> {
        let meta = std::fs::metadata(self.dir.join(format!("{code}.part"))).ok()?;
        Some(meta.len() as f64 / 1_048_576.0)
    }

    /// Download the engine (once) and this language's voice in the background.
    pub fn download(&self, code: &str, ctx: egui::Context) {
        if downloading(&self.status_of(code)) {
            return;
        }
        let dir = self.dir.clone();
        let status = self.status.clone();
        let code = code.to_string();
        std::thread::spawn(move || {
            let set = |s: &str| {
                if let Ok(mut m) = status.lock() {
                    m.insert(code.clone(), s.to_string());
                }
                ctx.request_repaint();
            };
            match download_voice(&dir, &code, &set) {
                Ok(()) => set(tr("Ready")),
                Err(e) => set(&trf("Failed: {0}", &[&e])),
            }
            let _ = std::fs::remove_file(dir.join(format!("{code}.part")));
        });
    }
}

/// A download still running: its status ends with an ellipsis in every language.
pub fn downloading(status: &str) -> bool {
    status.ends_with('…')
}

pub fn curl(url: &str, to: &Path) -> Result<(), String> {
    // curl comes with Windows 10, macOS and most Linux desktops; some Linux
    // desktops have only wget.
    let mut cmd = if let Some(curl) = find_program("curl") {
        let mut c = command(curl);
        // a stalled connection fails after a minute instead of waiting forever
        c.args(["-L", "--fail", "--silent", "--show-error", "--connect-timeout", "30", "--speed-limit", "1024", "--speed-time", "60", "-o"]).arg(to);
        c
    } else {
        let mut c = command(find_program("wget").ok_or(tr("curl is needed to download voices"))?);
        c.args(["--no-verbose", "--timeout=60", "-O"]).arg(to);
        c
    };
    let ok = cmd
        .arg(url)
        .stdin(Stdio::null())
        .output()
        .map_err(|e| e.to_string())?;
    if ok.status.success() {
        Ok(())
    } else {
        Err(String::from_utf8_lossy(&ok.stderr).trim().to_string())
    }
}

fn engine_installed(dir: &Path) -> bool {
    let bin = Voices::piper_bin(dir);
    if cfg!(all(target_os = "macos", target_arch = "aarch64")) {
        // An Intel engine (downloaded before 1.15.2) runs only under Rosetta:
        // the engine counts as installed when it is built for Apple silicon.
        return mach_o_arm64(&bin) && dir.join("piper/libpiper_phonemize.1.dylib").exists();
    }
    bin.is_file() && (!cfg!(target_os = "macos") || dir.join("piper/libpiper_phonemize.1.dylib").exists())
}

/// A 64-bit Mach-O program for Apple silicon (CPU type 0x0100000C).
fn mach_o_arm64(file: &Path) -> bool {
    use std::io::Read;
    let mut head = [0u8; 8];
    std::fs::File::open(file).and_then(|mut f| f.read_exact(&mut head)).is_ok()
        && head[..4] == [0xcf, 0xfa, 0xed, 0xfe]
        && head[4..] == [0x0c, 0x00, 0x00, 0x01]
}

/// The engine, started so that it finds its own libraries.
fn engine_command(dir: &Path) -> Command {
    let mut c = command(Voices::piper_bin(dir));
    if cfg!(target_os = "macos") {
        // The macOS binary has no library search path of its own.
        c.env("DYLD_LIBRARY_PATH", dir.join("piper"));
    }
    c
}

/// Unpack `archive` into `into`; `extra` selects members and strips folders.
pub fn untar(archive: &Path, into: &Path, extra: &[&str]) -> Result<(), String> {
    let tar = find_program("tar").ok_or(tr("tar is needed to unpack the voice engine"))?;
    let out = command(tar)
        .arg("-xf")
        .arg(archive)
        .arg("-C")
        .arg(into)
        .args(extra)
        .output()
        .map_err(|e| e.to_string())?;
    if !out.status.success() {
        return Err(trf("could not unpack the engine: {0}", &[&String::from_utf8_lossy(&out.stderr).trim()]));
    }
    Ok(())
}

fn download_voice(dir: &Path, code: &str, set: &dyn Fn(&str)) -> Result<(), String> {
    std::fs::create_dir_all(dir).map_err(|e| e.to_string())?;
    let part = dir.join(format!("{code}.part"));
    // Two languages downloading at once must not fetch the engine twice.
    static ENGINE: Mutex<()> = Mutex::new(());
    let _engine = ENGINE.lock().unwrap_or_else(|e| e.into_inner());
    if !engine_installed(dir) {
        set(tr("Downloading the voice engine (25 MB)…"));
        let url = engine_url().ok_or(tr("no voice engine is published for this computer"))?;
        curl(&url, &part)?;
        // an earlier engine that cannot run here goes first
        let _ = std::fs::remove_dir_all(dir.join("piper"));
        untar(&part, dir, &[])?;
        let _ = std::fs::remove_file(&part);
        if !engine_installed(dir) {
            return Err(tr("the voice engine's libraries are missing").into());
        }
    }
    // Held only for the engine: the second voice below takes it again.
    drop(_engine);
    let (path, espeak, _) = voice_of(code).ok_or(tr("unknown language"))?;
    let (model, config) = Voices::files(dir, code).ok_or(tr("unknown language"))?;
    let name = path.rsplit('/').next().unwrap_or(path);
    if !model.is_file() {
        set(tr("Downloading the voice (about 60 MB)…"));
        curl(&format!("{VOICE_BASE}/{path}.onnx"), &part)?;
        std::fs::rename(&part, &model).map_err(|e| e.to_string())?;
    }
    if !config.is_file() {
        set(tr("Finishing…"));
        let plain = dir.join(format!("{name}.onnx.json"));
        if !plain.is_file() {
            curl(&format!("{VOICE_BASE}/{path}.onnx.json"), &part)?;
            std::fs::rename(&part, &plain).map_err(|e| e.to_string())?;
        }
        if let Some(phonemes) = espeak {
            // Same voice, other pronunciation rules (Latin read by the Italian voice).
            let mut v: serde_json::Value =
                serde_json::from_str(&std::fs::read_to_string(&plain).map_err(|e| e.to_string())?).map_err(|e| e.to_string())?;
            v["espeak"]["voice"] = serde_json::Value::String(phonemes.to_string());
            std::fs::write(&config, v.to_string()).map_err(|e| e.to_string())?;
        }
    }
    // Dialogues are spoken by two voices where the language has a second one.
    if !code.ends_with('+') && lang(code).is_some_and(|l| l.other.is_some()) {
        return download_voice(dir, &format!("{code}+"), set);
    }
    Ok(())
}

impl Voices {
    /// Where the spoken form of `text` is (or will be) cached.
    pub fn speech_file(&self, code: &str, text: &str) -> Option<PathBuf> {
        let (model, config) = Self::files(&self.dir, code)?;
        let speed = self.speed.get();
        let key = if (speed - 1.0).abs() < 0.01 {
            format!("{}|{}|{}", model.display(), config.display(), text)
        } else {
            format!("{}|{}|{}|{speed:.2}", model.display(), config.display(), text)
        };
        Some(self.dir.join("cache").join(format!("{:016x}.wav", fnv(&key))))
    }

    /// The sentences (voice code, text) as one recording, a short silence
    /// between them, and the second each sentence starts at; None while one
    /// is still being spoken.
    pub fn joined(&self, parts: &[(String, String)]) -> Option<Result<(PathBuf, Vec<f64>), String>> {
        let texts: Vec<String> = parts.iter().map(|(_, t)| t.replace(['[', ']'], "")).collect();
        let spoken: Vec<usize> = (0..texts.len()).filter(|&i| !texts[i].trim().is_empty()).collect();
        let files: Vec<PathBuf> = spoken.iter().map(|&i| self.speech_file(&parts[i].0, &texts[i])).collect::<Option<_>>()?;
        if !files.iter().all(|f| f.is_file()) {
            return None;
        }
        let parts = match files.iter().map(std::fs::read).collect::<Result<Vec<_>, _>>() {
            Ok(p) => p,
            Err(e) => return Some(Err(e.to_string())),
        };
        // A question is mostly answered by the other speaker: a longer breath there.
        let gaps: Vec<f32> = (0..spoken.len())
            .map(|k| match k {
                0 => 0.0,
                _ if texts[spoken[k - 1]].trim_end_matches(['"', '\'', '»', '”', ')']).ends_with(['?', '？']) => 0.85,
                _ => 0.6,
            })
            .collect();
        let (wav, at) = match join_wavs(&parts, &gaps) {
            Ok(j) => j,
            Err(e) => return Some(Err(e)),
        };
        // A line with no text starts where the next one does.
        let mut starts = vec![0.0; texts.len()];
        let mut next = f64::INFINITY;
        for i in (0..texts.len()).rev() {
            if let Some(k) = spoken.iter().position(|&s| s == i) {
                next = at[k];
            }
            starts[i] = next;
        }
        let key: String = files.iter().zip(&gaps).map(|(f, g)| format!("{}|{g}\n", f.display())).collect();
        let out = self.dir.join("cache").join(format!("dlg-{:016x}.wav", fnv(&key)));
        if !out.is_file() {
            let tmp = out.with_extension("part.wav");
            if let Err(e) = std::fs::write(&tmp, &wav).and_then(|_| std::fs::rename(&tmp, &out)) {
                return Some(Err(e.to_string()));
            }
        }
        Some(Ok((out, starts)))
    }

    /// Fetches the second voice of every language whose first one is already
    /// here: dialogues are spoken by two voices since they have one.
    pub fn fetch_second(&self, ctx: &egui::Context) {
        // Voices already here but an engine that cannot run (the Intel one on
        // Apple silicon): the engine is fetched again, the voices kept.
        if !self.engine_ready()
            && let Some(l) = LANGS.iter().find(|l| Self::files(&self.dir, l.code).is_some_and(|(m, c)| m.is_file() && c.is_file()))
        {
            self.download(l.code, ctx.clone());
        }
        for l in LANGS.iter().filter(|l| l.other.is_some() && self.ready(l.code)) {
            let code = format!("{}+", l.code);
            if !self.ready(&code) {
                self.download(&code, ctx.clone());
            }
        }
    }

    /// Queue sentences to be spoken ahead of time; files appear as they're done.
    pub fn prepare(&self, code: &str, texts: &[String]) {
        if !self.ready(code) {
            return;
        }
        for t in texts {
            let t = t.replace(['[', ']'], "");
            if t.trim().is_empty() {
                continue;
            }
            if let Some(out) = self.speech_file(code, &t) {
                if !out.is_file() {
                    let _ = self.jobs.send(Job {
                        lang: code.to_string(),
                        text: t,
                        out,
                        speed: self.speed.get(),
                    });
                }
            }
        }
    }
}

/// The format block (its first 16 bytes) and the samples of a PCM WAV file.
fn wav_parts(bytes: &[u8]) -> Result<(&[u8], &[u8]), String> {
    if bytes.len() < 12 || &bytes[..4] != b"RIFF" || &bytes[8..12] != b"WAVE" {
        return Err(tr("not a WAV file").into());
    }
    let (mut fmt, mut data) = (None, None);
    let mut at = 12;
    while at + 8 <= bytes.len() {
        let len = u32::from_le_bytes([bytes[at + 4], bytes[at + 5], bytes[at + 6], bytes[at + 7]]) as usize;
        // A streamed file may give a longer length than it has.
        let body = &bytes[at + 8..at.saturating_add(8).saturating_add(len).min(bytes.len())];
        match &bytes[at..at + 4] {
            b"fmt " => fmt = Some(body),
            b"data" => data = Some(body),
            _ => {}
        }
        at = at.saturating_add(8).saturating_add(len).saturating_add(len & 1);
    }
    let fmt = fmt.filter(|f| f.len() >= 16 && f[..2] == [1, 0]).ok_or(tr("not a WAV file"))?;
    Ok((&fmt[..16], data.ok_or(tr("not a WAV file"))?))
}

/// WAV files of one format joined into one, with `gaps[i]` seconds of
/// silence before part i; also the second each part starts at.
pub fn join_wavs(parts: &[Vec<u8>], gaps: &[f32]) -> Result<(Vec<u8>, Vec<f64>), String> {
    let mut fmt: Option<&[u8]> = None;
    let mut data = Vec::new();
    let mut starts = Vec::new();
    for (i, p) in parts.iter().enumerate() {
        let (f, d) = wav_parts(p)?;
        if fmt.is_some_and(|x| x != f) {
            return Err(tr("the sentences were spoken in different sound formats").into());
        }
        fmt = Some(f);
        let rate = u32::from_le_bytes([f[4], f[5], f[6], f[7]]) as f64;
        let block = u16::from_le_bytes([f[12], f[13]]).max(1) as usize;
        let bits = u16::from_le_bytes([f[14], f[15]]);
        let silence = (gaps.get(i).copied().unwrap_or(0.0) as f64 * rate).round() as usize * block;
        // Eight-bit samples are unsigned: their silence is 128.
        data.resize(data.len() + silence, if bits == 8 { 128 } else { 0 });
        starts.push((data.len() / block) as f64 / rate.max(1.0));
        data.extend_from_slice(&d[..d.len() - d.len() % block]);
    }
    let fmt = fmt.ok_or(tr("not a WAV file"))?;
    let pad = data.len() % 2;
    let mut out = Vec::with_capacity(44 + data.len() + pad);
    out.extend_from_slice(b"RIFF");
    out.extend_from_slice(&((36 + data.len() + pad) as u32).to_le_bytes());
    out.extend_from_slice(b"WAVEfmt ");
    out.extend_from_slice(&16u32.to_le_bytes());
    out.extend_from_slice(fmt);
    out.extend_from_slice(b"data");
    out.extend_from_slice(&(data.len() as u32).to_le_bytes());
    out.extend_from_slice(&data);
    out.resize(out.len() + pad, 0);
    Ok((out, starts))
}

/// The sentence playing `secs` into a recording whose sentences start at `starts`.
pub fn sentence_at(starts: &[f64], secs: f64) -> usize {
    starts.partition_point(|&s| s <= secs).saturating_sub(1)
}

/// One line for the engine. Russian stress marks are for the reader; the
/// engine is given the plain text, and Arabic as it sounds (the cache keeps the
/// text as written).
fn request(text: &str, out: &Path) -> String {
    let text = crate::arabic::spoken(&chinese_respelled(&crate::model::unstressed(text)));
    serde_json::json!({ "text": text, "output_file": out }).to_string()
}

/// Chinese words that the engine's espeak misreads, in characters of the same
/// sound: it spells the r of 哪儿 or 一点儿 out in English ("na three five"),
/// and reads 便宜 as biànyí.
/// shortcut: xiong, qiong and jiong (熊猫, 兄弟, 穷) come out in English too and
/// have no other spelling; they need another voice.
fn chinese_respelled(text: &str) -> String {
    let chars: Vec<char> = text.chars().collect();
    let han = |i: usize| chars.get(i).is_some_and(|&c| crate::practice::is_cjk(c));
    let r = |i: usize| chars[i] == '儿' && i > 0 && han(i - 1) && chars.get(i + 1) != Some(&'子');
    (0..chars.len()).map(|i| if r(i) { '而' } else { chars[i] }).collect::<String>().replace("便宜", "骈宜")
}

/// One long-running piper per language, fed one JSON line per sentence.
fn speech_worker(dir: PathBuf, rx: Receiver<Job>, ctx: egui::Context, failed: Arc<Mutex<BTreeMap<String, String>>>) {
    let fail = |lang: &str, why: String| {
        failed.lock().unwrap_or_else(|e| e.into_inner()).insert(lang.to_string(), why);
        ctx.request_repaint();
    };
    // One engine per language, started again when the speed changes.
    let mut engines: HashMap<String, (Child, ChildStdin, BufReader<ChildStdout>, f32)> = HashMap::new();
    let _ = std::fs::create_dir_all(dir.join("cache"));
    while let Ok(job) = rx.recv() {
        if job.out.is_file() {
            continue;
        }
        // Arabic typed without vowels (a learner's own lesson) needs an engine that adds them.
        let bare = job.lang == "ar" && !crate::arabic::vowelled(&job.text);
        let engine = if bare { "ar without vowels".to_string() } else { job.lang.clone() };
        if engines.get(&engine).is_some_and(|e| (e.3 - job.speed).abs() > 0.001) {
            if let Some((mut child, ..)) = engines.remove(&engine) {
                let _ = child.kill();
            }
        }
        if !engines.contains_key(&engine) {
            let Some((model, mut config)) = Voices::files(&dir, &job.lang) else {
                continue;
            };
            if bare {
                config = model.with_extension("onnx.json"); // the voice's own, see `LangInfo::voice`
            }
            let speaker = voice_of(&job.lang).and_then(|v| v.2).map(|s| s.to_string());
            let spawned = engine_command(&dir)
                .args(speaker.iter().flat_map(|s| ["--speaker", s.as_str()]))
                .arg("--model")
                .arg(&model)
                .arg("--config")
                .arg(&config)
                .arg("--length_scale")
                .arg(format!("{:.3}", 1.0 / job.speed))
                .args(["--json-input", "--quiet"])
                .stdin(Stdio::piped())
                .stdout(Stdio::piped())
                .stderr(Stdio::null())
                .spawn();
            let mut child = match spawned {
                Ok(c) => c,
                Err(e) => {
                    fail(&job.lang, trf("the voice engine could not start: {0}", &[&e]));
                    continue;
                }
            };
            let (Some(stdin), Some(stdout)) = (child.stdin.take(), child.stdout.take()) else {
                continue;
            };
            engines.insert(engine.clone(), (child, stdin, BufReader::new(stdout), job.speed));
        }
        let (_, stdin, stdout, _) = engines.get_mut(&engine).expect("inserted above");
        let tmp = job.out.with_extension("part.wav");
        let line = request(&job.text, &tmp);
        let mut reply = String::new();
        let ok = writeln!(stdin, "{line}").is_ok() && stdin.flush().is_ok() && stdout.read_line(&mut reply).is_ok_and(|n| n > 0);
        if ok && tmp.is_file() {
            let _ = std::fs::rename(&tmp, &job.out);
            ctx.request_repaint();
        } else {
            fail(&job.lang, tr("the voice engine stopped; try again").to_string());
            if let Some((mut child, ..)) = engines.remove(&engine) {
                let _ = child.kill();
            }
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_engine_gets_no_stress_marks() {
        let line = request("Я зна\u{301}ю.", Path::new("/tmp/x.wav"));
        let v: serde_json::Value = serde_json::from_str(&line).unwrap();
        assert_eq!(v["text"], "Я знаю.");
        assert_eq!(v["output_file"], "/tmp/x.wav");
    }

    #[test]
    fn the_engine_gets_chinese_it_can_read() {
        assert_eq!(chinese_respelled("你在哪儿？一点儿也不便宜。"), "你在哪而？一点而也不骈宜。");
        assert_eq!(chinese_respelled("他儿子说：儿童节快乐！"), "他儿子说：儿童节快乐！");
        assert_eq!(chinese_respelled("Ciao, перевод."), "Ciao, перевод.");
    }

    /// Downloads the engine and a voice (~85 MB), then speaks one sentence.
    /// Run on purpose: `cargo test -- --ignored voice`.
    #[test]
    #[ignore]
    fn voice_download_and_speech() {
        let dir = std::env::temp_dir().join("marea-voice-test");
        let v = Voices::new(dir.clone(), egui::Context::default());
        let speak = |code: &str, text: &str| {
            let out = v.speech_file(code, text).unwrap();
            let _ = std::fs::remove_file(&out);
            v.prepare(code, &[text.to_string()]);
            let start = Instant::now();
            while !out.is_file() && start.elapsed() < Duration::from_secs(60) {
                std::thread::sleep(Duration::from_millis(100));
            }
            let len = std::fs::metadata(&out).map(|m| m.len()).unwrap_or(0);
            assert!(len > 10_000, "{code}: no speech written");
            (out, len)
        };
        for code in ["en", "es", "la"] {
            download_voice(&dir, code, &|s| eprintln!("{code}: {s}")).unwrap();
            assert!(v.ready(code), "{code} not ready");
            if code == "en" {
                // If the engine cannot start, its own message is in the log.
                let out = engine_command(&dir).arg("--version").output().expect("the engine starts");
                eprintln!("engine {}: {}{}", out.status, String::from_utf8_lossy(&out.stdout), String::from_utf8_lossy(&out.stderr));
            }
            let text = match code {
                "la" => "Salve, amice.",
                "es" => "Hola, ¿qué tal?",
                _ => "Hello, my name is Marco.",
            };
            speak(code, text);
        }
        // The voice's speed is made by the engine: slower speech is longer.
        v.set_speed(1.0);
        let (_, natural) = speak("en", "A cup of tea, please.");
        // Lengths vary by about 20% between runs, so half speed is compared.
        v.set_speed(0.5);
        let (slow, slower) = speak("en", "A cup of tea, please.");
        assert!(slower > natural * 5 / 4, "speed 0.5 is not slower ({slower} vs {natural} bytes)");
        // The system's own player starts on the file (a test machine may have
        // no sound card, so only the start is required).
        if find_program("mpv").is_none() && find_program("afplay").is_none() {
            // Windows always has one; a Linux server may have none.
            match system_player(&slow) {
                Some(mut c) => eprintln!("system player exit: {}", c.status().expect("the system player starts")),
                None if cfg!(windows) => panic!("no system player on Windows"),
                None => eprintln!("no system player on this machine"),
            }
        }
    }

    /// Downloads Spanish's two voices (~140 MB): the second, a speaker of a
    /// two-speaker model, speaks, and a dialogue in both joins into one file.
    /// Run on purpose: `cargo test -- --ignored second_voice`.
    #[test]
    #[ignore]
    fn second_voice_speaks() {
        let dir = std::env::temp_dir().join("marea-voice-test");
        let v = Voices::new(dir.clone(), egui::Context::default());
        download_voice(&dir, "es", &|s| eprintln!("es: {s}")).unwrap();
        assert!(v.ready("es") && v.ready("es+"), "the second voice came with the first");
        let parts = [("es".to_string(), "Buenas noches, señora.".to_string()), ("es+".to_string(), "¡Tengo treinta años!".to_string())];
        for (code, text) in &parts {
            v.prepare(code, std::slice::from_ref(text));
        }
        let start = Instant::now();
        let joined = loop {
            if let Some(j) = v.joined(&parts) {
                break j.unwrap();
            }
            assert!(start.elapsed() < Duration::from_secs(90), "not spoken");
            std::thread::sleep(Duration::from_millis(200));
        };
        let (a, b) = (v.speech_file("es", &parts[0].1).unwrap(), v.speech_file("es+", &parts[1].1).unwrap());
        assert_ne!(std::fs::read(&a).unwrap(), std::fs::read(&b).unwrap());
        assert!(joined.1[1] > 0.5, "starts {:?}", joined.1);
        eprintln!("dialogue in two voices: {}", joined.0.display());
    }

    /// Needs mpv and the file from `voice_download_and_speech`; mute it with
    /// MPV_HOME=<dir with "ao=null" in mpv.conf>.
    #[test]
    #[ignore]
    fn recording_pause_and_position() {
        let dir = std::env::temp_dir().join("marea-voice-test");
        let v = Voices::new(dir, egui::Context::default());
        let file = v.speech_file("es", "Hola, ¿qué tal?").unwrap();
        let mut p = Player::default();
        p.play(&file, 0.6).unwrap();
        std::thread::sleep(Duration::from_millis(500));
        assert!(p.busy());
        let (_, dur) = p.position();
        assert!(dur > 0.5, "duration {dur}");
        p.toggle_pause();
        assert!(p.paused);
        p.stop();
        assert!(!p.busy());
    }

    /// Needs a sound card (plays silence): a voice is heard at once, its
    /// position keeps time with the clock, pause holds it. Before, mpv took
    /// up to a second to start while its line was already lit.
    #[test]
    #[ignore]
    fn voice_starts_at_once() {
        let file = std::env::temp_dir().join("marea-silence.wav");
        std::fs::write(&file, wav(22050, &vec![0; 22050 * 2])).unwrap();
        let mut p = Player::default();
        let t = Instant::now();
        p.play(&file, 1.0).unwrap();
        eprintln!("play() returned after {:?}", t.elapsed());
        assert!(p.sound.is_some(), "not played inside the app");
        while p.position().0 == 0.0 && t.elapsed() < Duration::from_secs(1) {
            std::thread::sleep(Duration::from_millis(2));
        }
        let start = t.elapsed();
        eprintln!("heard after {start:?}");
        // About 60 ms; the first time the device opens, up to 200.
        assert!(start < Duration::from_millis(300), "sound began after {start:?}");
        std::thread::sleep(Duration::from_millis(600));
        let (pos, dur) = p.position();
        let wall = (t.elapsed() - start).as_secs_f64();
        eprintln!("position {pos:.3} s after {wall:.3} s");
        assert!((pos - wall).abs() < 0.06 && (dur - 2.0).abs() < 0.01, "position {pos} after {wall} s, duration {dur}");
        p.toggle_pause();
        let held = p.position().0;
        std::thread::sleep(Duration::from_millis(200));
        assert!(p.paused && (p.position().0 - held).abs() < 0.01 && p.busy());
        p.toggle_pause();
        p.seek(5.0);
        std::thread::sleep(Duration::from_millis(150));
        assert!(!p.busy(), "a seek past the end ends it");
    }

    /// A WAV file as piper writes it (16-bit mono), with an extra chunk
    /// before the samples as other writers add.
    fn wav(rate: u32, samples: &[i16]) -> Vec<u8> {
        let data: Vec<u8> = samples.iter().flat_map(|s| s.to_le_bytes()).collect();
        let mut v = b"RIFF\0\0\0\0WAVEfmt ".to_vec();
        v.extend(16u32.to_le_bytes());
        v.extend(1u16.to_le_bytes());
        v.extend(1u16.to_le_bytes());
        v.extend(rate.to_le_bytes());
        v.extend((rate * 2).to_le_bytes());
        v.extend(2u16.to_le_bytes());
        v.extend(16u16.to_le_bytes());
        v.extend(b"LIST");
        v.extend(3u32.to_le_bytes());
        v.extend(b"abc\0");
        v.extend(b"data");
        v.extend((data.len() as u32).to_le_bytes());
        v.extend(data);
        let riff = (v.len() - 8) as u32;
        v[4..8].copy_from_slice(&riff.to_le_bytes());
        v
    }

    #[test]
    fn sentences_join_into_one_recording() {
        let (a, b) = (wav(1000, &[1, 2, 3, 4]), wav(1000, &[5, 6]));
        let (out, starts) = join_wavs(&[a.clone(), b], &[0.0, 0.5]).unwrap();
        // 4 samples, 500 of silence, 2 samples: the second starts at 0.504 s.
        assert_eq!(starts, vec![0.0, 0.504]);
        let (fmt, data) = wav_parts(&out).unwrap();
        assert_eq!(fmt, wav_parts(&a).unwrap().0);
        assert_eq!(data.len(), (4 + 500 + 2) * 2);
        assert_eq!(&data[..8], &[1, 0, 2, 0, 3, 0, 4, 0]);
        assert!(data[8..1008].iter().all(|&b| b == 0));
        assert_eq!(&data[1008..], &[5, 0, 6, 0]);
        assert_eq!(u32::from_le_bytes(out[4..8].try_into().unwrap()) as usize, out.len() - 8);
        assert_eq!(out.len(), 44 + data.len());
        // Different formats are refused rather than played at the wrong speed.
        assert!(join_wavs(&[a, wav(2000, &[1])], &[]).is_err());
        assert!(join_wavs(&[b"not a wav".to_vec()], &[]).is_err());
    }

    #[test]
    fn elapsed_time_finds_its_sentence() {
        let starts = [0.0, 1.5, 3.2];
        assert_eq!(sentence_at(&starts, 0.0), 0);
        assert_eq!(sentence_at(&starts, 1.49), 0);
        assert_eq!(sentence_at(&starts, 1.5), 1);
        assert_eq!(sentence_at(&starts, 9.0), 2);
        assert_eq!(sentence_at(&[], 1.0), 0);
        // A line with no sound (start at infinity) is never the one playing.
        assert_eq!(sentence_at(&[0.0, f64::INFINITY], 5.0), 0);
    }

    #[test]
    fn apple_silicon_engine_is_recognised() {
        let dir = std::env::temp_dir().join(format!("marea-macho-{}", std::process::id()));
        std::fs::create_dir_all(&dir).unwrap();
        let (arm, intel) = (dir.join("arm"), dir.join("intel"));
        std::fs::write(&arm, [0xcf, 0xfa, 0xed, 0xfe, 0x0c, 0x00, 0x00, 0x01, 0, 0]).unwrap();
        std::fs::write(&intel, [0xcf, 0xfa, 0xed, 0xfe, 0x07, 0x00, 0x00, 0x01, 0, 0]).unwrap();
        assert!(mach_o_arm64(&arm));
        assert!(!mach_o_arm64(&intel) && !mach_o_arm64(&dir.join("none")));
        let _ = std::fs::remove_dir_all(&dir);
    }

    #[test]
    fn numbers_in_file_names() {
        assert_eq!(last_number("Leccion 12"), Some(12));
        assert_eq!(last_number("L012"), Some(12));
        assert_eq!(last_number("cd1 - Lektion 7"), Some(7));
        assert_eq!(last_number("intro"), None);
    }
}
