# Incoming document `k8s-9401ab7fb34ec875293a894d00ed3a723b1efbf5-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `81300bc32f83`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 81300bc32f83ae0305b2fe034ff02fc47cc8d007`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/abac.md` after a documentation change made on 2022-08-24 ("Fix typos on /access-authn-authz").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > extendedresourcetoleration"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/extendedresourcetoleration`)
     - section "what does each admission controller do > extendedresourcetoleration", block p2  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/extendedresourcetoleration#p2`)
     - section "what does each admission controller do > podtolerationrestriction"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/podtolerationrestriction`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

