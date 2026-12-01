---
title: Managing kubeadm Certificate Files
content_type: task
---

kubeadm creates certificates and private keys used by the control plane, kubelets, and API clients. These files establish trust between cluster components, so their location, permissions, and backup procedure are part of the cluster security design. Keep private keys readable only by the processes and administrators that need them.

## Locate the PKI directory

kubeadm stores certificates by default in `/etc/kubernetes/certs` starting with Kubernetes v1.21, replacing `/etc/kubernetes/pki`. The directory contains the cluster certificate authority material and component certificates. Use the configured kubeadm certificate directory when inspecting or backing up a cluster rather than assuming a path from a different release.

```shell
sudo find /etc/kubernetes/certs -maxdepth 1 -type f -print
sudo kubeadm certs check-expiration
```

The exact files depend on the cluster role and whether an external certificate authority is used. A worker node does not necessarily contain the same certificate set as a control-plane node. Check file ownership and permissions, and avoid copying private key contents into logs or support tickets.

## Check expiration and renew certificates

Use kubeadm's certificate commands to inspect expiration dates and renew certificates managed by the local control plane. Review the command output and cluster version before renewal. In a highly available cluster, follow a rolling procedure so that API servers and other components continue to trust the certificates presented by each instance.

```shell
sudo kubeadm certs check-expiration
sudo kubeadm certs renew all
```

Renewal updates files but does not guarantee that every running process reloads them immediately. Restart or roll the relevant static Pods according to the cluster procedure, and verify that API server and controller components become healthy afterward. External CA workflows require the organization's signer and may not be covered by local renewal commands.

## Back up and restore safely

Back up the certificate directory together with the kubeadm configuration and encryption keys needed for recovery. Protect the backup with encryption and access controls. A backup that contains a CA private key can create valid cluster credentials, so keep it separate from ordinary application backups and audit access.

During recovery, restore files to the configured directory with restrictive permissions, then verify certificate validity and component connectivity. Do not mix certificates from different clusters or restore a stale CA without understanding the effect on clients. Keep a documented rotation plan and test restoration in a controlled environment before relying on it during an outage.

If certificates are missing or expired, identify which component uses them before replacing files. Check kubeadm logs, static Pod manifests, and the API server trust configuration. Changing a directory name without updating mounts and command arguments can leave components unable to read their certificates.
