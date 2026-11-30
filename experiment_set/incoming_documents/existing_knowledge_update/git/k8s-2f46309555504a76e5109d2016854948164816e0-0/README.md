# Incoming document `k8s-2f46309555504a76e5109d2016854948164816e0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c8df0aca6c04`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c8df0aca6c042cc45a87b3dcf495b713b1568c71`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/sidecar-containers.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-11-15 ("Fix effective request/limit calculation for sidecar containers").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/pods/init-containers.md`
     - section "detailed behavior > resource sharing within containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers`)
     - section "detailed behavior > resource sharing within containers", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#p1`)
     - section "detailed behavior > resource sharing within containers", block l2  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#l2`)
     - section "detailed behavior > resource sharing within containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers`)
   - `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes > pod scope"  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes/pod-scope`)
     - section "topology manager scopes > pod scope", block p4  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes/pod-scope#p4`)
     - section "topology manager scopes > pod scope", block l5  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes/pod-scope#l5`)
     - section "topology manager scopes > pod scope", block p6  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes/pod-scope#p6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

