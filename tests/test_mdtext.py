from kmsdata import mdtext
from kmsdata.explore import Resolver


def test_split_front_matter():
    fm, body, err = mdtext.split_front_matter("---\ntitle: Pods\nweight: 10\n---\n\n# Hi\n")
    assert err is None and fm == {"title": "Pods", "weight": 10} and body.strip() == "# Hi"
    assert mdtext.split_front_matter("# no fm")[2] == "no_front_matter"


def test_headings_skip_code_blocks():
    body = "# A\n\n```\n# not a heading\n```\n\n## B\n"
    assert mdtext.headings(body) == [(1, "A"), (2, "B")]


def test_shortcodes():
    scs = mdtext.find_shortcodes('{{< glossary_tooltip text="Pods" term_id="pod" >}} {{< note >}}x{{< /note >}}')
    assert [s.name for s in scs] == ["glossary_tooltip", "note", "note"]
    assert scs[0].params["term_id"] == "pod" and scs[2].closing


def test_markdown_links_include_reference_style():
    body = "See [Pods](/docs/concepts/pods/) and [svc][s].\n\n[s]: /docs/concepts/service/\n"
    assert mdtext.markdown_links(body) == [("/docs/concepts/pods/", "Pods"), ("/docs/concepts/service/", "svc")]


def test_doc_url():
    assert mdtext.doc_url("content/en/docs/concepts/workloads/pods/_index.md") == "/docs/concepts/workloads/pods/"
    assert mdtext.doc_url("content/en/docs/concepts/overview/components.md") == "/docs/concepts/overview/components/"


def test_classify_and_resolve():
    assert mdtext.classify_href("https://kubernetes.io/docs/x/") == "absolute_url_to_docs"
    assert mdtext.classify_href("/docs/x") == "site_path_docs"
    assert mdtext.resolve_href("../b/#sec", "/docs/a/page/") == ("/docs/a/b/", "sec")


def _resolver():
    idx = {"/docs/a/page/": "content/en/docs/a/page.md",
           "/docs/ref/definitions/meta/": "content/en/docs/ref/definitions/meta.md",
           "/docs/ref/new/lease/": "content/en/docs/ref/new/lease.md"}
    redirects = ({"/docs/ref/old/lease/": "/docs/ref/new/lease/"}, [])
    return Resolver(idx, redirects, ["/docs/reference/generated/"], {"pod": "content/en/docs/reference/glossary/pod.md"})


def test_resolver_ref_relative_to_file_dir():
    r = _resolver()
    assert r.resolve("shortcode_ref", "../definitions/meta#X", "content/en/docs/ref/core/pod.md") == \
        ("content/en/docs/ref/definitions/meta.md", "url_index")


def test_resolver_redirect_glossary_static():
    r = _resolver()
    assert r.resolve("site_path_docs", "/docs/ref/old/lease/", "content/en/docs/a/page.md")[1] == "redirect"
    assert r.resolve("shortcode_glossary_tooltip", "Pod", "content/en/docs/a/page.md")[1] == "glossary"
    assert r.resolve("site_path_docs", "/docs/reference/generated/kubectl/x", "content/en/docs/a/page.md")[1] == "static_generated"
    assert r.resolve("site_path_docs", "/docs/nowhere/", "content/en/docs/a/page.md")[1] == "unresolved"
    assert r.resolve("external", "https://etcd.io/", "content/en/docs/a/page.md")[1] == "external"
