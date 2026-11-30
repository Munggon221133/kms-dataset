---
title: Endpoint health and traffic routing
content_type: concept
weight: 48
---

<!-- overview -->
When a Service sends traffic to Pods, something has to decide which Pods are eligible. This page describes how
endpoint health is recorded in the API, how it is derived from Pods, and what clients and proxies do with it.

<!-- body -->
## From Pod to endpoint

For every Service that has a selector, the control plane watches the matching Pods and records them as
endpoints in one or more EndpointSlices. For each Pod, the record contains the Pod IP address, the target
port, the node name and a set of conditions.

The `ready` condition maps to the Pod's `Ready` condition. A running Pod whose `Ready` condition is `True`
has `ready` set to `true` in its endpoint. A Pod whose containers fail their readiness probe has the condition
set to `False`, and its endpoint is marked accordingly.

## Terminating Pods

A Pod that has been asked to shut down keeps running until its containers exit or its grace period ends. During
that period, the `ready` condition of its endpoint is `true` as long as the Pod's own `Ready` condition remains
`True`. The endpoint stays in the EndpointSlice while the Pod drains.

The `terminating` condition is `true` for these endpoints, so a consumer that wants to treat draining Pods
differently can combine the two conditions:

| `ready` | `terminating` | Meaning |
|---------|---------------|---------|
| `true` | `false` | A healthy Pod that is serving normally. |
| `true` | `true` | A Pod that is shutting down and still reports itself ready. |
| `false` | `false` | A Pod that is running but not ready. |
| `false` | `true` | A Pod that is shutting down and not ready. |

## What proxies do with endpoints

`kube-proxy` programs rules for the endpoints that are ready. Traffic for a Service is distributed among them.
Endpoints that are not ready receive no further connections. Existing connections to an endpoint are handled by the
connection tracking table and finish on their own, or are cut when the backend closes them.

Other consumers, such as ingress controllers and service meshes, read the same slices and apply their own
policies, including weighting and zone preference.

## Readiness probes

The quality of endpoint health depends on the readiness probes in the Pod. A probe that always succeeds
makes the endpoint eligible before the application can serve requests. A probe that is too strict can remove
healthy Pods during a spike. Some guidance:

* Probe a path that exercises the dependencies the application needs to answer requests.
* Keep the probe cheap, so that it does not add to the load it is meant to protect.
* Set `initialDelaySeconds` and `failureThreshold` so that slow start-up is not mistaken for failure.

```yaml
readinessProbe:
  httpGet:
    path: /healthz
    port: 8080
  periodSeconds: 5
  failureThreshold: 3
```

## Graceful shutdown

To avoid dropped requests during shutdown, applications typically do the following:

1. Keep serving requests after receiving the termination signal, for a short period.
2. Stop accepting additional connections once that period has passed.
3. Finish in-flight requests, then exit before the grace period ends.

A `preStop` hook with a short sleep gives proxies time to react to the change in endpoint state before the
container receives the signal.

## Inspecting endpoints

```shell
kubectl get endpointslices -l kubernetes.io/service-name=example -o yaml
kubectl get pods -l app=example -o wide
```

Compare the addresses in the slices with the Pod IPs. A Pod that is missing from the slices usually does not
match the selector, or has not been assigned an IP address.

## {{% heading "whatsnext" %}}

* [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/)
* [Service](/docs/concepts/services-networking/service/)
* [Configure Liveness, Readiness and Startup Probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/)
