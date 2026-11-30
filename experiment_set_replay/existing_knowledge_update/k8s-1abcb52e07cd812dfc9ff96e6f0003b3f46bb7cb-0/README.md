# Incoming document `k8s-1abcb52e07cd812dfc9ff96e6f0003b3f46bb7cb-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `de797c9897ac`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha de797c9897ac20f2111d414e9a5349d2389f6727`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/configure-service-account.md` after a documentation change made on 2023-01-02 ("Fix nits in markdown links").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (8):**
   - `existing_knowledge_base/concepts/security/api-server-bypass-risks.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/concepts/security/api-server-bypass-risks.md#_intro`)
     - section "intro", block p2  (`content/en/docs/concepts/security/api-server-bypass-risks.md#_intro#p2`)
     - section "the kubelet api"  (`content/en/docs/concepts/security/api-server-bypass-risks.md#the-kubelet-api`)
     - section "the kubelet api", block p2  (`content/en/docs/concepts/security/api-server-bypass-risks.md#the-kubelet-api#p2`)
     - section "the kubelet api > mitigations"  (`content/en/docs/concepts/security/api-server-bypass-risks.md#the-kubelet-api/mitigations`)
     - section "the kubelet api > mitigations", block l1  (`content/en/docs/concepts/security/api-server-bypass-risks.md#the-kubelet-api/mitigations#l1`)
   - `existing_knowledge_base/concepts/storage/volumes.md`
     - section "types of volumes > fc fibre channel"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/fc-fibre-channel`)
     - section "types of volumes > fc fibre channel", block p3  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/fc-fibre-channel#p3`)
     - section "types of volumes > gitrepo deprecated"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/gitrepo-deprecated`)
     - section "types of volumes > gitrepo deprecated", block p1  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/gitrepo-deprecated#p1`)
     - section "types of volumes > nfs"  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/nfs`)
     - section "types of volumes > nfs", block p4  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/nfs#p4`)
     - section "types of volumes > nfs", block p5  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/nfs#p5`)
     - section "out of tree volume plugins > csi"  (`content/en/docs/concepts/storage/volumes.md#out-of-tree-volume-plugins/csi`)
     - section "out of tree volume plugins > csi", block l9  (`content/en/docs/concepts/storage/volumes.md#out-of-tree-volume-plugins/csi#l9`)
   - `existing_knowledge_base/concepts/windows/intro.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "deployment tools"  (`content/en/docs/concepts/windows/intro.md#deployment-tools`)
     - section "deployment tools", block p1  (`content/en/docs/concepts/windows/intro.md#deployment-tools#p1`)
   - `existing_knowledge_base/concepts/windows/user-guide.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/concepts/windows/user-guide.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/concepts/windows/user-guide.md#before-you-begin#l1`)
   - `existing_knowledge_base/reference/_index.md`
     - section "cli"  (`content/en/docs/reference/_index.md#cli`)
     - section "cli", block l1  (`content/en/docs/reference/_index.md#cli#l1`)
     - section "components"  (`content/en/docs/reference/_index.md#components`)
     - section "components", block l1  (`content/en/docs/reference/_index.md#components#l1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "intro"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#_intro`)
     - section "intro", block p1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#_intro#p1`)
     - section "before you begin"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#before-you-begin#l1`)
     - section "check required ports"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports`)
     - section "check required ports", block p1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md`
     - section "intro"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#_intro`)
     - section "intro", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#_intro#p2`)
     - section "upgrading worker nodes > upgrade kubelet and kube proxy"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kube-proxy`)
     - section "upgrading worker nodes > upgrade kubelet and kube proxy", block p2  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kube-proxy#p2`)
   - `existing_knowledge_base/tasks/configure-pod-container/security-context.md`
     - section "assign selinux labels to a container > efficient selinux volume relabeling"  (`content/en/docs/tasks/configure-pod-container/security-context.md#assign-selinux-labels-to-a-container/efficient-selinux-volume-relabeling`)
     - section "assign selinux labels to a container > efficient selinux volume relabeling", block p6  (`content/en/docs/tasks/configure-pod-container/security-context.md#assign-selinux-labels-to-a-container/efficient-selinux-volume-relabeling#p6`)
     - section "whats next"  (`content/en/docs/tasks/configure-pod-container/security-context.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configure-pod-container/security-context.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

