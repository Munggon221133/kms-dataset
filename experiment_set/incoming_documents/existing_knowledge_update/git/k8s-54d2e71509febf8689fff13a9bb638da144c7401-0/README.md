# Incoming document `k8s-54d2e71509febf8689fff13a9bb638da144c7401-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `9f1bf2c35293`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 9f1bf2c352932d9b62a052f9e13f700e3e71eeb1`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/security/pod-security-policy.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-07-25 ("Document the deprecated kubernetes.io/psp annotation").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/reference/labels-annotations-taints/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "labels annotations and taints used on api objects"  (`content/en/docs/reference/labels-annotations-taints/_index.md#labels-annotations-and-taints-used-on-api-objects`)

Machine-readable version: `expected.json`.

