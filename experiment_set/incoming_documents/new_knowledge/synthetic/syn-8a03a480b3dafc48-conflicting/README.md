# Incoming document `syn-8a03a480b3dafc48-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: If the deletionPolicy is Retain, both the underlying snapshot and VolumeSnapshotContent remain.
- Value in the knowledge base: `Retain`
- Value in this document: `Archive`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/storage/synthetic-8a03a480b3dafc48-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/volume-snapshot-classes.md`
     - section "the volumesnapshotclass resource > deletionpolicy", block p2  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource/deletionpolicy#p2`)
   - `existing_knowledge_base/concepts/storage/volume-snapshots.md`
     - section "lifecycle of a volume snapshot and volume snapshot content > delete", block p1  (`content/en/docs/concepts/storage/volume-snapshots.md#lifecycle-of-a-volume-snapshot-and-volume-snapshot-content/delete#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

