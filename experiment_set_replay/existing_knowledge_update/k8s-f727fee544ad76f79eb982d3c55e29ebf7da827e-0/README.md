# Incoming document `k8s-f727fee544ad76f79eb982d3c55e29ebf7da827e-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `23aea946b515`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 23aea946b51587890ebc640d1c1e0c0a46c86a0f`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubespray.md` after a documentation change made on 2023-07-09 ("Tweak line wrappings in kops, kubespray, and dual-stack-support").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/setup/production-environment/tools/kops.md`
     - section "intro"  (`content/en/docs/setup/production-environment/tools/kops.md#_intro`)
     - section "intro", block l3  (`content/en/docs/setup/production-environment/tools/kops.md#_intro#l3`)
     - section "before you begin"  (`content/en/docs/setup/production-environment/tools/kops.md#before-you-begin`)
     - section "before you begin", block l1  (`content/en/docs/setup/production-environment/tools/kops.md#before-you-begin#l1`)
     - section "creating a cluster > 15 install kops > installation"  (`content/en/docs/setup/production-environment/tools/kops.md#creating-a-cluster/15-install-kops/installation`)
     - section "creating a cluster > 15 install kops > installation", block p1  (`content/en/docs/setup/production-environment/tools/kops.md#creating-a-cluster/15-install-kops/installation#p1`)
     - section "creating a cluster > explore other add ons"  (`content/en/docs/setup/production-environment/tools/kops.md#creating-a-cluster/explore-other-add-ons`)
     - section "creating a cluster > explore other add ons", block p1  (`content/en/docs/setup/production-environment/tools/kops.md#creating-a-cluster/explore-other-add-ons#p1`)
     - section "whats next"  (`content/en/docs/setup/production-environment/tools/kops.md#whats-next`)
     - section "whats next", block l1  (`content/en/docs/setup/production-environment/tools/kops.md#whats-next#l1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/dual-stack-support.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#_intro`)
     - section "intro", block p2  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#_intro#p2`)
     - section "before you begin"  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin#p1`)
     - section "before you begin", block p2  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin#p2`)
     - section "before you begin > create a dual stack cluster"  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/create-a-dual-stack-cluster`)
     - section "before you begin > create a dual stack cluster", block p5  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/create-a-dual-stack-cluster#p5`)
     - section "before you begin > create a dual stack cluster", block p8  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/create-a-dual-stack-cluster#p8`)
     - section "before you begin > join a node to dual stack cluster"  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/join-a-node-to-dual-stack-cluster`)
     - section "before you begin > join a node to dual stack cluster", block p6  (`content/en/docs/setup/production-environment/tools/kubeadm/dual-stack-support.md#before-you-begin/join-a-node-to-dual-stack-cluster#p6`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

