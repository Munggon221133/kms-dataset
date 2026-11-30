# Incoming document `k8s-7dd4f54996d49afabfaf92bf9b231cbef8d032ae-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f540d2e2e1db`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f540d2e2e1dba135df382dc454ae65b986b6f05e`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/services-networking/ingress.md` after a documentation change made on 2024-09-13 ("Fix some hyperlinks in the markdown files").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/controllers/deployment.md`
     - section "canary deployment"  (`content/en/docs/concepts/workloads/controllers/deployment.md#canary-deployment`)
     - section "canary deployment", block p1  (`content/en/docs/concepts/workloads/controllers/deployment.md#canary-deployment#p1`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (5):
   - `existing_knowledge_base/concepts/windows/intro.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/administer-cluster/decrypt-data.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/administer-cluster/encrypt-data.md`
   - `existing_knowledge_base/tasks/administer-cluster/kms-provider.md`
   - `existing_knowledge_base/tasks/administer-cluster/kubelet-config-file.md`

Machine-readable version: `expected.json`.

