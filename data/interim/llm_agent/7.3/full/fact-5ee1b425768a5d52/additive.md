---
title: Opt a PersistentVolumeClaim out of default storage
content_type: task
weight: 40
---

<!-- overview -->
This page shows how to control which StorageClass a PersistentVolumeClaim (PVC) uses
when a cluster has a default StorageClass, and how to audit the claims that depend
on that default.

A cluster administrator marks a StorageClass as the default so that claims without
special requirements are provisioned automatically. Some workloads need the opposite:
they must bind to a pre-provisioned PersistentVolume, or they must never trigger
dynamic provisioning. This page covers those cases.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## How the default is applied

When you create a PVC that omits the `storageClassName` field, the cluster fills in the
default StorageClass. The field is then part of the stored object, so you can see the
chosen class afterwards:

```shell
kubectl get pvc my-claim -o jsonpath='{.spec.storageClassName}'
```

Keep in mind that the default is a cluster-wide setting. It is described in
[Change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).
At most one StorageClass should be marked as default: if two or more of them are marked
as default, a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot be created.

## Opt a claim out of the default

Setting `storageClassName` to an empty string is different from leaving it unset.
An empty string tells Kubernetes that the claim must not use any StorageClass, so only
PersistentVolumes that also have no class can satisfy it.

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: static-claim
spec:
  storageClassName: ""
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

This is useful when you pre-create PersistentVolumes by hand, for example for an
existing disk that holds data you want to keep.

## Pin a claim to a specific class

Instead of relying on the default, name the class you want:

```yaml
spec:
  storageClassName: gold
```

Naming the class explicitly makes the manifest portable between clusters that mark
different classes as default, as long as each cluster defines a class with that name.

## Audit claims that rely on the default

To find claims that were created without naming a class, list the claims together with the class that was recorded:

```shell
kubectl get pvc --all-namespaces \
  -o custom-columns=NAMESPACE:.metadata.namespace,NAME:.metadata.name,CLASS:.spec.storageClassName
```

Claims that show an empty value in the `CLASS` column were created with
`storageClassName: ""`. Claims that show the name of your default class either named it
explicitly or inherited it.

## Check the annotation on each class

The default marker is an annotation. You can list which classes carry it with:

```shell
kubectl get storageclass \
  -o custom-columns=NAME:.metadata.name,DEFAULT:.metadata.annotations.storageclass\\.kubernetes\\.io/is-default-class
```

A value of `true` means the class is marked as default. Any other value, or no value,
means it is not.

## Recommended practice

* Name the StorageClass in manifests that you ship to other teams.
* Use `storageClassName: ""` for claims that must bind to hand-made volumes.
* Review the output of the audit command above before you modify the default, so you
  know which workloads depend on it.
* Document the expected class in the README of any chart or manifest set.

## {{% heading "whatsnext" %}}

* Learn more about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/).
* Read about [dynamic volume provisioning](/docs/concepts/storage/dynamic-provisioning/).
* See how to [change the default StorageClass](/docs/tasks/administer-cluster/change-default-storage-class/).
