# Incoming document `k8s-8edc258c1bde03cacb8d386d796eae82452614b1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d0a7d7d5c239`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d0a7d7d5c239c9e2d9124e3e8a6a7b31b6a84bb8`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/windows/user-guide.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-01-29 ("Update the doc for windows server 2025 support").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/windows/intro.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "windows nodes in kubernetes"  (`content/en/docs/concepts/windows/intro.md#windows-nodes-in-kubernetes`)
     - section "windows nodes in kubernetes", block p3  (`content/en/docs/concepts/windows/intro.md#windows-nodes-in-kubernetes#p3`)
     - section "windows os version compatibility"  (`content/en/docs/concepts/windows/intro.md#windows-os-version-compatibility`)
     - section "windows os version compatibility", block p3  (`content/en/docs/concepts/windows/intro.md#windows-os-version-compatibility#p3`)
     - section "windows os version compatibility", block p4  (`content/en/docs/concepts/windows/intro.md#windows-os-version-compatibility#p4`)

Machine-readable version: `expected.json`.

