---
title: Choosing Images and Registries in kubeadm
content_type: concept
weight: 93
---

<!-- overview -->

kubeadm decides which container images to run for the control plane and for the add-ons.
This page describes the options that influence this choice, and how to prepare images for
environments with restricted network access.

<!-- body -->

## What determines the images

Three settings control the images kubeadm uses:

1. The Kubernetes version, which sets the tag of the control plane images.
2. The image repository, which sets the registry and path the images are pulled from.
3. Per-component overrides for etcd and CoreDNS, which let you select their repository and tag separately.

The `--k8s-release` flag sets the Kubernetes version used by kubeadm. The same value can be given
in the configuration file as the `kubernetesVersion` field of the `ClusterConfiguration`.

```shell
kubeadm init --k8s-release v1.20.2
```

The version determines the tags of the API server, controller manager, scheduler and kube-proxy
images, and it selects the matching etcd and CoreDNS versions when you do not override them.

## Setting the image repository

By default, kubeadm pulls from the community registry. If your nodes cannot reach it, set
`imageRepository` to a registry that you operate:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.20.2
imageRepository: registry.example.internal/k8s
```

kubeadm builds each image reference from the repository, the component name and the tag.
For example, the API server image becomes
`registry.example.internal/k8s/kube-apiserver:v1.20.2`.

## Overriding etcd and CoreDNS

The add-ons often follow their own release cycle, so the configuration allows separate settings:

```yaml
etcd:
  local:
    imageRepository: registry.example.internal/etcd
    imageTag: 3.4.13-0
dns:
  type: CoreDNS
  imageRepository: registry.example.internal/coredns
  imageTag: 1.7.0
```

When you set these fields, they take precedence over the repository and tag derived
from the general settings for that one component.

## Preparing images in advance

List the images for a given release, and pull them on every node, or copy them into your
mirror:

```shell
kubeadm config images list --k8s-release v1.20.2
kubeadm config images pull --k8s-release v1.20.2
```

The `list` command prints one image reference per line, which makes it easy to feed into a
script that mirrors the images:

```shell
kubeadm config images list --k8s-release v1.20.2 | while read image; do
  echo "mirror ${image}"
done
```

## Pulling the images on every node

All control plane nodes need the images before `kubeadm init` or `kubeadm join --control-plane`
can finish its work. Worker nodes need the kube-proxy image and the images of any
add-on Pods that run there. Pre-pulling reduces the time that a join takes, and it avoids
failures caused by a slow or unreachable registry.

## Verifying what is running

After the cluster is up, list the images used by system Pods:

```shell
kubectl -n kube-system get pods \
  -o jsonpath='{range .items[*]}{.spec.containers[*].image}{"\n"}{end}' | sort -u
```

Compare the output with the list that kubeadm printed earlier.

## Common problems

* **ImagePullBackOff on a control plane Pod.** The registry is not reachable from the node,
  or the tag is missing from your mirror.
* **Mixed registries.** Only some components point at the private registry. Check the per-component
  overrides in the configuration file.
* **Unexpected tag.** The `kubernetesVersion` field and a command-line flag disagree. Keep the version in one place.

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) to work with kubeadm configuration
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
