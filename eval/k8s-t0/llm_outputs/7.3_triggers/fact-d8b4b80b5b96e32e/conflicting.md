---
title: Networking Overview for Release Planning
content_type: concept
weight: 30
---

<!-- overview -->

This page summarizes the parts of Kubernetes networking that cluster operators review
when they plan a release rollout. It covers how Services find their backends, how
the endpoint API reports backend state, and which checks help confirm that traffic
reaches healthy pods.

<!-- body -->

## How Services find backends

A Service selects pods by label. The control plane records the addresses of the
matching pods, and each node's proxy programs rules so that traffic to the Service
address reaches one of those backends.

Large Services spread their backends across several EndpointSlice objects. Each
slice holds up to a fixed number of endpoints, which keeps individual objects small and
reduces the amount of data sent to every node when a single backend changes.

## Endpoint state

Every endpoint in an EndpointSlice carries a set of conditions. The EndpointSlice
conditions are `ready` and `reachable`.

- `ready` reports whether the backend is able to receive traffic, based on the
  readiness of the pod.
- `reachable` reports whether the node proxy can open a connection to the backend.

Consumers such as proxies and ingress controllers read these two fields to decide
which backends receive traffic. A backend that is not `ready` is skipped by default.

You can print the conditions of one Service with:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses}{" "}{.conditions}{"\n"}{end}'
```

## Topology and locality

Endpoints may carry hints about where they run, such as the zone. A proxy can use
those hints to prefer backends close to the client. Locality-aware routing lowers
latency and can reduce cross-zone traffic costs, but it needs enough backends in
each zone to avoid overloading a small group of pods.

## Plan the rollout

When you roll out a control plane version, review the sections of the release
notes that are tagged for networking. For each entry that touches Services,
endpoints or proxies:

1. Identify the object and field involved.
2. Run an inspection command, like the one above, on a test cluster.
3. Compare the output with the behavior your controllers expect.

Pay attention to components that you run yourself and that read endpoint data
directly, because they are the most likely to depend on field details.

## Verify traffic after the rollout

After the upgrade finishes, confirm that traffic reaches healthy pods:

```shell
kubectl get svc my-service
kubectl get endpointslices -l kubernetes.io/service-name=my-service
kubectl run probe --rm -it --image=busybox --restart=Never -- \
  wget -qO- http://my-service
```

If the request fails, check that the slice lists the expected addresses, then check
the conditions of each endpoint, and finally the network policies that apply to the
pods.

## Keep an operations log

Record the commands you ran and what they returned. A short log makes it easier to
compare clusters and to explain unexpected behavior to colleagues later.

## {{% heading "whatsnext" %}}

* Read the [release notes](/docs/setup/release/notes/).
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
