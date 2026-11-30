# Incoming document `k8s-4d5ce0b6f17197d189ac12e5361fb1e6f49a87a1-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `0038e37d8c03`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0038e37d8c03c0febd75a203976c59090d658c9e`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/resource-management/effective-pod-requests-limits.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-11-16 ("Add effective Pod requests and limits page").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/workloads/pods/init-containers.md`
     - section "understanding init containers > differences from regular containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#understanding-init-containers/differences-from-regular-containers`)
     - section "understanding init containers > differences from regular containers", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#understanding-init-containers/differences-from-regular-containers#p1`)
     - section "detailed behavior > resource sharing within containers"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers`)
     - section "detailed behavior > resource sharing within containers", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#p1`)
     - section "detailed behavior > resource sharing within containers", block l2  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#l2`)
     - section "detailed behavior > resource sharing within containers", block p3  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#p3`)
     - section "detailed behavior > resource sharing within containers", block p4  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#p4`)
     - section "detailed behavior > resource sharing within containers", block l5  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#l5`)
     - section "detailed behavior > resource sharing within containers", block p6  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers#p6`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#p1`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block p2  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#p2`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block c3  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#c3`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block l4  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#l4`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block p5  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#p5`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block c6  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#c6`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block l7  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#l7`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block p8  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#p8`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block c9  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#c9`)
     - section "detailed behavior > resource sharing within containers > examples of effective requests", block l10  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/resource-sharing-within-containers/examples-of-effective-requests#l10`)
     - section "detailed behavior > init containers and linux cgroups"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/init-containers-and-linux-cgroups`)
     - section "detailed behavior > init containers and linux cgroups", block p1  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior/init-containers-and-linux-cgroups#p1`)
     - section "detailed behavior"  (`content/en/docs/concepts/workloads/pods/init-containers.md#detailed-behavior`)
   - `existing_knowledge_base/concepts/workloads/pods/sidecar-containers.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "resource sharing within containers"  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers`)
     - section "resource sharing within containers", block p1  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers#p1`)
     - section "resource sharing within containers", block l2  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers#l2`)
     - section "resource sharing within containers", block p3  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers#p3`)
     - section "resource sharing within containers", block p4  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers#p4`)
     - section "resource sharing within containers", block l5  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers#l5`)
     - section "resource sharing within containers", block p6  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers#p6`)
     - section "resource sharing within containers > examples of effective requests"  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests`)
     - section "resource sharing within containers > examples of effective requests", block p1  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#p1`)
     - section "resource sharing within containers > examples of effective requests", block p2  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#p2`)
     - section "resource sharing within containers > examples of effective requests", block c3  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#c3`)
     - section "resource sharing within containers > examples of effective requests", block l4  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#l4`)
     - section "resource sharing within containers > examples of effective requests", block p5  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#p5`)
     - section "resource sharing within containers > examples of effective requests", block c6  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#c6`)
     - section "resource sharing within containers > examples of effective requests", block l7  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#l7`)
     - section "resource sharing within containers > examples of effective requests", block p8  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#p8`)
     - section "resource sharing within containers > examples of effective requests", block c9  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#c9`)
     - section "resource sharing within containers > examples of effective requests", block l10  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/examples-of-effective-requests#l10`)
     - section "resource sharing within containers > sidecar containers and linux cgroups"  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/sidecar-containers-and-linux-cgroups`)
     - section "resource sharing within containers > sidecar containers and linux cgroups", block p1  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md#resource-sharing-within-containers/sidecar-containers-and-linux-cgroups#p1`)
     - section ""  (`content/en/docs/concepts/workloads/pods/sidecar-containers.md`)
   - `existing_knowledge_base/tasks/administer-cluster/topology-manager.md`
     - section "topology manager scopes > pod scope"  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes/pod-scope`)
     - section "topology manager scopes > pod scope", block p4  (`content/en/docs/tasks/administer-cluster/topology-manager.md#topology-manager-scopes/pod-scope#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

