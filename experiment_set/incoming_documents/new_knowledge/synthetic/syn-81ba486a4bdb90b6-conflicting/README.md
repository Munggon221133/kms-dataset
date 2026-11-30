# Incoming document `syn-81ba486a4bdb90b6-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Service Catalog installation requires kubectl/Kubernetes v1.7 or higher.
- Value in the knowledge base: `v1.7`
- Value in this document: `v1.16`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/service-catalog/synthetic-81ba486a4bdb90b6-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-helm.md`
     - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-helm.md#before-you-begin#l1`)
   - `existing_knowledge_base/tasks/service-catalog/install-service-catalog-using-sc.md`
     - section "before you begin", block l1  (`content/en/docs/tasks/service-catalog/install-service-catalog-using-sc.md#before-you-begin#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

