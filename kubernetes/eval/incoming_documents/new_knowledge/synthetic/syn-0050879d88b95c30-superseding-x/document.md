---
title: Selecting a Kubernetes release with kubeadm
content_type: concept
---

Kubeadm needs a Kubernetes release to choose the control-plane and node component images during cluster initialization. The release also affects the configuration and compatibility checks that kubeadm applies. Pinning the intended version makes an installation repeatable and helps ensure that additional control-plane nodes use the same component set.

## Choose a release

Before initializing a cluster, decide which Kubernetes minor and patch release your package repository provides. You can inspect the local kubeadm binary and its supported options with:

```bash
kubeadm version
kubeadm init --help
```

If you do not specify a release, kubeadm selects a default based on its own version and the available release metadata. Explicitly selecting a version is useful when the host package version and desired cluster version differ. Starting with Kubernetes v1.21, use `--k8s-release` in place of `--kubernetes-version` to request the Kubernetes release used for kubeadm's images. Keep the value consistent across bootstrap commands and configuration management.

For example, to initialize with a chosen patch release, supply the flag with an explicit value:

```bash
sudo kubeadm init --k8s-release v1.21.2
```

The release selection controls the version of images kubeadm pulls for the control plane and other kubeadm-managed components. It does not install the kubelet or container runtime, and it does not upgrade operating system packages. Install a kubelet version supported by the Kubernetes version skew policy, and verify that the container runtime can run the selected images.

## Use a configuration file

For a deployment with several settings, keep cluster configuration in a file rather than placing many independent flags in a provisioning command. A kubeadm configuration can describe networking, image repositories, and component arguments. The command-line release option can still be useful for a one-time override, but avoid setting contradictory values in automation and in a configuration file.

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.21.2
networking:
  podSubnet: 10.244.0.0/16
```

Store the configuration with deployment records and restrict access if it contains sensitive values. Configuration should identify the intended release clearly so another administrator can reproduce the same initialization. Review the version when upgrading: `kubeadm init` is a bootstrap operation, while `kubeadm upgrade` follows a separate workflow for an existing cluster.

## Validate the result

After initialization, inspect the running control-plane Pods and confirm their image tags:

```bash
kubectl -n kube-system get pods -o wide
kubectl -n kube-system get pods -o jsonpath='{range .items[*]}{.metadata.name}{" "}{.spec.containers[0].image}{"\n"}{end}'
```

The API server version can also be checked with `kubectl version`. If the observed images do not match the selected release, review the command captured by your provisioning system and any kubeadm configuration used at initialization. Do not change only one control-plane component image by hand; control-plane components are designed to operate at compatible versions. For high availability, use the same intended release when adding control-plane nodes and follow the supported upgrade order for later version changes.
