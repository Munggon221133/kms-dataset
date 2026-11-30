# Incoming document `syn-5fd2e68ee7015587-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: Kubelets must be in the system:nodes group with username system:node:<nodeName> to be authorized by Node authorization.
- Value in the knowledge base: `system:nodes`
- Value in this document: `system:cluster-nodes`
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-5fd2e68ee7015587-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > noderestriction", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#p1`)
   - `existing_knowledge_base/reference/access-authn-authz/node.md`
     - section "migration considerations > kubelets outside the systemnodes group", block p1  (`content/en/docs/reference/access-authn-authz/node.md#migration-considerations/kubelets-outside-the-systemnodes-group#p1`)
     - section "migration considerations > kubelets with undifferentiated usernames", block p1  (`content/en/docs/reference/access-authn-authz/node.md#migration-considerations/kubelets-with-undifferentiated-usernames#p1`)
     - section "overview", block p9  (`content/en/docs/reference/access-authn-authz/node.md#overview#p9`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

