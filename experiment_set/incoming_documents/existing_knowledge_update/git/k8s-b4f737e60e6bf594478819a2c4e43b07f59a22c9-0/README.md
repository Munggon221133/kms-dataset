# Incoming document `k8s-b4f737e60e6bf594478819a2c4e43b07f59a22c9-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a8454fde721d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a8454fde721dcee2fbf12322b22b824b7a0bd4ec`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2023-03-03 ("Revise tutorials for Pod Security Admission").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tutorials/security/cluster-level-pss.md#before-you-begin`)
     - section "choose the right pod security standard to apply"  (`content/en/docs/tutorials/security/cluster-level-pss.md#choose-the-right-pod-security-standard-to-apply`)
     - section "choose the right pod security standard to apply", block l3  (`content/en/docs/tutorials/security/cluster-level-pss.md#choose-the-right-pod-security-standard-to-apply#l3`)
     - section "set modes versions and standards"  (`content/en/docs/tutorials/security/cluster-level-pss.md#set-modes-versions-and-standards`)
     - section "set modes versions and standards", block l6  (`content/en/docs/tutorials/security/cluster-level-pss.md#set-modes-versions-and-standards#l6`)
     - section "before you begin"  (`content/en/docs/tutorials/security/cluster-level-pss.md#before-you-begin`)

Machine-readable version: `expected.json`.

