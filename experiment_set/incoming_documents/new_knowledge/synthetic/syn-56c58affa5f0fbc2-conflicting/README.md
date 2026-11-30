# Incoming document `syn-56c58affa5f0fbc2-conflicting`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `existing_knowledge_base/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **states a fact differently from the knowledge base, with no sign of which version is newer or correct**.

- Fact it is about: The -v flag controls log verbosity.
- Value in the knowledge base: `-v`
- Value in this document: `--verbosity`
- It is a new page. Suggested location: `existing_knowledge_base/concepts/cluster-administration/synthetic-56c58affa5f0fbc2-conflicting.md`

## Expected result after upload

1. **Classification: `conflicting`.**
2. **Affected documents (2)** — these passages state the old value and must be **flagged as conflicting** with the new page (not overwritten; a person decides):
   - `existing_knowledge_base/concepts/cluster-administration/system-logs.md`
     - section "klog > log verbosity level", block p1  (`content/en/docs/concepts/cluster-administration/system-logs.md#klog/log-verbosity-level#p1`)
   - `existing_knowledge_base/reference/kubectl/cheatsheet.md`
     - section "interacting with nodes and cluster > kubectl output verbosity and debugging", block p1  (`content/en/docs/reference/kubectl/cheatsheet.md#interacting-with-nodes-and-cluster/kubectl-output-verbosity-and-debugging#p1`)
3. Nothing in the knowledge base is overwritten; the conflict is reported for review.

Machine-readable version: `expected.json`.

