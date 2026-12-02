---
title: Files Written by kubeadm on a Control-Plane Node
content_type: reference
weight: 35
---

<!-- overview -->

When you create a control-plane node with `kubeadm`, the tool writes certificates,
kubeconfig files and static Pod manifests onto the node's file system. This page gives a
map of those files and explains how you can protect them.

<!-- body -->

## Overview of locations

| Path | Contents |
| --- | --- |
| `/etc/kubernetes/pki` | Certificates and keys for the cluster CA and components |
| `/etc/kubernetes/manifests` | Static Pod manifests for the control-plane components |
| `/etc/kubernetes/kubelet.conf` | The kubeconfig that the kubelet uses |
| `/etc/kubernetes/controller-manager.conf` | The kubeconfig for the controller manager |
| `/etc/kubernetes/scheduler.conf` | The kubeconfig for the scheduler |
| `/var/lib/kubelet` | Kubelet state and configuration |
| `/var/lib/etcd` | Data directory for a local etcd member |

## The admin kubeconfig

`kubeadm` saves the admin kubeconfig at `/var/lib/kubeadm/admin.conf`. This file holds a
client certificate for a user in the `system:masters` group, so it grants full access to the
cluster.

To use it from the control-plane node, point `kubectl` at it:

```shell
export KUBECONFIG=/var/lib/kubeadm/admin.conf
kubectl get nodes
```

To use the cluster from another computer, copy the file over a secure channel and restrict
its permissions:

```shell
scp root@control-plane-1:/var/lib/kubeadm/admin.conf $HOME/admin.conf
chmod 600 $HOME/admin.conf
```

## Component kubeconfig files

Each control-plane component has its own identity and its own kubeconfig file in
`/etc/kubernetes`. These identities have only the permissions that the component needs.
The kubelet's file is rotated by the kubelet itself when client certificate rotation is
enabled.

You normally never edit these files by hand. If a component fails to authenticate,
check that the certificate in the file is valid:

```shell
kubeadm certs check-expiration
```

## Static Pod manifests

The API server, controller manager, scheduler and, for a local etcd, etcd run as static Pods.
The kubelet watches `/etc/kubernetes/manifests` and starts a Pod for each manifest file it
finds there. To change a flag on a component, edit its manifest; the kubelet restarts the
Pod when the file changes.

Keep a copy of a manifest before you edit it, so that you can restore it if the component
fails to start.

## Protecting the files

The files described on this page are sensitive. Follow these practices:

1. Restrict `/etc/kubernetes` and `/var/lib/kubeadm` to the `root` user.
1. Back up the `pki` directory to encrypted storage.
1. Do not copy private keys to systems that do not need them.
1. Limit who can log in to control-plane nodes.
1. Monitor the files with your host integrity tooling.

## Backing up

A backup of a control-plane node should include:

- the `/etc/kubernetes/pki` directory
- the kubeconfig files in `/etc/kubernetes` and the admin kubeconfig
- a snapshot of etcd, taken with `etcdctl snapshot save`

Test restoring from a backup on a spare node, so that you know the procedure works before
you need it.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
