"""Build the single-file annotation tool (HTML) for one phase.

Run from the kms-dataset root:
    python kubernetes/eval/rq1_second_tier/tools/build_annotation_tool.py --phase pilot
Writes kubernetes/eval/rq1_second_tier/annotation/annotate_<phase>.html
The page needs no server and no network. Answers are kept in the browser (localStorage)
and exported as judgments_<phase>_<annotator>.jsonl.
"""
import argparse, json, difflib, collections, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import LEAF, ROOT  # noqa: E402

def trigger_diff(index, f):
    for eid in f["event_ids"]:
        ev = index[eid]
        if ev["upload_as"] != "existing_knowledge_update":
            continue
        x = json.load(open("kubernetes/eval/" + ev["folder"] + "/expected.json", encoding="utf-8"))
        try:
            new = open("kubernetes/eval/" + ev["folder"] + "/document.md", encoding="utf-8").read().splitlines()
            old = open(x["document_path_in_kb"], encoding="utf-8").read().splitlines()
        except FileNotFoundError:
            return "", ""
        lines = [l[:2] + l[2:] for l in difflib.unified_diff(old, new, lineterm="", n=1)][2:]
        return x["document_path_in_kb"], "\n".join(lines)
    return "", ""

def load_phase(phase):
    """Facts of one phase with their candidates in display order, as shown to annotators."""
    a = argparse.Namespace(phase=phase)
    units = [json.loads(l) for l in open("data/processed/k8s/units.jsonl", encoding="utf-8")]
    byid = {u["unit_id"]: u for u in units}
    kids = collections.defaultdict(list)
    for u in units:
        if u.get("parent_id"):
            kids[u["parent_id"]].append(u)
    for v in kids.values():
        v.sort(key=lambda u: u["order"])
    index = {e["event_id"]: e for e in map(json.loads, open("kubernetes/eval/incoming_documents/index.jsonl", encoding="utf-8"))}
    prefix = "practice_" if a.phase == "practice" else ""
    facts = [f for f in map(json.loads, open(ROOT + prefix + "facts.jsonl", encoding="utf-8")) if f["phase"] == a.phase]
    cands = collections.defaultdict(list)
    pool_version = None
    for c in map(json.loads, open(ROOT + prefix + "candidates.jsonl", encoding="utf-8")):
        cands[c["fact_id"]].append(c)
        pool_version = c["pool_version"]
    def ctx(uid):
        u = byid[uid]
        sib = [s for s in kids.get(u.get("parent_id"), []) if s["unit_type"] in LEAF]
        i = next((k for k, s in enumerate(sib) if s["unit_id"] == uid), None)
        prev = sib[i - 1]["text"] if i not in (None, 0) else ""
        nxt = sib[i + 1]["text"] if i is not None and i + 1 < len(sib) else ""
        return prev[-600:], nxt[:600]
    data_facts = []
    for f in facts:
        trig, diff = trigger_diff(index, f)
        items = []
        for c in sorted(cands[f["fact_id"]], key=lambda c: c["display_order"]):
            u = byid[c["unit_id"]]
            p, n = ctx(c["unit_id"])
            items.append({"unit_id": c["unit_id"], "doc": u["doc_id"].replace("content/en/docs/", ""),
                          "path": " > ".join(u.get("heading_path") or []), "type": u["unit_type"],
                          "text": u["text"], "prev": p, "next": n})
        types = sorted({index[e]["expected_classification"] + ("" if index[e]["variant"] == "standard" else " (" + index[e]["variant"] + ")")
                        for e in f["event_ids"]})
        data_facts.append({"fact_id": f["fact_id"], "statement": f["statement"], "old_value": f["old_value"],
                           "new_value": f["new_value"], "event_types": types,
                           "trigger_doc": trig.replace("kubernetes/docs/", ""), "diff": diff, "items": items})
    return data_facts, units, pool_version

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", choices=["practice", "pilot", "main"], required=True)
    ap.add_argument("--json", action="store_true",
                    help="also write annotation/<phase>_set.json: the same facts and units, without the search index")
    a = ap.parse_args()
    data_facts, units, pool_version = load_phase(a.phase)
    if a.json:
        js = {"phase": a.phase, "pool_version": pool_version, "guideline_version": "0.1",
              "labels": ["must_update", "should_review", "not_affected", "cannot_judge"],
              "tiers": ["T1", "T2"],
              "dependency_kinds": ["derived_claim", "example_instance", "procedure_step", "precondition",
                                   "quantitative", "alias_reference"],
              "facts": [dict(f, items=[dict(n=i + 1, **it) for i, it in enumerate(f["items"])]) for f in data_facts]}
        os.makedirs(ROOT + "annotation", exist_ok=True)
        jout = ROOT + f"annotation/{a.phase}_set.json"
        with open(jout, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(js, fh, ensure_ascii=False, indent=1)
        print(jout, round(os.path.getsize(jout) / 1e6, 1), "MB")
    search = [[u["unit_id"], u["doc_id"].replace("content/en/docs/", ""), " > ".join(u.get("heading_path") or []),
               u["unit_type"], u["text"]] for u in units if u["unit_type"] in LEAF]
    payload = {"phase": a.phase, "pool_version": pool_version, "guideline_version": "0.1",
               "facts": data_facts, "search": search}
    blob = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = open(os.path.join(os.path.dirname(__file__), "annotation_template.html"), encoding="utf-8").read()
    os.makedirs(ROOT + "annotation", exist_ok=True)
    out = ROOT + f"annotation/annotate_{a.phase}.html"
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html.replace("/*__DATA__*/null", blob))
    print(out, len(data_facts), "facts", sum(len(f["items"]) for f in data_facts), "candidates",
          round(os.path.getsize(out) / 1e6, 1), "MB")

if __name__ == "__main__":
    main()
