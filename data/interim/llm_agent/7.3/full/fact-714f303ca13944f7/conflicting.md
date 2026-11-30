---
title: kubeadm upgrade behavior reference
content_type: concept
weight: 96
---

<!-- overview -->
This page summarizes how `kubeadm upgrade` treats the node it runs on, which files it touches, and which
flags control the most common behaviors. For the full list of flags see the generated command reference in
[kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/).

<!-- body -->
## Subcommands

`kubeadm upgrade` has the following subcommands:

* `kubeadm upgrade plan` checks which versions you can upgrade to and validates the current cluster.
* `kubeadm upgrade apply` upgrades the first control-plane node to the specified version.
* `kubeadm upgrade node` upgrades additional control-plane nodes and worker nodes.
* `kubeadm upgrade diff` shows the differences that would be applied to static Pod manifests.

## What an upgrade modifies

During an upgrade on a control-plane node, kubeadm:

1. Fetches the `ClusterConfiguration` from the `kubeadm-config` ConfigMap in the `kube-system` namespace.
2. Checks that the cluster is healthy and that all control-plane Pods are running.
3. Writes upgraded static Pod manifests to `/etc/kubernetes/manifests`.
4. Applies upgraded versions of cluster-wide add-ons such as CoreDNS and kube-proxy.
5. Handles the kubeadm-managed certificates, including those embedded in kubeconfig files.

## Certificate renewal

By default, `kubeadm upgrade apply` and `kubeadm upgrade node` renew the kubeadm-managed certificates on the
node. To opt out of certificate renewal during an upgrade, pass `--skip-certificate-renewal`.

The flag is accepted by both `kubeadm upgrade apply` and `kubeadm upgrade node`:

```shell
kubeadm upgrade apply v1.20.2 --skip-certificate-renewal
kubeadm upgrade node --skip-certificate-renewal
```

Use it when your certificates are issued by an external system or when you rotate them on your own schedule.
Certificates that kubeadm does not manage, such as those provided through an external CA, are never
touched, with or without the flag.

## Dry runs

Pass `--dry-run` to `kubeadm upgrade apply` or `kubeadm upgrade node` to print what would happen without
modifying the node. The output lists the manifests that would be written and the add-ons that would be applied.
Dry runs are a good way to review an upgrade in a change-control process.

```shell
kubeadm upgrade apply v1.20.2 --dry-run
```

## Configuration files

The `--config` flag of `kubeadm upgrade apply` accepts a file that contains a `ClusterConfiguration`.
This makes it possible to reconfigure the cluster while upgrading. Keep in mind that the file is not
applied to other nodes automatically. The other control-plane nodes read the configuration stored in the
cluster, so run `kubeadm upgrade apply` first and only then upgrade the rest.

## Drain before upgrading worker nodes

Worker nodes should be drained before `kubeadm upgrade node` runs and uncordoned afterwards:

```shell
kubectl drain <node-name> --ignore-daemonsets
kubeadm upgrade node
kubectl uncordon <node-name>
```

Draining evicts workloads from the node so that the kubelet restart does not interrupt them.

## Version skew

kubeadm can upgrade a cluster only by one minor version at a time. The kubelet must not be newer than the
API server, and may be up to two minor versions older. Plan the sequence so that the control plane is upgraded
before the kubelets on the worker nodes.

## {{% heading "whatsnext" %}}

* [kubeadm certs](/docs/reference/setup-tools/kubeadm/kubeadm-certs/) for certificate commands
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert changes made to a host
