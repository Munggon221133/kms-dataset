# Incoming document `syn-09a491fe95ae3d6d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A pod is in the Guaranteed QoS class when requests and limits are specified and equal.
- Value in the knowledge base: `requests are equal to limits`
- New information it adds: Shows how to read a Pod's QoS class with kubectl, list Pods by class, inspect the node cgroup layout and oom_score_adj, and notes that init containers and LimitRange defaults can change the class.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-09a491fe95ae3d6d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "cpu management policies > static policy", block p15  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p15`) in `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
   - section "cpu management policies > static policy", block p17  (`content/en/docs/tasks/administer-cluster/cpu-management-policies.md#cpu-management-policies/static-policy#p17`) in `existing_knowledge_base/tasks/administer-cluster/cpu-management-policies.md`
   - section "evicting end user pods", block l4  (`content/en/docs/tasks/administer-cluster/out-of-resource.md#evicting-end-user-pods#l4`) in `existing_knowledge_base/tasks/administer-cluster/out-of-resource.md`
   - section "topology manager scopes and policies > pod interactions with topology manager policies", block p10  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p10`) in `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
   - section "topology manager scopes and policies > pod interactions with topology manager policies", block p8  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p8`) in `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

