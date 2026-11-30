# Incoming document `k8s-7fb8441479227a574a55ee4be2385a5451cd3088-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `4585cc1886da`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4585cc1886daa0233082072597758b1d2b763210`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/node/kubelet-files.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2024-10-08 ("outline files kubelet uses").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/node/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/reference/node/_index.md#_intro`)
     - section "intro", block l2  (`content/en/docs/reference/node/_index.md#_intro#l2`)

Machine-readable version: `expected.json`.

