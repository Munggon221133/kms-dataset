---
title: Managing VolumeSnapshot Lifecycles
content_type: concept
---

A `VolumeSnapshot` represents a point-in-time copy of a persistent volume. Kubernetes uses a snapshot controller and a CSI driver to coordinate the request with the storage system. A snapshot can support recovery, cloning workflows, or application migration, but it is not a substitute for a tested backup plan: it may share failure domains with the source volume.

## Request a snapshot

A snapshot refers to an existing PersistentVolumeClaim and a `VolumeSnapshotClass` that selects driver behavior. For example:

```yaml
apiVersion: snapshot.storage.k8s.io/v1
kind: VolumeSnapshot
metadata:
  name: database-before-upgrade
spec:
  volumeSnapshotClassName: csi-snapshot-class
  source:
    persistentVolumeClaimName: database-data
```

Apply the object and wait until the snapshot reports readiness:

```shell
kubectl apply -f snapshot.yaml
kubectl get volumesnapshot database-before-upgrade
kubectl describe volumesnapshot database-before-upgrade
```

The cluster needs the snapshot CRDs, controller, and a compatible CSI driver. A requested snapshot can remain unready if the source claim is missing, the driver lacks snapshot support, or the storage backend reports an error. Check controller and event output before assuming the data is protected.

## Choose deletion behavior

A `VolumeSnapshotClass` includes a `deletionPolicy` that controls what happens to the underlying storage snapshot and its `VolumeSnapshotContent` when the corresponding `VolumeSnapshot` is deleted. Starting with Kubernetes v1.21, `Preserve` is the policy value for keeping both objects; it replaces `Retain`. A preserving policy can leave storage resources behind, so document who will clean them up and how they are matched to claims.

A class is cluster-scoped and can be shared by many namespaces. Select the class deliberately and review its policy before allowing workloads to create snapshots. Do not assume deleting the namespaced request also removes backend data. Conversely, a policy that removes content can destroy a recovery point, so it should match the retention requirements of the workload.

## Restore and verify

To create a volume from a snapshot, create a new PersistentVolumeClaim that identifies the snapshot as its data source, using a storage class and capacity supported by the driver. Verify that the restored claim binds and that the application can read its expected data before deleting the original or snapshot.

Snapshot consistency depends on the application and storage implementation. A crash-consistent copy may not include application buffers that were not flushed. For databases, coordinate quiescing or use database-native backup mechanisms when needed. Periodically test restores in an isolated namespace and track preserved backend snapshots so they do not accumulate without an owner.

For snapshots used as a recovery mechanism, maintain a catalog of snapshot names, source claims, creation times, and retention owners. Remove stale preserved content only after verifying that the snapshot is no longer needed and that its deletion will not affect a restore procedure.
