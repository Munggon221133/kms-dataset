# Incoming document `k8s-0a4c43f1ebcfa5159b4e48b605d877fbc2e4ad75-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c6665c27e884`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c6665c27e8848daa895a8d6b0b0f6657a89f2520`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/manage-resources-containers.md` after a documentation change made on 2025-12-15 ("Move ephemeral storage contents out of container resource page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/storage/ephemeral-volumes.md`
     - section "types of ephemeral volumes"  (`content/en/docs/concepts/storage/ephemeral-volumes.md#types-of-ephemeral-volumes`)
     - section "types of ephemeral volumes", block p3  (`content/en/docs/concepts/storage/ephemeral-volumes.md#types-of-ephemeral-volumes#p3`)
     - section "whats next > ephemeral volumes managed by kubelet"  (`content/en/docs/concepts/storage/ephemeral-volumes.md#whats-next/ephemeral-volumes-managed-by-kubelet`)
     - section "whats next > ephemeral volumes managed by kubelet", block p1  (`content/en/docs/concepts/storage/ephemeral-volumes.md#whats-next/ephemeral-volumes-managed-by-kubelet#p1`)
   - `existing_knowledge_base/concepts/storage/volumes.md`
     - section "types of volumes > emptydir"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/emptydir`)
     - section "types of volumes > emptydir", block p6  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/emptydir#p6`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/concepts/storage/ephemeral-storage.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

