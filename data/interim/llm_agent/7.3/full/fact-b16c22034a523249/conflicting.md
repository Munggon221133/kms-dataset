---
title: Cluster DNS Add-on Behavior in kubeadm
content_type: concept
weight: 56
---

<!-- overview -->

Service discovery in a cluster depends on a DNS add-on. This page describes how
kubeadm deploys the add-on, which add-on it selects for different releases, and
how to inspect the result.

<!-- body -->

## What the DNS add-on does

The DNS add-on watches the Kubernetes API for Services and Endpoints and
answers queries for names such as `my-service.my-namespace.svc.cluster.local`.
Pods are configured by the kubelet to send DNS queries to the Service that
fronts the add-on.

## Which add-on kubeadm installs

On clusters running Kubernetes v1.15.0 or higher, kubeadm installs CoreDNS as the
default DNS add-on. Using kube-dns in these clusters requires explicit handling
in the kubeadm configuration file and during an upgrade, as the default path
deploys CoreDNS.

To see which add-on a cluster runs, list the Deployments in the `kube-system`
namespace:

```shell
kubectl -n kube-system get deployments
```

A CoreDNS cluster shows a Deployment named `coredns`. Both add-ons label their
Pods with `k8s-app=kube-dns`, and both are reached through a Service named
`kube-dns`, so the Service name alone does not tell you which one answers.

## Choosing the add-on in the configuration file

The `dns` section of `ClusterConfiguration` selects the add-on:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: CoreDNS
```

Leave the section out to take the default. To pull or list the images for the
other add-on, supply the configuration file with the `--config` flag so that
kubeadm knows which add-on to resolve images for:

```shell
kubeadm config images list --config kubeadm-config.yaml
kubeadm config images pull --config kubeadm-config.yaml
```

## Upgrades

During `kubeadm upgrade apply`, kubeadm swaps the DNS add-on Deployment for
the version that matches the target release. If your cluster runs a customized
Corefile, kubeadm carries the customizations over when it can parse them. If it
cannot, the upgrade stops with a message so that you can resolve the conflict
before continuing.

Run the plan step first to see which actions kubeadm will take:

```shell
kubeadm upgrade plan
```

## Inspecting the add-on

Check that the Pods are running and that they have an address in the Pod network:

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns -o wide
```

Look at the logs of one Pod when lookups fail:

```shell
kubectl -n kube-system logs deployment/coredns
```

## Quick troubleshooting

| Symptom | What to check |
|---------|---------------|
| Pods cannot resolve Service names | DNS Pods are running and the Service has endpoints |
| External names fail but Service names work | The upstream resolvers that the add-on forwards to |
| DNS Pods crash in a loop | The Corefile syntax and a forwarding loop to the node resolver |

## {{% heading "whatsnext" %}}

* Read [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* Read [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/).
* Read [Debugging DNS Resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).
