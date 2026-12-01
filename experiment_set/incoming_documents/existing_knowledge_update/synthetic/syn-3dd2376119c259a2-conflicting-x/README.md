# Incoming document `syn-3dd2376119c259a2-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A StatefulSet should not specify a pod.Spec.TerminationGracePeriodSeconds of 0.
- Value in the knowledge base: `0`
- Value in this document: `less than 30 (seconds)`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/run-application/force-delete-stateful-set-pod.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "deployment and scaling guarantees", block p2  (`content/en/docs/concepts/workloads/controllers/statefulset.md#deployment-and-scaling-guarantees#p2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

