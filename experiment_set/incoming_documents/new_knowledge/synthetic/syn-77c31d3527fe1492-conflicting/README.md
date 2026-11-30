# Incoming document `syn-77c31d3527fe1492-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The .spec.selector must match .spec.template.metadata.labels.
- Value in the knowledge base: `.spec.template.metadata.labels`
- Value in this document: `.spec.template.spec.selectorLabels`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-77c31d3527fe1492-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (5)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
     - section "writing a daemonset spec > pod selector", block p6  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/pod-selector#p6`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "writing a deployment spec > selector", block p2  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/selector#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
     - section "writing a replicaset manifest > pod selector", block p3  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-selector#p3`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "writing a replicationcontroller spec > pod selector", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-selector#p2`)
   - `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
     - section "pod selector", block p1  (`content/en/docs/concepts/workloads/controllers/statefulset.md#pod-selector#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

