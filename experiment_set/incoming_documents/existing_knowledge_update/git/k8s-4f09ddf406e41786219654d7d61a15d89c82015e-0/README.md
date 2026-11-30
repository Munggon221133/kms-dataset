# Incoming document `k8s-4f09ddf406e41786219654d7d61a15d89c82015e-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `89b8137a58b3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 89b8137a58b3031830aac450f79125ecfab092f3`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/extend-kubernetes/compute-storage-net/device-plugins.md` after a documentation change made on 2026-04-24 ("Clarify hardcoded device plugins path in documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/node/kubelet-files.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "state > checkpoint file for device manager"  (`content/en/docs/reference/node/kubelet-files.md#state/checkpoint-file-for-device-manager`)
     - section "state > checkpoint file for device manager", block p1  (`content/en/docs/reference/node/kubelet-files.md#state/checkpoint-file-for-device-manager#p1`)
     - section "state > device plugins"  (`content/en/docs/reference/node/kubelet-files.md#state/device-plugins`)
     - section "state > device plugins", block p3  (`content/en/docs/reference/node/kubelet-files.md#state/device-plugins#p3`)
     - section "state > pod resources api"  (`content/en/docs/reference/node/kubelet-files.md#state/pod-resources-api`)
     - section "state > pod resources api", block p1  (`content/en/docs/reference/node/kubelet-files.md#state/pod-resources-api#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

