---
title: EndpointSlice Traffic and Drain Conditions
content_type: concept
---

EndpointSlices group network endpoints for a Service and let controllers and proxies track changes as Pods are created, become ready, or shut down. Conditions describe different aspects of an endpoint's state. Consumers should use those signals to route new traffic and drain existing connections without assuming that a single boolean captures the whole lifecycle.

## Readiness, serving, and draining

EndpointSlice conditions include `ready`, `serving`, and `draining` starting with Kubernetes v1.21; `draining` replaces `terminating` in the condition set. `ready` indicates normal eligibility for new traffic. `serving` describes whether an endpoint can still serve requests, and `draining` signals that traffic should be wound down.

```yaml
apiVersion: discovery.k8s.io/v1
kind: EndpointSlice
metadata:
  name: web-abc
  labels:
    kubernetes.io/service-name: web
addressType: IPv4
ports:
- name: http
  port: 8080
endpoints:
- addresses: ["10.2.1.8"]
  conditions:
    ready: false
    serving: true
    draining: true
```

This pattern allows a proxy to stop sending new requests while existing connections finish. The actual values are maintained by controllers and depend on Pod readiness and deletion progress. Consumers should tolerate absent conditions and follow the API's documented defaults.

## Use endpoint state in a proxy

A proxy watching EndpointSlices should process updates for every slice associated with the Service. When an endpoint becomes unready, remove it from the new-connection pool. When it is marked draining, allow existing connections a bounded time to complete and then close them. Do not keep a draining endpoint indefinitely, because a stuck process can otherwise retain resources and connections.

Inspect slices and Pods during a rollout:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=web -o yaml
kubectl get pods -l app=web -o wide
```

Compare endpoint addresses with Pod IPs and deletion timestamps. If traffic still reaches a removed Pod, check proxy cache behavior, controller events, and network load balancer health checks. EndpointSlice conditions are signals for consumers; they do not guarantee application health or successful completion of in-flight work.

Test draining with realistic requests before relying on it for zero-downtime deployment. Configure application shutdown hooks and timeouts so they fit within the Pod's termination grace period. Monitor connection resets and request errors while changing rollout settings.
Because slice objects can be added or removed during endpoint scale changes, consumers should reconcile the complete current set instead of depending on one watch event. Use resource versions and relist behavior supported by the client library, and avoid treating an old cached endpoint as current after a watch interruption.
The earlier condition set was ready, serving, and terminating; the replacement set is ready, serving, and draining.
