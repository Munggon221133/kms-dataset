# Incoming document `k8s-0f014c5b3f972d08e7deeec2e28e175d94c57a42-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `8879e6d01cf9`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 8879e6d01cf91b010809a6f0998522afa7bf405d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/network-plugins.md` after a documentation change made on 2022-12-20 ("Add externalSetMarkChain to portmap config").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/troubleshooting-cni-plugin-related-errors.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "an example containerd configuration file"  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/troubleshooting-cni-plugin-related-errors.md#an-example-containerd-configuration-file`)
     - section "an example containerd configuration file", block c5  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/troubleshooting-cni-plugin-related-errors.md#an-example-containerd-configuration-file#c5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

