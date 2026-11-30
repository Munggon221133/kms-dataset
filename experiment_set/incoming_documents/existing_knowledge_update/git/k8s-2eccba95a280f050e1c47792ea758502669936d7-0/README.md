# Incoming document `k8s-2eccba95a280f050e1c47792ea758502669936d7-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `dfd00ab1f9dd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha dfd00ab1f9dd8be0ba126d6753981ba2e854e53d`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md` after a documentation change made on 2026-07-06 ("Improve CertificateSigningRequest documentation (#56252)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tls/certificate-issue-client-csr.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "create a kubernetes certificatesigningrequest"  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-a-kubernetes-certificatesigningrequest`)
     - section "create role and rolebinding"  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-role-and-rolebinding`)
     - section "create a kubernetes certificatesigningrequest", block l6  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-a-kubernetes-certificatesigningrequest#l6`)
     - section "create a kubernetes certificatesigningrequest"  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-a-kubernetes-certificatesigningrequest`)
     - section "create role and rolebinding"  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-role-and-rolebinding`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

