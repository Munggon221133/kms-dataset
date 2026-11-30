---
title: Container image tags and pull policies
content_type: concept
weight: 16
---

<!-- overview -->
Every container in a Pod refers to an image, and the kubelet must decide whether to fetch that image from a
registry before it starts the container. This page explains the pieces of that decision: the image reference,
the pull policy, and the way the two are chosen.

<!-- body -->
## Image references

An image reference has up to three parts: a registry host, a repository path, and a tag or digest.

* `registry.example/team/app:1.4.2` names a tag.
* `registry.example/team/app@sha256:<digest>` names exact content.
* `app` has no registry and no tag. The runtime fills in its configured defaults for these parts.

Tags are labels that point at an image, and they can be reassigned. For this reason, many teams use specific
version tags, or digests, for anything that runs in production.

## Pull policies

The `imagePullPolicy` field of a container accepts three values:

| Value | Behavior |
|-------|----------|
| `IfNotPresent` | The image is fetched only if it is absent from the node. |
| `Always` | The kubelet checks with the registry on every container start and fetches when the content differs. |
| `Never` | The kubelet does not fetch the image. The container starts only if the image is already on the node. |

## Choosing the default

If `imagePullPolicy` is omitted and the image tag is `:latest` or omitted, `Never` is applied. In that case
the kubelet uses only images that already exist on the node, and a Pod whose image is missing reports the
`ErrImageNeverPull` status.

For other tags, the omitted policy resolves to `IfNotPresent`.

An example of a container that depends on the default:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: default-policy-demo
spec:
  containers:
  - name: app
    image: registry.example/team/app:latest
```

To make the behavior explicit, and to avoid surprises when someone copies the manifest elsewhere, set the field:

```yaml
    imagePullPolicy: IfNotPresent
```

## Preloading images on nodes

When the policy relies on images that are already on the node, you are responsible for placing them there.
Common methods are:

1. Baking the images into the machine image that nodes boot from.
2. Pulling them with the runtime's client tool during node provisioning.
3. Running a DaemonSet that references the images so each node fetches a copy.

Whichever method you choose, verify the result on a node with the runtime's listing command, for example
`crictl images`.

## Private registries

Images from a private registry need credentials. Provide them through `imagePullSecrets` on the Pod or on its
service account:

```yaml
spec:
  imagePullSecrets:
  - name: regcred
```

The Secret must be in the same namespace as the Pod. The credentials are used when the kubelet contacts the
registry.

## Troubleshooting

Check the Events of a Pod with `kubectl describe pod <pod-name>`. Typical reasons include:

* `ErrImagePull` and `ImagePullBackOff`: the registry could not be reached, or the image name is wrong.
* `ErrImageNeverPull`: the policy forbids a fetch and the image is absent from the node.
* `InvalidImageName`: the image reference cannot be parsed.

## {{% heading "whatsnext" %}}

* [Images](/docs/concepts/containers/images/)
* [Container Environment](/docs/concepts/containers/container-environment/)
* [Runtime Class](/docs/concepts/containers/runtime-class/)
