"""Execution and blinding audit of the Judge A agents. Run from the kms-dataset root:
    python .../ai_pilot_v2/tools/audit_judge.py <folder with agent-*.jsonl transcripts>
Stops if an agent did anything but read its one batch and write its one answer. Writes internal/judgments/judge_a_execution.json."""
import glob, hashlib, json, os, sys

OUT = "kubernetes/eval/rq1_second_tier/ai_pilot_v2/"
B, ANS = OUT + "packages/judge_a/batches/", OUT + "answers/judge_a/"
with open(OUT + "internal/batches_r1.json", encoding="utf-8") as fh:
    batches = json.load(fh)
report = []
for path in glob.glob(sys.argv[1] + "/agent-*.jsonl"):
    calls, models, usage, seen, times, first = [], set(), {}, "", [], None
    with open(path, encoding="utf-8") as fh:
        for j in map(json.loads, fh):
            m = j.get("message") or {}
            c = m.get("content")
            times += [j["timestamp"]] if j.get("timestamp") else []
            if j.get("type") == "assistant":
                models.add(m.get("model"))
                usage[m.get("id")] = m.get("usage") or {}
            elif first is None and c:
                first = json.dumps(c)
            for x in c if isinstance(c, list) else []:
                if x.get("type") == "tool_use":
                    calls.append((x["name"], str(x["input"].get("file_path", "")).replace("\\", "/")))
                elif x.get("type") == "tool_result":
                    seen += json.dumps(x.get("content"), ensure_ascii=False)
    reads = {p for n, p in calls if n == "Read"}
    if not any(B in p for p in reads):
        continue  # an agent of other work
    assert len(reads) == 1, (path, reads)
    name = reads.pop().split(B)[1].removesuffix(".md")
    other = [c for c in calls if c[0] not in ("Read", "Write", "SubagentHandback") or c[0] == "Write" and not c[1].endswith(ANS + name + ".jsonl")]
    n = len(batches[name]["unit_ids"])
    with open(ANS + name + ".jsonl", "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    report.append({"batch": name, "agent": os.path.basename(path)[:-6], "models": sorted(models), "started": min(times), "ended": max(times), "calls": [c[0] for c in calls],
                   "other_calls": other, "units": n, "units_seen": sum(f"----- UNIT {k} -----" in seen for k in range(1, n + 1)), "end_seen": f"n = 1..{n}." in seen,
                   "answer_sha256": digest, "tokens": {k: sum(u.get(k) or 0 for u in usage.values()) for k in
                                                       ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")}})
report.sort(key=lambda r: (r["batch"], r["started"]))
os.makedirs(OUT + "internal/judgments", exist_ok=True)
with open(OUT + "internal/judgments/judge_a_execution.json", "w", encoding="utf-8", newline="\n") as fh:
    json.dump(report, fh, indent=1)
print(len(report), "agent runs for", len({r["batch"] for r in report}), "of", len(batches), "batches; models:", {m for r in report for m in r["models"]})
print("missing:", sorted(set(batches) - {r["batch"] for r in report}))
print("other tool calls:", [(r["batch"], r["other_calls"]) for r in report if r["other_calls"]])
print("not fully read:", [r["batch"] for r in report if r["units_seen"] != r["units"] or not r["end_seen"]])
print("tokens:", {k: sum(r["tokens"][k] for r in report) for k in report[0]["tokens"]} if report else {})
