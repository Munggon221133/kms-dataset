# Incoming document `k8s-7331e54c09c98008bcc2da5fe29a45a808557192-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `5f65b4fcd028`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5f65b4fcd0288db73c32c7c908d90d3031026e3e`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/static-pod.md` after a documentation change made on 2021-08-10 ("static pod not support configmap or secret").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (2):
   - `existing_knowledge_base/concepts/configuration/configmap.md`
   - `existing_knowledge_base/concepts/configuration/secret.md`
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`

Machine-readable version: `expected.json`.

