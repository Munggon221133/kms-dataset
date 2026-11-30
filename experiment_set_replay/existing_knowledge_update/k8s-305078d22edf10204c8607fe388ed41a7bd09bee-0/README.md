# Incoming document `k8s-305078d22edf10204c8607fe388ed41a7bd09bee-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d846df42df9c`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d846df42df9cd65c1e73d9571d9f8e578feb3a36`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-linux-nodes.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-04-22 ("Add shell access prereq to node upgrade cluster task").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md`
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md#before-you-begin#p1`)

Machine-readable version: `expected.json`.

