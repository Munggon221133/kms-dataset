# Incoming document `k8s-9f5e728cc11bc479cddc3f708733f3fe98683bfe-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d8e3875eeb90`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d8e3875eeb9035954201a8f882bace834f287d85`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/memory-manager.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-01-06 ("Improve memory manager documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/policy/node-resource-managers.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "memory management policies"  (`content/en/docs/concepts/policy/node-resource-managers.md#memory-management-policies`)
     - section "memory management policies", block p2  (`content/en/docs/concepts/policy/node-resource-managers.md#memory-management-policies#p2`)
     - section ""  (`content/en/docs/concepts/policy/node-resource-managers.md`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/tasks/debug/debug-cluster/topology.md`

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

