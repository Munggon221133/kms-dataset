---
title: Planning and Protecting a kubeadm PKI Directory
content_type: task
weight: 70
---

<!-- overview -->
A kubeadm cluster keeps its certificates and keys in a single directory on each control plane node. This page describes how to inspect that directory, set safe permissions on it, back it up and move it between nodes. It complements the pages on certificate management and renewal.

<!-- body -->
## {{% heading "prerequisites" %}}

You need shell access with administrative rights to a control plane node of a cluster created with kubeadm. The examples use the default location, `/etc/kubernetes/pki`. If you chose a different location with the `--cert-dir` flag, use that path instead.

## Inspect the directory layout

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

The files `sa.pub` and `sa.key` are not certificates. They are a bare key pair, and they have no expiry date. Do not look for them in the output of `kubeadm certs check-expiration`.

## Check ownership and permissions

Private keys must be readable only by the account that runs the control plane components, which for a kubeadm cluster is `root`. Verify the mode of each key:

```shell
sudo find /etc/kubernetes/pki -name '*.key' -exec stat -c '%a %U %n' {} \;
```

Each line should show mode `600` and owner `root`. Certificates (`.crt` files) can be world-readable, with mode `644`, because they contain only public information.

If a key has a looser mode, correct it:

```shell
sudo chmod 600 /etc/kubernetes/pki/apiserver.key
```

## Back up the directory

Take a backup before any operation that touches certificates, such as renewal or a version upgrade. Archive the directory while preserving permissions:

```shell
sudo tar --preserve-permissions -czf pki-backup.tar.gz -C /etc/kubernetes pki
```

Store the archive somewhere that is encrypted and access controlled, because it contains the private key of the cluster CA. Anyone who holds `ca.key` can issue credentials that the cluster trusts.

To confirm that the archive is complete, list its contents:

```shell
tar -tzf pki-backup.tar.gz | head
```

## Copy the shared files to an additional control plane node

When you add a control plane node manually, instead of using the certificate key upload mechanism, copy only the files that must be identical on all control plane nodes:

- `ca.crt` and `ca.key`
- `sa.pub` and `sa.key`
- `front-proxy-ca.crt` and `front-proxy-ca.key`
- `etcd/ca.crt` and `etcd/ca.key` (for a stacked etcd topology)

Create the destination directory with restrictive permissions first, then copy the files using a secure channel such as `scp`:

```shell
sudo install -d -m 0755 /etc/kubernetes/pki/etcd
```

kubeadm generates the remaining certificates for the node, signed by the CAs that you copied.

## Verify a certificate before you use it

Before you place an externally issued certificate in the directory, inspect it with `openssl`:

```shell
openssl x509 -in apiserver.crt -noout -subject -issuer -dates -ext subjectAltName
```

Confirm that the subject alternative names include the API server address that clients use, and that the validity period covers the period you expect.

## Avoid common mistakes

- Do not edit files in the directory while the control plane components are running without a plan for restarting them. Static Pods read the files only at start-up.
- Do not store the backup archive on the same disk as the directory itself.
- Do not copy `sa.key` to worker nodes. It is needed only on control plane nodes.

## {{% heading "whatsnext" %}}

* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read about [PKI certificates and requirements](/docs/setup/best-practices/certificates/).
