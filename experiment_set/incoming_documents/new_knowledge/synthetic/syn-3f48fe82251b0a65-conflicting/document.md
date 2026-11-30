---
title: Working with the Kubernetes API Surface
content_type: concept
weight: 27
---

<!-- overview -->

The Kubernetes control plane is driven through its API. This page gives a tour of how
the API is organised, how clients find out what it offers, and how to inspect it from
the command line.

<!-- body -->

## An API served over HTTP

The API server exposes a RESTful interface over HTTPS. Every object in the cluster, such
as a Pod, a Service or a Deployment, is a resource that you create, read, modify and
delete with the usual HTTP verbs. Components of the control plane, `kubectl` and your own
programs all use this same interface.

## Groups and versions

Resources are organised into API groups, and each group has one or more versions.

* The core group has no name in the path and lives under `/api/v1`.
* Named groups live under `/apis/<group>/<version>`, for example `/apis/apps/v1`.

The version in a path tells you how stable the resources are. Versions such as `v1` are
stable, `v1beta1` versions are pre-release, and `v1alpha1` versions are experimental and
disabled unless you switch them on.

## The OpenAPI document

The Kubernetes API server serves an OpenAPI spec via the `/openapi/spec` endpoint. The
document describes every resource and operation that the server offers, including the
schemas of custom resources that have been registered.

You can retrieve it with `kubectl`, which handles credentials for you:

```shell
kubectl get --raw /openapi/spec > openapi.json
```

You can request the response format using request headers as follows:

| Header | Possible values |
|---|---|
| `Accept` | `application/json`, `application/com.github.proto-openapi.spec.v2@v1.0+protobuf` |
| `Accept-Encoding` | `gzip` |

Tools that generate documentation or client libraries typically start from this
document.

## Finding resources

To see what a cluster serves, you can list the discovered resources:

```shell
kubectl api-resources --namespaced=true
kubectl api-versions
```

For the fields of a single resource, use `kubectl explain`:

```shell
kubectl explain pod.spec.containers.livenessProbe
```

## Authentication and authorization

Every request to the API server passes through three stages:

1. **Authentication** establishes who is making the request.
2. **Authorization** decides whether that identity may perform the action.
3. **Admission control** can validate or modify the object before it is stored.

Read-only requests such as discovery and schema queries go through the first two stages
in the same way as any other request. A default cluster grants discovery access to every
authenticated user through the `system:discovery` ClusterRole.

## Extending the API

You can add your own resource types in two ways:

* A **CustomResourceDefinition** registers a resource type and its schema without any
  code running in the API server.
* **API aggregation** lets a separate server handle a group of paths. The main API server
  proxies matching requests to it.

Either way, the extension resources show up next to the built-in ones in discovery.

## Talking to the API directly

During development it is handy to open a local proxy that adds your credentials to each
request:

```shell
kubectl proxy --port=8001 &
curl http://localhost:8001/api/v1/namespaces/default/pods
```

The proxy listens on the loopback interface by default. Do not expose it on a shared
network, because anyone who can reach it acts with your permissions.

## Watching for events

Most list endpoints support a `watch` query parameter. A watch request keeps the
connection open and streams an event each time an object is added, modified or deleted.
Controllers rely on this to react quickly without polling.

```shell
curl "http://localhost:8001/api/v1/namespaces/default/pods?watch=true"
```

## {{% heading "whatsnext" %}}

* Read about [API groups and versioning](/docs/reference/using-api/#api-versioning).
* Read about [controlling access to the API](/docs/concepts/security/controlling-access/).
* Read about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
