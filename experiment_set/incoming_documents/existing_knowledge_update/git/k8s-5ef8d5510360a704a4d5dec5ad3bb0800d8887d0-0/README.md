# Incoming document `k8s-5ef8d5510360a704a4d5dec5ad3bb0800d8887d0-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `c51288909787`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha c512889097877f6136683cbfa712a62e531646d1`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/reference/using-api/api-concepts.md` after a documentation change made on 2026-05-26 ("docs: clarify object identity uniqueness and NodeRestriction label constraints").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (3):**
   - `existing_knowledge_base/concepts/overview/working-with-objects/names.md`
     - section "names"  (`content/en/docs/concepts/overview/working-with-objects/names.md#names`)
     - section "names", block p2  (`content/en/docs/concepts/overview/working-with-objects/names.md#names#p2`)
     - section "names"  (`content/en/docs/concepts/overview/working-with-objects/names.md#names`)
   - `existing_knowledge_base/reference/access-authn-authz/admission-controllers.md`
     - section "what does each admission controller do > noderestriction"  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction`)
     - section "what does each admission controller do > noderestriction", block l4  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#l4`)
     - section "what does each admission controller do > noderestriction", block p5  (`content/en/docs/reference/access-authn-authz/admission-controllers.md#what-does-each-admission-controller-do/noderestriction#p5`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
     - section "instructions > managed node labels"  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/managed-node-labels`)
     - section "instructions > managed node labels", block p1  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/managed-node-labels#p1`)
     - section "instructions > managed node labels"  (`content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md#instructions/managed-node-labels`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

