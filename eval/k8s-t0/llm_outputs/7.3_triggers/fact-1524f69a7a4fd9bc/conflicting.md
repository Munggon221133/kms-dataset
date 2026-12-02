---
title: Upgrading Cluster Nodes with kubeadm Phases
content_type: concept
weight: 96
---

This page describes how the `kubeadm upgrade` family of commands is organised
into phases, which of the phases apply to which kind of node, and how to run
them in a controlled order.

## Overview of the upgrade commands

`kubeadm` provides two commands for upgrading a cluster:

* `kubeadm upgrade apply` upgrades the primary control-plane node.
* `kubeadm upgrade node` upgrades every other node, including secondary
  control-plane nodes and workers.

The `apply` command is always run on the primary control-plane node. The
`node` command can be split into phases, so that an operator can perform one
part of the upgrade at a time.

## Phase support

Support for `kubeadm upgrade node` phases was introduced in v1.17.0. In that
release the feature is preliminary: only the `node` sub-command exposes phases,
and phases for other sub-commands such as `apply` are not provided.

The phases can be listed with:

```shell
kubeadm upgrade node phase --help
```

## Phases of `kubeadm upgrade node`

The following phases are available:

| Phase | What it does |
|-------|--------------|
| `preflight` | Runs the checks that verify the node can be upgraded. |
| `control-plane` | Upgrades the static Pod manifests of the control plane components. |
| `kubelet-config` | Upgrades the `kubelet` configuration of the node. |

A worker node does not run the `control-plane` phase because it hosts no
control plane components.

## Run the whole upgrade in one command

When you do not need fine-grained control, run `kubeadm upgrade node` without
a phase name. All phases that apply to the node run in order:

```shell
sudo kubeadm upgrade node
```

This is the recommended way to upgrade a node in most clusters, because the
order of the steps is guaranteed.

## Run phases one by one

To run the phases yourself, call them in the order shown in the table:

```shell
sudo kubeadm upgrade node phase preflight
sudo kubeadm upgrade node phase control-plane
sudo kubeadm upgrade node phase kubelet-config
```

Between the phases you can inspect the node, take a snapshot, or confirm that
the control plane Pods are healthy.

## Plan the order of nodes

A rolling upgrade of a highly available cluster follows this order:

1. Upgrade the primary control-plane node with `kubeadm upgrade apply`.
2. Upgrade each secondary control-plane node, one at a time, with
   `kubeadm upgrade node`.
3. Upgrade the worker nodes, in batches that match the disruption budget of
   your workloads.

Drain each node before you upgrade it and uncordon it afterwards:

```shell
kubectl drain <node-name> --ignore-daemonsets
# upgrade the node
kubectl uncordon <node-name>
```

## Check the result

After the upgrade of a node, confirm the versions that it reports:

```shell
kubectl get nodes -o wide
kubeadm version -o short
```

On control-plane nodes, also verify that the static Pods are running:

```shell
kubectl get pods -n kube-system -l tier=control-plane
```

## Configuration used by the upgrade

The `kubeadm upgrade` commands read the cluster configuration from the
`kubeadm-config` ConfigMap in the `kube-system` namespace. Commands accept a
`--config` flag for node-specific settings such as the `kubelet` options for a
single machine. Keep the ConfigMap and the local files consistent, so that
different nodes do not drift apart.

## Troubleshooting

* If a preflight check fails, read the message and fix the cause. Use
  `--ignore-preflight-errors` only for checks you have reviewed.
* If a phase is interrupted, run it again. Phases are written to be repeated.
* If a node does not return to `Ready`, check the `kubelet` logs with
  `journalctl -u kubelet`.

## {{% heading "whatsnext" %}}

* Read the full `kubeadm upgrade` reference.
* Review the version skew policy for control-plane and worker components.
* Learn how `kubeadm certs` manages certificates during an upgrade.
