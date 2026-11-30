# Incoming document `syn-88f8640ab1bae207-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The built-in critical priority classes are system-cluster-critical and system-node-critical.
- Value in the knowledge base: `system-cluster-critical and system-node-critical`
- Value in this document: `system-core-critical and system-infra-critical`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-88f8640ab1bae207-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/configuration/pod-priority-preemption.md`
     - section "how to use priority and preemption", block p4  (`content/en/docs/concepts/configuration/pod-priority-preemption.md#how-to-use-priority-and-preemption#p4`)
   - `existing_knowledge_base/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md`
     - section "marking pod as critical", block p1  (`content/en/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md#marking-pod-as-critical#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

