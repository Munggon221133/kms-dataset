# Incoming document `k8s-cd26a2bb6bddb2dbac6aef796c17f612cc45f49f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `093f9758dbe0`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 093f9758dbe0331264f221cf3f3ddf3fa686244c`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-02-27 ("Updated files install-kubectl-linux.md , install-kubectl-macos.md , install-kubectl-windows.md  (#31916)").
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

Machine-readable version: `expected.json`.

