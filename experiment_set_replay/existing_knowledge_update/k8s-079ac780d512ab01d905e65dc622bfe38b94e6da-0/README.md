# Incoming document `k8s-079ac780d512ab01d905e65dc622bfe38b94e6da-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `83503d0d5117`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 83503d0d511715a0fafe84040bb7924385fdc9be`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/workload-api/disruption-and-priority.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-09-05 ("Fix repeated words and misspellings in English docs").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (6):
   - `existing_knowledge_base/concepts/extend-kubernetes/api-extension/custom-resources.md`
   - `existing_knowledge_base/concepts/resource-management/dynamic-resource-allocation/device-taints.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/reference/node/kubelet-files.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/dual-stack-support.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/cluster-management/admission-policies.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

