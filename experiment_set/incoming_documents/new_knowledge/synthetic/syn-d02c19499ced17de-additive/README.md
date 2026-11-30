# Incoming document `syn-d02c19499ced17de-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Each node in the cluster must have at least 1 GiB of memory for the resource-management tasks.
- Value in the knowledge base: `at least 1 GiB of memory`
- New information it adds: Explains node capacity versus allocatable memory, kubelet reservations and how to size test requests, while restating the 1 GiB minimum.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-d02c19499ced17de-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#before-you-begin#p2`) in `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md`
   - section "create a pod that does not specify any memory request or limit", block p10  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#create-a-pod-that-does-not-specify-any-memory-request-or-limit#p10`) in `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md`
   - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md#before-you-begin#p2`) in `existing_knowledge_base/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

