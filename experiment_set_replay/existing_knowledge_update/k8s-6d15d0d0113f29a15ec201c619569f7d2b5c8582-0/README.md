# Incoming document `k8s-6d15d0d0113f29a15ec201c619569f7d2b5c8582-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f70878a5eae7`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f70878a5eae77d721784c1bceabbf7bcddbf6891`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/containers/images.md` after a documentation change made on 2021-03-08 ("Better document default imagePullPolicy behaviour").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/configuration/overview.md`
     - section "container images"  (`content/en/docs/concepts/configuration/overview.md#container-images`)
     - section "container images", block l2  (`content/en/docs/concepts/configuration/overview.md#container-images#l2`)
     - section "container images", block p5  (`content/en/docs/concepts/configuration/overview.md#container-images#p5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

