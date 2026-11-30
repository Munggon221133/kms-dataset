---
title: Working with Control Plane Images in kubeadm
content_type: concept
weight: 46
---

<!-- overview -->

A kubeadm cluster runs its control plane components as containers. This page explains
where those images come from, how kubeadm names them, and how you can inspect or
influence the process.

<!-- body -->

## The control plane images

`kubeadm init` creates static Pod manifests for the API server, the controller manager,
the scheduler, and etcd. Each manifest refers to a container image. kubeadm also needs
the `pause` image, the proxy image, and the image for the DNS add-on.

By default, kubeadm pulls images from `docker.io/kubernetes`. The image reference is
built from the repository, the component name, and a version tag. For example, the
etcd image takes this form:

```
docker.io/kubernetes/etcd:<tag>
```

The repository is a property of the cluster configuration, so every component uses the
same repository unless you override a specific one.

## Inspect what kubeadm will use

Print the full list of image references before you run `kubeadm init`:

```shell
kubeadm config images list
```

The command prints one reference per line. To check a particular version, pass it on the
command line:

```shell
kubeadm config images list --kubernetes-version v1.20.0
```

You can run the command on a machine that does not belong to the cluster, which makes it
convenient for planning.

## Pull images ahead of time

The `pull` subcommand downloads every image in the list:

```shell
kubeadm config images pull
```

Running it on each control plane node before `kubeadm init` reduces the time spent in
the init phase and shows connectivity problems early.

## Choose a different repository

The `ClusterConfiguration` kind in a kubeadm configuration file has an `imageRepository`
field. Set it to use a mirror or an internal registry:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
imageRepository: registry.internal.example/kubernetes
```

Pass the file with `--config` to both `kubeadm config images pull` and `kubeadm init`,
so that the two commands agree about where images live.

You can also adjust the image of single components. The `etcd` and `dns` sections accept
an `imageRepository` and an `imageTag` of their own. This is useful when you want to run
a patched build of one component and keep the rest unchanged.

## CI builds

When you request a version label that refers to a continuous integration build, kubeadm
uses a repository intended for such builds. Pods created from those images are meant for
testing, and you should not use them for production clusters.

## Image architectures

The control plane images are published for several CPU architectures, including
`amd64`, `arm`, `arm64`, `ppc64le`, and `s390x`. Container runtimes select the matching
variant for the node, so the same configuration file works on mixed-architecture
clusters.

## Troubleshooting image pulls

If `kubeadm init` stops at the control plane start-up step, the cause is often an image
that could not be pulled. Check these points:

* The node can resolve and reach the registry host.
* Any proxy settings are present in the environment of the container runtime, not only
  in your shell.
* The tag exists in the repository you configured.
* The node has enough disk space for the images.

The kubelet logs and the output of your container runtime list the exact reference
that failed.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* See the [kubeadm implementation details](/docs/reference/setup-tools/kubeadm/implementation-details/).
