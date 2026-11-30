# Incoming document `k8s-4bb80ef882c07a73f8ecee8c12a4baf16af90f40-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `516a23a41870`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 516a23a418709a78deae9937acc11cdaed67657b`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/overview/working-with-objects/labels.md` after a documentation change made on 2023-02-20 ("Tidy concepts pages within Label and Annotation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/overview/working-with-objects/annotations.md`
     - section "syntax and character set"  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set`)
     - section "syntax and character set", block p4  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set#p4`)
     - section "syntax and character set", block c5  (`content/en/docs/concepts/overview/working-with-objects/annotations.md#syntax-and-character-set#c5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

