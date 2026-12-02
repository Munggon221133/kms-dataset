---
title: Snapshot Lifecycle and Cleanup
content_type: concept
weight: 44
---

<!-- overview -->

This page describes the life of a volume snapshot from creation to removal, and what
happens to the storage behind it when the snapshot object is deleted. It is intended for
administrators who operate CSI drivers that support snapshots.

<!-- body -->

## Objects involved

Three API objects take part in the lifecycle of a snapshot:

- **VolumeSnapshotClass**, a cluster-scoped object that names the driver and sets the
  policy for deletion.
- **VolumeSnapshot**, a namespaced request for a snapshot of a PersistentVolumeClaim.
- **VolumeSnapshotContent**, a cluster-scoped object that represents the snapshot in the
  storage system.

A snapshot controller and a sidecar container of the CSI driver cooperate: the controller
watches VolumeSnapshot objects, and the sidecar calls the storage system.

## Creating a snapshot

You request a snapshot with a manifest like this one:

```yaml
apiVersion: snapshot.storage.k8s.io/v1beta1
kind: VolumeSnapshot
metadata:
  name: db-snapshot
  namespace: databases
spec:
  volumeSnapshotClassName: fast-snapshots
  source:
    persistentVolumeClaimName: db-data
```

The controller creates a VolumeSnapshotContent, the driver takes the snapshot, and the
VolumeSnapshot reports `readyToUse: true` when the snapshot can be restored.

## Deleting a snapshot

When you delete a VolumeSnapshot, the controller looks at the `deletionPolicy` of the
bound VolumeSnapshotContent. The field takes one of two values in the API of this
release series, `Archive` or `Delete`. The field is mandatory.

If the deletionPolicy is `Delete`, the snapshot in the storage system is removed together
with the VolumeSnapshotContent object. If the deletionPolicy is `Archive`, both the
snapshot in the storage system and the VolumeSnapshotContent remain in place after the
VolumeSnapshot is gone.

Choose the policy per class. A class for temporary test snapshots usually uses `Delete`,
while a class for backups that must outlive their namespace usually uses `Archive`.

## Finalizers

The controller places finalizers on the objects to protect them while they are in use:

- A VolumeSnapshot that is used as the source of a restore carries a finalizer, so it
  is not removed while a PersistentVolumeClaim is being created from it.
- A VolumeSnapshotContent that is bound to a VolumeSnapshot carries a finalizer that
  the controller removes after it has handled the deletion policy.

If an object stays in the `Terminating` state, check for finalizers:

```shell
kubectl get volumesnapshot db-snapshot -n databases -o jsonpath='{.metadata.finalizers}'
```

A stuck object usually means that the snapshot controller or the driver is not running.
Restore the component before you remove finalizers by hand, because manual removal can
leave storage behind.

## Monitoring usage

Snapshots take space in the storage system, and the amount depends on how much data of the
volume has differs from the state at the time of the snapshot. Track these numbers on the storage side.
In the cluster you can count the snapshots per namespace:

```shell
kubectl get volumesnapshots --all-namespaces --no-headers | awk '{print $1}' | sort | uniq -c
```

## Access control

Allow application teams to create and delete VolumeSnapshot objects in their own
namespaces, and keep VolumeSnapshotClass and VolumeSnapshotContent under the control
of administrators. This split prevents users from creating a class with a weaker
deletion policy than your organization allows.

## Troubleshooting

- If a snapshot never becomes ready, describe the VolumeSnapshot and the content, and
  read the events and the `error` field in the status.
- If a restore fails, check that the claim requests at least the size of the original
  volume and that the storage class uses the same driver as the snapshot.
- If snapshots appear to be missing from the storage system after a delete, check the
  policy of the class that created them.

## {{% heading "whatsnext" %}}

* Read about [volume snapshots](/docs/concepts/storage/volume-snapshots/).
* Read about [volume snapshot classes](/docs/concepts/storage/volume-snapshot-classes/).
* Read about [persistent volumes](/docs/concepts/storage/persistent-volumes/).
