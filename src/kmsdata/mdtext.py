"""Markdown + Hugo helpers shared by exploration and (later) parsing.

Everything here is deterministic and LLM-free.
"""

from __future__ import annotations

import posixpath
import re
from dataclasses import dataclass
from urllib.parse import urlsplit

import yaml
from markdown_it import MarkdownIt

_FM_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.S)
SHORTCODE_RE = re.compile(r"\{\{([<%])\s*(/?)\s*([A-Za-z0-9_\-./]+)(.*?)\s*[>%]\}\}", re.S)
_PARAM_RE = re.compile(r'([A-Za-z_][\w\-]*)\s*=\s*"([^"]*)"')
_POS_PARAM_RE = re.compile(r'"([^"]*)"')
HTML_HREF_RE = re.compile(r"""<a\s[^>]*?href\s*=\s*["']([^"']+)["']""", re.I)

_md = MarkdownIt("commonmark").enable("table")


def split_front_matter(text: str) -> tuple[dict, str, str | None]:
    """Return (front_matter_dict, body, error). TOML (+++) front matter is reported as an error."""
    if text.startswith("+++"):
        return {}, text, "toml_front_matter"
    m = _FM_RE.match(text)
    if not m:
        return {}, text, "no_front_matter"
    try:
        fm = yaml.safe_load(m.group(1)) or {}
        if not isinstance(fm, dict):
            return {}, text[m.end():], "front_matter_not_mapping"
        return fm, text[m.end():], None
    except yaml.YAMLError:
        return {}, text[m.end():], "front_matter_yaml_error"


@dataclass(frozen=True)
class Shortcode:
    name: str
    closing: bool
    delim: str  # "<" or "%"
    params: dict[str, str]
    positional: tuple[str, ...]
    raw: str


def find_shortcodes(body: str) -> list[Shortcode]:
    out = []
    for m in SHORTCODE_RE.finditer(body):
        args = m.group(4)
        params = dict(_PARAM_RE.findall(args))
        positional = tuple(_POS_PARAM_RE.findall(_PARAM_RE.sub("", args)))
        out.append(Shortcode(m.group(3), bool(m.group(2)), m.group(1), params, positional, m.group(0)))
    return out


def headings(body: str) -> list[tuple[int, str]]:
    """(level, text) of ATX/setext headings, via the markdown syntax tree (skips code blocks)."""
    toks = _md.parse(body)
    out = []
    for i, t in enumerate(toks):
        if t.type == "heading_open":
            out.append((int(t.tag[1]), toks[i + 1].content.strip()))
    return out


def markdown_links(body: str) -> list[tuple[str, str]]:
    """(href, anchor_text) for every markdown link, including reference-style ones."""
    out = []
    for t in _md.parse(body):
        if t.type != "inline" or not t.children:
            continue
        children = t.children
        for i, c in enumerate(children):
            if c.type == "link_open":
                text = []
                for d in children[i + 1:]:
                    if d.type == "link_close":
                        break
                    text.append(d.content)
                out.append((c.attrGet("href") or "", "".join(text)))
    return out


# ---------------------------------------------------------------- link kinds

def classify_href(href: str) -> str:
    if not href:
        return "empty"
    if href.startswith("#"):
        return "same_page_anchor"
    parts = urlsplit(href)
    if parts.scheme in ("http", "https"):
        host = parts.netloc.lower()
        if host in ("kubernetes.io", "www.kubernetes.io") and parts.path.startswith("/docs/"):
            return "absolute_url_to_docs"
        return "external"
    if parts.scheme:
        return f"scheme_{parts.scheme}"
    if href.startswith("/docs/"):
        return "site_path_docs"
    if href.startswith("/"):
        return "site_path_other"
    return "relative"


def doc_url(doc_id: str, docs_prefix: str = "content/en/") -> str:
    """Hugo URL of a content file: content/en/docs/a/b.md -> /docs/a/b/."""
    p = doc_id[len(docs_prefix):] if doc_id.startswith(docs_prefix) else doc_id
    p = re.sub(r"\.(md|html)$", "", p)
    if p.endswith("/_index") or p.endswith("/index"):
        p = p.rsplit("/", 1)[0]
    return "/" + p.strip("/") + "/"


def normalize_url_path(path: str) -> str:
    path = re.sub(r"\.md$", "", path)
    path = posixpath.normpath(path) if path else path
    if path in (".", ""):
        return "/"
    if not path.endswith("/"):
        path += "/"
    if not path.startswith("/"):
        path = "/" + path
    return path.lower()


def resolve_href(href: str, page_url: str) -> tuple[str | None, str | None]:
    """Return (normalized_target_url, anchor) for an internal href, else (None, None)."""
    kind = classify_href(href)
    parts = urlsplit(href)
    anchor = parts.fragment or None
    if kind in ("site_path_docs", "absolute_url_to_docs"):
        return normalize_url_path(parts.path), anchor
    if kind == "relative":
        base = page_url if page_url.endswith("/") else page_url + "/"
        # Hugo pages behave like directories: "../x/" from /docs/a/b/ -> /docs/a/x/
        return normalize_url_path(posixpath.join(base, parts.path)), anchor
    if kind == "same_page_anchor":
        return normalize_url_path(page_url), anchor
    return None, None
