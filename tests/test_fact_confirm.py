import json

import pytest

from kmsdata import llm
from kmsdata.config import load_config
from kmsdata.fact_confirm import apply_results, build_requests


def _cand(cid, n_docs):
    return {"candidate_id": cid, "kind": "inline_code", "subtype": "flag", "value": "--x",
            "mentions": [{"unit_id": f"content/en/docs/d{i}.md#s#p1", "doc_id": f"content/en/docs/d{i}.md",
                          "sentence": f"s{i}"} for i in range(n_docs)]}


def _ans(fact=True, ids=("m1", "m2", "m3")):
    return json.dumps({"is_changeable_fact": fact, "same_fact_mention_ids": list(ids), "fact_statement": "X defaults to 1.",
                       "current_value": "1", "fact_type": "default_value", "reason": "r"})


@pytest.fixture
def cfg(tmp_path, monkeypatch):
    c = load_config()
    c2 = type(c)(json.loads(json.dumps(c)))
    c2["paths"] = {**c2["paths"], "interim": str(tmp_path / "interim")}
    monkeypatch.setattr(type(c2), "path", lambda self, k: tmp_path / k if k == "interim" else c.path(k))
    (tmp_path / "interim").mkdir()
    return c2


def test_requests_use_generator_model_and_schema(cfg):
    r = build_requests(cfg, [_cand("c1", 3)])[0]
    assert r["custom_id"] == "c1"
    assert r["params"]["model"] == cfg["llm"]["generator_model"]
    assert r["params"]["output_config"]["format"]["type"] == "json_schema"
    assert "[m1]" in r["params"]["messages"][0]["content"]


def test_apply_results_filters(cfg, tmp_path):
    cfg["facts"]["min_docs_confirmed"] = 3
    cands =[_cand("keep", 4), _cand("generic", 4), _cand("toofew", 4), _cand("cut", 4)]
    res = tmp_path / "r.jsonl"
    rows = [
        {"custom_id": "keep", "type": "succeeded", "stop_reason": "end_turn", "text": _ans(ids=("m1", "m2", "m4")), "model": "m"},
        {"custom_id": "generic", "type": "succeeded", "stop_reason": "end_turn", "text": _ans(fact=False), "model": "m"},
        {"custom_id": "toofew", "type": "succeeded", "stop_reason": "end_turn", "text": _ans(ids=("m1", "m2")), "model": "m"},
        {"custom_id": "cut", "type": "succeeded", "stop_reason": "max_tokens", "text": "{", "model": "m"},
    ]
    res.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    out = apply_results(cfg, cands, res)
    assert out["confirmed"] == 1
    assert out["dropped"] == {"not_changeable_fact": 1, "fewer_than_3_docs_after_filter": 1, "llm_succeeded_max_tokens": 1}
    facts = [json.loads(l) for l in (tmp_path / "interim" / "target_facts.jsonl").open(encoding="utf-8")]
    assert facts[0]["n_docs"] == 3 and facts[0]["n_mentions_dropped"] == 1


def test_budget_refuses_oversized_batch(cfg):
    cfg["llm"]["budget_usd"] = 0.01
    reqs = build_requests(cfg, [_cand(f"c{i}", 3) for i in range(5)])
    with pytest.raises(llm.BudgetExceeded):
        llm.submit_batch(cfg, "test", reqs, expected_output=700)


def test_dedupe_merges_overlapping_facts():
    from kmsdata.fact_confirm import dedupe_facts

    def f(fid, units):
        ms = [{"unit_id": u, "doc_id": u.split("#")[0], "sentence": "s"} for u in units]
        return {"fact_id": fid, "candidate_id": fid, "mentions": ms, "doc_ids": sorted({m["doc_id"] for m in ms}),
                "n_docs": len({m["doc_id"] for m in ms})}
    kept, merged = dedupe_facts([f("a", ["d1#p", "d2#p"]), f("b", ["d1#p", "d2#p", "d3#p"]), f("c", ["d9#p", "d8#p"])], 0.5)
    assert [k["fact_id"] for k in kept] == ["b", "c"]
    assert kept[0]["merged_from"] == ["a"] and merged[0]["into"] == "b"
