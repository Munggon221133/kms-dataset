"""Offline test of run_codex_judge_b.py with made-up replies in a temporary folder. Run from the kms-dataset root. Codex is never started."""
import json, os, subprocess, sys, tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_codex_judge_b as r  # noqa: E402

N = "batch_001"
total = len(r.manifest()[N]["unit_ids"])
line = lambda n, **k: json.dumps({"batch": N, "n": n, "label": "not_affected", "tier": None, "dependency_kind": None, "mixed_roles": False, "evidence_span": "", "rationale": "made up", "confidence": 3, **k})
full = [line(n) for n in range(1, total + 1)]
check = lambda ls: r.valid_lines(N, "\n".join(ls))
assert len(check(["```json"] + full + ["```"])[0]) == total and check(full)[1] == []
for bad in (line(3, tier="T1"), line(3, batch="batch_002"), line(3, label="must_update", tier="T2"), line(3, label="must_update", tier="T1", evidence_span="not in the unit"), "{broken", line(3, extra=1)):
    ok, problems = check(full[:2] + [bad] + full[3:])
    assert 3 not in ok and len(ok) == total - 1 and problems, bad
assert check(full + [line(3)])[1] and check(full[::-1])[1] and check([line(99)] + full)[1]

with tempfile.TemporaryDirectory() as d:
    r.RUNS, r.ANSWERS, r.BACKOFF, r.v2.import_real = Path(d, "runs"), Path(d, "answers"), (0, 0), r.v2.import_
    r.check_frozen = lambda: {"codex_version": "x", "auth": "x", "instruction_sha256": "x"}
    r.check_usage = lambda: {"plan": "x"}
    replies, imports = [], []
    def fake(extra, stdin, timeout=0):
        code, ls, extra_events = replies.pop(0)
        ev = extra_events + [{"type": "item.completed", "item": {"type": "agent_message", "text": "\n".join(ls)}}] + ([{"type": "turn.completed", "usage": {}}] if code == 0 else [])
        return subprocess.CompletedProcess([], code, "\n".join(map(json.dumps, ev)).encode(), b"")
    r.codex = fake
    def imp(a):  # validation uses the real importer in staging; only the final import is counted, not done
        if r.v2.INT.startswith("kubernetes"):
            imports.append(a.model)
            print("fake import")
        else:
            r.v2.import_real(a)
    r.v2.import_ = imp
    replies[:] = [(1, [], []), (0, full[:10] + full[11:], []), (0, [line(n, rationale="second") for n in range(1, total + 1)], [])]
    r.run_batch(N)
    got = [json.loads(l) for l in r.final(N).read_text(encoding="utf-8").splitlines()]
    assert [g["n"] for g in got] == list(range(1, total + 1)) and [g["n"] for g in got if g["rationale"] == "second"] == [11] and imports == [r.MODEL]
    r.run_batch(N)  # finished: skipped, no further call
    r.final(N).unlink()
    r.shutil.rmtree(r.RUNS)
    for reply, want in ((0, full, [{"type": "item.completed", "item": {"type": "command_execution"}}]), "event types"), ((1, [], [{"type": "turn.failed", "error": {"message": "You've hit your usage limit"}}]), "usage limit"):
        replies[:] = [reply]
        try:
            r.run_batch(N)
        except r.Stop as e:
            assert want in str(e)
        else:
            raise AssertionError(want)
        assert not r.final(N).exists()
print("ok: validation, merge of missing units only, skip, tool-use stop, usage-limit stop")
