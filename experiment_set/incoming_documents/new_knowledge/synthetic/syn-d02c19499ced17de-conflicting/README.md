# Incoming document `syn-d02c19499ced17de-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Each node in the cluster must have at least 1 GiB of memory for the resource-management tasks.
- Value in the knowledge base: `at least 1 GiB of memory`
- Value in this document: `at least 4 GiB of memory`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-d02c19499ced17de-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md`
     - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#before-you-begin#p2`)
     - section "create a pod that does not specify any memory request or limit", block p10  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#create-a-pod-that-does-not-specify-any-memory-request-or-limit#p10`)
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md`
     - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md#before-you-begin#p2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

