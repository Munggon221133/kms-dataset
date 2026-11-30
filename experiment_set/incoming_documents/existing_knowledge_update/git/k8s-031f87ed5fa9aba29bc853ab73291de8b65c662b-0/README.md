# Incoming document `k8s-031f87ed5fa9aba29bc853ab73291de8b65c662b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `98967969bd63`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 98967969bd63346b9d2c5dc5f1cbef8d82e4a41a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/enforce-standards-admission-controller.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-09-20 ("Update pod security configuration docs for v1").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "set modes versions and standards"  (`content/en/docs/tutorials/security/cluster-level-pss.md#set-modes-versions-and-standards`)
     - section "set modes versions and standards", block l6  (`content/en/docs/tutorials/security/cluster-level-pss.md#set-modes-versions-and-standards#l6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

