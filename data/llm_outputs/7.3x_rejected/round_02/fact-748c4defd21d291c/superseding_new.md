---
title: Set image pull behavior for containers
content_type: concept
---

Kubernetes uses an image pull policy to decide whether a node should contact a registry before starting a container. The policy affects startup time, registry traffic, and which image bytes are used when a tag can move. Choose a policy that matches the release process and ensure that every node can reach the registry when a pull is required.

## Choose a pull policy

If `imagePullPolicy` is omitted and the image tag is `:latest` or omitted, Kubernetes v1.21 applies `IfNotPresent` instead of `Always`. This setting tells kubelet to use a local image when one is available and pull it only when the node does not already have it. For tags other than `:latest`, the usual default is also `IfNotPresent` unless the manifest specifies a policy.

A Pod can set the policy explicitly:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
spec:
  containers:
  - name: frontend
    image: nginx:1.21
    imagePullPolicy: IfNotPresent
```

`Always` asks the runtime to resolve the image reference from the registry when starting a container, while cached layers may still be reused. `Never` prevents kubelet from pulling and requires the image to exist locally. These settings are not equivalent to pinning content: a mutable tag can point to different image digests over time.

## Prefer immutable image references

For reproducible deployments, use a versioned tag that your release process does not overwrite, or pin the image by digest. A digest identifies specific image content even if a registry tag later moves. Set `imagePullPolicy` intentionally in the Pod template so the behavior is clear to reviewers and independent of defaulting rules.

Private registries require credentials in an `imagePullSecret` or an equivalent credential provider. The Secret must be available in the Pod's namespace. If a pull fails, inspect Pod events for authentication, DNS, network, or rate-limit errors. A local image on one node does not guarantee that another node can start the same Pod.

## Understand when defaults are applied

Kubernetes sets a default image pull policy when the Pod is created. Changing an image tag in a later update does not necessarily recalculate a policy already stored in the Pod specification. Inspect the live object rather than assuming that a manifest omission always reflects the current default.

If a workload needs to refresh a mutable image on every start, use an explicit policy and a controlled rollout. Avoid relying on `:latest` for production releases because it makes it harder to identify exactly which code is running. Registry availability and credentials remain necessary when a pull is required, and an admission controller can impose additional image policy across the cluster.
