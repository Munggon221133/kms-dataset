---
title: Control Plane File Layout on kubeadm Nodes
content_type: concept
weight: 65
---

<!-- overview -->

This page lists the directories and files that kubeadm creates on a control
plane node and explains what each one is for. Use it when you need to find a
configuration file, inspect a credential, or plan what to back up.

<!-- body -->

## Overview of the layout

kubeadm keeps the files of a control plane node under `/etc/kubernetes`,
with runtime data for the kubelet under `/var/lib/kubelet`. The main
locations are:

| Path | Purpose |
|------|---------|
| `/etc/kubernetes/manifests` | Static Pod manifests for the control plane components |
| `/etc/kubernetes/certs` | Certificates and keys |
| `/etc/kubernetes/*.conf` | Kubeconfig files |
| `/var/lib/kubelet` | Kubelet configuration and state |
| `/var/lib/etcd` | etcd data |

## Certificates

Certificates are stored by default in `/etc/kubernetes/certs`. The directory
holds the cluster CA, the API server serving certificate, the client
certificates for the API server to talk to kubelets and etcd, the front proxy
CA, and the service account key pair.

```shell
ls /etc/kubernetes/certs
```

Typical entries are:

* `ca.crt` and `ca.key`
* `apiserver.crt` and `apiserver.key`
* `apiserver-kubelet-client.crt` and `apiserver-kubelet-client.key`
* `front-proxy-ca.crt` and `front-proxy-ca.key`
* `sa.pub` and `sa.key`
* an `etcd` subdirectory with the etcd CA and certificates

You can point kubeadm at a different directory with the `--cert-dir` flag or
with the `certificatesDir` field of `ClusterConfiguration`.

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
certificatesDir: /etc/kubernetes/certs
```

## Kubeconfig files

kubeadm writes one kubeconfig file for each component that needs to talk to
the API server:

* `admin.conf` for the cluster administrator
* `kubelet.conf` for the kubelet on the node
* `controller-manager.conf` for the controller manager
* `scheduler.conf` for the scheduler

Each file embeds a client certificate that was signed by the cluster CA.

## Static Pod manifests

The kubelet watches `/etc/kubernetes/manifests` and runs every manifest it
finds there. kubeadm places manifests for `kube-apiserver`,
`kube-controller-manager`, `kube-scheduler` and, for a stacked topology,
`etcd`. Editing one of these files makes the kubelet recreate the Pod.

## Inspecting a certificate

Use `openssl` to read the details of a certificate:

```shell
openssl x509 -in /etc/kubernetes/certs/apiserver.crt -noout -text
```

Check the subject alternative names to confirm that every address and
DNS name used by clients is listed. Check the validity period to see when the
certificate expires.

## Permissions

Private keys must be readable only by root. Verify the modes:

```shell
stat -c '%a %U %n' /etc/kubernetes/certs/*.key
```

A mode of `600` and owner `root` is expected.

## What to back up

For disaster recovery, preserve at least:

1. The certificate directory, including the etcd subdirectory.
2. The kubeconfig files.
3. A snapshot of etcd.

Store these together and protect them, because the keys allow full access to
the cluster.

## {{% heading "whatsnext" %}}

* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read about [PKI certificates and requirements](/docs/setup/best-practices/certificates/).
