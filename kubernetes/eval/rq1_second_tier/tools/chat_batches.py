"""LLM pre-annotation through a chat window (no API): export one text file per fact, then import
the answers that the chat model gives back.

Export (run from the kms-dataset root):
    python kubernetes/eval/rq1_second_tier/tools/chat_batches.py export --phase pilot
  -> annotation/chat_batches/<phase>/NN_<fact_id>.md. Paste one file per new chat.
     The first export fills annotation/chat_batches/<phase>/. Later exports (after a pool change)
     go to annotation/chat_batches/<phase>/extra_N/ and hold only units that are in no earlier
     batch and not yet answered, so files already pasted into a chat stay valid.
Import:
    save each chat answer as annotation/chat_batches/<phase>/answers/NN_<fact_id>.txt, then
    python kubernetes/eval/rq1_second_tier/tools/chat_batches.py import --phase pilot --model "<model name>"
  -> annotation/llm_judgments/<phase>_chat_<model>.jsonl (same schema as llm_annotate.py)
"""
import argparse, glob, json, os, re, sys, time

sys.path.insert(0, os.path.dirname(__file__))
from build_pool import ROOT  # noqa: E402
from build_annotation_tool import load_phase  # noqa: E402
from llm_annotate import load_prompt, parse, PROMPT_VERSION  # noqa: E402

MAX_DIFF, MAX_CTX, MAX_UNIT = 4000, 400, 4000

INSTR = """You will label {n} candidate units for the fact below, one at a time, following the
instructions above. Judge each unit on its own.

Answer with exactly {n} lines of JSON Lines and nothing else, one line per unit, in order:
{{"n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "evidence_span": "...", "rationale": "...", "confidence": 1-5}}
"""

def out_name(phase, model):
    return ROOT + f"annotation/llm_judgments/{phase}_chat_{re.sub(r'[^A-Za-z0-9._-]+', '_', model)}.jsonl"

def export(a):
    system, _ = load_prompt()
    system = system.split("Answer with one JSON object")[0].strip()
    facts, _, _ = load_phase(a.phase)
    done = set()
    for p in glob.glob(ROOT + f"annotation/llm_judgments/{a.phase}_chat_*.jsonl"):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                j = json.loads(l)
                done.add((j["fact_id"], j["unit_id"]))
    base = ROOT + f"annotation/chat_batches/{a.phase}/"
    sets = batch_sets(a.phase)
    for sd in sets:
        for m in json.load(open(sd + "manifest.json", encoding="utf-8")).values():
            done |= {(m["fact_id"], u) for u in m["unit_ids"]}
    d = base if not sets else base + f"extra_{len(sets)}/"
    manifest, total = {}, 0
    for k, f in enumerate(facts, 1):
        items = [it for it in f["items"] if (f["fact_id"], it["unit_id"]) not in done]
        if not items:
            continue
        name = f"{k:02d}_{f['fact_id']}"
        lines = [system, "", "=" * 60, INSTR.format(n=len(items)), "FACT",
                 f"Statement: {f['statement']}", f"Old value: {f['old_value']}", f"New value: {f['new_value']}", ""]
        if f["diff"]:
            lines += ["EDITED PAGE (unified diff)", "```diff", f["diff"][:MAX_DIFF], "```", ""]
        for n, it in enumerate(items, 1):
            lines += [f"----- UNIT {n} -----", f"Page: {it['doc']}", f"Section: {it['path']}", f"Type: {it['type']}"]
            if it["prev"]:
                lines += ["Context before:", it["prev"][-MAX_CTX:]]
            lines += ["UNIT TEXT:", "<<<", it["text"][:MAX_UNIT], ">>>"]
            if it["next"]:
                lines += ["Context after:", it["next"][:MAX_CTX]]
            lines.append("")
        lines.append(f"Now answer with {len(items)} JSON lines, n = 1..{len(items)}.")
        os.makedirs(d, exist_ok=True)
        open(d + name + ".md", "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        manifest[name] = {"fact_id": f["fact_id"], "unit_ids": [it["unit_id"] for it in items]}
        total += len(items)
    if not manifest:
        print("nothing new to export")
        return
    os.makedirs(d + "answers", exist_ok=True)
    json.dump(manifest, open(d + "manifest.json", "w", encoding="utf-8", newline="\n"), indent=1)
    print(f"{len(manifest)} files, {total} units -> {d}")

def batch_sets(phase):
    base = ROOT + f"annotation/chat_batches/{phase}/"
    sets = [base] if os.path.exists(base + "manifest.json") else []
    k = 1
    while os.path.exists(base + f"extra_{k}/manifest.json"):
        sets.append(base + f"extra_{k}/")
        k += 1
    return sets

def do_import(a):
    facts, _, pool_version = load_phase(a.phase)
    text_of = {(f["fact_id"], it["unit_id"]): it["text"] for f in facts for it in f["items"]}
    path = out_name(a.phase, a.model)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    have = set()
    if os.path.exists(path):
        have = {(j["fact_id"], j["unit_id"]) for j in map(json.loads, filter(str.strip, open(path, encoding="utf-8")))}
    out = open(path, "a", encoding="utf-8", newline="\n")
    ok = bad = missing = 0
    jobs = [(d, name, m) for d in batch_sets(a.phase)
            for name, m in sorted(json.load(open(d + "manifest.json", encoding="utf-8")).items())]
    for d, name, m in jobs:
        p = d + "answers/" + name + ".txt"
        if not os.path.exists(p):
            missing += len(m["unit_ids"])
            continue
        got = {}
        for line in open(p, encoding="utf-8"):
            line = line.strip().strip("`")
            if not line.startswith("{"):
                continue
            try:
                j = json.loads(line)
                n = int(j["n"])
                uid = m["unit_ids"][n - 1]
                got[n] = parse(json.dumps(j), text_of[(m["fact_id"], uid)])
            except Exception as e:  # noqa: BLE001 - report and continue
                bad += 1
                print(f"{d[len(ROOT):]}{name}: cannot use line {line[:80]!r}: {e}")
        for n, uid in enumerate(m["unit_ids"], 1):
            if n not in got:
                missing += 1
                continue
            if (m["fact_id"], uid) in have:
                continue
            out.write(json.dumps({"fact_id": m["fact_id"], "unit_id": uid, "annotator_id": "LLM:" + a.model, **got[n],
                                  "via_unit_ids": [], "time_spent_s": None, "added_by_search": False, "phase": a.phase,
                                  "pool_version": pool_version, "guideline_version": "0.1",
                                  "prompt_version": PROMPT_VERSION + "_chat", "temperature": None, "raw_answer": None,
                                  "usage": None, "annotated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
                                 ensure_ascii=False) + "\n")
            ok += 1
    out.close()
    print(f"imported {ok}, unusable lines {bad}, units still without an answer {missing} -> {path}")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["export", "import"])
    ap.add_argument("--phase", choices=["practice", "pilot", "main"], required=True)
    ap.add_argument("--model", help="model name as shown in the chat (import only)")
    a = ap.parse_args()
    export(a) if a.cmd == "export" else do_import(a)

if __name__ == "__main__":
    main()
