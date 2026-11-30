# Incoming document `k8s-1b942ca22083032826d44a58ace5a954f344c51b-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `0209b391a553`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0209b391a55390be12851d5acecf02d9b0e7affb`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/debug-cluster/flow-control.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-09-15 ("Add explanation for APF debug output").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/cluster-administration/flow-control.md`
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/debug-cluster/_index.md`

Machine-readable version: `expected.json`.

