"""Judge B for the same-page round: the pilot's Codex runner (ai_pilot_v2/tools/run_codex_judge_b.py), same effort,
instruction and isolation but model gpt-6-luna, pointed at this folder. Run from the kms-dataset root, same flags:
    --preflight   --batch 001   --resume   --status   --validate
Set CODEX_EXE to the codex binary when it is not at the runner's default path."""
import json, os, sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import samepage  # noqa: E402

samepage.use()  # before the runner is imported: it builds its paths from v2 at import time
import run_codex_judge_b as r  # noqa: E402

r.MODEL = "gpt-6-luna"  # this round only; the pilot and ai_main_v1 used the runner's gpt-6.3-astra


def preflight():
    """The pilot's preflight without its pilot-only counts (47 batches, 1,479 units)."""
    samepage.check()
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
