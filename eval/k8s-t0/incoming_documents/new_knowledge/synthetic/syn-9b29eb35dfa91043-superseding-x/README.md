# Incoming document `syn-9b29eb35dfa91043-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: CertificateSigningRequests belong to the `certificates.k8s.io` API group.
- Value in the knowledge base: `certificates.k8s.io`
- Value in this document: `csr.k8s.io`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-9b29eb35dfa91043-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/reference/access-authn-authz/certificate-signing-requests.md`
     - section "authorization", block l10  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l10`)
     - section "authorization", block l2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l2`)
     - section "authorization", block l6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#authorization#l6`)
   - `datasets/k8s-t0/docs/tasks/tls/managing-tls-in-a-cluster.md`
     - section "intro", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#_intro#p1`)
3. `datasets/k8s-t0/docs/reference/access-authn-authz/synthetic-9b29eb35dfa91043-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

