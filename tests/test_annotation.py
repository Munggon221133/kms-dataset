import pytest

from kmsdata.annotation import (adjudicate, apply_adjudication, cohen_kappa, read_answers,
                                size_bucket, stratified_sample)


def test_cohen_kappa():
    assert cohen_kappa(["yes", "no", "yes", "no"], ["yes", "no", "yes", "no"]) == 1.0
    # textbook example: po = 0.7, pe = 0.5 -> 0.4
    a = ["yes"] * 25 + ["no"] * 25
    b = ["yes"] * 20 + ["no"] * 5 + ["yes"] * 10 + ["no"] * 15
    assert cohen_kappa(a, b) == pytest.approx(0.4, abs=1e-9)
    assert cohen_kappa([], []) is None


def test_adjudicate_and_apply():
    key = [{"item_id": "i1", "event_id": "e1", "doc_id": "a", "role": "impact"},
           {"item_id": "i2", "event_id": "e1", "doc_id": "b", "role": "impact"},
           {"item_id": "i3", "event_id": "e1", "doc_id": "c", "role": "decoy"},
           {"item_id": "i4", "event_id": "e2", "doc_id": "d", "role": "impact"}]
    A = {"i1": "yes", "i2": "yes", "i3": "no", "i4": "no"}
    B = {"i1": "yes", "i2": "unsure", "i3": "no", "i4": "no"}
    adj = {r["item_id"]: r["label"] for r in adjudicate(key, [A, B])}
    assert adj == {"i1": "yes", "i2": "disputed", "i3": "no", "i4": "no"}
    ev = [{"event_id": "e1", "gold_impact": {"quality": "silver"}},
          {"event_id": "e2", "gold_impact": {"quality": "silver"}},
          {"event_id": "e3", "gold_impact": {"quality": "silver"}}]
    out = apply_adjudication(ev, adjudicate(key, [A, B]))
    assert [e["gold_impact"]["quality"] for e in out] == ["silver", "rejected", "silver"]
    assert out[0]["gold_impact"]["human_labels"] == {"a": "yes", "b": "disputed"}
    assert "human_labels" not in out[2]["gold_impact"]
    assert ev[0]["gold_impact"] == {"quality": "silver"}  # input not mutated


def test_read_answers_rejects_bad_values(tmp_path):
    p = tmp_path / "a.csv"
    p.write_text("item_id,event_no,doc_id,answer,note\ni1,001,x.md,Yes,\ni2,001,y.md,,\n", encoding="utf-8")
    assert read_answers(p) == {"i1": "yes"}
    p.write_text("item_id,event_no,doc_id,answer,note\ni1,001,x.md,maybe,\n", encoding="utf-8")
    with pytest.raises(ValueError):
        read_answers(p)


def test_stratified_sample_size_and_coverage():
    root = "content/en/docs/"
    events = [{"event_id": f"e{i}", "timestamp": f"2022-01-{i % 28 + 1:02d}",
               "trigger": {"doc_id": root + ("concepts" if i % 3 else "tasks") + "/x.md"},
               "gold_impact": {"doc_ids": ["d"] * (1 + i % 6)}} for i in range(300)]
    s = stratified_sample(events, 50, 13, root)
    assert len(s) == 50 and len({e["event_id"] for e in s}) == 50
    keys = {(size_bucket(len(e["gold_impact"]["doc_ids"])), e["trigger"]["doc_id"].split("/")[3]) for e in events}
    got = {(size_bucket(len(e["gold_impact"]["doc_ids"])), e["trigger"]["doc_id"].split("/")[3]) for e in s}
    assert keys == got
    assert stratified_sample(events, 50, 13, root) == s


def test_llm_labels_never_touch_quality():
    key = [{"item_id": "i1", "event_id": "e1", "doc_id": "a", "role": "impact"}]
    ev = [{"event_id": "e1", "gold_impact": {"quality": "silver"}}]
    out = apply_adjudication(ev, adjudicate(key, [{"i1": "yes"}, {"i1": "yes"}]), "llm")
    assert out[0]["gold_impact"]["quality"] == "silver"
    assert out[0]["gold_impact"]["llm_quality"] == "gold"
    assert out[0]["gold_impact"]["llm_labels"] == {"a": "yes"}
