# Incoming document `k8s-826a91fe9a47843d1ff983de1a0633c5e916b14b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0); none of the involved pages changed between T0 and this event.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/certificates.md` after a documentation change made on 2021-01-14 ("upgrade cfssl installations").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md`
     - section "download and install cfssl"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#download-and-install-cfssl`)
     - section "download and install cfssl", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#download-and-install-cfssl#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

