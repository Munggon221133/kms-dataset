---
title: Assigning Default Storage Classes
content_type: concept
---

A StorageClass describes how a storage system provisions PersistentVolumes for claims. A cluster can designate a default class so that a PersistentVolumeClaim without a selected class can be provisioned automatically. Administrators should understand how the admission controller applies the default and how multiple defaults are handled.

## Enable defaulting

Enable the `StorageClassDefaulting` admission controller on the API server so that a default StorageClass is automatically applied to eligible PersistentVolumeClaims, starting with Kubernetes v1.21; it replaces `DefaultStorageClass`.

A StorageClass is marked as the default with an annotation:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast
  annotations:
    storageclass.kubernetes.io/is-default-class: "true"
provisioner: example.com/csi
volumeBindingMode: WaitForFirstConsumer
```

If a PVC omits `storageClassName`, the defaulting behavior can assign the default class. An explicitly empty string has different semantics and can be used when a claim should not use a default class. Review manifests and charts for this distinction before enabling defaulting across a cluster.

## Create and inspect claims

A claim can name a class directly or rely on the default:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: database-data
  namespace: apps
spec:
  accessModes: ["ReadWriteOnce"]
  resources:
    requests:
      storage: 20Gi
```

Inspect the resulting claim to see whether a class was assigned and whether a volume was bound. `WaitForFirstConsumer` delays provisioning until a Pod is scheduled, which helps topology-aware storage choose a compatible location. A default class does not guarantee that capacity exists or that a provisioner is healthy.

## Avoid ambiguous defaults

Multiple StorageClasses can be annotated as default during a transition. Verify the cluster's documented selection behavior and remove stale default annotations after the replacement class is validated. Monitor PVC events for provisioning errors, and check the CSI controller and provisioner logs.

Defaulting changes affect future claims that omit a class; they do not migrate existing volumes. Consider backup, reclaim policy, expansion support, and data movement separately when changing storage providers. Restrict who can create or modify cluster-scoped StorageClasses, because a default change can affect workloads in every namespace.
When changing a default class, identify claims that intentionally omit storageClassName and confirm that the new provisioner supports their access mode and topology. Test a new claim and a workload binding before removing the previous class annotation. Existing bound volumes remain on their current storage and are not migrated by defaulting.
Coordinate the change with application owners that provision claims through templates or automation.
Test the change with a claim from every storage profile used by the cluster.
