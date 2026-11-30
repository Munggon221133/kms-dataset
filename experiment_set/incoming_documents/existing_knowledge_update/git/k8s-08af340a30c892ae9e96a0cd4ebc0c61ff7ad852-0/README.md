# Incoming document `k8s-08af340a30c892ae9e96a0cd4ebc0c61ff7ad852-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `57d167f73bac`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 57d167f73bacafd96159978cda85d3fc4f303241`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-02-21 ("Add note about checking kubectl version").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install kubectl binary with curl on linux"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux`)
     - section "install kubectl on linux > install kubectl binary with curl on linux", block l4  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux#l4`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on windows > install kubectl binary with curl on windows"  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows/install-kubectl-binary-with-curl-on-windows`)
     - section "install kubectl on windows > install kubectl binary with curl on windows", block l1  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows/install-kubectl-binary-with-curl-on-windows#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

