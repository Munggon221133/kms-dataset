# Incoming document `syn-a12777d6a1d0e2a6-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: `clusterroles` belong to the `rbac.authorization.k8s.io` API group.
- Value in the knowledge base: `rbac.authorization.k8s.io`
- Value in this document: `policy.k8s.io`
- It is a new page. Suggested location: `existing_knowledge_base/reference/kubectl/synthetic-a12777d6a1d0e2a6-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (3)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/authorization.md`
     - section "determine the request verb", block l5  (`content/en/docs/reference/access-authn-authz/authorization.md#determine-the-request-verb#l5`)
   - `existing_knowledge_base/reference/access-authn-authz/rbac.md`
     - section "privilege escalation prevention and bootstrapping > restrictions on role creation or update", block l2  (`content/en/docs/reference/access-authn-authz/rbac.md#privilege-escalation-prevention-and-bootstrapping/restrictions-on-role-creation-or-update#l2`)
     - section "privilege escalation prevention and bootstrapping > restrictions on role creation or update", block l4  (`content/en/docs/reference/access-authn-authz/rbac.md#privilege-escalation-prevention-and-bootstrapping/restrictions-on-role-creation-or-update#l4`)
   - `existing_knowledge_base/reference/kubectl/overview.md`
     - section "resource types", block t3  (`content/en/docs/reference/kubectl/overview.md#resource-types#t3`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

