# Incoming document `syn-86a681c8352a0d56-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: By default, pod deletes are graceful with a grace period of 30 seconds.
- Value in the knowledge base: `30 seconds`
- Value in this document: `90 seconds`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/pod-priority-preemption.md`
     - section "troubleshooting > pods are preempted but the preemptor is not scheduled", block p1  (`content/en/docs/concepts/configuration/pod-priority-preemption.md#troubleshooting/pods-are-preempted-but-the-preemptor-is-not-scheduled#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

