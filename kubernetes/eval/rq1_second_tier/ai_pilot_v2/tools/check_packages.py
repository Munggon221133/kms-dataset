"""Preflight: packages are blinded, complete, DEV-only, frozen, and mean the same for every annotator.
Run from the kms-dataset root. Exits with an error on the first failure; writes internal/preflight.json when all checks pass."""
import glob, hashlib, json, os, re, sys, time

BASE = "kubernetes/eval/rq1_second_tier/"
OUT = BASE + "ai_pilot_v2/"
INT, PKG, EXPORT = OUT + "internal/", OUT + "packages/", OUT + "judge_b_blind_export/"
done = {}

def rows(p):
    with open(p, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]

def text(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()

def sha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

def page_data(t):
    m = re.search(r"const DATA = (.*);\n", t)
    return m.group(0), json.loads(m.group(1).replace("<\\/", "</"))

facts = rows(BASE + "facts.jsonl")
dev = {f["fact_id"]: f for f in facts if f["phase"] == "pilot" and f["split"] == "dev"}
test = {f["fact_id"] for f in facts} - set(dev)
scen = {s["fact_id"]: s for s in rows(INT + "facts.jsonl")}
cand = rows(INT + "candidates.jsonl")
units = {u["unit_id"]: u for u in rows("data/processed/k8s/units.jsonl")}

# 1. frozen files, sources and V1 are unchanged
man = json.loads(text(INT + "manifest.json"))
hashes = {**{OUT + p: h for p, h in man["sha256"].items()}, **{BASE + "ai_pilot_v1/" + p: h for p, h in man["v1_sha256"].items()}, **man["source_sha256"]}
for p, h in hashes.items():
    assert sha(p) == h, f"{p} changed after freezing"
first = json.loads(text(INT + "superseded_freeze_1/manifest.json"))["sha256"]
for p in ("internal/facts.jsonl", "internal/candidates.jsonl", "internal/lexicon.json", "internal/v1_v2_map.jsonl"):
    assert man["sha256"][p] == first[p], f"{p} differs from the first freeze"
done["frozen_hashes_ok"] = len(hashes)

# 2. DEV only
with open("kubernetes/eval/splits.json", encoding="utf-8") as fh:
    split_dev = set(json.load(fh)["k8s_synthetic_events"]["dev"])
index = {e["event_id"]: e for e in rows("kubernetes/eval/incoming_documents/index.jsonl") if e["split"] == "dev"}
assert len(dev) == 10 and {s["base_fact_id"] for s in scen.values()} == set(dev)
events = [e for s in scen.values() for e in s["event_ids"]]
assert all(e in split_dev and e in index for e in events) and sorted(events) == sorted(e for f in dev.values() for e in f["event_ids"])
done["dev_events"] = len(events)

# 3. every scenario has the value of its own events, and the evidence shows it
flat = lambda s: " ".join(re.sub(r"[`*]", "", s).split()).lower()
for s in scen.values():
    kinds = set()
    for e in s["value_event_ids"]:
        folder = "kubernetes/eval/" + index[e]["folder"]
        value = json.loads(text(folder + "/expected.json"))["fact"]["new_value"].rstrip(".")
        assert value == s["new_value"] and flat(value) in flat(text(folder + "/document.md")), (s["fact_id"], e)
        kinds.add(index[e]["expected_classification"])
    assert flat(s["new_value"]) in flat(s["evidence"]), s["fact_id"]
    assert ("superseding" in kinds) if s["scenario"] == "s1" else kinds == {"conflicting"}, (s["fact_id"], kinds)
done["scenario_values_ok"] = len(scen)

# 4. candidates: unique pairs, unchanged units, every V1 candidate kept
assert len({(c["fact_id"], c["unit_id"]) for c in cand}) == len(cand) == 1479
assert all(units[c["unit_id"]]["content_hash"] == c["content_hash"] for c in cand)
v1 = {(c["fact_id"], c["unit_id"]) for c in rows(BASE + "ai_pilot_v1/candidates.jsonl")}
for s in scen.values():
    assert {u for f, u in v1 if f == s["base_fact_id"]} <= {c["unit_id"] for c in cand if c["fact_id"] == s["fact_id"]}
done["unique_pairs"] = len(cand)

# 5. blinding: no source, label, result, hypothesis, event type or other split in any file an annotator gets
leak = re.compile(r"P\d+_[a-z]+|pool_sources|in_old_gold|expected\.json|T2_explicit|T2_implicit|llm_single|must_flag|superseding|conflicting|additive|DEPENDS|"
                  r"judge_[ab]|Judge A|ai_pilot|-s[12]\b|kappa|BM25|\bgold\b|hypothes|\bpilot\b|most units|expected to be|baseline|provenance|retriev", re.I)
v1_words = {j["justification"].strip() for j in rows(BASE + "ai_pilot_v1/judgments/judge_a/judgments.jsonl") if len(j["justification"].strip()) > 25}
assert v1_words
files = [p.replace("\\", "/") for r in (PKG, EXPORT) for p in glob.glob(r + "**/*", recursive=True) if os.path.isfile(p)]
want = {f"batches/batch_{k:03d}.md" for k in range(1, 48)} | {"00_INSTRUCTIONS.md", "01_ANNOTATION_GUIDELINES.md", "output_schema.json"}
assert {p.removeprefix(EXPORT) for p in files if p.startswith(EXPORT) and "/round_" not in p} == want
pages = {}
for p in files:
    t = text(p)
    assert not any(x in t for x in test), p
    assert not any(w in t for w in v1_words), (p, "contains a V1 justification")
    body = t
    if p.endswith(".html"):  # the page carries the scenario id in its data and all KB text for the search box
        blob, d = page_data(t)
        if "/round_" not in p:
            pages[p] = d["facts"]
        assert all(set(f) == {"fact_id", "statement", "old_value", "new_value", "event_types", "trigger_doc", "diff", "items"} and f["event_types"] == [] and not f["trigger_doc"] for f in d["facts"])
        assert all(set(i) == {"unit_id", "doc", "path", "type", "text", "prev", "next"} for f in d["facts"] for i in f["items"])
        body = t.replace(blob, "").replace("DATA.phase", "").replace("PHASE", "")
        body = re.sub(r'"rq1st_v2_r\d_"|"judgments_v2_r\d_"|DATA\.pool_version|j\.pool_version|pool_version', "", body)
    elif os.path.basename(p).startswith("batch_"):  # documentation text may use such words itself
        body = re.sub(r"UNIT TEXT:\n<<<.*?\n>>>|Context (before|after):.*?(?=\nUNIT TEXT:|\n-----|\nNow answer)|~~~~.*?~~~~|(Page|Section): .*", "", t, flags=re.S)
    hit = leak.search(body)
    assert not hit, (p, hit and body[max(0, hit.start() - 60):hit.end() + 40])
done["blinded_files"] = len(files)

# 6. same rules, units, order, text, context and evidence for judges and people; people get the primary scenarios only
rubric = text(INT + "llm_annotator_v2.md").split("<!-- system -->", 1)[1].split("Answer with one JSON object", 1)[0].strip()
assert rubric in text(EXPORT + "01_ANNOTATION_GUIDELINES.md")
a1, a2 = pages[PKG + "annotator_A1/annotate_A1.html"], pages[PKG + "annotator_A2/annotate_A2.html"]
assert a1 == a2 and len(a1) == 10
for who in ("A1", "A2"):
    assert rubric.replace("&", "&amp;").replace("<", "&lt;") in text(PKG + f"annotator_{who}/annotate_{who}.html")
batches = json.loads(text(INT + "batches_r1.json"))
seq = [(m["fact_id"], u) for m in batches.values() for u in m["unit_ids"]]
assert len(set(seq)) == len(seq) and set(seq) == {(c["fact_id"], c["unit_id"]) for c in cand}
human = [(f["fact_id"], i["unit_id"]) for f in a1 for i in f["items"]]
assert human == [k for k in seq if scen[k[0]]["priority"] == "primary"] and len(human) == 941
items = {(f["fact_id"], i["unit_id"]): (f, i) for f in a1 for i in f["items"]}
for name, m in batches.items():
    a, b = text(PKG + f"judge_a/batches/{name}.md"), text(EXPORT + f"batches/{name}.md")
    s = scen[m["fact_id"]]
    assert a == b and sha(EXPORT + f"batches/{name}.md") == m["sha256"] and a.startswith(rubric)
    assert s["evidence"] in a and f"Statement: {s['statement']}\nOld value: {s['old_value']}\nNew value: {s['new_value']}\n" in a and f'{{"batch": "{name}", "n":' in a
    parts = re.split(r"^----- UNIT \d+ -----\n", a, flags=re.M)[1:]
    assert len(parts) == len(m["unit_ids"]), name
    for u, part in zip(m["unit_ids"], parts):
        assert units[u]["text"] in part, (name, u)
        if s["priority"] == "primary":
            f, i = items[m["fact_id"], u]
            assert f["diff"] == s["evidence"] and (f["statement"], f["old_value"], f["new_value"]) == (s["statement"], s["old_value"], s["new_value"])
            assert i["text"] in part and i["prev"] in part and i["next"] in part and i["doc"] in part and i["path"] in part, (name, u)
done.update(batches=len(batches), judge_units=len(seq), human_units=len(human))

with open(INT + "preflight.json", "w", encoding="utf-8", newline="\n") as fh:
    json.dump({"passed_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "checks": done, "sha256": hashes}, fh, indent=1)
print("ok:", json.dumps(done))
