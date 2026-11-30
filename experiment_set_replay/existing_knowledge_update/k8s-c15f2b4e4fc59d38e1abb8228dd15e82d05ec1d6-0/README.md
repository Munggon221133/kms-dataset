# Incoming document `k8s-c15f2b4e4fc59d38e1abb8228dd15e82d05ec1d6-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `21c300562f49`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 21c300562f496aecf18babf82eefcdb32cfe734f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-08-16 ("“Install and Set Up kubectl…” tasks mention fixed bug").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on macos > install kubectl binary with curl on macos"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos`)
     - section "install kubectl on macos > install kubectl binary with curl on macos", block l1  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos#l1`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on windows > install kubectl binary with curl on windows"  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows/install-kubectl-binary-with-curl-on-windows`)
     - section "install kubectl on windows > install kubectl binary with curl on windows", block l1  (`content/en/docs/tasks/tools/install-kubectl-windows.md#install-kubectl-on-windows/install-kubectl-binary-with-curl-on-windows#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

