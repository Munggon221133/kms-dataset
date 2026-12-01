# Incoming document `syn-8026f67bf4033f47-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: To enable the built-in signer, pass --cluster-signing-cert-file and --cluster-signing-key-file to the controller manager.
- Value in the knowledge base: `--cluster-signing-key-file`
- Value in this document: `--cluster-signing-private-key-file`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `existing_knowledge_base/tasks/tls/synthetic-8026f67bf4033f47-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "renew certificates with the kubernetes certificates api > set up a signer", block p3  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-the-kubernetes-certificates-api/set-up-a-signer#p3`)
   - `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md`
     - section "a note to cluster administrators", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#a-note-to-cluster-administrators#p1`)
3. `existing_knowledge_base/tasks/tls/synthetic-8026f67bf4033f47-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

