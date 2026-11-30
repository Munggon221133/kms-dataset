# Incoming document `syn-8a03a480b3dafc48-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: If the deletionPolicy is Retain, both the underlying snapshot and VolumeSnapshotContent remain.
- Value in the knowledge base: `Retain`
- New information it adds: Describes how to find and inspect VolumeSnapshotContent objects, how the deletionPolicy of a VolumeSnapshotContent is set by its snapshot class, and how to restore a snapshot manually from a pre-existing VolumeSnapshotContent that was left in the cluster.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/storage/synthetic-8a03a480b3dafc48-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "the volumesnapshotclass resource > deletionpolicy", block p2  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource/deletionpolicy#p2`) in `existing_knowledge_base/concepts/storage/volume-snapshot-classes.md`
   - section "lifecycle of a volume snapshot and volume snapshot content > delete", block p1  (`content/en/docs/concepts/storage/volume-snapshots.md#lifecycle-of-a-volume-snapshot-and-volume-snapshot-content/delete#p1`) in `existing_knowledge_base/concepts/storage/volume-snapshots.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

