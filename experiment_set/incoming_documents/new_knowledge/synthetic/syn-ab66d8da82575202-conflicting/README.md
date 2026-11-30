# Incoming document `syn-ab66d8da82575202-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: CustomResourceDefinition defaulting (OpenAPI v3.0 default keyword) is GA since Kubernetes 1.17.
- Value in the knowledge base: `1.17`
- Value in this document: `1.20`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/synthetic-ab66d8da82575202-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
     - section "choosing a method for adding custom resources > advanced features and flexibility", block t2  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#choosing-a-method-for-adding-custom-resources/advanced-features-and-flexibility#t2`)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
     - section "advanced topics > validation", block p4  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#advanced-topics/validation#p4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

