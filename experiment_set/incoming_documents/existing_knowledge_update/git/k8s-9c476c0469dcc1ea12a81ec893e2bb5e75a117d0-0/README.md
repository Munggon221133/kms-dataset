# Incoming document `k8s-9c476c0469dcc1ea12a81ec893e2bb5e75a117d0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e6a1f18c3bd9`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e6a1f18c3bd9c180b7ed33c0fc32429f6b98a228`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/tls/certificate-issue-client-csr.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-07-13 ("Fixing typos and clarity in the TLS task sections in docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/reference/kubectl/_index.md`
     - section "intro"  (`content/en/docs/reference/kubectl/_index.md#_intro`)
     - section "intro", block p5  (`content/en/docs/reference/kubectl/_index.md#_intro#p5`)
   - `existing_knowledge_base/tasks/tls/certificate-rotation.md`
     - section "overview"  (`content/en/docs/tasks/tls/certificate-rotation.md#overview`)
     - section "overview", block p1  (`content/en/docs/tasks/tls/certificate-rotation.md#overview#p1`)
     - section "overview", block p2  (`content/en/docs/tasks/tls/certificate-rotation.md#overview#p2`)
     - section "understanding the certificate rotation configuration"  (`content/en/docs/tasks/tls/certificate-rotation.md#understanding-the-certificate-rotation-configuration`)
     - section "understanding the certificate rotation configuration", block p3  (`content/en/docs/tasks/tls/certificate-rotation.md#understanding-the-certificate-rotation-configuration#p3`)
   - `existing_knowledge_base/tasks/tls/managing-tls-in-a-cluster.md`
     - section "intro"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#_intro#p2`)
     - section "trusting tls in a cluster"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#trusting-tls-in-a-cluster`)
     - section "trusting tls in a cluster", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#trusting-tls-in-a-cluster#p1`)
     - section "requesting a certificate"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#requesting-a-certificate`)
     - section "requesting a certificate", block p2  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#requesting-a-certificate#p2`)
     - section "create a certificate signing request"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#create-a-certificate-signing-request`)
     - section "create a certificate signing request", block p3  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#create-a-certificate-signing-request#p3`)
     - section "create a certificatesigningrequest object to send to the kubernetes api"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#create-a-certificatesigningrequest-object-to-send-to-the-kubernetes-api`)
     - section "create a certificatesigningrequest object to send to the kubernetes api", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#create-a-certificatesigningrequest-object-to-send-to-the-kubernetes-api#p1`)
     - section "create a certificatesigningrequest object to send to the kubernetes api", block p4  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#create-a-certificatesigningrequest-object-to-send-to-the-kubernetes-api#p4`)
     - section "get the certificatesigningrequest approved"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#get-the-certificatesigningrequest-approved`)
     - section "get the certificatesigningrequest approved", block p1  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#get-the-certificatesigningrequest-approved#p1`)
     - section "download the certificate and use it"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#download-the-certificate-and-use-it`)
     - section "download the certificate and use it", block p6  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#download-the-certificate-and-use-it#p6`)
     - section "approving certificatesigningrequests"  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#approving-certificatesigningrequests`)
     - section "approving certificatesigningrequests", block p4  (`content/en/docs/tasks/tls/managing-tls-in-a-cluster.md#approving-certificatesigningrequests#p4`)
   - `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually"  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually`)
     - section "rotate the ca certificates manually", block p2  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#p2`)
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

