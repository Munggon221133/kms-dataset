# Incoming document `k8s-9db52c48e4def1ce9942418dc593383266f24609-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a6c2329b0cf4`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a6c2329b0cf4cd7dca53ff8c237fbd60b1eb22c2`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/administer-cluster/declare-network-policy.md` after a documentation change made on 2026-08-14 ("Remove unmaintained Weave Net and Romana network policy provider pages").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (2):**
   - `existing_knowledge_base/tasks/administer-cluster/network-policy-provider/romana-network-policy.md`
     - section "intro"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#_intro#p1`)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#before-you-begin#p1`)
     - section "installing romana with kubeadm"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#installing-romana-with-kubeadm`)
     - section "installing romana with kubeadm", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#installing-romana-with-kubeadm#p1`)
     - section "applying network policies"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#applying-network-policies`)
     - section "applying network policies", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#applying-network-policies#p1`)
     - section "applying network policies", block l2  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#applying-network-policies#l2`)
     - section "whats next"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/romana-network-policy.md#whats-next#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/network-policy-provider/weave-network-policy.md`
     - section "intro"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#_intro#p1`)
     - section "before you begin"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#before-you-begin`)
     - section "before you begin", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#before-you-begin#p1`)
     - section "install the weave net addon"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#install-the-weave-net-addon`)
     - section "install the weave net addon", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#install-the-weave-net-addon#p1`)
     - section "install the weave net addon", block p2  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#install-the-weave-net-addon#p2`)
     - section "test the installation"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation`)
     - section "test the installation", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation#p1`)
     - section "test the installation", block p2  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation#p2`)
     - section "test the installation", block c3  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation#c3`)
     - section "test the installation", block p4  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation#p4`)
     - section "test the installation", block c5  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation#c5`)
     - section "test the installation", block p6  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#test-the-installation#p6`)
     - section "whats next"  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#whats-next`)
     - section "whats next", block p1  (`content/en/docs/tasks/administer-cluster/network-policy-provider/weave-network-policy.md#whats-next#p1`)

Machine-readable version: `expected.json`.

