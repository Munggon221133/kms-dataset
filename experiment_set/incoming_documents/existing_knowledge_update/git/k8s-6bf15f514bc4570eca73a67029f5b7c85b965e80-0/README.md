# Incoming document `k8s-6bf15f514bc4570eca73a67029f5b7c85b965e80-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d65994941ee1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d65994941ee1faea386e02b9d5e31bf26c98c0c0`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-05-03 ("Use release data to calculate latest patch version").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (9):**
   - `existing_knowledge_base/concepts/containers/container-environment.md`
     - section "container environment > cluster information"  (`content/en/docs/concepts/containers/container-environment.md#container-environment/cluster-information`)
     - section "container environment > cluster information", block p4  (`content/en/docs/concepts/containers/container-environment.md#container-environment/cluster-information#p4`)
   - `existing_knowledge_base/reference/access-authn-authz/abac.md`
     - section "examples"  (`content/en/docs/reference/access-authn-authz/abac.md#examples`)
     - section "examples", block p2  (`content/en/docs/reference/access-authn-authz/abac.md#examples#p2`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md`
     - section "upgrading worker nodes > upgrade kubeadm"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#upgrading-worker-nodes/upgrade-kubeadm`)
     - section "upgrading worker nodes > upgrade kubeadm", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#upgrading-worker-nodes/upgrade-kubeadm#l1`)
     - section "upgrading worker nodes > upgrade kubelet and kube proxy"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kube-proxy`)
     - section "upgrading worker nodes > upgrade kubelet and kube proxy", block l1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#upgrading-worker-nodes/upgrade-kubelet-and-kube-proxy#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/verify-signed-artifacts.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "verifying binary signatures"  (`content/en/docs/tasks/administer-cluster/verify-signed-artifacts.md#verifying-binary-signatures`)
     - section "verifying binary signatures", block c2  (`content/en/docs/tasks/administer-cluster/verify-signed-artifacts.md#verifying-binary-signatures#c2`)
     - section "verifying image signatures"  (`content/en/docs/tasks/administer-cluster/verify-signed-artifacts.md#verifying-image-signatures`)
     - section "verifying image signatures", block c3  (`content/en/docs/tasks/administer-cluster/verify-signed-artifacts.md#verifying-image-signatures#c3`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install kubectl binary with curl on linux"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux`)
     - section "install kubectl on linux > install kubectl binary with curl on linux", block l1  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-kubectl-binary-with-curl-on-linux#l1`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on macos > install kubectl binary with curl on macos"  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos`)
     - section "install kubectl on macos > install kubectl binary with curl on macos", block l1  (`content/en/docs/tasks/tools/install-kubectl-macos.md#install-kubectl-on-macos/install-kubectl-binary-with-curl-on-macos#l1`)
   - `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "choose the right pod security standard to apply"  (`content/en/docs/tutorials/security/cluster-level-pss.md#choose-the-right-pod-security-standard-to-apply`)
     - section "choose the right pod security standard to apply", block l3  (`content/en/docs/tutorials/security/cluster-level-pss.md#choose-the-right-pod-security-standard-to-apply#l3`)
     - section "set modes versions and standards"  (`content/en/docs/tutorials/security/cluster-level-pss.md#set-modes-versions-and-standards`)
     - section "set modes versions and standards", block l6  (`content/en/docs/tutorials/security/cluster-level-pss.md#set-modes-versions-and-standards#l6`)
   - `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "create cluster"  (`content/en/docs/tutorials/security/ns-level-pss.md#create-cluster`)
     - section "create cluster", block l1  (`content/en/docs/tutorials/security/ns-level-pss.md#create-cluster#l1`)
   - `existing_knowledge_base/tutorials/services/connect-applications-service.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "accessing the service"  (`content/en/docs/tutorials/services/connect-applications-service.md#accessing-the-service`)
     - section "accessing the service", block p1  (`content/en/docs/tutorials/services/connect-applications-service.md#accessing-the-service#p1`)
     - section "accessing the service", block p2  (`content/en/docs/tutorials/services/connect-applications-service.md#accessing-the-service#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

