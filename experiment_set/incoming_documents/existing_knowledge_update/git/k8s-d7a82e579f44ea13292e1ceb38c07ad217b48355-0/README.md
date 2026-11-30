# Incoming document `k8s-d7a82e579f44ea13292e1ceb38c07ad217b48355-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f689427851d9`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f689427851d9daddc41e22899224345d5ba2f34f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md` after a documentation change made on 2026-04-24 ("Follow-on fixes for style guide nits in pod lifecycle docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/node/kubelet-sync-loop.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/kubelet-sync-loop.md#_intro`)
     - section "intro", block l2  (`content/en/docs/reference/node/kubelet-sync-loop.md#_intro#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

