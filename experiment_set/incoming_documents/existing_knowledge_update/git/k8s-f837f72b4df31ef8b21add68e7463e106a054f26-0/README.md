# Incoming document `k8s-f837f72b4df31ef8b21add68e7463e106a054f26-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4c9654fcb71f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4c9654fcb71f8ceeae8e591b9c46bce14343d7e9`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-application/debug-running-pod.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-07-01 ("Add description about debugging profile").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/debug/debug-cluster/kubectl-node-debug.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "debugging a node using kubectl debug node"  (`content/en/docs/tasks/debug/debug-cluster/kubectl-node-debug.md#debugging-a-node-using-kubectl-debug-node`)
     - section "debugging a node using kubectl debug node", block l13  (`content/en/docs/tasks/debug/debug-cluster/kubectl-node-debug.md#debugging-a-node-using-kubectl-debug-node#l13`)

Machine-readable version: `expected.json`.

