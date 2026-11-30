from kmsdata.facts import classify_code, extract_mentions, group_candidates, sentence_around


def test_classify_code():
    assert classify_code("--cascade") == "flag"
    assert classify_code("--cascade=orphan") == "flag"
    assert classify_code("spec.containers") == "dotted_name"
    assert classify_code("maxSurge") == "camel_field"
    assert classify_code("apps/v1") == "api_version"
    assert classify_code("/var/lib/kubelet") == "path"
    assert classify_code("kubectl get pods") == "command"
    assert classify_code("ConfigMap") == "kind_or_term"


def _u(uid, doc, text, t="paragraph"):
    return {"unit_id": uid, "doc_id": doc, "unit_type": t, "text": text}


def test_extract_skips_code_blocks_placeholders_and_link_urls():
    units = [
        _u("a#p1", "a", "Use `--max-pods` up to 110 pods since Kubernetes v1.20. See [x](/docs/v1.2/)."),
        _u("a#c1", "a", "`--ignored` in code", t="code_block"),
        _u("a#p2", "a", '[[feature-state for_k8s_version="v1.19"]] text'),
    ]
    got = {(m["kind"], m["value"]) for m in extract_mentions(units)}
    assert ("inline_code", "--max-pods") in got
    assert ("quantity", "110 pods") in got
    assert ("version", "v1.20") in got
    assert not any(v in ("--ignored", "v1.19", "1.2") for _, v in got)


def test_group_keeps_3_to_15_documents():
    ms = [{"kind": "inline_code", "subtype": "flag", "value": "--x", "unit_id": f"d{i}#p1",
           "doc_id": f"d{i}", "sentence": "s"} for i in range(3)]
    ms += [{"kind": "inline_code", "subtype": "flag", "value": "--y", "unit_id": "d0#p1",
            "doc_id": "d0", "sentence": "s"}]
    cands, stats = group_candidates(ms, 3, 15)
    assert [c["value"] for c in cands] == ["--x"] and cands[0]["n_docs"] == 3
    assert stats["inline_code:lt"] == 1


def test_sentence_around():
    t = "First one. The flag `--x` is here. Last."
    assert sentence_around(t, t.index("`--x`"), t.index("`--x`") + 5) == "The flag `--x` is here."
