# Incoming document `syn-337c82f5f47c1050-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Restart back-off delay grows exponentially (10s, 20s, 40s ...).
- Value in the knowledge base: `40s`
- Value in this document: `60s (sequence 15s, 30s, 60s)`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/synthetic-337c82f5f47c1050-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "handling pod and container failures > pod backoff failure policy", block p1  (`content/en/docs/concepts/workloads/controllers/job.md#handling-pod-and-container-failures/pod-backoff-failure-policy#p1`)
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "container restart policy", block p2  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-restart-policy#p2`)
3. `existing_knowledge_base/concepts/workloads/synthetic-337c82f5f47c1050-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

