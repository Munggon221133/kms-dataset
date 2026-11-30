# Incoming document `syn-65dac7ef9f785675-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: If .spec.replicas is not specified, it defaults to 1.
- Value in the knowledge base: `1`
- New information it adds: Covers scaling mechanics: status fields, kubectl scale --current-replicas, the scale subresource, HPA interaction, scaling to zero, and scale-down Pod selection order.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-65dac7ef9f785675-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "writing a replicaset manifest > replicas", block p2  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/replicas#p2`) in `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
   - section "writing a replicationcontroller spec > multiple replicas", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/multiple-replicas#p2`) in `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

