# Incoming document `k8s-98410113c6387668cac63c13c59988422d685caf-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `61ad3bbfabe1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 61ad3bbfabe1e07a613ef691fba85d811df05536`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2026-09-10 ("Change `yum` to `dnf` and update RHEL10 install command").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "determine which version to upgrade to"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#determine-which-version-to-upgrade-to`)
     - section "determine which version to upgrade to", block p3  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#determine-which-version-to-upgrade-to#p3`)
     - section "determine which version to upgrade to", block c4  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#determine-which-version-to-upgrade-to#c4`)
     - section "determine which version to upgrade to", block c6  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#determine-which-version-to-upgrade-to#c6`)
     - section "upgrading control plane nodes > call kubeadm upgrade"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/call-kubeadm-upgrade`)
     - section "upgrading control plane nodes > call kubeadm upgrade", block l2  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/call-kubeadm-upgrade#l2`)
     - section "upgrading control plane nodes > upgrade kubelet and kubectl"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/upgrade-kubelet-and-kubectl`)
     - section "upgrading control plane nodes > upgrade kubelet and kubectl", block l3  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#upgrading-control-plane-nodes/upgrade-kubelet-and-kubectl#l3`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "upgrading worker nodes > upgrade kubeadm"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm`)
     - section "upgrading worker nodes > upgrade kubeadm", block p3  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm#p3`)
     - section "upgrading worker nodes > upgrade kubeadm", block c4  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm#c4`)
     - section "upgrading worker nodes > upgrade kubeadm", block c6  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubeadm#c6`)
     - section "upgrading worker nodes > upgrade kubelet and kubectl"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kubectl`)
     - section "upgrading worker nodes > upgrade kubelet and kubectl", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kubectl#l1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (4):
   - `existing_knowledge_base/concepts/workloads/pods/user-namespaces.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/change-runtime-containerd.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/extend-kubectl/kubectl-plugins.md`
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

