# Incoming document `k8s-22f7fe23d274a1bc3e48cac9c6755c1d47a80a09-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `c3821fff8d53`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c3821fff8d53e16678cd9b703331699d5d65a3fe`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/kubectl.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-03-09 ("Add kubectl concept page to the overview section").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/overview/_index.md`
     - section "whats next"  (`content/en/docs/concepts/overview/_index.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/overview/_index.md#whats-next#l1`)
   - `existing_knowledge_base/reference/kubectl/_index.md`
     - section "intro"  (`content/en/docs/reference/kubectl/_index.md#_intro`)
     - section "intro", block p5  (`content/en/docs/reference/kubectl/_index.md#_intro#p5`)
   - `existing_knowledge_base/reference/kubectl/quick-reference.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "whats next"  (`content/en/docs/reference/kubectl/quick-reference.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/reference/kubectl/quick-reference.md#whats-next#l1`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

