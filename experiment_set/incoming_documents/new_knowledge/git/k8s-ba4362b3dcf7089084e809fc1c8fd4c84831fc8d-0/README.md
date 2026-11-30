# Incoming document `k8s-ba4362b3dcf7089084e809fc1c8fd4c84831fc8d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `7b3e69d57e56`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 7b3e69d57e56bb774ff3a3a85f24e400f3935b23`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/scheduling-eviction/running-multiple-schedulers.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-10-08 ("Add guidance for running multiple schedulers simultaneously").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/scheduling-eviction/_index.md`
     - section "scheduling"  (`content/en/docs/concepts/scheduling-eviction/_index.md#scheduling`)
     - section "scheduling", block l1  (`content/en/docs/concepts/scheduling-eviction/_index.md#scheduling#l1`)
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/tasks/extend-kubernetes/configure-multiple-schedulers.md`

Machine-readable version: `expected.json`.

