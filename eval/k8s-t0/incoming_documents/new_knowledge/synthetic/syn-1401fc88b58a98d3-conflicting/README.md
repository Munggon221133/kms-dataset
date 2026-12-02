# Incoming document `syn-1401fc88b58a98d3-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: `cgroupfs` is the default cgroup driver of the kubelet.
- Value in the knowledge base: `cgroupfs`
- Value in this document: `systemd`
- It is a new page. Suggested location: `datasets/k8s-t0/docs/tasks/administer-cluster/synthetic-1401fc88b58a98d3-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `datasets/k8s-t0/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "configure cgroup driver used by kubelet on control plane node", block p5  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#configure-cgroup-driver-used-by-kubelet-on-control-plane-node#p5`)
   - `datasets/k8s-t0/docs/tasks/administer-cluster/reserve-compute-resources.md`
     - section "node allocatable > configuring a cgroup driver", block l3  (`content/en/docs/tasks/administer-cluster/reserve-compute-resources.md#node-allocatable/configuring-a-cgroup-driver#l3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

