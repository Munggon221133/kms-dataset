# Incoming document `syn-f1aaca92dc7c2cf7-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The none policy is the default policy (for CPU Manager and Topology Manager).
- Value in the knowledge base: `none`
- New information it adds: Explains how to switch CPU Manager policies safely by draining the node and removing the cpu_manager_state file, and how to verify exclusive CPU assignment.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-f1aaca92dc7c2cf7-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "cpu management policies > configuration", block l2  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/configuration#l2`) in `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
   - section "topology manager scopes and policies > topology manager policies", block l2  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/topology-manager-policies#l2`) in `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

