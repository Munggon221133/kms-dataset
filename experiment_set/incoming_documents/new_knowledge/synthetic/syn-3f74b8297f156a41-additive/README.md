# Incoming document `syn-3f74b8297f156a41-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: A StorageClass is marked default with the annotation storageclass.kubernetes.io/is-default-class set to true.
- Value in the knowledge base: `storageclass.kubernetes.io/is-default-class`
- New information it adds: Explains how the default is applied at claim creation (empty storageClassName opts out), how to audit for multiple default classes with jq, and operational advice for default classes.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-3f74b8297f156a41-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "defaulting behavior", block p3  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p3`) in `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
   - section "persistentvolumeclaims > class", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/class#l3`) in `existing_knowledge_base/concepts/storage/persistent-volumes.md`
   - section "changing the default storageclass", block l1  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass#l1`) in `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

