# Incoming document `k8s-09903e156f8ce7da4399aa466e17c5c71769e991-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `2153412d4e10`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 2153412d4e10c91b8e681dff40c56d5bff658d07`.  
**Split:** dev  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tutorials/stateful-application/zookeeper.md` after a documentation change made on 2021-07-26 ("Update kubectl deprecated flag delete-local-data to delete-emptydir-data").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "clean up > remove the node"  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#clean-up/remove-the-node`)
     - section "clean up > remove the node", block c2  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#clean-up/remove-the-node#c2`)
   - `existing_knowledge_base/tasks/run-application/run-replicated-stateful-application.md`
     - section "simulating pod and node downtime > drain a node"  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#simulating-pod-and-node-downtime/drain-a-node`)
     - section "simulating pod and node downtime > drain a node", block c8  (`content/en/docs/tasks/run-application/run-replicated-stateful-application.md#simulating-pod-and-node-downtime/drain-a-node#c8`)

Machine-readable version: `expected.json`.

