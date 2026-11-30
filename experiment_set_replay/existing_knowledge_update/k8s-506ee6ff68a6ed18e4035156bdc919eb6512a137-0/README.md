# Incoming document `k8s-506ee6ff68a6ed18e4035156bdc919eb6512a137-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `fa8b7be065ec`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha fa8b7be065ecee3c46afd54db3a44a71c7460073`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/setup/production-environment/tools/kubeadm/dual-stack-support.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2021-07-15 ("Kubeadm config reference").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (7):**
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init-phase.md`
     - section "kubeadm init phase addon"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init-phase.md#kubeadm-init-phase-addon`)
     - section "kubeadm init phase addon", block p2  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init-phase.md#kubeadm-init-phase-addon#p2`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-init.md`
     - section "using kubeadm init with a configuration file"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-kubeadm-init-with-a-configuration-file`)
     - section "using kubeadm init with a configuration file", block p5  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-init.md#using-kubeadm-init-with-a-configuration-file#p5`)
   - `existing_knowledge_base/reference/setup-tools/kubeadm/kubeadm-join.md`
     - section "using kubeadm join with a configuration file"  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-kubeadm-join-with-a-configuration-file`)
     - section "using kubeadm join with a configuration file", block p5  (`content/en/docs/reference/setup-tools/kubeadm/kubeadm-join.md#using-kubeadm-join-with-a-configuration-file#p5`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/control-plane-flags.md`
     - section "intro"  (`content/en/docs/setup/production-environment/tools/kubeadm/control-plane-flags.md#_intro`)
     - section "intro", block p6  (`content/en/docs/setup/production-environment/tools/kubeadm/control-plane-flags.md#_intro#p6`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/high-availability.md`
     - section "stacked control plane and etcd nodes > steps for the first control plane node"  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node`)
     - section "stacked control plane and etcd nodes > steps for the first control plane node", block l1  (`content/en/docs/setup/production-environment/tools/kubeadm/high-availability.md#stacked-control-plane-and-etcd-nodes/steps-for-the-first-control-plane-node#l1`)
   - `existing_knowledge_base/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`
     - section "non public ip used for containers"  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#non-public-ip-used-for-containers`)
     - section "non public ip used for containers", block l3  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#non-public-ip-used-for-containers#l3`)
     - section "not possible to pass a comma separated list of values to arguments inside a   component extra args flag"  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#not-possible-to-pass-a-comma-separated-list-of-values-to-arguments-inside-a---component-extra-args-flag`)
     - section "not possible to pass a comma separated list of values to arguments inside a   component extra args flag", block p4  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#not-possible-to-pass-a-comma-separated-list-of-values-to-arguments-inside-a---component-extra-args-flag#p4`)
     - section "usr is mounted read only on nodes"  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#usr-is-mounted-read-only-on-nodes`)
     - section "usr is mounted read only on nodes", block p2  (`content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#usr-is-mounted-read-only-on-nodes#p2`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/kubeadm-certs.md`
     - section "renew certificates with the kubernetes certificates api > set up a signer"  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-the-kubernetes-certificates-api/set-up-a-signer`)
     - section "renew certificates with the kubernetes certificates api > set up a signer", block p4  (`content/en/docs/tasks/administer-cluster/kubeadm/kubeadm-certs.md#renew-certificates-with-the-kubernetes-certificates-api/set-up-a-signer#p4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

