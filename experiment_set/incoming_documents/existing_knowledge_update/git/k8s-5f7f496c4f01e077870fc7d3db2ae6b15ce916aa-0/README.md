# Incoming document `k8s-5f7f496c4f01e077870fc7d3db2ae6b15ce916aa-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f496e634fda1`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f496e634fda177e6448faef91d655781511cba67`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-application/debug-pods.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-06-20 ("Tweak line wrappings in local-debugging.md debug-pods.md").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/debug/debug-cluster/local-debugging.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#_intro`)
     - section "intro", block p2  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#_intro#p3`)
     - section "intro", block p4  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#_intro#p4`)
     - section "connecting your local machine to a remote kubernetes cluster"  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#connecting-your-local-machine-to-a-remote-kubernetes-cluster`)
     - section "connecting your local machine to a remote kubernetes cluster", block p1  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#connecting-your-local-machine-to-a-remote-kubernetes-cluster#p1`)
     - section "developing or debugging an existing service"  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#developing-or-debugging-an-existing-service`)
     - section "developing or debugging an existing service", block p1  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#developing-or-debugging-an-existing-service#p1`)
     - section "developing or debugging an existing service", block p2  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#developing-or-debugging-an-existing-service#p2`)
     - section "developing or debugging an existing service", block p5  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#developing-or-debugging-an-existing-service#p5`)
     - section "how does telepresence work"  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#how-does-telepresence-work`)
     - section "how does telepresence work", block p1  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#how-does-telepresence-work#p1`)
     - section "whats next"  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/tasks/debug/debug-cluster/local-debugging.md#whats-next#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

