# Incoming document `k8s-4a6f5e549fc3c18184288cbab5f956b13b865b12-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `46a5ddbe1448`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 46a5ddbe14489963b8c3bedb9a20bac226a47886`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/localization.md` after a documentation change made on 2023-03-19 ("[en] update hugo config file").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/contribute/style/hugo-shortcodes/index.md`
     - section "version strings"  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#version-strings`)
     - section "version strings", block p1  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#version-strings#p1`)

Machine-readable version: `expected.json`.

