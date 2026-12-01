# Incoming document `syn-f1aaca92dc7c2cf7-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The none policy is the default policy (for CPU Manager and Topology Manager).
- Value in the knowledge base: `none`
- Value in this document: `static`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-f1aaca92dc7c2cf7-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
     - section "cpu management policies > configuration", block l2  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/configuration#l2`)
   - `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes and policies > topology manager policies", block l2  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/topology-manager-policies#l2`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-f1aaca92dc7c2cf7-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

