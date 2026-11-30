"""Phase 7.2: confirm target facts.

For every 7.1 candidate, an LLM saw all sentences that mention it and said which ones state the same
changeable fact. Mentions it rejected are dropped; groups left with fewer than `min_docs_confirmed`
documents are dropped (plan 7.2 step 2). Output: data/interim/target_facts.jsonl.

The answers came from Claude Sonnet sub-agents in Claude Code (no API key; researcher's choice,
2026-11-30). Their inputs and answers are stored in data/llm_outputs/7.2_fact_confirm/ and
`import_agent_answers` rebuilds the target facts from them without any model call.
"""

from __future__ import annotations

import json
import random
from collections import Counter
from pathlib import Path

PROMPT_VERSION = "fact_confirm_v1"
PROMPT_PATH = Path(__file__).resolve().parents[2] / "prompts" / f"{PROMPT_VERSION}.md"
FACT_TYPES = ["default_value", "version", "limit_or_number", "name_or_identifier",
              "api_group_or_version", "behavior", "other"]
# Answer format the agents had to follow (checked by import_agent_answers)
SCHEMA = {
    "type": "object",
    "properties": {
        "is_changeable_fact": {"type": "boolean"},
        "same_fact_mention_ids": {"type": "array", "items": {"type": "string"}},
        "fact_statement": {"type": "string"},
        "current_value": {"type": "string"},
        "fact_type": {"type": "string", "enum": FACT_TYPES},
        "reason": {"type": "string"},
    },
    "required": ["is_changeable_fact", "same_fact_mention_ids", "fact_statement", "current_value",
                 "fact_type", "reason"],
    "additionalProperties": False,
}


def _read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def agent_dir(cfg) -> Path:
    return cfg.path("llm_outputs") / "7.2_fact_confirm"


def apply_results(cfg, candidates: list[dict], results_path: Path) -> dict:
    """Turn LLM answers into target facts; everything dropped is logged with a reason."""
    from .parse import write_jsonl

    by_id = {c["candidate_id"]: c for c in candidates}
    min_docs = cfg["facts"].get("min_docs_confirmed", cfg["facts"]["min_docs"])
    facts, dropped = [], []
    for r in _read(results_path):
        c = by_id.get(r["custom_id"])
        if c is None:
            continue
        if r["type"] != "succeeded" or r.get("stop_reason") not in ("end_turn", "stop_sequence"):
            dropped.append({"candidate_id": c["candidate_id"], "reason": f"llm_{r['type']}_{r.get('stop_reason')}"})
            continue
        try:
            a = json.loads(r["text"])
        except json.JSONDecodeError:
            dropped.append({"candidate_id": c["candidate_id"], "reason": "invalid_json"})
            continue
        if not a["is_changeable_fact"]:
            dropped.append({"candidate_id": c["candidate_id"], "reason": "not_changeable_fact", "llm_reason": a["reason"]})
            continue
        keep = {int(x[1:]) for x in a["same_fact_mention_ids"] if x.startswith("m") and x[1:].isdigit()}
        mentions = [m for i, m in enumerate(c["mentions"], 1) if i in keep]
        docs = sorted({m["doc_id"] for m in mentions})
        if len(docs) < min_docs:
            dropped.append({"candidate_id": c["candidate_id"], "reason": f"fewer_than_{min_docs}_docs_after_filter",
                            "n_docs": len(docs)})
            continue
        facts.append({
            "fact_id": f"fact-{c['candidate_id']}",
            "candidate_id": c["candidate_id"],
            "surface": c["value"],
            "kind": c["kind"],
            "fact_type": a["fact_type"],
            "fact_statement": a["fact_statement"],
            "current_value": a["current_value"],
            "doc_ids": docs,
            "n_docs": len(docs),
            "mentions": mentions,
            "n_mentions_dropped": len(c["mentions"]) - len(mentions),
            "generator": {"model": r.get("model"), "prompt_version": PROMPT_VERSION, "seed": cfg.seed},
        })
    facts, merged = dedupe_facts(facts, cfg["facts"].get("merge_jaccard", 0.5))
    root = cfg["explore"]["docs_root"]
    for f in facts:
        f["contributor_process"] = all(d[len(root):].startswith("contribute/") for d in f["doc_ids"])
    target = cfg["facts"]["target_facts"]
    selected = facts
    if len(facts) > target:
        rng = random.Random(cfg.seed)
        selected = sorted(rng.sample(sorted(facts, key=lambda f: f["fact_id"]), target), key=lambda f: f["fact_id"])
    write_jsonl(cfg.path("interim") / "target_facts.jsonl", selected)
    write_jsonl(cfg.path("interim") / "target_facts_dropped.jsonl", dropped + merged)
    return {"candidates_answered": len(facts) + len(dropped) + len(merged), "confirmed": len(facts),
            "merged_duplicates": len(merged), "selected": len(selected),
            "contributor_process": sum(f["contributor_process"] for f in selected),
            "n_docs": dict(sorted(Counter(min(f["n_docs"], 5) for f in selected).items())),
            "dropped": dict(Counter(d["reason"] for d in dropped)),
            "fact_types": dict(Counter(f["fact_type"] for f in selected))}


def export_agent_chunks(cfg, chunk_size: int, force: bool = False) -> list[str]:
    """Write the agents' input files (one-off; the stored inputs were made with chunk_size=40).
    Refuses to overwrite stored inputs unless force=True."""
    d = agent_dir(cfg)
    if any(d.glob("chunk_*.md")) and not force:
        raise FileExistsError(f"{d} already holds the stored 7.2 inputs; pass force=True to regenerate them")
    cands = _read(cfg.path("interim") / "fact_candidates.jsonl")
    template = PROMPT_PATH.read_text(encoding="utf-8")
    instructions = template.split("Term: {value}")[0].rstrip()
    root = cfg["explore"]["docs_root"]
    (d / "out").mkdir(parents=True, exist_ok=True)
    names = []
    for k in range(0, len(cands), chunk_size):
        part = cands[k:k + chunk_size]
        name = f"chunk_{k // chunk_size + 1:02d}"
        L = [f"# 7.2 input {name} ({len(part)} candidates, prompt {PROMPT_VERSION})\n", "## Instructions\n",
             instructions, "",
             "## Answer format\n",
             "Write one JSON object per line (JSONL), one line per candidate, in this order, to the output file. "
             "Keys exactly: `candidate_id`, `is_changeable_fact` (bool), `same_fact_mention_ids` (list of ids like "
             "\"m3\"), `fact_statement`, `current_value`, `fact_type` (one of " + ", ".join(FACT_TYPES) + "), `reason`.\n",
             "## Candidates\n"]
        for c in part:
            L.append(f"### candidate_id: {c['candidate_id']}\n")
            L.append(f"Term: `{c['value']}`  \nKind: {c['kind']}/{c['subtype']}\n\nSentences:\n")
            L += [f"[m{i}] ({m['doc_id'][len(root):]}) {m['sentence']}" for i, m in enumerate(c["mentions"], 1)]
            L.append("")
        (d / f"{name}.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
        names.append(name)
    (d / "candidate_ids.json").write_text(json.dumps([c["candidate_id"] for c in cands]), encoding="utf-8", newline="\n")
    return names


def import_agent_answers(cfg) -> dict:
    """Validate the stored agent answers, convert them to results format, then apply_results()."""
    d = agent_dir(cfg)
    expected = json.loads((d / "candidate_ids.json").read_text(encoding="utf-8"))
    cands = {c["candidate_id"]: c for c in _read(cfg.path("interim") / "fact_candidates.jsonl")}
    rows, problems = {}, []
    for p in sorted((d / "out").glob("*.jsonl")):
        for i, line in enumerate(p.open(encoding="utf-8"), 1):
            if not line.strip():
                continue
            try:
                a = json.loads(line)
            except json.JSONDecodeError:
                problems.append(f"{p.name}:{i}: invalid JSON")
                continue
            cid = a.pop("candidate_id", None)
            ok = (cid in cands and set(a) == set(SCHEMA["properties"]) and isinstance(a["is_changeable_fact"], bool)
                  and isinstance(a["same_fact_mention_ids"], list) and a["fact_type"] in FACT_TYPES)
            if not ok:
                problems.append(f"{p.name}:{i}: schema mismatch for {cid}")
                continue
            if cid in rows:
                problems.append(f"{p.name}:{i}: duplicate {cid}")
            rows[cid] = a
    missing = [c for c in expected if c not in rows]
    res = cfg.path("interim") / "llm" / "7.2_confirm_agent_full.results.jsonl"
    res.parent.mkdir(parents=True, exist_ok=True)
    label = cfg["llm"]["generator_label"]
    with res.open("w", encoding="utf-8", newline="\n") as f:
        for cid in expected:
            if cid in rows:
                f.write(json.dumps({"custom_id": cid, "type": "succeeded", "stop_reason": "end_turn",
                                    "model": label, "text": json.dumps(rows[cid], ensure_ascii=False)},
                                   ensure_ascii=False) + "\n")
    out = {"answered": len(rows), "expected": len(expected), "missing": missing[:20], "n_missing": len(missing),
           "problems": problems[:20], "n_problems": len(problems)}
    out.update(apply_results(cfg, [cands[c] for c in expected], res))
    return out


def dedupe_facts(facts: list[dict], jaccard: float) -> tuple[list[dict], list[dict]]:
    """Merge facts whose mention sentences overlap (Jaccard >= threshold over (unit, sentence) pairs):
    different surface strings for one claim, e.g. `--system-reserved` and `--kube-reserved` in the same
    sentences. Sentence level, not unit level: one paragraph can state several different facts.
    The fact with more documents (then more mentions, then smaller id) absorbs the other."""
    order = sorted(facts, key=lambda f: (-f["n_docs"], -len(f["mentions"]), f["fact_id"]))
    kept: list[dict] = []
    merged: list[dict] = []
    for f in order:
        units = {(m["unit_id"], m["sentence"]) for m in f["mentions"]}
        host = None
        for k in kept:
            ku = {(m["unit_id"], m["sentence"]) for m in k["mentions"]}
            if len(units & ku) / max(1, len(units | ku)) >= jaccard:
                host = k
                break
        if host is None:
            kept.append({**f, "merged_from": []})
            continue
        seen = {(m["unit_id"], m["sentence"]) for m in host["mentions"]}
        host["mentions"] += [m for m in f["mentions"] if (m["unit_id"], m["sentence"]) not in seen]
        host["doc_ids"] = sorted({m["doc_id"] for m in host["mentions"]})
        host["n_docs"] = len(host["doc_ids"])
        host["merged_from"].append(f["fact_id"])
        merged.append({"candidate_id": f["candidate_id"], "reason": "merged_duplicate", "into": host["fact_id"]})
    return sorted(kept, key=lambda f: f["fact_id"]), merged
