# Incoming document `k8s-670116cc39724b60b9e6ca537ba60477ae4a2c70-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0e43a3704648`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0e43a3704648110fe7889707572cd6e672ea42e4`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-07-12 ("Add kubectl-convert plugin installation info").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "optional kubectl configurations"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#optional-kubectl-configurations`)
     - section ""  (`content/en/docs/tasks/tools/install-kubectl-linux.md`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "optional kubectl configurations"  (`content/en/docs/tasks/tools/install-kubectl-windows.md#optional-kubectl-configurations`)
     - section ""  (`content/en/docs/tasks/tools/install-kubectl-windows.md`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

