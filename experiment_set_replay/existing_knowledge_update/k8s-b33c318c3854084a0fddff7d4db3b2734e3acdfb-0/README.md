# Incoming document `k8s-b33c318c3854084a0fddff7d4db3b2734e3acdfb-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `057d5de5f4ef`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 057d5de5f4ef2eccdd732b96adabdaa9ded6f86c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volumes.md` after a documentation change made on 2023-08-03 ("Update In-tree storage driver status").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "lifecycle of a volume and claim > reclaiming > retain"  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/retain`)
     - section "lifecycle of a volume and claim > reclaiming > retain", block l2  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/retain#l2`)
     - section "lifecycle of a volume and claim > reclaiming > delete"  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/delete`)
     - section "lifecycle of a volume and claim > reclaiming > delete", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/reclaiming/delete#p1`)
     - section "lifecycle of a volume and claim > expanding persistent volumes claims"  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/expanding-persistent-volumes-claims`)
     - section "lifecycle of a volume and claim > expanding persistent volumes claims", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#lifecycle-of-a-volume-and-claim/expanding-persistent-volumes-claims#l3`)
     - section "types of persistent volumes"  (`content/en/docs/concepts/storage/persistent-volumes.md#types-of-persistent-volumes`)
     - section "types of persistent volumes", block l4  (`content/en/docs/concepts/storage/persistent-volumes.md#types-of-persistent-volumes#l4`)
     - section "types of persistent volumes", block l6  (`content/en/docs/concepts/storage/persistent-volumes.md#types-of-persistent-volumes#l6`)
     - section "persistent volumes > access modes"  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/access-modes`)
     - section "persistent volumes > access modes", block t12  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/access-modes#t12`)
     - section "persistent volumes > reclaim policy"  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/reclaim-policy`)
     - section "persistent volumes > reclaim policy", block l2  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/reclaim-policy#l2`)
     - section "persistent volumes > reclaim policy", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/reclaim-policy#p3`)
     - section "persistent volumes > mount options"  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/mount-options`)
     - section "persistent volumes > mount options", block l4  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/mount-options#l4`)
     - section "persistent volumes > node affinity"  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/node-affinity`)
     - section "persistent volumes > node affinity", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#persistent-volumes/node-affinity#p1`)
     - section "raw block volume support"  (`content/en/docs/concepts/storage/persistent-volumes.md#raw-block-volume-support`)
     - section "raw block volume support", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#raw-block-volume-support#l3`)
   - `existing_knowledge_base/concepts/storage/storage-classes.md`
     - section "the storageclass resource > provisioner"  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/provisioner`)
     - section "the storageclass resource > provisioner", block t2  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/provisioner#t2`)
     - section "the storageclass resource > allow volume expansion"  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/allow-volume-expansion`)
     - section "the storageclass resource > allow volume expansion", block t3  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/allow-volume-expansion#t3`)
     - section "the storageclass resource > volume binding mode"  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/volume-binding-mode`)
     - section "the storageclass resource > volume binding mode", block l5  (`content/en/docs/concepts/storage/storage-classes.md#the-storageclass-resource/volume-binding-mode#l5`)
     - section "parameters > openstack cinder"  (`content/en/docs/concepts/storage/storage-classes.md#parameters/openstack-cinder`)
     - section "parameters > openstack cinder", block c1  (`content/en/docs/concepts/storage/storage-classes.md#parameters/openstack-cinder#c1`)
     - section "parameters > openstack cinder", block l2  (`content/en/docs/concepts/storage/storage-classes.md#parameters/openstack-cinder#l2`)
     - section "parameters > openstack cinder", block p3  (`content/en/docs/concepts/storage/storage-classes.md#parameters/openstack-cinder#p3`)
   - `existing_knowledge_base/concepts/storage/windows-storage.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "persistent storage > in tree volume plugins"  (`content/en/docs/concepts/storage/windows-storage.md#persistent-storage/in-tree-volume-plugins`)
     - section "persistent storage > in tree volume plugins", block l2  (`content/en/docs/concepts/storage/windows-storage.md#persistent-storage/in-tree-volume-plugins#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

