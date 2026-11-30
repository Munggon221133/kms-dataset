# Incoming document `syn-0aecc59dd8ba29a3-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Kubernetes assigns a cluster IP for a dual-stack Service from the first configured service-cluster-ip-range and sets .spec.ipFamilyPolicy to SingleStack.
- Value in the knowledge base: `first configured `service-cluster-ip-range``
- New information it adds: How to read the Service address fields, request a specific clusterIP, troubleshoot allocation errors, and patch ipFamilyPolicy on an existing Service.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/network/synthetic-0aecc59dd8ba29a3-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "services > dual stack service configuration scenarios > dual stack options on new services", block l1  (`content/en/docs/concepts/services-networking/dual-stack.md#services/dual-stack-service-configuration-scenarios/dual-stack-options-on-new-services#l1`) in `existing_knowledge_base/concepts/services-networking/dual-stack.md`
   - section "validate services", block p1  (`content/en/docs/tasks/network/validate-dual-stack.md#validate-services#p1`) in `existing_knowledge_base/tasks/network/validate-dual-stack.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

