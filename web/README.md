# Marea on a phone

The same app, compiled to WebAssembly: one web page that iPhone and Android
install from the browser ("Add to Home Screen"), without a store. It works
offline after the first visit. A trial: it is not published yet.

## Build and try

Needs Rust with the `wasm32-unknown-unknown` target and `wasm-bindgen-cli` of
the version in `Cargo.lock`.

```bash
python3 web/build.py --serve
```

It writes the site to `web/dist` and serves it on http://localhost:8787. In a
computer's browser, the developer tools show it at a phone's size. A phone needs
it on an `https` address: browsers give a plain `http` one neither the offline
copy nor the installation.

An Android phone on a USB cable, with USB debugging on, can try it all without
publishing it: `adb reverse tcp:8787 tcp:8787`, then http://localhost:8787 in
its Chrome.

## Publish

`.github/workflows/phone.yml` builds the site and puts it on GitHub Pages. It
runs by hand only, from `main`, once Pages is on with "GitHub Actions" as its
source. The address would be https://matteo404404.github.io/marea/

## What is different from the computer's app

| | Computer | Phone |
|---|---|---|
| Code | `src/` | the same `src/`, with `web.rs`, `web_audio.rs`, `web_speech.rs` in the place of what a browser lacks |
| Course texts | inside the program | fetched one language at a time (3 to 6 MB, a third of it compressed), then kept offline |
| Voices | Piper, downloaded | the phone's own (`speechSynthesis`), sentence by sentence |
| Pronunciation check | whisper.cpp | none |
| Progress | `progress.json` in Marea's folder | the same file's text in the page's storage; Settings exports and imports it |
| My lessons, own recordings | yes | no |
| Updates | asks, then replaces itself | fetched by itself, used from the next start |

`marea.js` is the page's side (voices, files, the space above the keyboard),
`sw.js` the offline copy, `ui/` the interface texts only this version has.

Latin is read by the Italian voice, as on a computer. An iPhone has a voice for
every course language. Android's are Google's: some must be downloaded in the
phone's settings, and until then Chrome reads that language with an English voice.

## Put it on a phone

- **iPhone**: open the address in Safari, Share, Add to Home Screen. Then open
  Marea from its icon: what is done in Safari before that stays in Safari.
- **Android**: open the address in Chrome, menu, Add to home screen, Install.

The progress stays on the phone. WebKit keeps the data of home screen apps out
of its seven-day limit ([tracking prevention](https://webkit.org/tracking-prevention/)),
but deleting the app deletes it: export it now and then.
