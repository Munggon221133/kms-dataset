# Incoming document `syn-f4d028296f05ac1f-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The DefaultStorageClass admission controller must be enabled so that a default StorageClass is automatically applied to PersistentVolumeClaims.
- Value in the knowledge base: `DefaultStorageClass`
- Value in this document: `StorageClassDefaulting`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/storage/persistent-volumes.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
     - section "defaulting behavior", block l2  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#l2`)
     - section "defaulting behavior", block p3  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p3`)
3. `existing_knowledge_base/concepts/storage/persistent-volumes.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

