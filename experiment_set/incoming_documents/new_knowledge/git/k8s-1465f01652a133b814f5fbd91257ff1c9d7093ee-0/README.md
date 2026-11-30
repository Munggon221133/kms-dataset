# Incoming document `k8s-1465f01652a133b814f5fbd91257ff1c9d7093ee-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `091df8ac8b98`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 091df8ac8b98af0c6879f8ffbbf75d5c503efa2c`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tls/certificate-issue-client-csr.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-03-12 ("Move CSR for client certificate to tasks section").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "users in kubernetes"  (`content/en/docs/reference/access-authn-authz/authentication.md#users-in-kubernetes`)
     - section "users in kubernetes", block p5  (`content/en/docs/reference/access-authn-authz/authentication.md#users-in-kubernetes#p5`)
     - section "whats next"  (`content/en/docs/reference/access-authn-authz/authentication.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/reference/access-authn-authz/authentication.md#whats-next#l1`)
   - `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
     - section "whats next"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#whats-next#l1`)
     - section "how to issue a certificate for a user"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user`)
     - section "how to issue a certificate for a user", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user#p1`)
     - section "how to issue a certificate for a user > create private key"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-private-key`)
     - section "how to issue a certificate for a user > create private key", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-private-key#p1`)
     - section "how to issue a certificate for a user > create private key", block c2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-private-key#c2`)
     - section "how to issue a certificate for a user > create a certificatesigningrequest"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-a-certificatesigningrequest`)
     - section "how to issue a certificate for a user > create a certificatesigningrequest", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-a-certificatesigningrequest#p1`)
     - section "how to issue a certificate for a user > create a certificatesigningrequest", block c2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-a-certificatesigningrequest#c2`)
     - section "how to issue a certificate for a user > create a certificatesigningrequest", block p3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-a-certificatesigningrequest#p3`)
     - section "how to issue a certificate for a user > create a certificatesigningrequest", block l4  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-a-certificatesigningrequest#l4`)
     - section "how to issue a certificate for a user > approve the certificatesigningrequest"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/approve-the-certificatesigningrequest`)
     - section "how to issue a certificate for a user > approve the certificatesigningrequest", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/approve-the-certificatesigningrequest#p1`)
     - section "how to issue a certificate for a user > approve the certificatesigningrequest", block p2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/approve-the-certificatesigningrequest#p2`)
     - section "how to issue a certificate for a user > approve the certificatesigningrequest", block c3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/approve-the-certificatesigningrequest#c3`)
     - section "how to issue a certificate for a user > approve the certificatesigningrequest", block p4  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/approve-the-certificatesigningrequest#p4`)
     - section "how to issue a certificate for a user > approve the certificatesigningrequest", block c5  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/approve-the-certificatesigningrequest#c5`)
     - section "how to issue a certificate for a user > get the certificate"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/get-the-certificate`)
     - section "how to issue a certificate for a user > get the certificate", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/get-the-certificate#p1`)
     - section "how to issue a certificate for a user > get the certificate", block c2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/get-the-certificate#c2`)
     - section "how to issue a certificate for a user > get the certificate", block p3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/get-the-certificate#p3`)
     - section "how to issue a certificate for a user > get the certificate", block p4  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/get-the-certificate#p4`)
     - section "how to issue a certificate for a user > get the certificate", block c5  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/get-the-certificate#c5`)
     - section "how to issue a certificate for a user > create role and rolebinding"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-role-and-rolebinding`)
     - section "how to issue a certificate for a user > create role and rolebinding", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-role-and-rolebinding#p1`)
     - section "how to issue a certificate for a user > create role and rolebinding", block p2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-role-and-rolebinding#p2`)
     - section "how to issue a certificate for a user > create role and rolebinding", block c3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-role-and-rolebinding#c3`)
     - section "how to issue a certificate for a user > create role and rolebinding", block p4  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-role-and-rolebinding#p4`)
     - section "how to issue a certificate for a user > create role and rolebinding", block c5  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/create-role-and-rolebinding#c5`)
     - section "how to issue a certificate for a user > add to kubeconfig"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig`)
     - section "how to issue a certificate for a user > add to kubeconfig", block p1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#p1`)
     - section "how to issue a certificate for a user > add to kubeconfig", block p2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#p2`)
     - section "how to issue a certificate for a user > add to kubeconfig", block c3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#c3`)
     - section "how to issue a certificate for a user > add to kubeconfig", block p4  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#p4`)
     - section "how to issue a certificate for a user > add to kubeconfig", block c5  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#c5`)
     - section "how to issue a certificate for a user > add to kubeconfig", block p6  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#p6`)
     - section "how to issue a certificate for a user > add to kubeconfig", block c7  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#how-to-issue-a-certificate-for-a-user/add-to-kubeconfig#c7`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

