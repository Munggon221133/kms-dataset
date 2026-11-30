---
title: Organizing Certificates on a kubeadm Control Plane Node
content_type: task
weight: 71
---

<!-- overview -->
A kubeadm cluster stores certificates and keys in one directory on every control plane node. This page explains how that directory is laid out, how to set it up for a cluster, and how to keep it safe.

<!-- body -->
## {{% heading "prerequisites" %}}

You need shell access with administrative rights to a control plane node, or to a machine on which you plan to run `kubeadm init`.

## Choosing the directory

kubeadm keeps certificates in `/etc/kubernetes/pki` by default. The location of this directory is configurable using the `--pki-path` flag. When you use a configuration file instead of flags, set the `certificatesDir` field of the `ClusterConfiguration` to the same path.

For example, to place certificates under a dedicated mount:

```shell
sudo kubeadm init --pki-path=/mnt/secure/pki
```

Use the same value for every kubeadm command that reads certificates on that node, such as `kubeadm certs check-expiration` and `kubeadm certs renew`. If you pass different values, the commands look at different directories and report different results.

## Inspecting the directory

List the contents of the directory:

```shell
sudo ls -l /etc/kubernetes/pki
sudo ls -l /etc/kubernetes/pki/etcd
```

Typical files include:

| File | Purpose |
|------|---------|
| `ca.crt`, `ca.key` | Cluster certificate authority |
| `apiserver.crt`, `apiserver.key` | API server serving certificate |
| `apiserver-kubelet-client.crt`, `.key` | API server client certificate for kubelets |
| `front-proxy-ca.crt`, `.key` | CA for the front proxy |
| `sa.pub`, `sa.key` | Key pair used to sign service account tokens |
| `etcd/ca.crt`, `etcd/ca.key` | etcd certificate authority |

The files `sa.pub` and `sa.key` are a bare key pair rather than a certificate, so they are not listed in the output of `kubeadm certs check-expiration`.

## Providing your own certificates

By default, kubeadm generates every certificate that a cluster needs. To use your own, place the files in the certificate directory before you run `kubeadm init`. If a certificate and private key pair already exists, kubeadm does not overwrite it. A common case is to copy an existing CA into `ca.crt` and `ca.key` so that kubeadm signs the remaining certificates with it.

## Permissions

Private keys must be readable only by `root`. Check them with:

```shell
sudo find /etc/kubernetes/pki -name '*.key' -exec stat -c '%a %U %n' {} \;
```

Each line should show mode `600` and owner `root`. Certificates can use mode `644`, because they hold only public information.

## Backups

Archive the directory before operations that touch certificates, and keep the archive in encrypted storage:

```shell
sudo tar --preserve-permissions -czf pki-backup.tar.gz -C /etc/kubernetes pki
```

The archive contains the private key of the cluster CA. Anyone who holds that key can issue credentials that the cluster trusts, so restrict access to the archive and keep it off the node.

## Adding another control plane node

When you join a control plane node without the certificate upload mechanism, copy these files to the same relative paths on the joining node:

- `ca.crt` and `ca.key`
- `sa.pub` and `sa.key`
- `front-proxy-ca.crt` and `front-proxy-ca.key`
- `etcd/ca.crt` and `etcd/ca.key`, for a stacked etcd topology

Use a secure channel for the transfer. kubeadm generates the remaining certificates on the joining node and signs them with the CAs you copied.

## Checking a certificate

Before you place an externally issued certificate in the directory, inspect it:

```shell
openssl x509 -in apiserver.crt -noout -subject -issuer -dates -ext subjectAltName
```

Confirm that the subject alternative names include the address that clients use for the API server, and that the validity period matches what you expect.

## Good practice

- Plan a restart of the control plane Pods after you modify files, because static Pods read the files only at start-up.
- Keep backups on a different disk from the directory itself.
- Never copy `sa.key` to worker nodes.

## {{% heading "whatsnext" %}}

* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read about [PKI certificates and requirements](/docs/setup/best-practices/certificates/).
