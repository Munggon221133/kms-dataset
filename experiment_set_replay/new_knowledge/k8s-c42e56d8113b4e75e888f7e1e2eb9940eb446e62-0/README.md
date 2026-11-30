# Incoming document `k8s-c42e56d8113b4e75e888f7e1e2eb9940eb446e62-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `87c692344519`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 87c6923445193d6a5d8b3d029c1f4bb4ee6562cc`.  
**Split:** dev  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/labels-annotations-taints.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-01-20 ("[GSoD'20] Update how the Kubernetes website serves API references").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section "api reference"  (`content/en/docs/reference/_index.md#api-reference`)
     - section "api reference", block l1  (`content/en/docs/reference/_index.md#api-reference#l1`)

Machine-readable version: `expected.json`.

