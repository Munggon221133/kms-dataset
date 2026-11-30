# Incoming document `k8s-cc4e3ec66d020a11ea383da2b929786bca054c1d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `a283f1bc7003`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a283f1bc70032a7435e41423a8c0fd05b3ad7d56`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/node-labels.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-08-02 ("Link to specific node labels rather than entire list").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
     - section "node labels"  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#node-labels`)
     - section "node labels", block p1  (`content/en/docs/concepts/scheduling-eviction/assign-pod-node.md#node-labels#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

