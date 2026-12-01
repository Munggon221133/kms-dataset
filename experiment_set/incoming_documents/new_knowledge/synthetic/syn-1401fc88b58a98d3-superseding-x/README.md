# Incoming document `syn-1401fc88b58a98d3-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: `cgroupfs` is the default cgroup driver of the kubelet.
- Value in the knowledge base: `cgroupfs`
- Value in this document: `systemd`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/administer-cluster/synthetic-1401fc88b58a98d3-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "configure cgroup driver used by kubelet on control plane node", block p5  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#configure-cgroup-driver-used-by-kubelet-on-control-plane-node#p5`)
   - `existing_knowledge_base/tasks/administer-cluster/reserve-compute-resources.md`
     - section "node allocatable > configuring a cgroup driver", block l3  (`content/en/docs/tasks/administer-cluster/reserve-compute-resources.md#node-allocatable/configuring-a-cgroup-driver#l3`)
3. `existing_knowledge_base/tasks/administer-cluster/synthetic-1401fc88b58a98d3-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

