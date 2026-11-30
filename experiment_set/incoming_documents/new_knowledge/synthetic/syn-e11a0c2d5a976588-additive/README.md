# Incoming document `syn-e11a0c2d5a976588-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The name of the default scheduler is `default-scheduler`.
- Value in the knowledge base: `default-scheduler`
- New information it adds: Shows how to find which scheduler a pod requests and which one bound it (spec.schedulerName, Scheduled events), and how to diagnose Pending pods whose scheduler name matches no running scheduler.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/extend-kubernetes/synthetic-e11a0c2d5a976588-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "affinity and anti affinity > node affinity > node affinity per scheduling profile", block p6  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile#p6`) in `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
   - section "scheduling plugins > multiple profiles", block p5  (`content/en/docs/reference/scheduling/config.md#scheduling-plugins/multiple-profiles#p5`) in `existing_knowledge_base/reference/scheduling/config.md`
   - section "scheduling plugins > multiple profiles", block p6  (`content/en/docs/reference/scheduling/config.md#scheduling-plugins/multiple-profiles#p6`) in `existing_knowledge_base/reference/scheduling/config.md`
   - section "specify schedulers for pods", block l2  (`content/en/docs/tasks/extend-kubernetes/configure-multiple-schedulers.md#specify-schedulers-for-pods#l2`) in `existing_knowledge_base/tasks/extend-kubernetes/configure-multiple-schedulers.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

