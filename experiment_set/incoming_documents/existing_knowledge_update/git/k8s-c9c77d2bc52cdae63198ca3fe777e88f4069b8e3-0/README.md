# Incoming document `k8s-c9c77d2bc52cdae63198ca3fe777e88f4069b8e3-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `bad7e81e2022`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha bad7e81e2022bbe59083bdcc3bd67fcaf5c2f75d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/network/validate-dual-stack.md` after a documentation change made on 2022-09-08 ("use IPv6 Address Prefix Reserved for Documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/services-networking/dns-pod-service.md`
     - section "pods > pods dns config"  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/pods-dns-config`)
     - section "pods > pods dns config", block c13  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/pods-dns-config#c13`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "instructions > initializing your control plane node"  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/initializing-your-control-plane-node`)
     - section "instructions > initializing your control plane node", block l2  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/initializing-your-control-plane-node#l2`)
     - section "instructions > joining your nodes"  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/joining-your-nodes`)
     - section "instructions > joining your nodes", block p15  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/joining-your-nodes#p15`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

