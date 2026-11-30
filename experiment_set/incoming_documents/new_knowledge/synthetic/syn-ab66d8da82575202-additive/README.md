# Incoming document `syn-ab66d8da82575202-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: CustomResourceDefinition defaulting (OpenAPI v3.0 default keyword) is GA since Kubernetes 1.17.
- Value in the knowledge base: `1.17`
- New information it adds: Details when schema defaults are applied (on request decode, on etcd read, after mutating webhooks), that they are not persisted on read, and how nested defaults, null values and enum validation interact.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/extend-kubernetes/synthetic-ab66d8da82575202-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "choosing a method for adding custom resources > advanced features and flexibility", block t2  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#choosing-a-method-for-adding-custom-resources/advanced-features-and-flexibility#t2`) in `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
   - section "advanced topics > validation", block p4  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#advanced-topics/validation#p4`) in `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

