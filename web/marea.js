// The page's side of the phone version (src/web.rs, src/web_audio.rs): the
// phone's voices, the files and the space above the keyboard.

import init from "./app.js";

// ------------------------------------------------------------- the voices

// Apple lists joke and robot voices with the real ones, sometimes first.
const MEN = /^(Aaron|Arthur|Daniel|Gordon|Li-Mu|Majed|Martin|Rishi|Thomas|Xander)\b/; // Apple's; Android names none
const ODD = /^(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Eddy|Flo|Fred|Good News|Grandma|Grandpa|Jester|Junior|Kathy|Organ|Ralph|Reed|Rocko|Sandy|Shelley|Superstar|Trinoids|Whisper|Wobble|Zarvox)\b/;
const synth = window.speechSynthesis;
const found = new Map();
synth?.addEventListener?.("voiceschanged", () => found.clear());

/** A voice's language, written alike on every phone: "zh-cn" for zh_CN and cmn-CN. */
const code = (v) => v.lang.replaceAll("_", "-").toLowerCase().replace(/^cmn/, "zh");

/** The phone's voices for "it-IT", the best first: that country's, then another's. */
function voices(lang) {
  const known = found.get(lang);
  if (known?.length) return known;
  const want = lang.toLowerCase();
  const rank = (v) => (ODD.test(v.name) ? 4 : 0) + (code(v) === want ? 0 : 2) + (v.localService ? 0 : 1);
  const list = (synth?.getVoices() ?? [])
    // Hong Kong's "Chinese" is Cantonese.
    .filter((v) => code(v).split("-")[0] === want.split("-")[0] && !/^zh-(hant-)?hk/.test(code(v)))
    .sort((a, b) => rank(a) - rank(b));
  found.set(lang, list);
  return list;
}

let now = null; // the sentence being said; kept, or Safari forgets to say it ended
let error;

// Safari speaks only once a touch has asked for it: an empty sentence, said
// on the first touch, opens the way for the ones the app says by itself.
addEventListener("pointerup", () => synth?.speak(new SpeechSynthesisUtterance("")), { once: true, capture: true });

// A phone left alone to listen would switch its screen off, and the voice with it.
let awake = null;
async function keepAwake(on) {
  if (on && !awake && navigator.wakeLock) {
    awake = navigator.wakeLock.request("screen").catch(() => null);
  } else if (!on && awake) {
    const lock = await awake;
    awake = null;
    lock?.release();
  }
}
let rest;

// ---------------------------------------------------------------- the app

window.marea = {
  has_voice: (lang) => voices(lang).length > 0,

  speak(text, lang, sex, rate) {
    if (synth.speaking || synth.pending) synth.cancel();
    const u = new SpeechSynthesisUtterance(text);
    const [first, ...more] = voices(lang);
    const man = (v) => MEN.test(v.name);
    const fits = (v) => !sex || man(v) === (sex === "m");
    // The speaker's sex, in the same accent; else the one voice there is, lower or higher.
    const voice = first && [first, ...more.filter((v) => code(v) === code(first) && !ODD.test(v.name))].find(fits);
    u.voice = voice ?? first ?? null;
    u.lang = u.voice?.lang ?? lang;
    u.rate = rate;
    if (!voice) u.pitch = sex === "m" ? 0.8 : 1.25;
    const said = { u, asked: performance.now(), begun: false };
    const over = (e) => {
      if (now !== said) return;
      now = null;
      if (e.type === "error" && !["interrupted", "canceled"].includes(e.error)) error = e.error;
    };
    u.onstart = () => (said.begun = true);
    u.onend = over;
    u.onerror = over;
    now = said;
    synth.speak(u);
    clearTimeout(rest);
    rest = setTimeout(() => keepAwake(false), 60000);
    keepAwake(true);
  },

  speaking() {
    if (!now) return false;
    const late = performance.now() - now.asked;
    if (!now.begun && late > 6000) {
      error = "silent";
      now = null;
      synth.cancel();
    } else if (now?.begun && late > 1000 && !synth.speaking && !synth.pending) {
      now = null; // some phones never say that a sentence ended
    }
    return now !== null;
  },

  hush() {
    if (now) synth.cancel();
    now = null;
  },

  speech_error() {
    const e = error;
    error = undefined;
    return e;
  },

  async texts(paths) {
    const read = async (p) => {
      const r = await fetch(p);
      if (!r.ok) throw new Error(`${p}: ${r.status}`);
      return r.text();
    };
    const texts = await Promise.all(paths.map(read));
    // At the first visit sw.js was not there yet to see them go by.
    navigator.serviceWorker?.ready.then((r) => r.active.postMessage(paths));
    return texts;
  },

  write: (name, text) => localStorage.setItem(name, text),
  read: (name) => localStorage.getItem(name) ?? undefined,
  remove: (name) => localStorage.removeItem(name),
  names: () => Object.keys(localStorage),

  async give(name, text) {
    const file = new File([text], name, { type: "application/json" });
    if (matchMedia("(pointer: coarse)").matches && navigator.canShare?.({ files: [file] })) {
      try {
        return await navigator.share({ files: [file] });
      } catch (e) {
        if (e.name === "AbortError") return;
      }
    }
    const a = document.createElement("a");
    a.href = URL.createObjectURL(file);
    a.download = name;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 60000);
  },

  choose: () =>
    new Promise((resolve, reject) => {
      const input = document.createElement("input");
      input.type = "file";
      input.accept = ".json,application/json";
      input.onchange = () => (input.files[0] ? input.files[0].text().then(resolve, reject) : reject());
      input.oncancel = () => reject();
      input.click();
    }),

  started(error) {
    const splash = document.getElementById("splash");
    if (error) {
      splash.textContent = `Marea: ${error}`;
      return;
    }
    splash.remove();
    // Where eframe takes in what is typed: an exercise must not be corrected by the phone.
    const input = document.querySelector("#app input");
    for (const a of ["autocomplete", "autocorrect", "autocapitalize"]) input?.setAttribute(a, "off");
    input?.setAttribute("spellcheck", "false");
  },
};

// The keyboard covers the page instead of making it shorter: the app takes
// the part of the screen that is left, so a field is never under the keys.
const view = window.visualViewport;
function fit() {
  const box = document.getElementById("app");
  box.style.top = `${view.offsetTop}px`;
  box.style.height = `${view.height}px`;
  box.classList.toggle("typing", view.height < innerHeight - 100);
}
if (view) {
  view.addEventListener("resize", fit);
  view.addEventListener("scroll", fit);
  fit();
}

// Ask the browser not to clear the progress when the phone runs out of space.
navigator.storage?.persist?.();
if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js");

// A computer's browser showing a phone's screen counts the canvas in the
// computer's pixels, and the app would be drawn twice as big: without that
// count eframe works it out from the phone's.
const size = new ResizeObserver(([e]) => {
  size.disconnect();
  const counted = e.devicePixelContentBoxSize?.[0].inlineSize;
  if (counted && Math.abs(counted / devicePixelRatio - e.contentRect.width) > 2) {
    delete ResizeObserverEntry.prototype.devicePixelContentBoxSize;
  }
  init().catch((e) => window.marea.started(String(e)));
});
size.observe(document.getElementById("canvas"));
