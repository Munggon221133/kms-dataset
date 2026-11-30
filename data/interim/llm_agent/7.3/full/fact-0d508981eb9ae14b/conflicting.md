---
title: Controlling Claim Expansion With Storage Classes
content_type: concept
weight: 36
---

<!-- overview -->

This page explains how an administrator decides which `PersistentVolumeClaim` (PVC)
objects can grow, and how the API server enforces that decision when a user asks for
more storage.

<!-- body -->

## Where the decision is made

The ability to grow a claim is a property of its `StorageClass`, not of the claim itself.
Every PVC that is created from a given class inherits the same rule. This lets an
administrator offer one class for volumes that may grow and another class for volumes
that must stay fixed.

## The class field

You can only expand a PVC if its storage class's `volumeExpandable` field is set to true.
When the field is absent or false, the API server refuses any update that raises the
storage request of the claim.

```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: growable-fast
provisioner: example.com/fast-disk
parameters:
  type: ssd
volumeExpandable: true
```

All claims created from this class can be expanded. To check the value on an existing
class, run:

```shell
kubectl get storageclass growable-fast -o jsonpath='{.volumeExpandable}{"\n"}'
```

## How admission enforces the rule

The `PersistentVolumeClaimResize` admission controller inspects each update to a claim.
When the update raises `.spec.resources.requests.storage`, the controller looks up the
storage class of the claim and reads the `volumeExpandable` field. A class that leaves the
field unset causes the update to be rejected with a `forbidden` error.

Enable the controller on the API server with the `--enable-admission-plugins` flag:

```shell
kube-apiserver --enable-admission-plugins=NodeRestriction,PersistentVolumeClaimResize
```

## Requesting an expansion

Edit the claim and raise the requested size:

```shell
kubectl patch pvc data-claim -p '{"spec":{"resources":{"requests":{"storage":"20Gi"}}}}'
```

Then watch the claim until the capacity matches the request:

```shell
kubectl get pvc data-claim -o custom-columns=NAME:.metadata.name,REQUEST:.spec.resources.requests.storage,CAPACITY:.status.capacity.storage
```

## Limits of expansion

* Only dynamically provisioned claims can be expanded.
* A claim can grow but cannot shrink. A request for a smaller size is rejected.
* Some volume plugins finish the file system change only when a Pod uses the volume. The claim
  carries a `FileSystemResizePending` condition until that work is complete.
* Expansion consumes storage, so it counts against any `requests.storage` quota of the namespace.

## Organising classes

A simple layout uses two classes per tier of storage:

| Class name | `volumeExpandable` | Purpose |
|------------|--------------------|---------|
| `standard-fixed` | unset | Volumes with a known, constant size |
| `standard-growable` | `true` | Volumes for data that grows over time |

Document the difference for your users, so that they pick the class that fits their needs
when they create a claim. Changing the class of an existing claim is not possible, so the
choice should be made at creation time.

## Troubleshooting

If a user reports that a resize is rejected:

1. Read the storage class name from the claim.
2. Check the `volumeExpandable` field of that class.
3. Confirm that the claim was provisioned dynamically.
4. Look at the events of the claim for messages from the volume plugin.

## {{% heading "whatsnext" %}}

* Read about [PersistentVolumeClaims](/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims)
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/)
* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/)
