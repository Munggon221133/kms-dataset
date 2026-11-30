# Incoming document `k8s-0246de63f56aedaaec47a4222a36fa7d9d7a184c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0debd148bf67`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0debd148bf67b02db08cfe143c59c2077990560a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/volume-health-monitoring.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-06-01 ("tweak line wrappings in concepts/storage/").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/storage/volume-pvc-datasource.md`
     - section "intro"  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#_intro#p1`)
     - section "introduction"  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#introduction`)
     - section "introduction", block p1  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#introduction#p1`)
     - section "introduction", block p2  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#introduction#p2`)
     - section "introduction", block p3  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#introduction#p3`)
     - section "introduction", block l5  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#introduction#l5`)
     - section "provisioning"  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#provisioning`)
     - section "provisioning", block p1  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#provisioning#p1`)
     - section "provisioning", block p3  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#provisioning#p3`)
     - section "provisioning", block p4  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#provisioning#p4`)
     - section "usage"  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#usage`)
     - section "usage", block p1  (`content/en/docs/concepts/storage/volume-pvc-datasource.md#usage#p1`)
   - `existing_knowledge_base/concepts/storage/volume-snapshot-classes.md`
     - section "the volumesnapshotclass resource"  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource`)
     - section "the volumesnapshotclass resource", block p3  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource#p3`)
     - section "the volumesnapshotclass resource > deletionpolicy"  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource/deletionpolicy`)
     - section "the volumesnapshotclass resource > deletionpolicy", block p1  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource/deletionpolicy#p1`)
     - section "the volumesnapshotclass resource > deletionpolicy", block p2  (`content/en/docs/concepts/storage/volume-snapshot-classes.md#the-volumesnapshotclass-resource/deletionpolicy#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

