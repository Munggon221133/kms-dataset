# Incoming document `k8s-ee1fa4340fdc64ca8a637bf4a5c34f7fa6c47df3-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `172fb26a59f3`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 172fb26a59f360f63a8a851b05750b398c100733`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/bootstrap-tokens.md` after a documentation change made on 2024-08-01 ("improve format for bootstrap-tokens certificate-signing-requests").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/access-authn-authz/certificate-signing-requests.md`
     - section "signers"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#signers`)
     - section "signers", block l3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#signers#l3`)
     - section "signing > control plane signer"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#signing/control-plane-signer`)
     - section "signing > control plane signer", block p3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#signing/control-plane-signer#p3`)
     - section "cluster trust bundles > signer unlinked clustertrustbundles"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#cluster-trust-bundles/signer-unlinked-clustertrustbundles`)
     - section "cluster trust bundles > signer unlinked clustertrustbundles", block p3  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#cluster-trust-bundles/signer-unlinked-clustertrustbundles#p3`)
     - section "cluster trust bundles > accessing clustertrustbundles from pods"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#cluster-trust-bundles/accessing-clustertrustbundles-from-pods`)
     - section "cluster trust bundles > accessing clustertrustbundles from pods", block p2  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#cluster-trust-bundles/accessing-clustertrustbundles-from-pods#p2`)
     - section "whats next"  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/reference/access-authn-authz/certificate-signing-requests.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

