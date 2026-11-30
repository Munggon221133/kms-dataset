---
title: Plan default StorageClasses for shared clusters
content_type: task
weight: 45
---

<!-- overview -->
This page describes how to plan default StorageClasses for a cluster that several teams
share, and how claims behave when more than one class is marked as default.

Shared clusters often accumulate StorageClasses over time: one from the installer, one
from a cloud add-on, and others from individual teams. Understanding how the default
marker behaves helps you avoid surprises.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Inventory your StorageClasses

List the classes in your cluster:

```shell
kubectl get storageclass
```

The output is similar to this:

```
NAME                 PROVISIONER               AGE
standard (default)   kubernetes.io/gce-pd      12d
fast (default)       kubernetes.io/gce-pd      3d
archive              kubernetes.io/gce-pd      3d
```

A class is marked as default through the annotation
`storageclass.kubernetes.io/is-default-class: "true"`.

## What happens with several defaults

Two classes in the example above carry the default marker. A `PersistentVolumeClaim`
that does not set `storageClassName` is still created in this situation. The claim is
provisioned from the default class that was created most recently, which is `fast` in
the example. Claims that set `storageClassName` explicitly are not affected by the
default markers at all.

You can confirm which class a claim received:

```shell
kubectl get pvc my-claim -o jsonpath='{.spec.storageClassName}'
```

Because the outcome depends on creation order, it is good practice to keep one default
class anyway, so that the behavior is easy to reason about for the people who use the cluster.

## Keep a single default

To leave exactly one default, remove the marker from the other classes:

```shell
kubectl patch storageclass standard \
  -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/is-default-class":"false"}}}'
```

Then list the classes again and check that only one shows `(default)`.

## Design guidance for shared clusters

* Let the platform team own the default marker, and restrict who may patch StorageClass
  objects with [RBAC](/docs/reference/access-authn-authz/rbac/).
* Give each class a descriptive name that reflects its performance tier, such as `fast`
  or `archive`, so that application teams can choose deliberately.
* Encourage application teams to name the class in their manifests when the tier matters
  for the workload.
* Record the intended default in your cluster documentation.

## Troubleshooting

If a claim stays in the `Pending` state, check these items in order:

1. Confirm that the class named in the claim exists.
2. Confirm that the provisioner of the class is running.
3. Read the events on the claim:

   ```shell
   kubectl describe pvc my-claim
   ```

4. If the claim names no class, confirm that at least one class is marked as default.

## Cleaning up

Delete the example classes when you finish:

```shell
kubectl delete storageclass fast archive
```

## {{% heading "whatsnext" %}}

* Learn more about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Read about [dynamic volume provisioning](/docs/concepts/storage/dynamic-provisioning/).
* See how to [configure a Pod to use a PersistentVolume](/docs/tasks/configure-pod-container/configure-persistent-volume-storage/).
