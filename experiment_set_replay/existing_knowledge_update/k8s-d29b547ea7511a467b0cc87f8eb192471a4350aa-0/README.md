# Incoming document `k8s-d29b547ea7511a467b0cc87f8eb192471a4350aa-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `b4cd08fcb8e5`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha b4cd08fcb8e55e9fa349f5b346dc5150d01d0b84`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/_index.md` after a documentation change made on 2022-09-22 ("Reorganize “Services, Load Balancing, and Networking” concept").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/cluster-administration/networking.md`
   - `existing_knowledge_base/concepts/services-networking/service-traffic-policy.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

