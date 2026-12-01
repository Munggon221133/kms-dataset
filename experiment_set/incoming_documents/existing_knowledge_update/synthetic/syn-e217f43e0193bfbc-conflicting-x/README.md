# Incoming document `syn-e217f43e0193bfbc-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The cluster must have at least 1 CPU available to run the task examples.
- Value in the knowledge base: `at least 1 CPU`
- Value in this document: `at least 4 CPUs`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
     - section "before you begin", block p2  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#before-you-begin#p2`)
     - section "specify a cpu request and a cpu limit", block p18  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#specify-a-cpu-request-and-a-cpu-limit#p18`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

