# Incoming document `k8s-13d9b634d494d9fb903929e83b080dbf3ce8c253-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `542d1d168d15`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 542d1d168d150e21cce90ba0e3c770f7422bef80`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/storage-classes.md` after a documentation change made on 2025-11-13 ("remove broken links to examples").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
4. **Uncertain** — reviewers disagreed; do not count either way (4):
   - `existing_knowledge_base/tasks/access-application-cluster/configure-dns-cluster.md`
   - `existing_knowledge_base/tasks/administer-cluster/dns-debugging-resolution.md`
   - `existing_knowledge_base/tutorials/stateful-application/basic-stateful-set.md`
   - `existing_knowledge_base/tutorials/stateful-application/zookeeper.md`

Machine-readable version: `expected.json`.

