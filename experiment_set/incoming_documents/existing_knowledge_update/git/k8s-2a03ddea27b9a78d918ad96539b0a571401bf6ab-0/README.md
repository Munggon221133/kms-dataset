# Incoming document `k8s-2a03ddea27b9a78d918ad96539b0a571401bf6ab-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `494c8256568e`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 494c8256568e98ccd2b047aafe405a87ad86edf3`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-06-12 ("Remove Google SDK instructions. (#28165)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux`)
     - section "install kubectl on linux", block l2  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux#l2`)
     - section "install kubectl on linux > install on linux as part of the google cloud sdk"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-on-linux-as-part-of-the-google-cloud-sdk`)
     - section "install kubectl on linux > install on linux as part of the google cloud sdk", block p1  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-on-linux-as-part-of-the-google-cloud-sdk#p1`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on windows"  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows`)
     - section "install kubectl on windows", block l2  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows#l2`)
     - section "install kubectl on windows > install on windows as part of the google cloud sdk"  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows/install-on-windows-as-part-of-the-google-cloud-sdk`)
     - section "install kubectl on windows > install on windows as part of the google cloud sdk", block p1  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows/install-on-windows-as-part-of-the-google-cloud-sdk#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

