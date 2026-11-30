# Incoming document `k8s-436256a250dd58fb4f9fc797262ae9ff580e9d3e-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `74e3bb3fd2f6`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 74e3bb3fd2f67050d11d39e7b68947bff55748b5`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/validating-admission-policy.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-09-29 ("Clarify CEL variables available to admission policy matchConditions").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/access-authn-authz/mutating-admission-policy.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "getting started with mutatingadmissionpolicies > create a mutatingadmissionpolicy"  (`content/en/docs/reference/access-authn-authz/mutating-admission-policy.md#getting-started-with-mutatingadmissionpolicies/create-a-mutatingadmissionpolicy`)
     - section "getting started with mutatingadmissionpolicies > create a mutatingadmissionpolicy"  (`content/en/docs/reference/access-authn-authz/mutating-admission-policy.md#getting-started-with-mutatingadmissionpolicies/create-a-mutatingadmissionpolicy`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

