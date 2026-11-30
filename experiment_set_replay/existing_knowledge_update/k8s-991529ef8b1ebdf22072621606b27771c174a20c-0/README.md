# Incoming document `k8s-991529ef8b1ebdf22072621606b27771c174a20c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b4683eb70b0e`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b4683eb70b0ec9ee0699289d1a1176224f7b9bc7`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/container-runtimes.md` after a documentation change made on 2024-03-09 ("Update cri-dockerd links to point to the official docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "installing a container runtime"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-a-container-runtime`)
     - section "installing a container runtime", block p6  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-a-container-runtime#p6`)
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/migrate-dockershim-dockerd.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/migrate-dockershim-dockerd.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/migrate-dockershim-dockerd.md#before-you-begin#l1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/reference/node/topics-on-dockershim-and-cri-compatible-runtimes.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

