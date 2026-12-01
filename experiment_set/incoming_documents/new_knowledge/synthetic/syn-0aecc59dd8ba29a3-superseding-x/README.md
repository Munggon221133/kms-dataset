# Incoming document `syn-0aecc59dd8ba29a3-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Kubernetes assigns a cluster IP for a dual-stack Service from the first configured service-cluster-ip-range and sets .spec.ipFamilyPolicy to SingleStack.
- Value in the knowledge base: `first configured `service-cluster-ip-range``
- Value in this document: `last configured `service-cluster-ip-range``
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/network/synthetic-0aecc59dd8ba29a3-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/services-networking/dual-stack.md`
     - section "services > dual stack service configuration scenarios > dual stack options on new services", block l1  (`content/en/docs/concepts/services-networking/dual-stack.md#services/dual-stack-service-configuration-scenarios/dual-stack-options-on-new-services#l1`)
   - `existing_knowledge_base/tasks/network/validate-dual-stack.md`
     - section "validate services", block p1  (`content/en/docs/tasks/network/validate-dual-stack.md#validate-services#p1`)
3. `existing_knowledge_base/tasks/network/synthetic-0aecc59dd8ba29a3-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

