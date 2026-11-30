import tiktoken

from kmsdata import parse
from kmsdata.graph import _remove_link, apply_masks, extract_links, reference_defs, split_of

I18N = {"note": "Note:", "whatsnext_heading": "What's next"}
ENC = tiktoken.get_encoding("o200k_base")

DOC = """---
title: Pods
weight: 10
---

<!-- overview -->

Intro with {{< glossary_tooltip text="containers" term_id="container" >}}.

## Using Pods {#use}

{{< note >}}
Run a [runtime](/docs/setup/cri/) first.
{{< /note >}}

```yaml
# not a heading
kind: Pod
```

### Details

{{< codenew file="pods/simple-pod.yaml" >}}

## {{% heading "whatsnext" %}}

* [Lifecycle](/docs/concepts/pod-lifecycle/)
"""


def _parse():
    return parse.parse_document("content/en/docs/pods.md", DOC, "sha0", ENC, I18N)


def test_sections_reconstruct_body_and_ids():
    doc, units = _parse()
    body = DOC.split("---\n", 2)[2]
    secs = [u for u in units if u["unit_type"] == "section"]
    assert "".join(s["raw_text"] for s in secs) == body
    ids = [s["unit_id"].split("#", 1)[1] for s in secs]
    assert ids == ["_intro", "using-pods", "using-pods/details", "whats-next"]
    assert secs[1]["anchor"] == "use" and secs[3]["heading_path"] == ["Pods", "What's next"]
    assert secs[2]["parent_id"] == secs[1]["unit_id"]
    assert doc["n_units"] == len(units) and len({u["unit_id"] for u in units}) == len(units)


def test_shortcode_handling_and_note_merge():
    _, units = _parse()
    by_id = {u["unit_id"].split("#", 1)[1] if "#" in u["unit_id"] else "doc": u for u in units}
    assert by_id["_intro#p1"]["text"] == "Intro with containers."
    # the note opener is merged into the block it wraps, closer is dropped from text
    assert by_id["using-pods#p1"]["text"] == "Note:\nRun a [runtime](/docs/setup/cri/) first."
    assert by_id["using-pods#c2"]["unit_type"] == "code_block"
    assert by_id["using-pods/details#p1"]["text"] == '[[codenew file="pods/simple-pod.yaml"]]'
    assert all(u["text"] for u in units)


def test_escaped_shortcode_kept_literally():
    assert parse.render_shortcodes("{{</* note */>}}", I18N) == "{{< note >}}"


def test_parse_is_deterministic():
    assert _parse() == _parse()


def test_extract_links_ref_in_destination_and_reference_style():
    raw = 'See [ObjectMeta]({{< ref "../definitions/meta#ObjectMeta" >}}) and [svc][s].\n'
    links = extract_links(raw, reference_defs(raw + "\n[s]: /docs/concepts/service/\n"))
    kinds = [(ln["kind"], ln["href"]) for ln in links]
    assert ("shortcode_ref", "../definitions/meta#ObjectMeta") in kinds
    assert ("site_path_docs", "/docs/concepts/service/") in kinds


def test_remove_link_and_apply_masks():
    t, n = _remove_link("see [the docs](/docs/x/) now", "/docs/x/", "the docs", None)
    assert (t, n) == ("see the docs now", 1)
    t, _ = _remove_link("see [the docs](/docs/x/) now", "/docs/x/", "the docs", "the related page")
    assert t == "see the related page now"
    units = [{"unit_id": "d", "text": "a [x](/docs/x/)", "parent_id": None},
             {"unit_id": "d#s", "text": "a [x](/docs/x/)", "parent_id": "d"}]
    masks = [{"source_unit_id": "d#s", "ancestor_unit_ids": ["d"], "rendered_href": "/docs/x/", "anchor_text": "x"}]
    assert all(u["text"] == "a x" for u in apply_masks(units, masks))


def test_split_of_is_stable():
    assert split_of("content/en/docs/a.md", 13, 0.3) == split_of("content/en/docs/a.md", 13, 0.3)
    shares = [split_of(f"d{i}", 13, 0.3) for i in range(2000)]
    assert 0.25 < shares.count("dev") / 2000 < 0.35
