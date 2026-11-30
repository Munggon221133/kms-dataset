# Incoming document `syn-5ac0ff151dc2aa05-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The OnDelete update strategy implements the legacy (1.6 and prior) behavior of StatefulSets.
- Value in the knowledge base: `1.6 and prior`
- New information it adds: How to choose between RollingUpdate and OnDelete, stage a rollout with partition, recover a stuck rollout, and compare revisions.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-5ac0ff151dc2aa05-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "update strategies > on delete", block p1  (`content/en/docs/concepts/workloads/controllers/statefulset.md#update-strategies/on-delete#p1`) in `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
   - section "updating statefulsets > on delete", block p1  (`content/en/docs/tutorials/stateful-application/basic-stateful-set.md#updating-statefulsets/on-delete#p1`) in `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

