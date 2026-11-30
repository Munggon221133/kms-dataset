# Incoming document `k8s-eb522c126f54f4ef97b3a941a60d970bc7bd4945-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d6008391d9c4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d6008391d9c4fa46069054c5e6809d38ea11e200`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/contribute/style/write-new-topic.md` after a documentation change made on 2023-07-25 ("Replace {{< codenew ... >}} with {{% codenew ... %}} in all English docs (#42180)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/contribute/style/hugo-shortcodes/index.md`
     - section "tabs > source code files"  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#tabs/source-code-files`)
     - section "tabs > source code files", block p1  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#tabs/source-code-files#p1`)
     - section "tabs > source code files", block c4  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#tabs/source-code-files#c4`)
     - section "tabs > source code files", block c8  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#tabs/source-code-files#c8`)
     - section "tabs > source code files", block c10  (`content/en/docs/contribute/style/hugo-shortcodes/index.md#tabs/source-code-files#c10`)

Machine-readable version: `expected.json`.

