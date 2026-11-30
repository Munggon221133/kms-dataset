"""Phase 9: convert supporting datasets to one JSONL style. Source text is never altered;
original ids are always kept. Deterministic (sampling uses the global seed)."""

from __future__ import annotations

import csv
import hashlib
import json
import random
import zipfile
from collections import Counter
from pathlib import Path

from .reporting import quantiles, table
from .parse import write_jsonl


def _h(*parts: str) -> str:
    return hashlib.sha256("\x1f".join(parts).encode("utf-8")).hexdigest()[:16]


# ------------------------------------------------------------------ WikiContradict (MIT)

def wikicontradict(raw: Path) -> list[dict]:
    csv.field_size_limit(10 ** 8)
    path = raw / "wikicontradict" / "WikiContradict_dataset_v1_rag_qa.csv"
    out = []
    with path.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            out.append({
                "pair_id": f"wc-{int(r['question_ID']):04d}",
                "passage_a": r["context1"], "passage_b": r["context2"],
                "question": r["question"], "answer_a": r["answer1"], "answer_b": r["answer2"],
                "conflict_type": r["contradictType"],
                "original_id": r["question_ID"],
                "same_passage": r["samepassage"], "ref_answer": r["ref_answer"],
                "article_title": r["WikipediaArticleTitle"], "url": r["url"],
            })
    return sorted(out, key=lambda x: x["pair_id"])


# ------------------------------------------------------------------ CLARK-News (no license: not committed)

def clark(raw: Path) -> tuple[list[dict], list[dict]]:
    base = raw / "erase" / "CLARK_news" / "full"
    sources = json.loads((base / "external_sources.json").read_text(encoding="utf-8"))
    docs = []
    for url, by_ts in sources.items():
        for ts, rec in by_ts.items():
            docs.append({"doc_id": "clark-" + _h(url, ts), "timestamp": rec.get("source_timestamp") or ts,
                         "text": rec.get("source_text", ""), "url": url, "archive_url": rec.get("archive_url"),
                         "original_key": [url, ts]})
    qs = []
    with (base / "questions.csv").open(encoding="utf-8", newline="") as fh:
        for i, r in enumerate(csv.DictReader(fh)):
            qs.append({"question_id": f"clark-q{i:05d}", "question": r["Question"], "answer": r["Answer"],
                       "answer_choices": r["Answer choices"],
                       "answer_valid_from": r["Start timestamp"] or None, "answer_valid_to": r["End timestamp"] or None,
                       "known_from": r["Known start timestamp"] or None, "known_to": r["Known end timestamp"] or None,
                       "question_type": r["Question type"], "original_row": i})
    return sorted(docs, key=lambda d: d["doc_id"]), qs


# ------------------------------------------------------------------ Text2KGBench (CC BY / BY-SA, see DATA_LICENSES.md)

def text2kgbench(raw: Path, n: int, seed: int) -> tuple[list[dict], dict]:
    z = zipfile.ZipFile(raw / "text2kgbench" / "Text2KGBench.zip")
    by_ont: dict[str, list[dict]] = {}
    for name in sorted(z.namelist()):
        if "/ground_truth/" not in name or not name.endswith(".jsonl"):
            continue
        corpus = name.split("/")[1]
        ont = name.rsplit("/", 1)[1].removesuffix("_ground_truth.jsonl")
        subset = "unseen" if ont.endswith("_unseen") else "seen"
        ont = ont.removesuffix("_unseen")  # the _unseen files are a second test subset of the same ontology
        rows = by_ont.setdefault(f"{corpus}/{ont}", [])
        for line in z.read(name).decode("utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                rows.append({"sentence_id": r["id"], "sentence": r["sent"], "ontology_id": ont, "corpus": corpus,
                             "subset": subset, "gold_triples": r["triples"], "original_split": "test"})
    # equal allocation per ontology (largest remainder), capped by availability
    keys = sorted(by_ont)
    alloc = {k: 0 for k in keys}
    left = n
    while left > 0:
        open_keys = [k for k in keys if alloc[k] < len(by_ont[k])]
        if not open_keys:
            break
        share = max(1, left // len(open_keys))
        for k in open_keys:
            take = min(share, len(by_ont[k]) - alloc[k], left)
            alloc[k] += take
            left -= take
            if left == 0:
                break
    rng = random.Random(f"{seed}:text2kgbench")
    sample = []
    for k in keys:
        pool = sorted(by_ont[k], key=lambda r: r["sentence_id"])
        sample += rng.sample(pool, alloc[k])
    totals = {k: len(v) for k, v in by_ont.items()}
    return sorted(sample, key=lambda r: (r["corpus"], r["ontology_id"], r["sentence_id"])), totals


# ------------------------------------------------------------------ driver + report

def run(cfg) -> dict:
    raw = cfg.path("raw")
    out = cfg.path("processed")
    wc = wikicontradict(raw)
    write_jsonl(out / "wikicontradict" / "pairs.jsonl", wc)
    cd, cq = clark(raw)
    write_jsonl(out / "clark" / "documents.jsonl", cd)
    write_jsonl(out / "clark" / "questions.jsonl", cq)
    tk, totals = text2kgbench(raw, cfg["external"]["text2kgbench_sample"], cfg.seed)
    write_jsonl(out / "text2kgbench" / "sample.jsonl", tk)
    _report(cfg, wc, cd, cq, tk, totals)
    return {"wikicontradict_pairs": len(wc), "clark_documents": len(cd), "clark_questions": len(cq),
            "text2kgbench_sample": len(tk), "text2kgbench_total": sum(totals.values())}


def _report(cfg, wc, cd, cq, tk, totals):
    L = ["# Phase 9 external datasets\n", "Generated by `kmsdata external`. Source text is not altered; "
         "original ids are kept. Licences and what may be committed are in `DATA_LICENSES.md`.\n"]
    L += ["## WikiContradict → `data/processed/wikicontradict/pairs.jsonl`\n",
          f"{len(wc)} contradiction pairs (Wikipedia passages + question with two answers). No original split.\n",
          table(["conflict_type", "pairs"], Counter(x["conflict_type"] for x in wc).most_common()) + "\n",
          table(["same_passage", "pairs"], Counter(x["same_passage"] for x in wc).most_common()) + "\n"]
    L += ["## CLARK-News → `data/processed/clark/{documents,questions}.jsonl` (local only, not committed)\n",
          f"{len(cd)} dated news documents from {len({d['url'] for d in cd})} URLs; {len(cq)} questions whose answer "
          "is valid between `answer_valid_from` and `answer_valid_to`.\n",
          table(["metric", "n", "min", "p25", "median", "p75", "p95", "max", "mean"],
                 [["document characters"] + quantiles([len(d["text"]) for d in cd])]) + "\n",
          table(["question_type", "questions"], Counter(q["question_type"] for q in cq).most_common(12)) + "\n",
          "Document years: " + ", ".join(f"{y}: {c}" for y, c in sorted(Counter(d["timestamp"][:4] for d in cd).items())) + "\n",
          f"Open-ended answer windows: {sum(not q['answer_valid_from'] for q in cq)} questions have no start date, "
          f"{sum(not q['answer_valid_to'] for q in cq)} no end date, none lack both.\n",
          "Note: some source texts contain mis-decoded characters (e.g. `�`) in the original files; they are kept as is.\n"]
    L += ["## Text2KGBench → `data/processed/text2kgbench/sample.jsonl`\n",
          f"{len(tk)} sentences sampled from the {sum(totals.values())} test sentences with gold triples, spread "
          f"equally over {len(totals)} ontologies (seed {cfg.seed}). Wikidata-TekGen's `_unseen` test files are "
          "folded into their ontology and marked `subset: unseen` "
          f"({sum(1 for r in tk if r['subset'] == 'unseen')} sampled).\n",
          table(["corpus/ontology", "available", "sampled"],
                 [[k, v, sum(1 for r in tk if f"{r['corpus']}/{r['ontology_id']}" == k)] for k, v in sorted(totals.items())]) + "\n",
          table(["metric", "n", "min", "p25", "median", "p75", "p95", "max", "mean"],
                 [["gold triples per sentence"] + quantiles([len(r["gold_triples"]) for r in tk])]) + "\n"]
    (cfg.path("reports") / "external_stats.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
