# Incoming document `syn-b14d0bdf8b7dfb6d-additive`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** human-verified

## What this document is

`document.md` is a synthetic page that **adds new information about something the knowledge base already covers, without changing or contradicting it**.

- Fact it is about: To enable the built-in signer, pass --cluster-signing-cert-file and --cluster-signing-key-file to the controller manager.
- Value in the knowledge base: `--cluster-signing-cert-file`
- New information it adds: Explains the CertificateSigningRequest lifecycle, signer names, certificate lifetime control via --cluster-signing-duration and expirationSeconds, and CSR retention.
- It is a new page. Suggested location: `existing_knowledge_base/tasks/tls/synthetic-b14d0bdf8b7dfb6d-additive.md`

## Expected result after upload

1. **Classification: `additive`.**
2. **Affected documents: none.** No existing document needs to change.
3. The new page should be **linked as related** to these existing passages, which talk about the same thing, but they must **not** be marked for update:
   - section "renew certificates with the kubernetes certificates api > set up a signer", block p3  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-the-kubernetes-certificates-api/set-up-a-signer#p3`) in `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
   - section "a note to cluster administrators", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#a-note-to-cluster-administrators#p1`) in `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md`
4. The page is added to the knowledge base as new knowledge.

Machine-readable version: `expected.json`.

