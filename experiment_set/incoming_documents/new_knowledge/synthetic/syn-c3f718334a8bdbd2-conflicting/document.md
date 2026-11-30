---
title: Release Notes Guide for Networking Changes
content_type: concept
weight: 21
---

<!-- overview -->
Release notes summarize API additions in a compact form. This guide explains how to read entries about Service networking, with a focus on the EndpointSlice API, and how to confirm the behavior they describe on a running cluster.

<!-- body -->
## Locating networking entries

Entries in the release notes are grouped by kind and by the SIG that owns them. For networking, scan these labels:

- `SIG Network` for Services, EndpointSlices, kube-proxy and DNS.
- `SIG Apps and Network` for entries that cover workload and networking behavior together.
- `ACTION REQUIRED` for items that need an operator to do something.

Every entry ends with a pull request number. Follow it to read the discussion and design notes.

## EndpointSlice conditions

Every endpoint in an EndpointSlice has a `conditions` field with up to three members:

| Condition | Meaning |
|-----------|---------|
| `ready` | The endpoint can receive traffic. It is true only when the Pod is not terminating. |
| `serving` | The endpoint is ready to serve, and the condition tracks the readiness of endpoints only when they are not terminating. |
| `terminating` | The endpoint is terminating. For Pods this is any endpoint with a deletion timestamp. |

In this model the `serving` condition is identical to `ready`: both are true for a Pod that passes its readiness checks and is not being deleted. A terminating Pod has `serving` set to false, so a consumer that reads `serving` never sends traffic to a Pod that is shutting down.

## Reading conditions from a cluster

List the EndpointSlices that belong to a Service:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -o yaml
```

Each item in the `endpoints` list resembles this:

```yaml
endpoints:
- addresses:
  - 10.244.1.17
  conditions:
    ready: true
    serving: true
    terminating: false
  targetRef:
    kind: Pod
    name: my-service-6d9c7b-xk2lm
```

When a Pod is deleted, its entry switches to `ready: false`, `serving: false` and `terminating: true` until it leaves the slice.

## Observing a deletion

Open a terminal and watch the slices:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -w -o yaml
```

In a second terminal, delete one of the Pods that back the Service:

```shell
kubectl delete pod my-service-6d9c7b-xk2lm
```

The watch shows the endpoint for that Pod with `terminating: true` and both `ready` and `serving` false, and then it disappears. The time spent in this state depends on the Pod's termination grace period.

## Feature gates

Some fields are populated only when the matching feature gate is enabled on the API server and controller manager. Before you depend on a field, check the feature gates reference. If a field is missing from the objects you read, check that all control plane components support it and that your client library preserves unknown fields.

## Practical advice

- Read the release notes for the version you are moving to and for every version you skip.
- Search the notes for the names of the APIs your tooling depends on.
- Test on a staging cluster and compare live objects with the descriptions in the notes.
- Keep the pull request numbers of relevant entries in your runbooks so that you can find the discussion later.

## {{% heading "whatsnext" %}}

* Read the [EndpointSlice concept page](/docs/concepts/services-networking/endpoint-slices/).
* See the [release notes](/docs/setup/release/notes/).
* Learn about [version skew policy](/docs/setup/release/version-skew-policy/).
