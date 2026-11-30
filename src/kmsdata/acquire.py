"""Phase 1: fetch raw data, pin versions, write data/raw/MANIFEST.json.

Git sources are pinned by commit SHA (content-addressed), so the manifest
records the SHA instead of hashing every file in the clone. Downloaded files
are recorded with sha256 and size.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import requests

from . import gitutil
from .config import Config

LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING", "README.md", "README")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _file_entries(root: Path) -> list[dict]:
    entries = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and ".cache" not in p.parts:
            entries.append({
                "path": p.relative_to(root).as_posix(),
                "bytes": p.stat().st_size,
                "sha256": _sha256(p),
            })
    return entries


def acquire_git(cfg: Config, name: str, no_checkout: bool) -> dict:
    src = cfg["sources"][name]
    dest = cfg.raw_dir(name)
    if not (dest / ".git").exists():
        gitutil.clone(src["repo_url"], dest, no_checkout=no_checkout)
    sha = gitutil.head_sha(dest)
    return {"kind": "git", "url": src["repo_url"], "head_sha": sha, "retrieved": _now()}


def acquire_hf(cfg: Config, name: str) -> dict:
    from huggingface_hub import HfApi, snapshot_download

    src = cfg["sources"][name]
    dest = cfg.raw_dir(name)
    info = HfApi().dataset_info(src["hf_repo"])
    snapshot_download(repo_id=src["hf_repo"], repo_type="dataset",
                      revision=info.sha, local_dir=str(dest))
    return {"kind": "huggingface", "repo": src["hf_repo"], "revision": info.sha,
            "retrieved": _now(), "files": _file_entries(dest)}


def acquire_zenodo(cfg: Config, name: str) -> dict:
    src = cfg["sources"][name]
    dest = cfg.raw_dir(name)
    dest.mkdir(parents=True, exist_ok=True)
    rec = requests.get(f"https://zenodo.org/api/records/{src['zenodo_record']}", timeout=60)
    rec.raise_for_status()
    meta = rec.json()
    (dest / "zenodo_record.json").write_text(json.dumps(meta, indent=2), encoding="utf-8", newline="\n")
    for f in meta.get("files", []):
        target = dest / f["key"]
        expected = f.get("checksum", "")  # "md5:<hex>"
        if not target.exists():
            with requests.get(f["links"]["self"], stream=True, timeout=600) as r:
                r.raise_for_status()
                with target.open("wb") as out:
                    for chunk in r.iter_content(1 << 20):
                        out.write(chunk)
        if expected.startswith("md5:"):
            md5 = hashlib.md5(target.read_bytes()).hexdigest()
            if md5 != expected[4:]:
                raise RuntimeError(f"checksum mismatch for {target}")
    return {"kind": "zenodo", "record": src["zenodo_record"],
            "doi": meta.get("doi"), "license": (meta.get("metadata", {}).get("license") or {}),
            "retrieved": _now(), "files": _file_entries(dest)}


def find_license_files(root: Path, max_depth: int = 2) -> list[str]:
    hits = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if ".git" in rel.parts or len(rel.parts) > max_depth:
            continue
        if p.is_file() and p.name.upper().startswith(("LICENSE", "COPYING", "README")):
            hits.append(rel.as_posix())
    return hits


def run(cfg: Config, only: list[str] | None = None) -> dict:
    manifest_path = cfg.path("raw") / "MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    steps = {
        "k8s": lambda: acquire_git(cfg, "k8s", no_checkout=True),
        "erase": lambda: acquire_git(cfg, "erase", no_checkout=False),
        "wikicontradict": lambda: acquire_hf(cfg, "wikicontradict"),
        "text2kgbench": lambda: acquire_zenodo(cfg, "text2kgbench"),
    }
    errors = {}
    for name, fn in steps.items():
        if only and name not in only:
            continue
        try:
            manifest[name] = fn()
        except Exception as e:  # noqa: BLE001 - Phase 1 must report, not hide, failures
            errors[name] = repr(e)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")

    lock = cfg.read_lock()
    for name, entry in manifest.items():
        lock[name] = {k: v for k, v in entry.items() if k != "files"}
    cfg.write_lock(lock)
    return {"manifest": str(manifest_path), "errors": errors}
