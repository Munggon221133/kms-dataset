# Incoming document `k8s-b1f370dd13a6b9e12ca12394393497c5528c7c8d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0); none of the involved pages changed between T0 and this event.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/windows/intro-windows-in-kubernetes.md` after a documentation change made on 2021-01-27 ("Fix some spell checking").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (5):**
   - `existing_knowledge_base/reference/using-api/api-concepts.md`
     - section "resource versions > the resourceversion parameter"  (`content/en/docs/reference/using-api/api-concepts.md#resource-versions/the-resourceversion-parameter`)
     - section "resource versions > the resourceversion parameter", block l14  (`content/en/docs/reference/using-api/api-concepts.md#resource-versions/the-resourceversion-parameter#l14`)
   - `existing_knowledge_base/setup/best-practices/multiple-zones.md`
     - section "control plane behavior"  (`content/en/docs/setup/best-practices/multiple-zones.md#control-plane-behavior`)
     - section "control plane behavior", block p1  (`content/en/docs/setup/best-practices/multiple-zones.md#control-plane-behavior#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/dns-custom-nameservers.md`
     - section "migration to coredns"  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#migration-to-coredns`)
     - section "migration to coredns", block p2  (`content/en/docs/tasks/administer-cluster/dns-custom-nameservers.md#migration-to-coredns#p2`)
   - `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes and policies > pod interactions with topology manager policies"  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies`)
     - section "topology manager scopes and policies > pod interactions with topology manager policies", block p6  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes-and-policies/pod-interactions-with-topology-manager-policies#p6`)
   - `existing_knowledge_base/tasks/configure-pod-container/configure-gmsa.md`
     - section "gmsa limitations"  (`content/en/docs/tasks/configure-pod-container/configure-gmsa.md#gmsa-limitations`)
     - section "gmsa limitations", block p1  (`content/en/docs/tasks/configure-pod-container/configure-gmsa.md#gmsa-limitations#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

