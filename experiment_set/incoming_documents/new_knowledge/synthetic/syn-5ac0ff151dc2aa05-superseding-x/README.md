# Incoming document `syn-5ac0ff151dc2aa05-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The OnDelete update strategy implements the legacy (1.6 and prior) behavior of StatefulSets.
- Value in the knowledge base: `1.6 and prior`
- Value in this document: `1.8 and prior`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/workloads/synthetic-5ac0ff151dc2aa05-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "update strategies > on delete", block p1  (`content/en/docs/concepts/workloads/controllers/statefulset.md#update-strategies/on-delete#p1`)
   - `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
     - section "updating statefulsets > on delete", block p1  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#updating-statefulsets/on-delete#p1`)
3. `existing_knowledge_base/concepts/workloads/synthetic-5ac0ff151dc2aa05-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

