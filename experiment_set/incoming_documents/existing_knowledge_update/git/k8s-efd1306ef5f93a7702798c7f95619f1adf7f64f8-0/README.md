# Incoming document `k8s-efd1306ef5f93a7702798c7f95619f1adf7f64f8-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `fb0089e02e3f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha fb0089e02e3f9453650a1861f77ff3b067151b63`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/service.md` after a documentation change made on 2024-04-04 ("Explanation about headless service").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "labels annotations and taints used on api objects > servicekubernetesioheadless"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/servicekubernetesioheadless`)
     - section "labels annotations and taints used on api objects > servicekubernetesioheadless", block p4  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/servicekubernetesioheadless#p4`)
     - section "labels annotations and taints used on api objects > servicebetakubernetesioaws load balancer target group attributes beta", block p2  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/servicebetakubernetesioaws-load-balancer-target-group-attributes-beta#p2`)
     - section "labels annotations and taints used on api objects > control planealphakubernetesioleader deprecated"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects/control-planealphakubernetesioleader-deprecated`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

