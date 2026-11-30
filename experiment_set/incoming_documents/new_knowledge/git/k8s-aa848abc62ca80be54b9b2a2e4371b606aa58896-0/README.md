# Incoming document `k8s-aa848abc62ca80be54b9b2a2e4371b606aa58896-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `2740d85747ec`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2740d85747ec6c376f8ec9ad9360db9c5d7bc6c1`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-12-09 ("Tutorials for Pod Security Admission").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/_index.md`
     - section ""  (`content/en/docs/tutorials/_index.md`)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/tutorials/security/_index.md`, `existing_knowledge_base/tutorials/security/ns-level-pss.md`

Machine-readable version: `expected.json`.

