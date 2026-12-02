#!/usr/bin/env python3
"""
dispatch — ONE wrapper for every subordinate CLI (codex, agy, grok, opencode/NIM).

WHY (2026-09-22 six-lens review, converged MISSING item): every "dead model" misdiagnosis
came from reading a raw shell result by hand — my own timeout, a swallowed argv, a denial
on stderr, an error envelope on stdout with rc=0. The wrapper returns a NAMED status
instead of bytes, records elapsed vs cap, keeps both streams, scans the packet for
secrets before anything leaves the machine, and cleans up isolated HOME/dirs.

    python3 ~/.claude/lib/dispatch.py <tool> --model M --prompt-file F --outdir D [--name N]
        [--cwd C] [--timeout S] [--effort E] [--files f1 f2 ...] [--pong]
    python3 ~/.claude/lib/dispatch.py --selftest      # fixtures: known-bad must FAIL

Status (stdout, last line, also <outdir>/<name>-result.json):
  PASS · PONG_FAIL · EMPTY · STDOUT_ERROR · STDERR_DENIAL · RATE_LIMIT · TIMEOUT
  LAUNCH_ERROR · ERROR · SECRET_BLOCK · BALANCE_EXHAUSTED (grok only)
grok BALANCE_EXHAUSTED (xAI allowance spent) re-runs ONCE on `cursor-agent --mode ask --model
grok-4.7-medium` in the same cwd; the last status line is then the fallback's, its result is
<name>-cursor-result.json with fallback_from set. --no-fallback stops at BALANCE_EXHAUSTED.
Exit code 0 only on PASS. A status is a classification of the bytes, not a diagnosis
of the model — read <name>-err.txt / <name>-out.txt before naming a cause.
grok runs with --output-format streaming-json: <name>-out.txt holds the answer text, one line break
between turns (json mode glued them: "...instructions.PROCEED"), <name>-raw.json the event stream,
and served_model the end event's modelUsage key(s), comma-joined when there is more than one.
NEVER prints secret values.
"""
import argparse, fcntl, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

TOOLS = ("codex", "agy", "grok", "opencode", "nim")
DENYLIST = Path.home() / ".claude" / "lib" / "dispatch_denylist.txt"   # one pattern per line
SECRET_SHAPES = [r"sk-[A-Za-z0-9_-]{16,}", r"xai-[A-Za-z0-9]{16,}", r"nvapi-[A-Za-z0-9_-]{16,}",
                 r"ghp_[A-Za-z0-9]{20,}", r"AKIA[0-9A-Z]{16}", r"AIza[0-9A-Za-z_-]{30,}",
                 r"gsk_[A-Za-z0-9]{20,}", r"Bearer [A-Za-z0-9._-]{20,}",
                 r"-----BEGIN [A-Z ]*PRIVATE KEY-----"]
# the loose phrases must sit near a line START: a short successful answer saying "was not found" is not
# an error envelope (grok review 2026-09-22)
STDOUT_ERR = re.compile(r"^\s*(\x1b\[[0-9;]*m)*(Error:|ERROR:|error:)"
                        r"|^[^\n]{0,15}\b(Not signed in|not (available|found|callable)|unknown model|invalid model|No payment method)"
                        r"|^\s*\{\s*\"(error|detail|message)\"\s*:", re.M)   # JSON error envelope, rc=0
# phrases, not bare words: codex prints "approval: never" in its stderr banner on every run, and the
# banner+denial rule below read a live PONG PASS as STDERR_DENIAL (2026-09-22) on the loose form
DENIAL = re.compile(r"denied|not allowed|requires? approval|approval (required|needed)|permission (error|required)", re.I)
PROMPT_ON_STDIN = object()   # stdin_override sentinel, see run_one
RATE = re.compile(r"\b429\b|rate.?limit|quota|usage limit", re.I)   # codex: "hit your usage limit"
# the invocation itself was rejected (argv/usage) — distinct from a model that failed mid-run.
# Matched against the TAIL of stderr only (see classify): codex echoes the whole prompt into
# stderr, and a packet quoting "Usage: python3 x.py" once turned a quota error into LAUNCH_ERROR
USAGE = re.compile(r"usage:|unrecognized|unknown (option|argument|flag|command)|conflicts with"
                   r"|(required|invalid value|unexpected argument|argument .* required)", re.I)
# grok's xAI allowance is spent: a billing stop, not a transient error. Phrases are grok 1.0.96's own
# billing-error strings (binary strings, 2026-12-01); no raw capture exists, so stderr, a streaming-json
# error event and a short plain-text stdout are all checked (see balance_exhausted). No bare "402": a
# panic at net.rs:402 is not billing. No "usage limit reached": RATE already owns throttles.
BALANCE = re.compile(r"payment required|usage balance exhausted|out of credits|spending.limit", re.I)
BALANCE_STRICT = re.compile(r"usage balance exhausted|out of credits|spending.limit", re.I)   # may override PASS
GROK_FALLBACK_MODEL = "grok-4.7-medium"   # same model family on the Cursor pool (owner order 2026-11-04 / 2026-12-01)


def _text_outside_markdown_fences(text):
    lines_out = []
    in_fence = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines_out.append(line)
    return "\n".join(lines_out)


def scan_secrets(texts):
    """Return list of hit LABELS (never values). Env values + key shapes + denylist."""
    hits = []
    for k, v in os.environ.items():
        # case-insensitive name; floor of 8 keeps `TOKENIZERS_PARALLELISM=false`-class values from
        # blocking every packet containing the word (review 2026-09-22: 12 + case-sensitive missed real creds)
        if re.search(r"KEY|TOKEN|SECRET|PASSWORD", k, re.I) and len(v) >= 8:
            if any(v in t for t in texts):
                hits.append(f"env:{k}")
    for pat in SECRET_SHAPES:
        if any(re.search(pat, t) for t in texts):
            hits.append(f"shape:{pat[:12]}")
    if DENYLIST.is_file():
        for i, line in enumerate(DENYLIST.read_text().splitlines(), 1):
            line = line.strip()
            if line and not line.startswith("#") and any(re.search(line, t) for t in texts):
                hits.append(f"denylist:line{i}")   # the pattern may itself be a literal secret — never echo it
    return hits


def build(tool, a, prompt_text, cwd):
    """Return (argv, env, stdin_text). Playbook-derived invocations."""
    env = dict(os.environ)
    if tool == "codex":
        sandbox = getattr(a, "sandbox", None) or "read-only"
        if sandbox not in ("read-only", "workspace-write", "danger-full-access"):
            raise SystemExit(f"invalid codex sandbox: {sandbox}")
        argv = ["codex", "exec", "-m", a.model, "-c", f"model_reasoning_effort={a.effort}",
                "--sandbox", sandbox, "--skip-git-repo-check",
                "-o", str(Path(a.outdir) / f"{a.name}-final.txt"), "-"]
        return argv, env, prompt_text
    if tool == "agy":
        # agy demands --effort for an un-suffixed slug and rejects it when it disagrees
        # with a -low/-medium/-high suffix, so the suffix wins when present
        argv = ["agy", "--model", a.model]
        if not re.search(r"-(low|medium|high)$", a.model):
            argv += ["--effort", a.effort]
        return argv + ["-p", prompt_text], env, None
    if tool == "grok":
        # packet is STAGED in cwd (inline prompts idle/truncate); HOME isolated + seeded
        staged = Path(cwd) / "00-BRIEF.md"
        staged.write_text(prompt_text)
        home = Path(a.outdir) / f"_home_{a.name}"
        (home / ".grok").mkdir(parents=True, exist_ok=True)
        # playbook recipe: rsync the whole dir minus the heavy/irrelevant ones. A two-file
        # copy (auth.json+agent_id) worked 3x then returned "Not signed in" in 0.4s on a
        # FRESH auth.json (2026-09-22) while the real HOME answered — seed everything.
        # --no-specials: grok's agent-host-daemon keeps unix sockets in ~/.grok; macOS openrsync
        # cannot recreate one whose path passes the 104-byte limit (any long --outdir) and the seed
        # failed "mkstempsock: Invalid argument" (2026-12-02). A copied socket reaches no daemon anyway.
        subprocess.run(["rsync", "-a", "--no-specials", "--exclude", "downloads", "--exclude", "marketplace-cache",
                        "--exclude", "sessions", str(Path.home() / ".grok") + "/", str(home / ".grok") + "/"],
                       check=True, capture_output=True)
        env.update(HOME=str(home), PWD=str(cwd))
        argv = [os.path.expanduser("~/.grok/bin/grok"), "-p",
                "Read ./00-BRIEF.md with read_file and carry out what it says. Print the full result to stdout.",
                "-m", a.model, "--effort", a.effort, "--cwd", str(cwd), "--always-approve", "--disable-web-search",
                "--no-subagents", "--output-format", "streaming-json", "--tools", "read_file,grep,list_dir"]
        return argv, env, None
    if tool in ("opencode", "nim"):
        staged = Path(cwd) / "00-BRIEF.md"
        staged.write_text(prompt_text)
        env["PWD"] = str(cwd)
        # prompt positional BEFORE -f: -f is an array flag and swallows a trailing positional.
        # v2 dropped --dir (subprocess cwd= sets it). --standalone: on the shared background service
        # a timeout-killed client leaves the run going server-side (verified 2026-09-27, v2.0.18)
        argv = ["opencode", "run", "--standalone", "--auto", "-m", a.model,
                "Read the attached 00-BRIEF.md and carry out what it says. Do not edit any file. "
                "Print the full result to stdout.", "-f", "00-BRIEF.md"]
        for f in a.files:
            argv += ["-f", f]
        return argv, env, None
    if tool == "cursor":
        # grok fallback lane only (not a routable tool): read-only ask mode on the Cursor pool, run in
        # grok's cwd. Recipe from workflow_cursor_subordinate GROK FALLBACK LANE (used live, TG-bot R12);
        # packet STAGED like grok's — inline it would hit ARG_MAX (review 2026-12-01) and show in `ps`
        staged = Path(cwd) / "00-BRIEF.md"
        staged.write_text(prompt_text)
        argv = ["cursor-agent", "-p", "--trust", "--mode", "ask", "--model", a.model, "--output-format", "text",
                "Read ./00-BRIEF.md and carry out what it says. Do not edit any file. Print the full result to stdout."]
        return argv, env, None
    raise SystemExit(f"unknown tool {tool}")


def unwrap_grok(out):
    """grok streaming-json events -> (answer text, served model ids). Text deltas are joined per turn and
    a tool call starts a new line, so the verdict stays the last line. Bytes that are not one JSON object
    per line pass through unchanged, so a timeout's partial stdout or a crash still reaches classify as-is."""
    events = []
    for ln in out.splitlines():
        if not ln.strip():
            continue
        try:
            e = json.loads(ln)
        except ValueError:
            return out, None
        if not isinstance(e, dict):
            return out, None
        events.append(e)
    if not events:
        return out, None
    segs, served = [""], None
    for e in events:
        kind = e.get("type")
        if kind == "error":   # e.g. {"type":"error","message":"Not signed in..."} with rc=0
            return f"Error: {e.get('message', '')}", None
        if kind == "text":
            segs[-1] += str(e.get("data") or "")
        elif kind == "tool_call" and segs[-1]:
            segs.append("")
        elif kind == "end":
            served = ",".join(sorted(e.get("modelUsage") or {})) or None
    return "\n".join(x for x in segs if x), served


def balance_exhausted(status, raw, out, err):
    """grok only. raw = streaming-json bytes before unwrap. A failed run is billing when a billing phrase
    sits in the stderr tail, in an {"type":"error"} event, or leads plain (non-JSON) stdout; a PASS only
    when its whole short output leads with grok's own wording. Text events are never searched, so a
    review quoting "402 Payment Required" stays what classify() said."""
    if status in ("PASS", "PONG_FAIL", "TIMEOUT", "SECRET_BLOCK"):
        head = next((ln for ln in out.splitlines() if ln.strip()), "")
        return status == "PASS" and raw is out and len(out.strip()) < 300 and bool(BALANCE_STRICT.search(head))
    if BALANCE.search("\n".join(err.splitlines()[-40:])):
        return True
    if raw is not out:   # JSON event stream: only error events count
        for ln in raw.splitlines():
            try:
                e = json.loads(ln)
            except ValueError:
                continue
            if isinstance(e, dict) and e.get("type") == "error" and BALANCE.search(ln):
                return True
        return False
    return bool(BALANCE.search(next((ln for ln in out.splitlines() if ln.strip()), "")))


def served_model(tool, err):
    m = None
    if tool == "codex":
        m = re.search(r"^model:\s*(\S+)", err, re.M)
    elif tool in ("opencode", "nim"):
        m = re.search(r"build · (\S+)", err)
    return m.group(1) if m else None


def classify(rc, out, err, elapsed, cap, timed_out, pong):
    if timed_out:
        return "TIMEOUT"
    if rc != 0:
        tail = "\n".join(err.splitlines()[-40:])   # past any echoed prompt; CLIs print their errors last
        if RATE.search(tail) or RATE.search(out):
            return "RATE_LIMIT"
        if DENIAL.search(tail) and not out.strip():
            return "STDERR_DENIAL"
        # LAUNCH_ERROR = the CLI rejected the invocation (no binary / usage error), never "it was fast":
        # a server HTTP 400 one second in is a model-side ERROR (review 2026-09-22)
        return "LAUNCH_ERROR" if rc == 127 or USAGE.search(tail) else "ERROR"
    if not out.strip():
        return "STDERR_DENIAL" if DENIAL.search(err) else "EMPTY"
    # a banner on stdout does not clear a denial on stderr
    if DENIAL.search(err) and len(out.strip()) < 200:
        return "STDERR_DENIAL"
    # an error envelope LEADS the output whatever its length; the anywhere-match stays short-only so a
    # long review that merely quotes "Error:" is not misread (review 2026-09-22: the <2000 gate alone
    # let "Error: "+1993 chars read PASS). Ignore fenced code blocks (plan r54: Error: in model Python).
    outer = _text_outside_markdown_fences(out)
    if outer.strip():
        _expl = re.compile(r"corrected below|the seed", re.I)
        if "```" in out:
            nonempty = [ln for ln in outer.splitlines() if ln.strip()]
            for idx, ln in enumerate(nonempty):
                if not STDOUT_ERR.search(ln):
                    continue
                if idx == 0:
                    if not _expl.search(ln):
                        return "STDOUT_ERROR"
                break
        else:
            first = outer.strip().splitlines()[0]
            if STDOUT_ERR.search(first) or (
                len(outer) < 2000 and STDOUT_ERR.search(outer)
            ):
                return "STDOUT_ERROR"
    if pong:
        # digit-bounded: "14200" must not satisfy 420, prose around the number may
        return "PASS" if re.search(rf"(?<!\d){pong}(?!\d)", out) else "PONG_FAIL"
    return "PASS"


def run_one(tool, a, prompt_text, argv_override=None, stdin_override=None):
    outdir = Path(a.outdir).resolve(); outdir.mkdir(parents=True, exist_ok=True)
    a.outdir = str(outdir)   # build() reads a.outdir; a relative HOME/-o path breaks under the child's cwd
    cwd = Path(a.cwd).resolve() if a.cwd else outdir / f"_dir_{a.name}"   # absolute: grok's --cwd is read from the child's cwd
    cwd.mkdir(parents=True, exist_ok=True)
    # resolve attachments ONCE: the scan and the child (running in `cwd`, not here) must read the same
    # file — a relative `-f x.md` would otherwise point the child at cwd/x.md, a file never scanned
    a.files = [str(Path(f).resolve()) for f in a.files]
    # argv strings the caller controls are scanned too (a credential pasted as --model would otherwise leave)
    texts = [prompt_text, a.model, str(a.effort)] + a.files + [Path(f).read_text(errors="replace") for f in a.files]
    hits = scan_secrets(texts)
    res = {"name": a.name, "tool": tool, "model": a.model, "cap": a.timeout, "pong": a.pong}
    if hits:
        res.update(status="SECRET_BLOCK", hits=hits, elapsed=0, rc=None)
        return finish(res, outdir, a.name)
    pong = None
    if a.pong:
        # arithmetic nonce, not "reply with exactly PONG-<hex>": mistral-nemotron via NIM stalled
        # 2/2 on the literal-echo shape (120-180s, route line printed) and answered 2+3 in 2.5s
        x, y = int.from_bytes(os.urandom(2), "big") % 900 + 100, int.from_bytes(os.urandom(2), "big") % 900 + 100
        pong = str(x + y)
        prompt_text = f"What is {x}+{y}? Answer with the number only."
    t0 = time.time(); timed_out = False; argv = []
    # opencode/nim share one sqlite DB: two concurrent launches → "database is locked", rc=1.
    # The lock is taken BEFORE build() stages 00-BRIEF.md, so a waiting invocation on a shared --cwd
    # cannot overwrite the packet the running one is reading; build() (grok's auth rsync included)
    # runs INSIDE the try so a failed/interrupted seed still reaches the HOME cleanup below
    lock = open(Path(tempfile.gettempdir()) / "dispatch-opencode.lock", "w") if tool in ("opencode", "nim") else None
    try:
        if lock: fcntl.flock(lock, fcntl.LOCK_EX)
        argv, env, stdin_text = (argv_override, dict(os.environ), stdin_override) if argv_override \
            else build(tool, a, prompt_text, cwd)
        if stdin_text is PROMPT_ON_STDIN:   # selftest: feed the real (nonce-bearing) prompt like codex gets it
            stdin_text = prompt_text
        p = subprocess.run(argv, input=stdin_text.encode() if stdin_text is not None else None, capture_output=True, timeout=a.timeout,
                           env=env, cwd=str(cwd),
                           stdin=None if stdin_text is not None else subprocess.DEVNULL)
        rc, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, out, err, timed_out = 124, e.stdout or b"", e.stderr or b"", True
    except OSError as e:   # no binary (ENOENT), argv over ARG_MAX (E2BIG), not executable: nothing launched
        rc, out, err = 127, b"", str(e).encode()
    except subprocess.CalledProcessError as e:   # build()'s seeding rsync failed → nothing launched
        rc, out, err = 127, b"", b"seed failed: " + (e.stderr or b"")
    finally:
        if lock: fcntl.flock(lock, fcntl.LOCK_UN); lock.close()
        home = outdir / f"_home_{a.name}"
        shutil.rmtree(home, ignore_errors=True)   # copied auth never survives
        home_leak = home.exists()
        if home_leak:
            print(f"WARNING: copied credentials still present at {home}", file=sys.stderr)
    dec = lambda b: b.decode(errors="replace") if isinstance(b, bytes) else (b or "")
    out, err = dec(out), dec(err)
    elapsed = round(time.time() - t0, 1)
    served = served_model(tool, err)
    raw = out
    if tool == "grok":
        (outdir / f"{a.name}-raw.json").write_text(out)
        out, served = unwrap_grok(out)
        if out == raw:
            out = raw   # same object: balance_exhausted reads "not JSON" from identity
    (outdir / f"{a.name}-out.txt").write_text(out)
    (outdir / f"{a.name}-err.txt").write_text(err)
    status = classify(rc, out, err, elapsed, a.timeout, timed_out, pong)
    if tool == "grok" and rc != 127 and balance_exhausted(status, raw, out, err):
        status = "BALANCE_EXHAUSTED"
    if home_leak:
        status = "ERROR"; res["home_leak"] = str(home)   # a PASS must never leave an auth copy behind
    res.update(status=status, rc=rc,
               elapsed=elapsed, out_bytes=len(out), err_bytes=len(err),
               served_model=served, out=str(outdir / f"{a.name}-out.txt"),
               err=str(outdir / f"{a.name}-err.txt"), cwd=str(cwd),
               # --effort reaches codex, grok, and un-suffixed agy; opencode -m #variant not forwarded
               effort_applied=(tool in ("codex", "grok") or (tool == "agy" and "--effort" in argv)))
    return finish(res, outdir, a.name)


def run_with_fallback(tool, a, prompt_text, fallback=True):
    """grok first; on BALANCE_EXHAUSTED re-run ONCE on cursor-agent (Cursor pool) in the same cwd.
    The grok attempt keeps its own <name>-result.json; the fallback writes <name>-cursor-*, and its
    result carries fallback_from so a reader can see which pool answered. No retry of grok itself."""
    res = run_one(tool, a, prompt_text)
    if tool != "grok" or res["status"] != "BALANCE_EXHAUSTED" or not fallback:
        return res
    fb = argparse.Namespace(**vars(a))
    fb.name, fb.model, fb.cwd = f"{a.name}-cursor", getattr(a, "fallback_model", None) or GROK_FALLBACK_MODEL, res["cwd"]
    print(f"grok allowance exhausted -> falling back to cursor-agent --model {fb.model}", file=sys.stderr)
    res2 = run_one("cursor", fb, prompt_text)
    res2["fallback_from"] = {"tool": "grok", "model": a.model, "status": res["status"], "name": a.name}
    res2["served_model_note"] = "cursor-agent prints no served model; identity rests on the requested slug"
    res["superseded_by"] = fb.name   # a reader of <name>-result.json must find the answer that counts
    (Path(a.outdir) / f"{a.name}-result.json").write_text(json.dumps(res, indent=1))
    return finish(res2, Path(a.outdir), fb.name)


def finish(res, outdir, name):
    (outdir / f"{name}-result.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k not in ("out", "err")}))
    print(res["status"])
    return res


def selftest():
    """Known-bad fixtures must NOT read PASS; known-good must. Uses the wrapper's own path."""
    d = Path(tempfile.mkdtemp(prefix="dispatch-selftest-"))
    os.environ["DISPATCH_SELFTEST_KEY"] = "abcdef0123456789SECRET"
    os.environ["dispatch_selftest_password"] = "short-pass"   # lowercase name, 10 chars
    def A(**kw):
        base = dict(model="x", outdir=os.path.relpath(d), name="t", cwd=None, timeout=3, effort="medium",
                    files=[], pong=False)
        base.update(kw); return argparse.Namespace(**base)
    cases = [
        ("good",        A(name="good"),  "hello", ["sh", "-c", "echo real output"], "PASS"),
        ("timeout",     A(name="to"),    "x", ["sh", "-c", "sleep 10"], "TIMEOUT"),
        ("empty",       A(name="empty"), "x", ["sh", "-c", "true"], "EMPTY"),
        ("stdout_err",  A(name="se"),    "x", ["sh", "-c", "echo 'Error: model not found'"], "STDOUT_ERROR"),
        ("denial",      A(name="den"),   "x", ["sh", "-c", "echo 'tool call denied: permission' >&2"], "STDERR_DENIAL"),
        ("launch",      A(name="la"),    "x", ["sh", "-c", "echo 'error: unrecognized arguments: --foo' >&2; exit 2"], "LAUNCH_ERROR"),
        ("no_binary",   A(name="nb"),    "x", ["/nonexistent/cli"], "LAUNCH_ERROR"),
        ("fast_server_err", A(name="fs"), "x", ["sh", "-c", "echo 'HTTP 400 Bad Request' >&2; exit 1"], "ERROR"),  # fast ≠ launch
        # codex echoes the prompt into stderr: a packet line "Usage: python3 x.py" 60 lines above the
        # real error must not decide the status (live 2026-09-22: quota hit read as LAUNCH_ERROR)
        ("echo_quota",  A(name="eq"),    "x", ["sh", "-c", "{ echo user; echo 'Usage: python3 analyze.py'; seq 60; "
                                               "echo 'ERROR: You have hit your usage limit. try again at 11:48 PM.'; } >&2; exit 1"], "RATE_LIMIT"),
        ("echo_srv",    A(name="es"),    "x", ["sh", "-c", "{ echo user; echo 'Usage: python3 analyze.py'; seq 60; "
                                               "echo 'HTTP 500 Internal Server Error'; } >&2; exit 1"], "ERROR"),
        ("rate",        A(name="rl"),    "x", ["sh", "-c", "echo 'HTTP 429 Too Many' >&2; exit 1"], "RATE_LIMIT"),
        ("secret_env",  A(name="sec"),   "key=abcdef0123456789SECRET", ["sh", "-c", "echo leaked"], "SECRET_BLOCK"),
        ("secret_lower_short", A(name="sl"), "pw is short-pass", ["sh", "-c", "echo leaked"], "SECRET_BLOCK"),
        ("secret_shape",A(name="sh"),    "sk-" + "A" * 26, ["sh", "-c", "echo leaked"], "SECRET_BLOCK"),   # built at runtime so
        ("secret_model",A(name="sm", model="sk-" + "A" * 26), "x", ["sh", "-c", "echo leaked"], "SECRET_BLOCK"),  # this source can be a packet
        ("long_error",  A(name="le"),    "x", ["sh", "-c", "printf 'Error: %s' \"$(head -c 3000 /dev/zero | tr '\\0' x)\""], "STDOUT_ERROR"),
        ("long_review", A(name="lr"),    "x", ["sh", "-c", "head -c 3000 /dev/zero | tr '\\0' x; echo; echo 'Error: quoted mid-review'"], "PASS"),
        ("json_env",    A(name="je"),    "x", ["sh", "-c", "echo '{\"error\":\"HTTP 400 Bad Request\"}'"], "STDOUT_ERROR"),
        ("banner_denial",A(name="bd"),   "x", ["sh", "-c", "echo 'Starting agent'; echo 'permission denied' >&2"], "STDERR_DENIAL"),
        ("not_found_prose", A(name="nf"), "x", ["sh", "-c", "echo 'The config file was not found, so I created one.'"], "PASS"),
        ("codex_banner", A(name="cb"),   "x", ["sh", "-c", "echo 1435; printf 'model: m\\napproval: never\\n' >&2"], "PASS"),  # live 2026-09-22
        ("pong_fail",   A(name="pf", pong=True), "", ["sh", "-c", "echo 7"], "PONG_FAIL"),
        ("pong_substr", A(name="ps", pong=True), "", ["sh", "-c", "read -r l; set -- $l; x=${3%%+*}; y=${3#*+}; y=${y%%\?}; echo 1$((x+y))0"], "PONG_FAIL"),   # 1<sum>0 ⊃ sum
        ("pong_prose",  A(name="pp", pong=True), "", ["sh", "-c", "read -r l; set -- $l; x=${3%%+*}; y=${3#*+}; y=${y%%\?}; echo \"The answer is $((x+y)).\""], "PASS"),
        ("stdin_path",  A(name="si"),    "x", ["sh", "-c", "cat"], "PASS"),   # codex feeds the prompt on stdin
        # grok allowance spent (2026-12-01): both envelope positions trigger; a review quoting 402 does not;
        # the same stderr from a non-grok tool stays ERROR; a plain 429 stays RATE_LIMIT
        ("g_bal_stderr", A(name="gb1"),  "x", ["sh", "-c", "echo 'request error: 402 Payment Required: usage balance exhausted' >&2; exit 1"], "BALANCE_EXHAUSTED"),
        ("g_bal_event",  A(name="gb2"),  "x", ["sh", "-c", "echo '{\"type\":\"error\",\"message\":\"You are out of credits or over your spending limit. Add credits and retry.\"}'"], "BALANCE_EXHAUSTED"),
        ("g_quote_402",  A(name="gb3"),  "x", ["sh", "-c", "echo '{\"type\":\"text\",\"data\":\"Finding: handler returns 402 Payment Required without a body. PROCEED\"}'"], "PASS"),
        ("o_bal_stderr", A(name="gb4"),  "x", ["sh", "-c", "echo 'request error: 402 Payment Required' >&2; exit 1"], "LAUNCH_ERROR"),  # USAGE's "required"; pre-existing
        ("g_rate",       A(name="gb5"),  "x", ["sh", "-c", "echo 'HTTP 429 Too Many Requests' >&2; exit 1"], "RATE_LIMIT"),
        # review 2026-12-01: a bare 402 is not billing; plain/empty/nested shapes are; a throttle is not
        ("g_rust_402",   A(name="gb6"),  "x", ["sh", "-c", "echo 'thread main panicked at src/net.rs:402:13' >&2; exit 101"], "ERROR"),
        ("g_quote_err",  A(name="gb7"),  "x", ["sh", "-c", "echo '{\"type\":\"text\",\"data\":\"Error: handler returns 402 Payment Required on retry. FIX\"}'"], "STDOUT_ERROR"),
        ("g_plain_rc0",  A(name="gb8"),  "x", ["sh", "-c", "echo 'request failed: usage balance exhausted (402)'"], "BALANCE_EXHAUSTED"),
        ("g_empty_err",  A(name="gb9"),  "x", ["sh", "-c", "echo 'out of credits or over your spending limit' >&2"], "BALANCE_EXHAUSTED"),
        ("g_nested_evt", A(name="gb10"), "x", ["sh", "-c", "echo '{\"type\":\"error\",\"error\":{\"code\":402,\"message\":\"Payment Required\"}}'"], "BALANCE_EXHAUSTED"),
        ("g_throttle",   A(name="gb11"), "x", ["sh", "-c", "echo 'usage limit reached, retry in 60s' >&2; exit 1"], "RATE_LIMIT"),
        ("g_long_quote", A(name="gb12"), "x", ["sh", "-c", "head -c 400 /dev/zero | tr '\\0' x; echo; echo 'the banner says usage balance exhausted. PROCEED'"], "PASS"),
    ]
    fails = 0
    for label, a, prompt, argv, want in cases:
        stdin = "packet on stdin" if label == "stdin_path" else PROMPT_ON_STDIN if label.startswith("pong_") else None
        got = run_one("grok" if label.startswith("g_") else "opencode", a, prompt,
                      argv_override=argv, stdin_override=stdin)["status"]
        ok = got == want
        fails += not ok
        print(f"  {'ok ' if ok else 'BAD'} {label:12s} want={want:13s} got={got}")
    # build() shape fixtures — the argv path the live fixtures above bypass via argv_override
    # (2026-09-22: agy's missing --effort shipped through 11/11 green because nothing exercised build)
    shape = [
        ("codex_stdin",   "codex",    A(model="m"),        lambda v, s: v[:2] == ["codex", "exec"] and v[-1] == "-"
                                                            and "model_reasoning_effort=medium" in v and s == "P"
                                                            and "read-only" in v),
        ("agy_bare",      "agy",      A(model="g-flash"),  lambda v, s: v[v.index("--effort")+1] == "medium" and v[-2:] == ["-p", "P"]),
        ("agy_suffixed",  "agy",      A(model="g-flash-high"), lambda v, s: "--effort" not in v and v[-2:] == ["-p", "P"]),
        ("opencode_f_last","opencode",A(model="m", files=["x.md"]), lambda v, s: v.index("-f") > v.index("-m") + 2
                                                            and "--dir" not in v
                                                            and v[-4:] == ["-f", "00-BRIEF.md", "-f", "x.md"]),
        ("nim_same_shape","nim",      A(model="m"),        lambda v, s: v[:4] == ["opencode", "run", "--standalone", "--auto"]),
        ("cursor_ask",    "cursor",   A(model="grok-4.7-medium"), lambda v, s: v[:3] == ["cursor-agent", "-p", "--trust"]
                                                            and v[v.index("--mode")+1] == "ask" and "--force" not in v
                                                            and v[v.index("--model")+1] == "grok-4.7-medium"
                                                            and v[-1].startswith("Read ./00-BRIEF.md") and "P" not in v),
    ]
    for label, tool, a, check in shape:
        cwd = d / f"_dir_{label}"; cwd.mkdir(exist_ok=True)
        a.outdir = str(d)
        v, env, s = build(tool, a, "P", cwd)
        try:
            ok = bool(check(v, s))
        except (ValueError, IndexError):   # a missing flag is a BAD row, not a crash
            ok = False
        fails += not ok
        print(f"  {'ok ' if ok else 'BAD'} {label:12s} shape {'ok' if ok else v}")
    # integration fixtures — real build() → real launch, against fake executables (review 2026-09-22:
    # nothing exercised argv+env+staging+HOME cleanup together). Fake HOME so grok's rsync seeds and
    # its absolute ~/.grok/bin/grok path resolve to fakes; fake opencode shadows the real one on PATH.
    real_home, real_path = os.environ["HOME"], os.environ["PATH"]
    fake_home = d / "home"; (fake_home / ".grok" / "bin").mkdir(parents=True)
    (fake_home / ".grok" / "auth.json").write_text('{"fixture": true}')
    # a live daemon socket deep enough that its seeded copy passes the 104-byte sun_path limit
    # (bound by relative name, so the fixture itself is not limited): the seed must skip it
    sockdir = fake_home / ".grok" / "agent-host-daemon" / ("d" * 90); sockdir.mkdir(parents=True)
    import socket
    _cwd0 = os.getcwd(); os.chdir(sockdir)
    try:
        _sock = socket.socket(socket.AF_UNIX); _sock.bind("daemon.sock"); _sock.close()
    finally:
        os.chdir(_cwd0)
    fg = fake_home / ".grok" / "bin" / "grok"
    fg.write_text('#!/bin/sh\ncase "$*" in *"--output-format streaming-json"*) ;; *) echo "other mode"; exit 0;; esac\n'
                  'echo "$*" > "$HOME/../grok-argv-$(basename "$HOME").txt"\n'
                  'test -f "$HOME/.grok/auth.json" || { echo \'{"type":"error","message":"session expired"}\'; exit 0; }\n'
                  'test -f "$HOME/.grok/BROKE" && { echo \'{"type":"error","message":"402: usage balance exhausted"}\'; exit 0; }\n'
                  'echo \'{"type":"text","data":"Reading the brief."}\'; echo \'{"type":"tool_call","toolName":"read_file"}\'\n'
                  'printf \'{"type":"text","data":"HOME=%s "}\\n{"type":"text","data":"%s"}\\n\' "$HOME" "$(cat ./00-BRIEF.md)"\n'
                  'echo \'{"type":"end","modelUsage":{"g-served":{"modelCalls":1}}}\'\n')
    fg.chmod(0o755)
    fo = d / "bin"; fo.mkdir(); (fo / "opencode").write_text('#!/bin/sh\nfor f in "$@"; do :; done; cat "$f"\n')
    (fo / "opencode").chmod(0o755)
    calls = d / "cursor-calls.log"   # fake cursor-agent records argv + cwd, so "not invoked" is checkable
    (fo / "cursor-agent").write_text(f'#!/bin/sh\necho "$(pwd -P)|$*" >> "{calls}"\necho "CURSOR-ANSWER PROCEED"\n')
    (fo / "cursor-agent").chmod(0o755)
    os.environ["HOME"], os.environ["PATH"] = str(fake_home), f"{fo}:{real_path}"
    integ = []
    try:
        r = run_one("grok", A(name="ig", model="g"), "BRIEF-BODY")
        home_after = (Path(r["cwd"]).parent / "_home_ig").exists()
        out = Path(r["out"]).read_text()
        integ.append(("grok_seeded", r["status"] == "PASS" and "BRIEF-BODY" in out
                      and f"HOME={Path(r['cwd']).parent / '_home_ig'}" in out and not home_after, r["status"]))
        integ.append(("grok_served", r["served_model"] == "g-served" and not out.lstrip().startswith("{"),
                      r["served_model"]))
        av = (d / "grok-argv-_home_ig.txt").read_text()
        integ.append(("grok_effort", " --effort medium " in f" {av} " and r["effort_applied"] is True, av[:60]))
        integ.append(("grok_turns", out.splitlines()[0] == "Reading the brief."
                      and out.splitlines()[-1].endswith(" BRIEF-BODY"), out.splitlines()[-1][-20:]))
        (fake_home / ".grok" / "auth.json").unlink()   # signed out: rc 0 + JSON error envelope
        r = run_one("grok", A(name="iu", model="g"), "x")
        integ.append(("grok_signed_out", r["status"] == "STDOUT_ERROR" and r["served_model"] is None, r["status"]))
        (fake_home / ".grok" / "auth.json").write_text('{"fixture": true}')
        # grok allowance spent → one cursor-agent re-run in grok's cwd, ask mode, Cursor-pool grok slug
        (fake_home / ".grok" / "BROKE").write_text("")
        r = run_with_fallback("grok", A(name="ifb", model="g"), "FB-BRIEF")
        log = calls.read_text() if calls.exists() else ""
        integ.append(("grok_fallback", r["status"] == "PASS" and r["tool"] == "cursor"
                      and (r.get("fallback_from") or {}).get("status") == "BALANCE_EXHAUSTED"
                      and log.count("\n") == 1 and log.startswith(r["cwd"] + "|") and r["cwd"].endswith("_dir_ifb")
                      and "--mode ask --model grok-4.7-medium" in log and (Path(r["cwd"]) / "00-BRIEF.md").read_text() == "FB-BRIEF"
                      and json.loads((d / "ifb-result.json").read_text())["status"] == "BALANCE_EXHAUSTED"
                      and json.loads((d / "ifb-result.json").read_text()).get("superseded_by") == "ifb-cursor",
                      f"{r['status']} calls={log.count(chr(10))}"))
        # a packet over ARG_MAX must still reach cursor (staged file, short argv), never a traceback
        calls.unlink(missing_ok=True)
        big = "y" * 2_000_000
        r = run_with_fallback("grok", A(name="ibig", model="g"), big)
        log = calls.read_text() if calls.exists() else ""
        integ.append(("grok_fb_big", r["status"] == "PASS" and len(log) < 2000
                      and (Path(r["cwd"]) / "00-BRIEF.md").read_text() == big, f"{r['status']} argv={len(log)}"))
        # main(): exit code, last status line and --fallback-model wiring through the real CLI path
        calls.unlink(missing_ok=True)
        pf = d / "pf.md"; pf.write_text("MAIN-BRIEF")
        mp = subprocess.run([sys.executable, os.path.abspath(__file__), "grok", "--model", "g", "--prompt-file", str(pf),
                             "--outdir", str(d / "m"), "--fallback-model", "fm-x"], capture_output=True, text=True)
        log = calls.read_text() if calls.exists() else ""
        integ.append(("main_fallback", mp.returncode == 0 and mp.stdout.splitlines()[-1] == "PASS"
                      and "--model fm-x" in log, f"rc={mp.returncode} last={mp.stdout.splitlines()[-1:]}"))
        calls.unlink(missing_ok=True)
        r = run_with_fallback("grok", A(name="inf", model="g"), "x", fallback=False)
        integ.append(("grok_no_fallback", r["status"] == "BALANCE_EXHAUSTED" and not calls.exists(), r["status"]))
        (fake_home / ".grok" / "BROKE").unlink()
        r = run_with_fallback("grok", A(name="iok", model="g"), "x")
        integ.append(("grok_ok_no_cursor", r["status"] == "PASS" and r["tool"] == "grok" and not calls.exists(), r["status"]))
        shutil.rmtree(fake_home / ".grok" / "sessions", ignore_errors=True)
        os.environ["HOME"] = str(d / "no-such-home")   # rsync source missing → seed fails inside build()
        r = run_one("grok", A(name="is", model="g"), "x")
        integ.append(("grok_seed_fail", r["status"] == "LAUNCH_ERROR" and not (d / "_home_is").exists(), r["status"]))
        os.environ["HOME"] = str(fake_home)
        att = d / "att.md"; att.write_text("ATTACHED")
        r = run_one("opencode", A(name="io", model="m", files=[os.path.relpath(att)]), "x")
        integ.append(("opencode_abs_file", r["status"] == "PASS" and Path(r["out"]).read_text().strip() == "ATTACHED",
                      r["status"]))   # the last -f is the attachment, resolved absolute
    finally:
        os.environ["HOME"], os.environ["PATH"] = real_home, real_path
    for label, ok, got in integ:
        fails += not ok
        print(f"  {'ok ' if ok else 'BAD'} {label:12s} integ got={got}")
    shutil.rmtree(d, ignore_errors=True)
    n = len(cases) + len(shape) + len(integ)
    print(f"selftest: {n-fails}/{n}")
    return 0 if fails == 0 else 1


def main():
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    ap = argparse.ArgumentParser()
    ap.add_argument("tool", choices=TOOLS)
    ap.add_argument("--model", required=True)
    ap.add_argument("--prompt-file")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--name")
    ap.add_argument("--cwd")
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--files", nargs="*", default=[])
    ap.add_argument("--pong", action="store_true")
    ap.add_argument("--sandbox", default="read-only",
                    choices=("read-only", "workspace-write", "danger-full-access"),
                    help="codex exec sandbox (ignored for other tools)")
    ap.add_argument("--no-fallback", action="store_true",
                    help="grok: stop at BALANCE_EXHAUSTED instead of re-running on cursor-agent")
    ap.add_argument("--fallback-model", default=GROK_FALLBACK_MODEL,
                    help="cursor-agent model for the grok fallback lane")
    a = ap.parse_args()
    a.name = a.name or a.tool
    if not a.pong and not a.prompt_file:
        ap.error("--prompt-file required unless --pong")
    prompt = Path(a.prompt_file).read_text() if a.prompt_file else ""
    res = run_with_fallback(a.tool, a, prompt, fallback=not a.no_fallback)
    sys.exit(0 if res["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
