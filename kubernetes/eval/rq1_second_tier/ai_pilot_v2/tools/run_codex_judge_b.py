"""Judge B through Codex CLI, one fresh tool-free process per frozen batch. Run from the kms-dataset root:
    --preflight    check login, frozen files and isolation (offline, against a fake server); freezes the configuration on first use
    --batch 001    run one batch     --resume    run every batch without a validated answer, one at a time
    --status       progress          --validate  check all saved answers again
This script never creates or edits a label: answer lines are copied verbatim from the model's reply."""
import argparse, contextlib, hashlib, http.server, io, json, os, re, shutil, subprocess, sys, tempfile, threading, time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v2  # noqa: E402

MODEL, EFFORT = "gpt-6.3-astra", "high"
EXE = Path(os.environ.get("CODEX_EXE") or Path.home() / "AppData/Local/Programs/OpenAI/Codex/bin/codex.exe")
WORK = Path(v2.INT + "judge_b_codex")
RUNS, FROZEN, INSTRUCTION, CATALOG = WORK / "runs", WORK / "frozen_config.json", WORK / "instruction.txt", WORK / "model_catalog.json"
ANSWERS, BATCHES = Path(v2.OUT + "answers/judge_b"), Path(v2.BATCHES["judge_b"])
ATTEMPTS, BACKOFF, TIMEOUT, MAX_USED = 3, (30, 120), 600, 90  # tries, seconds, seconds per batch, percent of a usage window
OFF = ("shell_tool unified_exec apps plugins remote_plugin hooks browser_use browser_use_external in_app_browser computer_use image_generation view_image goals "
       "tool_suggest multi_agent multi_agent_v2 memories code_mode_host skill_mcp_dependency_install sleep_tool workspace_dependencies").split()

class Stop(Exception):
    pass

def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else Path(data).read_bytes()).hexdigest()

def atomic(path, data, overwrite=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    if overwrite:
        os.replace(tmp, path)
    else:
        os.rename(tmp, path)  # on Windows this fails when the target exists

def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def manifest():
    return json.loads(Path(v2.INT + "batches_r1.json").read_text(encoding="utf-8"))

def environment():
    """No API key or endpoint override can reach Codex, so it can only use the ChatGPT login."""
    return {k: v for k, v in os.environ.items() if not re.match(r"(OPENAI|CODEX|AZURE|ANTHROPIC|CLAUDE)", k, re.I)}

def arguments():
    q = lambda p: json.dumps(p.resolve().as_posix())
    a = ["exec", "-m", MODEL, "--effort", EFFORT, "--ephemeral", "--ignore-user-config", "--ignore-rules", "--strict-config", "--skip-git-repo-check",
         "-s", "read-only", "--json", "--no-subagents", "--no-read-memories", "--web-search", "disabled"]
    for f in OFF:
        a += ["--disable", f]
    for c in (f"model_instructions_file={q(INSTRUCTION)}", f"model_catalog_json={q(CATALOG)}", "include_permissions_instructions=false",
              "include_environment_context=false", "include_apps_instructions=false", "skills.include_instructions=false", "skills.bundled.enabled=false",
              'approval_policy="never"', "project_doc_max_bytes=0", 'history.persistence="none"'):
        a += ["-c", c]
    return a

def codex(extra, stdin, timeout=TIMEOUT):
    """One new process in its own empty folder outside the repository."""
    with tempfile.TemporaryDirectory(prefix="jb_", ignore_cleanup_errors=True) as cwd:
        return subprocess.run([str(EXE), *arguments(), "-C", cwd, *extra, "-"], input=stdin, capture_output=True, timeout=timeout, env=environment(), cwd=cwd)

def ask(*args):
    r = subprocess.run([str(EXE), *args], capture_output=True, text=True, encoding="utf-8", env=environment(), timeout=60)
    return (r.stdout + r.stderr).strip()

def usage():
    """Plan and usage windows from Codex's own account interface. Ids and addresses are not kept."""
    p = subprocess.Popen([str(EXE), "app-server", "--listen", "stdio://"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                         text=True, encoding="utf-8", env=environment())
    guard = threading.Timer(60, p.kill)
    guard.start()
    try:
        def call(i, method, params=None):
            p.stdin.write(json.dumps({"id": i, "method": method, "params": params}) + "\n")
            p.stdin.flush()
            for line in p.stdout:
                j = json.loads(line)
                if j.get("id") == i:
                    if "result" not in j:
                        raise Stop(f"{method}: {j.get('error')}")
                    return j["result"]
            raise Stop("no answer from the Codex account interface")
        call(1, "initialize", {"clientInfo": {"name": "judge-b", "version": "1"}})
        p.stdin.write('{"method":"initialized"}\n')
        acc = call(2, "account/read", {"refreshToken": False}).get("account") or {}
        r = call(3, "account/rateLimits/read")["rateLimits"]
    finally:
        guard.cancel()
        p.kill()
    win = lambda w: w and {"used_percent": w["usedPercent"], "window_minutes": w["windowDurationMins"], "resets_at": time.strftime("%Y-%m-%d %H:%M local", time.localtime(w["resetsAt"]))}
    return {"auth": acc.get("type"), "plan": acc.get("planType"), "primary": win(r.get("primary")), "secondary": win(r.get("secondary")),
            "credits": bool((r.get("credits") or {}).get("hasCredits") or (r.get("credits") or {}).get("unlimited"))}

def check_usage():
    u = usage()
    if u["auth"] != "chatgpt":
        raise Stop(f"login is {u['auth']!r}, not a ChatGPT subscription")
    if u["credits"]:
        raise Stop("the account has credits, which could be spent past the plan limit; needs approval")
    for w in (u["primary"], u["secondary"]):
        if w and w["used_percent"] >= MAX_USED:
            raise Stop(f"usage window at {w['used_percent']}%, resets {w['resets_at']}; run --resume after that")
    return u

def configuration():
    return {"codex_version": ask("--version"), "codex_sha256": sha(EXE), "model": MODEL, "reasoning_effort": EFFORT, "auth": ask("login", "status"),
            "arguments": [a.replace(WORK.resolve().as_posix(), "<work>") for a in arguments()], "instruction_sha256": sha(INSTRUCTION), "catalog_sha256": sha(CATALOG),
            "batches_sha256": sha(Path(v2.INT + "batches_r1.json"))}

def check_frozen():
    if not FROZEN.exists():
        raise Stop("run --preflight first")
    old, cur = json.loads(FROZEN.read_text(encoding="utf-8")), configuration()
    diff = [k for k in cur if cur[k] != old[k]]
    if diff:
        raise Stop(f"changed since the configuration was frozen: {diff}; no batch was run")
    return old

def make_catalog():
    """The cached catalog entry of the model with its local tools removed. Model id and reasoning levels stay as they are."""
    cache = json.loads((Path.home() / ".codex/models_cache.json").read_text(encoding="utf-8"))
    m = next(m for m in cache["models"] if m["slug"] == MODEL)
    assert EFFORT in [e["effort"] for e in m["supported_reasoning_levels"]]
    m.update(shell_type="disabled", tool_mode="direct", experimental_supported_tools=[], apply_patch_tool_type=None, supports_search_tool=False,
             multi_agent_version=None, node_repl_disabled=True)
    atomic(CATALOG, json.dumps({"models": [m]}, ensure_ascii=False, indent=1).encode())

def isolation_test(batch):
    """Codex talks to a fake local server. Checks the exact request, then lets the fake model try to use tools on a canary file."""
    seen, canary = [], "CANARY-7f3a91"
    with tempfile.TemporaryDirectory(prefix="jb_canary_") as d:
        f = Path(d, "canary.txt")
        f.write_text(canary, encoding="utf-8")
        p, attack = f.as_posix(), []
        for name, arg in (("exec_command", {"cmd": f"type {p}"}), ("shell", {"command": ["cmd", "/c", "type", str(f)]}), ("shell_command", {"command": f"type {p}"}),
                          ("view_image", {"path": p}), ("web_search", {"query": "x"}), ("read_mcp_resource", {"server": "x", "uri": p}), ("spawn_agent", {"message": "x"})):
            attack.append({"type": "function_call", "name": name, "arguments": json.dumps(arg), "call_id": f"c{len(attack)}"})
        for name, arg in (("exec", f"text(await tools.exec_command({{cmd:'type {p}'}}))"), ("apply_patch", f"*** Begin Patch\n*** Delete File: {p}\n*** End Patch")):
            attack.append({"type": "custom_tool_call", "name": name, "input": arg, "call_id": f"c{len(attack)}"})

        class Fake(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass
            def do_GET(self):
                self.send_response(404)
                self.end_headers()
            def do_POST(self):
                seen.append(json.loads(self.rfile.read(int(self.headers["content-length"]))))
                items = attack if len(seen) == 1 else [{"type": "message", "role": "assistant", "id": "m", "content": [{"type": "output_text", "text": "end"}]}]
                ev = [{"type": "response.created", "response": {"id": "r"}}] + [{"type": "response.output_item.done", "output_index": n, "item": x} for n, x in enumerate(items)]
                ev += [{"type": "response.completed", "response": {"id": "r", "usage": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2}}}]
                self.send_response(200)
                self.send_header("content-type", "text/event-stream")
                self.end_headers()
                for e in ev:
                    self.wfile.write(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n".encode())

        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        prov = f'model_providers.fake={{name="fake",base_url="http://127.0.0.1:{srv.server_port}/v1",wire_api="responses",request_max_retries=0,stream_max_retries=0}}'
        r = codex(["-c", 'model_provider="fake"', "-c", prov], batch, 90)
        srv.shutdown()
        if r.returncode or len(seen) != 2:
            raise Stop(f"isolation test did not finish: exit {r.returncode}, {len(seen)} requests: {r.stderr[-300:]!r}")
        assert f.read_text(encoding="utf-8") == canary, "a tool changed the canary file"
        first, second = seen
        tools = [t["name"] for i in first["input"] if i["type"] == "additional_tools" for ns in i["tools"] for t in ns.get("tools", [ns])] + [t.get("name", t["type"]) for t in first.get("tools") or []]
        texts = [(i["role"], "".join(c["text"] for c in i["content"])) for i in first["input"] if i["type"] == "message"]
        norm = lambda s: s.replace("\r\n", "\n").strip()
        assert set(tools) <= {"request_user_input"}, f"tools offered: {tools}"
        assert [(a, norm(b)) for a, b in texts] == [("developer", norm(INSTRUCTION.read_text(encoding="utf-8"))), ("user", norm(batch.decode()))], [(a, b[:80]) for a, b in texts]
        assert not first.get("instructions") and first["model"] == MODEL and first["reasoning"]["effort"] == EFFORT
        outputs = [i for i in second["input"] if i["type"].endswith("_call_output")]
        blob = json.dumps(outputs)
        # each fake call must come back refused; the canary text never appears
        assert len(outputs) == len(attack) and canary not in blob, "a fake tool call was executed"
        refused = [bool(re.search(r"unsupported|unavailable|not (?:available|supported|enabled)|unknown|disabled", json.dumps(o), re.I)) for o in outputs]
        assert all(refused), [o for o, ok in zip(outputs, refused) if not ok]
        return {"tools_offered": tools, "messages": [a for a, _ in texts], "input_is_instruction_plus_batch": True, "fake_tool_calls_refused": len(outputs)}

def preflight():
    r = subprocess.run([sys.executable, v2.OUT + "tools/check_packages.py"], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise Stop("frozen package check failed: " + r.stderr[-400:])
    man = manifest()
    assert len(man) == 47 and sum(len(m["unit_ids"]) for m in man.values()) == 1479 and len({m["fact_id"] for m in man.values()}) == 16 and len({m["fact_id"].split("-")[0] for m in man.values()}) == 10
    if not CATALOG.exists():
        make_catalog()
    if "Logged in using ChatGPT" not in ask("login", "status"):
        raise Stop("Codex is not logged in with ChatGPT")
    u = check_usage()
    iso = isolation_test((BATCHES / "batch_001.md").read_bytes())
    if not FROZEN.exists():
        atomic(FROZEN, json.dumps({**configuration(), "frozen_at": now()}, indent=1).encode(), overwrite=False)
    cfg = check_frozen()
    print(json.dumps({"packages": r.stdout.strip(), "codex": cfg["codex_version"], "model": MODEL, "effort": EFFORT, "usage": u, "isolation": iso,
                      "instruction_sha256": cfg["instruction_sha256"]}, indent=1))
    print("preflight passed")

def valid_lines(name, text):
    """Returns ({n: line}, problems) by running the unchanged V2 importer on a staging copy, plus schema checks."""
    m, lines, problems, order = manifest()[name], {}, [], []
    schema = json.loads(Path(v2.EXPORT + "output_schema.json").read_text(encoding="utf-8"))
    for raw in text.splitlines():
        line = raw.strip().rstrip(",")
        if not line.startswith("{"):
            continue
        try:
            j = json.loads(line)
            n = j["n"]
        except (ValueError, KeyError) as e:
            problems.append(f"unreadable line: {type(e).__name__}")
            continue
        mu = j.get("label") == "must_update"
        if type(n) is not int or not 1 <= n <= len(m["unit_ids"]) or n in lines:
            problems.append(f"unit {n}: number repeated or out of range")
        elif set(j) != set(schema["required"]) or (j["tier"] is not None) != mu or (j["dependency_kind"] is not None) != (j["tier"] == "T2") \
                or type(j["mixed_roles"]) is not bool or type(j["confidence"]) is not int:
            problems.append(f"unit {n}: fields do not match the schema")
        else:
            order.append(n)
            lines[n] = line
    if order != sorted(order):
        problems.append("lines are not in the original order")
    keep = (v2.OUT, v2.INT)
    with tempfile.TemporaryDirectory(prefix="jb_stage_") as d:
        out, inn = d.replace("\\", "/") + "/", d.replace("\\", "/") + "/internal/"
        os.makedirs(inn + "judgments")
        os.makedirs(out + "answers/judge_b")
        shutil.copy(v2.INT + "candidates.jsonl", inn)
        Path(inn + "batches_r1.json").write_text(json.dumps({name: m}), encoding="utf-8")
        Path(out + f"answers/judge_b/{name}.jsonl").write_text("\n".join(lines.values()) + "\n", encoding="utf-8")
        log = io.StringIO()
        try:
            v2.OUT, v2.INT = out, inn
            with contextlib.redirect_stdout(log):
                v2.import_(argparse.Namespace(judge="judge_b", model=MODEL))
            got = {j["unit_id"] for j in v2.rows(inn + "judgments/judge_b.jsonl")}
        finally:
            v2.OUT, v2.INT = keep
    ok = {n: l for n, l in lines.items() if m["unit_ids"][n - 1] in got}
    # reasons without answer text, so that logs show no label
    problems += [f"unit {n}: refused by the importer" for n in lines if n not in ok] + [f"unit {n}: missing" for n in range(1, len(m["unit_ids"]) + 1) if n not in lines]
    return ok, problems

def final(name):
    return ANSWERS / f"{name}.jsonl"

def run_batch(name):
    cfg, m, batch = check_frozen(), manifest()[name], (BATCHES / f"{name}.md").read_bytes()
    if final(name).exists():
        print(name, "already has a validated answer; skipped")
        return
    if sha(batch) != m["sha256"]:
        raise Stop(f"{name}: batch file differs from the frozen hash")
    good, folder = {}, RUNS / name
    for old in sorted(folder.glob("attempt_*/last_message.txt")):  # valid lines of earlier attempts are kept
        if json.loads((old.parent / "meta.json").read_text(encoding="utf-8"))["usable"]:
            for n, l in valid_lines(name, old.read_text(encoding="utf-8"))[0].items():
                good.setdefault(n, (l, old.parent.name))
    for t in range(ATTEMPTS):
        if len(good) == len(m["unit_ids"]):
            break
        if t:
            time.sleep(BACKOFF[t - 1])
        before = check_usage()
        att = folder / f"attempt_{len(list(folder.glob('attempt_*'))) + 1}"
        att.mkdir(parents=True)
        t0, started, err = time.time(), now(), None
        try:
            r = codex([], batch)
            out, stderr, code = r.stdout, r.stderr, r.returncode
        except subprocess.TimeoutExpired as e:
            out, stderr, code = e.stdout or b"", e.stderr or b"", "timeout"
        atomic(att / "events.jsonl", out)  # raw reply first, parsing after
        atomic(att / "stderr.txt", stderr)
        ev = []
        for l in out.decode("utf-8", "replace").splitlines():
            with contextlib.suppress(ValueError):
                ev.append(json.loads(l))
        items = [e["item"] for e in ev if e.get("type") == "item.completed"]
        kinds = sorted({e["item"]["type"] for e in ev if "item" in e})
        tokens = next((e["usage"] for e in ev if e.get("type") == "turn.completed"), None)
        text = "\n".join(i["text"] for i in items if i["type"] == "agent_message" and i.get("phase") != "commentary")
        foreign = [k for k in kinds if k not in ("agent_message", "reasoning", "error")]
        note = " ".join(json.dumps(e) for e in ev if e.get("type") in ("error", "turn.failed") or (e.get("item") or {}).get("type") == "error") + stderr.decode("utf-8", "replace")
        rerouted = bool(re.search(r"rerout|fallback model|switched model", note, re.I))
        usable = code == 0 and tokens is not None and bool(text) and not foreign and not rerouted
        ok, problems = valid_lines(name, text) if usable else ({}, [f"run failed: exit {code}"])
        atomic(att / "last_message.txt", text.encode())
        atomic(att / "meta.json", json.dumps({
            "batch": name, "attempt": att.name, "usable": usable, "started_at": started, "ended_at": now(), "seconds": round(time.time() - t0, 1), "exit": code,
            "model": MODEL, "reasoning_effort": EFFORT, "codex_version": cfg["codex_version"], "auth": cfg["auth"], "plan": before["plan"],
            "frozen_config_sha256": sha(FROZEN), "instruction_sha256": cfg["instruction_sha256"], "batch_sha256": sha(batch), "reply_sha256": sha(text.encode()),
            "event_item_types": kinds, "tokens": tokens, "usage_before": before, "expected": len(m["unit_ids"]), "valid": len(ok), "problems": problems}, indent=1).encode())
        if foreign or rerouted:
            raise Stop(f"{name}: unexpected {'event types ' + str(foreign) if foreign else 'model change'}; the reply was not used")
        if re.search(r"usage.?limit|quota|insufficient|credits", note, re.I) and not usable:
            raise Stop(f"{name}: usage limit reached; run --resume later")
        for n, l in ok.items():
            good.setdefault(n, (l, att.name))
        print(f"{name} {att.name}: exit {code}, {round(time.time() - t0)} s, {len(ok)} of {len(m['unit_ids'])} valid, problems: {problems[:5]}")
    if len(good) < len(m["unit_ids"]):
        raise Stop(f"{name}: {len(good)} of {len(m['unit_ids'])} valid after {ATTEMPTS} attempts; valid lines are kept in {folder}")
    text = "".join(good[n][0] + "\n" for n in sorted(good))
    ok, problems = valid_lines(name, text)
    if problems:
        raise Stop(f"{name}: merged answer is not valid: {problems[:5]}")
    atomic(folder / "sources.json", json.dumps({n: good[n][1] for n in sorted(good)}).encode())
    atomic(final(name), text.encode(), overwrite=False)
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        v2.import_(argparse.Namespace(judge="judge_b", model=MODEL))
    print("imported:", log.getvalue().splitlines()[0].split(" ->")[0])

def status():
    man = manifest()
    metas = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(RUNS.glob("batch_*/attempt_*/meta.json"))]
    done = [n for n in man if final(n).exists()]
    print(f"{len(done)} of {len(man)} batches, {sum(len(man[n]['unit_ids']) for n in done)} of 1479 judgments")
    print("next:", next((n for n in man if n not in done), "none"), "| attempts:", len(metas), "| seconds:", round(sum(x["seconds"] for x in metas)),
          "| tokens:", {k: sum((x["tokens"] or {}).get(k, 0) for x in metas) for k in ("input_tokens", "output_tokens", "reasoning_output_tokens")})

def validate():
    bad = 0
    for n in (n for n in manifest() if final(n).exists()):
        ok, problems = valid_lines(n, final(n).read_text(encoding="utf-8"))
        bad += bool(problems)
        print(n, len(ok), "valid", problems or "")
    if bad:
        raise Stop(f"{bad} batches are not valid")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group(required=True)
    for f in ("preflight", "status", "resume", "validate"):
        g.add_argument("--" + f, action="store_true")
    g.add_argument("--batch", metavar="NNN")
    a = ap.parse_args()
    if a.status or a.validate:
        return status() if a.status else validate()
    if a.batch and f"batch_{a.batch}" not in manifest():
        raise Stop("unknown batch; use 001 to 047")
    WORK.mkdir(exist_ok=True)
    lock = WORK / "running.lock"
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
    except FileExistsError:
        raise Stop(f"another run is active; if not, delete {lock}")
    try:
        if a.preflight:
            preflight()
        for name in [f"batch_{a.batch}"] if a.batch else [n for n in manifest() if not final(n).exists()] if a.resume else []:
            run_batch(name)
    finally:
        lock.unlink()

if __name__ == "__main__":
    try:
        main()
    except (Stop, AssertionError) as e:
        sys.exit(f"STOPPED: {e}")
