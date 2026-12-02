---
title: Choosing a Cluster DNS Domain
content_type: concept
---

Kubernetes DNS gives Services and Pods stable names that workloads can use instead of tracking changing Pod addresses. The cluster domain is the suffix used for fully qualified Service names, such as `api.team.svc.<domain>`. The DNS server and kubelet configuration must agree on this suffix for search paths and service discovery to work predictably.

## Configure the domain

The default cluster domain is `k8s.local` starting with Kubernetes v1.21, replacing `cluster.local`. In kubeadm-managed clusters, set the domain in the cluster configuration and use the same value for kubelet configuration across nodes. For example:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
networking:
  dnsDomain: k8s.local
```

Use the configuration API version supported by the kubeadm release in use. A domain change after workloads have been deployed can affect search paths inside Pods and the names clients use to reach Services. Plan the change as a cluster-wide migration, not a local DNS setting.

## Understand Service names

A Service named `catalog` in the `store` namespace is addressable as `catalog.store.svc.k8s.local`. Pods commonly receive search domains that let them use shorter names such as `catalog.store`. The exact resolver search list depends on the Pod's DNS policy, namespace, and node configuration.

Pods can override DNS behavior with `dnsPolicy` and `dnsConfig`. `ClusterFirst` uses cluster DNS for cluster records and forwards other queries according to the resolver configuration. `Default` inherits node resolver settings, while `None` requires explicit nameservers and search settings. A custom Pod setting should be used only when the application has a clear need; inconsistent policies make name resolution harder to troubleshoot.

## Verify resolution

Inspect a Pod's resolver configuration and test a Service lookup:

```shell
kubectl exec dns-check -- cat /etc/resolv.conf
kubectl exec dns-check -- nslookup catalog.store.svc.k8s.local
```

If a lookup fails, check the DNS Service endpoints, CoreDNS health, network policy, and kubelet's cluster domain setting. Confirm that the node can reach the DNS Pods and that the queried Service exists in the expected namespace. Avoid changing the domain while relying on cached DNS results, and restart affected Pods when they need updated resolver configuration.

Coordinate the cluster domain with any external systems that construct Service URLs, including monitoring, ingress, and service mesh components. If clients cache fully qualified names, account for their cache lifetime during a planned domain migration. Test both search-based short names and explicit fully qualified names because success with one does not prove the other is configured correctly.
