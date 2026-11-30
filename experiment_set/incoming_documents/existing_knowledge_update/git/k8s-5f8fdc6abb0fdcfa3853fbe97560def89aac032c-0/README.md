# Incoming document `k8s-5f8fdc6abb0fdcfa3853fbe97560def89aac032c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `cc9011a42ceb`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cc9011a42cebf61c7f8da6f422f8bee5b7b7787c`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/pod-priority-preemption.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-07-17 ("Update links").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/scheduling-eviction/taint-and-toleration.md`
     - section "taint nodes by condition"  (`content/en/docs/concepts/scheduling-eviction/taint-and-toleration.md#taint-nodes-by-condition`)
     - section "taint nodes by condition", block p1  (`content/en/docs/concepts/scheduling-eviction/taint-and-toleration.md#taint-nodes-by-condition#p1`)
     - section "whats next"  (`content/en/docs/concepts/scheduling-eviction/taint-and-toleration.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/scheduling-eviction/taint-and-toleration.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/workloads/pods/disruptions.md`
     - section "voluntary and involuntary disruptions"  (`content/en/docs/concepts/workloads/pods/disruptions.md#voluntary-and-involuntary-disruptions`)
     - section "voluntary and involuntary disruptions", block l3  (`content/en/docs/concepts/workloads/pods/disruptions.md#voluntary-and-involuntary-disruptions#l3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

