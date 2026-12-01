# Incoming document `syn-0aecc59dd8ba29a3-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Kubernetes assigns a cluster IP for a dual-stack Service from the first configured service-cluster-ip-range and sets .spec.ipFamilyPolicy to SingleStack.
- Value in the knowledge base: `first configured `service-cluster-ip-range``
- Value in this document: `secondary configured `service-cluster-ip-range``
- It is a new page. Suggested location: `existing_knowledge_base/tasks/network/validate-dual-stack.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/services-networking/dual-stack.md`
     - section "services > dual stack service configuration scenarios > dual stack options on new services", block l1  (`content/en/docs/concepts/services-networking/dual-stack.md#services/dual-stack-service-configuration-scenarios/dual-stack-options-on-new-services#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

