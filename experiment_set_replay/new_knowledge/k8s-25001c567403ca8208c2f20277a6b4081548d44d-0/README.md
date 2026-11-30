# Incoming document `k8s-25001c567403ca8208c2f20277a6b4081548d44d-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `5ab3a6d01b61`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 5ab3a6d01b6118383ed3d14ccc4c5afda5fd6849`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/pods/advanced-pod-config.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-01-13 ("feat: Create Advanced Pod Configuration page and restructure main Pod documentation").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/concepts/workloads/pods/_index.md`
     - section "pod security settings"  (`content/en/docs/concepts/workloads/pods/_index.md#pod-security-settings`)
     - section "pod security settings", block p1  (`content/en/docs/concepts/workloads/pods/_index.md#pod-security-settings#p1`)
     - section "whats next"  (`content/en/docs/concepts/workloads/pods/_index.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/concepts/workloads/pods/_index.md#whats-next#l1`)
     - section "pod security settings", block l2  (`content/en/docs/concepts/workloads/pods/_index.md#pod-security-settings#l2`)
     - section "pod security settings", block p3  (`content/en/docs/concepts/workloads/pods/_index.md#pod-security-settings#p3`)
     - section "pod security settings"  (`content/en/docs/concepts/workloads/pods/_index.md#pod-security-settings`)

Machine-readable version: `expected.json`.

