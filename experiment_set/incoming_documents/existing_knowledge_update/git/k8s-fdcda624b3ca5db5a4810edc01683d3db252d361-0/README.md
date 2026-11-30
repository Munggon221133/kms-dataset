# Incoming document `k8s-fdcda624b3ca5db5a4810edc01683d3db252d361-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a4d3e33105ad`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a4d3e33105ad5f17c4715dbf15e2b85e8d91b16c`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/api-concepts.md` after a documentation change made on 2021-02-13 ("fixed some typos and grammatical mistakes").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/security/controlling-access.md`
     - section "transport security"  (`content/en/docs/concepts/security/controlling-access.md#transport-security`)
     - section "transport security", block p2  (`content/en/docs/concepts/security/controlling-access.md#transport-security#p2`)
     - section "api server ports and ips"  (`content/en/docs/concepts/security/controlling-access.md#api-server-ports-and-ips`)
     - section "api server ports and ips", block p2  (`content/en/docs/concepts/security/controlling-access.md#api-server-ports-and-ips#p2`)
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "authentication strategies > service account tokens"  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/service-account-tokens`)
     - section "authentication strategies > service account tokens", block p6  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/service-account-tokens#p6`)
     - section "user impersonation"  (`content/en/docs/reference/access-authn-authz/authentication.md#user-impersonation`)
     - section "user impersonation", block l5  (`content/en/docs/reference/access-authn-authz/authentication.md#user-impersonation#l5`)
     - section "authentication strategies > service account tokens"  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/service-account-tokens`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

