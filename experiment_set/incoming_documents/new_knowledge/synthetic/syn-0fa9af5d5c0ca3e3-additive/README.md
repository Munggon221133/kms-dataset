# Incoming document `syn-0fa9af5d5c0ca3e3-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Approving certificate requests requires permission for the `approve` verb on the `signers` resource in the `certificates.k8s.io` group.
- Value in the knowledge base: ``approve``
- New information it adds: How to split requesting, approving and signing across separate RBAC roles, restrict an approver to one signer with resourceNames, and verify bindings with kubectl auth can-i.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-0fa9af5d5c0ca3e3-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "what does each admission controller do > certificateapproval", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/certificateapproval#p1`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
   - section "authorization", block l6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l6`) in `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

