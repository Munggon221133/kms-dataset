"""Phase 7 LLM plumbing: budget ledger, Batch API submit/collect, dry runs.

Rules from the plan:
- LLM calls happen only in Phase 7.2–7.4.
- The API key comes from the environment (the SDK resolves ANTHROPIC_API_KEY / ANTHROPIC_AUTH_TOKEN /
  an `ant auth login` profile). It is never read, printed, logged or stored by this module.
- Every request and its usage is logged to data/interim/llm/ledger.jsonl; a batch is refused if its
  worst case would exceed the remaining budget.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import tiktoken


class BudgetExceeded(RuntimeError):
    pass


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Ledger:
    def __init__(self, cfg):
        self.cfg = cfg
        self.dir = cfg.path("interim") / "llm"
        self.dir.mkdir(parents=True, exist_ok=True)
        self.path = self.dir / "ledger.jsonl"

    def rows(self) -> list[dict]:
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.open(encoding="utf-8")]

    def append(self, row: dict) -> None:
        with self.path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def price(self, model: str, input_tokens: int, output_tokens: int, batch: bool) -> float:
        p = self.cfg["llm"]["prices"][model]
        cost = (input_tokens * p["input"] + output_tokens * p["output"]) / 1e6
        return cost * (self.cfg["llm"]["batch_discount"] if batch else 1.0)

    def spent(self) -> float:
        return sum(r.get("cost_usd", 0.0) for r in self.rows() if r.get("kind") == "usage")

    def reserved(self) -> float:
        """Worst-case cost of batches submitted but not yet collected."""
        done = {r["batch_id"] for r in self.rows() if r.get("kind") == "collected"}
        return sum(r["worst_case_usd"] for r in self.rows() if r.get("kind") == "submitted" and r["batch_id"] not in done)

    def remaining(self) -> float:
        return self.cfg["llm"]["budget_usd"] - self.spent() - self.reserved()


# ------------------------------------------------------------------ estimation

_enc = None


def approx_tokens(text: str) -> int:
    """Local approximation (tiktoken o200k). Claude's tokenizer differs; used only for budgeting."""
    global _enc
    _enc = _enc or tiktoken.get_encoding("o200k_base")
    return len(_enc.encode(text, disallowed_special=()))


def request_input_text(params: dict) -> str:
    parts = [params.get("system", "") if isinstance(params.get("system"), str) else json.dumps(params.get("system", ""))]
    for m in params["messages"]:
        parts.append(m["content"] if isinstance(m["content"], str) else json.dumps(m["content"]))
    fmt = params.get("output_config", {}).get("format")
    if fmt:
        parts.append(json.dumps(fmt))
    return "\n".join(parts)


def estimate(cfg, requests: list[dict], expected_output: int) -> dict:
    """requests: [{"custom_id", "params"}]. Input is approximated with tiktoken plus a 25% margin
    for tokenizer differences; worst case assumes every request uses its full max_tokens."""
    led = Ledger(cfg)
    batch = cfg["llm"]["use_batch_api"]
    model = requests[0]["params"]["model"]
    inp = int(sum(approx_tokens(request_input_text(r["params"])) for r in requests) * 1.25)
    worst_out = sum(r["params"]["max_tokens"] for r in requests)
    exp_out = expected_output * len(requests)
    return {
        "requests": len(requests), "model": model, "batch_api": batch,
        "input_tokens_est": inp, "output_tokens_expected": exp_out, "output_tokens_worst": worst_out,
        "cost_expected_usd": round(led.price(model, inp, exp_out, batch), 2),
        "cost_worst_usd": round(led.price(model, inp, worst_out, batch), 2),
        "budget_usd": cfg["llm"]["budget_usd"], "spent_usd": round(led.spent(), 4),
        "reserved_usd": round(led.reserved(), 4), "remaining_usd": round(led.remaining(), 2),
    }


# ------------------------------------------------------------------ batch submit / collect

def client():
    import anthropic

    return anthropic.Anthropic()  # credentials resolved by the SDK from the environment


def submit_batch(cfg, step: str, requests: list[dict], expected_output: int) -> dict:
    led = Ledger(cfg)
    est = estimate(cfg, requests, expected_output)
    if est["cost_worst_usd"] > led.remaining():
        raise BudgetExceeded(f"{step}: worst case ${est['cost_worst_usd']} exceeds remaining ${est['remaining_usd']}")
    (led.dir / f"{step}.requests.jsonl").write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in requests), encoding="utf-8")
    b = client().messages.batches.create(requests=requests)
    row = {"kind": "submitted", "step": step, "batch_id": b.id, "time": _now(), "n": len(requests),
           "model": est["model"], "worst_case_usd": est["cost_worst_usd"], "expected_usd": est["cost_expected_usd"]}
    led.append(row)
    return row


def batch_status(batch_id: str) -> dict:
    b = client().messages.batches.retrieve(batch_id)
    rc = b.request_counts
    return {"batch_id": batch_id, "status": b.processing_status, "processing": rc.processing,
            "succeeded": rc.succeeded, "errored": rc.errored, "canceled": rc.canceled, "expired": rc.expired}


def collect_batch(cfg, step: str, batch_id: str) -> Path:
    """Write every result (text + usage + stop_reason) to data/interim/llm/<step>.results.jsonl."""
    led = Ledger(cfg)
    out = led.dir / f"{step}.results.jsonl"
    model_cost = 0.0
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for r in client().messages.batches.results(batch_id):
            row = {"custom_id": r.custom_id, "type": r.result.type}
            if r.result.type == "succeeded":
                m = r.result.message
                row.update({
                    "model": m.model, "stop_reason": m.stop_reason,
                    "text": next((b.text for b in m.content if b.type == "text"), ""),
                    "input_tokens": m.usage.input_tokens, "output_tokens": m.usage.output_tokens,
                })
                c = led.price(m.model if m.model in cfg["llm"]["prices"] else cfg["llm"]["generator_model"],
                              m.usage.input_tokens, m.usage.output_tokens, True)
                row["cost_usd"] = c
                model_cost += c
            elif r.result.type == "errored":
                row["error"] = str(getattr(r.result.error, "type", "error"))
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    led.append({"kind": "usage", "step": step, "batch_id": batch_id, "time": _now(), "cost_usd": model_cost})
    led.append({"kind": "collected", "step": step, "batch_id": batch_id, "time": _now()})
    return out


def run_sync(cfg, step: str, requests: list[dict], expected_output: int) -> Path:
    """Small runs (pilots) through the standard Messages API, same ledger and output format."""
    led = Ledger(cfg)
    est = estimate(cfg, requests, expected_output)
    worst = led.price(est["model"], est["input_tokens_est"], est["output_tokens_worst"], False)
    if worst > led.remaining():
        raise BudgetExceeded(f"{step}: worst case ${worst:.2f} exceeds remaining ${led.remaining():.2f}")
    c = client()
    out = led.dir / f"{step}.results.jsonl"
    total = 0.0
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for r in requests:
            m = c.messages.create(**r["params"])
            cost = led.price(r["params"]["model"], m.usage.input_tokens, m.usage.output_tokens, False)
            total += cost
            f.write(json.dumps({"custom_id": r["custom_id"], "type": "succeeded", "model": m.model,
                                "stop_reason": m.stop_reason,
                                "text": next((b.text for b in m.content if b.type == "text"), ""),
                                "input_tokens": m.usage.input_tokens, "output_tokens": m.usage.output_tokens,
                                "cost_usd": cost}, ensure_ascii=False) + "\n")
    led.append({"kind": "usage", "step": step, "batch_id": None, "time": _now(), "cost_usd": total, "sync": True})
    return out
