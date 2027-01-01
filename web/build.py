#!/usr/bin/env python3
"""Builds the phone version into web/dist: python3 web/build.py [--serve]

Needs the wasm32-unknown-unknown target and wasm-bindgen-cli of the version in
Cargo.lock; CARGO and WASM_BINDGEN name them when they are not on the PATH.
"""

import functools
import hashlib
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB, DIST, CONTENT = ROOT / "web", ROOT / "web/dist", ROOT / "content"
HEAD = re.compile(r"(title|numeral|kind|level|audio|voices)\b[^:]*:")


def titles(text: str) -> str:
    """A lesson file with only its header and each lesson's number and title:
    the course lists are drawn from it before a language is fetched."""
    head, *lessons = re.split(r"(?m)^(?===)", text)
    out = [head]
    for lesson in lessons:
        lines = lesson.splitlines()
        out.append(lines[0])
        for line in lines[1:]:
            if line.strip() and not HEAD.match(line):
                break
            if line.startswith(("title", "kind")):
                out.append(line)
    return "\n".join(out) + "\n"


def index() -> dict:
    # In the app's own order of the files (store.rs, BUILTIN).
    store = (ROOT / "src/store.rs").read_text()
    langs = re.findall(r'"(\w+)"', re.search(r"BUILTIN: .*= files!\((.*?)\)", store)[1])
    stages = re.findall(r'files!\(@one \$lang, "(.+?)"\)', store)
    files = [f"{lang}/{stage}.txt" for lang in langs for stage in stages]
    assert len(langs) > 5 and len(stages) == 8, "store.rs lists its files in another way now"
    courses = []
    for f in files:
        text = (CONTENT / f).read_text()
        short = titles(text)
        count = lambda t, start: len(re.findall(rf"(?m)^{start}", t))
        assert count(short, "== ") == count(text, "== ") <= count(short, "title: "), f
        courses.append([f, short])
    books = sorted(str(p.relative_to(CONTENT)) for p in CONTENT.glob("*/appendix-*.txt"))
    return {"courses": courses, "books": books}


def main() -> None:
    cargo, bindgen = os.environ.get("CARGO", "cargo"), os.environ.get("WASM_BINDGEN", "wasm-bindgen")
    target = "wasm32-unknown-unknown"
    subprocess.run([cargo, "build", "--release", "--locked", "--target", target], cwd=ROOT, check=True)
    shutil.rmtree(DIST, ignore_errors=True)
    DIST.mkdir()
    wasm = ROOT / "target" / target / "release/marea.wasm"
    subprocess.run([bindgen, "--target", "web", "--no-typescript", "--out-name", "app", "--out-dir", DIST, wasm], check=True)
    for f in ["index.html", "marea.js", "manifest.webmanifest", "sw.js", "icon-180.png", "icon-192.png", "icon-512.png"]:
        shutil.copy(WEB / f, DIST / f)
    found = index()
    (DIST / "index.json").write_text(json.dumps(found, ensure_ascii=False))
    for f in [f for f, _ in found["courses"]] + found["books"]:
        (DIST / "content" / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(CONTENT / f, DIST / "content" / f)
    # The version is what the files hold: the same files, the same version.
    seen = hashlib.sha256()
    for p in sorted(p for p in DIST.rglob("*") if p.is_file()):
        seen.update(p.read_bytes())
    sw = DIST / "sw.js"
    sw.write_text(sw.read_text().replace("@VERSION@", seen.hexdigest()[:12]))
    for p in ["app_bg.wasm", "index.json"]:
        print(f"{p}: {(DIST / p).stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    if "--serve-only" not in sys.argv:
        main()
    if any(a.startswith("--serve") for a in sys.argv):
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIST)
        http.server.ThreadingHTTPServer(("127.0.0.1", 8787), handler).serve_forever()
