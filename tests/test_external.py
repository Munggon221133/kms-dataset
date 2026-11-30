"""Phase 9 checks on the real converted files (skipped when raw data is absent)."""

import json

import pytest

from kmsdata.config import load_config
from kmsdata import external

CFG = load_config()
RAW = CFG.path("raw")
pytestmark = pytest.mark.skipif(not (RAW / "wikicontradict").exists(), reason="raw data not downloaded")


def test_wikicontradict_keeps_ids_and_text():
    rows = external.wikicontradict(RAW)
    assert len(rows) == 253
    assert len({r["pair_id"] for r in rows}) == 253
    assert all(r["original_id"] and r["passage_a"] and r["passage_b"] for r in rows)


def test_text2kgbench_sample_is_spread_and_deterministic():
    a, totals = external.text2kgbench(RAW, 500, 13)
    b, _ = external.text2kgbench(RAW, 500, 13)
    assert a == b and len(a) == 500
    assert len(totals) == 29
    assert len({r["sentence_id"] for r in a}) == 500
    per = {}
    for r in a:
        per[f"{r['corpus']}/{r['ontology_id']}"] = per.get(f"{r['corpus']}/{r['ontology_id']}", 0) + 1
    assert set(per) == set(totals) and max(per.values()) - min(per.values()) <= 1


def test_clark_questions_have_validity_window():
    docs, qs = external.clark(RAW)
    assert len(qs) == 3390 and len({d["doc_id"] for d in docs}) == len(docs)
    # open-ended windows exist (553 without a start, 482 without an end), but never both missing
    assert all(q["answer_valid_from"] or q["answer_valid_to"] for q in qs)


def test_processed_files_match_converters():
    p = CFG.path("processed") / "text2kgbench" / "sample.jsonl"
    if not p.exists():
        pytest.skip("run `kmsdata external` first")
    rows = [json.loads(l) for l in p.open(encoding="utf-8")]
    assert rows == external.text2kgbench(RAW, CFG["external"]["text2kgbench_sample"], CFG.seed)[0]
