# Incoming document `syn-8026f67bf4033f47-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: To enable the built-in signer, pass --cluster-signing-cert-file and --cluster-signing-key-file to the controller manager.
- Value in the knowledge base: `--cluster-signing-key-file`
- Value in this document: `--cluster-signing-private-key-file`
- It is a new page. Suggested location: `existing_knowledge_base/tasks/tls/synthetic-8026f67bf4033f47-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "renew certificates with the kubernetes certificates api > set up a signer", block p3  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-the-kubernetes-certificates-api/set-up-a-signer#p3`)
   - `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md`
     - section "a note to cluster administrators", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#a-note-to-cluster-administrators#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

