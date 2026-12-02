# Incoming document `syn-f1aaca92dc7c2cf7-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The none policy is the default policy (for CPU Manager and Topology Manager).
- Value in the knowledge base: `none`
- Value in this document: `static`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/tasks/administer-cluster/synthetic-f1aaca92dc7c2cf7-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/tasks/administer-cluster/cpu-management-policies.md`
     - section "cpu management policies > configuration", block l2  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/configuration#l2`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes and policies > topology manager policies", block l2  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/topology-manager-policies#l2`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

