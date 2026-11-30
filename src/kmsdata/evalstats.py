"""RQ2 scoring helpers: expected impact per Git event, per-event metrics, and bootstrap confidence intervals.

The dataset card asks for main RQ2 results on *reviewed* events only, with a 95% bootstrap CI, and for
unreviewed "silver" events to be reported separately as a noisy upper bound. `score_rq2` does exactly that
for a file of system predictions:

    {"event_id": "k8s-...", "flagged_documents": ["content/en/docs/...md", ...]}   one line per event

Documents may also be given as `existing_knowledge_base/...` paths (as in experiment_set). Deterministic.
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from statistics import fmean

SUBSETS = ("reviewed", "human", "llm_only", "silver")


def _read(p: Path) -> list[dict]:
    return [json.loads(line) for line in Path(p).open(encoding="utf-8") if line.strip()]


def bootstrap_ci(values: list[float], n_boot: int = 10000, alpha: float = 0.05, seed: int | str = 13) -> dict:
    """Mean and percentile bootstrap interval of the mean (resampling items with replacement)."""
    n = len(values)
    if n == 0:
        return {"n": 0, "mean": None, "lo": None, "hi": None}
    rng = random.Random(seed)
    means = sorted(fmean(rng.choices(values, k=n)) for _ in range(n_boot))
    lo = means[int((alpha / 2) * n_boot)]
    hi = means[min(n_boot - 1, int((1 - alpha / 2) * n_boot) - 1)]
    return {"n": n, "mean": fmean(values), "lo": lo, "hi": hi}


def expected_impact(e: dict) -> dict:
    """must / must_not / uncertain documents and where the labels come from (same rules as experiment_set).

    Human labels win over LLM labels; with neither, every co-edited document counts as must (silver)."""
    g = e["gold_impact"]
    if g.get("human_labels"):
        labels, source = g["human_labels"], "human"
    elif g.get("llm_labels"):
        labels, source = g["llm_labels"], "llm_only"
    else:
        labels, source = {}, "silver"
    must, must_not, unsure = set(), set(), set()
    for d in g["doc_ids"]:
        lab = labels.get(d, "silver")
        (must if lab in ("yes", "silver") else must_not if lab == "no" else unsure).add(d)
    return {"must": must, "must_not": must_not, "uncertain": unsure, "source": source}


def event_metrics(pred: set[str], exp: dict) -> dict:
    """Per-event recall, precision and F1, each None when undefined.

    recall    = flagged must / all must                      (undefined when nothing must change)
    f1        = harmonic mean; 0 when something must change and nothing judged was flagged
    precision = flagged must / flagged judged documents      (judged = must + must_not; documents outside
                                                              the reviewed set have no label and are ignored)
    false_alarm = flagged must_not / all must_not            (undefined when no document was judged 'no')
    """
    must, must_not = exp["must"], exp["must_not"]
    tp = len(pred & must)
    judged_pred = len(pred & (must | must_not))
    r = tp / len(must) if must else None
    p = tp / judged_pred if judged_pred else None
    if r is None:
        f = None
    elif p is None:  # something must change but nothing judged was flagged
        f = 0.0
    else:
        f = 2 * p * r / (p + r) if (p + r) else 0.0
    fa = len(pred & must_not) / len(must_not) if must_not else None
    return {"recall": r, "precision": p, "f1": f, "false_alarm": fa}


def _norm_doc(d: str, root: str) -> str:
    marker = "existing_knowledge_base/"
    return root + d.split(marker, 1)[1] if marker in d else d


def score_rq2(cfg, pred_path: Path, split: str = "test", n_boot: int = 10000) -> dict:
    """Score predictions on Git events of one split, by label source, with bootstrap CIs.

    "reviewed" = human or LLM labels (the main result); "silver" = unreviewed (noisy upper bound).
    Events with no prediction line count as flagging nothing."""
    root = cfg["explore"]["docs_root"]
    k8s = cfg.path("processed") / "k8s"
    lists = json.loads((k8s / "splits.json").read_text(encoding="utf-8"))
    ids = set(lists["k8s_events"][split])
    events = [e for e in _read(k8s / "events.jsonl") if e["event_id"] in ids]
    preds = {}
    for r in _read(pred_path):
        preds[r["event_id"]] = {_norm_doc(d, root) for d in r.get("flagged_documents", [])}
    unknown = sorted(set(preds) - {e["event_id"] for e in _read(k8s / "events.jsonl")})

    per_event = []
    for e in sorted(events, key=lambda e: e["event_id"]):
        exp = expected_impact(e)
        m = event_metrics(preds.get(e["event_id"], set()), exp)
        per_event.append({"event_id": e["event_id"], "source": exp["source"],
                          "predicted": e["event_id"] in preds, **m})

    out = {"split": split, "events": len(per_event), "with_prediction": sum(r["predicted"] for r in per_event),
           "unknown_event_ids": unknown[:10], "n_unknown_event_ids": len(unknown), "subsets": {}}
    member = {"reviewed": ("human", "llm_only"), "human": ("human",), "llm_only": ("llm_only",),
              "silver": ("silver",)}
    for name in SUBSETS:
        rows = [r for r in per_event if r["source"] in member[name]]
        out["subsets"][name] = {"events": len(rows)} | {
            metric: bootstrap_ci([r[metric] for r in rows if r[metric] is not None], n_boot,
                                 seed=f"{cfg.seed}:{name}:{metric}")
            for metric in ("recall", "precision", "f1", "false_alarm")}
    out["per_event"] = per_event
    return out


def format_rq2(res: dict) -> str:
    """Markdown table of score_rq2 output (mean [95% CI], n)."""
    def cell(c):
        return "n/a" if c["mean"] is None else f"{c['mean']:.3f} [{c['lo']:.3f}, {c['hi']:.3f}] (n={c['n']})"

    lines = [f"RQ2 on `{res['split']}`: {res['events']} events, {res['with_prediction']} with a prediction.", "",
             "| subset | events | recall | precision | F1 | false alarm |", "| --- | --- | --- | --- | --- | --- |"]
    for name, s in res["subsets"].items():
        lines.append(f"| {name} | {s['events']} | {cell(s['recall'])} | {cell(s['precision'])} | {cell(s['f1'])} | "
                     f"{cell(s['false_alarm'])} |")
    lines += ["", "Main result: `reviewed`. `silver` is unreviewed, a noisy upper bound. Precision counts only "
              "documents with a label (co-edited in the commit); the CI is a percentile bootstrap over events."]
    return "\n".join(lines) + "\n"
