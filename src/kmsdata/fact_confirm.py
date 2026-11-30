"""Phase 7.2: confirm target facts with the generator LLM.

For every 7.1 candidate, the LLM sees all sentences that mention it and says which ones state the
same changeable fact. Mentions it rejects are dropped; groups left with fewer than `min_docs`
documents are dropped (plan 7.2 step 2). Output: data/interim/target_facts.jsonl.
"""

from __future__ import annotations

import json
import random
from collections import Counter
from pathlib import Path

from . import llm

PROMPT_VERSION = "fact_confirm_v1"
PROMPT_PATH = Path(__file__).resolve().parents[2] / "prompts" / f"{PROMPT_VERSION}.md"
FACT_TYPES = ["default_value", "version", "limit_or_number", "name_or_identifier",
              "api_group_or_version", "behavior", "other"]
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


def build_requests(cfg, candidates: list[dict]) -> list[dict]:
    template = PROMPT_PATH.read_text(encoding="utf-8")
    root = cfg["explore"]["docs_root"]
    reqs = []
    for c in candidates:
        lines = [f"[m{i}] ({m['doc_id'][len(root):]}) {m['sentence']}" for i, m in enumerate(c["mentions"], 1)]
        prompt = (template.replace("{value}", c["value"]).replace("{kind}", f"{c['kind']}/{c['subtype']}")
                  .replace("{mentions}", "\n".join(lines)))
        reqs.append({"custom_id": c["candidate_id"], "params": {
            "model": cfg["llm"]["generator_model"],
            "max_tokens": cfg["llm"]["max_tokens"]["confirm"],
            "output_config": {"effort": cfg["llm"]["effort"], "format": {"type": "json_schema", "schema": SCHEMA}},
            "messages": [{"role": "user", "content": prompt}],
        }})
    return reqs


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


def run(cfg, mode: str, limit: int | None = None) -> dict:
    """mode: dry-run | pilot (sync, first `limit` candidates) | submit (batch) | status | collect."""
    cands = _read(cfg.path("interim") / "fact_candidates.jsonl")
    if limit:
        cands = random.Random(cfg.seed).sample(cands, min(limit, len(cands)))
    reqs = build_requests(cfg, cands)
    step = "7.2_confirm" + ("_pilot" if mode == "pilot" else "")
    if mode == "dry-run":
        led = llm.Ledger(cfg)
        (led.dir / f"{step}.requests.dryrun.jsonl").write_text(
            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in reqs), encoding="utf-8")
        return llm.estimate(cfg, reqs, expected_output=700)
    if mode == "pilot":
        out = llm.run_sync(cfg, step, reqs, expected_output=700)
        return apply_results_preview(cfg, cands, out)
    if mode == "submit":
        return llm.submit_batch(cfg, step, reqs, expected_output=700)
    led = llm.Ledger(cfg)
    sub = [r for r in led.rows() if r.get("kind") == "submitted" and r["step"] == step]
    if not sub:
        raise RuntimeError(f"no submitted batch for {step}")
    bid = sub[-1]["batch_id"]
    if mode == "status":
        return llm.batch_status(bid)
    if mode == "collect":
        out = llm.collect_batch(cfg, step, bid)
        return apply_results(cfg, cands, out)
    raise ValueError(mode)


def apply_results_preview(cfg, cands, out: Path) -> dict:
    """Pilot: show answers without writing target_facts.jsonl."""
    by_id = {c["candidate_id"]: c for c in cands}
    rows = []
    for r in _read(out):
        a = json.loads(r["text"]) if r["text"] else {}
        c = by_id[r["custom_id"]]
        rows.append({"value": c["value"], "n_mentions": len(c["mentions"]), "stop": r["stop_reason"],
                     "fact": a.get("is_changeable_fact"), "kept": len(a.get("same_fact_mention_ids", [])),
                     "statement": a.get("fact_statement", "")[:160], "type": a.get("fact_type"),
                     "cost_usd": round(r["cost_usd"], 4)})
    return {"pilot": rows, "total_cost_usd": round(sum(x["cost_usd"] for x in rows), 4)}


# ------------------------------------------------------------------ Claude Code sub-agent route
# No API key is available (researcher's choice, 2026-11-30): the same prompt is answered by
# Claude Sonnet sub-agents in Claude Code. Inputs are written as files; agents write JSONL answers;
# answers are converted to the same results format and go through the same apply_results().

AGENT_DIR = "llm_agent/7.2"
AGENT_MODEL_LABEL = "claude-sonnet (Claude Code subagent)"


def export_agent_chunks(cfg, chunk_size: int, limit: int | None = None, tag: str = "full") -> list[str]:
    cands = _read(cfg.path("interim") / "fact_candidates.jsonl")
    if limit:
        cands = random.Random(cfg.seed).sample(cands, min(limit, len(cands)))
    template = PROMPT_PATH.read_text(encoding="utf-8")
    instructions = template.split("Term: {value}")[0].rstrip()
    root = cfg["explore"]["docs_root"]
    d = cfg.path("interim") / AGENT_DIR / tag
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
        (d / f"{name}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
        names.append(name)
    (d / "candidate_ids.json").write_text(json.dumps([c["candidate_id"] for c in cands]), encoding="utf-8")
    return names


def import_agent_answers(cfg, tag: str = "full") -> dict:
    """Validate agent JSONL answers, convert to results format, then apply_results()."""
    d = cfg.path("interim") / AGENT_DIR / tag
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
    res = cfg.path("interim") / "llm" / f"7.2_confirm_agent_{tag}.results.jsonl"
    res.parent.mkdir(parents=True, exist_ok=True)
    with res.open("w", encoding="utf-8", newline="\n") as f:
        for cid in expected:
            if cid in rows:
                f.write(json.dumps({"custom_id": cid, "type": "succeeded", "stop_reason": "end_turn",
                                    "model": AGENT_MODEL_LABEL, "text": json.dumps(rows[cid], ensure_ascii=False)},
                                   ensure_ascii=False) + "\n")
    out = {"answered": len(rows), "expected": len(expected), "missing": missing[:20], "n_missing": len(missing),
           "problems": problems[:20], "n_problems": len(problems)}
    if tag == "full":
        out.update(apply_results(cfg, [cands[c] for c in expected], res))
    else:  # pilot: summary only, does not write target_facts.jsonl
        ans = [json.loads(l)["text"] for l in res.open(encoding="utf-8")]
        ans = [json.loads(a) for a in ans]
        out["pilot_is_fact"] = sum(a["is_changeable_fact"] for a in ans)
        out["pilot_fact_types"] = dict(Counter(a["fact_type"] for a in ans if a["is_changeable_fact"]))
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
