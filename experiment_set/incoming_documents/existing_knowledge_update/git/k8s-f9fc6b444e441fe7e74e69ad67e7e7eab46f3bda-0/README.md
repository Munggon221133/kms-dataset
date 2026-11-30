# Incoming document `k8s-f9fc6b444e441fe7e74e69ad67e7e7eab46f3bda-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `2abcf8bb6d99`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2abcf8bb6d99507890efab32b90add07e2b8a086`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/sidecar-containers.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-11-02 ("[SidecarContainer] provide sidecar best practices hints about exit code").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/configuration/pod-sidecar-containers.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "benefits of a built in sidecar containers"  (`content/en/docs/tutorials/configuration/pod-sidecar-containers.md#benefits-of-a-built-in-sidecar-containers`)
     - section "benefits of a built in sidecar containers"  (`content/en/docs/tutorials/configuration/pod-sidecar-containers.md#benefits-of-a-built-in-sidecar-containers`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

