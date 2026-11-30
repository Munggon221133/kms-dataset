# Incoming document `k8s-4440dba8c2c1085c5b8864243803ce30c59eec9b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f53ca068ff60`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f53ca068ff60eeabb2ead7c450f1b6201da67f1f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/kubelet-integration.md` after a documentation change made on 2023-10-11 ("Replace kubepkg reference with krel templates").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "installing kubeadm kubelet and kubectl"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl`)
     - section "installing kubeadm kubelet and kubectl", block c21  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#installing-kubeadm-kubelet-and-kubectl#c21`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

