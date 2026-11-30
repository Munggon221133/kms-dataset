# Incoming document `k8s-681c103612d188e7664d7317b50649246d03ec50-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `6789aa8ddedc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6789aa8ddedc6b996b3b389a1601c439d8491dbc`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volume-snapshots.md` after a documentation change made on 2023-02-10 ("Update volume mode change annotation in documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "labels annotations and taints used on api objects > snapshotstoragekubernetesioallowvolumemodechange"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/snapshotstoragekubernetesioallowvolumemodechange`)
     - section "labels annotations and taints used on api objects > snapshotstoragekubernetesioallowvolumemodechange", block p1  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/snapshotstoragekubernetesioallowvolumemodechange#p1`)
     - section "labels annotations and taints used on api objects"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

