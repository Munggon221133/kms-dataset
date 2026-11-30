# Incoming document `syn-09a491fe95ae3d6d-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A pod is in the Guaranteed QoS class when requests and limits are specified and equal.
- Value in the knowledge base: `requests are equal to limits`
- Value in this document: `requests are at least half of limits`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-09a491fe95ae3d6d-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
     - section "cpu management policies > static policy", block p15  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p15`)
     - section "cpu management policies > static policy", block p17  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p17`)
   - `existing_knowledge_base/tasks/administer-cluster/out-of-resource.md`
     - section "evicting end user pods", block l4  (`content/en/docs/tasks/administer-cluster/out-of-resource.md#evicting-end-user-pods#l4`)
   - `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes and policies > pod interactions with topology manager policies", block p10  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p10`)
     - section "topology manager scopes and policies > pod interactions with topology manager policies", block p8  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p8`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

