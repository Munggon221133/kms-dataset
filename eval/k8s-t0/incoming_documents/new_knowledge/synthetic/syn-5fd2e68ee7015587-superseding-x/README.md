# Incoming document `syn-5fd2e68ee7015587-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Kubelets must be in the system:nodes group with username system:node:<nodeName> to be authorized by Node authorization.
- Value in the knowledge base: `system:nodes`
- Value in this document: `system:kubelets`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-5fd2e68ee7015587-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > noderestriction", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#p1`)
   - `datasets/k8s-t0/docs/reference/access-authn-authz/node.md`
     - section "migration considerations > kubelets outside the systemnodes group", block p1  (`content/en/docs/reference/access-authn-authz/node.md#migration-considerations/kubelets-outside-the-systemnodes-group#p1`)
     - section "migration considerations > kubelets with undifferentiated usernames", block p1  (`content/en/docs/reference/access-authn-authz/node.md#migration-considerations/kubelets-with-undifferentiated-usernames#p1`)
     - section "overview", block p9  (`content/en/docs/reference/access-authn-authz/node.md#overview#p9`)
3. `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-5fd2e68ee7015587-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

