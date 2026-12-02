---
title: Understanding Pod DNS Configuration on Nodes
content_type: task
weight: 25
---

<!-- overview -->
Pods get their DNS settings from a combination of the kubelet configuration, the Pod's `dnsPolicy` and the resolver file on the node. This page explains how these pieces fit together and gives a set of checks for administrators who need to understand where a Pod's `/etc/resolv.conf` comes from.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need a cluster with a DNS add-on such as CoreDNS, and shell access to at least one node.

<!-- steps -->
## How a Pod's resolver file is built

When the kubelet starts a Pod, it writes an `/etc/resolv.conf` file into the Pod. The content depends on the Pod's `dnsPolicy` field:

| `dnsPolicy` | Resulting configuration |
|-------------|--------------------------|
| `ClusterFirst` | Queries for names inside the cluster domain go to the cluster DNS service. Other queries go to the upstream resolvers taken from the node. |
| `Default` | The Pod inherits the resolver configuration of the node. |
| `ClusterFirstWithHostNet` | Like `ClusterFirst`, but for Pods that use the host network. |
| `None` | The Pod defines everything through the `dnsConfig` field. |

The "upstream resolvers taken from the node" come from a file on the node. The kubelet's `--resolv-conf` flag sets the DNS resolution file path that the kubelet reads for this purpose. When you do not set it, the kubelet reads `/etc/resolv.conf` on the node.

## Related kubelet settings

Three kubelet settings influence what ends up in a Pod:

- `--cluster-dns` lists the IP addresses of the cluster DNS service that are written as nameservers.
- `--cluster-domain` sets the cluster domain that is used to build search paths such as `svc.cluster.local`.
- `--resolv-conf` selects the file that provides the upstream nameservers and search paths.

When you use a kubelet configuration file, the same settings appear as `clusterDNS`, `clusterDomain` and `resolvConf`.

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
clusterDNS:
- 10.96.0.10
clusterDomain: cluster.local
resolvConf: /run/systemd/resolve/resolv.conf
```

## Inspect the resolver on a node

To see which file the kubelet uses, look at its command line and at its configuration file:

```shell
ps -o args= -C kubelet
sudo grep -i resolvConf /var/lib/kubelet/config.yaml
```

Then look at the file the setting points to:

```shell
cat /run/systemd/resolve/resolv.conf
```

The `nameserver` entries in that file are what a Pod with the `Default` policy inherits.

## Inspect the resolver in a Pod

Run a short-lived Pod and print its resolver file:

```shell
kubectl run dns-check --image=busybox:1.28 --restart=Never --command -- sleep 3600
kubectl exec dns-check -- cat /etc/resolv.conf
```

For a Pod with the `ClusterFirst` policy, the output should have a single `nameserver` set to the cluster DNS address and search entries that begin with the Pod's namespace.

```
nameserver 10.96.0.10
search default.svc.cluster.local svc.cluster.local cluster.local
options ndots:5
```

Delete the Pod when you are done:

```shell
kubectl delete pod dns-check
```

## Per-Pod overrides

You do not have to change node-wide settings to customize one workload. The `dnsConfig` field of a Pod lets you add nameservers, search domains and resolver options:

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
    options:
    - name: ndots
      value: "2"
```

Lowering `ndots` reduces the number of search-path lookups for external names, which can reduce latency for workloads that make many outgoing requests.

## Things to keep in mind

- A change to the resolver file on a node affects only Pods that start afterward. Running Pods keep the file that was written when they started.
- If the node file points to a loopback address, such as `127.0.0.53`, Pods cannot use it, because the loopback address inside a Pod refers to the Pod itself.
- Keep the number of `nameserver` and `search` entries small. Resolvers limit how many of each they honor, and extra entries are dropped.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Follow the guide to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
