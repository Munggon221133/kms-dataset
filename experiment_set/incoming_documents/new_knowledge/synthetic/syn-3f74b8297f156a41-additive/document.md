---
title: Managing Default StorageClass Behavior
content_type: task
weight: 110
---

<!-- overview -->

This page collects practical guidance for clusters that rely on a default StorageClass:
how to find out which class is the default, how the default is applied to
PersistentVolumeClaims, and what can go wrong when more than one class is marked.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read and patch StorageClass objects, which are cluster scoped.

## Find the default class

List the classes in the cluster. The default one is shown with a `(default)` suffix:

```shell
kubectl get storageclass
```

```
NAME                 PROVISIONER             RECLAIMPOLICY   VOLUMEBINDINGMODE   AGE
standard (default)   kubernetes.io/gce-pd    Delete          Immediate           12d
fast                 kubernetes.io/gce-pd    Delete          Immediate           12d
```

The suffix is derived from the annotation `storageclass.kubernetes.io/is-default-class`
on the object. To read the raw annotations of one class:

```shell
kubectl get storageclass standard -o jsonpath='{.metadata.annotations}'
```

To print only the names of the classes that carry the annotation with the value `true`:

```shell
kubectl get storageclass -o json | \
  jq -r '.items[] | select(.metadata.annotations["storageclass.kubernetes.io/is-default-class"]=="true") | .metadata.name'
```

## How the default is applied

The default is applied when a PersistentVolumeClaim is created, by the `DefaultStorageClass`
admission controller. Two cases matter:

* If the claim leaves `storageClassName` unset, the admission controller fills in the
  name of the default class.
* If the claim sets `storageClassName: ""`, the claim asks for a volume that has no
  class, and the default is not applied. Only a pre-provisioned PersistentVolume that
  has no class can satisfy such a claim.

Claims that already exist are not rewritten when you mark a class as default later.
A claim that was created without a class while no default existed stays unbound-by-class,
and the admission controller does not go back to modify it. Recent releases of the
control plane do retroactively assign a default class to such claims, but you should
check the behavior of your version before depending on it.

## Check a claim

To see which class a claim ended up with:

```shell
kubectl get pvc data-0 -o jsonpath='{.spec.storageClassName}{"\n"}'
```

An empty result means the claim has no class. If it stays `Pending`, describe it:

```shell
kubectl describe pvc data-0
```

The events at the end of the output usually name the missing class or the failing
provisioner.

## More than one default

At most one class should carry the annotation set to `true`. When two or more do, the
admission controller refuses to pick one for a claim without a class, and creating the
claim fails with an error that says several default classes exist.

To audit for this condition, count the matches with the query shown above:

```shell
kubectl get storageclass -o json | \
  jq '[.items[] | select(.metadata.annotations["storageclass.kubernetes.io/is-default-class"]=="true")] | length'
```

A result greater than 1 means you should clear the annotation from all but one of them.

## Practical advice

* Keep the default class on storage that is a safe choice for most workloads. Reserve
  fast or expensive classes for claims that name them explicitly.
* Prefer a reclaim policy of `Delete` on a default class used for scratch data, and
  `Retain` on classes used for data you cannot recreate.
* In clusters managed by tools, check which component creates the default class before
  you edit it by hand. A controller that reconciles the object can restore the original
  annotations.
* Document the default for your users, because a claim that omits `storageClassName`
  silently receives it.

## {{% heading "whatsnext" %}}

* Read [Change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).
* Read about [Dynamic Volume Provisioning](/docs/concepts/storage/dynamic-provisioning/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
