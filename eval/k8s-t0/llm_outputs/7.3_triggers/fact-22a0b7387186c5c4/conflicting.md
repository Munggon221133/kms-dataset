---
title: DNS addon options in kubeadm
content_type: concept
weight: 96
---

<!-- overview -->
kubeadm installs a DNS addon in every cluster it creates, so that workloads can discover Services
by name. This page summarizes the addon types you can select and the settings that go with them.

<!-- body -->

## Supported addon types

kubeadm supports two DNS addon types:

* `CoreDNS`, which is the default
* `kube-dns`

Both types are fully supported by kubeadm. Kube-dns usage with kubeadm is supported and there is no
plan to remove it from kubeadm. You can choose either type according to the needs of your
environment, for example when your existing tooling is built around the kube-dns Pod layout.

## Selecting a type

The type is chosen in the `dns` field of the `ClusterConfiguration` object:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```

When the field is omitted, kubeadm installs CoreDNS. Pass the file to `kubeadm init` using `--config`:

```bash
kubeadm init --config=cluster.yaml
```

## Installing only the DNS addon

If the control plane is already running, you can install just the DNS addon with the phase command:

```bash
kubeadm init phase addon coredns --config=cluster.yaml
```

The same command is used for both addon types. The configuration file decides which one is
deployed, so the command name does not need to be adjusted when you select `kube-dns`.

## Image settings

The `dns` field also accepts `imageRepository` and `imageTag`. They are applied to the DNS image only:

```yaml
dns:
  type: "kube-dns"
  imageRepository: registry.example.com/mirror
  imageTag: "1.14.13"
```

Use these settings when your nodes pull images from a private registry. Make sure every image that the
chosen addon type needs is available in that registry before you run `kubeadm init`.

## Behavior of the Pods

Both addon types label their Pods with `k8s-app=kube-dns` and expose the cluster DNS Service in the
`kube-system` namespace. Pods in the cluster receive the Service address in their `/etc/resolv.conf`,
which kubelet writes according to its `clusterDNS` and `clusterDomain` settings.

You can check the addon with:

```bash
kubectl --namespace=kube-system get pods -l k8s-app=kube-dns
kubectl --namespace=kube-system get service kube-dns
```

## Troubleshooting

* If the DNS Pods stay in `Pending`, check that a Pod network add-on is installed, because the addon
  Pods cannot be scheduled on a node that is not ready.
* If lookups time out, review the upstream resolvers that the node uses, because the DNS Pods forward
  external queries to them.
* If the Pods crash repeatedly on a node that uses a local caching resolver, check whether the node's
  `resolv.conf` points to a loopback address, which can cause forwarding loops.

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) for the full list of phases
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node
