# Incoming document `k8s-6bf15f514bc4570eca73a67029f5b7c85b965e80-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d65994941ee1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d65994941ee1faea386e02b9d5e31bf26c98c0c0`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-05-03 ("Use release data to calculate latest patch version").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install kubectl binary with curl on linux"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux`)
     - section "install kubectl on linux > install kubectl binary with curl on linux", block l1  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux#l1`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on macos > install kubectl binary with curl on macos"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos`)
     - section "install kubectl on macos > install kubectl binary with curl on macos", block l1  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos#l1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (7):
   - `existing_knowledge_base/concepts/containers/container-environment.md`
   - `existing_knowledge_base/reference/access-authn-authz/abac.md`
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md`
   - `existing_knowledge_base/tasks/administer-cluster/verify-signed-artifacts.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/services/connect-applications-service.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

