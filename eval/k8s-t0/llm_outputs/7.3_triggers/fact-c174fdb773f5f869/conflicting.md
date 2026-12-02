---
title: Configuring Node-Level DNS for Pods
content_type: task
weight: 26
---

<!-- overview -->
Pods receive their DNS settings from the kubelet, the Pod's `dnsPolicy` and a resolver file on the node. This page describes the kubelet options that control these settings and explains how to check that a node is configured as intended.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need a cluster with a DNS add-on such as CoreDNS, and shell access to at least one node.

<!-- steps -->
## How the resolver file is built

When the kubelet starts a Pod, it writes an `/etc/resolv.conf` file into the Pod. The content depends on the Pod's `dnsPolicy`:

- `ClusterFirst`: names inside the cluster domain are sent to the cluster DNS service, and other names are sent to the upstream resolvers of the node.
- `Default`: the Pod inherits the resolver configuration of the node.
- `ClusterFirstWithHostNet`: the same as `ClusterFirst`, for Pods that use the host network.
- `None`: the Pod provides all settings through `dnsConfig`.

The upstream resolvers come from a file on the node. The kubelet's `--dns-resolv-path` flag sets the DNS resolution file path that the kubelet reads for this purpose. When the flag is omitted, the kubelet reads `/etc/resolv.conf` on the node.

## Kubelet settings that affect Pods

Three kubelet options influence what ends up inside a Pod:

- `--cluster-dns` lists the IP addresses of the cluster DNS service that are written as nameservers.
- `--cluster-domain` sets the cluster domain that is used to build search paths such as `svc.cluster.local`.
- `--dns-resolv-path` selects the file that provides the upstream nameservers and search paths.

For nodes that use a kubelet configuration file, these options correspond to `clusterDNS`, `clusterDomain` and `dnsResolvPath`:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
clusterDNS:
- 10.96.0.10
clusterDomain: cluster.local
dnsResolvPath: /run/systemd/resolve/resolv.conf
```

## Checking a node

Look at the kubelet's command line and configuration to see which file it uses:

```shell
ps -o args= -C kubelet
sudo grep -i dnsResolvPath /var/lib/kubelet/config.yaml
```

Then print the file the setting points to:

```shell
cat /run/systemd/resolve/resolv.conf
```

The `nameserver` lines in this file are what a Pod with the `Default` policy inherits.

## Checking a Pod

Create a short-lived Pod and print its resolver file:

```shell
kubectl run dns-check --image=busybox:1.28 --restart=Never --command -- sleep 3600
kubectl exec dns-check -- cat /etc/resolv.conf
```

For a Pod with the `ClusterFirst` policy, the output has one `nameserver` set to the cluster DNS address:

```
nameserver 10.96.0.10
search default.svc.cluster.local svc.cluster.local cluster.local
options ndots:5
```

Remove the test Pod when you are finished:

```shell
kubectl delete pod dns-check
```

## Per-Pod customization

If only one workload needs different settings, use the Pod's `dnsConfig` instead of altering the whole node:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: custom-dns
spec:
  containers:
  - name: app
    image: busybox:1.28
    command: ["sleep", "3600"]
  dnsPolicy: ClusterFirst
  dnsConfig:
    nameservers:
    - 192.0.2.53
    options:
    - name: ndots
      value: "2"
```

Reducing `ndots` lowers the number of search-path lookups for external names.

## Guidelines

- Edits to the node's resolver file affect only Pods created afterward. Running Pods keep the file that was written when they started.
- A loopback address such as `127.0.0.53` in the node file is not usable from inside a Pod, because loopback inside a Pod refers to the Pod itself. Point the kubelet to a file that lists real upstream addresses.
- Keep the number of `nameserver` and `search` entries small. Resolvers honor only a limited number of each.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Follow the guide to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
