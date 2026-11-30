"""Small helpers for the markdown reports."""

from __future__ import annotations

import statistics


def pct(x: float) -> str:
    return f"{100 * x:.1f}%"


def table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return "\n".join(out)


def quantiles(xs: list[int]) -> list:
    xs = sorted(xs)
    q = lambda f: xs[min(len(xs) - 1, int(f * len(xs)))]  # noqa: E731
    return [len(xs), xs[0], q(0.25), q(0.5), q(0.75), q(0.95), xs[-1], round(statistics.mean(xs), 1)]
