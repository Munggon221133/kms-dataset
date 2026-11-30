# Incoming document `k8s-f1899161b4d1c05abfd6e88a2f8662f3c925c704-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `7d973d1b3b4a`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 7d973d1b3b4a8c2f6adcd2d06f0da427fd011c8f`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/configuration/secret.md` after a documentation change made on 2022-05-26 ("Fix Markdown link").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/contribute/participate/pr-wranglers.md`
     - section "pr wrangler shadow program > become a shadow"  (`content/en/docs/contribute/participate/pr-wranglers.md#pr-wrangler-shadow-program/become-a-shadow`)
     - section "pr wrangler shadow program > become a shadow", block l1  (`content/en/docs/contribute/participate/pr-wranglers.md#pr-wrangler-shadow-program/become-a-shadow#l1`)
   - `existing_knowledge_base/tasks/administer-cluster/configure-upgrade-etcd.md`
     - section "securing etcd clusters > limiting access of etcd clusters"  (`content/en/docs/tasks/administer-cluster/configure-upgrade-etcd.md#securing-etcd-clusters/limiting-access-of-etcd-clusters`)
     - section "securing etcd clusters > limiting access of etcd clusters", block p3  (`content/en/docs/tasks/administer-cluster/configure-upgrade-etcd.md#securing-etcd-clusters/limiting-access-of-etcd-clusters#p3`)
     - section "restoring an etcd cluster"  (`content/en/docs/tasks/administer-cluster/configure-upgrade-etcd.md#restoring-an-etcd-cluster`)
     - section "restoring an etcd cluster", block p2  (`content/en/docs/tasks/administer-cluster/configure-upgrade-etcd.md#restoring-an-etcd-cluster#p2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

