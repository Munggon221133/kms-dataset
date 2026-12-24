"""Judge B for ai_conflict_v1, ai_test_ext_v1 and ai_test_ext_conflict_v1: the pilot's Codex runner
(ai_pilot_v2/tools/run_codex_judge_b.py), same model, effort, instruction and isolation, pointed at one round's folder.
Run from the kms-dataset root; the round's folder name comes first, then the runner's flags:
    judge_b.py ai_test_ext_v1 --preflight | --batch 001 | --resume | --status | --validate
Set CODEX_EXE to the codex binary when it is not at the runner's default path."""
import json, os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import conflict  # noqa: E402

ROUNDS = ("ai_conflict_v1", "ai_test_ext_v1", "ai_test_ext_conflict_v1")
if len(sys.argv) < 2 or sys.argv[1] not in ROUNDS:
    sys.exit("usage: judge_b.py <" + " | ".join(ROUNDS) + "> <runner flags>")
OUT = conflict.BASE + sys.argv.pop(1) + "/"
conflict.use(OUT)  # before the runner is imported: it builds its paths from v2 at import time
import run_codex_judge_b as r  # noqa: E402


def preflight():
    """The pilot's preflight without its pilot-only counts (47 batches, 1,479 units)."""
    conflict.check_round(OUT)
    if not r.CATALOG.exists():
        r.make_catalog()
    if "Logged in using ChatGPT" not in r.ask("login", "status"):
        raise r.Stop("Codex is not logged in with ChatGPT")
    u = r.check_usage()
    iso = r.isolation_test((r.BATCHES / "batch_001.md").read_bytes())
    if not r.FROZEN.exists():
        r.atomic(r.FROZEN, json.dumps({**r.configuration(), "frozen_at": r.now()}, indent=1).encode(), overwrite=False)
    cfg = r.check_frozen()
    print(json.dumps({"codex": cfg["codex_version"], "model": r.MODEL, "effort": r.EFFORT, "usage": u, "isolation": iso,
                      "instruction_sha256": cfg["instruction_sha256"]}, indent=1))
    print("preflight passed")


r.preflight = preflight
if __name__ == "__main__":
    try:
        r.main()
    except (r.Stop, AssertionError) as e:
        sys.exit(f"STOPPED: {e}")
