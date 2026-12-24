"""All TEST labels in the form second_tier_gold.py reads (a folder with facts.jsonl and
private_agreement/provisional_consensus.jsonl), and the count of events with a T2 section on the page of a T1 section.

    gold.py merge --out <private folder> [--judges both|a]    both: only units the two judges agree on, where Judge B ran
    gold.py count --gold <folder with gold_t1.jsonl and gold_t1_t2.jsonl>

Rounds: ai_main_v1 (two judges), ai_samepage_v1, ai_conflict_v1, ai_test_ext_v1, ai_test_ext_conflict_v1. A round whose
consensus file exists is read from it; otherwise, with --judges a, from Judge A alone (rows marked judge_a_only).
With --judges both a round without consensus is left out. The conflicting events that give the judged value join
their fact's events (internal/reuse_events.jsonl of a conflicting round). Run from the kms-dataset root.
"""
import argparse, collections, json, os

BASE = "kubernetes/eval/rq1_second_tier/"
ROUNDS = ["ai_main_v1", "ai_samepage_v1", "ai_conflict_v1", "ai_test_ext_v1", "ai_test_ext_conflict_v1"]
T = {"T1": "agreed_must_update_T1", "T2": "agreed_must_update_T2"}
LABEL = {"not_affected": "agreed_not_affected", "should_review": "agreed_should_review", "cannot_judge": "agreed_cannot_judge"}


def rows(p):
    with open(p, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


def status(j):
    """A single judge's answer in the vocabulary of the consensus file."""
    return "mixed_role_requires_adjudication" if j.get("mixed_roles") else T.get(j["tier"]) or LABEL[j["label"]]


def merge(a):
    facts, out, used = {}, [], {}
    for r in ROUNDS:
        internal = BASE + r + "/internal/"
        if not os.path.exists(internal + "facts.jsonl"):
            continue
        cons, single = internal + "private_agreement/provisional_consensus.jsonl", internal + "judgments/judge_a.jsonl"
        if os.path.exists(cons):
            got, used[r] = [dict(x, population="primary") for x in rows(cons)], "consensus"
        elif a.judges == "a" and os.path.exists(single):
            got = [{"fact_id": j["fact_id"], "population": "primary", "unit_id": j["unit_id"], "status": status(j), "judge_a_only": True}
                   for j in rows(single)]
            used[r] = "judge_a"
        else:
            continue
        for f in rows(internal + "facts.jsonl"):
            if f["split"] == "test":  # ai_samepage_v1 also holds DEV facts
                facts.setdefault(f["fact_id"], f)
        out += [x for x in got if x["fact_id"] in facts]
    for r in ROUNDS if "ai_test_ext_v1" in used else ["ai_conflict_v1"]:
        p = BASE + r + "/internal/reuse_events.jsonl"
        for x in rows(p) if os.path.exists(p) else []:  # these labels were judged in the fact's own round
            f = facts[x["fact_id"]]
            f["value_event_ids"] = sorted({*f["value_event_ids"], x["event_id"]})
    os.makedirs(a.out + "/private_agreement", exist_ok=True)
    for path, items in ((a.out + "/facts.jsonl", facts.values()), (a.out + "/private_agreement/provisional_consensus.jsonl", out)):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.writelines(json.dumps(i, ensure_ascii=False) + "\n" for i in items)
    print(json.dumps({"rounds": used, "scenarios": len(facts), "events": sum(len(f["value_event_ids"]) for f in facts.values()), "units": len(out)}))


def same_page_t2(gold, t1, replaced):
    """T2 sections on a page that holds a T1 section, without the page the event replaces (it is not ranked)."""
    pages = {s.split("#")[0] for s in t1} - {replaced}
    return [s for s in gold if s not in t1 and s.split("#")[0] in pages]


def count(a):
    index = {e["event_id"]: e for e in rows("kubernetes/eval/incoming_documents/index.jsonl")}
    t1 = {r["event_id"]: set(r["gold"]) for r in rows(a.gold + "/gold_t1.jsonl")}
    events = sections = 0
    facts, kinds, distinct = set(), collections.Counter(), set()
    for r in rows(a.gold + "/gold_t1_t2.jsonl"):
        e, replaced = index[r["event_id"]], None
        if e["upload_as"] == "existing_knowledge_update":
            with open("kubernetes/eval/" + e["folder"] + "/expected.json", encoding="utf-8") as fh:
                replaced = json.load(fh)["document_path_in_kb"].replace("kubernetes/docs/", "content/en/docs/")
        got = same_page_t2(r["gold"], t1[r["event_id"]], replaced)
        if got:
            events, sections = events + 1, sections + len(got)
            facts.add(r["fact_id"].rsplit("-", 1)[0])
            kinds[e["expected_classification"] + " / " + e["upload_as"]] += 1
            distinct |= {(r["fact_id"].rsplit("-", 1)[0], s) for s in got}
    print(json.dumps({"events": events, "sections_summed_over_events": sections, "distinct_sections": len(distinct),
                      "base_facts": len(facts), "events_by_kind": dict(kinds)}, indent=1))


def _selftest():
    assert status({"label": "must_update", "tier": "T2"}) == "agreed_must_update_T2"
    assert status({"label": "must_update", "tier": "T1", "mixed_roles": True}) == "mixed_role_requires_adjudication"
    assert status({"label": "should_review", "tier": None}) == "agreed_should_review"
    gold, t1 = ["a.md#t1", "a.md#dep", "b.md#far", "c.md#t1", "c.md#dep"], {"a.md#t1", "c.md#t1"}
    assert same_page_t2(gold, t1, None) == ["a.md#dep", "c.md#dep"]
    assert same_page_t2(gold, t1, "c.md") == ["a.md#dep"]  # the replaced page does not count
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("merge")
    m.add_argument("--out", required=True)
    m.add_argument("--judges", choices=["both", "a"], default="both")
    sub.add_parser("count").add_argument("--gold", required=True)
    sub.add_parser("selftest")
    args = ap.parse_args()
    {"merge": merge, "count": count, "selftest": lambda a: _selftest()}[args.cmd](args)
