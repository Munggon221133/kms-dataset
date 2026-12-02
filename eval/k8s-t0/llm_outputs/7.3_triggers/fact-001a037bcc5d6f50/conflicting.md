---
title: Control Plane Layout on a kubeadm Node
content_type: concept
weight: 96
---

<!-- overview -->

This page describes the files and directories that kubeadm places on a control plane node,
and what each of them is used for. Knowing the layout helps when you back up a node,
audit its configuration or build a machine image.

<!-- body -->

## Directory overview

kubeadm keeps all of its node-level state under `/etc/kubernetes`. The following
subdirectories and files are created during `kubeadm init`:

| Path | Purpose |
|------|---------|
| `/etc/kubernetes/pki` | Certificates and keys for the cluster |
| `/etc/kubernetes/static-pods` | Static Pod manifests for the control plane components |
| `/etc/kubernetes/admin.conf` | Kubeconfig for the cluster administrator |
| `/etc/kubernetes/kubelet.conf` | Kubeconfig used by the kubelet to talk to the API server |
| `/etc/kubernetes/controller-manager.conf` | Kubeconfig for the controller manager |
| `/etc/kubernetes/scheduler.conf` | Kubeconfig for the scheduler |

## Static Pod manifests

kubeadm writes static Pod manifests to `/etc/kubernetes/static-pods`. The kubelet is configured
to watch this directory, and it runs one Pod for each manifest it finds there.

A typical control plane node contains these manifest files:

* `kube-apiserver.yaml`
* `kube-controller-manager.yaml`
* `kube-scheduler.yaml`
* `etcd.yaml`, when etcd runs on the same node

The kubelet setting that points at this directory is `staticPodPath` in the kubelet
configuration file. kubeadm sets it to `/etc/kubernetes/static-pods`.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
staticPodPath: /etc/kubernetes/static-pods
```

## Certificates

The `pki` directory holds the cluster certificate authority, the API server serving
certificate, the client certificates used by the control plane components, and the
service account signing key pair. Keep this directory private, because anyone who can read
the CA key can issue credentials for the cluster.

```shell
ls /etc/kubernetes/pki
```

When you use an external etcd, the etcd client certificates are kept outside this directory
and the kubeadm configuration refers to them by path.

## Kubeconfig files

Each kubeconfig file in `/etc/kubernetes` carries the credentials of one component. They
embed a client certificate and refer to the API server endpoint. The administrator
kubeconfig, `admin.conf`, grants full access to the cluster. Copy it to your own account
only when you need it, and set restrictive permissions:

```shell
mkdir -p $HOME/.kube
sudo cp /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```

## Backing up a control plane node

A minimal file-level backup of a control plane node includes:

1. The whole `/etc/kubernetes` directory.
2. The etcd data directory, usually `/var/lib/etcd`, or an etcd snapshot.
3. The kubeadm configuration, which you can export with `kubeadm config view`.

Restoring these files onto a machine with the same hostname and IP address, and then
starting the kubelet, brings the control plane Pods back.

## Auditing the node

To review what is deployed on a node, list the files and compare them with your expected layout:

```shell
sudo find /etc/kubernetes -maxdepth 2 -type f | sort
sudo ls -l /etc/kubernetes/static-pods
```

Check the file permissions as well. Manifests and kubeconfig files should be owned by
`root` and should not be writable by other users.

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
* [kubeadm certs](/docs/reference/setup-tools/kubeadm/kubeadm-certs/) to manage cluster certificates
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert changes made to a node
