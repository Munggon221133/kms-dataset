# Incoming document `k8s-a5ec2187bd7ad9f4bb0119b2547922e93dc7c96d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `53332a1d44ac`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 53332a1d44ac149dc7b44f099a2e664dfe5430ec`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/check-if-dockershim-removal-affects-you.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-03-24 ("updates for dockershim removal").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/setup/production-environment/container-runtimes.md`
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/_index.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

