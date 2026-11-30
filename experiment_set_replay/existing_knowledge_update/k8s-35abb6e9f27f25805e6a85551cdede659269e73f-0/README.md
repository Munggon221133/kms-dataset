# Incoming document `k8s-35abb6e9f27f25805e6a85551cdede659269e73f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `37aa6b13e244`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 37aa6b13e24419ea92c6df532847ffad9f9c3e48`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md` after a documentation change made on 2021-10-06 ("Fix the page links to a section that doesn't exist").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/services-networking/dns-pod-service.md`
     - section "pods > pods dns policy"  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/pods-dns-policy`)
     - section "pods > pods dns policy", block l2  (`content/en/docs/concepts/services-networking/dns-pod-service.md#pods/pods-dns-policy#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

