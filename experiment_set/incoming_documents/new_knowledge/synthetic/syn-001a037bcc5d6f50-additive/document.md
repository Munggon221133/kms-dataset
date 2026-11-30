---
title: Inspecting and Debugging Static Pods Created by kubeadm
content_type: concept
weight: 95
---

<!-- overview -->

kubeadm runs the control plane components of a cluster as static Pods. This page
describes how to inspect those Pods, how to tell them apart from ordinary Pods, and how to
troubleshoot the most common problems you may meet on a control plane node.

<!-- body -->

## What a static Pod is

A static Pod is managed directly by the kubelet on a specific node. The API server does not
control it. The kubelet watches a local directory for manifest files and keeps one Pod
running for each file it finds. For a kubeadm cluster, that directory is `/etc/kubernetes/manifests`.

Because the kubelet creates the Pod itself, it also creates a read-only *mirror Pod* in the
API server so that the Pod is visible through `kubectl`. Deleting the mirror Pod with `kubectl delete`
does not stop the container. The kubelet recreates the mirror Pod immediately.

## Recognizing mirror Pods

Mirror Pods carry the node name as a suffix, and they have an owner reference that points at
the Node object. You can list the control plane mirror Pods like this:

```shell
kubectl get pods -n kube-system -l tier=control-plane -o wide
```

To confirm that a Pod is a mirror Pod, look at its annotations and owner:

```shell
kubectl get pod kube-apiserver-<node-name> -n kube-system -o yaml | grep -A3 -E "mirror|ownerReferences"
```

The annotation `kubernetes.io/config.mirror` is present on mirror Pods.

## Inspecting the generated manifests

Each control plane component has its own file. A typical control plane node contains these files:

| File | Component |
|------|-----------|
| `kube-apiserver.yaml` | API server |
| `kube-controller-manager.yaml` | Controller manager |
| `kube-scheduler.yaml` | Scheduler |
| `etcd.yaml` | Local etcd member, only when etcd is not external |

You can read these files directly on the node, for example to check the flags passed to a component:

```shell
sudo grep -- "--" /etc/kubernetes/manifests/kube-apiserver.yaml
```

## Temporarily stopping a component

If you need to stop a control plane component for troubleshooting, you can move its manifest
out of the watched directory. The kubelet notices that the file is gone and stops the container.
Move the file back to start the component again.

```shell
sudo mkdir -p /root/manifests-parked
sudo mv /etc/kubernetes/manifests/kube-scheduler.yaml /root/manifests-parked/
# ... perform your investigation ...
sudo mv /root/manifests-parked/kube-scheduler.yaml /etc/kubernetes/manifests/
```

Do not keep backup copies of manifests inside the watched directory. The kubelet reads
every file there, so a copy such as `kube-scheduler.yaml.bak` is ignored only if it does not
look like a manifest. A copy with a `.yaml` or `.json` suffix will start a duplicate Pod.

## Reading component logs without the API server

When the API server is down, `kubectl logs` does not work. Use the container runtime on the node instead.
With a runtime that implements the Container Runtime Interface, `crictl` is the usual tool:

```shell
sudo crictl ps -a | grep kube-apiserver
sudo crictl logs <container-id>
```

The kubelet's own log is often more useful in this situation, because it records why a static
Pod failed to start:

```shell
sudo journalctl -u kubelet --since "10 minutes ago"
```

## Common problems

* **A component does not start after a manual edit.** Check the kubelet log for YAML parse
  errors. The kubelet skips a file it cannot parse and does not report the failure through the API.
* **The Pod restarts in a loop.** Look at the container exit code and logs with `crictl`.
  A wrong flag value in the manifest is the most frequent cause.
* **An edited manifest has no effect.** The kubelet compares the file contents with the running
  Pod. Make sure you saved the file in the directory the kubelet watches and that the
  file is not a hidden file, because files that start with a dot are ignored.
* **Changes disappear after an upgrade.** `kubeadm upgrade` regenerates the manifests for the
  control plane. Put persistent customizations in the kubeadm configuration, for example through
  `extraArgs` in the `ClusterConfiguration`, rather than editing the files by hand.

## Customizing manifests through configuration

The `ClusterConfiguration` API lets you pass extra arguments, volumes and environment values
to each component. kubeadm merges them into the generated manifest:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
apiServer:
  extraArgs:
    audit-log-maxage: "30"
  extraVolumes:
  - name: audit
    hostPath: /var/log/kubernetes/audit
    mountPath: /var/log/kubernetes/audit
    pathType: DirectoryOrCreate
```

This approach survives upgrades, and you can keep the file in version control.

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a cluster
* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) to run individual control plane steps
