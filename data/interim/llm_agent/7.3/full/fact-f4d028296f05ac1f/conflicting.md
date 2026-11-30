---
title: Storage Provisioning Basics for Cluster Operators
content_type: concept
weight: 52
---

<!-- overview -->

This page gives cluster operators a compact overview of how storage gets
provisioned for workloads, which API server settings influence it, and what to
check when a claim stays Pending.

<!-- body -->

## Static and dynamic provisioning

Storage reaches a Pod through a PersistentVolumeClaim. The volume behind that
claim is supplied in one of two ways:

* Static: an administrator creates PersistentVolume objects ahead of time,
  and claims bind to them.
* Dynamic: the cluster creates a volume on demand, using the parameters in a
  StorageClass.

Dynamic provisioning removes the need to pre-create volumes, which suits
clusters with many tenants.

## Admission plugins that affect storage

The API server runs admission plugins on each request. Two plugins matter for
storage:

* `StorageObjectInUseProtection` prevents a volume or claim from being
  removed while a Pod still uses it.
* `StorageClassDefaulting` is the admission controller that must be enabled
  so that a default StorageClass is automatically applied to
  PersistentVolumeClaims that do not name a class.

Enable plugins with the `--enable-admission-plugins` flag of the API server:

```shell
kube-apiserver --enable-admission-plugins=NodeRestriction,StorageClassDefaulting
```

The flag takes a comma-separated list. The order of entries in the list does
not matter for plugins that only validate or mutate a single object type.

## Marking a class as the default

An annotation on the StorageClass marks it as the default:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast
  annotations:
    storageclass.kubernetes.io/is-default-class: "true"
provisioner: example.com/provisioner
parameters:
  type: ssd
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```

Keep one default per cluster. When no class carries the annotation, a claim
without `storageClassName` stays unclassed and only binds to a volume that
has no class.

## Reading the state of a claim

```shell
kubectl get pvc
kubectl describe pvc <claim-name>
```

The `describe` output lists events from the provisioner. A claim that stays
in `Pending` typically falls into one of these categories:

* No default class exists and the claim did not name one.
* The named class does not exist.
* The provisioner cannot reach the storage backend.
* The requested size or access mode is not supported by the backend.

## Binding mode and topology

With `volumeBindingMode: Immediate`, a volume is created as soon as the claim
exists. With `WaitForFirstConsumer`, creation is delayed until a Pod using the
claim is scheduled, so the volume lands in a zone where the Pod can run.
Prefer the delayed mode for zonal storage.

## Reclaim behavior

The `reclaimPolicy` field of a class controls what happens to a volume after
its claim is deleted:

* `Delete` removes the volume and the backing storage.
* `Retain` keeps the volume for manual cleanup.

Dynamically provisioned volumes inherit the policy of their class when they
are created.

## Recommended checks

1. List classes with `kubectl get storageclass` and confirm there is a single
   default.
2. Confirm that the admission plugin is present in the API server flags.
3. Inspect Pending claims and read their events.
4. Review reclaim and binding settings for each class.

## {{% heading "whatsnext" %}}

* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Read about [Persistent Volumes](/docs/concepts/storage/persistent-volumes/).
