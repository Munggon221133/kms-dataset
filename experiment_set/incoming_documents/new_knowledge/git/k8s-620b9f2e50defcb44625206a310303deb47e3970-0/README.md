# Incoming document `k8s-620b9f2e50defcb44625206a310303deb47e3970-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `637d9465c28d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 637d9465c28d97e622bda6ce178220a54f7c9cc8`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/cluster-shutdown-and-restart.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-11-15 ("Describe Cluster Shutdown and Restart in docs (#53510)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/cluster-administration/node-shutdown.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

