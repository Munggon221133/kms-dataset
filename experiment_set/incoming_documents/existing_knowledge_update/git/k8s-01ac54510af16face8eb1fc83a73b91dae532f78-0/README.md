# Incoming document `k8s-01ac54510af16face8eb1fc83a73b91dae532f78-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `1eeb7d7daedd`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 1eeb7d7daedd42040de9f7ef667616bb4fa2ee5f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/new-content/open-a-pr.md` after a documentation change made on 2023-11-14 ("[en] Mention kubernetes/websites everywhere in the same way (#40493)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/contribute/_index.md`
     - section "getting started"  (`content/en/docs/contribute/_index.md#getting-started`)
     - section "getting started", block p6  (`content/en/docs/contribute/_index.md#getting-started#p6`)
     - section "your first contribution"  (`content/en/docs/contribute/_index.md#your-first-contribution`)
     - section "your first contribution", block p2  (`content/en/docs/contribute/_index.md#your-first-contribution#p2`)
   - `existing_knowledge_base/contribute/style/diagram-guide.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "methods for creating diagrams > inline"  (`content/en/docs/contribute/style/diagram-guide.md#methods-for-creating-diagrams/inline`)
     - section "methods for creating diagrams > inline", block p21  (`content/en/docs/contribute/style/diagram-guide.md#methods-for-creating-diagrams/inline#p21`)
     - section "methods for creating diagrams > mermaidsvg"  (`content/en/docs/contribute/style/diagram-guide.md#methods-for-creating-diagrams/mermaidsvg`)
     - section "methods for creating diagrams > mermaidsvg", block l20  (`content/en/docs/contribute/style/diagram-guide.md#methods-for-creating-diagrams/mermaidsvg#l20`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

