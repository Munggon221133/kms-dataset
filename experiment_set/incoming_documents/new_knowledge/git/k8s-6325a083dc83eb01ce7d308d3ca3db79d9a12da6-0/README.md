# Incoming document `k8s-6325a083dc83eb01ce7d308d3ca3db79d9a12da6-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `0b5fbbe8cbdb`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0b5fbbe8cbdb3022fd4ec89cf42ee150a4270b1a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/node-overprovisioning.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-11-18 ("Document overprovisioning for node autoscaling (#46635)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/cluster-administration/cluster-autoscaling.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "whats next"  (`content/en/docs/concepts/cluster-administration/cluster-autoscaling.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/cluster-administration/cluster-autoscaling.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

