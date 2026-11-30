# Incoming document `k8s-994555c46b1085406d5a9d46a4dda81d1a0c3daa-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `a60006656189`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha a600066561894c4e3e2a39784b7682ddc5129997`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/container-runtimes.md` after a documentation change made on 2022-05-11 ("Moving ip forwarding and prereqs to container runtime page (#32946)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/install-kubeadm.md`
     - section "letting iptables see bridged traffic"  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#letting-iptables-see-bridged-traffic`)
     - section "letting iptables see bridged traffic", block p1  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#letting-iptables-see-bridged-traffic#p1`)
     - section "letting iptables see bridged traffic", block p2  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#letting-iptables-see-bridged-traffic#p2`)
     - section "letting iptables see bridged traffic", block c3  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#letting-iptables-see-bridged-traffic#c3`)
     - section "letting iptables see bridged traffic", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/install-kubeadm.md#letting-iptables-see-bridged-traffic#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

