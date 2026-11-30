# Incoming document `k8s-ec6d03d84dad5653a30b4ca889ce6fc689216e29-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a8035792afb3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a8035792afb3917c1e8833afcb490ad12f79b53f`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/service.md` after a documentation change made on 2021-04-01 ("Add kube-proxy config reference").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/_index.md`
     - section "components"  (`content/en/docs/reference/_index.md#components`)
     - section "components", block l1  (`content/en/docs/reference/_index.md#components#l1`)
     - section "scheduling"  (`content/en/docs/reference/_index.md#scheduling`)
     - section "scheduling", block l1  (`content/en/docs/reference/_index.md#scheduling#l1`)
     - section ""  (`content/en/docs/reference/_index.md`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "adding kube proxy parameters"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#adding-kube-proxy-parameters`)
     - section "adding kube proxy parameters", block l2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#adding-kube-proxy-parameters#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

