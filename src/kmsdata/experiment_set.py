"""Export a plain-folder experiment set: the existing knowledge base as .md files, and every incoming
document in its own folder with README.md (expected result, for people) and expected.json (for code).

experiment_set/
  README.md
  existing_knowledge_base/<path under content/en/docs/>      419 pages at T0
  incoming_documents/
    new_knowledge/{synthetic,git}/<event_id>/                document.md, README.md, expected.json
    existing_knowledge_update/{synthetic,git}/<event_id>/

Deterministic; no LLM. Built from data/processed and data/raw (Git blobs at T0).
"""

from __future__ import annotations

import json
import shutil
from collections import Counter
from pathlib import Path

from .corpus import read_blobs

ROOT_NAME = "experiment_set"
MEANING = {
    "additive": "adds new information about something the knowledge base already covers, without changing "
                "or contradicting it",
    "superseding": "replaces a fact in the knowledge base with a new value and says clearly from when it applies",
    "conflicting": "states a fact differently from the knowledge base, with no sign of which version is newer "
                   "or correct",
}


def _read(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.open(encoding="utf-8")]


def _write(p: Path, text: str) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


class Paths:
    def __init__(self, root: str, kb_docs: set[str]):
        self.root, self.kb = root, kb_docs

    def kb_path(self, doc_id: str) -> str:
        return "existing_knowledge_base/" + doc_id[len(self.root):]

    def show_doc(self, doc_id: str) -> str:
        p = f"`{self.kb_path(doc_id)}`"
        return p if doc_id in self.kb else p + " (not in the T0 knowledge base; exists at this event's base commit)"

    @staticmethod
    def show_unit(unit_id: str) -> str:
        parts = unit_id.split("#")
        section = parts[1] if len(parts) > 1 else ""
        block = parts[2] if len(parts) > 2 else ""
        where = "intro" if section == "_intro" else section.replace("/", " > ").replace("-", " ")
        return f"section \"{where}\"" + (f", block {block}" if block else "") + f"  (`{unit_id}`)"


def _units_by_doc(unit_ids: list[str]) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for u in unit_ids:
        out.setdefault(u.split("#", 1)[0], []).append(u)
    return out


# ------------------------------------------------------------------ synthetic

def synthetic_item(e: dict, paths: Paths, split: str) -> tuple[str, dict]:
    tf, lab = e["target_fact"], e["change_label"]
    trig = e["trigger"]["doc_id"]
    is_update = lab == "superseding"
    exp = {
        "event_id": e["event_id"], "source": "synthetic", "split": split,
        "upload_as": e["declared_type"], "base_knowledge_base": "T0 (existing_knowledge_base/ as provided)",
        "document_path_in_kb": paths.kb_path(trig),
        "expected_classification": lab,
        "fact": {"statement": tf["description"], "old_value": tf["old_value"], "new_value": tf["new_value"]},
        "must_flag_documents": [paths.kb_path(d) for d in e["gold_impact"]["doc_ids"]],
        "must_flag_units": e["gold_impact"]["unit_ids"],
        "related_units_not_to_change": e.get("related_units", []),
        "label_quality": "human-verified" if e.get("human_verified") else "LLM-generated, checked by an independent model",
    }
    L = [f"# Incoming document `{e['event_id']}`\n",
         f"**Upload as:** `{e['declared_type']}`  ",
         f"**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  ",
         f"**Split:** {split}  ",
         f"**Label quality:** {exp['label_quality']}\n",
         "## What this document is\n",
         f"`document.md` is a synthetic page that **{MEANING[lab]}**.\n",
         f"- Fact it is about: {tf['description']}",
         f"- Value in the knowledge base: `{tf['old_value']}`"]
    if lab != "additive":
        L.append(f"- Value in this document: `{tf['new_value']}`")
        if lab == "superseding" and tf.get("effective"):
            L.append(f"- Takes effect: {tf['effective']}")
    if lab == "additive" and tf.get("new_information"):
        L.append(f"- New information it adds: {tf['new_information']}")
    if is_update:
        L.append(f"- It is a new version of the existing page {paths.show_doc(trig)}: it replaces that page.")
    else:
        L.append(f"- It is a new page. Suggested location: `{paths.kb_path(trig)}`")
    L += ["", "## Expected result after upload\n", f"1. **Classification: `{lab}`.**"]
    if lab == "additive":
        L += ["2. **Affected documents: none.** No existing document needs to change.",
              "3. The new page should be **linked as related** to these existing passages, which talk about the same "
              "thing, but they must **not** be marked for update:"]
        L += [f"   - {paths.show_unit(u)} in {paths.show_doc(u.split('#', 1)[0])}" for u in e.get("related_units", [])]
        L.append("4. The page is added to the knowledge base as new knowledge.")
    else:
        verb = ("must be **updated** to the new value" if lab == "superseding"
                else "must be **flagged as conflicting** with the new page (not overwritten; a person decides)")
        by_doc = _units_by_doc(e["gold_impact"]["unit_ids"])
        L.append(f"2. **Affected documents ({len(by_doc)})** — these passages state the old value and {verb}:")
        for d in sorted(by_doc):
            L.append(f"   - {paths.show_doc(d)}")
            L += [f"     - {paths.show_unit(u)}" for u in by_doc[d]]
        if lab == "superseding":
            L.append(f"3. `{paths.kb_path(trig)}` itself is replaced by `document.md`.")
            L.append("4. Any other passage in the knowledge base that states the old value is a miss if not found.")
        else:
            L.append("3. Nothing in the knowledge base is overwritten; the conflict is reported for review.")
    L += ["", "Machine-readable version: `expected.json`.\n"]
    return "\n".join(L) + "\n", exp


# ------------------------------------------------------------------ git

def git_item(e: dict, paths: Paths, split: str) -> tuple[str, dict]:
    g = e["gold_impact"]
    labels, source = {}, "silver (co-edited in the same commit; not reviewed)"
    if g.get("human_labels"):
        labels, source = g["human_labels"], "human review"
    elif g.get("llm_labels"):
        labels, source = g["llm_labels"], "two LLM reviewers (agreement required)"
    must, must_not, unsure = [], [], []
    for d in g["doc_ids"]:
        lab = labels.get(d, "silver")
        (must if lab in ("yes", "silver") else must_not if lab == "no" else unsure).append(d)
    on_t0 = bool(e.get("unchanged_since_t0"))
    trig = e["trigger"]["doc_id"]
    exp = {
        "event_id": e["event_id"], "source": "git", "split": split, "upload_as": e["declared_type"],
        "base_knowledge_base": "T0" if on_t0 else f"commit {e['parent_sha']} (run `kmsdata materialize --sha {e['parent_sha']}`)",
        "base_commit": e["parent_sha"], "document_path_in_kb": paths.kb_path(trig),
        "expected_classification": None,
        "must_flag_documents": [paths.kb_path(d) for d in must],
        "must_not_flag_documents": [paths.kb_path(d) for d in must_not],
        "uncertain_documents": [paths.kb_path(d) for d in unsure],
        "must_flag_units": [u for d in must for u in (g["per_doc"].get(d, {}).get("modified", [])
                                                     + g["per_doc"].get(d, {}).get("deleted", [])
                                                     + g["per_doc"].get(d, {}).get("insert_points", []))],
        "label_source": source, "label_quality": g["quality"] if g["quality"] != "silver" else g.get("llm_quality", "silver"),
        "change_title": e["commit_meta"].get("message", ""),
    }
    L = [f"# Incoming document `{e['event_id']}`\n",
         f"**Upload as:** `{e['declared_type']}`  ",
         ("**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0); none of the involved "
          "pages changed between T0 and this event.  " if on_t0 else
          f"**Upload onto:** the knowledge base **as of commit `{e['parent_sha'][:12]}`**, not the T0 folder. Build it with "
          f"`uv run kmsdata materialize --sha {e['parent_sha']}`.  "),
         f"**Split:** {split}  ",
         f"**Expected-result source:** {source}\n",
         "## What this document is\n",
         f"`document.md` is the real Kubernetes page {paths.show_doc(trig)} after a documentation change "
         f"made on {e['timestamp'][:10]} (\"{exp['change_title']}\").",
         ("It is a **new page**." if e["declared_type"] == "new_knowledge" else "It is a **new version of an existing page** "
          "and replaces it."),
         "", "## Expected result after upload\n",
         "1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only "
         "for synthetic documents)."]
    if must:
        L.append(f"2. **Must be flagged as needing a change ({len(must)}):**")
        for d in must:
            L.append(f"   - {paths.show_doc(d)}")
            pd = g["per_doc"].get(d, {})
            L += [f"     - {paths.show_unit(u)}" for u in pd.get("modified", []) + pd.get("deleted", []) + pd.get("insert_points", [])]
    else:
        L.append("2. **No existing document needs a change** according to review.")
    if must_not:
        L.append(f"3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) ({len(must_not)}):")
        L += [f"   - {paths.show_doc(d)}" for d in must_not]
    if unsure:
        L.append(f"4. **Uncertain** — reviewers disagreed; do not count either way ({len(unsure)}):")
        L += [f"   - {paths.show_doc(d)}" for d in unsure]
    if g.get("new_doc_ids"):
        L.append("5. Pages that were created in the same commit (not in the knowledge base yet): " +
                 ", ".join(f"`{paths.kb_path(d)}`" for d in g["new_doc_ids"]))
    if source.startswith("silver"):
        L += ["", "> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited "
              "pages really needed the change, so treat these as a noisy upper bound."]
    L += ["", "Machine-readable version: `expected.json`.\n"]
    return "\n".join(L) + "\n", exp


# ------------------------------------------------------------------ driver

REPLAY_NAME = "experiment_set_replay"


def generator_family(e: dict) -> str | None:
    """Model family that wrote a synthetic document, so results can be reported per family (circularity)."""
    model = ((e.get("generator") or {}).get("model") or "").lower()
    if not model:
        return None
    if "claude" in model:
        return "claude"
    if any(k in model for k in ("codex", "gpt", "openai")):
        return "openai"
    return "other"


def t0_problems(e: dict, kb_ids: set[str]) -> list[str]:
    """Why an event cannot be tested on the T0 knowledge base (empty list = it can).

    A new version of a page needs that page in the base, and every document in the expected impact must be in it.
    """
    trig = e["trigger"]
    out = []
    if e["declared_type"] == "existing_knowledge_update":
        old = trig.get("old_doc_id") or trig["doc_id"]
        if old not in kb_ids:
            out.append(f"trigger page not in T0: {old}")
    out += [f"impact document not in T0: {d}" for d in e["gold_impact"]["doc_ids"] if d not in kb_ids]
    return out


def runs_on_t0(e: dict, kb_ids: set[str]) -> bool:
    """Synthetic events are written against T0; Git events only if nothing involved changed since T0."""
    return e["source"] == "synthetic" or (bool(e.get("unchanged_since_t0")) and not t0_problems(e, kb_ids))


def export(cfg) -> dict:
    proj = cfg.path("processed").parents[1]
    out, replay = proj / ROOT_NAME, proj / REPLAY_NAME
    for d in (out, replay):
        if d.exists():
            shutil.rmtree(d)
    k8s = cfg.path("processed") / "k8s"
    root = cfg["explore"]["docs_root"]
    t0 = cfg["sources"]["k8s"]["t0_sha"]
    docs = _read(k8s / "documents.jsonl")
    kb_ids = sorted(d["doc_id"] for d in docs)
    kb_set = set(kb_ids)
    texts = read_blobs(cfg.raw_dir("k8s"), t0, kb_ids)
    for d in kb_ids:
        _write(out / "existing_knowledge_base" / d[len(root):], texts[d])
    paths = Paths(root, kb_set)
    lists = json.loads((k8s / "splits.json").read_text(encoding="utf-8"))
    split = {}
    for name in ("k8s_events", "k8s_synthetic_events"):
        split.update({i: "dev" for i in lists[name]["dev"]} | {i: "test" for i in lists[name]["test"]})

    counts: Counter = Counter()
    replay_counts: Counter = Counter()
    index, replay_index, left_out, contested = [], [], [], []
    for kind, rows, fn in (("synthetic", _read(k8s / "synthetic_events.jsonl"), synthetic_item),
                           ("git", _read(k8s / "events.jsonl"), git_item)):
        for e in sorted(rows, key=lambda e: e["event_id"]):
            if any(f.startswith("oversized_trigger") for f in e.get("auto_check_flags", [])):
                left_out.append(e["event_id"])
                continue
            if e.get("contested"):
                contested.append(e["event_id"])
                continue
            on_t0 = runs_on_t0(e, kb_set)
            if on_t0 and t0_problems(e, kb_set):
                raise ValueError(f"{e['event_id']} would go in {ROOT_NAME}/ but cannot run on T0: "
                                 f"{t0_problems(e, kb_set)}")
            readme, exp = fn(e, paths, split[e["event_id"]])
            exp["base_kb"] = "T0" if on_t0 else e["parent_sha"]
            if kind == "synthetic":
                exp["generator_family"] = generator_family(e)
                exp["variant"] = e.get("variant", "standard")
            if on_t0:
                d, idx, cnt, rel = out / "incoming_documents" / e["declared_type"] / kind / e["event_id"], index, counts, out
            else:
                d, idx, cnt, rel = replay / e["declared_type"] / e["event_id"], replay_index, replay_counts, replay
            _write(d / "document.md", e["trigger"]["new_content"])
            _write(d / "README.md", readme)
            _write(d / "expected.json", json.dumps(exp, indent=1, ensure_ascii=False) + "\n")
            cnt[(e["declared_type"], kind, exp.get("expected_classification") or "-", exp["split"])] += 1
            idx.append({k: exp.get(k) for k in ("event_id", "source", "upload_as", "expected_classification",
                                                "split", "base_kb", "label_quality", "generator_family", "variant")}
                       | {"folder": d.relative_to(rel).as_posix()})
    _write(out / "incoming_documents" / "index.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in index))
    _write(out / "README.md", top_readme(cfg, len(kb_ids), counts))
    _write(replay / "index.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in replay_index))
    _write(replay / "README.md", replay_readme(replay_counts))

    def by_folder(c: Counter) -> dict:
        return {f"{a}/{b}": sum(v for (x, y, _, _), v in c.items() if (x, y) == (a, b))
                for a, b in sorted({(k[0], k[1]) for k in c})}

    return {"knowledge_base_files": len(kb_ids), "incoming_on_t0": len(index), "replay": len(replay_index),
            "left_out_oversized": left_out, "left_out_contested": len(contested),
            "by_folder": by_folder(counts), "replay_by_folder": by_folder(replay_counts)}


def replay_readme(counts: Counter) -> str:
    def c(dt: str, sp: str | None = None) -> int:
        return sum(v for (d, _, _, s), v in counts.items() if d == dt and (sp is None or s == sp))

    rows = "\n".join(f"| `{dt}/` | {c(dt)} | {c(dt, 'dev')} / {c(dt, 'test')} |"
                     for dt in ("new_knowledge", "existing_knowledge_update"))
    return f"""# Replay events: run each on the knowledge base at its own base commit

Real Kubernetes documentation changes made after T0. **Do not run them on
`../{ROOT_NAME}/existing_knowledge_base/`.** The pages they replace or affect were added, renamed or edited
between T0 and the change, so a system tested on T0 would be scored on pages it could not see.
Generated by `uv run kmsdata export-experiment` (deterministic, no LLM).

| Folder | Documents | dev / test |
| --- | --- | --- |
{rows}

## How to run one test

1. Read `base_kb` in the event's `expected.json` (a commit SHA).
2. Build that knowledge base with `uv run kmsdata materialize --sha <base_kb>` (needs `data/raw/`, see the main
   README), then build the knowledge graph from it.
3. Upload `document.md` with the document type of its top folder.
4. Compare with `README.md` / `expected.json`. Score `must_flag_documents` and `must_not_flag_documents`;
   ignore `uncertain_documents`.

## Which expectations to trust

`label_source` in `expected.json` says where the expected impact comes from: human review, two LLM
reviewers, or unreviewed "silver" (pages co-edited in the same commit). In reviewed samples only about
30–50% of co-edited pages really needed the change. Report main RQ2 results on reviewed events only, with a
bootstrap confidence interval, and report the silver set separately as a noisy upper bound.
"""


def top_readme(cfg, n_kb: int, counts: Counter) -> str:
    def c(**kw):
        return sum(v for (dt, kind, lab, sp), v in counts.items()
                   if all({"dt": dt, "kind": kind, "lab": lab, "sp": sp}[k] == w for k, w in kw.items()))

    rows = []
    for dt in ("new_knowledge", "existing_knowledge_update"):
        for kind in ("synthetic", "git"):
            labs = sorted({lab for (d, k, lab, _) in counts if d == dt and k == kind})
            rows.append(f"| `incoming_documents/{dt}/{kind}/` | {c(dt=dt, kind=kind)} | "
                        f"{', '.join(f'{lab} {c(dt=dt, kind=kind, lab=lab)}' for lab in labs if lab != '-') or '—'} | "
                        f"{c(dt=dt, kind=kind, sp='dev')} / {c(dt=dt, kind=kind, sp='test')} |")
    return f"""# Experiment set — Agentic KMS

ชุดทดลองแบบโฟลเดอร์ไฟล์ markdown: คลังความรู้เดิมขององค์กร + เอกสารที่จะ upload เข้าคลัง
แต่ละเอกสารมี `README.md` บอกผลลัพธ์ที่ระบบต้องได้หลัง upload และ `expected.json` สำหรับโค้ดประเมินผล

A folder version of the dataset: the existing knowledge base, and every incoming document with the result
the system is expected to produce. Generated by `uv run kmsdata export-experiment` (deterministic, no LLM).

## Layout

```
experiment_set/
├── existing_knowledge_base/        {n_kb} markdown pages: Kubernetes docs at T0 ({cfg['sources']['k8s']['t0_date'][:10]})
└── incoming_documents/
    ├── index.jsonl                 one line per incoming document
    ├── new_knowledge/              upload with document type = new_knowledge
    │   ├── synthetic/<event_id>/   document.md · README.md · expected.json
    │   └── git/<event_id>/
    └── existing_knowledge_update/  upload with document type = existing_knowledge_update
        ├── synthetic/<event_id>/
        └── git/<event_id>/
```

**Every document in this folder runs on the T0 knowledge base exactly as provided.** Git events that need a
later state of the docs are in `../{REPLAY_NAME}/` (see its README) and must not be run here.

| Folder | Documents | Expected classification | dev / test |
| --- | --- | --- | --- |
{chr(10).join(rows)}

## How to run one test

1. Build the knowledge graph from `existing_knowledge_base/` (paths mirror `content/en/docs/`, so internal links
   like `/docs/concepts/...` resolve to `existing_knowledge_base/concepts/...`).
2. Upload `document.md` with the document type of its top folder (`new_knowledge` or `existing_knowledge_update`).
3. Compare what the system reports with the folder's `README.md` / `expected.json`:
   - **classification**: `additive`, `superseding` or `conflicting` (synthetic documents only);
   - **affected documents and passages**: what must be flagged, what must not be flagged.
4. Reset the knowledge base to T0 before the next document. Every test in this folder starts from the same base.

## Two kinds of incoming documents

- **synthetic** — written for this dataset around one fact of the knowledge base, against the T0 knowledge
  base. Labels were checked by an independent model; a sample also by a person.
- **git** — only those real changes to the Kubernetes docs after T0 whose replaced page and expected impact all
  exist unchanged at T0. The other Git events are in `../{REPLAY_NAME}/` and need
  `uv run kmsdata materialize --sha <commit>`. Expected impact comes from human review, two LLM reviewers,
  or is unreviewed "silver", as each README states.

## Notes

- Use the `dev` split to tune prompts and thresholds and report results on `test`.
- Synthetic documents longer than {cfg['synthetic']['max_trigger_tokens']:,} tokens are left out (two superseding
  edits of release-notes pages); they stay in `data/processed/k8s/synthetic_events.jsonl` with the flag
  `oversized_trigger`.
- Cross-type `conflicting` documents (an edited existing page with a different value and no version) are left
  out: two human reviewers read most of them as an update by the page owner, not a contradiction (batch_04).
  They stay in `data/processed/k8s/synthetic_events.jsonl` with `contested: true` for separate analysis.
- Most synthetic documents and LLM labels were written by Claude models. Test the system with models from at
  least two families and report them separately. `generator_family` in `index.jsonl` gives the family that
  wrote each synthetic document.
- RQ2: report main results on reviewed events only (human or LLM-reviewed) with a bootstrap confidence
  interval; report unreviewed "silver" events separately.
- To test robustness to a wrong document type (RQ6), upload with the type from
  `data/processed/k8s/mislabel_variants/rate_*.jsonl` instead of the folder's type; the expected result stays the same.
- Licences: Kubernetes documentation © The Kubernetes Authors, CC BY 4.0. Synthetic documents are derived from it
  and contain fictional changes. See `../DATA_LICENSES.md` and `../DATASET_CARD.md`.
"""
