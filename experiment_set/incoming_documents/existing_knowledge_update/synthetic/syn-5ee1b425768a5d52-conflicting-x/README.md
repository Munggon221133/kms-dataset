# Incoming document `syn-5ee1b425768a5d52-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A PersistentVolumeClaim without storageClassName explicitly specified cannot be created if more than one StorageClass is marked as default.
- Value in the knowledge base: `more than one default StorageClass makes PVC without storageClassName fail`
- Value in this document: `with more than one default StorageClass, a PVC without storageClassName is still created and uses the most recently created default StorageClass`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
     - section "defaulting behavior", block p4  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

