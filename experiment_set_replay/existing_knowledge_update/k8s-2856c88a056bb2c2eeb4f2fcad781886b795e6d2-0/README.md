# Incoming document `k8s-2856c88a056bb2c2eeb4f2fcad781886b795e6d2-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4a7ecb8c0dad`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4a7ecb8c0dad563aba25b13a757020fac37a71d4`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md` after a documentation change made on 2022-05-22 ("Add imagepolicy.v1alpha1 API").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/_index.md`
     - section "config apis"  (`content/en/docs/reference/_index.md#config-apis`)
     - section "config apis", block l2  (`content/en/docs/reference/_index.md#config-apis#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

