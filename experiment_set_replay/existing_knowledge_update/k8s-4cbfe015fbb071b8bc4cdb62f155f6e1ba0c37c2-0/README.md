# Incoming document `k8s-4cbfe015fbb071b8bc4cdb62f155f6e1ba0c37c2-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `94a3c9f1da75`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 94a3c9f1da752314428ba4a6e61aae0cbde6dd28`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/cluster-administration/manage-deployment.md` after a documentation change made on 2023-09-06 ("Move labels discussion back to its concept page").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/configuration/overview.md`
     - section "using kubectl"  (`content/en/docs/concepts/configuration/overview.md#using-kubectl`)
     - section "using kubectl", block l1  (`content/en/docs/concepts/configuration/overview.md#using-kubectl#l1`)
   - `existing_knowledge_base/concepts/overview/working-with-objects/labels.md`
     - section "whats next"  (`content/en/docs/concepts/overview/working-with-objects/labels.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/overview/working-with-objects/labels.md#whats-next#l1`)
     - section ""  (`content/en/docs/concepts/overview/working-with-objects/labels.md`)
   - `existing_knowledge_base/tutorials/stateless-application/guestbook.md`
     - section "whats next"  (`content/en/docs/tutorials/stateless-application/guestbook.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/tutorials/stateless-application/guestbook.md#whats-next#l1`)

Machine-readable version: `expected.json`.

