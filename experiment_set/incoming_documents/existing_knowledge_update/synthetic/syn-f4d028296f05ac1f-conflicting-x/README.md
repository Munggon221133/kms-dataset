# Incoming document `syn-f4d028296f05ac1f-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The DefaultStorageClass admission controller must be enabled so that a default StorageClass is automatically applied to PersistentVolumeClaims.
- Value in the knowledge base: `DefaultStorageClass`
- Value in this document: `StorageClassDefaulting`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/storage/persistent-volumes.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
     - section "defaulting behavior", block l2  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#l2`)
     - section "defaulting behavior", block p3  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

