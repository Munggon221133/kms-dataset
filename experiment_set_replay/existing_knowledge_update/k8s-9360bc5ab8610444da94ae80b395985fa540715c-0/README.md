# Incoming document `k8s-9360bc5ab8610444da94ae80b395985fa540715c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `7adcbc42d665`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 7adcbc42d6658f2f2cbd9bc78df2aba4129fd5be`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/configure-pod-container/user-namespaces.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-04-04 ("content: Mention containerd 1.7 supports user namespaces").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/user-namespaces.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/concepts/workloads/pods/user-namespaces.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/concepts/workloads/pods/user-namespaces.md#before-you-begin#p1`)
     - section "before you begin", block l3  (`content/en/docs/concepts/workloads/pods/user-namespaces.md#before-you-begin#l3`)
     - section "before you begin", block p4  (`content/en/docs/concepts/workloads/pods/user-namespaces.md#before-you-begin#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

