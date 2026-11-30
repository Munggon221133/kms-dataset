---
title: Managing Access to a kubeadm Cluster
content_type: concept
weight: 30
---

<!-- overview -->

A cluster created with `kubeadm` starts with a single, highly privileged administrator
identity. This page explains how to hand out narrower access, how to copy
credentials to a workstation safely, and how to check which identity you are using.

<!-- body -->

## The administrator credential

`kubeadm` saves the admin kubeconfig at `/etc/kubernetes/admin.conf` on the
control-plane node. The identity in that file belongs to the `system:masters` group,
which bypasses authorization checks. Treat the file like a root password:

- keep it on the control-plane node, owned by `root`
- do not email it, paste it into tickets or commit it to a repository
- avoid using it for day-to-day work

## Creating a narrower kubeconfig for a user

Instead of sharing the administrator file, you can generate a kubeconfig for a named
user with the `kubeadm kubeconfig user` subcommand. It signs a client certificate with the
cluster CA and writes a ready-to-use file:

```shell
kubeadm kubeconfig user --client-name=jane-doe-example > jane.conf
```

The `--client-name` value becomes the user name of the certificate. To place the user in a group,
use the `--org` flag:

```shell
kubeadm kubeconfig user --client-name=ops-user --org=ops-team > ops.conf
```

The generated certificate has no permissions by itself. A cluster administrator must bind
the user, or its group, to a Role or ClusterRole:

```shell
kubectl create clusterrolebinding ops-view \
  --clusterrole=view --group=ops-team
```

By default the certificate is valid for the period configured for kubeadm client
certificates. Use `--validity-period` to ask for a shorter life when you create a
credential for a temporary task.

## Copying a credential to a workstation

To use a kubeconfig file from your own computer, copy it over a secure channel, then restrict
its permissions:

```shell
scp root@control-plane-1:~/jane.conf $HOME/jane.conf
chmod 600 $HOME/jane.conf
export KUBECONFIG=$HOME/jane.conf
```

Check that the connection works and that the server address is reachable from your
network. A file generated on the control-plane node may refer to an internal address.
If your API server has a separate public endpoint, check that it is in the certificate's
subject alternative names, and set the `server` field to match.

## Checking which identity you are using

Ask the API server who it thinks you are:

```shell
kubectl auth can-i --list
kubectl auth can-i create deployments --namespace default
```

The first command lists what the current identity can do in the current namespace. The
second answers a single question with `yes` or `no`. Both help you confirm that a
restricted credential has only the access you intended.

## Rotating credentials

Client certificates expire. To see the expiry dates of the certificates that `kubeadm`
manages on a control-plane node, run:

```shell
kubeadm certs check-expiration
```

Certificates issued with `kubeadm kubeconfig user` are not tracked in that list, because
the cluster does not store them. Record the expiry date when you create a file, and issue a
replacement before it is reached.

## Removing access

A certificate-based credential cannot be revoked individually in a standard
cluster. To remove access:

1. Delete the RoleBinding or ClusterRoleBinding that grants permissions to the user or group.
1. Where the credential must be invalidated completely, rotate the cluster CA.
1. Keep validity periods short so that a lost file stops working soon.

## Recommended practice

| Task | Recommended identity |
| --- | --- |
| Cluster bootstrap and recovery | The administrator kubeconfig on the control-plane node |
| Routine operations by a person | A per-person kubeconfig bound to a Role |
| Automation | A ServiceAccount with a narrow Role |

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/)
* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/)
