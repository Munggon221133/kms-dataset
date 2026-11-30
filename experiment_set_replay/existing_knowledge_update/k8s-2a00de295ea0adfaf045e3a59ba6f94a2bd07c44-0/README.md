# Incoming document `k8s-2a00de295ea0adfaf045e3a59ba6f94a2bd07c44-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `cfc7acbbcf58`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cfc7acbbcf5816e05821e86a497964baa5aeacb1`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/service-accounts.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-07-25 ("Provide a consistent appearance to bullets in service-accounts and rbac").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/security/rbac-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

