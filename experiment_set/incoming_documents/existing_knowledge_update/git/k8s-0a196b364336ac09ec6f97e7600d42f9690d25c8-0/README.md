# Incoming document `k8s-0a196b364336ac09ec6f97e7600d42f9690d25c8-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f476bd34e0bf`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f476bd34e0bf06ca63ef1564a545708a98019326`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/container-runtimes.md` after a documentation change made on 2021-03-10 ("Update Ubuntu/Debian installation instructions to use Signed-By option").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "installing kubeadm kubelet and kubectl"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl`)
     - section "installing kubeadm kubelet and kubectl", block c8  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl#c8`)
     - section "installing kubeadm kubelet and kubectl"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl`)
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "install kubectl on linux > install using native package management"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management`)
     - section "install kubectl on linux > install using native package management", block p1  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management#p1`)
     - section "install kubectl on linux > install using native package management"  (`content/en/docs/tasks/tools/install-kubectl-linux.md#install-kubectl-on-linux/install-using-native-package-management`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

