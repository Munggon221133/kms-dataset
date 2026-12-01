# Incoming document `syn-88f8640ab1bae207-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The built-in critical priority classes are system-cluster-critical and system-node-critical.
- Value in the knowledge base: `system-cluster-critical and system-node-critical`
- Value in this document: `system-addon-critical and system-kubelet-critical`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-88f8640ab1bae207-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/configuration/pod-priority-preemption.md`
     - section "how to use priority and preemption", block p4  (`content/en/docs/concepts/configuration/pod-priority-preemption.md#how-to-use-priority-and-preemption#p4`)
   - `existing_knowledge_base/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md`
     - section "marking pod as critical", block p1  (`content/en/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods.md#marking-pod-as-critical#p1`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-88f8640ab1bae207-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

