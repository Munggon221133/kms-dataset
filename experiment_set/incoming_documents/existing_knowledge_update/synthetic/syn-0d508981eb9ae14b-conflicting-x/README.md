# Incoming document `syn-0d508981eb9ae14b-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: A PVC can only be expanded if its StorageClass has the field allowVolumeExpansion set to true.
- Value in the knowledge base: `allowVolumeExpansion`
- Value in this document: `volumeExpandable`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > expanding persistent volumes claims", block p4  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/expanding-persistent-volumes-claims#p4`)
   - `existing_knowledge_base/concepts/storage/storage-classes.md`
     - section "the storageclass resource > allow volume expansion", block p3  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/allow-volume-expansion#p3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

