# Incoming document `k8s-4e39b99e889323c9e516ee98ac85fa6a9c71933d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `62aeaa6d8479`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 62aeaa6d84795b89b8e440b46a4fd62be43d65dd`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/stateless-application/canary-deployment.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-09-16 ("Add tutorial for deploying a Canary Release and related examples").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (5):**
   - `existing_knowledge_base/concepts/services-networking/service.md`
     - section "services in kubernetes"  (`content/en/docs/concepts/services-networking/service.md#services-in-kubernetes`)
     - section "services in kubernetes"  (`content/en/docs/concepts/services-networking/service.md#services-in-kubernetes`)
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "canary deployment"  (`content/en/docs/concepts/workloads/controllers/deployment.md#canary-deployment`)
     - section ""  (`content/en/docs/concepts/workloads/controllers/deployment.md`)
   - `existing_knowledge_base/concepts/workloads/management.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "canary deployments"  (`content/en/docs/concepts/workloads/management.md#canary-deployments`)
     - section "canary deployments"  (`content/en/docs/concepts/workloads/management.md#canary-deployments`)
   - `existing_knowledge_base/tutorials/stateless-application/expose-external-ip-address.md`
     - section "whats next"  (`content/en/docs/tutorials/stateless-application/expose-external-ip-address.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/tutorials/stateless-application/expose-external-ip-address.md#whats-next#p1`)
   - `existing_knowledge_base/tutorials/stateless-application/guestbook.md`
     - section "whats next"  (`content/en/docs/tutorials/stateless-application/guestbook.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tutorials/stateless-application/guestbook.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

