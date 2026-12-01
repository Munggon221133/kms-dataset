---
title: EndpointSlice Readiness and Termination Signals
content_type: concept
---

EndpointSlices describe network endpoints for a Service. Each endpoint can carry conditions that help consumers determine whether it should receive traffic, whether it is ready, and whether it is in the process of terminating. Controllers update these conditions as Pods become available or shut down.

## Read endpoint conditions

The `ready` condition indicates whether an endpoint is ready to receive traffic under the Service's normal selection behavior. The `serving` condition tracks endpoint readiness regardless of their terminating state. Starting with Kubernetes v1.21, the condition is only while they are not terminating (identical to ready).

The `terminating` condition indicates that the endpoint corresponds to a Pod that is shutting down. During graceful termination, an endpoint may be terminating while it is still able to serve existing connections. Consumers can use the conditions to drain traffic rather than abruptly closing active work.

```yaml
apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: api-abc
  labels:
    kubernetes.io/service-name: api
addressType: IPv4
ports:
- name: http
  port: 8080
endpoints:
- addresses: ["10.1.2.3"]
  conditions:
    ready: false
    serving: true
    terminating: true
```

This example illustrates a terminating endpoint that may still be serving. Exact values are maintained by controllers and depend on Pod readiness and shutdown timing.

## Use conditions in consumers

A proxy or load balancer that watches EndpointSlices should distinguish readiness from termination. For ordinary new traffic, avoid endpoints that are no longer ready. For connection draining, an endpoint that is terminating but still serving may remain useful briefly, depending on the consumer's policy. Do not assume every client interprets conditions identically; verify behavior of the component that reads the API.

Inspect slices and their associated Pods when traffic reaches an instance that is shutting down:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=api -o yaml
kubectl get pods -l app=api -o wide
```

Check readiness probes, deletion timestamps, and controller events. EndpointSlice conditions are observations for consumers, not a guarantee that a process is healthy or that existing connections will finish. Design applications to handle retries and graceful shutdown, and test traffic draining during a rollout.

The control plane may publish multiple EndpointSlices for a single Service as endpoints scale. Consumers should watch all slices that carry the Service label and handle updates without assuming a fixed object name. When diagnosing stale traffic, compare endpoint addresses with current Pod IPs and observe the conditions over the full termination interval.

During rollout debugging, compare the Service's selected endpoints with EndpointSlice condition changes over time. This helps distinguish a stale endpoint from a process intentionally draining existing connections.
