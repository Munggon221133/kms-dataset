# Incoming document `k8s-7edffe7b9de50d023903f220a199b25a14cdac34-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `385b5137a1da`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 385b5137a1da7162aca9c84fce03b30036e7c14a`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/kubelet-sync-loop.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-04-14 ("Update pod lifecycle docs (#54177)").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/concepts/workloads/pods/pod-lifecycle.md`
     - section "intro"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#_intro`)
     - section "pod lifetime"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-lifetime`)
     - section "pod lifetime", block p1  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-lifetime#p1`)
     - section "pod phase"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-phase`)
     - section "pod phase", block p10  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-phase#p10`)
     - section "intro"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#_intro`)
     - section "pod phase"  (`content/en/docs/concepts/workloads/pods/pod-lifecycle.md#pod-phase`)
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)
     - section "intro", block l2  (`content/en/docs/reference/node/_index.md#_intro#l2`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

