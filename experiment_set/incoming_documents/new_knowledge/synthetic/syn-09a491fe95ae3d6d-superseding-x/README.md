# Incoming document `syn-09a491fe95ae3d6d-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A pod is in the Guaranteed QoS class when requests and limits are specified and equal.
- Value in the knowledge base: `requests are equal to limits`
- Value in this document: `requests are at least half of limits`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-09a491fe95ae3d6d-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
     - section "cpu management policies > static policy", block p15  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p15`)
     - section "cpu management policies > static policy", block p17  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p17`)
   - `existing_knowledge_base/tasks/administer-cluster/out-of-resource.md`
     - section "evicting end user pods", block l4  (`content/en/docs/tasks/administer-cluster/out-of-resource.md#evicting-end-user-pods#l4`)
   - `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes and policies > pod interactions with topology manager policies", block p10  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p10`)
     - section "topology manager scopes and policies > pod interactions with topology manager policies", block p8  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p8`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-09a491fe95ae3d6d-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

