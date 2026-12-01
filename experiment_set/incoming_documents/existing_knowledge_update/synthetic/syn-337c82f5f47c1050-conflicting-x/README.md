# Incoming document `syn-337c82f5f47c1050-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Restart back-off delay grows exponentially (10s, 20s, 40s ...).
- Value in the knowledge base: `40s`
- Value in this document: `30s (sequence 10s, 20s, 30s)`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/workloads/controllers/job.md`
     - section "handling pod and container failures > pod backoff failure policy", block p1  (`content/en/docs/concepts/workloads/controllers/job.md#handling-pod-and-container-failures/pod-backoff-failure-policy#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

