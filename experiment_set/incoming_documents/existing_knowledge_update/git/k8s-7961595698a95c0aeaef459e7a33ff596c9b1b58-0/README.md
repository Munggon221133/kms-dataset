# Incoming document `k8s-7961595698a95c0aeaef459e7a33ff596c9b1b58-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `9a96b8ad274d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 9a96b8ad274d3bd62bcbfcd94ef8849cf2fb8e52`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md` after a documentation change made on 2024-09-27 ("Tweak kubeadm certs advice").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/administer-cluster/cluster-upgrade.md`
     - section "intro"  (`content/en/docs/tasks/administer-cluster/cluster-upgrade.md#_intro`)
     - section "intro"  (`content/en/docs/tasks/administer-cluster/cluster-upgrade.md#_intro`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md`
     - section "intro"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#_intro`)
     - section "intro"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade.md#_intro`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

