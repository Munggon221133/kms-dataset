"""Phase 4: rule-based edges (CONTAINS, REFERENCES) and the hidden-link sets for RQ1."""

from __future__ import annotations

import hashlib
import random
import re
from collections import Counter, defaultdict

from markdown_it import MarkdownIt

from . import mdtext
from .corpus import ls_tree, read_blobs
from .explore import GLOSSARY_DIR, Resolver, build_url_index, load_redirects, static_doc_prefixes

_md = MarkdownIt("commonmark").enable("table")
LINK_FORMS_MASKABLE = {"markdown", "html"}


def edge_id(source: str, target: str, etype: str) -> str:
    return hashlib.sha256(f"{source}\x1f{target}\x1f{etype}".encode("utf-8")).hexdigest()[:32]


# ------------------------------------------------------------------ link extraction

def reference_defs(body: str) -> dict:
    env: dict = {}
    _md.parse(body, env)
    return env.get("references", {})


REF_SC_RE = re.compile(r'\{\{[<%]\s*(rel)?ref\s+"([^"]*)"\s*[>%]\}\}')


def extract_links(raw: str, refs: dict) -> list[dict]:
    """Links in a piece of markdown: markdown (incl. reference-style), HTML <a>, link shortcodes.

    `{{< ref "x" >}}` used as a link destination is swapped for a space-free marker first,
    because markdown does not accept spaces in a bare link destination.
    """
    from urllib.parse import quote, unquote

    src = REF_SC_RE.sub(lambda m: "kmsref:" + quote(m.group(2), safe=""), raw)

    def kind_href(href: str) -> tuple[str, str, str]:
        if href.startswith("kmsref:"):
            target = unquote(href[len("kmsref:"):])
            return "shortcode_ref", target, f'{{{{< ref "{target}" >}}}}'
        return mdtext.classify_href(href), href, href

    out = []
    env = {"references": dict(refs)}
    for t in _md.parse(src, env):
        if t.type != "inline" or not t.children:
            continue
        ch = t.children
        for i, c in enumerate(ch):
            if c.type == "link_open":
                text = []
                for d in ch[i + 1:]:
                    if d.type == "link_close":
                        break
                    text.append(d.content)
                kind, href, raw_link = kind_href(c.attrGet("href") or "")
                out.append({"form": "markdown", "kind": kind, "href": href,
                            "anchor_text": "".join(text), "raw_link": raw_link})
    for m in re.finditer(r"""<a\s[^>]*?href\s*=\s*["']([^"']+)["'][^>]*>(.*?)</a>""", src, re.I | re.S):
        if "{{" in m.group(1):
            continue
        kind, href, raw_link = kind_href(m.group(1))
        out.append({"form": "html", "kind": kind, "href": href,
                    "anchor_text": re.sub(r"<[^>]+>", "", m.group(2)), "raw_link": raw_link})
    for sc in mdtext.find_shortcodes(raw):
        if sc.closing:
            continue
        if sc.name in ("glossary_tooltip", "glossary_definition"):
            out.append({"form": "shortcode", "kind": f"shortcode_{sc.name}", "href": sc.params.get("term_id", ""),
                        "anchor_text": sc.params.get("text", sc.params.get("term_id", "")), "raw_link": sc.raw})
        elif sc.name == "api-reference":
            out.append({"form": "shortcode", "kind": "shortcode_api-reference", "href": sc.params.get("page", ""),
                        "anchor_text": sc.params.get("text", ""), "raw_link": sc.raw})
        elif sc.name == "link":
            u = sc.params.get("url", "")
            out.append({"form": "shortcode", "kind": mdtext.classify_href(u), "href": u,
                        "anchor_text": sc.params.get("text", ""), "raw_link": sc.raw})
    return out


def _unquote(s: str) -> str:
    from urllib.parse import unquote
    return unquote(s)


# ------------------------------------------------------------------ edges

def build_edges(cfg, sha: str, docs: list[dict], units: list[dict]):
    """Return (edges, unresolved, link_stats)."""
    repo = cfg.raw_dir("k8s")
    root = cfg["explore"]["docs_root"]
    in_scope = {d["doc_id"] for d in docs}
    all_md = [p for p in ls_tree(repo, sha, root) if p.endswith(".md")]
    texts = read_blobs(repo, sha, all_md)
    fms = {p: mdtext.split_front_matter(t)[0] for p, t in texts.items()}
    url_idx, _ = build_url_index(fms)
    glossary = {}
    for p in all_md:
        if p.startswith(GLOSSARY_DIR):
            glossary[p[len(GLOSSARY_DIR):-3].lower()] = p
            if isinstance(fms[p].get("id"), str):
                glossary.setdefault(fms[p]["id"].lower(), p)
    resolver = Resolver(url_idx, load_redirects(repo, sha), static_doc_prefixes(repo, sha), glossary)

    anchors: dict[str, dict[str, str]] = defaultdict(dict)  # doc_id -> anchor -> section unit_id
    by_doc: dict[str, list[dict]] = defaultdict(list)
    for u in units:
        by_doc[u["doc_id"]].append(u)
        if u["unit_type"] == "section" and u.get("anchor"):
            anchors[u["doc_id"]].setdefault(u["anchor"].lower(), u["unit_id"])

    edges: dict[str, dict] = {}
    unresolved: list[dict] = []
    stats: Counter = Counter()

    for u in units:  # CONTAINS: parent -> child
        if u.get("parent_id"):
            eid = edge_id(u["parent_id"], u["unit_id"], "CONTAINS")
            edges[eid] = {"edge_id": eid, "source": u["parent_id"], "target": u["unit_id"],
                          "edge_type": "CONTAINS", "cross_document": False, "evidence": {}}

    for doc_id in sorted(by_doc):
        us = sorted(by_doc[doc_id], key=lambda x: x["order"])
        body = mdtext.split_front_matter(texts[doc_id])[1]
        refs = reference_defs(body)
        page_url = mdtext.doc_url(doc_id)
        # link holders: every block, plus each section's heading part (text before its first block)
        holders = []
        for s in (x for x in us if x["unit_type"] == "section"):
            blocks = [b for b in us if b.get("parent_id") == s["unit_id"] and b["unit_type"] not in ("section", "document")]
            head = s["raw_text"]
            if blocks:
                head = head[:head.find(blocks[0]["raw_text"])]
            holders.append((s, head))
            holders.extend((b, b["raw_text"]) for b in blocks)
        for unit, raw in holders:
            for ln in extract_links(raw, refs):
                stats[f"form:{ln['form']}"] += 1
                target_doc, method = resolver.resolve(ln["kind"], ln["href"], doc_id)
                stats[f"method:{method}"] += 1
                if method in ("external", "static_generated"):
                    continue
                if target_doc is None:
                    unresolved.append({"doc_id": doc_id, "unit_id": unit["unit_id"], "href": ln["href"],
                                       "form": ln["form"], "kind": ln["kind"], "reason": "no_matching_file"})
                    continue
                if target_doc not in in_scope:
                    stats["target_out_of_scope"] += 1
                    continue
                anchor = _anchor_of(ln)
                target, anchor_ok = target_doc, None
                if anchor:
                    sec = anchors[target_doc].get(anchor.lower())
                    anchor_ok = sec is not None
                    if sec:
                        target = sec
                    stats["anchor_resolved" if anchor_ok else "anchor_unresolved"] += 1
                cross = target_doc != doc_id
                if not cross and target == doc_id:
                    stats["self_link_to_own_document"] += 1
                stats["edge_link_cross" if cross else "edge_link_same_doc"] += 1
                eid = edge_id(unit["unit_id"], target, "REFERENCES")
                if eid in edges:
                    edges[eid]["evidence"]["n_occurrences"] += 1
                    continue
                ev = {"anchor_text": ln["anchor_text"], "raw_link": ln["raw_link"], "link_form": ln["form"],
                      "link_kind": ln["kind"], "resolution": method, "n_occurrences": 1}
                if anchor:
                    ev["anchor"] = anchor
                    ev["anchor_resolved"] = anchor_ok
                edges[eid] = {"edge_id": eid, "source": unit["unit_id"], "target": target,
                              "edge_type": "REFERENCES", "cross_document": cross, "evidence": ev}
    ordered = sorted(edges.values(), key=lambda e: (e["edge_type"], e["source"], e["target"]))
    return ordered, unresolved, stats


def _anchor_of(ln: dict) -> str | None:
    if ln["kind"].startswith("shortcode_glossary") or ln["kind"] == "shortcode_api-reference":
        return None
    href = ln["href"]
    return href.split("#", 1)[1] if "#" in href and href.split("#", 1)[1] else None


# ------------------------------------------------------------------ link masks

def split_of(doc_id: str, seed: int, dev_fraction: float) -> str:
    h = int(hashlib.sha256(f"{seed}:{doc_id}".encode()).hexdigest()[:8], 16) / 0xFFFFFFFF
    return "dev" if h < dev_fraction else "test"


def _remove_link(text: str, raw_link: str, anchor_text: str, replacement: str | None) -> tuple[str, int]:
    """Remove links whose href is raw_link from unit text, keeping the anchor (or a neutral word)."""
    href = re.escape(raw_link)
    n = 0

    def md(m):
        nonlocal n
        n += 1
        return replacement if replacement is not None else m.group(1)

    text = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(\s*" + href + r"(?:\s+\"[^\"]*\")?\s*\)", md, text)
    text = re.sub(r"<a\s[^>]*?href\s*=\s*[\"']" + href + r"[\"'][^>]*>(.*?)</a>", md, text, flags=re.I | re.S)
    return text, n


def build_masks(cfg, edges: list[dict], units: list[dict]):
    """Return (masks_with_anchor, masks_without_anchor, stats)."""
    seed = cfg.seed
    rate = cfg["link_masks"]["mask_rate"]
    neutral = cfg["link_masks"]["neutral_phrase"]
    dev_fraction = cfg["splits"]["dev_fraction"]
    root = cfg["explore"]["docs_root"]
    umap = {u["unit_id"]: u for u in units}

    def rendered_href(e):
        # unit text renders {{< ref "x" >}} to x, so match on the rendered form
        raw = e["evidence"]["raw_link"]
        m = REF_SC_RE.search(raw)
        return m.group(2) if m else raw

    cands = []
    skipped = Counter()
    for e in edges:
        if e["edge_type"] != "REFERENCES" or not e["cross_document"]:
            continue
        if e["evidence"]["link_form"] not in LINK_FORMS_MASKABLE:
            skipped["form_not_maskable"] += 1
            continue
        u = umap[e["source"]]
        if _remove_link(u["text"], rendered_href(e), "", None)[1] == 0:
            skipped["link_not_found_in_text"] += 1
            continue
        cands.append(e)

    out_total = Counter(umap[e["source"]]["doc_id"] for e in cands)
    by_folder = defaultdict(list)
    for e in cands:
        by_folder[umap[e["source"]]["doc_id"][len(root):].split("/", 1)[0]].append(e)

    rng = random.Random(seed)
    chosen = []
    masked_per_doc = Counter()
    for folder in sorted(by_folder):
        pool = sorted(by_folder[folder], key=lambda e: e["edge_id"])
        rng.shuffle(pool)
        quota = round(rate * len(pool))
        for e in pool:
            if quota == 0:
                break
            d = umap[e["source"]]["doc_id"]
            if masked_per_doc[d] + 1 >= out_total[d]:  # keep at least one outgoing link per document
                continue
            masked_per_doc[d] += 1
            chosen.append(e)
            quota -= 1

    # mask all chosen links of a unit together, so every record shows the same corpus view
    by_unit = defaultdict(list)
    for e in chosen:
        by_unit[e["source"]].append(e)

    def masked(unit_id, replacement):
        t = umap[unit_id]["text"]
        for e in sorted(by_unit[unit_id], key=lambda e: e["edge_id"]):
            t, _ = _remove_link(t, rendered_href(e), e["evidence"]["anchor_text"],
                                neutral if replacement else None)
        return t

    def ancestors(unit_id):
        out, cur = [], umap[unit_id].get("parent_id")
        while cur:
            out.append(cur)
            cur = umap[cur].get("parent_id")
        return out

    A, B = [], []
    for e in sorted(chosen, key=lambda e: e["edge_id"]):
        d = umap[e["source"]]["doc_id"]
        base = {
            "mask_id": hashlib.sha256(f"{seed}:{e['edge_id']}".encode()).hexdigest()[:24],
            "edge_id": e["edge_id"],
            "source_unit_id": e["source"],
            "target": e["target"],
            "split": split_of(d, seed, dev_fraction),
            "source_doc_id": d,
            "raw_link": e["evidence"]["raw_link"],
            "rendered_href": rendered_href(e),
            "anchor_text": e["evidence"]["anchor_text"],
            "ancestor_unit_ids": ancestors(e["source"]),
            "seed": seed,
        }
        A.append({**base, "masked_text": masked(e["source"], False)})
        B.append({**base, "masked_text": masked(e["source"], True), "variant": "no_anchor"})
    stats = {"candidates": len(cands), "chosen": len(chosen), "skipped": dict(skipped),
             "docs_with_masks": len(masked_per_doc), "by_folder": {k: len(v) for k, v in by_folder.items()}}
    return A, B, stats


def apply_masks(units: list[dict], masks: list[dict], neutral: str | None = None) -> list[dict]:
    """Return a copy of units where every masked link is removed from its unit and all ancestors.

    Experiments must build their graph from this view, otherwise the hidden link is still visible
    in the section and document text.
    """
    out = {u["unit_id"]: dict(u) for u in units}
    for m in masks:
        for uid in [m["source_unit_id"], *m["ancestor_unit_ids"]]:
            t, _ = _remove_link(out[uid]["text"], m["rendered_href"], m["anchor_text"], neutral)
            out[uid]["text"] = t
    return list(out.values())
