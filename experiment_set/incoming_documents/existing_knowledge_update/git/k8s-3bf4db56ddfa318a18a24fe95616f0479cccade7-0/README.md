# Incoming document `k8s-3bf4db56ddfa318a18a24fe95616f0479cccade7-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `3e9dab9397d3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 3e9dab9397d33946ec3d25f3a88c2cabeef7e19f`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md` after a documentation change made on 2023-10-07 ("Update outdated jq link").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/kubectl/cheatsheet.md`
     - section "viewing and finding resources"  (`content/en/docs/reference/kubectl/cheatsheet.md#viewing-and-finding-resources`)
     - section "viewing and finding resources", block c1  (`content/en/docs/reference/kubectl/cheatsheet.md#viewing-and-finding-resources#c1`)
   - `existing_knowledge_base/tasks/administer-cluster/verify-signed-artifacts.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/verify-signed-artifacts.md#before-you-begin`)
     - section "before you begin", block l2  (`content/en/docs/tasks/administer-cluster/verify-signed-artifacts.md#before-you-begin#l2`)

Machine-readable version: `expected.json`.

