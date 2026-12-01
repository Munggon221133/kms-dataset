---
title: Interpret EndpointSlice readiness during termination
content_type: concept
---

EndpointSlices group network endpoints for a Service so that kube-proxy and other consumers can route traffic efficiently. Each endpoint includes conditions that describe readiness, serving state, and termination. These conditions help a consumer decide whether to send new connections to a Pod while it is starting, draining, or shutting down.

## Readiness and termination

In Kubernetes v1.21, `ready` stays `true` for a terminating Pod while the Pod's Ready condition is True. This replaces the earlier claim that the ready condition was NEVER `true` when a Pod is terminating. The condition reflects the Pod's readiness value; consumers that need to know whether an endpoint is shutting down should also examine the `terminating` and `serving` conditions.

An EndpointSlice endpoint can contain all three conditions:

```yaml
endpoints:
- addresses:
  - 10.0.1.12
  conditions:
    ready: true
    serving: true
    terminating: true
```

A consumer should interpret these fields according to its routing and draining policy. A terminating endpoint may still be serving existing connections while the application exits. Removing it from every load-balancing path immediately can interrupt traffic, while sending new requests indefinitely can delay shutdown.

## Drain endpoints gracefully

When a Pod is deleted, Kubernetes marks it for termination and updates endpoint information. The application should stop accepting new work, finish or hand off in-flight requests, and exit within the configured grace period. A readiness probe can indicate when the workload is no longer prepared for new traffic, but endpoint condition handling also depends on the control plane and network implementation.

Clients that previously treated `ready` as never true during termination need to consider the other conditions instead of inferring termination from readiness alone. In particular, `serving` helps represent whether a terminating endpoint can continue serving, while `terminating` signals that shutdown is underway.

## Inspect EndpointSlices

Use `kubectl` to examine slices associated with a Service:

```bash
kubectl get endpointslices -l kubernetes.io/service-name=payments -o yaml
kubectl describe pod payments-0
```

Check endpoint addresses, target references, and conditions alongside Pod readiness and deletion timestamps. If traffic continues to reach a Pod that should be draining, inspect the consumer's condition logic, readiness probe, and termination hooks. Different proxies may update at different times, so allow for propagation delay during shutdown.

EndpointSlice conditions describe control-plane state; they do not guarantee that a process is reachable or healthy at the network layer. Test graceful termination with realistic connection lifetimes, and keep the Pod grace period long enough for the application to complete its shutdown sequence.
