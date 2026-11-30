"""Link resolution for the Kubernetes docs: URL index from file paths and front matter,
Netlify redirects, static (generated) pages and glossary terms. Shared by Phases 2, 4 and 6."""

from __future__ import annotations

from collections import Counter
from pathlib import Path

from . import gitutil, mdtext

GLOSSARY_DIR = "content/en/docs/reference/glossary/"
API_REF_PREFIX = "/docs/reference/kubernetes-api/"


def build_url_index(files: dict[str, dict]) -> tuple[dict[str, str], Counter]:
    """URL path (lowercase) -> doc_id, using file paths, front-matter url/slug, and aliases."""
    idx: dict[str, str] = {}
    collisions: Counter = Counter()

    def add(url: str, doc_id: str, how: str):
        key = mdtext.normalize_url_path(url)
        if key in idx and idx[key] != doc_id:
            collisions[how] += 1
            return
        idx.setdefault(key, doc_id)

    for doc_id, fm in files.items():
        add(mdtext.doc_url(doc_id), doc_id, "path")
    for doc_id, fm in files.items():
        if isinstance(fm.get("url"), str):
            add(fm["url"], doc_id, "url")
        if isinstance(fm.get("slug"), str):
            add(mdtext.doc_url(doc_id).rstrip("/").rsplit("/", 1)[0] + "/" + fm["slug"], doc_id, "slug")
        for a in fm.get("aliases") or []:
            if isinstance(a, str):
                add(a, doc_id, "alias")
    return idx, collisions


def load_redirects(repo: Path, sha: str) -> tuple[dict[str, str], list[tuple[str, str]]]:
    """Netlify redirect rules from static/_redirects.base: exact map + (prefix, target-prefix) splats."""
    try:
        text = gitutil.show_file(repo, sha, "static/_redirects.base")
    except RuntimeError:
        return {}, []
    exact, splat = {}, []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) < 2 or parts[0].startswith("#"):
            continue
        src, dst = parts[0], parts[1]
        if src.endswith("*"):
            splat.append((src[:-1].lower(), dst.replace(":splat", "")))
        else:
            exact[mdtext.normalize_url_path(src)] = dst
    return exact, splat


def static_doc_prefixes(repo: Path, sha: str) -> list[str]:
    """URL prefixes served from static/ (e.g. generated kubectl reference), not from markdown."""
    out = gitutil.git(repo, "ls-tree", "-d", "-r", "--name-only", sha, "--", "static/docs/")
    return sorted({"/" + l[len("static/"):].lower().rstrip("/") + "/" for l in out.splitlines() if l.count("/") >= 4})


class Resolver:
    def __init__(self, url_idx, redirects, static_prefixes, glossary_ids):
        self.url_idx = url_idx
        self.exact, self.splat = redirects
        self.static_prefixes = static_prefixes
        self.glossary_ids = glossary_ids

    def _lookup(self, url: str) -> tuple[str | None, str]:
        if url in self.url_idx:
            return self.url_idx[url], "url_index"
        for _ in range(5):  # follow redirect chains
            nxt = self.exact.get(url)
            if nxt is None:
                for src, dst in self.splat:
                    if url.startswith(src):
                        nxt = dst + url[len(src):]
                        break
            if nxt is None or nxt.startswith("http"):
                break
            url = mdtext.normalize_url_path(nxt.split("#")[0])
            if url in self.url_idx:
                return self.url_idx[url], "redirect"
        if any(url.startswith(sp) for sp in self.static_prefixes):
            return None, "static_generated"
        return None, "unresolved"

    def resolve(self, kind: str, val: str, doc_id: str) -> tuple[str | None, str]:
        """Return (target_doc_id, method). method 'external'/'static_generated' are outside the corpus."""
        base_kind = kind.removeprefix("html_")
        if base_kind in ("external", "site_path_other", "empty") or base_kind.startswith("scheme_"):
            return None, "external"
        if kind.startswith("shortcode_glossary"):
            t = self.glossary_ids.get(val.lower())
            return (t, "glossary") if t else (None, "unresolved")
        if kind == "shortcode_api-reference":
            return self._lookup(mdtext.normalize_url_path(API_REF_PREFIX + val.removesuffix(".md")))
        if kind in ("shortcode_ref", "shortcode_relref"):
            if val.startswith("#"):
                return doc_id, "url_index"
            if val.startswith("/") or val.startswith("docs/"):
                url, _ = mdtext.resolve_href("/docs/" + val.lstrip("/").removeprefix("docs/"), "/")
            else:
                # Hugo ref resolves relative paths against the file's directory
                file_dir = mdtext.doc_url(doc_id.rsplit("/", 1)[0] + "/x.md").rsplit("/", 2)[0] + "/"
                url, _ = mdtext.resolve_href(val, file_dir)
            return self._lookup(url) if url else (None, "unresolved")
        url, _anchor = mdtext.resolve_href(val, mdtext.doc_url(doc_id))
        return self._lookup(url) if url else (None, "unresolved")
