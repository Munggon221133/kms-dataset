# Incoming document `k8s-781edc66f93d05e927c9b12310addfb3ee25bab0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c051e11e84b8`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c051e11e84b833864d5d919ba1b9ec88c67d3fd5`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/extend-kubernetes/_index.md` after a documentation change made on 2022-09-23 ("Update “Extend Kubernetes” concept overview").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
     - section "adding custom resources"  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#adding-custom-resources`)
     - section "adding custom resources"  (`content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md#adding-custom-resources`)
   - `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/_index.md`
     - section "intro"  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/_index.md#_intro`)
     - section "intro"  (`content/en/docs/concepts/extend-kubernetes/compute-storage-net/_index.md#_intro`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

