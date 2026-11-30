# Incoming document `syn-337c82f5f47c1050-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Restart back-off delay grows exponentially (10s, 20s, 40s ...).
- Value in the knowledge base: `40s`
- New information it adds: Explains how to diagnose restart loops using kubectl describe, exit codes, logs --previous, probe tuning and Job restart policy interaction.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-337c82f5f47c1050-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "handling pod and container failures > pod backoff failure policy", block p1  (`content/en/docs/concepts/workloads/controllers/job.md#handling-pod-and-container-failures/pod-backoff-failure-policy#p1`) in `existing_knowledge_base/concepts/workloads/controllers/job.md`
   - section "container restart policy", block p2  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#container-restart-policy#p2`) in `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

