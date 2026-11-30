# Incoming document `k8s-ee05e9ee12be01ec75f506494ce27402ab40a203-0`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base **as of commit `4fdeb37b4af6`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4fdeb37b4af625a9132338c29b1cb7a418011c92`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/kubectl/kuberc.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2025-06-08 ("Add documents for kuberc").
It is a **new page**.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (4):
   - `existing_knowledge_base/reference/kubectl/quick-reference.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/tools/install-kubectl-linux.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/tools/install-kubectl-macos.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/tools/install-kubectl-windows.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

