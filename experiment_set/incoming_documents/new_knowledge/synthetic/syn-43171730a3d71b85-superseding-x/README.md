# Incoming document `syn-43171730a3d71b85-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** dev  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: Kubeconfig user client keys are stored in the `client-key-data` field.
- Value in the knowledge base: `client-key-data`
- Value in this document: `client-private-key-data`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/tls/synthetic-43171730a3d71b85-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (3)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/access-application-cluster/configure-access-multiple-clusters.md`
     - section "define clusters users and contexts", block p17  (`content/en/docs/tasks/access-application-cluster/configure-access-multiple-clusters.md#define-clusters-users-and-contexts#p17`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "check certificate expiration", block p9  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#check-certificate-expiration#p9`)
   - `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)
3. `existing_knowledge_base/tasks/tls/synthetic-43171730a3d71b85-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

