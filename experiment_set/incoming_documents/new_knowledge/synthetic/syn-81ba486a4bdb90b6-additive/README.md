# Incoming document `syn-81ba486a4bdb90b6-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Service Catalog installation requires kubectl/Kubernetes v1.7 or higher.
- Value in the knowledge base: `v1.7`
- New information it adds: Explains how to verify a Service Catalog installation: component Deployments, aggregated APIService, broker readiness, instances/bindings and log collection.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/service-catalog/synthetic-81ba486a4bdb90b6-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-helm.md#before-you-begin#l1`) in `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-helm.md`
   - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-sc.md#before-you-begin#l1`) in `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-sc.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

