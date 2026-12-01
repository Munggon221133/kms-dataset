# Incoming document `syn-e11a0c2d5a976588-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The name of the default scheduler is `default-scheduler`.
- Value in the knowledge base: `default-scheduler`
- Value in this document: `kube-default-scheduler`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/extend-kubernetes/synthetic-e11a0c2d5a976588-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
     - section "affinity and anti affinity > node affinity > node affinity per scheduling profile", block p6  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#affinity-and-anti-affinity/node-affinity/node-affinity-per-scheduling-profile#p6`)
   - `existing_knowledge_base/reference/scheduling/config.md`
     - section "scheduling plugins > multiple profiles", block p5  (`content/en/docs/reference/scheduling/config.md#scheduling-plugins/multiple-profiles#p5`)
     - section "scheduling plugins > multiple profiles", block p6  (`content/en/docs/reference/scheduling/config.md#scheduling-plugins/multiple-profiles#p6`)
   - `existing_knowledge_base/tasks/extend-kubernetes/configure-multiple-schedulers.md`
     - section "specify schedulers for pods", block l2  (`content/en/docs/tasks/extend-kubernetes/configure-multiple-schedulers.md#specify-schedulers-for-pods#l2`)
3. `existing_knowledge_base/tasks/extend-kubernetes/synthetic-e11a0c2d5a976588-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

