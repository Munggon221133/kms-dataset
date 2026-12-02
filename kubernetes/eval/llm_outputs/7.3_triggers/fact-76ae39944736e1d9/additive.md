---
title: Consuming EndpointSlice conditions
content_type: concept
weight: 47
---

<!-- overview -->
Components that route traffic to Pods read the conditions on each endpoint in an EndpointSlice. This page
describes practical patterns for consuming those conditions and the pitfalls that clients run into. It
complements [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).

<!-- body -->
## Where conditions appear

Each endpoint in the `endpoints` list of an EndpointSlice has a `conditions` object:

```yaml
apiVersion: discovery.k8s.io/v1beta1
kind: EndpointSlice
metadata:
  name: example-abc
  labels:
    kubernetes.io/service-name: example
addressType: IPv4
ports:
  - name: http
    protocol: TCP
    port: 80
endpoints:
  - addresses:
      - "10.1.2.3"
    conditions:
      ready: true
    topology:
      kubernetes.io/hostname: node-1
```

The conditions are optional. A producer might leave a field unset, and a consumer has to decide what an
unset value means.

## Treat an unset condition as true

The API documents the `ready` condition as nullable, and states that a nil value should be interpreted as `true`.
A consumer that checks `conditions.ready == true` and treats everything else as unready will drop endpoints that
a producer chose not to annotate. Write the check as "not explicitly false".

```go
func isReady(ep discovery.Endpoint) bool {
    return ep.Conditions.Ready == nil || *ep.Conditions.Ready
}
```

## Choosing between conditions

A load balancer needs a different answer from a client that tracks drain progress:

* To decide whether to send *new* connections to an endpoint, use `ready`.
* To keep serving existing flows while a Pod shuts down, use `serving` together with `terminating`.
* To discover which endpoints are going away, use `terminating`.

As stated in the main EndpointSlice page, `ready` is NEVER `true` when a Pod is terminating.

## Working across several slices

A Service with many endpoints is split across several EndpointSlices. Consumers should:

1. List slices with the label `kubernetes.io/service-name=<service>` rather than by name.
2. Merge the endpoints of all slices before making a decision.
3. Tolerate the same endpoint appearing in two slices for a short time while the controller rebalances.

Handling duplicates by address and port avoids sending double weight to one backend.

## Watching efficiently

Watch EndpointSlices rather than polling them. A watch gives you each change as it happens, and the
resulting events are smaller than the full Endpoints object of a large Service. When a watch connection
breaks, resume from the last resource version, and fall back to a fresh list if the server reports the
version as too old.

## Debugging conditions

To inspect the conditions of a Service's endpoints:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=example -o yaml
```

To extract only the addresses and their `ready` values:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=example \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]}{"\t"}{.conditions.ready}{"\n"}{end}'
```

If an endpoint is missing from every slice, check that the Pod matches the Service selector and that it is in a
Running phase with an IP address assigned.

## Publishing not-ready addresses

Services with `spec.publishNotReadyAddresses` set to `true` request that endpoints are published whether or not
their Pods are ready. Headless Services used for peer discovery in stateful systems commonly set it, so that
members can find each other before any of them is ready.

## {{% heading "whatsnext" %}}

* [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/)
* [Service](/docs/concepts/services-networking/service/)
* [Connecting Applications with Services](/docs/concepts/services-networking/connect-applications-service/)
