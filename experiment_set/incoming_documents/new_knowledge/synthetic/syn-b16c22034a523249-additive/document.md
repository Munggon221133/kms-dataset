---
title: Customizing Cluster DNS in kubeadm Clusters
content_type: concept
weight: 55
---

<!-- overview -->

Clusters created with kubeadm run a DNS add-on that resolves Service and Pod
names. This page describes how to tune that add-on through the kubeadm
configuration file and through the add-on's own configuration, so that name
resolution matches your network environment.

<!-- body -->

## Selecting DNS settings in the kubeadm configuration

The `ClusterConfiguration` object of the kubeadm configuration file has a `dns`
section. You can use it to choose the image that the add-on runs:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: CoreDNS
  imageRepository: registry.example.com/coredns
  imageTag: 1.7.0
```

The `imageRepository` and `imageTag` fields are useful in environments that pull
images from a private registry. Pass the file to `kubeadm init` with `--config`.
The same file can be used with `kubeadm config images list` to see which images
kubeadm requires, so you can mirror them ahead of time.

## Configuring the DNS service address

Pods receive the address of the cluster DNS Service through the kubelet. The
address is derived from the Service subnet, taking the tenth IP address in the
range. If you change the Service subnet in the kubeadm configuration, the DNS
address follows automatically:

```yaml
networking:
  serviceSubnet: 10.96.0.0/12
```

With this subnet the DNS Service gets the address `10.96.0.10`. Make sure that
the `clusterDNS` value in the kubelet configuration matches the address of the
Service.

## Customizing the Corefile

The CoreDNS add-on reads its configuration from a ConfigMap named `coredns` in
the `kube-system` namespace. The ConfigMap holds a `Corefile` key. View it with:

```shell
kubectl -n kube-system get configmap coredns -o yaml
```

You can edit the ConfigMap to add forwarding rules. For example, to send queries
for an internal domain to a dedicated resolver, add a server block:

```
corp.example.com:53 {
    errors
    cache 30
    forward . 192.0.2.53
}
```

The `reload` plugin in the default Corefile picks up changes after a short
delay, so a restart of the Pods is normally unnecessary.

## Changing upstream resolvers

By default, queries for names outside the cluster domain are forwarded to the
resolvers listed in the node's `/etc/resolv.conf`. To override this, replace the
`forward` line in the main server block with explicit addresses:

```
forward . 8.8.8.8 8.8.4.4
```

Use addresses that Pods can reach. A resolver on the loopback interface of a node
is not reachable from the Pod network.

## Scaling DNS

CoreDNS runs as a Deployment with two replicas by default. For clusters with
many Services or heavy lookup traffic, raise the replica count:

```shell
kubectl -n kube-system scale deployment coredns --replicas=4
```

Spread the replicas across nodes with Pod anti-affinity so that the loss of one
node does not remove all DNS capacity.

## Verifying resolution

Run a short-lived Pod and query a Service name:

```shell
kubectl run -it --rm dnsutils --image=busybox:1.28 --restart=Never -- nslookup kubernetes.default
```

If the lookup fails, check the DNS Pods and their logs:

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns
kubectl -n kube-system logs -l k8s-app=kube-dns
```

## {{% heading "whatsnext" %}}

* Read [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* Read [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Read [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
