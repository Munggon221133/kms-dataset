"""Phase 3: split markdown into documents and units (document > section > block).

Deterministic, no LLM. Units at each level partition the text below them:
- the document's sections partition its body (front matter removed) line by line;
- the blocks of a section partition the section's lines after the heading.
So concatenating the raw_text of a document's sections, in order, gives back the body.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from markdown_it import MarkdownIt

from . import mdtext

_md = MarkdownIt("commonmark").enable("table")

# ------------------------------------------------------------------ shortcodes

WRAPPERS = {"note", "caution", "warning", "alert", "tabs", "tab", "table", "details", "mermaid",
            "highlight", "pageinfo", "codenew-wrapper"}
LABELLED_WRAPPERS = {"note": "note", "caution": "caution", "warning": "warning"}  # i18n keys
LINK_LIKE = {"glossary_tooltip", "ref", "relref", "api-reference", "link"}
# everything else is replaced by a named placeholder: transclusion, build-time values, widgets
_ESCAPED_RE = re.compile(r"\{\{([<%])/\*(.*?)\*/([>%])\}\}", re.S)
_COMMENT_RE = re.compile(r"\{\{<\s*comment\s*>\}\}.*?\{\{<\s*/comment\s*>\}\}", re.S)
_WS_RE = re.compile(r"(?<=\S)[ \t]{2,}")


@dataclass
class ShortcodeStats:
    by_group: Counter = field(default_factory=Counter)
    by_name: Counter = field(default_factory=Counter)


def _placeholder(sc: mdtext.Shortcode) -> str:
    args = [f'{k}="{v}"' for k, v in sorted(sc.params.items())] + [f'"{p}"' for p in sc.positional]
    return "[[" + " ".join([sc.name, *args]) + "]]"


def render_shortcodes(text: str, i18n: dict[str, str], stats: ShortcodeStats | None = None) -> str:
    """Replace Hugo shortcodes following the three groups in plan Phase 3 step 6."""
    st = stats or ShortcodeStats()
    escaped: list[str] = []

    def protect(m):
        escaped.append("{{" + m.group(1) + m.group(2) + m.group(3) + "}}")
        st.by_group["escaped_literal"] += 1
        return f"\x00{len(escaped) - 1}\x00"

    text = _ESCAPED_RE.sub(protect, text)
    n_comments = len(_COMMENT_RE.findall(text))
    if n_comments:
        st.by_group["comment_removed"] += n_comments
        text = _COMMENT_RE.sub("", text)

    def repl(m) -> str:
        sc = mdtext.Shortcode(m.group(3), bool(m.group(2)), m.group(1),
                              dict(mdtext._PARAM_RE.findall(m.group(4))),
                              tuple(mdtext._POS_PARAM_RE.findall(mdtext._PARAM_RE.sub("", m.group(4)))),
                              m.group(0))
        name = sc.name
        if sc.closing:
            return ""
        st.by_name[name] += 1
        if name in WRAPPERS:
            st.by_group["wrapper"] += 1
            key = LABELLED_WRAPPERS.get(name)
            return (i18n.get(key, name.capitalize() + ":") + " ") if key else ""
        if name == "heading":
            st.by_group["heading"] += 1
            key = (sc.positional or ("",))[0] + "_heading"
            return i18n.get(key, (sc.positional or ("",))[0])
        if name in LINK_LIKE:
            st.by_group["link"] += 1
            if name == "glossary_tooltip":
                return sc.params.get("text") or sc.params.get("term_id", "")
            if name in ("ref", "relref"):
                return (sc.positional or ("",))[0]
            return sc.params.get("text") or sc.params.get("page") or sc.params.get("url", "")
        st.by_group["placeholder"] += 1
        return _placeholder(sc)

    text = mdtext.SHORTCODE_RE.sub(repl, text)
    return re.sub("\x00(\\d+)\x00", lambda m: escaped[int(m.group(1))], text)


def normalize(raw: str, i18n: dict[str, str], is_code: bool = False,
              stats: ShortcodeStats | None = None) -> str:
    t = render_shortcodes(raw, i18n, stats)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)  # HTML comments are not rendered
    lines = [ln.rstrip() for ln in t.split("\n")]
    if not is_code:
        lines = [_WS_RE.sub(" ", ln) for ln in lines]
    t = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip("\n")
    if not is_code:
        t = t.strip()
    return unicodedata.normalize("NFC", t)


# ------------------------------------------------------------------ ids and anchors

def slug(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"[\s_]+", "-", s).strip("-") or "x"


_CUSTOM_ID_RE = re.compile(r"\s*\{#([^}]+)\}\s*$")


def heading_anchor(text: str) -> str:
    """Hugo/goldmark 'github' auto heading id."""
    s = text.lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def sha256(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


# ------------------------------------------------------------------ parsing

BLOCK_TYPE = {
    "paragraph_open": "paragraph", "bullet_list_open": "list", "ordered_list_open": "list",
    "fence": "code_block", "code_block": "code_block", "table_open": "table",
    "html_block": "paragraph", "blockquote_open": "paragraph", "hr": "paragraph",
}
TYPE_LETTER = {"paragraph": "p", "list": "l", "code_block": "c", "table": "t"}


@dataclass
class _Block:
    start: int
    kind: str  # heading | paragraph | list | code_block | table
    level: int = 0
    heading_inline: str = ""


def _top_blocks(body: str) -> list[_Block]:
    out = []
    toks = _md.parse(body)
    for i, t in enumerate(toks):
        if t.level != 0 or t.map is None:
            continue
        if t.type == "heading_open":
            out.append(_Block(t.map[0], "heading", int(t.tag[1]), toks[i + 1].content))
        elif t.type in BLOCK_TYPE:
            out.append(_Block(t.map[0], BLOCK_TYPE[t.type]))
    return out


def parse_document(doc_id: str, text: str, snapshot_sha: str, enc, i18n: dict[str, str],
                   stats: ShortcodeStats | None = None) -> tuple[dict, list[dict]]:
    fm, body, _err = mdtext.split_front_matter(text)
    lines = body.splitlines(keepends=True)
    n = len(lines)
    title = str(fm.get("title") or fm.get("linkTitle") or doc_id.rsplit("/", 1)[-1])
    title = normalize(title, i18n)
    blocks = _top_blocks(body)

    def span(a: int, b: int) -> str:
        return "".join(lines[a:b])

    # ---- sections: preamble + one per heading
    heads = [b for b in blocks if b.kind == "heading"]
    sec_starts = [0] + [h.start for h in heads]
    sections = []  # (start, end, level, heading_text, custom_id)
    for k, s in enumerate(sec_starts):
        e = sec_starts[k + 1] if k + 1 < len(sec_starts) else n
        if k == 0:
            sections.append([s, e, 0, None, None])
        else:
            h = heads[k - 1]
            raw_h = h.heading_inline
            m = _CUSTOM_ID_RE.search(raw_h)
            custom = m.group(1).strip().lstrip("#") if m else None
            raw_h = _CUSTOM_ID_RE.sub("", raw_h)
            sections.append([s, e, h.level, normalize(raw_h, i18n), custom])
    # an empty preamble (blank lines, comments, wrapper tags) is merged into the next section
    if len(sections) > 1 and not normalize(span(sections[0][0], sections[0][1]), i18n):
        sections[1][0] = 0
        sections.pop(0)

    units: list[dict] = []
    doc_text = normalize(body, i18n, stats=stats) or title
    order = 0
    units.append(_unit(doc_id, doc_id, "document", [title], order, doc_text, body, enc, parent=None))
    stack: list[tuple[int, str, list[str]]] = []  # (level, unit_id, heading_path)
    used_paths: Counter = Counter()
    used_anchors: Counter = Counter()

    for s, e, level, htext, custom in sections:
        if level == 0:
            hpath, parent, slugpath = [title], doc_id, "_intro"
        else:
            while stack and stack[-1][0] >= level:
                stack.pop()
            parent = stack[-1][1] if stack else doc_id
            parent_path = stack[-1][2] if stack else [title]
            hpath = parent_path + [htext or ""]
            slugpath = "/".join(slug(h) for h in hpath[1:])
        used_paths[slugpath] += 1
        if used_paths[slugpath] > 1:
            slugpath += f"~{used_paths[slugpath]}"
        sec_id = f"{doc_id}#{slugpath}"
        anchor = None
        if level:
            base = custom or heading_anchor(htext or "")
            anchor = base if not used_anchors[base] else f"{base}-{used_anchors[base]}"
            used_anchors[base] += 1
            stack.append((level, sec_id, hpath))
        raw = span(s, e)
        order += 1
        sec_text = normalize(raw, i18n) or (htext or title)
        units.append(_unit(sec_id, doc_id, "section", hpath, order, sec_text, raw, enc, parent=parent,
                           extra={"heading_level": level, "anchor": anchor}))

        # ---- blocks of this section
        inner = [b for b in blocks if b.kind != "heading" and s <= b.start < e and
                 not (level and b.start == s)]
        spans = []
        for k, b in enumerate(inner):
            be = inner[k + 1].start if k + 1 < len(inner) else e
            spans.append([b.start, be, b.kind])
        merged: list[list] = []
        pending_start = None
        for a, b_, kind in spans:
            raw_b = span(a, b_)
            if _tag_only(raw_b) or not normalize(raw_b, i18n, is_code=(kind == "code_block")):
                # shortcode tags / comments alone: closers join the previous block, rest the next one
                if merged and _only_closers(raw_b):
                    merged[-1][1] = b_
                elif pending_start is None:
                    pending_start = a
                continue
            if pending_start is not None:
                a, pending_start = pending_start, None
            merged.append([a, b_, kind])
        if pending_start is not None and merged:
            merged[-1][1] = e
        for k, (a, b_, kind) in enumerate(merged, 1):
            raw_b = span(a, b_)
            order += 1
            uid = f"{sec_id}#{TYPE_LETTER[kind]}{k}"
            units.append(_unit(uid, doc_id, kind, hpath, order,
                               normalize(raw_b, i18n, is_code=(kind == "code_block"), stats=stats),
                               raw_b, enc, parent=sec_id))

    doc = {
        "doc_id": doc_id,
        "snapshot_sha": snapshot_sha,
        "title": title,
        "front_matter": _jsonable(fm),
        "content_hash": sha256(doc_text),
        "n_units": len(units),
        "n_tokens": units[0]["n_tokens"],
    }
    return doc, units


def _tag_only(raw: str) -> bool:
    """True if the text is only wrapper shortcode tags, HTML comments and whitespace.

    Placeholder shortcodes (code_sample, include, ...) stand for content and stay as blocks.
    """
    rest = mdtext.SHORTCODE_RE.sub(lambda m: "" if (m.group(2) or m.group(3) in WRAPPERS) else m.group(0), raw)
    rest = re.sub(r"<!--.*?-->", "", rest, flags=re.S)
    return not rest.strip() and "{{" in raw


def _only_closers(raw: str) -> bool:
    rest = mdtext.SHORTCODE_RE.sub(lambda m: "" if m.group(2) else m.group(0), raw)
    return not rest.strip() and "{{" in raw


def _unit(uid, doc_id, utype, hpath, order, text, raw, enc, parent, extra=None) -> dict:
    u = {
        "unit_id": uid,
        "doc_id": doc_id,
        "unit_type": utype,
        "heading_path": hpath,
        "order": order,
        "text": text,
        "raw_text": raw,
        "content_hash": sha256(text),
        "n_tokens": len(enc.encode(text, disallowed_special=())),
        "parent_id": parent,
    }
    if extra:
        u.update(extra)
    return u


def _jsonable(x):
    return json.loads(json.dumps(x, default=str, sort_keys=True))


# ------------------------------------------------------------------ i18n

def load_i18n(repo: Path, sha: str) -> dict[str, str]:
    """English UI strings ([key] other = "...") used for headings and note labels."""
    from . import gitutil
    for path in ("i18n/en.toml", "i18n/en/en.toml"):
        try:
            text = gitutil.show_file(repo, sha, path)
            break
        except RuntimeError:
            continue
    else:
        return {}
    out, key = {}, None
    for line in text.splitlines():
        m = re.match(r"^\[([^\]]+)\]", line)
        if m:
            key = m.group(1)
            continue
        m = re.match(r'^\s*other\s*=\s*"(.*)"\s*$', line)
        if m and key:
            out[key] = m.group(1)
    return out


# ------------------------------------------------------------------ driver

def write_jsonl(path: Path, rows) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    n = 0
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            n += 1
    return n


def parse_snapshot(cfg, sha: str):
    """Parse every in-scope file at `sha`. Returns (docs, units, excluded, stats)."""
    import tiktoken

    from .corpus import load_corpus

    enc = tiktoken.get_encoding(cfg["tokenizer"]["encoding"])
    # UI strings always from T0 (same rule as Phase 5), so a snapshot at any SHA normalizes like the events
    i18n = load_i18n(cfg.raw_dir("k8s"), cfg["sources"]["k8s"]["t0_sha"])
    included, excluded = load_corpus(cfg, sha)
    stats = ShortcodeStats()
    docs, units = [], []
    for doc_id in sorted(included):
        d, us = parse_document(doc_id, included[doc_id], sha, enc, i18n, stats)
        docs.append(d)
        units.extend(us)
    return docs, units, excluded, stats


def run(cfg) -> dict:
    sha = cfg["sources"]["k8s"]["t0_sha"]
    docs, units, excluded, stats = parse_snapshot(cfg, sha)
    out = cfg.path("processed") / "k8s"
    write_jsonl(out / "documents.jsonl", docs)
    write_jsonl(out / "units.jsonl", units)
    write_jsonl(cfg.path("interim") / "parse_excluded.jsonl",
                ({"doc_id": k, "reason": v} for k, v in sorted(excluded.items())))
    from .parse_report import write_parse_report
    write_parse_report(cfg, sha, docs, units, excluded, stats)
    return {"documents": len(docs), "units": len(units), "excluded": len(excluded)}
