# Incoming document `k8s-4afced26cb2a00d9e6c0f80bb85a60ccdf2e216f-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `50b90b9429d2`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 50b90b9429d2a178646d81d27144335e01b9192f`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/multi-tenancy.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-04-18 ("Remove references to archived HNC project").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/setup/production-environment/_index.md`
     - section "set limits on workload resources"  (`content/en/docs/setup/production-environment/_index.md#set-limits-on-workload-resources`)
     - section "set limits on workload resources", block l2  (`content/en/docs/setup/production-environment/_index.md#set-limits-on-workload-resources#l2`)

Machine-readable version: `expected.json`.

