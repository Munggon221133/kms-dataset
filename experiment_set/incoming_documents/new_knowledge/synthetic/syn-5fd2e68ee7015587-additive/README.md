# Incoming document `syn-5fd2e68ee7015587-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: Kubelets must be in the system:nodes group with username system:node:<nodeName> to be authorized by Node authorization.
- Value in the knowledge base: `system:nodes`
- New information it adds: How to test and troubleshoot Node authorization using kubectl impersonation (--as, --as-group) and kubectl auth can-i, including comparing two nodes.
- It is a new page. Suggested location: `existing_knowledge_base/reference/access-authn-authz/synthetic-5fd2e68ee7015587-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "what does each admission controller do > noderestriction", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#p1`) in `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
   - section "migration considerations > kubelets outside the systemnodes group", block p1  (`content/en/docs/reference/access-authn-authz/node.md#migration-considerations/kubelets-outside-the-systemnodes-group#p1`) in `existing_knowledge_base/reference/access-authn-authz/node.md`
   - section "migration considerations > kubelets with undifferentiated usernames", block p1  (`content/en/docs/reference/access-authn-authz/node.md#migration-considerations/kubelets-with-undifferentiated-usernames#p1`) in `existing_knowledge_base/reference/access-authn-authz/node.md`
   - section "overview", block p9  (`content/en/docs/reference/access-authn-authz/node.md#overview#p9`) in `existing_knowledge_base/reference/access-authn-authz/node.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

