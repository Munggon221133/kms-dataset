import pytest

from kmsdata.evalstats import _norm_doc, bootstrap_ci, event_metrics, expected_impact


def _ev(doc_ids, human=None, llm=None):
    g = {"doc_ids": doc_ids}
    if human:
        g["human_labels"] = human
    if llm:
        g["llm_labels"] = llm
    return {"gold_impact": g}


def test_expected_impact_sources():
    e = expected_impact(_ev(["a", "b", "c"], human={"a": "yes", "b": "no", "c": "disputed"}, llm={"a": "no"}))
    assert (e["must"], e["must_not"], e["uncertain"], e["source"]) == ({"a"}, {"b"}, {"c"}, "human")
    assert expected_impact(_ev(["a"], llm={"a": "no"}))["source"] == "llm_only"
    s = expected_impact(_ev(["a", "b"]))
    assert s["source"] == "silver" and s["must"] == {"a", "b"}


def test_event_metrics():
    exp = {"must": {"a", "b"}, "must_not": {"c"}}
    m = event_metrics({"a", "c", "zzz"}, exp)  # zzz has no label: ignored for precision
    assert m["recall"] == 0.5 and m["precision"] == 0.5 and m["f1"] == pytest.approx(0.5) and m["false_alarm"] == 1.0
    none = event_metrics(set(), exp)
    assert none["recall"] == 0.0 and none["precision"] is None and none["f1"] == 0.0
    rejected = event_metrics({"c"}, {"must": set(), "must_not": {"c"}})
    assert rejected["recall"] is None and rejected["false_alarm"] == 1.0


def test_bootstrap_ci():
    assert bootstrap_ci([])["mean"] is None
    c = bootstrap_ci([1.0] * 20)
    assert c == {"n": 20, "mean": 1.0, "lo": 1.0, "hi": 1.0}
    vals = [0.0] * 10 + [1.0] * 10
    c = bootstrap_ci(vals, n_boot=2000, seed=1)
    assert c["lo"] < 0.5 < c["hi"] and 0.2 < c["lo"] and c["hi"] < 0.8
    assert bootstrap_ci(vals, n_boot=2000, seed=1) == c  # deterministic


def test_norm_doc():
    root = "content/en/docs/"
    assert _norm_doc("experiment_set/existing_knowledge_base/tasks/x.md", root) == root + "tasks/x.md"
    assert _norm_doc(root + "tasks/x.md", root) == root + "tasks/x.md"
