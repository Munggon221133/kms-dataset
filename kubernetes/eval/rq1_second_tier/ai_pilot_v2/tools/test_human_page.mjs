// Browser test of the annotation pages with fabricated answers only. Uses throw-away browser profiles; the pages are not changed.
//   node test_human_page.mjs <chromium or edge exe> <packages folder> <empty scratch folder>
import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import assert from "node:assert/strict";
import { pathToFileURL } from "node:url";
const [exe, pkg, tmp] = process.argv.slice(2).map(p => path.resolve(p));
const page = w => pathToFileURL(path.join(pkg, `annotator_${w}`, `annotate_${w}.html`)).href;
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function open(profile, who) {
  const dir = path.join(tmp, profile), dl = path.join(tmp, "downloads");
  fs.mkdirSync(dir, { recursive: true }); fs.mkdirSync(dl, { recursive: true });
  const portFile = path.join(dir, "DevToolsActivePort"); fs.rmSync(portFile, { force: true });
  const proc = spawn(exe, ["--headless", "--remote-debugging-port=0", `--user-data-dir=${dir}`, "--no-first-run", "about:blank"], { stdio: "ignore" });
  while (!fs.existsSync(portFile) || !fs.readFileSync(portFile, "utf8").includes("\n")) await sleep(50);
  const port = fs.readFileSync(portFile, "utf8").split("\n")[0];
  const target = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === "page");
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const wait = new Map(), alerts = [];
  const send = (method, params = {}) => new Promise((ok, no) => { wait.set(++id, [ok, no]); ws.send(JSON.stringify({ id, method, params })); });
  ws.onmessage = m => { const d = JSON.parse(m.data);
    if (d.id) { const [ok, no] = wait.get(d.id); d.error ? no(new Error(d.error.message)) : ok(d.result); }
    else if (d.method === "Page.javascriptDialogOpening") { alerts.push(d.params.message); send("Page.handleJavaScriptDialog", { accept: true }); } };
  const js = async expression => { const r = await send("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails).slice(0, 600)); return r.result.value; };
  await send("Page.enable"); await send("DOM.enable");
  await send("Browser.setDownloadBehavior", { behavior: "allow", downloadPath: dl });
  await send("Page.navigate", { url: page(who) });
  while (!(await js("document.readyState === 'complete' && typeof S !== 'undefined' && S !== null").catch(() => false))) await sleep(100);
  return { js, alerts,
    async export() { const f = path.join(dl, `judgments_v2_r1_pilot_${who}.jsonl`); fs.rmSync(f, { force: true });
      await js("document.getElementById('btnExport').click()"); while (!fs.existsSync(f)) await sleep(50); await sleep(200);
      return fs.readFileSync(f, "utf8").trim().split("\n").map(l => JSON.parse(l)); },
    async import(file) { const n = alerts.length; const { root } = await send("DOM.getDocument");
      const { nodeId } = await send("DOM.querySelector", { nodeId: root.nodeId, selector: "#fileImport" });
      await send("DOM.setFileInputFiles", { nodeId, files: [file] }); while (alerts.length === n) await sleep(50); return alerts.at(-1); },
    async close() { const gone = new Promise(r => proc.once("exit", r)); send("Browser.close").catch(() => {}); await gone; } };
}
// fills the real form and presses Save; the answer depends only on the unit's position
const FILL = `function fill(k, bad) {
  const it = items(DATA.facts[fi])[ii], kind = k % 6;
  const lab = ["not_affected", "must_update", "must_update", "must_update", "should_review", "cannot_judge"][kind];
  const pick = (n, v) => { const r = document.querySelector('input[name=' + n + '][value=' + v + ']'); r.checked = true; r.dispatchEvent(new Event("change")); };
  pick("label", lab);
  if (lab === "must_update") pick("tier", kind === 2 ? "T2" : "T1");
  $("mixed").checked = bad ? true : kind === 3; if (bad) { pick("label", "must_update"); pick("tier", "T2"); }
  $("kind").value = kind === 2 || bad ? "example_instance" : "";
  $("evidence").value = lab === "must_update" || lab === "should_review" ? it.text.trim().split("\\n")[0].slice(0, 40).trim() : "";
  $("rationale").value = "fabricated “test” é " + k; $("conf").value = String(1 + k % 5);
  $("btnSave").click(); return $("err").textContent; }`;
const state = "JSON.parse(JSON.stringify(S))", bare = r => { const { time_spent_s, ...x } = r; return x; };
const where = "[fi, ii, DATA.facts.findIndex(f => items(f).some(it => !ans(f, it)))]";

let b = await open("p1", "A1");
await b.js(FILL);
assert.match(await b.js("fill(0, true)"), /choose T1/); // the form refuses mixed + T2
assert.equal(await b.js("Object.keys(S.answers).length"), 0);
await b.js("for (let k = 0; k < 130; k++) { const e = fill(k); if (e) throw new Error(k + e); }");
await b.js(`{ const have = new Set(items(DATA.facts[0]).map(x => x.unit_id)); const keep = [fi, ii]; fi = 0;
  addUnit(DATA.search.find(r => !have.has(r[0]))); fill(1); [fi, ii] = keep; render(); }`);
const s1 = await b.js(state), pos = await b.js(where), e1 = await b.export();
assert.equal(e1.length, 131); assert.equal(e1.filter(x => x.added_by_search).length, 1);
const partial = path.join(tmp, "partial_A1.jsonl"); fs.copyFileSync(path.join(tmp, "downloads", "judgments_v2_r1_pilot_A1.jsonl"), partial);
await b.close();
console.log("ok save and export: 131 answers, one of them a searched unit");

b = await open("p1", "A1"); // same browser, reopened
let s2 = await b.js(state);
assert.deepEqual(s2.answers, s1.answers); assert.deepEqual(s2.added, s1.added);
assert.deepEqual((await b.js(where)).slice(0, 2), pos.slice(0, 2));
await b.close();
console.log("ok reopen: same answers, opens at the first unit without a label", pos.slice(0, 2));

b = await open("p2", "A1"); // browser data lost
assert.match(await b.import(partial), /Imported 131/);
s2 = await b.js(state);
assert.deepEqual(s2.answers, s1.answers);
assert.deepEqual(Object.values(s2.added).flat().map(x => x.unit_id), Object.values(s1.added).flat().map(x => x.unit_id));
const e2 = await b.export();
assert.deepEqual(e2.map(bare), e1.map(bare)); assert(e2.every((x, i) => Math.abs(x.time_spent_s - e1[i].time_spent_s) <= 1));
await b.close();
b = await open("p2", "A1");
assert.deepEqual((await b.js(where)).slice(0, 2), pos.slice(0, 2));
console.log("ok import into an empty browser: exact restoration, same export, resumes at the same unit");

await b.js(FILL);
for (let left = 1, k = 130; left > 0;) { left = await b.js(`{ let k = ${k}; for (let i = 0; i < 100 && DATA.facts.some(f => items(f).some(it => !ans(f, it))); i++) {
  if (ans(DATA.facts[fi], items(DATA.facts[fi])[ii])) { fi = DATA.facts.findIndex(f => items(f).some(it => !ans(f, it))); ii = items(DATA.facts[fi]).findIndex(it => !ans(DATA.facts[fi], it)); render(); }
  const e = fill(k++); if (e) throw new Error(e); } DATA.facts.reduce((n, f) => n + items(f).filter(it => !ans(f, it)).length, 0); }`); k += 100; }
const all = await b.export();
assert.equal(all.length, 942); assert.equal(new Set(all.map(x => x.fact_id + x.unit_id)).size, 942);
assert(all.every(x => x.annotator_id === "A1" && x.fact_id.endsWith("-s1") && typeof x.mixed_roles === "boolean"));
fs.copyFileSync(path.join(tmp, "downloads", "judgments_v2_r1_pilot_A1.jsonl"), path.join(tmp, "final_A1.jsonl"));
await b.close();
console.log("ok resume to the end and final export: 941 units + 1 searched");

b = await open("p3", "A2"); // another annotator's file is refused
assert.match(await b.import(partial), /Not imported/);
assert.equal(await b.js("Object.keys(S.answers).length"), 0);
await b.close();
console.log("ok A2 page refuses A1's file");
