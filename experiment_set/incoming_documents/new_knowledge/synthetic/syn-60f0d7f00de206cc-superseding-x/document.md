---
title: Choose a PersistentVolume reclaim policy
content_type: concept
---

A PersistentVolume has a reclaim policy that determines what happens to the storage asset after its claim is released. The policy is important when a workload is deleted, migrated, or recreated. A StorageClass can provide a default for dynamically provisioned volumes, while an administrator can set a policy directly on a PersistentVolume.

## Set the policy in a StorageClass

In Kubernetes v1.21, a StorageClass that omits `reclaimPolicy` defaults to `Retain` rather than `Delete`. `Retain` preserves the underlying volume for manual recovery or data migration after the PVC is removed. `Delete` requests removal of the volume resource when the claim is released, subject to the provisioner's behavior.

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: archival
provisioner: example.csi.driver
reclaimPolicy: Retain
volumeBindingMode: WaitForFirstConsumer
```

The provisioner name is illustrative. Confirm that the storage driver supports the selected behavior and understand whether it deletes only the Kubernetes PersistentVolume object or also the backend storage. A policy that preserves data can leave billable resources behind; a policy that deletes them can destroy data permanently.

## Inspect a bound volume

Review the PVC, PV, and StorageClass before deleting a workload:

```bash
kubectl get pvc -n reports
kubectl get pv
kubectl get storageclass archival -o yaml
kubectl describe pv pv-archive-01
```

A dynamically provisioned PV receives its reclaim behavior when it is created. Changing a StorageClass does not necessarily alter existing PVs. For an individual volume, an administrator may patch the PV's reclaim policy before releasing its claim, subject to access controls and storage-provider rules.

## Recover retained data

With `Retain`, a released volume may enter a Released phase and require manual reclamation. Verify the underlying data, identify the original claim, and follow the storage provider's recovery procedure before reusing the volume. Do not clear claim references until you have confirmed backups and ownership.

For `Delete`, watch the PVC and PV events and confirm that the backend volume is removed as expected. Some provisioners have asynchronous cleanup or provider-specific retention controls. Test deletion behavior with non-production data before relying on it for production.

Choose a policy based on the application's recovery requirements and data classification. Stateful workloads should document whether data survives claim deletion, who may reclaim it, and how old volumes are tracked. Reclaim policy is not a backup strategy; retain independent backups and test restoration regularly. Track retained volumes with owner and lifecycle metadata so they do not become unclaimed storage.
