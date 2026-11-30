# Incoming document `k8s-0c5cb411ea7aff5070542c88f8a14176519ebb40-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `73e33f61b2de`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 73e33f61b2defc21dcd501b7c981215191ac4586`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md` after a documentation change made on 2023-12-11 ("kubeadm: add section on how to use the "generate-csr" command").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-certs.md`
     - section "kubeadm certs generate csr"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-certs.md#kubeadm-certs-generate-csr`)
     - section "kubeadm certs generate csr", block p1  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-certs.md#kubeadm-certs-generate-csr#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

