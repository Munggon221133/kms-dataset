# Incoming document `k8s-9604dda6354eb48656aa9ff0ba6fa95cc5e3d027-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `e6231d08aba1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha e6231d08aba100c24da779ef2388c949d73159db`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/secret.md` after a documentation change made on 2026-07-23 ("Replace `code` with `code_sample` shortcode").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/tls/certificate-issue-client-csr.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "create a kubernetes certificatesigningrequest"  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-a-kubernetes-certificatesigningrequest`)
     - section "create a kubernetes certificatesigningrequest", block p6  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-a-kubernetes-certificatesigningrequest#p6`)
     - section "create role and rolebinding"  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-role-and-rolebinding`)
     - section "create role and rolebinding", block p5  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-role-and-rolebinding#p5`)
     - section "create role and rolebinding", block p9  (`content/en/docs/tasks/tls/certificate-issue-client-csr.md#create-role-and-rolebinding#p9`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

