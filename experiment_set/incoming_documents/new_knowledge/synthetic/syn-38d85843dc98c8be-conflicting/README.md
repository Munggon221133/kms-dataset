# Incoming document `syn-38d85843dc98c8be-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Projected service account tokens default to an expiration of 1 hour.
- Value in the knowledge base: `1 hour`
- Value in this document: `90 minutes`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-38d85843dc98c8be-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/storage/volumes.md`
     - section "types of volumes > projected > example configuration secrets with a non default permission mode set", block p7  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/projected/example-configuration-secrets-with-a-non-default-permission-mode-set#p7`)
   - `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block p2  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#p2`)
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block p5  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#p5`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

