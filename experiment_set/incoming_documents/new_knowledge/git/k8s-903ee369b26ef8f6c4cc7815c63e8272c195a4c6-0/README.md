# Incoming document `k8s-903ee369b26ef8f6c4cc7815c63e8272c195a4c6-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `f3244d82b0fc`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f3244d82b0fcaa1d203e7c7fbbdb5e1572c8cbd3`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/certificates.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-02-28 ("Migrate https://kubernetes.io/docs/concepts/cluster-administration/certificates/ to tasks section").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/concepts/cluster-administration/_index.md`
     - section "securing a cluster"  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster`)
     - section "securing a cluster", block l1  (`content/en/docs/concepts/cluster-administration/_index.md#securing-a-cluster#l1`)
   - `existing_knowledge_base/concepts/cluster-administration/certificates.md`
     - section "intro"  (`content/en/docs/concepts/cluster-administration/certificates.md#_intro`)
     - section "intro", block p1  (`content/en/docs/concepts/cluster-administration/certificates.md#_intro#p1`)
     - section "easyrsa"  (`content/en/docs/concepts/cluster-administration/certificates.md#easyrsa`)
     - section "easyrsa", block p1  (`content/en/docs/concepts/cluster-administration/certificates.md#easyrsa#p1`)
     - section "easyrsa", block l2  (`content/en/docs/concepts/cluster-administration/certificates.md#easyrsa#l2`)
     - section "openssl"  (`content/en/docs/concepts/cluster-administration/certificates.md#openssl`)
     - section "openssl", block p1  (`content/en/docs/concepts/cluster-administration/certificates.md#openssl#p1`)
     - section "openssl", block l2  (`content/en/docs/concepts/cluster-administration/certificates.md#openssl#l2`)
     - section "openssl", block p3  (`content/en/docs/concepts/cluster-administration/certificates.md#openssl#p3`)
     - section "cfssl"  (`content/en/docs/concepts/cluster-administration/certificates.md#cfssl`)
     - section "cfssl", block p1  (`content/en/docs/concepts/cluster-administration/certificates.md#cfssl#p1`)
     - section "cfssl", block l2  (`content/en/docs/concepts/cluster-administration/certificates.md#cfssl#l2`)
     - section "distributing self signed ca certificate"  (`content/en/docs/concepts/cluster-administration/certificates.md#distributing-self-signed-ca-certificate`)
     - section "distributing self signed ca certificate", block p1  (`content/en/docs/concepts/cluster-administration/certificates.md#distributing-self-signed-ca-certificate#p1`)
     - section "distributing self signed ca certificate", block p2  (`content/en/docs/concepts/cluster-administration/certificates.md#distributing-self-signed-ca-certificate#p2`)
     - section "distributing self signed ca certificate", block c3  (`content/en/docs/concepts/cluster-administration/certificates.md#distributing-self-signed-ca-certificate#c3`)
     - section "distributing self signed ca certificate", block c4  (`content/en/docs/concepts/cluster-administration/certificates.md#distributing-self-signed-ca-certificate#c4`)
     - section "certificates api"  (`content/en/docs/concepts/cluster-administration/certificates.md#certificates-api`)
     - section "certificates api", block p1  (`content/en/docs/concepts/cluster-administration/certificates.md#certificates-api#p1`)
   - `existing_knowledge_base/reference/access-authn-authz/authentication.md`
     - section "authentication strategies > x509 client certs"  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/x509-client-certs`)
     - section "authentication strategies > x509 client certs", block p5  (`content/en/docs/reference/access-authn-authz/authentication.md#authentication-strategies/x509-client-certs#p5`)
   - `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually"  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually`)
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)

Machine-readable version: `expected.json`.

