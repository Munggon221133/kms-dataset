---
title: Pinning and Checking Versions with kubeadm
content_type: concept
weight: 94
---

<!-- overview -->

A kubeadm cluster is made of several pieces that each have a version: the kubeadm binary, the
kubelet, the control plane images and the cluster configuration. This page explains how these
versions relate, how to pin the control plane version when you bootstrap a cluster, and how to check
the result afterwards.

<!-- body -->

## Versions that matter

* **kubeadm**: the tool you run. Its version decides which control plane version it deploys by default.
* **Control plane images**: the API server, controller manager, scheduler and kube-proxy images.
* **etcd and CoreDNS**: add-on images with their own version numbers, chosen by kubeadm to match the control plane.
* **kubelet and kubectl**: installed from packages, not by kubeadm.

By default, kubeadm deploys a control plane whose version equals its own. You can choose another
version with the `--kubernetes-version` flag of `kubeadm init`, or with the `kubernetesVersion` field of the
`ClusterConfiguration`. The version you choose must not be newer than kubeadm itself.

## Accepted version formats

The flag and the configuration field accept more than an exact release number. These forms are valid:

| Value | Meaning |
|-------|---------|
| `v1.20.2` | An exact release |
| `stable` | The latest stable release |
| `stable-1.20` | The latest patch release of the 1.20 minor version |
| `latest` | The latest release, including pre-releases |
| `ci/latest` | The latest build from the continuous integration system |

The labels that look up a release, such as `stable`, require network access to a release server.
In an environment with no internet access, use an exact version, because kubeadm then does not
have to download a label file.

## Example: pin the control plane to a patch release

```shell
kubeadm init --kubernetes-version v1.20.2 --pod-network-cidr 10.244.0.0/16
```

The same can be done in a configuration file, which is easier to keep in version control:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.20.2
networking:
  podSubnet: 10.244.0.0/16
```

```shell
kubeadm init --config kubeadm-config.yaml
```

## Listing the images before you init

Run the `images list` subcommand with the same version, and you see exactly which images kubeadm
will use. Pull them ahead of time to speed up the bootstrap, or to copy them into an air-gapped registry:

```shell
kubeadm config images list --kubernetes-version v1.20.2
kubeadm config images pull --kubernetes-version v1.20.2
```

This is useful when you mirror images to a private registry and set `imageRepository` in the
configuration, because you can compare the list with what is present in your mirror.

## Checking versions after bootstrap

After the cluster is running, confirm what was deployed:

```shell
kubeadm version -o short
kubectl version --short
kubectl -n kube-system get pods -o jsonpath='{range .items[*]}{.metadata.name}{"\t"}{.spec.containers[0].image}{"\n"}{end}'
```

The last command prints the image reference of each system Pod, so you can compare it with the
version you asked for.

## Version skew rules

Keep these limits in mind when you choose versions:

* The kubelet must not be newer than the API server, and it may be up to two minor versions older.
* `kubectl` may differ from the API server by one minor version in either direction.
* All control plane components on one cluster should run the same minor version,
  except during an upgrade.

## Common problems

* **kubeadm refuses the version.** The requested control plane version is newer than the kubeadm
  binary. Install a matching kubeadm first.
* **A label such as `stable` fails to resolve.** The release server cannot be reached. Pass an
  exact version instead.
* **Images differ from the expected tag.** A configuration file and a command-line flag were both
  given. Check which one takes effect for your kubeadm release, and keep only one of them.

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to move a cluster to a newer version
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) to work with kubeadm configuration
