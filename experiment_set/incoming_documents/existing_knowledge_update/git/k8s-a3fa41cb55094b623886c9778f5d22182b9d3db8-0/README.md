# Incoming document `k8s-a3fa41cb55094b623886c9778f5d22182b9d3db8-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `ff1d27b99edf`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha ff1d27b99edf4eb2db719cd98b652d8517a06513`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/review/reviewing-prs.md` after a documentation change made on 2026-11-08 ("fix: Fix broken links and anchors in contributor documentation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/contribute/blog/buddying.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/contribute/blog/buddying.md#_intro`)
     - section "intro", block p3  (`content/en/docs/contribute/blog/buddying.md#_intro#p3`)
     - section "supporting your buddy"  (`content/en/docs/contribute/blog/buddying.md#supporting-your-buddy`)
     - section "supporting your buddy", block p8  (`content/en/docs/contribute/blog/buddying.md#supporting-your-buddy#p8`)
   - `existing_knowledge_base/contribute/docs.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/contribute/docs.md#_intro`)
     - section "intro", block p1  (`content/en/docs/contribute/docs.md#_intro#p1`)
   - `existing_knowledge_base/contribute/review/for-approvers.md`
     - section "intro"  (`content/en/docs/contribute/review/for-approvers.md#_intro`)
     - section "intro", block p1  (`content/en/docs/contribute/review/for-approvers.md#_intro#p1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

