# Incoming document `syn-5ac0ff151dc2aa05-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The OnDelete update strategy implements the legacy (1.6 and prior) behavior of StatefulSets.
- Value in the knowledge base: `1.6 and prior`
- Value in this document: `1.4 and prior`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-5ac0ff151dc2aa05-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "update strategies > on delete", block p1  (`content/en/docs/concepts/workloads/controllers/statefulset.md#update-strategies/on-delete#p1`)
   - `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
     - section "updating statefulsets > on delete", block p1  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#updating-statefulsets/on-delete#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

