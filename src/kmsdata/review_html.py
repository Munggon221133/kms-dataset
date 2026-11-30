"""Offline review pages for annotation batches (one self-contained HTML file per batch).

The page embeds only what reviewers may see (the batch's own files, never the *_key folders),
keeps answers in the browser's localStorage while working, and downloads a CSV in exactly the
answer-sheet format that `kmsdata annotate-import` (batch_01h) / `import_batch02` read.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

_FENCE_RE = re.compile(r"^(`{3,})([\w-]*)\n(.*?)\n\1[ \t]*$", re.S | re.M)
_ITEM_RE = re.compile(r"^### Item `([0-9a-f]{10})` — `([^`]+)`[ \t]*$", re.M)


def _fences(text: str) -> list[tuple[str, str]]:
    return [(m.group(2), m.group(3)) for m in _FENCE_RE.finditer(text)]


def _field(text: str, label: str) -> str:
    m = re.search(rf"\*\*{re.escape(label)}:\*\*\s*(.*?)\s*$", text, re.M)
    return m.group(1).strip() if m else ""


def parse_impact_batch(batch_dir: Path) -> list[dict]:
    """batch_01 / batch_01h event files -> [{no, title, date, trigger, change, items}]."""
    expected: dict[int, list[str]] = {}
    for line in (batch_dir / "items.jsonl").open(encoding="utf-8"):
        it = json.loads(line)
        expected.setdefault(it["event_no"], []).append(it["item_id"])
    groups = []
    for p in sorted((batch_dir / "events").glob("*.md")):
        no = int(p.stem)
        text = p.read_text(encoding="utf-8")
        head, _, rest = text.partition("## Documents to judge")
        change = _fences(head)
        trig = _field(head, "Changed document (trigger)")
        parts = _ITEM_RE.split(rest)
        items = []
        for k in range(1, len(parts), 3):
            iid, path, body = parts[k], parts[k + 1], parts[k + 2]
            f = _fences(body)
            items.append({"item_id": iid, "doc_id": path, "text": f[0][1] if f else body.strip()})
        got = [i["item_id"] for i in items]
        if sorted(got) != sorted(expected.get(no, [])):
            raise ValueError(f"{p.name}: parsed items {got} != items.jsonl {expected.get(no)}")
        groups.append({
            "no": f"{no:03d}", "title": _field(head, "Change title (PR)"), "date": _field(head, "Date"),
            "trigger": trig, "is_new": "new document" in trig,
            "change": {"lang": change[0][0] if change else "", "text": change[0][1] if change else ""},
            "items": items,
        })
    return groups


def parse_synthetic_batch(batch_dir: Path) -> list[dict]:
    rows = list(csv.DictReader((batch_dir / "answers_template.csv").open(encoding="utf-8")))
    by_no = {r["item_no"]: r for r in rows}
    groups = []
    for p in sorted((batch_dir / "items").glob("*.md")):
        text = p.read_text(encoding="utf-8")
        f = _fences(text)
        lab = re.search(r"\*\*Intended label:\*\*\s*`([a-z]+)`,\s*meaning (.*?)\s*$", text, re.M)
        vals = re.search(r"\*\*Old value:\*\*\s*`(.*?)`\s+\*\*New value:\*\*\s*`(.*?)`", text)
        r = by_no[p.stem]
        groups.append({
            "no": p.stem, "event_id": r["event_id"], "label": lab.group(1), "meaning": lab.group(2),
            "fact": _field(text, "Fact"), "old": vals.group(1) if vals else "", "new": vals.group(2) if vals else "",
            "existing": f[0][1] if f else "", "newpage": f[1][1] if len(f) > 1 else "",
        })
    return groups


def build(cfg, batch: str) -> Path:
    ann = cfg.path("annotation")
    d = ann / batch
    if (d / "events").exists():
        data = {
            "batch": batch, "kind": "impact",
            "title": f"Impact review · {batch}",
            "columns": ["item_id", "event_no", "doc_id", "answer", "note"],
            "guide": (ann / "GUIDELINES.md").read_text(encoding="utf-8"),
            "groups": parse_impact_batch(d),
        }
    else:
        data = {
            "batch": batch, "kind": "synthetic",
            "title": f"Synthetic label check · {batch}",
            "columns": ["item_no", "event_id", "intended_label", "label_correct", "reads_naturally", "note"],
            "guide": (d / "README.md").read_text(encoding="utf-8"),
            "groups": parse_synthetic_batch(d),
        }
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.replace("__TITLE__", data["title"]).replace("__DATA__", payload)
    out = d / "review.html"
    out.write_text(html, encoding="utf-8", newline="\n")
    return out


TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<style>
:root{--bg:#f7f7f5;--panel:#fff;--ink:#1d1d1b;--muted:#6b6b66;--line:#e2e1dc;--accent:#2f5d8a;--accent-ink:#fff;
--yes:#2e7d4f;--no:#b3412f;--unsure:#a07514;--add:#e6f4ea;--del:#fbe9e7;--mark:#fff1a8;--mark2:#cfe8ff;--code:#f1f0ec}
@media (prefers-color-scheme:dark){:root{--bg:#161615;--panel:#1f1f1d;--ink:#ecebe6;--muted:#a3a29b;--line:#34332f;
--accent:#7fb0e0;--accent-ink:#0f1a26;--yes:#6cc28f;--no:#ec8a78;--unsure:#e2b84d;--add:#1d3324;--del:#3a2220;
--mark:#5a4d0f;--mark2:#1d3d5c;--code:#272724}}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header{position:sticky;top:0;z-index:5;background:var(--panel);border-bottom:1px solid var(--line);padding:10px 16px;
display:flex;flex-wrap:wrap;gap:10px;align-items:center}
header h1{font-size:16px;margin:0 8px 0 0;font-weight:600}
.prog{flex:1;min-width:140px;height:8px;background:var(--line);border-radius:4px;overflow:hidden}
.prog>div{height:100%;background:var(--accent);width:0}
.count{color:var(--muted);font-variant-numeric:tabular-nums;font-size:13px}
input[type=text],textarea{font:inherit;color:var(--ink);background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:6px 8px}
button{font:inherit;cursor:pointer;border:1px solid var(--line);background:var(--panel);color:var(--ink);border-radius:6px;padding:6px 12px}
button:hover{border-color:var(--accent)}
button.primary{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.wrap{display:grid;grid-template-columns:230px 1fr;min-height:calc(100% - 58px)}
nav{border-right:1px solid var(--line);overflow:auto;max-height:calc(100vh - 58px);position:sticky;top:58px;padding:8px}
nav button{display:flex;width:100%;text-align:left;border:0;border-radius:6px;padding:6px 8px;gap:8px;align-items:center;font-size:14px}
nav button.cur{background:var(--code)}
.dot{width:10px;height:10px;border-radius:50%;border:2px solid var(--muted);flex:none}
.dot.part{border-color:var(--unsure);background:linear-gradient(90deg,var(--unsure) 50%,transparent 50%)}
.dot.done{border-color:var(--yes);background:var(--yes)}
main{padding:20px 24px 80px;max-width:1100px;width:100%}
.card{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:16px;margin:0 0 16px}
.meta{color:var(--muted);font-size:13px}
h2{font-size:20px;margin:0 0 4px}h3{font-size:15px;margin:0 0 8px}
pre{background:var(--code);border-radius:8px;padding:12px;overflow:auto;white-space:pre-wrap;word-break:break-word;
font:13px/1.45 ui-monospace,SFMono-Regular,Consolas,monospace;margin:8px 0 0;max-height:60vh}
.diff .a{background:var(--add);display:block}.diff .d{background:var(--del);display:block}
mark{background:var(--mark);color:inherit;border-radius:2px}mark.n{background:var(--mark2)}
.q{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.q .lbl{font-weight:600;margin-right:4px}
.opt{min-width:72px}
.opt.sel[data-v=yes]{background:var(--yes);border-color:var(--yes);color:#fff}
.opt.sel[data-v=no]{background:var(--no);border-color:var(--no);color:#fff}
.opt.sel[data-v=unsure]{background:var(--unsure);border-color:var(--unsure);color:#fff}
.note{width:100%;min-height:38px;resize:vertical}
.tools{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-top:8px}
.chip{font:12px ui-monospace,Consolas,monospace;padding:2px 8px;border-radius:999px}
.badge{display:inline-block;padding:2px 10px;border-radius:999px;background:var(--accent);color:var(--accent-ink);font-weight:600}
.pager{display:flex;justify-content:space-between;margin-top:8px}
dialog{max-width:860px;width:92vw;border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--ink)}
dialog pre{max-height:70vh}
.warn{color:var(--no);font-size:13px}
@media (max-width:760px){.wrap{grid-template-columns:1fr}nav{position:static;max-height:none;border-right:0;border-bottom:1px solid var(--line);
display:flex;overflow-x:auto}nav button{width:auto;flex:none}main{padding:16px}}
</style>
</head>
<body>
<header>
  <h1 id="ttl"></h1>
  <input type="text" id="who" placeholder="Your name (required for download)" aria-label="Reviewer name" size="22">
  <div class="prog" aria-hidden="true"><div id="bar"></div></div>
  <span class="count" id="cnt"></span>
  <button id="bGuide">Guidelines</button>
  <button id="bImport">Load answers</button>
  <button id="bDl" class="primary">Download CSV</button>
  <input type="file" id="file" accept=".csv" hidden>
</header>
<div class="wrap"><nav id="nav" aria-label="Items"></nav><main id="main"></main></div>
<dialog id="dlg"><div class="pager"><h3>Guidelines</h3><button id="bClose">Close</button></div><pre id="guide"></pre></dialog>
<script type="application/json" id="data">__DATA__</script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const KEY = 'kms-review:' + D.batch;
let S = {reviewer:'', answers:{}, cur:0};
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s) S = Object.assign(S, s); } catch(e) {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch(e) {} };
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const reEsc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const $ = id => document.getElementById(id);
$('ttl').textContent = D.title; $('guide').textContent = D.guide; $('who').value = S.reviewer;
$('who').oninput = e => { S.reviewer = e.target.value.trim(); save(); };
$('bGuide').onclick = () => $('dlg').showModal(); $('bClose').onclick = () => $('dlg').close();

// ---- items and completion
const units = [];  // one answer unit per CSV row
D.groups.forEach((g, gi) => {
  if (D.kind === 'impact') g.items.forEach(it => units.push({id: it.item_id, gi, need: ['answer']}));
  else units.push({id: g.no, gi, need: ['label_correct', 'reads_naturally']});
});
const ans = id => S.answers[id] || (S.answers[id] = {});
const isDone = u => u.need.every(k => (S.answers[u.id] || {})[k]);
function groupState(gi) { const us = units.filter(u => u.gi === gi); const n = us.filter(isDone).length;
  return n === 0 ? '' : n === us.length ? 'done' : 'part'; }
function refresh() {
  const n = units.filter(isDone).length;
  $('cnt').textContent = n + ' / ' + units.length + ' answered';
  $('bar').style.width = (100 * n / units.length) + '%';
  [...$('nav').children].forEach((b, i) => { b.classList.toggle('cur', i === S.cur);
    b.querySelector('.dot').className = 'dot ' + groupState(i); });
}
$('nav').innerHTML = D.groups.map((g, i) => '<button data-i="' + i + '"><span class="dot"></span><span>' +
  esc(D.kind === 'impact' ? 'Event ' + g.no + ' · ' + g.items.length : 'Item ' + g.no + ' · ' + g.label) + '</span></button>').join('');
$('nav').onclick = e => { const b = e.target.closest('button'); if (b) show(+b.dataset.i); };

// ---- text helpers
function highlight(text, terms) {  // terms: [[string, cls]]
  let html = esc(text);
  terms.filter(t => t[0] && t[0].length > 1).sort((a, b) => b[0].length - a[0].length).forEach(([t, cls]) => {
    html = html.replace(new RegExp(reEsc(esc(t)), 'gi'), m => '<mark' + (cls ? ' class="' + cls + '"' : '') + '>' + m + '</mark>');
  });
  return html;
}
function diffHtml(text) {
  return text.split('\n').map(l => {
    const e = esc(l);
    if (l.startsWith('+') && !l.startsWith('+++')) return '<span class="a">' + e + '</span>';
    if (l.startsWith('-') && !l.startsWith('---')) return '<span class="d">' + e + '</span>';
    return e + '\n';
  }).join('');
}
function changedTerms(text) {  // inline code, flags and long tokens from changed lines
  const out = new Set();
  text.split('\n').filter(l => /^[+-](?![+-]{2})/.test(l)).forEach(l => {
    (l.match(/`([^`]{2,60})`/g) || []).forEach(m => out.add(m.slice(1, -1)));
    (l.match(/--[a-z][\w-]+/g) || []).forEach(m => out.add(m));
  });
  return [...out].slice(0, 14);
}
const choice = (id, field, opts, label) => '<div class="q"><span class="lbl">' + esc(label) + '</span>' +
  opts.map(o => '<button class="opt' + ((S.answers[id] || {})[field] === o ? ' sel' : '') + '" data-id="' + esc(id) +
  '" data-f="' + field + '" data-v="' + o + '">' + o + '</button>').join('') + '</div>';
const noteBox = id => '<textarea class="note" data-id="' + esc(id) + '" placeholder="Note (optional, recommended when unsure or no)">' +
  esc((S.answers[id] || {}).note || '') + '</textarea>';

// ---- views
function show(i) {
  S.cur = Math.max(0, Math.min(D.groups.length - 1, i)); save();
  const g = D.groups[S.cur]; const m = $('main');
  const pager = '<div class="pager"><button data-go="-1">← Previous</button><button data-go="1">Next →</button></div>';
  if (D.kind === 'impact') {
    const terms = changedTerms(g.change.text);
    let h = '<div class="card"><div class="meta">Event ' + g.no + ' · ' + esc(g.date) + '</div><h2>' + esc(g.title) + '</h2>' +
      '<div class="meta">Trigger: ' + esc(g.trigger.replace(/`/g, '')) + '</div>' +
      '<h3 style="margin-top:12px">What changed in the trigger</h3>' +
      (g.change.lang === 'diff' ? '<pre class="diff">' + diffHtml(g.change.text) + '</pre>' : '<pre>' + esc(g.change.text) + '</pre>') + '</div>' +
      '<p class="meta">For each document below (as it was <b>before</b> the change): <b>Does this document need to be changed because of the change in the trigger?</b></p>';
    g.items.forEach((it, k) => {
      h += '<div class="card" id="c' + it.item_id + '"><div class="meta">Document ' + (k + 1) + ' of ' + g.items.length +
        ' · item ' + it.item_id + '</div><h3>' + esc(it.doc_id) + '</h3>' +
        choice(it.item_id, 'answer', ['yes', 'no', 'unsure'], 'Needs change?') + noteBox(it.item_id) +
        '<details><summary>Show document (' + it.text.length.toLocaleString() + ' characters)</summary>' +
        '<div class="tools"><input type="text" class="find" data-k="' + k + '" placeholder="Search this document" size="24">' +
        terms.map(t => '<button class="chip" data-k="' + k + '" data-t="' + esc(t) + '">' + esc(t) + '</button>').join('') +
        '<span class="meta hits" id="h' + k + '"></span></div><pre id="d' + k + '">' + esc(it.text) + '</pre></details></div>';
    });
    m.innerHTML = h + pager;
    m.querySelectorAll('.find').forEach(inp => inp.oninput = () => find(+inp.dataset.k, inp.value));
    m.querySelectorAll('.chip').forEach(b => b.onclick = () => { const k = +b.dataset.k;
      const inp = m.querySelector('.find[data-k="' + k + '"]'); inp.value = b.dataset.t; find(k, b.dataset.t); });
  } else {
    const t = [[g.old, ''], [g.new, 'n']];
    m.innerHTML = '<div class="card"><div class="meta">Item ' + g.no + ' · ' + esc(g.event_id) + '</div>' +
      '<p>Intended label: <span class="badge">' + esc(g.label) + '</span> — the new page ' + esc(g.meaning) + '</p>' +
      '<p><b>Fact:</b> ' + esc(g.fact) + '<br><b>Old value:</b> <mark>' + esc(g.old) + '</mark> &nbsp; <b>New value:</b> <mark class="n">' + esc(g.new) + '</mark></p>' +
      choice(g.no, 'label_correct', ['yes', 'no', 'unsure'], 'Label correct?') +
      choice(g.no, 'reads_naturally', ['yes', 'no'], 'Reads like a real docs page?') + noteBox(g.no) + '</div>' +
      '<div class="card"><h3>Existing text</h3><pre>' + highlight(g.existing, t) + '</pre></div>' +
      '<div class="card"><h3>New page</h3><pre>' + highlight(g.newpage, t) + '</pre></div>' + pager;
  }
  m.querySelectorAll('.opt').forEach(b => b.onclick = () => {
    ans(b.dataset.id)[b.dataset.f] = b.dataset.v; save();
    b.parentElement.querySelectorAll('.opt').forEach(x => x.classList.toggle('sel', x === b)); refresh(); });
  m.querySelectorAll('.note').forEach(t => t.oninput = () => { ans(t.dataset.id).note = t.value; save(); });
  m.querySelectorAll('[data-go]').forEach(b => b.onclick = () => { show(S.cur + +b.dataset.go); window.scrollTo(0, 0); });
  refresh();
}
function find(k, q) {
  const g = D.groups[S.cur]; const pre = $('d' + k); const it = g.items[k];
  if (!q || q.length < 2) { pre.innerHTML = esc(it.text); $('h' + k).textContent = ''; return; }
  pre.innerHTML = highlight(it.text, [[q, '']]);
  const n = pre.querySelectorAll('mark').length;
  $('h' + k).textContent = n + ' match' + (n === 1 ? '' : 'es');
  const first = pre.querySelector('mark'); if (first) first.scrollIntoView({block: 'center', behavior: 'smooth'});
}
document.addEventListener('keydown', e => {
  if (e.target.matches('input,textarea')) return;
  if (e.key === 'ArrowRight') show(S.cur + 1); if (e.key === 'ArrowLeft') show(S.cur - 1);
});

// ---- CSV
const cell = v => { v = v == null ? '' : String(v); return /[",\n\r]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; };
function rows() {
  const out = [];
  D.groups.forEach(g => {
    if (D.kind === 'impact') g.items.forEach(it => { const a = S.answers[it.item_id] || {};
      out.push([it.item_id, g.no, it.doc_id, a.answer || '', a.note || '']); });
    else { const a = S.answers[g.no] || {};
      out.push([g.no, g.event_id, g.label, a.label_correct || '', a.reads_naturally || '', a.note || '']); }
  });
  return out;
}
$('bDl').onclick = () => {
  if (!S.reviewer) { alert('Please type your name first (top bar).'); $('who').focus(); return; }
  const missing = units.length - units.filter(isDone).length;
  if (missing && !confirm(missing + ' item(s) are not answered yet. Download anyway?')) return;
  const csv = '﻿' + [D.columns, ...rows()].map(r => r.map(cell).join(',')).join('\r\n') + '\r\n';
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([csv], {type: 'text/csv;charset=utf-8'}));
  a.download = 'answers_' + S.reviewer.replace(/[^\w\-]+/g, '_') + '.csv'; a.click();
};
function parseCsv(t) {
  const out = []; let row = [], f = '', q = false;
  t = t.replace(/^﻿/, '');
  for (let i = 0; i < t.length; i++) { const c = t[i];
    if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
    else if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; }
    else if (c === '\n') { row.push(f.replace(/\r$/, '')); out.push(row); row = []; f = ''; } else f += c; }
  if (f || row.length) { row.push(f); out.push(row); }
  return out;
}
$('bImport').onclick = () => $('file').click();
$('file').onchange = async e => {
  const f = e.target.files[0]; if (!f) return;
  const [head, ...body] = parseCsv(await f.text()); const ix = n => head.indexOf(n);
  let n = 0;
  body.forEach(r => { if (!r.length || !r[0]) return;
    if (D.kind === 'impact') { const id = r[ix('item_id')]; if (!units.some(u => u.id === id)) return;
      Object.assign(ans(id), {answer: (r[ix('answer')] || '').trim().toLowerCase(), note: r[ix('note')] || ''}); n++; }
    else { const g = D.groups.find(g => g.event_id === r[ix('event_id')]); if (!g) return;
      Object.assign(ans(g.no), {label_correct: (r[ix('label_correct')] || '').trim().toLowerCase(),
        reads_naturally: (r[ix('reads_naturally')] || '').trim().toLowerCase(), note: r[ix('note')] || ''}); n++; } });
  save(); show(S.cur); alert('Loaded ' + n + ' answers from ' + f.name); e.target.value = '';
};
show(S.cur || 0);
</script>
</body>
</html>
"""
