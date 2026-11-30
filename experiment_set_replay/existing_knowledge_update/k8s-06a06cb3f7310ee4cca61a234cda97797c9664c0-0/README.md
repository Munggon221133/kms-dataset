# Incoming document `k8s-06a06cb3f7310ee4cca61a234cda97797c9664c0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4afe987f3f80`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4afe987f3f80c113e79610ed86edfc4bfcb32f44`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/find-out-runtime-you-use.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-06-05 ("Container runtime cleanup").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/architecture/cri.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "the api"  (`content/en/docs/concepts/architecture/cri.md#the-api`)
     - section "the api", block p2  (`content/en/docs/concepts/architecture/cri.md#the-api#p2`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md`
     - section "setting up the cluster"  (`content/en/docs/setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md#setting-up-the-cluster`)
     - section "setting up the cluster", block l4  (`content/en/docs/setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm.md#setting-up-the-cluster#l4`)
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "configure the kubelet to use containerd as its container runtime"  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md#configure-the-kubelet-to-use-containerd-as-its-container-runtime`)
     - section "configure the kubelet to use containerd as its container runtime", block p1  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md#configure-the-kubelet-to-use-containerd-as-its-container-runtime#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

