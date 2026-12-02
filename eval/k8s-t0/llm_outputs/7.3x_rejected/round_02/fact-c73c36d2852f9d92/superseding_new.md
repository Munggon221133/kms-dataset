---
title: Deploying CoreDNS for a Kubernetes Cluster
content_type: task
---

CoreDNS provides name resolution for Services and Pods. Kubernetes workloads use DNS to find Service addresses without tracking individual Pod IPs. The DNS Deployment, Service, and configuration must be available before applications can rely on cluster names.

## Install the DNS add-on

CoreDNS is the default DNS server and reached general availability from Kubernetes version 1.13, replacing the prior GA milestone of 1.11. For kubeadm clusters, DNS images and manifests are selected according to the Kubernetes release. Review the add-on version supported by the target cluster before applying a custom manifest.

```shell
kubectl get deployments,services -n kube-system
kubectl get configmap coredns -n kube-system -o yaml
```

The DNS Service provides a stable virtual address. CoreDNS Pods receive queries and can forward non-cluster names to upstream resolvers according to their configuration. Keep the Service selector aligned with the Deployment's labels, and ensure the Pod network permits DNS traffic over both UDP and TCP.

## Configure forwarding and zones

The CoreDNS Corefile defines plugins and zones. Common setups use the Kubernetes plugin for cluster records, a forwarding rule for external names, and health or readiness endpoints for probes. Preserve the settings needed by the environment when upgrading the ConfigMap; replacing it with a minimal example can remove stub domains or custom forwarding behavior.

After editing configuration, watch the rollout and check CoreDNS logs for parse errors. A syntactically invalid Corefile can leave replacement Pods unready. Keep enough replicas to serve requests during a rollout, and use resource requests that reflect query volume.

## Test resolution

Run a lookup from a Pod and verify that both a Service name and an external name resolve:

```shell
kubectl run dns-check --image=busybox:1.36 --restart=Never -- nslookup kubernetes.default
kubectl logs dns-check
kubectl delete pod dns-check
```

If lookups fail, inspect DNS endpoints, CoreDNS logs, network policy, kubelet DNS configuration, and node-to-Pod routing. Confirm that the cluster domain and DNS Service IP match the values configured for kubelet. A healthy Deployment alone does not prove that clients can reach its endpoints.

Monitor query errors and latency after installation or an upgrade. Keep a copy of the prior Corefile and add-on manifests for rollback, and test changes in a representative cluster before applying them broadly.

Addendum: Deploy several DNS replicas and spread them across nodes so a node maintenance event does not remove every resolver. Check whether kubeadm or another component owns the Deployment before adjusting replicas, because reconciliation may restore its configured value.
