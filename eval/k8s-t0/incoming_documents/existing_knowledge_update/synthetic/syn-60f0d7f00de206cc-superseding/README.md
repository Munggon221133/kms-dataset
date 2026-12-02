# Incoming document `syn-60f0d7f00de206cc-superseding`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The reclaim policy of a StorageClass defaults to Delete.
- Value in the knowledge base: `Delete`
- Value in this document: `Retain`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/storage/storage-classes.md`: it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (1)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > reclaiming > delete", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/delete#p1`)
3. `datasets/k8s-t0/docs/concepts/storage/storage-classes.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

