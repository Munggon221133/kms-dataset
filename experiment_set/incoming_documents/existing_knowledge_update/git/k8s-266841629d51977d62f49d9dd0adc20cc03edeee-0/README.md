# Incoming document `k8s-266841629d51977d62f49d9dd0adc20cc03edeee-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d29b547ea751`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d29b547ea7511a467b0cc87f8eb192471a4350aa`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md` after a documentation change made on 2022-09-22 ("remove unused repo gpgkey for yum repo").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

