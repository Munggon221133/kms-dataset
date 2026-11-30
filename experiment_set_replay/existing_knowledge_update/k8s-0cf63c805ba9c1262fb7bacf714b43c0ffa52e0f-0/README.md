# Incoming document `k8s-0cf63c805ba9c1262fb7bacf714b43c0ffa52e0f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `773411fa3c74`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 773411fa3c74fe37746e73036ee3a54e1de9c91a`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/containers/images.md` after a documentation change made on 2021-08-30 ("Migrate good practice for container images into Containers section").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/configuration/overview.md`
     - section "container images"  (`content/en/docs/concepts/configuration/overview.md#container-images`)
     - section "container images", block p1  (`content/en/docs/concepts/configuration/overview.md#container-images#p1`)
     - section "container images", block l2  (`content/en/docs/concepts/configuration/overview.md#container-images#l2`)
     - section "container images", block p3  (`content/en/docs/concepts/configuration/overview.md#container-images#p3`)
     - section "container images", block p4  (`content/en/docs/concepts/configuration/overview.md#container-images#p4`)
     - section "container images", block p5  (`content/en/docs/concepts/configuration/overview.md#container-images#p5`)

Machine-readable version: `expected.json`.

