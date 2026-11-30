# Incoming document `k8s-0a4887ebde8403bbe099f905888a85786af0775e-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `cd0b3b569543`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cd0b3b56954345e67e269f344117717383a264fd`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/ports-and-protocols.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-09-17 ("Add a ports and protocols reference page").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/_index.md`
     - section "components"  (`content/en/docs/reference/_index.md#components`)
     - section "components", block l1  (`content/en/docs/reference/_index.md#components#l1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "check required ports"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports`)
     - section "check required ports > control plane nodes"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/control-plane-nodes`)
     - section "check required ports > control plane nodes", block t1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/control-plane-nodes#t1`)
     - section "check required ports > worker nodes"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/worker-nodes`)
     - section "check required ports > worker nodes", block t1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/worker-nodes#t1`)
     - section "check required ports > worker nodes", block p2  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/worker-nodes#p2`)
     - section "check required ports > worker nodes", block p3  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/worker-nodes#p3`)
     - section "check required ports > worker nodes", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports/worker-nodes#p4`)
     - section "check required ports"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#check-required-ports`)

Machine-readable version: `expected.json`.

