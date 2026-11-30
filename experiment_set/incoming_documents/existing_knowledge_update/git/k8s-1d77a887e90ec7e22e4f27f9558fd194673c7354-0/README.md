# Incoming document `k8s-1d77a887e90ec7e22e4f27f9558fd194673c7354-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `eb59e0bb775f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha eb59e0bb775fb41a8e12828e7c17cc34262aeefe`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-01-31 ("Mention the kubectl binary folder as PATH environment variable").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install kubectl binary with curl on linux"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux`)
     - section "install kubectl on linux > install kubectl binary with curl on linux", block l4  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux#l4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

