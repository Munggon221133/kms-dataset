# Incoming document `k8s-116b6bc1a7818ad6b09107f60bd97e6c13e32b64-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `38ccc3383d94`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 38ccc3383d9474f2f5f7a14e8d3da2de9545e765`.  
**Split:** test  
**Expected-result source:** human review

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/configuration/configure-java-microservice/configure-java-microservice.md` after a documentation change made on 2022-07-11 ("Batch fix links (4)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **No existing document needs a change** according to review.
3. **Must NOT be flagged** (edited in the same commit, but reviewers found it unrelated) (7):
   - `existing_knowledge_base/concepts/architecture/nodes.md`
   - `existing_knowledge_base/concepts/cluster-administration/_index.md`
   - `existing_knowledge_base/concepts/overview/working-with-objects/kubernetes-objects.md`
   - `existing_knowledge_base/concepts/workloads/controllers/replicaset.md`
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
   - `existing_knowledge_base/tutorials/security/cluster-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)
   - `existing_knowledge_base/tutorials/security/ns-level-pss.md` (not in the T0 knowledge base; exists at this event's base commit)

Machine-readable version: `expected.json`.

