# Incoming document `k8s-9de083393abc2699e38af0cd7485ea6ab7914fc9-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `08ad36dfd739`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 08ad36dfd739fe6529cb483594df50257d6a1d3b`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/access-cluster-api.md` after a documentation change made on 2022-02-24 ("Stop recommending people scrape auto-generated service account tokens").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/access-application-cluster/access-cluster.md`
     - section "directly accessing the rest api > without kubectl proxy"  (`content/en/docs/tasks/access-application-cluster/access-cluster.md#directly-accessing-the-rest-api/without-kubectl-proxy`)
     - section "directly accessing the rest api > without kubectl proxy", block p1  (`content/en/docs/tasks/access-application-cluster/access-cluster.md#directly-accessing-the-rest-api/without-kubectl-proxy#p1`)
     - section "directly accessing the rest api > without kubectl proxy", block c2  (`content/en/docs/tasks/access-application-cluster/access-cluster.md#directly-accessing-the-rest-api/without-kubectl-proxy#c2`)
     - section "directly accessing the rest api > without kubectl proxy", block c6  (`content/en/docs/tasks/access-application-cluster/access-cluster.md#directly-accessing-the-rest-api/without-kubectl-proxy#c6`)
     - section "directly accessing the rest api > without kubectl proxy"  (`content/en/docs/tasks/access-application-cluster/access-cluster.md#directly-accessing-the-rest-api/without-kubectl-proxy`)
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (1):
   - `existing_knowledge_base/concepts/configuration/secret.md`

Machine-readable version: `expected.json`.

