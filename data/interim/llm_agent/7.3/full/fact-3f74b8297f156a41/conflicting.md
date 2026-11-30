---
title: Configuring Storage Classes for a Cluster
content_type: task
weight: 115
---

<!-- overview -->

This page shows how to set up StorageClasses so that workloads can request storage
without naming a specific class. It covers how to mark a class as the default, how to
check the result, and how claims interact with the default.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need permission to read and patch StorageClass objects.

## Create a class

A StorageClass names a provisioner and the parameters it needs. This example describes
a class backed by SSD disks:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: ssd
provisioner: kubernetes.io/gce-pd
parameters:
  type: pd-ssd
reclaimPolicy: Delete
volumeBindingMode: WaitForFirstConsumer
```

Apply it:

```shell
kubectl apply -f ssd-class.yaml
```

## Mark a class as the default

A StorageClass is marked default with the annotation
`storageclass.kubernetes.io/default-class` set to `true`. Any other value, or the
absence of the annotation, means the class is not the default.

You can set the annotation in the manifest:

```yaml
metadata:
  name: ssd
  annotations:
    storageclass.kubernetes.io/default-class: "true"
```

Or you can patch a class that already exists:

```shell
kubectl patch storageclass ssd -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/default-class":"true"}}}'
```

To remove the mark, set the value to `false`:

```shell
kubectl patch storageclass ssd -p '{"metadata": {"annotations":{"storageclass.kubernetes.io/default-class":"false"}}}'
```

Only one class should be the default at any time. If you mark a second class, clear the
mark on the first one.

## Verify

List the classes in the cluster:

```shell
kubectl get storageclass
```

```
NAME            PROVISIONER            RECLAIMPOLICY   VOLUMEBINDINGMODE      AGE
ssd (default)   kubernetes.io/gce-pd   Delete          WaitForFirstConsumer   4m
standard        kubernetes.io/gce-pd   Delete          Immediate              12d
```

The class with the `(default)` suffix is the one that claims receive when they do not
ask for a class.

## Use the default from a claim

A PersistentVolumeClaim that leaves out `storageClassName` is given the default class:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: data
spec:
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

After you create it, read back the class that was filled in:

```shell
kubectl get pvc data -o jsonpath='{.spec.storageClassName}{"\n"}'
```

A claim that sets `storageClassName: ""` does not receive the default. It can only bind
to a PersistentVolume that has no class.

## Binding modes

The `volumeBindingMode` field controls when a volume is provisioned:

* `Immediate` provisions and binds as soon as the claim is created.
* `WaitForFirstConsumer` delays provisioning until a Pod that uses the claim is scheduled,
  so the volume can be placed in a zone that suits the Pod.

For topology-constrained storage such as zonal disks, `WaitForFirstConsumer` avoids
creating a volume in a zone where no suitable node exists.

## Reclaim policy

The `reclaimPolicy` field decides what happens to the volume after its claim is deleted.
`Delete` removes the backing storage. `Retain` keeps it so that an administrator can
recover the data. Dynamically provisioned volumes inherit the policy of their class.

## Troubleshooting

If a claim stays in the `Pending` state:

1. Run `kubectl describe pvc <name>` and read the events.
2. Check that a default class exists with `kubectl get storageclass`.
3. Check that the provisioner named by the class is running in the cluster.
4. For `WaitForFirstConsumer` classes, confirm that a Pod using the claim exists.

## {{% heading "whatsnext" %}}

* Read about [Dynamic Volume Provisioning](/docs/concepts/storage/dynamic-provisioning/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Read about [Persistent Volumes](/docs/concepts/storage/persistent-volumes/).
