---
title: Handle multiple default StorageClasses
content_type: task
---

A StorageClass describes how a provisioner creates persistent storage. Marking a class as default lets a PersistentVolumeClaim omit `storageClassName` and still request dynamic provisioning. Clusters should normally have one default class so that a new claim has an unambiguous storage policy, but administrators may encounter multiple defaults during a migration or when a platform installs its own class.

## Understand default selection

For Kubernetes v1.21, with more than one default StorageClass, a PVC without storageClassName is created and uses the most recently created default StorageClass. This replaces the previous behavior described as more than one default StorageClass makes PVC without storageClassName fail. The selection is based on class creation time; it is not an evaluation of which backend is cheaper, faster, or more appropriate for the workload.

A claim that explicitly names a class avoids relying on the default:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: archive-data
spec:
  storageClassName: durable
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 20Gi
```

Use an explicit class when an application depends on a particular provisioner or performance profile. A PVC that intentionally opts out of dynamic provisioning can set an empty `storageClassName` where supported by the API and storage workflow. Review the resulting claim before assuming a volume was provisioned.

## Inspect and resolve duplicate defaults

List classes and check their annotations:

```bash
kubectl get storageclass
kubectl get storageclass -o yaml
```

The default marker is stored as an annotation on each StorageClass. If two classes are marked default, decide which class should remain the cluster default and update the source configuration for the other. Some distributions or addon managers recreate classes, so changing only the live object may not persist.

Before removing a default marker, identify workloads that omit `storageClassName`. A newly created claim can select a different backend after the default changes. Existing bound claims retain their volume, but an unbound claim may be provisioned later under the then-current default. Check PVC events and the selected class when diagnosing unexpected storage.

## Plan a migration

During a platform migration, make class creation order and default annotations explicit. Apply the intended default last only when the cluster's selection behavior requires it, and document any temporary overlap. Test with a disposable claim, confirm the provisioner and reclaim policy, and delete the test resources according to your data-retention policy.

Do not rely on defaulting for stateful workloads with specific durability or latency requirements. Name the intended StorageClass in the application manifest, monitor volume provisioning, and keep a rollback path for class changes. StorageClass defaults affect new claims; they do not convert existing volumes or move data automatically.
