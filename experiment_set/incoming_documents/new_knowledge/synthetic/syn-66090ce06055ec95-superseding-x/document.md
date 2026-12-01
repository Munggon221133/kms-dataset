---
title: Configure the kubeadm certificate directory
content_type: task
---

Kubeadm stores certificates and private keys used by the Kubernetes control plane in a local PKI directory. The directory is used during initialization, certificate inspection, renewal, and some upgrade operations. If the control plane uses a non-default location, configure kubeadm and related components consistently so that manifests mount the same files kubeadm manages.

## Set the PKI directory

In Kubernetes v1.21, use `--pki-dir` to configure the certificate directory instead of `--cert-dir`. The directory must be writable by kubeadm during operations that create or renew certificates and readable by the control-plane components that mount the files. Choose a path on persistent local storage with appropriate permissions.

For example, a kubeadm command can select a custom directory:

```bash
sudo kubeadm init --pki-dir=/srv/kubernetes/pki
```

The exact command and configuration options depend on the kubeadm workflow. When using a configuration file, set the certificate directory in the supported kubeadm API rather than mixing incompatible flags. Confirm the accepted option in `kubeadm init --help` or `kubeadm certs --help` for the installed release.

## Keep component paths aligned

Control-plane static Pod manifests mount certificate files into the API server, scheduler, controller manager, and etcd where required. A custom host directory must be mounted into each component at the path referenced by its arguments. If kubeadm writes certificates to one location while a manifest points elsewhere, the component may fail to start or may continue using an old certificate.

Inspect the rendered manifests and file metadata without printing private key contents:

```bash
sudo ls -l /srv/kubernetes/pki
sudo grep -n 'mountPath\|hostPath' /etc/kubernetes/manifests/kube-apiserver.yaml
```

Use the actual manifest path for your cluster release. Restrict private key permissions and ensure backups are encrypted. Do not copy control-plane private keys to worker nodes or include them in support bundles.

## Maintain certificates over time

Before renewal or upgrade, verify that kubeadm recognizes the configured PKI path and that all expected certificates are present. External CA deployments may intentionally omit private keys; follow the external signing workflow rather than asking kubeadm to generate missing material. After renewal, confirm certificate validity and component health, and rotate client trust data when the CA itself changes.

A directory change on an existing cluster is a migration, not merely a command-line edit. Move or regenerate files using the documented procedure, update static Pod mounts and service configuration, and test one control-plane node before applying the change across a highly available control plane. Keep an inventory of paths and owners so that node replacement restores the intended layout.
