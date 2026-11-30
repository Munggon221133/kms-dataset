# Incoming document `syn-e11a0c2d5a976588-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The name of the default scheduler is `default-scheduler`.
- Value in the knowledge base: `default-scheduler`
- Value in this document: `kube-scheduler`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/extend-kubernetes/synthetic-e11a0c2d5a976588-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
     - section "affinity and anti affinity > node affinity > node affinity per scheduling profile", block p6  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile#p6`)
   - `existing_knowledge_base/reference/scheduling/config.md`
     - section "scheduling plugins > multiple profiles", block p5  (`content/en/docs/reference/scheduling/config.md#scheduling-plugins/multiple-profiles#p5`)
     - section "scheduling plugins > multiple profiles", block p6  (`content/en/docs/reference/scheduling/config.md#scheduling-plugins/multiple-profiles#p6`)
   - `existing_knowledge_base/tasks/extend-kubernetes/configure-multiple-schedulers.md`
     - section "specify schedulers for pods", block l2  (`content/en/docs/tasks/extend-kubernetes/configure-multiple-schedulers.md#specify-schedulers-for-pods#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

