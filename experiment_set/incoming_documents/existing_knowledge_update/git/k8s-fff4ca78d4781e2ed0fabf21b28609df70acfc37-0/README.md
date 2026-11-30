# Incoming document `k8s-fff4ca78d4781e2ed0fabf21b28609df70acfc37-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `17c335087983`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 17c335087983f2d0e48fdf3df30d99aff3d5963a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/architecture/garbage-collection.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-08-08 ("Update Pod Lifecycle doc section header").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "termination of pods > garbage collection of failed pods"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods/garbage-collection-of-failed-pods`)
     - section "termination of pods"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#termination-of-pods`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

