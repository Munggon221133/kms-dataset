import json

import pytest

from kmsdata.config import load_config
from kmsdata.explore import PR_MERGE_RE
from kmsdata.schemas import SCHEMA_BY_FILE, Unit, validate_jsonl


def test_config_loads():
    cfg = load_config()
    assert isinstance(cfg.seed, int)
    assert cfg["units"]["primary_level"] in ("document", "section", "paragraph")


def test_unit_rejects_empty_text_and_bad_type():
    base = dict(unit_id="d#s#p1", doc_id="d", unit_type="paragraph", heading_path=["S"], order=0,
                text="x", raw_text="x", content_hash="h", n_tokens=1)
    Unit.model_validate(base)
    with pytest.raises(Exception):
        Unit.model_validate({**base, "text": ""})
    with pytest.raises(Exception):
        Unit.model_validate({**base, "unit_type": "sentence"})


def test_validate_jsonl(tmp_path):
    p = tmp_path / "units.jsonl"
    good = dict(unit_id="u", doc_id="d", unit_type="section", heading_path=[], order=0,
                text="t", raw_text="t", content_hash="h", n_tokens=1)
    p.write_text(json.dumps(good) + "\n" + json.dumps({"unit_id": "u2"}) + "\n", encoding="utf-8")
    errs = validate_jsonl(p, SCHEMA_BY_FILE["units.jsonl"])
    assert len(errs) == 1 and ":2:" in errs[0]


def test_processed_outputs_match_schema():
    """Reads real output files when they exist (Phase 3+)."""
    from kmsdata.schemas import schema_for

    cfg = load_config()
    root = cfg.path("processed")
    for p in root.rglob("*.jsonl"):
        model = schema_for(p, root)
        if model:
            assert validate_jsonl(p, model) == [], p


def test_pr_merge_regex():
    m = PR_MERGE_RE.match("Merge pull request #58866 from someone/branch-x")
    assert m and m.group(1) == "58866" and m.group(2) == "someone"
