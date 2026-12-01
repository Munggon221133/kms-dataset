# Incoming document `syn-e217f43e0193bfbc-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The cluster must have at least 1 CPU available to run the task examples.
- Value in the knowledge base: `at least 1 CPU`
- Value in this document: `at least 2 CPUs`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-e217f43e0193bfbc-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`
     - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md#before-you-begin#p2`)
     - section "create a pod that does not specify any cpu request or limit", block p10  (`content/en/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md#create-a-pod-that-does-not-specify-any-cpu-request-or-limit#p10`)
   - `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
     - section "before you begin", block p2  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#before-you-begin#p2`)
     - section "specify a cpu request and a cpu limit", block p18  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#specify-a-cpu-request-and-a-cpu-limit#p18`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-e217f43e0193bfbc-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

