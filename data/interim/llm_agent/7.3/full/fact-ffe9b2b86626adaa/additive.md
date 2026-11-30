---
title: Backing Up and Restoring kubeadm Certificates
content_type: task
weight: 70
---

<!-- overview -->

This page describes how to back up the certificates and keys of a
kubeadm-managed control plane node, verify the copy, and restore it. It
complements [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
and [PKI certificates and requirements](/docs/setup/best-practices/certificates/).

## {{% heading "prerequisites" %}}

* A control plane node created with `kubeadm init`.
* Root access to the node.
* A secure place to store the backup, such as an encrypted volume that is
  separate from the node.

<!-- steps -->

## What to back up

Certificates are stored by default in `/etc/kubernetes/pki`. A useful backup
also includes the kubeconfig files that embed client certificates:

* `/etc/kubernetes/pki`, including the `etcd` subdirectory
* `/etc/kubernetes/admin.conf`
* `/etc/kubernetes/controller-manager.conf`
* `/etc/kubernetes/scheduler.conf`
* `/etc/kubernetes/kubelet.conf`

The private keys in this set grant full control of the cluster. Treat the
backup as a secret.

## Create the backup

```shell
umask 077
tar --create --gzip \
  --file /root/kubeadm-pki-backup.tar.gz \
  --preserve-permissions \
  /etc/kubernetes/pki \
  /etc/kubernetes/*.conf
```

Setting `umask 077` ensures that only the owner can read the archive. Move it
off the node as soon as the command finishes, then remove the local copy.

## Verify the archive

List its contents without extracting:

```shell
tar --list --gzip --file /root/kubeadm-pki-backup.tar.gz | head -n 20
```

Compare checksums of the originals and the archived files after extracting to
a scratch directory:

```shell
mkdir /tmp/verify && tar -xzf /root/kubeadm-pki-backup.tar.gz -C /tmp/verify
diff -r /etc/kubernetes/pki /tmp/verify/etc/kubernetes/pki && echo identical
rm -rf /tmp/verify
```

## Record expiration dates

Keep a note of when each certificate expires so that you can plan renewal:

```shell
kubeadm certs check-expiration
```

A copy of this output stored beside the archive makes it easy to see how old
the backup is and which certificates it contains.

## Restore on a replacement node

1. Install the container runtime, kubelet and kubeadm at the same
   versions as the original node.
2. Copy the archive to the replacement node and extract it at the root of the
   filesystem:

   ```shell
   tar --extract --gzip --preserve-permissions \
     --file kubeadm-pki-backup.tar.gz --directory /
   ```

3. Confirm file ownership and modes. Private keys should be readable by root
   only.
4. Run `kubeadm init` with the configuration that you used originally. kubeadm
   detects that the certificates already exist and does not overwrite them.

## Use a different certificate directory

If you configured `certificatesDir` in `ClusterConfiguration`, or passed
`--cert-dir` to `kubeadm init`, back up that directory instead and adjust the
paths in the commands above. Keep the restore location identical to the
original location, because the generated kubeconfig files and static Pod
manifests refer to the certificate paths directly.

## Rotate after a restore

If you suspect that a backup has been exposed, restoring it is not enough.
Renew every certificate and rotate the service account key pair, then
restart the control plane components.

```shell
kubeadm certs renew all
```

## Housekeeping

* Encrypt backups at rest.
* Limit the number of people who can read them.
* Test a restore in a disposable environment at least once a year.
* Delete old archives once their certificates have expired.

## {{% heading "whatsnext" %}}

* Learn how to [renew certificates with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/#manual-certificate-renewal).
* Read about [operating etcd clusters](/docs/tasks/administer-cluster/configure-upgrade-etcd/).
