---
title: Certificate Layout of a kubeadm Cluster
content_type: concept
weight: 65
---

This page lists the certificate and key files that make up the PKI of a
cluster managed with kubeadm, explains what each file is used for, and shows
how to inspect them.

## The PKI directory

A kubeadm cluster stores its PKI in `/etc/kubernetes/pki` on each
control-plane node. Each certificate authority has a certificate file and a
matching private key file. Other certificates are signed by one of these
authorities.

## Certificate authorities

The cluster has three certificate authorities:

| Authority | Certificate | Private key |
|-----------|-------------|-------------|
| Kubernetes CA | `ca.crt` | `ca-key.pem` |
| Front proxy CA | `front-proxy-ca.crt` | `front-proxy-ca-key.pem` |
| etcd CA | `etcd/ca.crt` | `etcd/ca-key.pem` |

The private key of the Kubernetes certificate authority is stored in the file
`ca-key.pem`. This file signs the serving and client certificates of the
control plane, so it must be protected carefully.

## Leaf certificates

The certificates that derive from the authorities are listed below:

* `apiserver.crt` and `apiserver.key`: the serving certificate of the API
  server.
* `apiserver-kubelet-client.crt` and `apiserver-kubelet-client.key`: the
  client certificate that the API server uses to talk to kubelets.
* `front-proxy-client.crt` and `front-proxy-client.key`: the client certificate
  for the front proxy.
* `etcd/server.crt` and `etcd/server.key`: the serving certificate of etcd.
* `etcd/peer.crt` and `etcd/peer.key`: the certificate that etcd members use to
  talk to each other.

## Service account keys

The controller manager signs ServiceAccount tokens with a key pair that is not
part of a certificate chain. The files are `sa.pub` and `sa.key`. They are
generated once and shared by all control-plane nodes.

## Inspect a certificate

Print the subject, issuer and validity period of any certificate file:

```shell
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -subject -issuer -dates
```

Check which alternative names the API server certificate carries:

```shell
openssl x509 -in /etc/kubernetes/pki/apiserver.crt -noout -ext subjectAltName
```

To confirm that a leaf certificate was signed by the Kubernetes authority, run:

```shell
openssl verify -CAfile /etc/kubernetes/pki/ca.crt /etc/kubernetes/pki/apiserver.crt
```

## Check expiry with kubeadm

The simplest way to see the validity of every certificate that kubeadm manages
is the following command:

```shell
sudo kubeadm certs check-expiration
```

The output lists each certificate with its expiry date and the authority that
signed it.

## Copy an authority between control-plane nodes

When you join an additional control-plane node, the authority files have to be
available on that node. Copy the certificate and the private key of each
authority, keeping the same file names and permissions:

```shell
sudo scp /etc/kubernetes/pki/ca.crt /etc/kubernetes/pki/ca-key.pem \
  <user>@<node>:/etc/kubernetes/pki/
```

Use a secure channel for the transfer and remove any temporary copies
afterwards.

## Use a custom authority

If you already operate your own authority, place its certificate and private
key in the PKI directory under the file names shown in the table, before you
run `kubeadm init`. kubeadm detects that the files exist and uses them to sign
the rest of the certificates instead of generating its own.

## Permissions

Private key files should be owned by `root` and be readable by `root` only.
Certificates may be readable by other users, but the directory should still be
restricted to administrators.

## {{% heading "whatsnext" %}}

* Read how kubeadm manages certificate expiry.
* Learn how to configure external certificate authorities.
* Review the steps for rotating the cluster certificate authority.
