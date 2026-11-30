# Incoming document `k8s-189c47191782125c59e735e92c274753f1dfcf1a-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `5580f5c5d4d6`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5580f5c5d4d67890877522213fe1668fdacbb04d`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug-application-cluster/crictl.md` after a documentation change made on 2022-02-02 ("Migrate crictl to docker-cli mapping to references").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
4. **Uncertain** — reviewers disagreed; do not count either way (1):
   - `existing_knowledge_base/reference/tools/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
5. Pages that were created in the same commit (not in the knowledge base yet): `existing_knowledge_base/reference/tools/map-crictl-dockercli.md`

Machine-readable version: `expected.json`.

