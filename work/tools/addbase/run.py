"""Adds a base language to an existing course (or, with a config whose writer writes new lessons, writes a new course),
week by week, headless: for one stage, per week in
order, a Haiku writer (the PLAN's prompt), a Sonnet reviewer (REVIEW.md), the gate (figure tool,
only additions to the week's files, marea --check clean; one Sonnet fix if it fails), then commit
and push the week. Stops at the first week that fails the gate twice.
usage: python3 -I work/tools/addbase/run.py <repo> <config.json> <stage>   (resumable: state in
work/tools/addbase/state-<name>-<stage>.json, logs in work/tools/logs/)"""
import json, re, subprocess, sys, time
from pathlib import Path

REPO = Path(sys.argv[1]).resolve()
CFG = json.loads(Path(sys.argv[2]).read_text())
STAGE = sys.argv[3]
S = CFG["stages"][STAGE]
NAME = CFG["name"]
LOGS = REPO / "work/tools/logs"
LOGS.mkdir(parents=True, exist_ok=True)
STATE = REPO / f"work/tools/addbase/state-{NAME}-{STAGE}.json"
state = json.loads(STATE.read_text()) if STATE.exists() else {}
LOCK = REPO / "work/tools/addbase/.git-lock"


def save(w, **kw):
    state.setdefault(str(w), {}).update(kw, t=time.strftime("%m-%d %H:%M"))
    STATE.write_text(json.dumps(state, indent=1))


def sh(cmd):
    return subprocess.run(cmd, shell=True, cwd=REPO, capture_output=True, text=True)


# a long-lived token from `claude setup-token`, so the sign-in expiring does not stop the runs
TOKEN = Path.home() / ".config/claude-runner-token"
ENV = dict(__import__("os").environ)
if TOKEN.exists():
    ENV["CLAUDE_CODE_OAUTH_TOKEN"] = "".join(TOKEN.read_text().split())  # a pasted token can wrap


def agent(prompt, model, log):
    for _ in range(30):
        r = subprocess.run(["claude", "-p", prompt, "--model", model, "--permission-mode", "bypassPermissions"],
                           cwd=REPO, capture_output=True, text=True, env=ENV)
        out = r.stdout + r.stderr
        with open(LOGS / log, "a") as f:
            f.write(f"--- {time.strftime('%m-%d %H:%M')} exit {r.returncode}\n{out}\n")
        if r.returncode == 0:
            return out
        # usage limit; network down (it has lasted hours); other transient failure
        time.sleep(1800 if "limit" in out.lower() else 600 if "reach the API" in out else 120)
    raise RuntimeError(f"agent failed: {log}")


def fill(t, a, b, w):
    d = lambda n: f"{n:03d}"
    return (t.replace("REPO", str(REPO)).replace("FPE", d(max(a - 1, 1))).replace("FP", d(max(a - 7, 1)))
            .replace("FA", d(a)).replace("FB", d(b)).replace("WEEK", str(w))
            .replace("A–B", f"{a}–{b}").replace("A-B", f"{a}-{b}"))


def files(a, b):
    return [f"{S['dir']}/{n:03d}.txt" for n in range(a, b + 1)]


def gate(a, b):
    fs = " ".join(files(a, b))
    if S.get("figure"):
        sh(S["figure"].replace("FILES", fs) + " >/dev/null 2>&1")
    # writers only add lines; a voices line may be corrected by the reviewer
    removed = [l for l in sh(f"git diff -U0 HEAD -- {fs}").stdout.splitlines()
               if l.startswith("-") and not l.startswith("---") and not l[1:].lstrip().startswith("voices:")]
    if removed:
        return "lines of other languages were changed or removed (restore them exactly as in git HEAD):\n" + "\n".join(removed[:30])
    bad = []
    for f in files(a, b):
        out = sh(f"target/release/marea --check {f} 2>&1").stdout.strip()
        if out != f"{f}: ok, 1 lessons":
            bad.append(f"{f}: {out[:600]}")
    if S.get("check"):  # a checker of the target language that prints only what is certainly wrong
        out = sh(S["check"].replace("FILES", fs)).stdout.strip()
        if out:
            bad.append(f"the check of the language ({S['check'].split(' FILES')[0]}) found:\n{out[:4000]}")
    # Spanish punctuation, the config's words of the other base (a stage may override them),
    # in the reader's keyed lines (it:, title.it:...) and free-text sections (notes.it:...)
    base = CFG.get("base", "en")  # the reader's language, whose lines are checked
    keyed, section = re.compile(rf"^ *({base}|[a-z.]+[.]{base}): "), re.compile(rf"^[a-z]+[.]{base}:\s*$")
    for rx in ("[¿¡]", S.get("leak", CFG.get("leak"))):
        leak = []
        for f in files(a, b) if rx else []:
            inside = False
            for i, l in enumerate((REPO / f).read_text().splitlines() if (REPO / f).exists() else [], 1):
                if re.match(r"^[a-z0-9.]+:", l):
                    inside = bool(section.match(l))
                m = keyed.match(l)
                if (m or inside) and re.search(rx, l[m.end():] if m else l):
                    leak.append(f"{f}:{i}:{l}")
        if leak:
            bad.append(f"another language left in {base} lines:\n" + "\n".join(leak)[:4000])
    return "\n".join(bad)


def commit(msg, extra=""):
    while True:
        try:
            LOCK.mkdir()
            break
        except FileExistsError:
            time.sleep(5)
    try:
        return sh(f"git add {S['dir']} {extra} && git commit -qm {json.dumps(msg, ensure_ascii=False)} && "
                  f"(git push -q || (git pull -q --rebase && git push -q)); git log --oneline -1").stdout.strip()
    finally:
        LOCK.rmdir()


for w, (a, b) in enumerate(S["weeks"], 1):
    st = state.get(str(w), {}).get("status", "todo")
    if st == "done":
        continue
    try:
        if st in ("todo", "writing"):
            save(w, status="writing", lessons=f"{a}-{b}")
            agent(fill(S["writer"], a, b, w), "haiku", f"{NAME}-{STAGE}-w{w}.log")
            st = "written"; save(w, status=st)
        if st in ("written", "reviewing"):
            save(w, status="reviewing")
            agent(fill(S["review"], a, b, w), "sonnet", f"{NAME}-{STAGE}-w{w}-review.log")
            st = "reviewed"; save(w, status=st)
        why = gate(a, b)
        if why:
            agent(fill(S["fix"], a, b, w).replace("WHY", why), "sonnet", f"{NAME}-{STAGE}-w{w}-fix.log")
            why = gate(a, b)
        if why:
            save(w, status="gatefail", why=why[:1500])
            break
        c = commit(f"{CFG['title']} {STAGE}: lessons {a}–{b} (week {w})", S.get("brief", ""))
        save(w, status="done", commit=c[:100])
    except Exception as e:
        # the status stays at the step that failed, so a restart redoes that step
        save(w, err=str(e)[:300])
        break
print("stopped" if any(v.get("status") != "done" for v in state.values()) or len(state) < len(S["weeks"]) else "complete")
