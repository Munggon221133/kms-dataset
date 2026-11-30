# Incoming document `k8s-355bae5ede294e94a47c7d5d72260807321340d2-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `056037514220`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0560375142209282573dbe52e050e4a58fe10b4d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/job.md` after a documentation change made on 2023-08-08 ("Mark Job tracking with finalizers as always enabled").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "labels annotations and taints used on api objects > batchkubernetesiojob tracking deprecated"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/batchkubernetesiojob-tracking-deprecated`)
     - section "labels annotations and taints used on api objects > batchkubernetesiojob tracking deprecated", block p4  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/batchkubernetesiojob-tracking-deprecated#p4`)
     - section "labels annotations and taints used on api objects > batchkubernetesiojob tracking deprecated", block p5  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/batchkubernetesiojob-tracking-deprecated#p5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

