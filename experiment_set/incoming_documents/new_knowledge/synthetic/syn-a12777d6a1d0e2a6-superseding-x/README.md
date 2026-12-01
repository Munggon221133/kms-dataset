# Incoming document `syn-a12777d6a1d0e2a6-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: `clusterroles` belong to the `rbac.authorization.k8s.io` API group.
- Value in the knowledge base: `rbac.authorization.k8s.io`
- Value in this document: `authz.k8s.io`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/reference/kubectl/synthetic-a12777d6a1d0e2a6-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/reference/access-authn-authz/authorization.md`
     - section "determine the request verb", block l5  (`content/en/docs/reference/access-authn-authz/authorization.md#determine-the-request-verb#l5`)
   - `existing_knowledge_base/reference/access-authn-authz/rbac.md`
     - section "privilege escalation prevention and bootstrapping > restrictions on role creation or update", block l2  (`content/en/docs/reference/access-authn-authz/rbac.md#privilege-escalation-prevention-and-bootstrapping/restrictions-on-role-creation-or-update#l2`)
     - section "privilege escalation prevention and bootstrapping > restrictions on role creation or update", block l4  (`content/en/docs/reference/access-authn-authz/rbac.md#privilege-escalation-prevention-and-bootstrapping/restrictions-on-role-creation-or-update#l4`)
   - `existing_knowledge_base/reference/kubectl/overview.md`
     - section "resource types", block t3  (`content/en/docs/reference/kubectl/overview.md#resource-types#t3`)
3. `existing_knowledge_base/reference/kubectl/synthetic-a12777d6a1d0e2a6-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

