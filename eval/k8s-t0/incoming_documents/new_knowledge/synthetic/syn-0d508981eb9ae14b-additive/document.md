---
title: Resizing Claims and Admission Control in Practice
content_type: concept
weight: 35
---

<!-- overview -->

This page describes how a request to resize a `PersistentVolumeClaim` (PVC) is checked by
the API server, which errors you may see, and how to verify the outcome of a resize.
It complements the reference description of the
[admission controllers](/docs/reference/access-authn-authz/admission-controllers/).

<!-- body -->

## What happens to a resize request

A resize is an update to `.spec.resources.requests.storage` of an existing PVC. The request
passes through the normal API server chain:

1. Authentication and authorization check that the caller may update the claim.
2. Mutating and validating admission controllers inspect the update. The
   `PersistentVolumeClaimResize` controller rejects the update if the claim's
   `StorageClass` does not permit expansion. A claim can only be expanded if its storage class's
   `allowVolumeExpansion` field is set to true.
3. The updated object is stored in etcd, and the volume controllers start the expansion.

Because the check happens at admission time, a refused resize fails immediately. You do not
need to wait for a controller to report a problem.

## Recognise a refused request

If the request is refused, `kubectl` reports an error from the API server. A typical message
reads:

```
persistentvolumeclaims "data-claim" is forbidden: only dynamically provisioned pvc can be resized and the storageclass that provisions the pvc must support resize
```

Two situations produce this message:

* The claim was bound to a volume that an administrator created by hand. Only dynamically
  provisioned claims can be resized.
* The storage class of the claim does not permit expansion.

To find out which case applies, look at the storage class named by the claim:

```shell
kubectl get pvc data-claim -o jsonpath='{.spec.storageClassName}{"\n"}'
kubectl get storageclass my-class -o jsonpath='{.allowVolumeExpansion}{"\n"}'
```

## Resizing in two phases

For many volume plugins, expansion has two phases.

1. The storage backend grows the volume.
2. The file system on the volume grows, which can require that a Pod uses the volume.

While the second phase is outstanding, the claim shows a condition named
`FileSystemResizePending`. Check it with:

```shell
kubectl get pvc data-claim -o jsonpath='{.status.conditions}{"\n"}'
```

Restarting the Pod that uses the claim lets the kubelet finish the file system change on
the node.

## Verify the result

After a resize, compare the requested size with the capacity that the claim reports:

```shell
kubectl get pvc data-claim -o custom-columns=NAME:.metadata.name,REQUEST:.spec.resources.requests.storage,CAPACITY:.status.capacity.storage
```

When `CAPACITY` equals `REQUEST`, the expansion has finished. Inside the Pod, run `df -h` on the
mount path to confirm that the file system sees the larger size.

## Shrinking is not possible

You can request a larger size, but you cannot request a smaller one. An update that lowers
`.spec.resources.requests.storage` is rejected by validation. Plan sizes with growth in mind,
and take a backup before an expansion of a volume that holds important data.

## Good practice

* Grant permission to update PVCs only to the users who need it, since a resize consumes
  storage capacity and can cost money on cloud providers.
* Use resource quotas on `requests.storage` so that a resize cannot exceed the limit set for
  a namespace.
* Test the resize path in a non-production namespace before you rely on it, because behaviour
  differs between volume plugins.
* Keep an eye on events in the namespace while a resize is in progress:

```shell
kubectl get events --field-selector involvedObject.name=data-claim
```

## {{% heading "whatsnext" %}}

* Read about [PersistentVolumeClaims](/docs/concepts/storage/persistent-volumes/#persistentvolumeclaims)
* Read about [StorageClasses](/docs/concepts/storage/storage-classes/)
* Read about [resource quotas](/docs/concepts/policy/resource-quotas/)
