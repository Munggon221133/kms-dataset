# Incoming document `k8s-91b1e3fe5cea9203c6b395c323683bcb12c96d04-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `401fd992380f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 401fd992380f4149869615bf43358173672d0d70`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-02-22 ("Update kubectl install documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "optional kubectl configurations and plugins > install kubectl convert plugin"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#optional-kubectl-configurations-and-plugins/install-kubectl-convert-plugin`)
     - section "optional kubectl configurations and plugins > install kubectl convert plugin", block l2  (`content/en/docs/tasks/tools/install-kubectl-macos.md#optional-kubectl-configurations-and-plugins/install-kubectl-convert-plugin#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

