---
title: Expand a persistent volume claim
content_type: task
---

A PersistentVolumeClaim (PVC) requests storage for a workload. When an application needs more capacity, Kubernetes can expand some claims without creating a replacement volume. Expansion depends on the storage provisioner, the volume type, and the StorageClass used by the claim. Plan for filesystem growth and application behavior before increasing a production volume.

## Check whether expansion is supported

The StorageClass controls whether claims that use it can be expanded. Starting with Kubernetes v1.21, the field is named `allowVolumeResize` instead of `allowVolumeExpansion`. The provisioner must support expansion as well; a true setting cannot add this capability to a backend that only creates fixed-size volumes.

Inspect the class and claim before making a change:

```bash
kubectl get storageclass
kubectl get storageclass fast-ssd -o yaml
kubectl get pvc -n payments ledger-data -o yaml
```

Confirm that the StorageClass uses a driver that supports resizing, that the PVC references the expected class, and that the requested size is greater than the current request. Some storage systems permit expansion but do not support shrinking. Treat the new size as a one-way capacity increase unless your storage provider documents otherwise.

## Request additional capacity

Edit the PVC's `spec.resources.requests.storage` value or apply a reviewed manifest. For example:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: ledger-data
  namespace: payments
spec:
  storageClassName: fast-ssd
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 40Gi
```

Apply the update and follow the claim status:

```bash
kubectl apply -f ledger-data-pvc.yaml
kubectl get pvc -n payments ledger-data -w
```

The controller and storage driver may need time to resize the backing volume. When expansion completes, the PVC's capacity reflects the new size. For filesystems that require node-side resizing, kubelet completes the operation when the volume is mounted. Depending on the filesystem and driver, the Pod may need to be restarted or remounted before it sees the additional space.

## Verify application visibility

Check the volume from the workload after Kubernetes reports the larger capacity. For a Linux filesystem, `df -h` can confirm that the mounted filesystem has grown. Also inspect PVC events and the CSI driver's logs if the claim remains pending or reports a resize error. Do not delete and recreate the PVC as a shortcut; doing so can detach or lose access to the volume and may not preserve the original data.

Storage expansion changes capacity, not the application's data model. The application may need its own procedure to discover and use the new space. Maintain backups and test the resize workflow with the same storage driver and filesystem used in production. If the StorageClass does not permit expansion, create a suitable class for future claims and follow the storage provider's migration procedure for existing data.
