# Incoming document `k8s-2a00de295ea0adfaf045e3a59ba6f94a2bd07c44-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `cfc7acbbcf58`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha cfc7acbbcf5816e05821e86a497964baa5aeacb1`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/service-accounts.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-07-25 ("Provide a consistent appearance to bullets in service-accounts and rbac").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/security/rbac-good-practices.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "general good practice > least privilege"  (`content/en/docs/concepts/security/rbac-good-practices.md#general-good-practice/least-privilege`)
     - section "general good practice > least privilege", block l2  (`content/en/docs/concepts/security/rbac-good-practices.md#general-good-practice/least-privilege#l2`)
     - section "general good practice > minimize distribution of privileged tokens"  (`content/en/docs/concepts/security/rbac-good-practices.md#general-good-practice/minimize-distribution-of-privileged-tokens`)
     - section "general good practice > minimize distribution of privileged tokens", block l2  (`content/en/docs/concepts/security/rbac-good-practices.md#general-good-practice/minimize-distribution-of-privileged-tokens#l2`)
     - section "kubernetes rbac   denial of service risks > object creation denial of service"  (`content/en/docs/concepts/security/rbac-good-practices.md#kubernetes-rbac---denial-of-service-risks/object-creation-denial-of-service`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

