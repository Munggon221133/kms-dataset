---
title: Diagnose Image Pull Problems
content_type: task
weight: 35
---

<!-- overview -->

This page shows how to find out why a container image cannot be pulled on a
node, and how to fix the most common causes. When a Pod has been assigned to
a node but its container does not start, the image is often the reason. The
techniques here go beyond checking the image name and help you separate
registry, credential and node-level problems.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a Pod whose container has not started, and access to its namespace.

<!-- steps -->

## Read the container status

Start with the detailed state of each container. The `reason` and `message`
fields tell you what the kubelet reported:

```shell
kubectl get pod my-pod -o jsonpath='{range .status.containerStatuses[*]}{.name}{"\t"}{.state}{"\n"}{end}'
```

The most common reasons are `ErrImagePull`, which means that a single pull
attempt failed, and `ImagePullBackOff`, which means that the kubelet is
waiting before it tries again. The wait grows with each failed attempt, up
to a limit of five minutes.

## Check the image reference

Print the exact image string that the Pod uses, because typing errors are
easy to miss in a long manifest:

```shell
kubectl get pod my-pod -o jsonpath='{.spec.containers[*].image}{"\n"}'
```

Pay attention to these details:

* The registry host and port, if the image is not on the default registry.
* The tag. A tag that was never pushed returns a "manifest unknown" message.
* Whether the image is referenced by digest. A digest never changes, so a
  digest that was deleted from the registry fails permanently.

## Understand the pull policy

The `imagePullPolicy` field decides when the kubelet contacts the registry:

| Value | Behavior |
|-------|----------|
| `Always` | Ask the registry every time a container starts. |
| `IfNotPresent` | Pull only when the image is absent from the node. |
| `Never` | Never pull; fail if the image is absent. |

If you do not set the field, Kubernetes uses `Always` for the `latest` tag
or for an image without a tag, and `IfNotPresent` otherwise. A Pod that
works on one node and fails on another often relies on an image that was
loaded by hand on the first node while the policy is `Never`.

## Provide registry credentials

Private registries require credentials. Create a Secret of type
`kubernetes.io/dockerconfigjson`:

```shell
kubectl create secret docker-registry regcred \
  --docker-server=registry.example.com \
  --docker-username=builder \
  --docker-password='<password>' \
  -n my-namespace
```

Then reference the Secret from the Pod:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: private-image-demo
spec:
  containers:
  - name: app
    image: registry.example.com/team/app:1.0
  imagePullSecrets:
  - name: regcred
```

The Secret must exist in the same namespace as the Pod. To avoid repeating
the field, you can attach the Secret to a ServiceAccount, and every Pod that
uses that account receives it.

## Test the pull from the node

If the Pod specification looks right, check whether the node itself can
reach the registry. Open a shell on the node and try a pull with the
container runtime's own tool, for example:

```shell
crictl pull registry.example.com/team/app:1.0
```

Failures at this step point to a problem outside Kubernetes:

* DNS resolution of the registry name does not work on the node.
* A firewall or proxy blocks outbound traffic to the registry.
* The registry certificate is signed by an authority that the node does not trust.
* The node has run out of disk space for image layers.

Check free space with `df -h` on the directory used by your runtime, and
look at the node's `DiskPressure` condition:

```shell
kubectl describe node my-node | grep -A 6 Conditions
```

## Look at rate limits

Some public registries limit the number of anonymous pulls from a single
address. When many nodes share one outbound address, pulls begin to fail
with "too many requests" messages. You can avoid the problem by
authenticating, by mirroring the images into a registry you control, or by
setting `imagePullPolicy: IfNotPresent` so that nodes reuse cached images.

## Clean up and retry

After you correct the cause, delete the Pod so that its controller creates a
fresh one, or wait for the next retry:

```shell
kubectl delete pod my-pod
kubectl get pods --watch
```

## {{% heading "whatsnext" %}}

* Read about [images](/docs/concepts/containers/images/).
* Learn how to [pull an image from a private registry](/docs/tasks/configure-pod-container/pull-image-private-registry/).
* See [Debug Pods and Replication Controllers](/docs/tasks/debug-application-cluster/debug-pod-replication-controller/).
