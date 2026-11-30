"""Corpus access at a given SHA: list files, read blobs, apply the scope rules."""

from __future__ import annotations

import subprocess
from pathlib import Path

from . import mdtext
from .config import Config


def ls_tree(repo: Path, sha: str, prefix: str) -> list[str]:
    out = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", "ls-tree", "-r",
                          "--name-only", sha, "--", prefix], capture_output=True, check=True)
    return [line for line in out.stdout.decode("utf-8").splitlines() if line]


def read_blobs(repo: Path, sha: str, paths: list[str]) -> dict[str, str]:
    """Read many files at one SHA with a single `git cat-file --batch` process."""
    if not paths:
        return {}
    proc = subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    out, _ = proc.communicate("".join(f"{sha}:{p}\n" for p in paths).encode("utf-8"))
    res, pos = {}, 0
    for p in paths:
        nl = out.index(b"\n", pos)
        header = out[pos:nl].split()
        pos = nl + 1
        if header[-1] == b"missing":
            continue
        size = int(header[2])
        # newline="" semantics: normalise CRLF so line spans are stable across platforms
        res[p] = out[pos:pos + size].decode("utf-8", "replace").replace("\r\n", "\n")
        pos += size + 1
    return res


def scope_reason(doc_id: str, front_matter: dict, cfg: Config) -> str | None:
    """None if the file is in scope, else a short reason string."""
    src = cfg["sources"]["k8s"]
    root = cfg["explore"]["docs_root"]
    if not doc_id.startswith(root):
        return "outside_docs_root"
    if not doc_id.endswith(".md"):
        return "not_markdown"
    rel = doc_id[len(root):]
    for d in src["scope_exclude_dirs"]:
        if rel.startswith(d):
            return f"excluded_dir:{d}"
    if rel in src["scope_exclude_files"]:
        return f"excluded_file:{rel}"
    for k in src["scope_exclude_front_matter_true"]:
        if front_matter.get(k) is True:
            return f"front_matter:{k}"
    if rel.rsplit("/", 1)[-1].upper().startswith("README"):
        return "readme"
    return None


def load_corpus(cfg: Config, sha: str) -> tuple[dict[str, str], dict[str, str]]:
    """Return ({doc_id: text} for in-scope files, {doc_id: reason} for excluded ones)."""
    repo = cfg.raw_dir("k8s")
    paths = ls_tree(repo, sha, cfg["explore"]["docs_root"])
    md = [p for p in paths if p.endswith(".md")]
    texts = read_blobs(repo, sha, md)
    included, excluded = {}, {}
    for p in paths:
        if p not in texts:
            excluded[p] = "not_markdown"
            continue
        fm, _body, _err = mdtext.split_front_matter(texts[p])
        reason = scope_reason(p, fm, cfg)
        if reason:
            excluded[p] = reason
        else:
            included[p] = texts[p]
    return included, excluded
