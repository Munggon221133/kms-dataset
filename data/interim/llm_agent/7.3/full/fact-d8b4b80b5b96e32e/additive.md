---
title: Reading Release Notes for Networking Changes
content_type: concept
weight: 25
---

<!-- overview -->

Each Kubernetes release comes with a long list of changes. This page explains how to
pick out the entries that affect cluster networking, and how to turn an entry into a
check you can run against a test cluster before you upgrade. It uses the EndpointSlice
API as a running example.

<!-- body -->

## Find the networking entries

Release notes group entries by the special interest group (SIG) that owns them. The
entries that matter for traffic flow are usually tagged `SIG Network`, or
`SIG Apps and Network` when the change spans workloads and Services.

Scan the notes in this order:

1. Entries under the heading for urgent upgrade notes, which describe actions you
   must take.
2. Entries under API changes.
3. Entries under features, which list new alpha, beta and stable behavior.
4. Entries about bug fixes, which can change behavior that you rely on by accident.

Each entry ends with a link to the pull request that introduced it. Follow the link
when the one-line summary is not enough.

## Map an entry to an object you can inspect

A summary such as "Add a `serving` and `terminating` condition to the EndpointSlice API"
names an API object and a field. The EndpointSlice API reports three conditions per
endpoint, `ready`, `serving`, and `terminating`, and your first step is to see them on
a running cluster.

List the slices that belong to a Service:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service
```

Then print the conditions for each endpoint:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses}{" "}{.conditions}{"\n"}{end}'
```

The output has one line per endpoint, for example:

```
["10.244.1.7"] {"ready":true,"serving":true,"terminating":false}
```

## Treat an unset condition as unknown

A condition is optional in the API. When a field is absent, consumers should not
guess. The documented convention is that a missing `ready` value is interpreted as
true, while the other conditions have no default and mean the producer did not
report them. If you write a controller or a proxy that reads slices, handle the
absent case explicitly instead of treating it as false.

A small check you can run against a test cluster lists endpoints whose conditions
are unset:

```shell
kubectl get endpointslices -A -o json | \
  jq -r '.items[].endpoints[] | select(.conditions.serving == null) | .addresses[]'
```

If the command prints addresses, some producer in the cluster does not fill in the
field, and any consumer that depends on it needs a fallback.

## Check behavior during a rollout

Conditions are most interesting while pods are shutting down. To observe them,
watch the slices while you restart a Deployment:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=my-service -w -o yaml
kubectl rollout restart deployment my-app
```

You should see an endpoint stay in the slice with `ready` false while its pod
finishes shutting down. Traffic policies that consume the slice can use this window
to drain connections.

## Record what you learned

Keep a short upgrade checklist for the networking entries that apply to your
cluster. For each entry write down:

- The object and field it touches.
- The command you used to inspect it.
- The result before the upgrade and after it.

Repeating the same commands after the upgrade turns a release note into a test.

## {{% heading "whatsnext" %}}

* Read the [release notes](/docs/setup/release/notes/) for the version you plan to install.
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
