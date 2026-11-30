# Incoming document `k8s-c185ebb4d44d45b3a5cc778b143e48ce8a88765f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `30c99ee49b36`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 30c99ee49b361796f23868ee8fb5b7ce2dcb308c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/_index.md` after a documentation change made on 2023-07-12 ("Improve overview for workload APIs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/_index.md`
     - section "intro"  (`content/en/docs/concepts/workloads/_index.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/workloads/_index.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/concepts/workloads/_index.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/concepts/workloads/_index.md#_intro#p3`)
     - section "intro", block l5  (`content/en/docs/concepts/workloads/_index.md#_intro#l5`)
     - section "intro", block p6  (`content/en/docs/concepts/workloads/_index.md#_intro#p6`)
     - section "whats next"  (`content/en/docs/concepts/workloads/_index.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/concepts/workloads/_index.md#whats-next#p1`)
     - section "whats next", block l2  (`content/en/docs/concepts/workloads/_index.md#whats-next#l2`)
     - section "whats next", block p6  (`content/en/docs/concepts/workloads/_index.md#whats-next#p6`)
   - `existing_knowledge_base/concepts/workloads/controllers/replicationcontroller.md`
     - section "how a replicationcontroller works"  (`content/en/docs/concepts/workloads/controllers/replicationcontroller.md#how-a-replicationcontroller-works`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

