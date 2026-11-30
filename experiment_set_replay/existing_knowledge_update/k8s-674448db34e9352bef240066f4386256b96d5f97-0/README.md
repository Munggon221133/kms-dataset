# Incoming document `k8s-674448db34e9352bef240066f4386256b96d5f97-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `88f8d0cf3e97`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 88f8d0cf3e97d646cd9865ba9f2a920a0b3e16b1`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/scheduling/config.md` after a documentation change made on 2023-12-14 ("Config API for v1.29").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (6):**
   - `existing_knowledge_base/concepts/configuration/manage-resources-containers.md`
     - section "extended resources > managing extended resources > cluster level extended resources"  (`content/en/docs/concepts/configuration/manage-resources-containers.md#extended-resources/managing-extended-resources/cluster-level-extended-resources`)
     - section "extended resources > managing extended resources > cluster level extended resources", block p2  (`content/en/docs/concepts/configuration/manage-resources-containers.md#extended-resources/managing-extended-resources/cluster-level-extended-resources#p2`)
     - section "whats next"  (`content/en/docs/concepts/configuration/manage-resources-containers.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/configuration/manage-resources-containers.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/scheduling-eviction/kube-scheduler.md`
     - section "whats next"  (`content/en/docs/concepts/scheduling-eviction/kube-scheduler.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/scheduling-eviction/kube-scheduler.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/scheduling-eviction/resource-bin-packing.md`
     - section "enabling bin packing using mostallocated strategy"  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-mostallocated-strategy`)
     - section "enabling bin packing using mostallocated strategy", block c3  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-mostallocated-strategy#c3`)
     - section "enabling bin packing using mostallocated strategy", block p4  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-mostallocated-strategy#p4`)
     - section "enabling bin packing using requestedtocapacityratio"  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-requestedtocapacityratio`)
     - section "enabling bin packing using requestedtocapacityratio", block p1  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-requestedtocapacityratio#p1`)
     - section "enabling bin packing using requestedtocapacityratio", block c3  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-requestedtocapacityratio#c3`)
     - section "enabling bin packing using requestedtocapacityratio", block p5  (`content/en/docs/concepts/scheduling-eviction/resource-bin-packing.md#enabling-bin-packing-using-requestedtocapacityratio#p5`)
   - `existing_knowledge_base/concepts/scheduling-eviction/scheduler-perf-tuning.md`
     - section "setting the threshold"  (`content/en/docs/concepts/scheduling-eviction/scheduler-perf-tuning.md#setting-the-threshold`)
     - section "setting the threshold", block p2  (`content/en/docs/concepts/scheduling-eviction/scheduler-perf-tuning.md#setting-the-threshold#p2`)
     - section "whats next"  (`content/en/docs/concepts/scheduling-eviction/scheduler-perf-tuning.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/scheduling-eviction/scheduler-perf-tuning.md#whats-next#l1`)
   - `existing_knowledge_base/reference/_index.md`
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l2  (`content/en/docs/reference/_index.md#config-apis#l2`)
   - `existing_knowledge_base/tasks/extend-kubernetes/configure-multiple-schedulers.md`
     - section "define a kubernetes deployment for the scheduler"  (`content/en/docs/tasks/extend-kubernetes/configure-multiple-schedulers.md#define-a-kubernetes-deployment-for-the-scheduler`)
     - section "define a kubernetes deployment for the scheduler", block p4  (`content/en/docs/tasks/extend-kubernetes/configure-multiple-schedulers.md#define-a-kubernetes-deployment-for-the-scheduler#p4`)
     - section "define a kubernetes deployment for the scheduler", block p6  (`content/en/docs/tasks/extend-kubernetes/configure-multiple-schedulers.md#define-a-kubernetes-deployment-for-the-scheduler#p6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

