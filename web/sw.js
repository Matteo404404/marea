// Makes the app work offline: the app itself is kept at the first visit, a
// language's texts when they are first read. web/build.py writes the version
// and the list; a new version is fetched whole beside the old one, with the
// texts of the languages already read, and is used from the next start.
const VERSION = "@VERSION@";
const SHELL = ["./", "app.js", "app_bg.wasm", "marea.js", "index.json", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png"];
const CACHE = `marea-${VERSION}`;

/** Fetches a file and keeps it. Whole, not as it streams in: a browser short
 *  of space refuses a large file it is still receiving. */
async function keep(cache, request) {
  const r = await fetch(request);
  if (!r.ok) return r;
  const body = await r.arrayBuffer();
  const copy = () => new Response(body, { headers: { "Content-Type": r.headers.get("Content-Type") ?? "" } });
  await cache.put(request, copy());
  return copy();
}

async function install() {
  const cache = await caches.open(CACHE);
  const texts = [];
  for (const old of await caches.keys()) {
    if (!old.startsWith("marea-") || old === CACHE) continue;
    for (const r of await (await caches.open(old)).keys()) if (r.url.includes("/content/")) texts.push(r.url);
  }
  // Past the browser's own cache, which may still hold the last version.
  const kept = await Promise.all([...SHELL, ...new Set(texts)].map((u) => keep(cache, new Request(u, { cache: "reload" }))));
  // Half a version would not start offline: the old one stays, and this one is tried again.
  if (!kept.every((r) => r.ok)) throw new Error("a file is missing");
  // The app already on screen has all it needs in memory: no wait for it to close.
  await skipWaiting();
}

async function activate() {
  for (const k of await caches.keys()) if (k.startsWith("marea-") && k !== CACHE) await caches.delete(k);
  await clients.claim();
}

async function answer(request) {
  const cache = await caches.open(CACHE);
  return (await cache.match(request, { ignoreSearch: true })) ?? keep(cache, request);
}

addEventListener("install", (e) => e.waitUntil(install()));
addEventListener("activate", (e) => e.waitUntil(activate()));
// The texts the page has read: kept, if they are not yet.
addEventListener("message", (e) => e.waitUntil(Promise.all(e.data.map((u) => answer(new Request(u))))));
addEventListener("fetch", (e) => {
  if (e.request.method === "GET" && e.request.url.startsWith(registration.scope)) e.respondWith(answer(e.request));
});
