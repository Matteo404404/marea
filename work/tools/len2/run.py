"""Runs the v1.16.1 lengthening chains headless: per chain, Haiku writers (one per week, in
parallel), a Sonnet reviewer, the gate (lengthen_check, figure tools, marea --check; one Sonnet
fix if it fails), then merge, commit and push under a lock.
usage: python3 -I run.py <repo> [parallel chains]   (state in state.json, logs in logs/; resumable)"""
import json, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(sys.argv[1]).resolve()
PAR = int(sys.argv[2]) if len(sys.argv) > 2 else 5
HERE = REPO / "work/tools/len2"
LOGS = HERE / "logs"
LOGS.mkdir(exist_ok=True)
STATE = HERE / "state.json"
state = json.loads(STATE.read_text()) if STATE.exists() else {}
lock, slock = threading.Lock(), threading.Lock()


def save(cid, **kw):
    with slock:
        state.setdefault(cid, {}).update(kw, t=time.strftime("%H:%M"))
        STATE.write_text(json.dumps(state, indent=1))


def sh(cmd):
    return subprocess.run(cmd, shell=True, cwd=REPO, capture_output=True, text=True)


def agent(prompt, model, log):
    for _ in range(8):
        r = subprocess.run(["claude", "-p", prompt, "--model", model, "--permission-mode", "bypassPermissions"],
                           cwd=REPO, capture_output=True, text=True)
        out = r.stdout + r.stderr
        with open(LOGS / log, "a") as f:
            f.write(f"--- {time.strftime('%H:%M')} exit {r.returncode}\n{out}\n")
        if r.returncode == 0:
            return out
        low = out.lower()
        # usage limit or transient failure: wait and retry
        time.sleep(1800 if "limit" in low else 120)
    raise RuntimeError(f"agent failed: {log}")


def gate(c):
    chk = sh(f"python3 -I work/tools/lengthen_check.py {c['dir']} {c['dir']}-orig {c['a']} {c['b']}").stdout
    sel = {Path(f).name for f in c["files"]}  # other lessons of the folder may carry old issues
    bad = [l for l in chk.splitlines() if l.split(":")[0] in sel and any(k in l for k in ("original line", "last line", "voices", "lines (at most"))]
    if bad:
        return "\n".join(bad)
    files = " ".join(c["files"])
    for f in c["fig"]:
        sh(f.replace("FILES", files) + " >/dev/null 2>&1")
    for b in c["same"]:
        sh(f"python3 -I work/tools/pron_same.py {c['dir']} {c['dir']}-orig {b} {c['a']} {c['b']} >/dev/null")
    for s in c["sed"]:
        sh(f"sed -i '{s}' {files}")
    errs = sh(f"for f in {files}; do target/release/marea --check $f 2>&1 | grep -iv gap | grep -i error; done; true").stdout
    return ("marea --check: " + errs[:1500]) if errs.strip() else ""


def run(c):
    cid = c["id"]
    st = state.get(cid, {}).get("status", "todo")
    try:
        if st == "todo":
            save(cid, status="writing")
            with ThreadPoolExecutor(len(c["writers"])) as ex:
                list(ex.map(lambda ip: agent(ip[1], "haiku", f"{cid}-w{ip[0]}.log"), enumerate(c["writers"])))
            st = "written"; save(cid, status=st)
        if st in ("written", "writing"):
            save(cid, status="reviewing")
            agent(c["review"], "sonnet", f"{cid}-review.log")
            st = "reviewed"; save(cid, status=st)
        if st in ("reviewed", "reviewing"):
            why = gate(c)
            if why:
                agent(c["fix"].replace("WHY", why), "sonnet", f"{cid}-fix.log")
                why = gate(c)
            if why:
                save(cid, status="gatefail", why=why[:800]); return
            with lock:
                r = sh(f"python3 -I work/tools/merge_stage.py . {c['lang']} {c['stage']} --from {c['dir']} --write >/dev/null"
                       f" && git add content/{c['lang']} && git commit -qm {json.dumps(c['msg'], ensure_ascii=False)} && git push -q; git log --oneline -1")
            words = sh(f"python3 -I work/tools/lengthen_check.py {c['dir']} {c['dir']}-orig {c['a']} {c['b']}").stdout
            save(cid, status="merged", commit=r.stdout.strip()[:120], check=words[-2500:])
    except Exception as e:
        save(cid, status="error", err=str(e)[:300])


chains = json.loads((HERE / "chains.json").read_text())
todo = [c for c in chains if state.get(c["id"], {}).get("status") not in ("merged", "gatefail")]
with ThreadPoolExecutor(PAR) as ex:
    list(ex.map(run, todo))
print("done")
