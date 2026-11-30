# Incoming document `k8s-ef6de516cafd7144a443296ab9c4acb3dedf9f56-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `3e9e342135f3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3e9e342135f3b8e3c67fef3a057d872cce906510`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volume-populators-and-data-sources.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-06-30 ("Split the "Volume populators and data sources" content out of the Persistent Volumes page into its own concept page").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/storage/persistent-volumes.md`
     - section "volume populators and data sources"  (`content/en/docs/concepts/storage/persistent-volumes.md#volume-populators-and-data-sources`)
     - section "volume populators and data sources", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#volume-populators-and-data-sources#p1`)
     - section "volume populators and data sources", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#volume-populators-and-data-sources#p3`)
     - section "volume populators and data sources", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#volume-populators-and-data-sources#p2`)
     - section "cross namespace data sources"  (`content/en/docs/concepts/storage/persistent-volumes.md#cross-namespace-data-sources`)
     - section "cross namespace data sources", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#cross-namespace-data-sources#p1`)
     - section "cross namespace data sources", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#cross-namespace-data-sources#p2`)
     - section "cross namespace data sources", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#cross-namespace-data-sources#p3`)
     - section "cross namespace data sources", block p4  (`content/en/docs/concepts/storage/persistent-volumes.md#cross-namespace-data-sources#p4`)
     - section "data source references"  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references`)
     - section "data source references", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references#p1`)
     - section "data source references", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references#p2`)
     - section "data source references", block l3  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references#l3`)
     - section "data source references", block p4  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references#p4`)
     - section "data source references", block l5  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references#l5`)
     - section "data source references", block p6  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references#p6`)
     - section "data source references > using volume populators"  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-volume-populators`)
     - section "data source references > using volume populators", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-volume-populators#p1`)
     - section "data source references > using volume populators", block p3  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-volume-populators#p3`)
     - section "data source references > using volume populators", block p4  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-volume-populators#p4`)
     - section "data source references > using a cross namespace volume data source"  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-a-cross-namespace-volume-data-source`)
     - section "data source references > using a cross namespace volume data source", block p1  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-a-cross-namespace-volume-data-source#p1`)
     - section "data source references > using a cross namespace volume data source", block p2  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-a-cross-namespace-volume-data-source#p2`)
     - section "data source references > using a cross namespace volume data source", block c3  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-a-cross-namespace-volume-data-source#c3`)
     - section "data source references > using a cross namespace volume data source", block c4  (`content/en/docs/concepts/storage/persistent-volumes.md#data-source-references/using-a-cross-namespace-volume-data-source#c4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

