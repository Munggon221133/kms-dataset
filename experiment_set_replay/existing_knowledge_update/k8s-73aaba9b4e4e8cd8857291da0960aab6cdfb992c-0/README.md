# Incoming document `k8s-73aaba9b4e4e8cd8857291da0960aab6cdfb992c-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a4dde756be0d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a4dde756be0d94f5c1371180e400e7e4a2f262d8`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-09-02 ("Removing created-by label deprecated since 1.9").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/overview/working-with-objects/common-labels.md`
     - section "labels"  (`content/en/docs/concepts/overview/working-with-objects/common-labels.md#labels`)
     - section "labels", block t2  (`content/en/docs/concepts/overview/working-with-objects/common-labels.md#labels#t2`)
     - section "labels", block c4  (`content/en/docs/concepts/overview/working-with-objects/common-labels.md#labels#c4`)

Machine-readable version: `expected.json`.

