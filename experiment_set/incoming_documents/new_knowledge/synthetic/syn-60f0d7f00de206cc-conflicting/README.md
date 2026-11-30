# Incoming document `syn-60f0d7f00de206cc-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The reclaim policy of a StorageClass defaults to Delete.
- Value in the knowledge base: `Delete`
- Value in this document: `Recycle`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/storage/synthetic-60f0d7f00de206cc-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > reclaiming > delete", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/delete#p1`)
   - `existing_knowledge_base/concepts/storage/storage-classes.md`
     - section "the storageclass resource > reclaim policy", block p1  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/reclaim-policy#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

