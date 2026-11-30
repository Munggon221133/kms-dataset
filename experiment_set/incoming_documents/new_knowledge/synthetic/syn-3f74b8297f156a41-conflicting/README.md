# Incoming document `syn-3f74b8297f156a41-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A StorageClass is marked default with the annotation storageclass.kubernetes.io/is-default-class set to true.
- Value in the knowledge base: `storageclass.kubernetes.io/is-default-class`
- Value in this document: `storageclass.kubernetes.io/default-class`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/synthetic-3f74b8297f156a41-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
     - section "defaulting behavior", block p3  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p3`)
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "persistentvolumeclaims > class", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/class#l3`)
   - `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`
     - section "changing the default storageclass", block l1  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass#l1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

