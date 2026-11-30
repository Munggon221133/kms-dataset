# Incoming document `k8s-d078b427b89f32e12a81078fe4e1a3b946446c9c-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `85868d8fcc68`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 85868d8fcc68e989e1c0e78e93c526663bc94226`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/use-cascading-deletion.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-07-27 ("Create garbage collection docs").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/cluster-administration/kubelet-garbage-collection.md`
     - section "intro"  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#_intro#p2`)
     - section "image collection"  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#image-collection`)
     - section "image collection", block p1  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#image-collection#p1`)
     - section "image collection", block p2  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#image-collection#p2`)
     - section "container collection"  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#container-collection`)
     - section "container collection", block p1  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#container-collection#p1`)
     - section "container collection", block p2  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#container-collection#p2`)
     - section "container collection", block p3  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#container-collection#p3`)
     - section "user configuration"  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#user-configuration`)
     - section "user configuration", block p1  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#user-configuration#p1`)
     - section "user configuration", block l2  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#user-configuration#l2`)
     - section "user configuration", block p3  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#user-configuration#p3`)
     - section "user configuration", block l4  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#user-configuration#l4`)
     - section "user configuration", block p5  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#user-configuration#p5`)
     - section "deprecation"  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#deprecation`)
     - section "deprecation", block p1  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#deprecation#p1`)
     - section "deprecation", block p2  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#deprecation#p2`)
     - section "deprecation", block t3  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#deprecation#t3`)
     - section "whats next"  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/concepts/cluster-administration/kubelet-garbage-collection.md#whats-next#p1`)
   - `existing_knowledge_base/concepts/containers/images.md`
     - section "whats next"  (`content/en/docs/concepts/containers/images.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/containers/images.md#whats-next#l1`)
   - `existing_knowledge_base/concepts/workloads/controllers/garbage-collection.md`
     - section "intro"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#_intro#p1`)
     - section "owners and dependents"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents`)
     - section "owners and dependents", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p1`)
     - section "owners and dependents", block p2  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p2`)
     - section "owners and dependents", block p3  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p3`)
     - section "owners and dependents", block p4  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p4`)
     - section "owners and dependents", block p5  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p5`)
     - section "owners and dependents", block p6  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p6`)
     - section "owners and dependents", block c7  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#c7`)
     - section "owners and dependents", block p8  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p8`)
     - section "owners and dependents", block c9  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#c9`)
     - section "owners and dependents", block p10  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p10`)
     - section "owners and dependents", block p11  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p11`)
     - section "owners and dependents", block p12  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p12`)
     - section "owners and dependents", block p13  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#owners-and-dependents#p13`)
     - section "controlling how the garbage collector deletes dependents"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents`)
     - section "controlling how the garbage collector deletes dependents", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents#p1`)
     - section "controlling how the garbage collector deletes dependents", block p2  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents#p2`)
     - section "controlling how the garbage collector deletes dependents > foreground cascading deletion"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/foreground-cascading-deletion`)
     - section "controlling how the garbage collector deletes dependents > foreground cascading deletion", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/foreground-cascading-deletion#p1`)
     - section "controlling how the garbage collector deletes dependents > foreground cascading deletion", block l2  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/foreground-cascading-deletion#l2`)
     - section "controlling how the garbage collector deletes dependents > foreground cascading deletion", block p3  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/foreground-cascading-deletion#p3`)
     - section "controlling how the garbage collector deletes dependents > foreground cascading deletion", block p4  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/foreground-cascading-deletion#p4`)
     - section "controlling how the garbage collector deletes dependents > foreground cascading deletion", block p5  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/foreground-cascading-deletion#p5`)
     - section "controlling how the garbage collector deletes dependents > background cascading deletion"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/background-cascading-deletion`)
     - section "controlling how the garbage collector deletes dependents > background cascading deletion", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/background-cascading-deletion#p1`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p1`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p2  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p2`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block c3  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#c3`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p4  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p4`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block c5  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#c5`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p6  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p6`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block c7  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#c7`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p8  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p8`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p9  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p9`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p10  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p10`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block p11  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#p11`)
     - section "controlling how the garbage collector deletes dependents > setting the cascading deletion policy", block c12  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/setting-the-cascading-deletion-policy#c12`)
     - section "controlling how the garbage collector deletes dependents > additional note on deployments"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/additional-note-on-deployments`)
     - section "controlling how the garbage collector deletes dependents > additional note on deployments", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#controlling-how-the-garbage-collector-deletes-dependents/additional-note-on-deployments#p1`)
     - section "known issues"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#known-issues`)
     - section "known issues", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#known-issues#p1`)
     - section "whats next"  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#whats-next#p1`)
     - section "whats next", block p2  (`content/en/docs/concepts/workloads/controllers/garbage-collection.md#whats-next#p2`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/concepts/architecture/garbage-collection.md`, `existing_knowledge_base/concepts/overview/working-with-objects/finalizers.md`, `existing_knowledge_base/concepts/overview/working-with-objects/owners-dependents.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

