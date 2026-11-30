# Incoming document `k8s-6b51a563501cdcc1b77d60fcecf32ad1a8b08cc5-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `422691d90620`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 422691d906204db03e22abb63202bfc8ed5c6a9a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/validating-admission-policy.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-01-02 ("Add admission config API and fixes references to the API").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l2  (`content/en/docs/reference/_index.md#config-apis#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

