---
title: Inspect and change the reclaim policy of a volume
content_type: task
weight: 50
---

<!-- overview -->
This page shows how to inspect the reclaim policy of PersistentVolumes in your cluster,
how to change it on an existing volume, and how to keep data safe before you delete a claim.

The reclaim policy tells the cluster what to do with a PersistentVolume after the
PersistentVolumeClaim that it was bound to is deleted. The policies are `Delete` and `Retain`.
A third value, `Recycle`, is documented for some volume types but is not recommended.

<!-- body -->

## List the reclaim policies

For each PersistentVolume, the reclaim policy is stored in `spec.persistentVolumeReclaimPolicy`.
List them with:

```shell
kubectl get pv -o custom-columns=NAME:.metadata.name,POLICY:.spec.persistentVolumeReclaimPolicy,CLAIM:.spec.claimRef.name,STATUS:.status.phase
```

The output is similar to this:

```
NAME        POLICY    CLAIM      STATUS
pvc-1a2b    Delete    data-web-0 Bound
pvc-3c4d    Retain    archive    Bound
```

The default shown for volumes that were dynamically provisioned is inherited from the
[reclaim policy of their StorageClass](/docs/concepts/storage/storage-classes/#reclaim-policy), which defaults to `Delete`.

## Change the policy of an existing volume

The reclaim policy of a StorageClass is copied to each PersistentVolume when it is
provisioned. Editing the class later does not rewrite volumes that already exist, so you
change the policy on the volume itself:

```shell
kubectl patch pv pvc-1a2b -p '{"spec":{"persistentVolumeReclaimPolicy":"Retain"}}'
```

Run the listing command again to confirm the change.

## Protect data before a delete

Before you delete a claim that holds data you care about, follow these steps:

1. Set the reclaim policy of the volume to `Retain`, as shown above.
2. Delete the claim.
3. Check that the volume is in the `Released` state:

   ```shell
   kubectl get pv pvc-1a2b
   ```

4. Copy the data you need, or keep the volume for later reuse.

The underlying storage asset is not removed while the policy is `Retain`.

## Reuse a released volume

A volume in the `Released` state still has a reference to the old claim in its `spec.claimRef`,
so it cannot bind to a different claim automatically. To make it available again, clear the reference:

```shell
kubectl patch pv pvc-1a2b --type=json -p '[{"op":"remove","path":"/spec/claimRef"}]'
```

The volume then moves to the `Available` state. Be aware that the old data is still on the volume.
Delete or scrub it before you give the volume to a different team.

## Clean up retained volumes

Retained volumes use storage that you keep paying for. Review them regularly:

```shell
kubectl get pv | grep Released
```

When you are sure the data is not needed, delete the PersistentVolume object, and then
remove the storage asset in your storage provider, because the cluster does not do it for
volumes that were retained.

## Recommendations

* Use `Retain` for volumes that hold data that is expensive to recreate.
* Use `Delete` for scratch data and for development namespaces, where the cost of leftover volumes is higher than the risk of losing data.
* Take snapshots of important volumes, regardless of the reclaim policy.
* Label volumes with an owner, so that you can find who to ask before removing a retained volume.

## {{% heading "whatsnext" %}}

* Read about [PersistentVolumes](/docs/concepts/storage/persistent-volumes/).
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/).
* Learn about [volume snapshots](/docs/concepts/storage/volume-snapshots/).
