---
title: Sharing Control Plane Certificates Between Nodes
content_type: concept
weight: 65
---

<!-- overview -->

A highly available kubeadm cluster has several control plane nodes that must
share a common set of certificates and keys. This page describes how that
sharing works, how the certificate key protects the data in transit, and how to
choose between automatic and manual distribution.

<!-- body -->

## What has to be shared

All control plane nodes of a cluster use the same cluster CA, the same
front-proxy CA, the same service account key pair and the same etcd CA (when
etcd runs on the control plane nodes). The first control plane node creates
these files. Every additional control plane node needs copies of them before it
can join.

## Automatic distribution

kubeadm can store the shared files in the cluster, so that you do not need to
copy them by hand. The files are placed in a Secret named `kubeadm-certs` in the
`kube-system` namespace. Joining nodes download the Secret and write the files
to their own `/etc/kubernetes/pki` directory.

The contents of the Secret are encrypted with a key that is not stored in the
cluster. This protects the private keys from anyone who can read Secrets in the
`kube-system` namespace but does not hold the key.

## The certificate key

The key that protects the uploaded data is a 32-byte value, written as 64
hexadecimal characters. You can let kubeadm generate it, or you can create it
yourself:

```shell
kubeadm certs certificate-key
```

To use a key that you generated, pass it to `kubeadm init` with
`--certificate-key`. Each node that joins as a control plane node presents the
same value to decrypt the data:

```shell
sudo kubeadm join LOAD_BALANCER_DNS:LOAD_BALANCER_PORT \
  --token <token> \
  --discovery-token-ca-cert-hash sha256:<hash> \
  --control-plane \
  --certificate-key <key>
```

Treat the key like a password. Do not place it in shell history on shared
machines, in logs, or in a repository.

## Lifetime of the uploaded data

The `kubeadm-certs` Secret exists for a limited time and is removed by kubeadm
when it expires. If a node needs to join after that, upload the certificates
again and obtain a fresh key. Keeping the window short limits how long the
encrypted private keys sit in the cluster.

After all control plane nodes have joined, you can delete the Secret yourself:

```shell
kubectl -n kube-system delete secret kubeadm-certs
```

Confirm that it is gone with `kubectl -n kube-system get secrets`.

## Manual distribution

If you do not want to store the certificates in the cluster, you can copy the
files yourself. Copy only the files that must be shared and keep their
relative paths:

```shell
scp /etc/kubernetes/pki/ca.crt     control-plane-2:/etc/kubernetes/pki/
scp /etc/kubernetes/pki/ca.key     control-plane-2:/etc/kubernetes/pki/
scp /etc/kubernetes/pki/sa.pub     control-plane-2:/etc/kubernetes/pki/
scp /etc/kubernetes/pki/sa.key     control-plane-2:/etc/kubernetes/pki/
```

Manual copying suits environments where policy forbids storing key material in
the cluster, even in encrypted form. It requires care: wrong file modes or a
missing file cause the join to fail with a certificate error.

## Choosing an approach

| Aspect | Automatic | Manual |
|--------|-----------|--------|
| Effort | Low | Higher |
| Key material stored in the cluster | Yes, encrypted | No |
| Suited to scripted setups | Yes | Needs copy tooling |

## {{% heading "whatsnext" %}}

* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).
* Read [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
