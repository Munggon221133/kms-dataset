"""Load config/default.yaml and resolve paths relative to the project root."""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = PROJECT_ROOT / "config" / "default.yaml"


class Config(dict):
    """Plain dict with path helpers."""

    def path(self, key: str) -> Path:
        return PROJECT_ROOT / self["paths"][key]

    def raw_dir(self, source: str) -> Path:
        return self.path("raw") / self["sources"][source]["dir"]

    @property
    def seed(self) -> int:
        return int(self["seed"])

    def read_lock(self) -> dict[str, Any]:
        p = self.path("sources_lock")
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}

    def write_lock(self, lock: dict[str, Any]) -> None:
        p = self.path("sources_lock")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


@lru_cache(maxsize=4)
def load_config(path: str | None = None) -> Config:
    p = Path(path) if path else DEFAULT_CONFIG
    return Config(yaml.safe_load(p.read_text(encoding="utf-8")))
