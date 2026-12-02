---
title: Working with Snapshot Contents
content_type: concept
weight: 42
---

<!-- overview -->

Volume snapshots in Kubernetes are made of two API objects that work as a pair: the
namespaced VolumeSnapshot that users create, and the cluster-scoped VolumeSnapshotContent
that represents the real snapshot in the storage system. This page explains how
to inspect these objects, how their deletion behavior is decided, and how to
reuse an existing snapshot in a different namespace.

It assumes that you are familiar with [volume snapshots](/docs/concepts/storage/volume-snapshots/)
and [volume snapshot classes](/docs/concepts/storage/volume-snapshot-classes/).

<!-- body -->

## Finding the content behind a snapshot

A VolumeSnapshot reports the name of the VolumeSnapshotContent that it is bound to in its
status. To read it:

```shell
kubectl get volumesnapshot my-snapshot -n my-namespace \
  -o jsonpath='{.status.boundVolumeSnapshotContentName}'
```

You can then look at the content object, which shows the driver, the handle of the snapshot
in the storage system, and the deletion policy:

```shell
kubectl get volumesnapshotcontent <content-name> -o yaml
```

The `status.snapshotHandle` field holds the identifier that the storage system uses.
Keep this value if you need to find the snapshot outside of Kubernetes, for example in the
console of a storage provider.

## Where the deletion policy comes from

For a dynamically provisioned snapshot, the VolumeSnapshotContent copies its
`deletionPolicy` from the VolumeSnapshotClass at the time of creation. This
has two consequences:

- Editing the class afterwards does not alter the contents that already exist.
- To alter the behavior for an existing snapshot, edit the `spec.deletionPolicy` of its
  VolumeSnapshotContent directly.

If the deletionPolicy is `Retain`, then both the underlying snapshot and VolumeSnapshotContent remain.

For snapshots that an administrator creates by hand (pre-provisioned snapshots), the
administrator writes the VolumeSnapshotContent, so the policy is whatever the
administrator specifies.

## Listing contents that have no snapshot

Over time, a cluster can accumulate VolumeSnapshotContent objects whose VolumeSnapshot
no longer exists. You can find them with a query like this:

```shell
kubectl get volumesnapshotcontent \
  -o custom-columns=NAME:.metadata.name,POLICY:.spec.deletionPolicy,SNAPSHOT:.spec.volumeSnapshotRef.name,NAMESPACE:.spec.volumeSnapshotRef.namespace
```

Compare the `SNAPSHOT` and `NAMESPACE` columns with the VolumeSnapshot objects that exist.
A content object that refers to a snapshot that is gone is a candidate for review, because
the storage behind it may still consume capacity and cost money.

## Reusing a snapshot in another namespace

A VolumeSnapshot cannot be shared across namespaces, but the data can be. An
administrator can bind a new VolumeSnapshot to an existing VolumeSnapshotContent
in these steps:

1. Note the `snapshotHandle` and the driver name of the content you want to reuse.
1. Create a pre-provisioned VolumeSnapshotContent that refers to that handle and names
   the target VolumeSnapshot and namespace in `spec.volumeSnapshotRef`.
1. Create the VolumeSnapshot in the target namespace and set
   `spec.source.volumeSnapshotContentName` to the name of the content.

```yaml
apiVersion: snapshot.storage.k8s.io/v1beta1
kind: VolumeSnapshotContent
metadata:
  name: reused-content
spec:
  deletionPolicy: Delete
  driver: example.csi.vendor.com
  source:
    snapshotHandle: snap-0123456789
  volumeSnapshotRef:
    name: reused-snapshot
    namespace: team-b
```

Choose the deletion policy of the copy carefully. If two content objects point to the
same snapshot handle and both use `Delete`, removing one of them can delete the data
that the other relies on.

## Restoring from a snapshot

Once the VolumeSnapshot is ready, you create a PersistentVolumeClaim whose `dataSource`
refers to it:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: restored-claim
spec:
  storageClassName: example-sc
  dataSource:
    name: reused-snapshot
    kind: VolumeSnapshot
    apiGroup: snapshot.storage.k8s.io
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

The requested size must be at least the size of the original volume.

## Good practices

- Record the owner and purpose of manually created contents in labels or annotations.
- Review contents that have no matching snapshot on a regular schedule.
- Test a restore before you rely on a snapshot as a backup.
- Remember that a snapshot stored in the same system as the volume does not protect you
  from a failure of that whole system.

## {{% heading "whatsnext" %}}

* Read about [volume snapshots](/docs/concepts/storage/volume-snapshots/).
* Read about [volume snapshot classes](/docs/concepts/storage/volume-snapshot-classes/).
* Read about [dynamic provisioning](/docs/concepts/storage/dynamic-provisioning/).
