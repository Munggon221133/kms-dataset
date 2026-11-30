# Incoming document `k8s-821ca22ac183b88e8b8e7bb0364b7e34320c82f4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c2a387e66832`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c2a387e6683233a3dcbf654cf6c1b07bdde1fcbd`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/security-checklist.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-05-15 ("Add links between Securing a Cluster and Security Checklist for alignment").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/administer-cluster/securing-a-cluster.md`

Machine-readable version: `expected.json`.

