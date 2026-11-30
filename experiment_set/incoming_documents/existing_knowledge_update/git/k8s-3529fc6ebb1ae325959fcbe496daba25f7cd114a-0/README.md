# Incoming document `k8s-3529fc6ebb1ae325959fcbe496daba25f7cd114a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `45a1150178d5`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 45a1150178d57f521ff7fa03195477a5d6374049`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md` after a documentation change made on 2021-06-15 ("Document recovery from broken kubelet certificate").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "check certificate expiration"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#check-certificate-expiration`)
     - section "check certificate expiration", block p8  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#check-certificate-expiration#p8`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

