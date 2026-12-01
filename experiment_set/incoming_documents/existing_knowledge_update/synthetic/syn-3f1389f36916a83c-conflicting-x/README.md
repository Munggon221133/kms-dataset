# Incoming document `syn-3f1389f36916a83c-conflicting-x`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: If a pod does not specify a serviceAccountName, it uses the default service account.
- Value in the knowledge base: ``default``
- Value in this document: `the service account named after the Pod's namespace`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (1)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/rbac.md`
     - section "serviceaccount permissions", block l4  (`content/en/docs/reference/access-authn-authz/rbac.md#serviceaccount-permissions#l4`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

