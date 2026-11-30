# Incoming document `k8s-21f228226fb0da6befa77e7f403e15779d9e69aa-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `67bd932e8ef1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 67bd932e8ef1b261bfa5b8716ccfc6dd7bb9f96b`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md` after a documentation change made on 2022-05-29 ("update  manage-resources documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md`
     - section "intro"  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#_intro#p1`)
     - section "create a limitrange and a pod"  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#create-a-limitrange-and-a-pod`)
     - section "create a limitrange and a pod", block l10  (`content/en/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace.md#create-a-limitrange-and-a-pod#l10`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

