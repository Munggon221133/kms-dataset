# Incoming document `syn-77c31d3527fe1492-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The .spec.selector must match .spec.template.metadata.labels.
- Value in the knowledge base: `.spec.template.metadata.labels`
- New information it adds: How controllers find Pods through selectors, including label design, matchExpressions, overlapping selectors, adoption and release of Pods, and kubectl commands to inspect matches.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/workloads/synthetic-77c31d3527fe1492-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "writing a daemonset spec > pod selector", block p6  (`content/en/docs/concepts/workloads/controllers/daemonset.md#writing-a-daemonset-spec/pod-selector#p6`) in `existing_knowledge_base/concepts/workloads/controllers/daemonset.md`
   - section "writing a deployment spec > selector", block p2  (`content/en/docs/concepts/workloads/controllers/deployment.md#writing-a-deployment-spec/selector#p2`) in `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
   - section "writing a replicaset manifest > pod selector", block p3  (`content/en/docs/concepts/workloads/controllers/replicaset.md#writing-a-replicaset-manifest/pod-selector#p3`) in `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
   - section "writing a replicationcontroller spec > pod selector", block p2  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#writing-a-replicationcontroller-spec/pod-selector#p2`) in `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
   - section "pod selector", block p1  (`content/en/docs/concepts/workloads/controllers/statefulset.md#pod-selector#p1`) in `existing_knowledge_base/concepts/workloads/controllers/statefulset.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

