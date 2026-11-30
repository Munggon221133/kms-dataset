# Incoming document `k8s-24c84387acccfc58a2630fbf745ca366d30885a4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e2eff1fa69d6`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e2eff1fa69d66078338090c858ac172367a3d989`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/access-application-cluster/access-cluster.md` after a documentation change made on 2021-12-06 ("Remove the duplicate content from access-cluster.md").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/access-cluster-services.md`
     - section "accessing services running on the cluster > discovering builtin services > manually constructing apiserver proxy urls"  (`content/en/docs/tasks/administer-cluster/access-cluster-services.md#accessing-services-running-on-the-cluster/discovering-builtin-services/manually-constructing-apiserver-proxy-urls`)
     - section "accessing services running on the cluster > discovering builtin services > manually constructing apiserver proxy urls", block p2  (`content/en/docs/tasks/administer-cluster/access-cluster-services.md#accessing-services-running-on-the-cluster/discovering-builtin-services/manually-constructing-apiserver-proxy-urls#p2`)
     - section "accessing services running on the cluster > discovering builtin services > manually constructing apiserver proxy urls"  (`content/en/docs/tasks/administer-cluster/access-cluster-services.md#accessing-services-running-on-the-cluster/discovering-builtin-services/manually-constructing-apiserver-proxy-urls`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

