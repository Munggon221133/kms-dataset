# Incoming document `k8s-6f617aa64913038bf95361fb0ffaf148aa796114-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `d20a57cf1798`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha d20a57cf17987b2ff117964d642e0a79d62838c2`.  
**Split:** dev  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/job.md` after a documentation change made on 2021-04-21 ("Update incorrect links").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (5):**
   - `existing_knowledge_base/setup/production-environment/container-runtimes.md`
     - section "cgroup drivers > migrating to the systemd driver in kubeadm managed clusters"  (`content/en/docs/setup/production-environment/container-runtimes.md#cgroup-drivers/migrating-to-the-systemd-driver-in-kubeadm-managed-clusters`)
     - section "cgroup drivers > migrating to the systemd driver in kubeadm managed clusters", block p1  (`content/en/docs/setup/production-environment/container-runtimes.md#cgroup-drivers/migrating-to-the-systemd-driver-in-kubeadm-managed-clusters#p1`)
   - `existing_knowledge_base/setup/production-environment/windows/intro-windows-in-kubernetes.md`
     - section "supported functionality and limitations > supported functionality > windows os version support"  (`content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md#supported-functionality-and-limitations/supported-functionality/windows-os-version-support`)
     - section "supported functionality and limitations > supported functionality > windows os version support", block p2  (`content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md#supported-functionality-and-limitations/supported-functionality/windows-os-version-support#p2`)
     - section "supported functionality and limitations > supported functionality > windows os version support"  (`content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md#supported-functionality-and-limitations/supported-functionality/windows-os-version-support`)
   - `existing_knowledge_base/tasks/administer-cluster/enabling-topology-aware-hints.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "enable topology aware hints"  (`content/en/docs/tasks/administer-cluster/enabling-topology-aware-hints.md#enable-topology-aware-hints`)
     - section "enable topology aware hints", block p1  (`content/en/docs/tasks/administer-cluster/enabling-topology-aware-hints.md#enable-topology-aware-hints#p1`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/configure-cgroup-driver.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "configuring the kubelet cgroup driver"  (`content/en/docs/tasks/administer-cluster/kubeadm/configure-cgroup-driver.md#configuring-the-kubelet-cgroup-driver`)
     - section "configuring the kubelet cgroup driver", block p8  (`content/en/docs/tasks/administer-cluster/kubeadm/configure-cgroup-driver.md#configuring-the-kubelet-cgroup-driver#p8`)
   - `existing_knowledge_base/tasks/job/indexed-parallel-processing-static.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin"  (`content/en/docs/tasks/job/indexed-parallel-processing-static.md#before-you-begin`)
     - section "before you begin", block p3  (`content/en/docs/tasks/job/indexed-parallel-processing-static.md#before-you-begin#p3`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

