# Incoming document `syn-38d85843dc98c8be-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Projected service account tokens default to an expiration of 1 hour.
- Value in the knowledge base: `1 hour`
- Value in this document: `2 hours`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/access-authn-authz/synthetic-38d85843dc98c8be-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/concepts/storage/volumes.md`
     - section "types of volumes > projected > example configuration secrets with a non default permission mode set", block p7  (`content/en/docs/concepts/storage/volumes.md#types-of-volumes/projected/example-configuration-secrets-with-a-non-default-permission-mode-set#p7`)
   - `existing_knowledge_base/reference/access-authn-authz/service-accounts-admin.md`
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block p2  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#p2`)
     - section "service account automation > serviceaccount admission controller > bound service account token volume", block p5  (`content/en/docs/reference/access-authn-authz/service-accounts-admin.md#service-account-automation/serviceaccount-admission-controller/bound-service-account-token-volume#p5`)
3. `existing_knowledge_base/reference/access-authn-authz/synthetic-38d85843dc98c8be-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

