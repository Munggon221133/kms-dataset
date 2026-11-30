# Incoming document `k8s-98fd3ab793ab37c7649ff6bab0933b7c6eed0c9a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `38bf6d5dc4ba`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 38bf6d5dc4ba3de480e6f24488457f4049ccf924`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/node-pressure-eviction.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-05-14 ("Clarify kubelet filesystem layouts in storage docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/storage/ephemeral-storage.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "configurations for local ephemeral storage"  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage`)
     - section "configurations for local ephemeral storage", block p1  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage#p1`)
     - section "configurations for local ephemeral storage", block p5  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage#p5`)
     - section "configurations for local ephemeral storage", block p7  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage#p7`)
     - section "configurations for local ephemeral storage", block p9  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage#p9`)
     - section "configurations for local ephemeral storage", block p10  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage#p10`)
     - section "configurations for local ephemeral storage", block p13  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage#p13`)
     - section "configurations for local ephemeral storage"  (`content/en/docs/concepts/storage/ephemeral-storage.md#configurations-for-local-ephemeral-storage`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

