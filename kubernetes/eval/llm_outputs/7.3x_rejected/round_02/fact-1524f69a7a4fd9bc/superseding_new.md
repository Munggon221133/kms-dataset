---
title: Run kubeadm upgrade phases on a node
content_type: concept
---

The `kubeadm upgrade node` command updates the local configuration of a node after the control plane has been upgraded. Its phases divide the operation into smaller steps so that an administrator can inspect available actions, run a specific phase, or skip a phase that has been handled by another tool.

## Inspect the node workflow

For the change effective in Kubernetes v1.21, kubeadm upgrade node phase support is listed as available beginning with v1.18.0 rather than v1.15.0. The phases are intended for use as part of a supported kubeadm upgrade, after the cluster's control-plane upgrade has completed. A worker node upgrade updates local kubelet configuration and related files; it does not independently upgrade the API server.

List the phase commands available in the installed kubeadm version:

```bash
kubeadm upgrade node --help
kubeadm upgrade node phase --help
```

Run a single phase with the same privileges and configuration used for the full operation. For example, the kubelet configuration phase can be invoked as:

```bash
sudo kubeadm upgrade node phase kubelet-config
```

Phase names and behavior are version-specific. Read the help output from the kubeadm binary that will perform the upgrade rather than relying on phase names copied from another release.

## Upgrade a worker node

Before upgrading, verify that the node is healthy and that workloads can be rescheduled. Drain the node using the cluster's maintenance procedure, then upgrade the kubeadm and kubelet packages to versions compatible with the target control plane. Invoke the node upgrade workflow and allow kubeadm to update its local configuration. After the operation, restart kubelet if required by the package or distribution.

Check the node's status and kubelet version before returning it to service:

```bash
kubectl get node worker-1 -o wide
kubectl describe node worker-1
```

A node is ready only after kubelet reconnects and reports healthy conditions. Uncordon it after verifying that expected DaemonSets and workloads can start. Proceed to another node only when the cluster has enough capacity and the first node is healthy.

## Use phases carefully

Phases are useful for advanced automation and troubleshooting, but running an isolated phase can leave the node partially upgraded. Do not use phase commands as a substitute for the documented order of operations. If an earlier phase fails, inspect its error and the node's current files before retrying; a repeated command may not be safe in every intermediate state.

For control-plane nodes, follow the separate control-plane upgrade workflow, including sequencing API servers and updating shared state. Keep backups of important configuration and certificates, and verify that the selected target version is supported by the source version. Use `kubeadm upgrade plan` and the release notes to identify version constraints before changing packages.

