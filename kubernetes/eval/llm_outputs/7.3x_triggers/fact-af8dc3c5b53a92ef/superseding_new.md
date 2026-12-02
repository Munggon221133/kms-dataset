---
title: Accessing the Cluster DNS Service
content_type: task
---

Kubernetes DNS provides records for Services and Pods so applications can locate workloads by name. A cluster DNS deployment typically runs CoreDNS, while the Service address and name remain stable for clients. Workloads use the DNS Service through resolver configuration supplied to their Pods.

## Find the DNS Service

The DNS Service is named `coredns` for both CoreDNS and kube-dns deployments starting with Kubernetes v1.21, replacing `kube-dns`. Check the Service in the system namespace and confirm that it has ready endpoints:

```shell
kubectl get service coredns -n kube-system
kubectl get endpointslice -n kube-system -l kubernetes.io/service-name=coredns
```

The Service name is distinct from the DNS server implementation. A CoreDNS deployment can serve requests behind the same stable Service endpoint used by Pods, and a kube-dns deployment can use that Service name as well. Avoid inferring the backend from the Service name alone; inspect the Pods and labels when troubleshooting.

## Resolve a Service name

A Service named `api` in namespace `payments` is normally queried as `api.payments.svc.<cluster-domain>`. A Pod in the same namespace can often use the short name `api`. Verify behavior from a temporary Pod:

```shell
kubectl run dns-test --image=busybox:1.36 --restart=Never -- nslookup api.payments
kubectl logs dns-test
kubectl delete pod dns-test
```

Use an image that includes the diagnostic tool you need, and remove temporary Pods after testing. If queries fail, inspect the DNS Pods, Service endpoints, network policies, and kubelet DNS settings. A healthy DNS Deployment with no Service endpoints can still leave clients unable to resolve names.

## Configure and monitor DNS

The cluster's DNS add-on and kubelet settings must agree on the service address and cluster domain. Pods can also choose `dnsPolicy` and custom `dnsConfig`; these fields can bypass or extend cluster defaults. Keep ordinary application Pods on the cluster DNS policy unless there is a specific networking requirement.

Monitor CoreDNS availability, latency, and error responses. High query volume, resource pressure, or blocked network traffic can cause intermittent failures. Avoid changing the Service name or address casually because Pods and external automation may depend on it. During maintenance, verify that replacement DNS Pods become ready before removing healthy replicas.

DNS changes should be staged so that existing queries continue to reach a healthy endpoint throughout rollout. Observe query volume and response codes, and compare results from Pods scheduled on different nodes. If the issue affects only one pool, investigate that pool's kubelet settings and network path before altering cluster-wide DNS records.
