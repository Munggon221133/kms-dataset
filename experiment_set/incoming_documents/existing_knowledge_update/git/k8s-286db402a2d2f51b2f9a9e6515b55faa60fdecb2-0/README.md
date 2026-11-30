# Incoming document `k8s-286db402a2d2f51b2f9a9e6515b55faa60fdecb2-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a50554d5a80e`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a50554d5a80eb12a18febc64e4774c6f1dbe5674`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/components.md` after a documentation change made on 2021-10-22 ("Make  figure sizing more responsive").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (5):**
   - `existing_knowledge_base/concepts/scheduling-eviction/scheduling-framework.md`
     - section "framework workflow > extension points"  (`content/en/docs/concepts/scheduling-eviction/scheduling-framework.md#framework-workflow/extension-points`)
     - section "framework workflow > extension points", block p3  (`content/en/docs/concepts/scheduling-eviction/scheduling-framework.md#framework-workflow/extension-points#p3`)
   - `existing_knowledge_base/concepts/security/overview.md`
     - section "the 4cs of cloud native security"  (`content/en/docs/concepts/security/overview.md#the-4cs-of-cloud-native-security`)
     - section "the 4cs of cloud native security", block p3  (`content/en/docs/concepts/security/overview.md#the-4cs-of-cloud-native-security#p3`)
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "using pods > how pods manage multiple containers"  (`content/en/docs/concepts/workloads/pods/_index.md#using-pods/how-pods-manage-multiple-containers`)
     - section "using pods > how pods manage multiple containers", block p3  (`content/en/docs/concepts/workloads/pods/_index.md#using-pods/how-pods-manage-multiple-containers#p3`)
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "pod lifetime"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-lifetime`)
     - section "pod lifetime", block p5  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-lifetime#p5`)
   - `existing_knowledge_base/tasks/administer-cluster/nodelocaldns.md`
     - section "architecture diagram"  (`content/en/docs/tasks/administer-cluster/nodelocaldns.md#architecture-diagram`)
     - section "architecture diagram", block p2  (`content/en/docs/tasks/administer-cluster/nodelocaldns.md#architecture-diagram#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

