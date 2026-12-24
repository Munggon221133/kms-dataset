"""Conflicting-value round (TEST) for the facts of ai_test_ext_v1: the rule of ai_conflict_v1, same code.

Prior labels are Judge A of ai_test_ext_v1 alone (Judge B had not run when this was frozen): every unit Judge A did
not call not_affected is judged again under the conflicting value, plus 15 controls it called not_affected.
Run from the kms-dataset root:
    extconflict.py build | check | import --judge judge_a --model claude-opus-5-6 | analyze | consensus | controls
Labels are provisional: never accuracy.
"""
import argparse, collections, sys

BASE = "kubernetes/eval/rq1_second_tier/"
OUT, EXT = BASE + "ai_test_ext_conflict_v1/", BASE + "ai_test_ext_v1/"
sys.dont_write_bytecode = True
sys.path[:0] = [BASE + "ai_conflict_v1/tools"]
import conflict  # noqa: E402
from conflict import main, rows, v2  # noqa: E402


def build(a):
    prior = collections.defaultdict(dict)
    for j in rows(EXT + "internal/judgments/judge_a.jsonl"):
        prior[j["fact_id"]][j["unit_id"]] = j["label"] != "not_affected"
    conflict.build_round(OUT, "ai_test_ext_conflict_v1", {f["fact_id"]: f for f in rows(EXT + "pool/facts.jsonl")},
                         rows(EXT + "internal/facts.jsonl"), prior,
                         [EXT + "internal/facts.jsonl", EXT + "internal/judgments/judge_a.jsonl"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("build", "check", "analyze", "consensus", "controls"):
        sub.add_parser(c)
    i = sub.add_parser("import")
    i.add_argument("--judge", required=True, choices=["judge_a", "judge_b"])
    i.add_argument("--model", required=True)
    args = ap.parse_args()
    if args.cmd != "build":
        conflict.use(OUT)
    {"build": build, "check": lambda a: conflict.check_round(OUT), "import": v2.import_, "analyze": v2.analyze,
     "consensus": main.consensus, "controls": lambda a: conflict.controls(OUT)}[args.cmd](args)
