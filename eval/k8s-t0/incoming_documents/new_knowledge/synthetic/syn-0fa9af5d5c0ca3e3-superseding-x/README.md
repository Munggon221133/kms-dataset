# Incoming document `syn-0fa9af5d5c0ca3e3-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Approving certificate requests requires permission for the `approve` verb on the `signers` resource in the `certificates.k8s.io` group.
- Value in the knowledge base: ``approve``
- Value in this document: ``authorize``
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-0fa9af5d5c0ca3e3-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > certificateapproval", block p1  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/certificateapproval#p1`)
   - `datasets/k8s-t0/docs/reference/access-authn-authz/certificate-signing-requests.md`
     - section "authorization", block l6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l6`)
3. `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-0fa9af5d5c0ca3e3-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

