# Incoming document `k8s-06a06cb3f7310ee4cca61a234cda97797c9664c0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4afe987f3f80`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4afe987f3f80c113e79610ed86edfc4bfcb32f44`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/find-out-runtime-you-use.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-06-05 ("Container runtime cleanup").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "configure the kubelet to use containerd as its container runtime"  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md#configure-the-kubelet-to-use-containerd-as-its-container-runtime`)
     - section "configure the kubelet to use containerd as its container runtime", block p1  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md#configure-the-kubelet-to-use-containerd-as-its-container-runtime#p1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/architecture/cri.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md`

Machine-readable version: `expected.json`.

