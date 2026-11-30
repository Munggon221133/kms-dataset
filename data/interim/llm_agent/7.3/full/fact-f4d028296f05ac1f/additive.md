---
title: Choosing and Managing Default StorageClasses
content_type: concept
weight: 55
---

<!-- overview -->

This page covers practical details about how a cluster decides which
StorageClass a PersistentVolumeClaim receives, and how to audit and maintain
that choice over time. It adds operational guidance to
[Dynamic Volume Provisioning](/docs/concepts/storage/dynamic-provisioning/)
and [Persistent Volumes](/docs/concepts/storage/persistent-volumes/).

<!-- body -->

## How a claim gets its class

When you create a PersistentVolumeClaim, three cases are possible:

* The claim sets `storageClassName` to a named class. That class is used.
* The claim sets `storageClassName` to `""`. The claim asks for a volume
  with no class, and dynamic provisioning is skipped.
* The claim omits `storageClassName`. The cluster fills in the class that is
  marked as the default, if one exists.

The `DefaultStorageClass` admission controller must be enabled for the third
case to work. This page assumes that it is enabled on your API server.

## Mark a class as the default

A StorageClass becomes the default through an annotation:

```shell
kubectl patch storageclass standard \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
```

To remove the mark, set the annotation to `"false"`:

```shell
kubectl patch storageclass standard \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
```

## List the classes in a cluster

```shell
kubectl get storageclass
```

The default class is shown with `(default)` after its name. Use this command
before and after any change to confirm the result.

## Avoid more than one default

If two classes carry the default annotation, the admission controller rejects
claims that omit `storageClassName`, because it cannot choose between them.
The error message looks similar to this:

```
Internal error occurred: 2 default StorageClasses were found
```

To recover, remove the annotation from every class except the one you want.
Claims that already have a class are not affected.

## Existing claims are not rewritten

Setting or changing the default class only affects claims created afterward.
A claim that was created without a class while no default existed stays
unclassed until it is bound or deleted. If your goal is to move an existing
workload to a different class, create a claim with the target class and copy
the data, for example with a Job that mounts both volumes.

## Audit the claims in a namespace

The following command lists each claim together with the class it ended up
with:

```shell
kubectl get pvc -n <namespace> \
  -o custom-columns=NAME:.metadata.name,CLASS:.spec.storageClassName,STATUS:.status.phase
```

A claim with an empty `CLASS` column was created with the empty-string class
or before a default existed. Review those claims first when you investigate
Pending volumes.

## Per-class settings that affect defaults

Two StorageClass fields matter when a class acts as the default:

* `reclaimPolicy` controls what happens to the volume after the claim is
  deleted. The value is `Delete` unless you set `Retain`.
* `volumeBindingMode` can be set to `WaitForFirstConsumer` so that a volume is
  created in the zone of the node chosen for the Pod. This avoids
  provisioning a volume in a zone where the Pod cannot run.

Choose a default class that matches the behavior that most applications on the
cluster expect. Teams with different needs can name another class explicitly.

## Checklist

1. Confirm that exactly one class is marked as the default.
2. Review the reclaim policy of that class.
3. Decide whether the binding mode should wait for the first consumer.
4. Audit claims with an empty class in each namespace.

## {{% heading "whatsnext" %}}

* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Learn how to [change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).
