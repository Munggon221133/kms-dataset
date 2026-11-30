# Incoming document `syn-e217f43e0193bfbc-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The cluster must have at least 1 CPU available to run the task examples.
- Value in the knowledge base: `at least 1 CPU`
- New information it adds: Explains capacity versus allocatable CPU, how to read allocated requests on a Node, and how to recognize an Insufficient cpu scheduling error.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-e217f43e0193bfbc-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md#before-you-begin#p2`) in `existing_knowledge_base/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`
   - section "create a pod that does not specify any cpu request or limit", block p10  (`content/en/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md#create-a-pod-that-does-not-specify-any-cpu-request-or-limit#p10`) in `existing_knowledge_base/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md`
   - section "before you begin", block p2  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#before-you-begin#p2`) in `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
   - section "specify a cpu request and a cpu limit", block p18  (`content/en/docs/tasks/configure-pod-container/assign-cpu-resource.md#specify-a-cpu-request-and-a-cpu-limit#p18`) in `existing_knowledge_base/tasks/configure-pod-container/assign-cpu-resource.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

