# Incoming document `k8s-ea458f2009205ac800b2f4914e9896a7aa9c4c2d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `6897c0d093a6`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 6897c0d093a6a27fd6bf25ccacbea94d05651c9f`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-cluster/kubectl-node-debug.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-01-03 ("Add Documentation for Kubectl debug node command (#35300)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/debug/debug-cluster/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "whats next"  (`content/en/docs/tasks/debug/debug-cluster/_index.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/debug/debug-cluster/_index.md#whats-next#l1`)

Machine-readable version: `expected.json`.

