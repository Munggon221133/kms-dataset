# Incoming document `k8s-b125d095ea5694bb975bd85d5c039ff042e3510c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c484165cb7ba`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c484165cb7baf2b2ffa9079bae5dc5d426bbeec6`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/control-plane-flags.md` after a documentation change made on 2021-09-07 ("Fix kubeadm-config links").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init-phase.md`
     - section "kubeadm init phase addon"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init-phase.md#kubeadm-init-phase-addon`)
     - section "kubeadm init phase addon", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init-phase.md#kubeadm-init-phase-addon#p2`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
     - section "stacked control plane and etcd nodes > steps for the first control plane node"  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node`)
     - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`
     - section "usr is mounted read only on nodes"  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#usr-is-mounted-read-only-on-nodes`)
     - section "usr is mounted read only on nodes", block p2  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#usr-is-mounted-read-only-on-nodes#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

