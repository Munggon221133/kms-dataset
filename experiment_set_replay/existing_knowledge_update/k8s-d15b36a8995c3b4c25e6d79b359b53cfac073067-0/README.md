# Incoming document `k8s-d15b36a8995c3b4c25e6d79b359b53cfac073067-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `2d366ba55589`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2d366ba555890af44d6114772aa5e1247bbe727a`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volumes.md` after a documentation change made on 2025-03-19 ("Delete removed volume types from feature support list").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > expanding persistent volumes claims"  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/expanding-persistent-volumes-claims`)
     - section "lifecycle of a volume and claim > expanding persistent volumes claims", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/expanding-persistent-volumes-claims#l3`)
     - section "types of persistent volumes"  (`content/en/docs/concepts/storage/persistent-volumes.md#types-of-persistent-volumes`)
     - section "types of persistent volumes", block l6  (`content/en/docs/concepts/storage/persistent-volumes.md#types-of-persistent-volumes#l6`)
     - section "persistent volumes > mount options"  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/mount-options`)
     - section "persistent volumes > mount options", block l4  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/mount-options#l4`)
     - section "raw block volume support"  (`content/en/docs/concepts/storage/persistent-volumes.md#raw-block-volume-support`)
     - section "raw block volume support", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#raw-block-volume-support#l3`)

Machine-readable version: `expected.json`.

