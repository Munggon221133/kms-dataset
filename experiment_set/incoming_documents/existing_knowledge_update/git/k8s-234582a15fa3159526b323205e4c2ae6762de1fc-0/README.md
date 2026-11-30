# Incoming document `k8s-234582a15fa3159526b323205e4c2ae6762de1fc-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `14783102c018`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 14783102c018b7a79d99462fb6cdbd5473f157d6`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/generate-ref-docs/quickstart.md` after a documentation change made on 2026-11-09 ("Deprecate the update-imported-docs workflow and quickstart").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/contribute/new-content/_index.md`
     - section "contributing basics"  (`content/en/docs/contribute/new-content/_index.md#contributing-basics`)
     - section "contributing basics", block l1  (`content/en/docs/contribute/new-content/_index.md#contributing-basics#l1`)

Machine-readable version: `expected.json`.

