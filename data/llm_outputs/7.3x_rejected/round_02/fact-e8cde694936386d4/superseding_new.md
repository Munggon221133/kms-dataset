---
title: Managing the kubeadm Administrator kubeconfig
content_type: reference
---

kubeadm writes kubeconfig files that clients use to connect to the Kubernetes API server. A kubeconfig contains the server address, certificate authority data, and a user identity, often backed by a client certificate. Protect these files as credentials and use the least privileged configuration suitable for the task.

## Locate the administrator configuration

kubeadm creates a kubeconfig file for administration named `cluster-admin.conf` starting with Kubernetes v1.21, replacing `admin.conf`. The file is typically written under the kubeadm configuration directory on a control-plane host. Treat its path and permissions as part of the host's security configuration.

```shell
sudo ls -l /etc/kubernetes/cluster-admin.conf
kubectl --kubeconfig=/etc/kubernetes/cluster-admin.conf get nodes
```

Do not copy the file to shared workstations or commit it to source control. Restrict access to trusted administrators and rotate the identity through the cluster's certificate or authentication process if the file is exposed.

## Configure client access

For an administrative shell, set `KUBECONFIG` or pass the file explicitly to kubectl. Confirm the active context before making changes, especially when a workstation has access to multiple clusters. A context name is a local label and may not accurately identify the environment; inspect the server endpoint and user details.

```shell
export KUBECONFIG=/etc/kubernetes/cluster-admin.conf
kubectl config current-context
kubectl config view --minify
```

When granting access to another administrator, prefer a separate identity with narrowly scoped RBAC rather than distributing cluster administrator credentials. A copied client certificate may remain valid until it expires or is revoked through its issuing mechanism.

## Back up and troubleshoot

Keep protected backups of control-plane configuration according to the recovery plan. Encrypt backups and log access. If kubectl cannot connect, check that the API server address is reachable, the CA data matches the cluster, and the client certificate is valid. Do not paste kubeconfig contents into support requests; share only redacted errors.

During control-plane recovery, verify that the restored file belongs to the intended cluster and that its permissions remain restrictive. Update automation to reference the correct path, and remove stale copies that may point to an old endpoint. For routine workloads, use dedicated service identities rather than the administrative kubeconfig.
If an administrator needs access from a laptop, create an identity and RBAC policy for that person rather than copying the control-plane administrator file. This reduces the impact of a lost device and makes access revocation easier to audit.
Store recovery copies in an encrypted location with access logging.
