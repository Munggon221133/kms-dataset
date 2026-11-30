# Incoming document `k8s-d1f6abfd93df54f693ea4c6f73c4618e446f321d-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `07ffcd158b43`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 07ffcd158b43d44acff82bd99af0efc0f6eb43c2`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/extensible-admission-controllers.md` after a documentation change made on 2023-04-21 ("Fix examples test for 1.27").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/access-authn-authz/validating-admission-policy.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "getting started with validating admission policy > audit annotations"  (`content/en/docs/reference/access-authn-authz/validating-admission-policy.md#getting-started-with-validating-admission-policy/audit-annotations`)
     - section "getting started with validating admission policy > audit annotations", block p5  (`content/en/docs/reference/access-authn-authz/validating-admission-policy.md#getting-started-with-validating-admission-policy/audit-annotations#p5`)
     - section "getting started with validating admission policy > audit annotations"  (`content/en/docs/reference/access-authn-authz/validating-admission-policy.md#getting-started-with-validating-admission-policy/audit-annotations`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

