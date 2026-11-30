# Incoming document `k8s-61f8737cbd38baba1937171d6073b6d8bdaca65d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `a5644369c3fd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a5644369c3fde9ece1fe6d7fe4071822990999d5`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/configuration/updating-configuration-via-a-configmap.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-04-17 ("Document updating configuration via a ConfigMap").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/configure-pod-container/configure-pod-configmap.md`
     - section "whats next"  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md#whats-next#l1`)
   - `existing_knowledge_base/tutorials/configuration/configure-redis-using-configmap.md`
     - section "whats next"  (`content/en/docs/tutorials/configuration/configure-redis-using-configmap.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tutorials/configuration/configure-redis-using-configmap.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

