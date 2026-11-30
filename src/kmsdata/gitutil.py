"""Thin wrappers around the git CLI. All output is decoded as UTF-8."""

from __future__ import annotations

import subprocess
from pathlib import Path


def git(repo: Path, *args: str, check: bool = True) -> str:
    res = subprocess.run(
        ["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
        capture_output=True,
        check=False,
    )
    if check and res.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed: {res.stderr.decode('utf-8', 'replace')}")
    return res.stdout.decode("utf-8", "replace")


def clone(url: str, dest: Path, no_checkout: bool = False) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["git", "clone", url, str(dest)]
    if no_checkout:
        cmd.insert(2, "--no-checkout")
    subprocess.run(cmd, check=True)


def head_sha(repo: Path, ref: str = "HEAD") -> str:
    return git(repo, "rev-parse", ref).strip()


def ls_files(repo: Path, sha: str, prefix: str) -> list[str]:
    out = git(repo, "ls-tree", "-r", "--name-only", sha, "--", prefix)
    return [line for line in out.splitlines() if line]


def show_file(repo: Path, sha: str, path: str) -> str:
    return git(repo, "show", f"{sha}:{path}")
