---
title: Image pull behavior in practice
content_type: concept
weight: 15
---

<!-- overview -->
This page describes how image pull behavior shows up in running clusters: when the pull policy is decided,
how to inspect it, and how it interacts with image digests and rollouts. It complements
[Images](/docs/concepts/containers/images/) and
[Configuration Best Practices](/docs/concepts/configuration/overview/).

<!-- body -->
## The policy is stored on the object

When you create a Pod without an `imagePullPolicy`, the API server fills in a value before it persists the
object. The policy is therefore a concrete field on each container, not a rule that the kubelet evaluates
later. You can read the stored value:

```shell
kubectl get pod <pod-name> -o jsonpath='{.spec.containers[*].imagePullPolicy}'
```

For a Pod with `:latest` or no tag and no explicit policy, the output is `Always`, matching the rule
stated in the configuration guidance.

Because the value is stored at creation, editing the image tag in a controller's Pod template later does not
rewrite the policy of Pods that already exist. The new Pods created from the edited template are defaulted again,
based on the template they come from.

## The pull policy of an existing Pod cannot be edited

Most fields of a container in a running Pod, including `imagePullPolicy`, are immutable. Only a few fields, such
as the image, can be patched in place. To change the policy, edit the Pod template of the owning Deployment,
StatefulSet or DaemonSet and let the controller replace the Pods.

```shell
kubectl patch deployment my-app --type=json \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/imagePullPolicy","value":"IfNotPresent"}]'
```

## Interaction with digests

An image reference can contain a digest, for example `registry.example/app@sha256:<digest>`. A digest names
exactly one image content, so a node that already holds that digest has nothing further to fetch. When you
reference images by digest, the policy matters only for the first use of an image on a node, and also for
the credential check described below.

Pinning by digest is a convenient way to make rollouts reproducible. A tag can be moved to point at other
content, but a digest cannot.

## Credentials and cached images

An image that is already present on a node can be started by any Pod scheduled there when the policy lets it
skip the pull, even if the Pod has no credentials for the registry. Where this matters for multi-tenant
clusters, use a policy that always contacts the registry, or enable the admission controller that sets the
policy to `Always` for every Pod.

## Observing pull activity

The kubelet reports pull activity as events on the Pod:

```shell
kubectl describe pod <pod-name>
```

Look for the following reasons in the Events section:

* `Pulling`: the kubelet started to fetch the image.
* `Pulled`: the fetch finished. The message includes the time it took.
* `Pulled` with a message that the image is already present on the machine: the kubelet skipped the fetch.
* `Failed` or `ErrImagePull`: the fetch did not succeed. Check the image name, the registry address and the
  credentials.

Repeated failures move the Pod into the `ImagePullBackOff` state, in which the kubelet waits for longer
intervals between attempts.

## Planning for slow pulls

Large images and busy registries can delay Pod start-up. Some practices that help:

* Keep images small by using minimal base images and multi-stage builds.
* Place a registry mirror close to your nodes.
* Use a DaemonSet that pre-pulls large images on every node before a rollout begins.
* Set a generous `progressDeadlineSeconds` on Deployments that use large images, so that a slow pull is not
  mistaken for a failed rollout.

## {{% heading "whatsnext" %}}

* [Images](/docs/concepts/containers/images/)
* [Container Lifecycle Hooks](/docs/concepts/containers/container-lifecycle-hooks/)
* [Configuration Best Practices](/docs/concepts/configuration/overview/)
