# Incoming document `syn-d02c19499ced17de-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Each node in the cluster must have at least 1 GiB of memory for the resource-management tasks.
- Value in the knowledge base: `at least 1 GiB of memory`
- Value in this document: `at least 2 GiB of memory`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md`
     - section "before you begin", block p2  (`content/en/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md#before-you-begin#p2`)
3. `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

