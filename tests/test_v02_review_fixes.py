"""v0.2 review fixes: T0 routing of experiment_set, batch exclusion, type-only baseline, cross-type rules."""

import json

import pytest

from kmsdata.annotation import reviewed_event_ids
from kmsdata.build import type_only_baseline
from kmsdata.experiment_set import generator_family, runs_on_t0, t0_problems

KB = {"d/a.md", "d/b.md", "d/c.md"}


def _ev(source="git", declared="existing_knowledge_update", trig="d/a.md", old=None, impact=("d/b.md",),
        unchanged=True):
    return {"event_id": "e", "source": source, "declared_type": declared, "unchanged_since_t0": unchanged,
            "trigger": {"doc_id": trig, "old_doc_id": old}, "gold_impact": {"doc_ids": list(impact)}}


def test_t0_problems():
    assert t0_problems(_ev(), KB) == []
    assert t0_problems(_ev(trig="d/new.md"), KB) == ["trigger page not in T0: d/new.md"]
    # renamed page: the page it replaces is the old name
    assert t0_problems(_ev(trig="d/new.md", old="d/a.md"), KB) == []
    # a new page does not need to exist in T0, but its impact does
    assert t0_problems(_ev(declared="new_knowledge", trig="d/x.md", impact=("d/zzz.md",)), KB) == [
        "impact document not in T0: d/zzz.md"]


def test_runs_on_t0_routes_git_events():
    assert runs_on_t0(_ev(), KB)
    assert not runs_on_t0(_ev(unchanged=False), KB)  # changed since T0 -> replay folder
    assert not runs_on_t0(_ev(impact=("d/zzz.md",)), KB)  # flag alone is not enough
    assert runs_on_t0(_ev(source="synthetic", unchanged=False), KB)


def test_generator_family():
    assert generator_family({"generator": {"model": "claude-sonnet (Claude Code subagent)"}}) == "claude"
    assert generator_family({"generator": {"model": "gpt-5-codex"}}) == "openai"
    assert generator_family({}) is None


def test_reviewed_event_ids(tmp_path):
    class Cfg:
        def path(self, name):
            assert name == "annotation"
            return tmp_path

    (tmp_path / "b1").mkdir()
    (tmp_path / "b1" / "items.jsonl").write_text(
        "".join(json.dumps({"item_id": str(i), "event_id": f"e{i % 2}"}) + "\n" for i in range(4)), encoding="utf-8")
    assert reviewed_event_ids(Cfg(), ["b1"]) == {"e0", "e1"}
    assert reviewed_event_ids(Cfg(), []) == set()
    with pytest.raises(FileNotFoundError):
        reviewed_event_ids(Cfg(), ["missing"])


def _syn(label, declared):
    return {"change_label": label, "declared_type": declared}


def test_type_only_baseline_detects_leak_and_its_fix():
    leaky = ([_syn("superseding", "existing_knowledge_update")] * 4 + [_syn("additive", "new_knowledge")] * 4
             + [_syn("conflicting", "new_knowledge")] * 3)
    b = type_only_baseline(leaky)
    assert b["recall"]["superseding"] == 1.0 and b["precision"]["superseding"] == 1.0
    balanced = leaky + [_syn("conflicting", "existing_knowledge_update")] * 4 + [_syn("superseding", "new_knowledge")] * 4
    b2 = type_only_baseline(balanced)
    assert b2["precision"]["superseding"] < 1.0
    assert b2["accuracy"] < b["accuracy"]
