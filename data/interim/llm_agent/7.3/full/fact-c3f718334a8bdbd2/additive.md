---
title: Reading Release Notes for EndpointSlice API Changes
content_type: concept
weight: 20
---

<!-- overview -->
Release notes list API additions in a compact form, and an entry that touches a core networking API deserves a closer look before you act on it. This page shows how to read EndpointSlice related entries and how to check the behavior they describe on a running cluster.

<!-- body -->
## Finding relevant entries

The release notes group entries by kind, such as API change, feature and bug fix, and by the SIG that owns the change. For networking work, scan the sections for these labels:

- `SIG Network` for changes in Services, EndpointSlices, kube-proxy and DNS.
- `SIG Apps and Network` for changes that span workload and networking behavior.
- `ACTION REQUIRED` for entries that need an operator to do something before or after an upgrade.

Each entry ends with a pull request number. Follow it to read the discussion and the design notes, which usually explain the motivation in more depth than the one-line summary.

## EndpointSlice conditions

Every endpoint in an EndpointSlice has a `conditions` field. The condition names are easy to confuse, so it helps to keep the following summary in mind:

| Condition | Meaning |
|-----------|---------|
| `ready` | The endpoint is ready to receive traffic and is not terminating. |
| `serving` | The endpoint is ready to serve, and this is tracked regardless of their terminating state. |
| `terminating` | The endpoint is terminating. For Pods this is any endpoint with a deletion timestamp. |

A consumer such as a proxy or an ingress controller can combine these fields. For example, a consumer might prefer endpoints where `ready` is true, and fall back to endpoints that are `serving` and `terminating` when no ready endpoint remains. This pattern lets a workload drain connections gracefully during a rolling update.

## Inspecting conditions on a cluster

To see the conditions for a Service, list its EndpointSlices as YAML:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -o yaml
```

Look at the `endpoints` list. Each item looks similar to this:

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

A terminating Pod shows `terminating: true`. Its `ready` field is false while `serving` still reflects whether the Pod can answer requests.

## Watching the behavior during a rollout

To observe the conditions change, open one terminal and watch the slices:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -w -o yaml
```

In another terminal, delete a Pod that backs the Service:

```shell
kubectl delete pod my-service-6d9c7b-xk2lm
```

You should see the endpoint for that Pod switch to `terminating: true` before it disappears from the slice. The time it stays in that state depends on the Pod's termination grace period.

## Checking feature availability

Some conditions are only populated when the matching feature gate is enabled on the API server and the controller manager. Before you rely on a field, check the gate in the feature gates reference, and confirm on your cluster with a request like the following:

```shell
kubectl get --raw /metrics | grep -i endpointslice
```

If a field is absent from objects you read, check that your control plane components all run at a version that supports it, and that your client library does not drop unknown fields.

## Tips for operators

- Read the release notes for the version you are moving to and the versions you skip, not only the latest one.
- Search the notes for the names of the APIs you depend on. A short entry can describe a field that changes what your tooling must handle.
- Test against a staging cluster and compare the live objects with the descriptions in the notes.
- Record the pull request numbers of entries that affect you so that you can link to them from your runbooks.

## {{% heading "whatsnext" %}}

* Read the [EndpointSlice concept page](/docs/concepts/services-networking/endpoint-slices/).
* See the [release notes](/docs/setup/release/notes/).
* Learn about [version skew policy](/docs/setup/release/version-skew-policy/).
