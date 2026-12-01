# Incoming document `syn-3f74b8297f156a41-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: A StorageClass is marked default with the annotation storageclass.kubernetes.io/is-default-class set to true.
- Value in the knowledge base: `storageclass.kubernetes.io/is-default-class`
- Value in this document: `storageclass.kubernetes.io/default`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-3f74b8297f156a41-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/storage/dynamic-provisioning.md`
     - section "defaulting behavior", block p3  (`content/en/docs/concepts/storage/dynamic-provisioning.md#defaulting-behavior#p3`)
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "persistentvolumeclaims > class", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistentvolumeclaims/class#l3`)
   - `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`
     - section "changing the default storageclass", block l1  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass#l1`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-3f74b8297f156a41-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

