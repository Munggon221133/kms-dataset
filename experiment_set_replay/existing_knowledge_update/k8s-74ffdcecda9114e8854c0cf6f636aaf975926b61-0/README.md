# Incoming document `k8s-74ffdcecda9114e8854c0cf6f636aaf975926b61-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f9d1ec160817`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f9d1ec160817477bf852f79c9f6a71d61f3d74f1`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md` after a documentation change made on 2025-02-11 ("fix inconsistency in documentation of default storageclass").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/change-default-storage-class.md`
     - section "changing the default storageclass"  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass`)
     - section "changing the default storageclass", block l1  (`content/en/docs/tasks/administer-cluster/change-default-storage-class.md#changing-the-default-storageclass#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

