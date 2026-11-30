# Incoming document `k8s-f06651bbfb321e16d1843a175d796a5074dafeb1-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4fe29d49ab6d`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4fe29d49ab6d4ba0a7789e90b6c64372844cf05d`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/storage/persistent-volumes.md` after a documentation change made on 2024-01-02 ("Fix several link errors").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (6):
   - `existing_knowledge_base/concepts/cluster-administration/flow-control.md`
   - `existing_knowledge_base/concepts/scheduling-eviction/assign-pod-node.md`
   - `existing_knowledge_base/concepts/services-networking/gateway.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/reference/kubectl/_index.md`
   - `existing_knowledge_base/tasks/access-application-cluster/access-cluster.md`
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`

Machine-readable version: `expected.json`.

