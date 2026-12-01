# Incoming document `syn-5ee1b425768a5d52-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A PersistentVolumeClaim without storageClassName explicitly specified cannot be created if more than one StorageClass is marked as default.
- Value in the knowledge base: `more than one default StorageClass makes PVC without storageClassName fail`
- Value in this document: `with more than one default StorageClass, a PVC without storageClassName is created and uses the most recently created default StorageClass`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-5ee1b425768a5d52-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
     - section "defaulting behavior", block p4  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p4`)
   - `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`
     - section "changing the default storageclass", block l1  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass#l1`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-5ee1b425768a5d52-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

