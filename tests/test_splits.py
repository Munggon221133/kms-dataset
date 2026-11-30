import json

import pytest

from kmsdata.config import load_config
from kmsdata.splits import hash_split, stratified_split

CFG = load_config()
K8S = CFG.path("processed") / "k8s"


def test_hash_split_stable_and_close_to_fraction():
    assert hash_split("a", 13, 0.3) == hash_split("a", 13, 0.3)
    share = sum(hash_split(f"x{i}", 13, 0.3) == "dev" for i in range(5000)) / 5000
    assert 0.27 < share < 0.33


def test_stratified_split_exact_per_group():
    s = stratified_split({"g1": [f"a{i}" for i in range(10)], "g2": [f"b{i}" for i in range(20)]}, 13, 0.3)
    assert sum(v == "dev" for k, v in s.items() if k.startswith("a")) == 3
    assert sum(v == "dev" for k, v in s.items() if k.startswith("b")) == 6


@pytest.mark.skipif(not (K8S / "splits.json").exists(), reason="run `kmsdata splits` first")
def test_real_splits_have_no_overlap():
    lists = json.loads((K8S / "splits.json").read_text(encoding="utf-8"))
    for name, d in lists.items():
        if name != "meta":
            assert not set(d["dev"]) & set(d["test"]), name


@pytest.mark.skipif(not (K8S / "replay" / "sequence.jsonl").exists(), reason="run `kmsdata splits` first")
def test_replay_sequence_and_checkpoints_consistent():
    seq = [json.loads(l) for l in (K8S / "replay" / "sequence.jsonl").open(encoding="utf-8")]
    cps = [json.loads(l) for l in (K8S / "replay" / "checkpoints.jsonl").open(encoding="utf-8")]
    assert [r["seq"] for r in seq] == list(range(len(seq)))
    assert len({r["commit_sha"] for r in seq}) == len(seq)
    lists = json.loads((K8S / "splits.json").read_text(encoding="utf-8"))
    test_events = set(lists["k8s_events"]["test"])
    assert test_events == {r["event_id"] for r in seq if r["kind"] == "event"}
    assert cps[0]["sha"] == seq[0]["parent_sha"]
    for c in cps[1:]:
        assert seq[c["after_seq"]]["commit_sha"] == c["sha"]
