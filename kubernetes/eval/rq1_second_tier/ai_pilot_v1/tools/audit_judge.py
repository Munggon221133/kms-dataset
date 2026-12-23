"""Blinding audit of agent-run judge batches: which tools each judge used and whether it saw every unit.
    python .../ai_pilot_v1/tools/audit_judge.py <folder with agent-*.jsonl transcripts>
Writes logs/judge_a_blinding_audit.json; stops on any call other than reading its batch and writing its answer.
"""
import glob, json, os, sys

OUT = "kubernetes/eval/rq1_second_tier/ai_pilot_v1/"
B = OUT + "annotation/chat_batches/pilot/"
report = []
batches = {}
for d in ("", "extra_1/"):
    with open(B + d + "manifest.json", encoding="utf-8") as fh:
        batches.update({d + k: len(v["unit_ids"]) for k, v in json.load(fh).items()})
for path in glob.glob(sys.argv[1] + "/agent-*.jsonl"):
    calls, models, usage, seen = [], set(), {}, ""
    with open(path, encoding="utf-8") as fh:
        for j in map(json.loads, fh):
            m = j.get("message") or {}
            c = m.get("content")
            if j.get("type") == "assistant":
                models.add(m.get("model"))
                usage[m.get("id")] = m.get("usage") or {}
            for x in c if isinstance(c, list) else []:
                if x.get("type") == "tool_use":
                    calls.append((x["name"], str(x["input"].get("file_path", "")).replace("\\", "/")))
                elif x.get("type") == "tool_result":
                    seen += json.dumps(x.get("content"), ensure_ascii=False)
    reads = {p.split(B)[-1] for n, p in calls if n == "Read"}
    if not any(r.removesuffix(".md") in batches for r in reads):
        continue  # another agent
    assert len(reads) == 1, (path, reads)
    name = reads.pop().removesuffix(".md")
    d, _, base = name.rpartition("/")
    answer = (d + "/" if d else "") + "answers/" + base + ".txt"
    other = [c for c in calls if c[0] not in ("Read", "Write", "SubagentHandback") or c[0] == "Write" and not c[1].endswith(B + answer)]
    assert not other, (name, other)
    n = batches[name]
    tok = {k: sum(u.get(k) or 0 for u in usage.values()) for k in
           ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")}
    report.append({"batch": name, "models": sorted(models), "calls": [c[0] for c in calls], "units": n,
                   "units_seen": sum(f"----- UNIT {k} -----" in seen for k in range(1, n + 1)),
                   "end_seen": f"n = 1..{n}." in seen, "tokens": tok})
report.sort(key=lambda r: r["batch"])
assert {r["batch"] for r in report} == set(batches), "a batch has no transcript"
os.makedirs(OUT + "logs", exist_ok=True)
with open(OUT + "logs/judge_a_blinding_audit.json", "w", encoding="utf-8", newline="\n") as fh:
    json.dump(report, fh, indent=1)
bad = [r["batch"] for r in report if r["units_seen"] != r["units"] or not r["end_seen"]]
print(len(report), "batches; not fully read:", bad, "; models:", {m for r in report for m in r["models"]})
print({k: sum(r["tokens"][k] for r in report) for k in report[0]["tokens"]})
