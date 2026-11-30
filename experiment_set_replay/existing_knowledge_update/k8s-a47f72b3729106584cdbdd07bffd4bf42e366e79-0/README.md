# Incoming document `k8s-a47f72b3729106584cdbdd07bffd4bf42e366e79-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `67e3bb86a4c3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 67e3bb86a4c3a8fa4814f7f6fa87b0cc3c01ec88`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/api-concepts.md` after a documentation change made on 2024-04-22 ("Switch more feature-state shortcodes to be data driven").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (8):**
   - `existing_knowledge_base/reference/using-api/server-side-apply.md`
     - section "intro"  (`content/en/docs/reference/using-api/server-side-apply.md#_intro`)
     - section "intro", block p1  (`content/en/docs/reference/using-api/server-side-apply.md#_intro#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/memory-manager.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/administer-cluster/memory-manager.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/administer-cluster/memory-manager.md#_intro#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/switch-to-evented-pleg.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/administer-cluster/switch-to-evented-pleg.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/administer-cluster/switch-to-evented-pleg.md#_intro#p1`)
   - `existing_knowledge_base/tasks/configure-pod-container/resize-container-resources.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/resize-container-resources.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/configure-pod-container/resize-container-resources.md#_intro#p1`)
   - `existing_knowledge_base/tasks/configure-pod-container/user-namespaces.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/configure-pod-container/user-namespaces.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/configure-pod-container/user-namespaces.md#_intro#p1`)
   - `existing_knowledge_base/tasks/job/pod-failure-policy.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/job/pod-failure-policy.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/job/pod-failure-policy.md#_intro#p1`)
   - `existing_knowledge_base/tasks/network/extend-service-ip-ranges.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#_intro#p1`)
   - `existing_knowledge_base/tasks/run-application/configure-pdb.md`
     - section "unhealthy pod eviction policy"  (`content/en/docs/tasks/run-application/configure-pdb.md#unhealthy-pod-eviction-policy`)
     - section "unhealthy pod eviction policy", block p1  (`content/en/docs/tasks/run-application/configure-pdb.md#unhealthy-pod-eviction-policy#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

