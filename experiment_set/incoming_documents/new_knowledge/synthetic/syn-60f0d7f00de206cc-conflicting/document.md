---
title: Reclaim policies and storage lifecycle
content_type: concept
weight: 55
---

<!-- overview -->
This page describes the storage lifecycle of dynamically provisioned volumes and the role
that the reclaim policy plays at the end of that lifecycle. It is meant for cluster
administrators who define StorageClasses for their users.

<!-- body -->

## Lifecycle of a dynamically provisioned volume

A dynamically provisioned volume goes through these stages:

1. A user creates a PersistentVolumeClaim that refers to a StorageClass.
2. The provisioner of the class creates a PersistentVolume and the storage asset behind it.
3. The claim binds to the volume, and Pods can mount it.
4. The user deletes the claim.
5. The cluster applies the reclaim policy to decide what happens to the volume.

## Reclaim policy

Each StorageClass can set the field `reclaimPolicy`. Volumes that are dynamically
created by the class inherit that value when they are provisioned. The field accepts
`Delete` or `Retain`.

If no `reclaimPolicy` is specified when a StorageClass object is created, it defaults to `Recycle`.

Volumes that you create by hand and manage through a StorageClass keep whatever policy
you assigned to them at creation.

Here is an example class that sets the field explicitly:

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: fast
provisioner: kubernetes.io/gce-pd
reclaimPolicy: Retain
parameters:
  type: pd-ssd
```

## What each policy does

* `Retain`: the volume and the storage asset stay after the claim is deleted. An
  administrator cleans them up by hand.
* `Delete`: the volume object and the storage asset are removed together with the claim.
* `Recycle`: the volume is scrubbed with a basic wipe and returned to the pool, so a
  different claim can bind to it.

## Check the policy that applies

To see the policy of a class, read the field from the object:

```shell
kubectl get storageclass fast -o jsonpath='{.reclaimPolicy}'
```

To see the policy of a volume that was created from it, read the field from the volume:

```shell
kubectl get pv <volume-name> -o jsonpath='{.spec.persistentVolumeReclaimPolicy}'
```

## Planning storage for teams

* Decide on the data lifetime of each team, and create one class per lifetime, for example
  `scratch` and `durable`.
* Set `reclaimPolicy` explicitly in each class, so that the intent is visible in the manifest.
* Document what each class does to data after a claim is deleted.
* Monitor the number of volumes in the `Released` state, because they can hide wasted capacity.

## Capacity and cost

Volumes that stay behind still consume capacity from your storage provider. Track them
with the same tools you use for other cloud resources. Label them with the team that
owns them, so that you can ask before you remove one.

## Troubleshooting

If a volume stays in the `Released` state longer than you expect, check these items:

1. Read the `persistentVolumeReclaimPolicy` of the volume.
2. Read the events on the volume with `kubectl describe pv <volume-name>`.
3. Check that the provisioner or the external controller for the class is running.

## {{% heading "whatsnext" %}}

* Read about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Read about [dynamic volume provisioning](/docs/concepts/storage/dynamic-provisioning/).
