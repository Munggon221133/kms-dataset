# Incoming document `k8s-079ac780d512ab01d905e65dc622bfe38b94e6da-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `83503d0d5117`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 83503d0d511715a0fafe84040bb7924385fdc9be`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/workload-api/disruption-and-priority.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-09-05 ("Fix repeated words and misspellings in English docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (6):**
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
     - section "preparing to install a custom resource > storage"  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#preparing-to-install-a-custom-resource/storage`)
     - section "preparing to install a custom resource > storage", block p2  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#preparing-to-install-a-custom-resource/storage#p2`)
   - `existing_knowledge_base/concepts/resource-management/dynamic-resource-allocation/device-taints.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "device taints and tolerations > taints set by an admin"  (`content/en/docs/concepts/resource-management/dynamic-resource-allocation/device-taints.md#device-taints-and-tolerations/taints-set-by-an-admin`)
     - section "device taints and tolerations > taints set by an admin", block p6  (`content/en/docs/concepts/resource-management/dynamic-resource-allocation/device-taints.md#device-taints-and-tolerations/taints-set-by-an-admin#p6`)
   - `existing_knowledge_base/reference/node/kubelet-files.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "locking"  (`content/en/docs/reference/node/kubelet-files.md#locking`)
     - section "locking", block p2  (`content/en/docs/reference/node/kubelet-files.md#locking#p2`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "instructions > optional controlling your cluster from machines other than the control plane node"  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/optional-controlling-your-cluster-from-machines-other-than-the-control-plane-node`)
     - section "instructions > optional controlling your cluster from machines other than the control plane node", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/optional-controlling-your-cluster-from-machines-other-than-the-control-plane-node#p4`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/dual-stack-support.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin > enable ipv6 packet forwarding"  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/enable-ipv6-packet-forwarding`)
     - section "before you begin > enable ipv6 packet forwarding", block p6  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/enable-ipv6-packet-forwarding#p6`)
   - `existing_knowledge_base/tutorials/cluster-management/admission-policies.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "what are declarative admission policies > policy actions > mutatingadmissionpolicybinding"  (`content/en/docs/tutorials/cluster-management/admission-policies.md#what-are-declarative-admission-policies/policy-actions/mutatingadmissionpolicybinding`)
     - section "what are declarative admission policies > policy actions > mutatingadmissionpolicybinding", block p1  (`content/en/docs/tutorials/cluster-management/admission-policies.md#what-are-declarative-admission-policies/policy-actions/mutatingadmissionpolicybinding#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

