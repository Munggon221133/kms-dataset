# Incoming document `syn-60f0d7f00de206cc-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: The reclaim policy of a StorageClass defaults to Delete.
- Value in the knowledge base: `Delete`
- New information it adds: How to list reclaim policies, patch the policy on an existing PersistentVolume, protect data before deleting a claim, and reuse a Released volume by clearing claimRef.
- It is a new page. Suggested location: `existing_knowledge_base/concepts/storage/synthetic-60f0d7f00de206cc-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "lifecycle of a volume and claim > reclaiming > delete", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/delete#p1`) in `existing_knowledge_base/concepts/storage/persistent-volumes.md`
   - section "the storageclass resource > reclaim policy", block p1  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/reclaim-policy#p1`) in `existing_knowledge_base/concepts/storage/storage-classes.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

