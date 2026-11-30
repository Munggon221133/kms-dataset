# Incoming document `k8s-177aebb48df75c35d179ae1fb0338afa15e4abd4-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `f652c6b8a26f`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha f652c6b8a26f9121c0b9512e84d54b9341a37571`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md` after a documentation change made on 2026-11-02 ("docs: fix typos in core concepts, tasks, reference, and style guide").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (6):
   - `existing_knowledge_base/concepts/cluster-administration/dra.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/concepts/cluster-administration/system-metrics.md`
   - `existing_knowledge_base/concepts/resource-management/dynamic-resource-allocation/dra-features.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/contribute/style/diagram-guide.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/reference/using-api/cel.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tasks/administer-cluster/dns-horizontal-autoscaling.md`

Machine-readable version: `expected.json`.

