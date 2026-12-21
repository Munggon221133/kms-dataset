"""LLM pre-annotation: label every candidate of a phase with an LLM, using the human guideline.

Run from the kms-dataset root. Any OpenAI-compatible chat completions endpoint works
(OpenAI, Gemini's OpenAI endpoint, OpenRouter, vLLM, Ollama ...). The key is read from the
environment, never from a file in the repository:
    export LLM_API_KEY=...            # not needed for a local server
    python kubernetes/eval/rq1_second_tier/tools/llm_annotate.py --phase pilot \
        --model <model id> --base-url https://api.openai.com/v1

Output: annotation/llm_judgments/<phase>_<model>.jsonl, the judgments.jsonl schema with
annotator_id "LLM:<model>", plus prompt_version and the raw answer. Kept apart from
annotation/judgments/ so it never enters human agreement or gold. Re-running skips units
already answered (resume). Use a model from a different family than the system under test
and than the generator of the synthetic documents (mostly Claude).
"""
import argparse, concurrent.futures as cf, json, os, re, sys, threading, time, urllib.request, urllib.error

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import ROOT  # noqa: E402
from build_annotation_tool import load_phase  # noqa: E402

PROMPT = ROOT + "prompts/llm_annotator_v1.md"
PROMPT_VERSION = "llm_annotator_v1"
LABELS = {"must_update", "should_review", "not_affected", "cannot_judge"}
KINDS = {"derived_claim", "example_instance", "procedure_step", "precondition", "quantitative", "alias_reference"}
MAX_DIFF, MAX_CTX, MAX_UNIT = 4000, 800, 6000

def load_prompt():
    t = open(PROMPT, encoding="utf-8").read()
    sys_part = t.split("<!-- system -->", 1)[1].split("<!-- user -->", 1)[0].strip()
    user_part = t.split("<!-- user -->", 1)[1].strip()
    return sys_part, user_part

def fill(tpl, values):
    for k, v in values.items():  # plain replace: unit text may contain braces
        tpl = tpl.replace("{" + k + "}", v if v else "(none)")
    return tpl

def call(base_url, model, key, system, user, temperature, timeout=120):
    body = {"model": model, "temperature": temperature,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "response_format": {"type": "json_object"}}
    req = urllib.request.Request(base_url.rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", **({"Authorization": "Bearer " + key} if key else {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        j = json.loads(r.read())
    return j["choices"][0]["message"]["content"], j.get("usage", {})

def parse(text, unit_text):
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise ValueError("no JSON object")
    j = json.loads(m.group(0))
    lab = j.get("label")
    if lab not in LABELS:
        raise ValueError("bad label %r" % lab)
    tier = j.get("tier") if lab == "must_update" else None
    if lab == "must_update" and tier not in ("T1", "T2"):
        raise ValueError("must_update without tier")
    kind = j.get("dependency_kind") if tier == "T2" else None
    if tier == "T2" and kind not in KINDS:
        raise ValueError("T2 without a valid dependency_kind")
    span = (j.get("evidence_span") or "").strip()
    conf = j.get("confidence")
    conf = int(conf) if str(conf).isdigit() and 1 <= int(conf) <= 5 else None
    return {"label": lab, "tier": tier, "dependency_kind": kind, "evidence_span": span,
            "evidence_in_unit": bool(span) and span in unit_text, "rationale": (j.get("rationale") or "").strip(),
            "confidence": conf}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", choices=["practice", "pilot", "main"], required=True)
    ap.add_argument("--model", required=True)
    ap.add_argument("--base-url", required=True)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0, help="only the first N candidates (for a trial run)")
    a = ap.parse_args()
    key = os.environ.get("LLM_API_KEY", "")
    system, user_tpl = load_prompt()
    facts, _, pool_version = load_phase(a.phase)
    tag = re.sub(r"[^A-Za-z0-9._-]+", "_", a.model)
    os.makedirs(ROOT + "annotation/llm_judgments", exist_ok=True)
    out_path = ROOT + f"annotation/llm_judgments/{a.phase}_{tag}.jsonl"
    done = set()
    if os.path.exists(out_path):
        for l in open(out_path, encoding="utf-8"):
            if l.strip():
                j = json.loads(l)
                done.add((j["fact_id"], j["unit_id"]))
    jobs = [(f, it) for f in facts for it in f["items"] if (f["fact_id"], it["unit_id"]) not in done]
    if a.limit:
        jobs = jobs[: a.limit]
    print(f"{len(done)} already answered, {len(jobs)} to go -> {out_path}")
    lock = threading.Lock()
    out = open(out_path, "a", encoding="utf-8", newline="\n")
    stats = {"ok": 0, "failed": 0, "tokens": 0}

    def work(job):
        f, it = job
        user = fill(user_tpl, {"statement": f["statement"], "old_value": f["old_value"], "new_value": f["new_value"],
                               "diff": f["diff"][:MAX_DIFF], "doc": it["doc"], "path": it["path"], "type": it["type"],
                               "prev": it["prev"][-MAX_CTX:], "text": it["text"][:MAX_UNIT], "next": it["next"][:MAX_CTX]})
        err = None
        for attempt in range(3):
            t0 = time.time()
            try:
                raw, usage = call(a.base_url, a.model, key, system, user, a.temperature)
                r = parse(raw, it["text"])
                row = {"fact_id": f["fact_id"], "unit_id": it["unit_id"], "annotator_id": "LLM:" + a.model, **r,
                       "via_unit_ids": [], "time_spent_s": round(time.time() - t0, 2), "added_by_search": False,
                       "phase": a.phase, "pool_version": pool_version, "guideline_version": "0.1",
                       "prompt_version": PROMPT_VERSION, "temperature": a.temperature, "raw_answer": raw,
                       "usage": usage, "annotated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
                with lock:
                    out.write(json.dumps(row, ensure_ascii=False) + "\n")
                    out.flush()
                    stats["ok"] += 1
                    stats["tokens"] += int(usage.get("total_tokens") or 0)
                return
            except (urllib.error.URLError, ValueError, KeyError, json.JSONDecodeError, TimeoutError) as e:
                err = e
                time.sleep(2 ** attempt)
        with lock:
            stats["failed"] += 1
            print("failed", f["fact_id"], it["unit_id"], repr(err)[:200])

    with cf.ThreadPoolExecutor(a.workers) as ex:
        for k, _ in enumerate(ex.map(work, jobs), 1):
            if k % 50 == 0:
                print(k, "/", len(jobs), stats)
    out.close()
    print("done", stats, "- failed units are retried on the next run")

if __name__ == "__main__":
    main()
