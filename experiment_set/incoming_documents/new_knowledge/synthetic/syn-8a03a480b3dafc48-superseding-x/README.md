# Incoming document `syn-8a03a480b3dafc48-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: If the deletionPolicy is Retain, both the underlying snapshot and VolumeSnapshotContent remain.
- Value in the knowledge base: `Retain`
- Value in this document: `Preserve`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/concepts/storage/synthetic-8a03a480b3dafc48-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/storage/volume-snapshot-classes.md`
     - section "the volumesnapshotclass resource > deletionpolicy", block p2  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource/deletionpolicy#p2`)
   - `existing_knowledge_base/concepts/storage/volume-snapshots.md`
     - section "lifecycle of a volume snapshot and volume snapshot content > delete", block p1  (`content/en/docs/concepts/storage/volume-snapshots.md#lifecycle-of-a-volume-snapshot-and-volume-snapshot-content/delete#p1`)
3. `existing_knowledge_base/concepts/storage/synthetic-8a03a480b3dafc48-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

