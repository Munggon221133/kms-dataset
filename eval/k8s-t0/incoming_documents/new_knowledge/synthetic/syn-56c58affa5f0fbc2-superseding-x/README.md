# Incoming document `syn-56c58affa5f0fbc2-superseding-x`

**Upload as:** `new_knowledge`  
**Upload onto:** the knowledge base in `datasets/k8s-t0/docs/` as provided (T0)  
**Split:** test  
**Label quality:** LLM-generated, checked by an independent model

## What this document is

`document.md` is a synthetic page that **replaces a fact in the knowledge base with a new value and says clearly from when it applies**.

- Fact it is about: The -v flag controls log verbosity.
- Value in the knowledge base: `-v`
- Value in this document: `--log-level`
- Takes effect: Kubernetes v1.21
- It is a new version of the existing page `datasets/k8s-t0/docs/concepts/cluster-administration/synthetic-56c58affa5f0fbc2-superseding-x.md` (not in the T0 knowledge base; exists at this event's base commit): it replaces that page.

## Expected result after upload

1. **Classification: `superseding`.**
2. **Affected documents (2)** — these passages state the old value and must be **updated** to the new value:
   - `datasets/k8s-t0/docs/concepts/cluster-administration/system-logs.md`
     - section "klog > log verbosity level", block p1  (`content/en/docs/concepts/cluster-administration/system-logs.md#klog/log-verbosity-level#p1`)
   - `datasets/k8s-t0/docs/reference/kubectl/cheatsheet.md`
     - section "interacting with nodes and cluster > kubectl output verbosity and debugging", block p1  (`content/en/docs/reference/kubectl/cheatsheet.md#interacting-with-nodes-and-cluster/kubectl-output-verbosity-and-debugging#p1`)
3. `datasets/k8s-t0/docs/concepts/cluster-administration/synthetic-56c58affa5f0fbc2-superseding-x.md` itself is replaced by `document.md`.
4. Any other passage in the knowledge base that states the old value is a miss if not found.

Machine-readable version: `expected.json`.

