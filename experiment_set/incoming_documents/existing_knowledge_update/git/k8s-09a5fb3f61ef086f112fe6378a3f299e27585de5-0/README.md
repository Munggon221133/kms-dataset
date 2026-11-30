# Incoming document `k8s-09a5fb3f61ef086f112fe6378a3f299e27585de5-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b7e7a2c4fb73`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b7e7a2c4fb732443b514d9d7945887b3e4351f85`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md` after a documentation change made on 2024-02-19 ("Switch some feature-state shortcodes to be data driven").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/overview/kubernetes-api.md`
     - section "openapi specification > openapi v3"  (`content/en/docs/concepts/overview/kubernetes-api.md#openapi-specification/openapi-v3`)
     - section "openapi specification > openapi v3", block p1  (`content/en/docs/concepts/overview/kubernetes-api.md#openapi-specification/openapi-v3#p1`)
     - section "api discovery > aggregated discovery"  (`content/en/docs/concepts/overview/kubernetes-api.md#api-discovery/aggregated-discovery`)
     - section "api discovery > aggregated discovery", block p1  (`content/en/docs/concepts/overview/kubernetes-api.md#api-discovery/aggregated-discovery#p1`)
   - `existing_knowledge_base/concepts/workloads/pods/pod-qos.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "memory qos with cgroup v2"  (`content/en/docs/concepts/workloads/pods/pod-qos.md#memory-qos-with-cgroup-v2`)
     - section "memory qos with cgroup v2", block p1  (`content/en/docs/concepts/workloads/pods/pod-qos.md#memory-qos-with-cgroup-v2#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

