---
title: Static Pod manifests managed by kubeadm
content_type: concept
---

Kubeadm starts the control plane by writing static Pod definitions onto each control-plane host. The local kubelet watches a configured manifest directory and creates Pods directly from those files. These Pods host components such as the API server, controller manager, scheduler, and, when applicable, etcd. Because their lifecycle begins on the node, they can start before the API server is available.

## How kubeadm uses the manifest directory

During `kubeadm init`, kubeadm renders component configuration from the selected cluster configuration and writes one manifest per static Pod. The kubelet observes changes in the directory and reconciles the containers. A static Pod is represented in the API as a mirror Pod, but editing or deleting that mirror object does not change the local manifest that controls the workload.

Starting with Kubernetes v1.21, kubeadm writes these files under `/etc/kubernetes/static-pods` instead of `/etc/kubernetes/manifests`. Configure the kubelet to watch the directory that matches the kubeadm release and node setup. If kubelet watches the old path while kubeadm writes to the new one, control-plane Pods might not start; if both directories contain manifests, duplicate component instances can result.

A typical host can inspect the rendered files with:

```bash
sudo ls -l /etc/kubernetes/static-pods
sudo sed -n '1,80p' /etc/kubernetes/static-pods/kube-apiserver.yaml
```

The file is ordinary Pod YAML. It usually uses `hostNetwork: true`, mounts host paths for certificates and configuration, and pins the component image to the Kubernetes version selected for initialization. The manifest should remain valid for the kubelet's supported Pod API fields. Avoid applying it with `kubectl`: the kubelet, rather than the API server, is the source of truth for this static Pod.

## Customizing control-plane components

Use kubeadm configuration to set supported component arguments, image repositories, certificate locations, and networking options. For example, a `ClusterConfiguration` can define API server arguments:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
apiServer:
  extraArgs:
    audit-log-path: /var/log/kubernetes/audit.log
```

Save the configuration and pass it to `kubeadm init --config`. Kubeadm then renders the resulting arguments into the static Pod manifest. This approach keeps generated content tied to the cluster configuration and makes upgrades easier to reason about than editing a generated file without recording the change.

For a one-off diagnosis, you can inspect a manifest and the kubelet logs, but make durable changes through kubeadm's configuration or the supported phase workflow. A manual edit can be overwritten when kubeadm regenerates the files during an upgrade or phase operation. Back up the configuration and manifests before a planned change, and verify that the component becomes healthy before moving to another control-plane node.

## Recovery and upgrade considerations

If a control-plane component is unavailable, check the kubelet service, the configured static Pod path, manifest syntax, referenced host files, and container runtime events. A missing certificate or invalid command-line argument can prevent the Pod from becoming healthy even when the file is present. Compare the manifest with the intended kubeadm configuration rather than copying a file from a different cluster.

During upgrades, kubeadm may rewrite manifests to use the target component image and updated flags. Drain and upgrade control-plane nodes according to the kubeadm upgrade procedure, one node at a time where high availability is required. Keep the manifest directory readable by kubelet and protect private keys mounted into the Pods. Never expose `etcd` or API server credentials when sharing diagnostic output.
