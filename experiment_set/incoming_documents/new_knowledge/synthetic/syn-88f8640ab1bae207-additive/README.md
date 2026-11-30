# Incoming document `syn-88f8640ab1bae207-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The built-in critical priority classes are system-cluster-critical and system-node-critical.
- Value in the knowledge base: `system-cluster-critical and system-node-critical`
- New information it adds: Explains how to verify the built-in priority classes with kubectl, that they live in the scheduling.k8s.io API group and are reserved for kube-system, and how to audit which Pods use critical priority.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-88f8640ab1bae207-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "how to use priority and preemption", block p4  (`content/en/docs/concepts/configuration/pod-priority-preemption.md#how-to-use-priority-and-preemption#p4`) in `existing_knowledge_base/concepts/configuration/pod-priority-preemption.md`
   - section "marking pod as critical", block p1  (`content/en/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md#marking-pod-as-critical#p1`) in `existing_knowledge_base/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

