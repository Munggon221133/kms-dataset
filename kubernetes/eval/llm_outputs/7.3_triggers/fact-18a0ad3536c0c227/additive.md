---
title: Protecting and Backing Up Cluster PKI Files
content_type: concept
weight: 60
---

This page describes how to protect the public key infrastructure (PKI) files
of a kubeadm cluster, how to back them up, and how to check that the files you
restore belong together.

## What is stored in the PKI directory

A cluster created with kubeadm keeps its certificates and keys in
`/etc/kubernetes/pki`. The directory holds the certificate authorities, the
serving and client certificates that derive from them, and the key pair used
to sign ServiceAccount tokens.

The most sensitive file in the directory is the private key of the cluster
certificate authority, `ca.key`. Anyone who holds this file can issue
certificates that the cluster trusts, including certificates for
administrators. Treat it with the same care as a root password.

## Set strict permissions

Check the ownership and mode of the files:

```shell
sudo ls -l /etc/kubernetes/pki
```

Private keys should be readable only by `root`:

```shell
sudo chown root:root /etc/kubernetes/pki/ca.key
sudo chmod 600 /etc/kubernetes/pki/ca.key
```

Certificates can be world readable, but there is no benefit in leaving them
open on a multi-user machine, so keep the directory itself at mode `755` or
stricter.

## Keep the CA key off worker nodes

Worker nodes do not need the CA private key. Only control-plane nodes that
sign certificates, or an external signing service, require it. Use these rules:

* Never copy the `ca.key` file to a worker node.
* Restrict SSH access to control-plane nodes to a small group of operators.
* Consider running the cluster in external CA mode, where the `ca.crt` file is
  present on the node and the private key is held elsewhere.

## Back up the PKI directory

Create a compressed archive of the directory and store it in encrypted
storage:

```shell
sudo tar --preserve-permissions -czf pki-backup.tar.gz -C /etc/kubernetes pki
gpg --symmetric --cipher-algo AES256 pki-backup.tar.gz
shred -u pki-backup.tar.gz
```

Store the encrypted archive away from the cluster, in a location that your
disaster recovery plan covers. Record who is allowed to decrypt it.

## Verify that a certificate and key belong together

Before you restore files, or after you copy them to another machine, confirm
that a certificate matches its private key by comparing the public key that
each one contains:

```shell
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -pubkey | sha256sum
openssl pkey -in /etc/kubernetes/pki/ca.key -pubout | sha256sum
```

The two checksums must be identical. If they differ, the files are from
different authorities and kubeadm will fail to sign certificates with them.

## Check the validity period of the CA

Inspect the expiry date of the authority certificate:

```shell
openssl x509 -in /etc/kubernetes/pki/ca.crt -noout -dates -subject
```

Add this check to your monitoring. A certificate authority that expires
without warning invalidates every certificate that it signed.

## Restore after a loss

To restore the PKI directory on a replacement control-plane node:

1. Decrypt and extract the archive into `/etc/kubernetes`.
2. Confirm the file modes with `ls -l`.
3. Run the matching certificate and key check from the previous section.
4. Run `kubeadm certs check-expiration` to list the validity of every
   certificate.

## Rotate credentials after exposure

If you suspect that the CA private key has been exposed, treat the whole PKI
as compromised. Plan a rotation of the authority and all certificates that it
signed, and revoke access for any operator account that could have read the
file.

## {{% heading "whatsnext" %}}

* Read how kubeadm manages certificates and renews them.
* Learn about external CA mode.
* Review the procedure for manual rotation of CA certificates.
