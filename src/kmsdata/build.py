"""Phase 11: `kmsdata build-all` and the processed-data manifest.

Runs every phase that needs neither a person nor an LLM, from data/raw/. Steps that originally needed
an LLM or a reviewer (7.2–7.5, Phase 6 labels) are rebuilt from the answers stored in the repository,
with no new calls. Never re-run here, because they would overwrite stored work:
`acquire` (network), `annotate-build` / `export_check` (regenerate review folders and keys).
"""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path


def _step(log: list, name: str, fn):
    t = time.time()
    res = fn()
    log.append({"step": name, "seconds": round(time.time() - t, 1)})
    print(f"[build-all] {name}: done in {log[-1]['seconds']}s", flush=True)
    return res


def rebuild_synthetic(cfg) -> dict:
    """7.3 events from the stored agent folders, then the stored 7.4 blind check and 7.5 human check."""
    from . import synth

    all_path = cfg.path("interim") / "synthetic_events_all.jsonl"
    if all_path.exists():
        all_path.unlink()  # import_check prefers this file; start from the agent outputs instead
    synth.write_synthetic_events(cfg)
    r = synth.import_check(cfg, cfg["llm"]["checker_label"])
    reviewers = {}
    for batch in synth.HUMAN_CHECK_BATCH.values():  # batch_02 (standard), batch_04 (cross-type, v0.2)
        answers = sorted(p for p in (cfg.path("annotation") / batch).glob("answers_*.csv")
                         if p.name != "answers_template.csv")
        reviewers[batch] = synth.import_batch02(cfg, answers, batch)["reviewers"] if answers else 0
    return {"kept": r["kept"], "human_reviewers": reviewers}


def build_all(cfg) -> dict:
    from . import events, explore, external, facts, fact_confirm, graph_run, mislabel, parse, splits

    log: list = []
    _step(log, "explore (Phase 2 report)", lambda: explore.run(cfg))
    _step(log, "parse (Phase 3)", lambda: parse.run(cfg))
    _step(log, "graph (Phase 4)", lambda: graph_run.run(cfg))
    _step(log, "events (Phase 5, re-applies stored Phase 6 labels)", lambda: events.run(cfg))
    _step(log, "fact candidates (7.1)", lambda: facts.run(cfg))
    _step(log, "target facts from stored 7.2 answers", lambda: fact_confirm.import_agent_answers(cfg))
    _step(log, "synthetic events from stored 7.3/7.4/7.5 outputs", lambda: rebuild_synthetic(cfg))
    _step(log, "mislabel variants (Phase 8)", lambda: mislabel.run(cfg))
    _step(log, "external datasets (Phase 9)", lambda: external.run(cfg))
    _step(log, "splits and replay (Phase 10)", lambda: splits.run(cfg))
    manifest = write_manifest(cfg)
    _step(log, "final_stats report", lambda: final_stats(cfg))
    from . import experiment_set
    _step(log, "experiment_set/ folders", lambda: experiment_set.export(cfg))
    return {"steps": log, "files": len(manifest["files"]), "manifest_sha256": manifest["sha256_of_manifest"]}


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_manifest(cfg) -> dict:
    """sha256 of every processed file except the local-only CLARK data."""
    root = cfg.path("processed")
    files = {}
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file() and not rel.startswith("clark/") and p.name != "MANIFEST.json":
            files[rel] = {"bytes": p.stat().st_size, "sha256": sha256_file(p)}
    body = json.dumps(files, sort_keys=True)
    manifest = {"files": files, "sha256_of_manifest": hashlib.sha256(body.encode()).hexdigest()}
    (root / "MANIFEST.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n",
                                        encoding="utf-8", newline="\n")
    return manifest


def type_only_baseline(events: list[dict]) -> dict:
    """Predict each synthetic event's label from its declared_type alone (majority label per type).

    High scores mean the label can be read off the document type without reading the content."""
    from collections import Counter

    by_type: dict[str, Counter] = {}
    for e in events:
        by_type.setdefault(e["declared_type"], Counter())[e["change_label"]] += 1
    guess = {t: max(sorted(c), key=lambda lab: c[lab]) for t, c in by_type.items()}
    pairs = [(e["change_label"], guess[e["declared_type"]]) for e in events]
    labs = sorted({t for t, _ in pairs} | {p for _, p in pairs})
    recall = {lab: (sum(t == p == lab for t, p in pairs) / max(1, sum(t == lab for t, _ in pairs))) for lab in labs}
    precision = {lab: (sum(t == p == lab for t, p in pairs) / max(1, sum(p == lab for _, p in pairs))) for lab in labs}
    for lab in ("additive", "superseding", "conflicting"):
        recall.setdefault(lab, 0.0)
        precision.setdefault(lab, 0.0)
    return {"guess": guess, "accuracy": sum(t == p for t, p in pairs) / max(1, len(pairs)),
            "recall": recall, "precision": precision}


def final_stats(cfg) -> Path:
    """reports/final_stats.md: record counts of every output file, by split where one applies."""
    import platform
    from importlib import metadata

    from .reporting import table

    root = cfg.path("processed")
    lists = json.loads((root / "k8s" / "splits.json").read_text(encoding="utf-8"))
    split_of: dict[str, dict[str, str]] = {}
    for name, d in lists.items():
        if name != "meta":
            split_of[name] = {i: "dev" for i in d["dev"]} | {i: "test" for i in d["test"]}
    key_field = {
        "k8s/events.jsonl": ("k8s_events", "event_id"), "k8s/events_single.jsonl": ("k8s_events_single", "event_id"),
        "k8s/events_rotated.jsonl": ("k8s_events_rotated", "event_id"),
        "k8s/synthetic_events.jsonl": ("k8s_synthetic_events", "event_id"),
        "k8s/link_masks.jsonl": ("k8s_link_masks", "mask_id"), "k8s/link_masks_no_anchor.jsonl": ("k8s_link_masks", "mask_id"),
        "wikicontradict/pairs.jsonl": ("wikicontradict", "pair_id"), "text2kgbench/sample.jsonl": ("text2kgbench", "sentence_id"),
        "clark/questions.jsonl": ("clark_questions", "question_id"),
    }
    rows = []
    for p in sorted(root.rglob("*.jsonl")):
        rel = p.relative_to(root).as_posix()
        recs = [json.loads(l) for l in p.open(encoding="utf-8")]
        dev = test = ""
        if rel in key_field:
            name, f = key_field[rel]
            s = split_of.get(name, {})
            dev = sum(1 for r in recs if s.get(r[f]) == "dev")
            test = sum(1 for r in recs if s.get(r[f]) == "test")
        note = "local only, not committed" if rel.startswith("clark/") else (
            "rebuilt by `kmsdata parse/graph/events`, not committed" if rel in
            ("k8s/units.jsonl", "k8s/edges.jsonl", "k8s/events_single.jsonl", "k8s/events_rotated.jsonl") else "")
        rows.append([f"`{rel}`", len(recs), dev, test, note])
    from collections import Counter
    syn_all = [json.loads(l) for l in (root / "k8s" / "synthetic_events.jsonl").open(encoding="utf-8")]
    syn = [e for e in syn_all if not e.get("contested")]  # main set; contested events are reported apart
    contested = Counter((e["change_label"], e["declared_type"]) for e in syn_all if e.get("contested"))
    ev = [json.loads(l) for l in (root / "k8s" / "events.jsonl").open(encoding="utf-8")]
    pk = ["pydantic", "pyyaml", "typer", "markdown-it-py", "tiktoken", "huggingface-hub", "requests", "matplotlib"]
    vers = {p: metadata.version(p) for p in pk}
    labs = ("additive", "superseding", "conflicting")
    types = ("new_knowledge", "existing_knowledge_update")
    cross = Counter((e["change_label"], e["declared_type"]) for e in syn)
    base = type_only_baseline(syn)
    L = ["# Final statistics (v0.2)\n",
         f"T0 `{cfg['sources']['k8s']['t0_sha']}` ({cfg['sources']['k8s']['t0_date']}), end "
         f"`{cfg['sources']['k8s']['end_sha']}`, seed {cfg.seed}, split time cut {lists['meta']['time_cut']}.\n",
         "## Records per file and split\n",
         table(["file", "records", "dev", "test", "note"], rows) + "\n",
         "## Labels\n",
         table(["git event quality", "events"], sorted(Counter(e["gold_impact"]["quality"] for e in ev).items())) + "\n",
         table(["git event llm_quality", "events"], sorted(Counter(e["gold_impact"].get("llm_quality", "not reviewed") for e in ev).items())) + "\n",
         "Main set (contested events excluded):\n",
         table(["synthetic label", "events", "human_verified"],
                [[lab, sum(e["change_label"] == lab for e in syn), sum(e["change_label"] == lab and e["human_verified"] for e in syn)]
                 for lab in labs]) + "\n",
         "### Synthetic label × declared document type\n",
         "If a label sits in only one column, the document type alone gives it away (review finding, v0.2).\n",
         table(["label"] + list(types), [[lab] + [cross[(lab, t)] for t in types] for lab in labs]) + "\n",
         f"Type-only baseline (predict the majority label for each declared type, read no content): accuracy "
         f"{base['accuracy']:.3f}; superseding recall {base['recall']['superseding']:.3f}, precision "
         f"{base['precision']['superseding']:.3f}.\n",
         "Contested (kept in `synthetic_events.jsonl` with `contested: true`, left out of the main set and "
         "`experiment_set/`): " + (", ".join(f"{lab} × {t}: {n}" for (lab, t), n in sorted(contested.items()))
                                    or "none") + ". Two human reviewers read most cross-type conflicting edits as "
         "the page owner's update; both accepted the label for 3 of 16 (batch_04, "
         "`reports/synthetic_human_check_batch_04.json`).\n",
         "## Software\n",
         f"Python {platform.python_version()}; " + ", ".join(f"{k} {v}" for k, v in vers.items())
         + ". Exact pins are in `uv.lock`. Tokenizer for token counts: tiktoken `" + cfg["tokenizer"]["encoding"] + "`.\n"]
    out = cfg.path("reports") / "final_stats.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    return out
