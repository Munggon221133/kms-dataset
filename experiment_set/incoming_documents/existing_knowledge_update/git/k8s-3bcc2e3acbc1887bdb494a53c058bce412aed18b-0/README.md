# Incoming document `k8s-3bcc2e3acbc1887bdb494a53c058bce412aed18b-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `0bc10c3c2808`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 0bc10c3c28088e9ac74796ffcb10512806135c01`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-application/debug-service.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2026-06-10 ("docs: fix broken command examples in tasks").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (4):**
   - `existing_knowledge_base/tasks/administer-cluster/controller-manager-leader-migration.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "before you begin > grant access to migration lease"  (`content/en/docs/tasks/administer-cluster/controller-manager-leader-migration.md#before-you-begin/grant-access-to-migration-lease`)
     - section "before you begin > grant access to migration lease", block c3  (`content/en/docs/tasks/administer-cluster/controller-manager-leader-migration.md#before-you-begin/grant-access-to-migration-lease#c3`)
     - section "before you begin > grant access to migration lease", block c5  (`content/en/docs/tasks/administer-cluster/controller-manager-leader-migration.md#before-you-begin/grant-access-to-migration-lease#c5`)
   - `existing_knowledge_base/tasks/administer-cluster/kubeadm/adding-windows-nodes.md`
     - section "adding windows worker nodes > install containerd"  (`content/en/docs/tasks/administer-cluster/kubeadm/adding-windows-nodes.md#adding-windows-worker-nodes/install-containerd`)
     - section "adding windows worker nodes > install containerd", block c3  (`content/en/docs/tasks/administer-cluster/kubeadm/adding-windows-nodes.md#adding-windows-worker-nodes/install-containerd#c3`)
   - `existing_knowledge_base/tasks/manage-kubernetes-objects/storage-version-migration.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "update the preferred storage schema of a crd"  (`content/en/docs/tasks/manage-kubernetes-objects/storage-version-migration.md#update-the-preferred-storage-schema-of-a-crd`)
     - section "update the preferred storage schema of a crd", block l2  (`content/en/docs/tasks/manage-kubernetes-objects/storage-version-migration.md#update-the-preferred-storage-schema-of-a-crd#l2`)
   - `existing_knowledge_base/tasks/network/extend-service-ip-ranges.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "extend the number of available ips for services > adding a new servicecidr"  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services/adding-a-new-servicecidr`)
     - section "extend the number of available ips for services > adding a new servicecidr", block c5  (`content/en/docs/tasks/network/extend-service-ip-ranges.md#extend-the-number-of-available-ips-for-services/adding-a-new-servicecidr#c5`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

