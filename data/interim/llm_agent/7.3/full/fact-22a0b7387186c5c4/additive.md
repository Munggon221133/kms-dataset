---
title: Customizing DNS addons with kubeadm
content_type: concept
weight: 95
---

<!-- overview -->
Every cluster created with kubeadm runs a cluster DNS addon so that Pods can resolve Service names.
This page describes the options kubeadm gives you to tune that addon, and how to verify the result.
It complements the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon) reference.

<!-- body -->

## DNS settings in ClusterConfiguration

The DNS addon is configured through the `dns` field of the `ClusterConfiguration` object.
Besides the addon `type`, the field accepts image settings that are useful when you operate
in an environment without direct access to the default image registry:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: CoreDNS
  imageRepository: registry.example.com/mirror/coredns
  imageTag: 1.7.0
```

* `imageRepository` overrides the repository that the DNS image is pulled from. It applies only
  to the DNS addon, so the control plane images keep using the top-level `imageRepository`.
* `imageTag` pins the DNS image to a specific tag. Use it when your mirror carries a tag that
  differs from the one kubeadm would choose for your Kubernetes version.

Pass the file to kubeadm with `--config`:

```bash
kubeadm init --config=cluster.yaml
```

## Applying the addon separately

You do not have to install the DNS addon as part of a full `kubeadm init` run. The phase command
lets you apply or re-apply the addon on its own:

```bash
kubeadm init phase addon coredns --config=cluster.yaml
```

This is helpful when you want to stage a cluster bootstrap in several steps, or when you want to
repeat only the addon step after correcting the configuration file. The command is idempotent for the
objects it manages, so running it again reconciles the Deployment and the ConfigMap rather than
creating duplicates.

## Choosing the number of replicas

kubeadm creates the DNS Deployment with two replicas. On a single-node cluster, both replicas are
scheduled on the same node. If you need a different count, scale the Deployment after the cluster
is up:

```bash
kubectl --namespace=kube-system scale deployment coredns --replicas=3
```

Be aware that a later run of the addon phase can reset the replica count to the value kubeadm manages,
so record any manual scaling in your cluster runbook.

## Customizing the Corefile

The DNS server configuration lives in a ConfigMap in the `kube-system` namespace. To add a stub domain
or an upstream resolver, edit that ConfigMap:

```bash
kubectl --namespace=kube-system edit configmap coredns
```

For example, forwarding queries for an internal domain to a dedicated resolver requires an additional
server block in the `Corefile` key. The DNS pods reload the file automatically after a short delay,
so a restart is normally not required.

## Verifying the addon

After the addon is installed, check that the Pods are running and that name resolution works:

```bash
kubectl --namespace=kube-system get pods -l k8s-app=kube-dns
kubectl run dns-check --image=busybox:1.28 --restart=Never --rm -it -- nslookup kubernetes.default
```

The label `k8s-app=kube-dns` is used by both supported addon types for the DNS Pods, which is why
the label selector above does not change when you switch between them. If the lookup fails, inspect
the Pod logs and the `Corefile` for syntax errors.

## Notes on the kube-dns addon type

You can still select `kube-dns` as the addon type, as described in the
[init phase reference](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).
Kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release, so
prefer CoreDNS for fresh clusters. The image settings described above apply to either type, but the
Corefile customization applies only to CoreDNS, because kube-dns is configured through a different
ConfigMap format.

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) for the full list of phases
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node
* [Customizing DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/) for DNS tuning in a running cluster
