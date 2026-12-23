"""Pilot V2 (DEV only). Run from the kms-dataset root:
    v2.py build                      scenarios, candidates, audit files, blinded packages; refuses to overwrite a frozen build
    v2.py import --judge judge_b --model "GPT-5.5 Thinking"      answers/<judge>/batch_NNN.jsonl or .txt -> internal/judgments/
    v2.py analyze                    everything the available judgments support -> internal/analysis/
    v2.py gold                       human agreement, disagreements and per-event labels -> internal/human/
    v2.py extend --edges F [F ...] --name g3full                 new round with DEPENDS neighbours (see README.md)
"""
import argparse, collections, glob, hashlib, json, os, random, re, shutil, sys, time

BASE = "kubernetes/eval/rq1_second_tier/"
V1, OUT = BASE + "ai_pilot_v1/", BASE + "ai_pilot_v2/"
INT, PKG = OUT + "internal/", OUT + "packages/"
EXPORT = OUT + "judge_b_blind_export/"
BATCHES = {"judge_a": PKG + "judge_a/batches/", "judge_b": EXPORT + "batches/"}
sys.dont_write_bytecode = True
sys.path[:0] = [BASE + "tools", V1 + "tools"]
import build_pool, build_annotation_tool, build_gold, llm_annotate  # noqa: E402
from analyze import agreement, cls, flat, prf  # noqa: E402
from build_pool import LEAF, SEED  # noqa: E402
from pilot import dev_facts, rows, write  # noqa: E402

K = 15          # units per fact in an extension round, the budget of the original pools
MAX_UNITS, MAX_CHARS, CTX = 40, 60000, 600
VERSION = "llm_annotator_v2.1"

def norm_value(v):
    """`...reference-docs.` carries a sentence period from the page text; it is not part of the path."""
    return v.rstrip(".")

def plain(u):
    return re.sub(r"[`*]", "", u["text"] + "\n" + (u.get("raw_text") or ""))

def lexical(fact, u, lex):
    t = plain(u)
    return "exact" if re.search(lex[fact]["exact"], t) else "alias" if lex[fact]["alias"] and re.search(lex[fact]["alias"], t) else None

def load_units():
    return {u["unit_id"]: u for u in rows("data/processed/k8s/units.jsonl")}

def dump(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(obj, fh, ensure_ascii=False, indent=1)

def file_sha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

def excerpt(document, value):
    """Blocks of a new page that contain the value; a fenced code block stays whole."""
    blocks, cur, fence = [], [], False
    for l in document.split("---", 2)[-1].splitlines():
        fence ^= l.strip().startswith("```")
        if l.strip() or fence:
            cur.append(l)
        elif cur:
            blocks.append("\n".join(cur))
            cur = []
    blocks.append("\n".join(cur))
    key = lambda s: " ".join(re.sub(r"[`*]", "", s).lower().split())
    return "\n\n".join(b for b in blocks if key(value) in key(b))

def scenarios():
    facts, dev = dev_facts()
    out = []
    for f in facts:
        ev = {}
        for e in f["event_ids"]:
            folder = "kubernetes/eval/" + dev[e]["folder"]
            with open(folder + "/expected.json", encoding="utf-8") as fh:
                x = json.load(fh)
            with open(folder + "/document.md", encoding="utf-8") as fh:
                doc = fh.read()
            ev[e] = {"kind": dev[e]["expected_classification"], "upload_as": dev[e]["upload_as"], "value": norm_value(x["fact"]["new_value"]), "doc": doc}
            if ev[e]["kind"] != "additive":
                assert excerpt(doc, ev[e]["value"]), f"{e}: the document does not state its value"
        sup = {v["value"] for v in ev.values() if v["kind"] == "superseding"}
        assert len(sup) == 1, (f["fact_id"], sup)
        values = [sup.pop()] + sorted({v["value"] for v in ev.values() if v["kind"] == "conflicting"})
        for n, value in enumerate(dict.fromkeys(values), 1):
            ids = [e for e, v in ev.items() if v["kind"] != "additive" and v["value"] == value]
            edit = [e for e in ids if ev[e]["upload_as"] == "existing_knowledge_update"]
            evidence = build_annotation_tool.trigger_diff(dev, {"event_ids": edit})[1] if edit else excerpt(ev[ids[0]]["doc"], value)
            assert value.replace("`", "").lower() in evidence.replace("`", "").lower(), (f["fact_id"], value)
            out.append({**f, "fact_id": f"{f['fact_id']}-s{n}", "base_fact_id": f["fact_id"], "scenario": f"s{n}", "priority": "primary" if n == 1 else "secondary",
                        "old_value": norm_value(f["old_value"]), "new_value": value, "new_value_in_facts_jsonl": f["new_value"],
                        "value_event_ids": ids, "event_ids": ids + [e for e, v in ev.items() if v["kind"] == "additive" and n == 1],
                        "evidence": evidence, "evidence_from": (edit or ids)[0], "guideline_version": "0.2"})
    return sorted(out, key=lambda s: (s["scenario"], s["base_fact_id"]))

def display(round_file, scen):
    """What an annotator sees: facts with items in display order, no provenance."""
    build_pool.ROOT = build_annotation_tool.ROOT = INT
    tmp = INT + "candidates.jsonl"
    if round_file != tmp:  # load_phase always reads candidates.jsonl
        shutil.copy(tmp, tmp + ".keep")
        shutil.copy(round_file, tmp)
    try:
        data, units, _ = build_annotation_tool.load_phase("pilot")
    finally:
        if round_file != tmp:
            os.replace(tmp + ".keep", tmp)
    by = {s["fact_id"]: s for s in scen}
    for f in data:
        f.update(diff=by[f["fact_id"]]["evidence"], trigger_doc="", event_types=[])
    order = {s["fact_id"]: i for i, s in enumerate(scen)}
    return sorted((f for f in data if f["items"]), key=lambda f: order[f["fact_id"]]), units

def rubric():
    """The one text that every judge and annotator reads."""
    with open(INT + "llm_annotator_v2.md", encoding="utf-8") as fh:
        return fh.read().split("<!-- system -->", 1)[1].split("Answer with one JSON object", 1)[0].strip()

def batches(data, folder, start=1):
    system = rubric()
    os.makedirs(folder, exist_ok=True)
    manifest, k = {}, start
    for f in data:
        groups, size = [[]], 0
        for it in f["items"]:
            part = "\n".join([f"Page: {it['doc']}", f"Section: {it['path']}", f"Type: {it['type']}"]
                             + (["Context before:", it["prev"][-CTX:]] if it["prev"] else []) + ["UNIT TEXT:", "<<<", it["text"], ">>>"]
                             + (["Context after:", it["next"][:CTX]] if it["next"] else []))
            if groups[-1] and (len(groups[-1]) >= MAX_UNITS or size + len(part) > MAX_CHARS):
                groups.append([])
                size = 0
            groups[-1].append((it["unit_id"], part))
            size += len(part)
        for g in groups:
            name, n = f"batch_{k:03d}", len(g)
            head = [system, "", "=" * 60, f"You will label {n} candidate units for the fact below, one at a time. Judge each unit on its own.", "",
                    f"Answer with exactly {n} lines of JSON Lines and nothing else, one line per unit, in order:",
                    f'{{"batch": "{name}", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, '
                    '"evidence_span": "...", "rationale": "...", "confidence": 1-5}', "",
                    f'Fields: batch is always "{name}". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.',
                    "evidence_span is required for must_update and should_review, otherwise an empty string.", "",
                    "FACT", f"Statement: {f['statement']}", f"Old value: {f['old_value']}", f"New value: {f['new_value']}", "",
                    "WHAT THE INCOMING DOCUMENT SAYS", "~~~~", f["diff"], "~~~~", ""]
            body = [f"----- UNIT {i} -----\n{part}\n" for i, (_, part) in enumerate(g, 1)]
            with open(folder + name + ".md", "w", encoding="utf-8", newline="\n") as fh:
                fh.write("\n".join(head + body + [f"Now answer with {n} JSON lines, n = 1..{n}."]))
            manifest[name] = {"fact_id": f["fact_id"], "unit_ids": [u for u, _ in g], "sha256": file_sha(folder + name + ".md")}
            k += 1
    return manifest

def human_page(data, units, who, path, round_no):
    search = [[u["unit_id"], u["doc_id"].replace("content/en/docs/", ""), " > ".join(u.get("heading_path") or []), u["unit_type"], u["text"]]
              for u in units if u["unit_type"] in LEAF]
    blob = json.dumps({"phase": "pilot", "pool_version": "ai-pilot-v2", "guideline_version": "0.2", "facts": data, "search": search}, ensure_ascii=False).replace("</", "<\\/")
    with open(BASE + "tools/annotation_template.html", encoding="utf-8") as fh:
        h = fh.read()
    def sub(a, b):
        nonlocal h
        assert h.count(a) == 1, (h.count(a), a)
        h = h.replace(a, b)
    sub('localStorage.getItem("rq1st_last_annotator") || ""', json.dumps(who))
    sub('"rq1st_" + DATA.phase', f'"rq1st_v2_r{round_no}_" + DATA.phase')
    sub('"judgments_" + DATA.phase', f'"judgments_v2_r{round_no}_" + DATA.phase')
    sub(',\n   ["Events", f.event_types.join(", ")]]', ']')
    sub('f.statement.slice(0, 70) + (f.statement.length > 70 ? "…" : "")', 'f.statement.slice(0, 70) + (f.statement.length > 70 ? "…" : "") + " → " + f.new_value')
    sub('"Fact " + (fi + 1)', '"Scenario " + (fi + 1)')
    sub('const det = el("details"); det.append(el("summary", null, "Edited page: " + f.trigger_doc));',
        'const det = el("details"); det.open = true; det.append(el("summary", null, "What the incoming document says"));')
    sub("T1 states the fact</label>", "T1 the wrong part asserts or describes the fact</label>")
    sub("T2 depends on it</label></div>", 'T2 the wrong part only uses or relies on it</label><br>\n        <label><input type="checkbox" id="mixed"> a direct statement and a separate use both become wrong (choose T1)</label></div>')
    sub('$("kind").value = a.dependency_kind || "";', '$("mixed").checked = !!a.mixed_roles; $("kind").value = a.dependency_kind || "";')
    sub("const r = { label: lab, tier, dependency_kind: kind,", 'const r = { label: lab, tier, mixed_roles: lab === "must_update" && $("mixed").checked, dependency_kind: kind,')
    sub('else if (tier === "T2" && !kind)', 'else if (r.mixed_roles && tier !== "T1") e = "If both become wrong, choose T1.";\n  else if (tier === "T2" && !kind)')
    sub('else if (tier === "T2" && !r.evidence_span)', 'else if ((lab === "must_update" || lab === "should_review") && !r.evidence_span)')
    sub("dependency_kind: a.dependency_kind, evidence_span: a.evidence_span,", "mixed_roles: !!a.mixed_roles, dependency_kind: a.dependency_kind, evidence_span: a.evidence_span,")
    sub("tier: j.tier, dependency_kind: j.dependency_kind,", "tier: j.tier, mixed_roles: !!j.mixed_roles, dependency_kind: j.dependency_kind,")
    sub('  let n = 0;\n  const known = new Map(', '''  const mine = text.split("\\n").filter(Boolean).map(l => JSON.parse(l));
  if (mine.some(j => j.annotator_id !== annotator || j.pool_version !== DATA.pool_version)) { alert("Not imported: this file is from another annotator or another page."); return; }
  let n = 0;
  const known = new Map(''')
    esc = rubric().replace("&", "&amp;").replace("<", "&lt;")
    a, z = h.index("<details class=\"card\"><summary>Guideline (short)"), h.index("</aside>")
    h = h[:a] + f'<details class="card" open><summary>Guideline (the same text the AI judges get)</summary><pre style="font-size:12px">{esc}</pre></details>\n  ' + h[z:]
    sub("/*__DATA__*/null", blob)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(h)

def package(round_file, scen, round_no):
    """Same scenarios, units, order, evidence and context for every annotator."""
    data, units = display(round_file, scen)
    sub = "" if round_no == 1 else f"round_{round_no}/"
    start = 1 if round_no == 1 else 1 + sum(len(json.load(open(p, encoding="utf-8"))) for p in glob.glob(INT + "batches_r*.json"))
    man = batches(data, BATCHES["judge_a"] + sub, start)
    assert man == batches(data, BATCHES["judge_b"] + sub, start)
    dump(INT + f"batches_r{round_no}.json", man)
    primary = {s["fact_id"] for s in scen if s["priority"] == "primary"}  # people judge the primary scenarios only
    for who in ("A1", "A2"):
        human_page([f for f in data if f["fact_id"] in primary], units, who, PKG + f"annotator_{who}/{sub}annotate_{who}.html", round_no)
        shutil.copy(OUT + "HUMAN_ANNOTATION_INSTRUCTIONS.md", PKG + f"annotator_{who}/INSTRUCTIONS.md")
    for j in ("judge_a", "judge_b"):
        os.makedirs(OUT + f"answers/{j}/{sub}", exist_ok=True)
    shutil.copy(OUT + "JUDGE_B_CHAT_INSTRUCTIONS.md", EXPORT + "00_INSTRUCTIONS.md")
    with open(EXPORT + "01_ANNOTATION_GUIDELINES.md", "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Annotation guidelines\n\nThe same text is at the top of every batch file.\n\n" + rubric() + "\n")
    need = lambda **p: {"properties": p}
    dump(EXPORT + "output_schema.json", {
        "$schema": "https://json-schema.org/draft/2020-12/schema", "title": "One answer line (JSON Lines: one object per unit)", "type": "object",
        "additionalProperties": False,
        "required": ["batch", "n", "label", "tier", "dependency_kind", "mixed_roles", "evidence_span", "rationale", "confidence"],
        "properties": {"batch": {"type": "string", "pattern": "^batch_[0-9]{3}$"}, "n": {"type": "integer", "minimum": 1, "maximum": MAX_UNITS},
                       "label": {"enum": sorted(llm_annotate.LABELS)}, "tier": {"enum": ["T1", "T2", None]},
                       "dependency_kind": {"enum": sorted(llm_annotate.KINDS) + [None]}, "mixed_roles": {"type": "boolean"},
                       "evidence_span": {"type": "string"}, "rationale": {"type": "string", "minLength": 1}, "confidence": {"type": "integer", "minimum": 1, "maximum": 5}},
        "allOf": [{"if": need(label={"const": "must_update"}), "then": need(tier={"enum": ["T1", "T2"]}), "else": need(tier={"type": "null"})},
                  {"if": need(tier={"const": "T2"}), "then": need(dependency_kind={"type": "string"}), "else": need(dependency_kind={"type": "null"})},
                  {"if": need(mixed_roles={"const": True}), "then": need(tier={"const": "T1"})},
                  {"if": need(label={"enum": ["must_update", "should_review"]}), "then": need(evidence_span={"type": "string", "minLength": 1})}]})
    return man, sum(len(f["items"]) for f in data)

def build(a):
    if os.path.exists(INT + "manifest.json"):
        sys.exit("round 1 is frozen; use extend for new candidates")
    scen, units = scenarios(), load_units()
    with open(INT + "lexicon.json", encoding="utf-8") as fh:
        lex = json.load(fh)
    v1 = collections.defaultdict(dict)
    for c in rows(V1 + "candidates.jsonl"):
        v1[c["fact_id"]][c["unit_id"]] = c
    leaves = [u for u in units.values() if u["unit_type"] in LEAF]
    audit, pool = [], {}
    for f in sorted(v1):
        old = build_pool.norm(next(s for s in scen if s["base_fact_id"] == f)["old_value"])
        cur = {u: {"doc_id": c["doc_id"], "unit_type": c["unit_type"], "content_hash": c["content_hash"], "in_old_gold": c["in_old_gold"],
                   "pool_sources": c["pool_sources"], "v1": True} for u, c in v1[f].items()}
        for u in leaves:
            hit, sub = lexical(f, u, lex), old in build_pool.norm(u["text"] + " " + (u.get("raw_text") or ""))
            if u["unit_id"] in cur or not (hit or sub):
                continue
            audit.append({"fact_id": f, "unit_id": u["unit_id"], "v1_leftover": sub, "match": hit, "generic_value": lex[f]["generic"],
                          "decision": "include" if hit else "exclude",
                          "reason": f"{hit} match of the listed identifier" if hit else "old value is only part of a longer word or number, or in another case; not the identifier"})
            if hit:
                cur[u["unit_id"]] = {"doc_id": u["doc_id"], "unit_type": u["unit_type"], "content_hash": u["content_hash"], "in_old_gold": False,
                                     "pool_sources": [{"pool": "P12_lexical_" + hit}], "v1": False}
        pool[f] = cur
    cand, mapping = [], []
    for s in scen:
        cur = pool[s["base_fact_id"]]
        order = list(range(1, len(cur) + 1))
        random.Random(f"{SEED}-v2-{s['fact_id']}").shuffle(order)
        for (uid, c), o in zip(sorted(cur.items()), order):
            cand.append({"fact_id": s["fact_id"], "base_fact_id": s["base_fact_id"], "unit_id": uid, **c, "lexical": lexical(s["base_fact_id"], units[uid], lex),
                         "display_order": o, "pool_version": "ai-pilot-v2"})
    for f in sorted(pool):
        ids = [s["fact_id"] for s in scen if s["base_fact_id"] == f]
        mapping += [{"v1_id": [f, u] if c["v1"] else None, "base_fact_id": f, "unit_id": u, "content_hash": c["content_hash"], "v2_ids": [[i, u] for i in ids]}
                    for u, c in sorted(pool[f].items())]
    write(INT + "facts.jsonl", scen)
    write(INT + "candidates.jsonl", cand)
    write(INT + "coverage_decisions.jsonl", audit)
    write(INT + "v1_v2_map.jsonl", mapping)
    reuse = reuse_audit(scen, cand)
    man, n = package(INT + "candidates.jsonl", scen, 1)
    assert n == len(cand)
    docs = ["V2_PROTOCOL.md", "T1_T2_DECISION_GUIDELINES.md", "internal/llm_annotator_v2.md", "internal/lexicon.json", "internal/facts.jsonl",
            "internal/candidates.jsonl", "internal/v1_v2_map.jsonl", "internal/batches_r1.json", "tools/v2.py",
            *(EXPORT.removeprefix(OUT) + x for x in ("00_INSTRUCTIONS.md", "01_ANNOTATION_GUIDELINES.md", "output_schema.json")),
            "HUMAN_ANNOTATION_INSTRUCTIONS.md",
            "packages/annotator_A1/annotate_A1.html", "packages/annotator_A2/annotate_A2.html"]
    dump(INT + "manifest.json", {
        "pilot": "ai_pilot_v2", "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seed": SEED, "split": "dev",
        "scenarios": [s["fact_id"] for s in scen], "candidates": len(cand), "unique_fact_units": len(mapping),
        "by_priority": dict(collections.Counter(s["priority"] for s in scen for c in cand if c["fact_id"] == s["fact_id"])),
        "batches": len(man), "prompt_version": VERSION, "sha256": {d: file_sha(OUT + d) for d in docs},
        "v1_sha256": {d: file_sha(V1 + d) for d in ("candidates.jsonl", "manifest.json", "judgments/judge_a/judgments.jsonl")},
        "source_sha256": {p: file_sha(p) for p in (BASE + "facts.jsonl", BASE + "candidates.jsonl", "data/processed/k8s/units.jsonl")}})
    print(json.dumps({"scenarios": len(scen), "candidates": len(cand), "batches": len(man), "reuse": reuse,
                      "audit": dict(collections.Counter((x["decision"], x["v1_leftover"]).__str__() for x in audit))}, indent=1))

def reuse_audit(scen, cand):
    """A V1 answer is reusable only if the judge would get identical input again. Labels are not read to decide."""
    v1f = {f["fact_id"]: f for f in rows(V1 + "facts.jsonl")}
    s1 = {s["base_fact_id"]: s for s in scen if s["scenario"] == "s1"}
    _, dev = dev_facts()
    with open(V1 + "prompts/llm_annotator_v1.md", encoding="utf-8") as fh:
        p1 = fh.read()
    with open(INT + "llm_annotator_v2.md", encoding="utf-8") as fh:
        p2 = fh.read()
    labels = {(j["fact_id"], j["unit_id"]): cls(j) for j in rows(V1 + "judgments/judge_a/judgments.jsonl")}  # for the counts below only
    shown = {f: build_annotation_tool.trigger_diff(dev, v)[1] for f, v in v1f.items()}
    out = []
    for f, u in labels:
        s, old = s1[f], v1f[f]
        why = {"rubric_changed": p1 != p2,
               "new_value_differs": norm_value(old["new_value"]) != s["new_value"],
               "incoming_text_differs": shown[f] != s["evidence"],
               "second_scenario_never_judged": sum(x["base_fact_id"] == f for x in scen) > 1}
        out.append({"fact_id": f, "unit_id": u, "reusable": not any(why.values()), **why, "tier_rule_applies_to_v1_label": labels[f, u] in ("T1", "T2")})
    write(INT + "judge_a_reuse.jsonl", out)
    n = collections.Counter(k for r in out for k, v in r.items() if v is True)
    return {"v1_judgments": len(out), "reusable": n["reusable"], **{k: v for k, v in n.items() if k != "reusable"}, "v2_judgments_needed": len(cand)}

def candidates():
    out = {}
    for p in sorted(glob.glob(INT + "candidates.jsonl") + glob.glob(INT + "candidates_r*.jsonl")):
        out.update({(c["fact_id"], c["unit_id"]): c for c in rows(p)})
    return out

def import_(a):
    fam = a.model.lower()
    if a.judge == "judge_b" and any(x in fam for x in ("claude", "opus", "sonnet", "haiku", "fable", "qwen")):
        sys.exit("Judge B must not be a Claude model (Judge A) or a Qwen model (DEPENDS edges)")
    units, cand, path = load_units(), candidates(), INT + f"judgments/{a.judge}.jsonl"
    have = {(j["fact_id"], j["unit_id"]): j for j in rows(path)} if os.path.exists(path) else {}
    assert all(j["judge_model"] == a.model for j in have.values()), "this judge file was made with another model name"
    problems, new = [], 0
    for r, mf in enumerate(sorted(glob.glob(INT + "batches_r*.json")), 1):
        sub = "" if r == 1 else f"round_{r}/"
        with open(mf, encoding="utf-8") as fh:
            man = json.load(fh)
        for name, m in man.items():
            assert file_sha(BATCHES[a.judge] + sub + name + ".md") == m["sha256"], f"{name} was edited after freezing"
            got = {}
            p = next((q for q in (OUT + f"answers/{a.judge}/{sub}{name}{x}" for x in (".jsonl", ".txt")) if os.path.exists(q)), None)
            if p is None:
                problems.append(f"{sub}{name}: no answer file")
                continue
            with open(p, encoding="utf-8-sig") as fh:
                for line in fh:
                    line = line.strip().rstrip(",")
                    if not line.startswith("{"):
                        continue
                    try:
                        j = json.loads(line)
                        if j.get("batch") != name:
                            raise ValueError(f"the line says {j.get('batch')!r}, so it may be the answer to another batch")
                        n = int(j["n"])
                        uid = m["unit_ids"][n - 1]
                        if n < 1 or n in got:
                            raise ValueError("unit number repeated or below 1")
                        x = llm_annotate.parse(line, units[uid]["text"])
                        mixed = j.get("mixed_roles") is True
                        if mixed and x["tier"] != "T1":
                            raise ValueError("mixed_roles needs T1")
                        if x["label"] in ("must_update", "should_review") and flat(x["evidence_span"]) not in flat(units[uid]["text"]) or \
                                x["label"] in ("must_update", "should_review") and not x["evidence_span"]:
                            raise ValueError("evidence_span is not in the unit")
                        if not x["rationale"] or x["confidence"] is None:
                            raise ValueError("rationale or confidence missing")
                        got[n] = {**x, "mixed_roles": mixed}
                    except (ValueError, KeyError, IndexError, TypeError) as e:
                        problems.append(f"{sub}{name}: {line[:60]!r}: {e}")
            for n, uid in enumerate(m["unit_ids"], 1):
                k = (m["fact_id"], uid)
                if n not in got:
                    problems.append(f"{sub}{name}: unit {n} has no valid answer")
                elif k not in have:
                    x = got[n]
                    have[k] = {"fact_id": k[0], "unit_id": uid, "label": x["label"], "tier": x["tier"], "dependency_kind": x["dependency_kind"],
                               "mixed_roles": x["mixed_roles"], "has_indirect_impact": x["mixed_roles"] or x["tier"] == "T2",
                               "requires_adjudication": x["mixed_roles"], "evidence_span": x["evidence_span"], "justification": x["rationale"], "confidence": x["confidence"],
                               "judge_model": a.model, "prompt_version": VERSION, "content_hash": cand[k]["content_hash"], "batch": sub + name, "status": "llm_single"}
                    new += 1
    write(path, have.values())
    print(f"{new} new, {len(have)} of {len(cand)} units answered -> {path}")
    print("\n".join(problems[:60]) or "no problems", f"\n{len(problems)} problems")

def humans():
    out = {}
    for p in sorted(glob.glob(INT + "human/judgments/*.jsonl")):
        for j in rows(p):
            out.setdefault(j["annotator_id"], {})[(j["fact_id"], j["unit_id"])] = j
    return out

def analyze(a):
    cand, scen = candidates(), {s["fact_id"]: s for s in rows(INT + "facts.jsonl")}
    J = {n: {(j["fact_id"], j["unit_id"]): j for j in rows(INT + f"judgments/{n}.jsonl")} for n in ("judge_a", "judge_b") if os.path.exists(INT + f"judgments/{n}.jsonl")}
    H = humans()
    for n, x in {**J, **H}.items():
        assert {k[0] for k in x} <= set(scen), f"{n}: not a V2 scenario (V1 and V2 answers must not be mixed)"
        assert all(k in cand or x[k].get("added_by_search") for k in x), f"{n}: unknown unit"
    adj = {(j["fact_id"], j["unit_id"]): j for j in rows(INT + "human/adjudication.jsonl")} if os.path.exists(INT + "human/adjudication.jsonl") else {}
    ref = dict(adj)
    if len(H) == 2:
        x, y = H.values()
        ref = {**{k: x[k] for k in x.keys() & y.keys() if cls(x[k]) == cls(y[k]) != "cannot_judge" and not (x[k].get("mixed_roles") or y[k].get("mixed_roles"))}, **adj}
    sets = {"primary": {k for k, s in scen.items() if s["priority"] == "primary"}, "secondary": {k for k, s in scen.items() if s["priority"] == "secondary"}}
    assert all(k[0] in sets["primary"] for x in H.values() for k in x), "human judgments are for the primary scenarios only"
    # key = (base fact, scenario | unit): the bootstrap then resamples facts, because scenarios of one fact are not independent
    view = lambda D, name: {(scen[k[0]]["base_fact_id"], k[0] + "|" + k[1]): v for k, v in D.items() if k[0] in sets[name]}
    lex = lambda k: cand.get(tuple(k.split("|", 1)), {}).get("lexical")
    who, rep = {**J, **H}, {"judged": {s: {n: dict(collections.Counter(cls(j) for k, j in x.items() if k[0] in sets[s])) for n, x in {**J, **H}.items()} for s in sets},
                                  "human_reference_units": len(ref), "human_validated_scenarios": "primary only"}
    for name in sets:
        r = rep[name] = {}
        names = list(who)
        for i, x in enumerate(names):
            for y in names[i + 1:]:
                r[f"{x}_vs_{y}"] = agreement(view(who[x], name), view(who[y], name))
        R = view(ref, name)
        for n in J if R else ():
            P = view(J[n], name)
            t2 = {t: [k for k in R.keys() & P.keys() if R[k]["tier"] == "T2" and bool(lex(k[1])) == (t == "T2_explicit")] for t in ("T2_explicit", "T2_implicit")}
            r[f"{n}_vs_human_reference"] = {
                **{c: prf(P, R, f) for c, f in (("must_update", lambda j: j["label"] == "must_update"), ("T1", lambda j: j["tier"] == "T1"), ("T2", lambda j: j["tier"] == "T2"))},
                "flag_recall_must_update": ratio([P[k]["label"] in ("must_update", "should_review") for k in R.keys() & P.keys() if R[k]["label"] == "must_update"]),
                **{t + "_recall": {**ratio([P[k]["tier"] == "T2" for k in ks]), "conclusive": len(ks) >= 10} for t, ks in t2.items()}}
    if len(H) == 2 and J:
        p, (h1, h2) = rep["primary"], list(H)
        hh = (p[f"{h1}_vs_{h2}"] or {}).get("kappa_must_update", {}).get("value")
        rep["acceptance_primary"] = {n: {"human_human_kappa": hh, "ai_human_kappa": (ks := [(p[f"{n}_vs_{h}"] or {}).get("kappa_must_update", {}).get("value") for h in H]),
                                         "kappa_ok": None if hh is None or None in ks else all(k >= hh - 0.1 for k in ks),
                                         "flag_recall_ok": (lambda v: None if v is None else v >= 0.9)(p.get(f"{n}_vs_human_reference", {}).get("flag_recall_must_update", {}).get("value"))} for n in J}
    found = []
    for k, c in cand.items():
        js = {n: x[k] for n, x in J.items() if k in x}
        if not js:
            continue
        kinds = {cls(j) for j in js.values()}
        status = "llm_single" if len(js) == 1 else "llm_consensus" if len(kinds) == 1 else "llm_disagreement"
        t2 = ("T2_explicit" if c["lexical"] else "T2_implicit") if "T2" in kinds else None
        found.append({"fact_id": k[0], "unit_id": k[1], "status": status, "labels": {n: cls(j) for n, j in js.items()}, "priority": scen[k[0]]["priority"],
                      "mixed_roles": (mix := any(j.get("mixed_roles") for j in js.values())), "requires_adjudication": mix or status == "llm_disagreement",
                      "t2_text": t2, "in_old_gold": c["in_old_gold"], "pools": sorted({s["pool"] for s in c["pool_sources"]})})
    write(INT + "analysis/reconciliation.jsonl", found)
    rep["ai_findings"] = dict(collections.Counter(" ".join([scen[f["fact_id"]]["priority"], f["status"], "/".join(sorted(set(f["labels"].values()))), f["t2_text"] or ""]).strip() for f in found))
    dump(INT + "analysis/metrics.json", rep)
    print(json.dumps(rep, indent=1) if J or H else "no judgments yet: nothing to report")

def ratio(flags):
    return {"value": round(sum(flags) / len(flags), 3) if flags else None, "n": len(flags)}

def gold(a):
    H = humans()
    if not H:
        sys.exit("no human exports in internal/human/judgments/")
    build_gold.ROOT = INT
    sys.argv = ["build_gold", "--judgments", INT + "human/judgments", "--adjudication", INT + "human/adjudication.jsonl", "--out", INT + "human/"]
    build_gold.main()
    # mixed-role units also need a person, even when both annotators agree
    dis = rows(INT + "human/disagreements.jsonl")
    known = {(d["fact_id"], d["unit_id"]) for d in dis}
    mixed = sorted({k for x in H.values() for k, j in x.items() if j.get("mixed_roles")} - known)
    done = {(d["fact_id"], d["unit_id"]) for d in rows(INT + "human/adjudication.jsonl")} if os.path.exists(INT + "human/adjudication.jsonl") else set()
    mixed = [k for k in mixed if k not in done]
    write(INT + "human/to_adjudicate.jsonl", dis + [{"fact_id": f, "unit_id": u, "reason": "mixed_roles"} for f, u in mixed])
    if mixed or dis:  # build_gold accepts agreed mixed units; they are not final before adjudication
        os.replace(INT + "human/gold.jsonl", INT + "human/gold_provisional.jsonl")
        print("not final: gold_provisional.jsonl")
    print(len(dis) + len(mixed), "units to adjudicate -> internal/human/to_adjudicate.jsonl")

def extend(a):
    """New round: DEPENDS neighbours of the stating sections plus as many random units, so the batch does not reveal a method."""
    scen, units, cand = rows(INT + "facts.jsonl"), load_units(), candidates()
    round_no = 2 + len(glob.glob(INT + "candidates_r*.jsonl"))
    under = collections.defaultdict(list)
    for u in units.values():
        if u["unit_type"] in LEAF:
            under[u["parent_id"]].append(u["unit_id"])
    nbr, count = collections.defaultdict(list), collections.Counter()
    for p in a.edges:
        for e in rows(p):
            if e["edge_type"] == "DEPENDS":  # source relies on target, so dependents of a stating section come first
                x = "cross" if e["source"].split("#")[0] != e["target"].split("#")[0] else "within"
                count[x] += 1
                nbr[e["target"]].append((0, e["source"], x))
                nbr[e["source"]].append((1, e["target"], x))
    new = []
    for f in sorted({s["base_fact_id"] for s in scen}):
        ids = [s["fact_id"] for s in scen if s["base_fact_id"] == f]
        mine = {k[1]: c for k, c in cand.items() if k[0] == ids[0]}
        seeds = {units[u]["parent_id"] for u, c in mine.items() if c["in_old_gold"] or any(s["pool"] == "P7_changed_units" for s in c["pool_sources"])}
        got = {}
        for _, sec, x in sorted(n for s in seeds for n in nbr.get(s, [])):
            for u in under[sec]:
                got.setdefault(u, x)
        got = {u: x for u, x in list(got.items())[:K] if u not in mine}
        rng = random.Random(f"{SEED}-v2-r{round_no}-{f}")
        rand = rng.sample([u for s in under.values() for u in s if u not in mine and u not in got], len(got))
        add = [(u, "P9_depends_" + x) for u, x in got.items()] + [(u, "P10_random") for u in rand]
        print(f, "DEPENDS units not yet in the pool:", len(got))
        for i in ids:
            order = list(range(1, len(add) + 1))
            random.Random(f"{SEED}-v2-r{round_no}-{i}").shuffle(order)
            with open(INT + "lexicon.json", encoding="utf-8") as fh:
                lx = json.load(fh)
            new += [{"fact_id": i, "base_fact_id": f, "unit_id": u, "doc_id": units[u]["doc_id"], "unit_type": units[u]["unit_type"], "content_hash": units[u]["content_hash"],
                     "in_old_gold": False, "pool_sources": [{"pool": p, "snapshot": a.name}], "v1": False, "lexical": lexical(f, units[u], lx), "display_order": o,
                     "pool_version": f"ai-pilot-v2-r{round_no}"} for (u, p), o in zip(add, order)]
    print("edges read:", dict(count))
    if not new:
        sys.exit("no new candidates: no round created")
    write(INT + f"candidates_r{round_no}.jsonl", new)
    man, n = package(INT + f"candidates_r{round_no}.jsonl", scen, round_no)
    dump(INT + f"manifest_r{round_no}.json", {"round": round_no, "snapshot": a.name, "edges": {p: file_sha(p) for p in a.edges}, "edge_counts": dict(count),
                                             "candidates": n, "batches": len(man), "sha256": file_sha(INT + f"candidates_r{round_no}.jsonl")})
    print(f"round {round_no}: {n} units, {len(man)} batches")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("build", "analyze", "gold"):
        sub.add_parser(c)
    i = sub.add_parser("import")
    i.add_argument("--judge", choices=["judge_a", "judge_b"], required=True)
    i.add_argument("--model", required=True)
    e = sub.add_parser("extend")
    e.add_argument("--edges", nargs="+", required=True)
    e.add_argument("--name", required=True)
    a = ap.parse_args()
    {"build": build, "import": import_, "analyze": analyze, "gold": gold, "extend": extend}[a.cmd](a)
