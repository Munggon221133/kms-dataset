from kmsdata.mislabel import build, check, quotas


def _events():
    ev = []
    for i in range(300):
        ev.append({"event_id": f"g{i:03d}", "source": "git",
                   "declared_type": "existing_knowledge_update" if i % 5 else "new_knowledge"})
    for i, lab in enumerate(["additive", "superseding", "conflicting"] * 37):
        ev.append({"event_id": f"s{i:03d}", "source": "synthetic", "change_label": lab,
                   "declared_type": "existing_knowledge_update" if lab == "superseding" else "new_knowledge"})
    return ev


def test_rates_nested_balanced():
    v = build(_events(), [0.1, 0.25, 0.5], seed=13)
    res = check(v)
    assert res["nested"]
    assert all(x["within_1pp"] for x in res["rates"].values())
    for r, rows in v.items():
        for s in {(x["source"], x["declared_type_true"], x["change_label"]) for x in rows}:
            part = [x for x in rows if (x["source"], x["declared_type_true"], x["change_label"]) == s]
            assert abs(sum(x["flipped"] for x in part) / len(part) - r) < 0.06
        assert all((x["declared_type_noisy"] != x["declared_type_true"]) == x["flipped"] for x in rows)


def test_deterministic_and_seed_sensitive():
    assert build(_events(), [0.1, 0.5], 13) == build(_events(), [0.1, 0.5], 13)
    assert build(_events(), [0.1], 13) != build(_events(), [0.1], 14)


def test_quotas_sum_exactly():
    q = quotas({"a": 7, "b": 13, "c": 101}, 0.25)
    assert sum(q.values()) == round(0.25 * 121)
