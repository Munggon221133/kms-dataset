from pathlib import Path

from kmsdata.synth import CROSSTYPE_PROMPT_PATH, _crosstype_brief, crosstype_problems, shared_sentences

FACT = {"fact_id": "fact-x", "fact_statement": "kubeadm writes static Pod manifests to /etc/kubernetes/manifests.",
        "current_value": "/etc/kubernetes/manifests", "n_docs": 2, "doc_ids": ["content/en/docs/a.md"],
        "mentions": [{"doc_id": "content/en/docs/a.md", "sentence": "Manifests go to /etc/kubernetes/manifests."}]}
PLAN = {"fact_id": "fact-x", "source_doc": "content/en/docs/a.md", "folder": "setup", "examples": [],
        "conflicting_new_value": "/etc/kubernetes/pods", "superseding_new_value": "/etc/kubernetes/static-pods",
        "superseding_effective": "Kubernetes v1.21"}
META = {"generator_model": "gpt-x", "conflicting": {"new_value": "/etc/kubernetes/pods"},
        "superseding": {"new_value": "/etc/kubernetes/static-pods", "effective": "Kubernetes v1.21"}}
ORIG = "---\ntitle: A\n---\n\nIntro line.\n\nKubeadm writes manifests to `/etc/kubernetes/manifests`.\n\nOther text.\n"
EDIT = ORIG.replace("/etc/kubernetes/manifests", "/etc/kubernetes/pods")
BODY = " ".join(f"word{i}" for i in range(450))
NEW = ("---\ntitle: \"Static Pods with kubeadm\"\ncontent_type: concept\n---\n\n" + BODY +
       "\n\nStarting with Kubernetes v1.21, kubeadm writes them to `/etc/kubernetes/static-pods` instead of "
       "`/etc/kubernetes/manifests`.\n")


def probs(edit=EDIT, new=NEW, meta=META, shared=frozenset()):
    return crosstype_problems(PLAN, FACT, ORIG, edit, new, meta, set(shared))


def test_good_outputs_pass():
    assert probs() == {"edit": [], "new": []}


def test_edit_checks():
    assert "edit: page not edited" in probs(edit=ORIG)["edit"]
    bad = ORIG.replace("/etc/kubernetes/manifests", "/etc/kubernetes/pods, the new path since v1.22")
    p = probs(edit=bad)["edit"]
    assert any(r.startswith("edit: recency words") for r in p) and "edit: version number added" in p
    # a recency word already in the replaced line is not counted
    orig2 = ORIG.replace("Kubeadm writes", "Since v1.20 kubeadm writes")
    assert crosstype_problems(PLAN, FACT, orig2, orig2.replace("/etc/kubernetes/manifests", "/etc/kubernetes/pods"),
                              NEW, META, set())["edit"] == []
    assert "edit: new value missing" in probs(edit=ORIG.replace("Other text.", "Other text, changed."))["edit"]


def test_new_page_checks():
    swapped = NEW.replace("/etc/kubernetes/static-pods", "/etc/kubernetes/pods")
    assert "new: new value missing" in probs(new=swapped)["new"]
    fact_title = NEW.replace("Static Pods with kubeadm", "kubeadm writes static Pod manifests to /etc/kubernetes/manifests")
    assert any("title" in r for r in probs(new=fact_title)["new"])
    # a short topic name that happens to occur in the fact sentence is a normal title
    assert probs(new=NEW.replace("Static Pods with kubeadm", "Static Pod"))["new"] == []
    assert any("words" in r for r in probs(new=NEW.replace(BODY, "short"))["new"])
    wrong_meta = {**META, "superseding": {"new_value": "/etc/kubernetes/pods", "effective": "Kubernetes v1.21"}}
    p = probs(meta=wrong_meta)
    assert p["edit"] == [] and p["new"] == ["meta: superseding new_value/effective differs from brief"]
    claude = {**META, "generator_model": "Claude Sonnet"}
    assert all("meta: generator is a Claude model" in v for v in probs(meta=claude).values())


def test_template_text_is_detected():
    tmpl = "Review release notes and version-specific documentation before upgrading any component of the cluster."
    others = [f"This page {i} explains a different topic in enough words to count as a sentence here.\n\n{tmpl}\n"
              for i in range(2)]
    with_tmpl = NEW + "\n\n" + tmpl + "\n"
    shared = shared_sentences(others + [with_tmpl])
    assert shared == {tmpl.lower()}
    assert any("template sentence" in r for r in probs(new=with_tmpl, shared=shared)["new"])
    assert probs(new=NEW, shared=shared)["new"] == []


def test_brief_marks_accepted_edit(tmp_path: Path):
    tpl = CROSSTYPE_PROMPT_PATH.read_text(encoding="utf-8")
    full = _crosstype_brief(tpl, PLAN, FACT, {}, tmp_path, "content/en/docs/")
    kept = _crosstype_brief(tpl, PLAN, FACT, {}, tmp_path, "content/en/docs/", edit_accepted=True)
    assert "Edit it in place" in full and "<!--" not in full
    assert "already accepted" in kept and "Edit it in place" not in kept
    for b in (full, kept):
        assert "{" + "superseding_new_value}" not in b and "/etc/kubernetes/static-pods" in b


def test_round2_false_positives_fixed():
    # value inside other words or URL anchors is not a leftover statement of the fact
    fact = {**FACT, "current_value": "Always", "mentions": []}
    orig = "---\ntitle: A\n---\n\nThe policy is `Always`.\n\nEnable AlwaysPullImages.\n"
    edit = orig.replace("`Always`.", "`/etc/kubernetes/pods`.")
    assert crosstype_problems(PLAN, fact, orig, edit, NEW, META, set())["edit"] == []
    # a mention sentence that still carries the old value fails
    fact2 = {**FACT, "mentions": [{"doc_id": "content/en/docs/a.md", "sentence": "Also `/etc/kubernetes/manifests` here."}]}
    orig2 = ORIG + "\nAlso `/etc/kubernetes/manifests` here.\n"
    edit2 = orig2.replace("Kubeadm writes manifests to `/etc/kubernetes/manifests`",
                          "Kubeadm writes manifests to `/etc/kubernetes/pods`")
    assert "edit: a sentence stating the fact is unchanged" in crosstype_problems(PLAN, fact2, orig2, edit2, NEW, META,
                                                                                  set())["edit"]
    # backticks in meta values, reserved example e-mail domains, version-valued facts
    meta = {**META, "conflicting": {"new_value": "`/etc/kubernetes/pods`"}}
    assert probs(meta=meta)["edit"] == []
    assert probs(new=NEW + "\nkubectl --as=user@example.invalid get pods\n")["new"] == []
    assert any("e-mail" in r for r in probs(new=NEW + "\nWrite to someone@corp.io\n")["new"])


def test_compound_value_any_order():
    from kmsdata.synth import _has_value, _norm_v
    assert _has_value("a-critical and b-critical", _norm_v("use `b-critical` or `a-critical`"))
    assert not _has_value("a-critical and b-critical", _norm_v("use `a-critical` only"))


def test_phrase_value_with_article():
    from kmsdata.synth import _has_value, _norm_v
    assert _has_value("config in $HOME/.config/kube", _norm_v("a file named `config` in the `$HOME/.config/kube` dir"))
    assert not _has_value("config in $HOME/.config/kube", _norm_v("a file named `config` in the `$HOME/.kube` dir"))
