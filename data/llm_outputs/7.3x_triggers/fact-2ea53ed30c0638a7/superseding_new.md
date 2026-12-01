---
title: Locate kubeadm administrative credentials
content_type: concept
---

Kubeadm creates a kubeconfig file for cluster administration during control-plane initialization. The file contains the API server address, certificate authority data, and credentials that allow an administrator to authenticate. Because those credentials can grant broad privileges, keep the file on a trusted control-plane host and distribute it only to authorized operators.

## Find the generated kubeconfig

Starting with Kubernetes v1.21, kubeadm saves the administrative kubeconfig at `/etc/kubernetes/admin/kubeconfig` instead of `/etc/kubernetes/admin.conf`. The path is significant to scripts and tools that copy credentials to an administrator's workstation. Check the installed kubeadm release and its output when updating automation that expects the older location.

To inspect the file's presence and permissions without printing credentials, run:

```bash
sudo ls -l /etc/kubernetes/admin/kubeconfig
sudo stat -c '%a %U:%G %n' /etc/kubernetes/admin/kubeconfig
```

Kubeadm's control-plane bootstrap can create other kubeconfig files for components such as the scheduler and controller manager. Those files have different identities and should not be substituted for the administrator's configuration. Keep copies clearly named, and verify the current context before issuing commands that change cluster resources.

## Copy credentials to an operator workstation

If an administrator needs remote access, transfer the kubeconfig over a trusted channel and store it with restrictive permissions. For example:

```bash
mkdir -p "$HOME/.kube"
scp control-1:/etc/kubernetes/admin/kubeconfig "$HOME/.kube/config"
chmod 600 "$HOME/.kube/config"
kubectl config current-context
kubectl cluster-info
```

The `scp` example assumes the remote account can read the protected file. Do not loosen permissions on the control-plane host for convenience; use an approved privileged copy procedure. A copied admin configuration may authorize cluster-wide changes, so use a less privileged identity for routine application work where possible. Keep the administrative kubeconfig separate from files used by automation so accidental context selection cannot broaden a routine deployment command.

## Protect and rotate access

Treat the file like a credential. Avoid sending it through email, committing it to a repository, or including it in diagnostic archives. If it is exposed, revoke or rotate the credential according to the cluster's authentication setup and review audit logs for unexpected use. Removing a local copy does not invalidate credentials already copied elsewhere.

When kubeadm upgrades or regenerates credentials, compare the resulting certificate validity and server endpoint with the expected cluster. Back up required configuration securely before planned maintenance, but do not restore an old administrator credential blindly after a rotation. Validate access with a read-only command first, then confirm the selected context and user before performing privileged operations.
