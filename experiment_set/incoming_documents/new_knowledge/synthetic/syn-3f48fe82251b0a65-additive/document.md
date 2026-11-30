---
title: Discovering the Kubernetes API
content_type: concept
weight: 25
---

<!-- overview -->

Clients that talk to the Kubernetes API often need to find out which resources the
cluster serves and what their schemas look like. This page describes the discovery
mechanisms that the API server offers and some practical ways to use them.

<!-- body -->

## Two kinds of discovery

The API server publishes two complementary sets of information:

* **API discovery** lists the API groups, versions and resources that are served.
* **Schema information** describes the fields of each resource, using OpenAPI.

Tools such as `kubectl` read both. The discovery endpoints tell the client which
resource names exist, and the schema tells it what the objects contain.

## API discovery endpoints

The list of core resources is available at `/api`, and the list of named groups is
available at `/apis`. Each group version has its own endpoint that returns a list of
resources.

```shell
kubectl get --raw /apis | head -c 400
kubectl get --raw /apis/apps/v1
```

The second command returns a document that names each resource in `apps/v1`, tells you
whether the resource is namespaced, and lists the verbs it supports and its short names.

You can print the same information in a human-readable form with:

```shell
kubectl api-resources
kubectl api-versions
```

## Reading the schema

The API server serves an OpenAPI spec via the `/openapi/v2` endpoint. You can fetch it
through `kubectl`, which takes care of authentication for you:

```shell
kubectl get --raw /openapi/v2 > openapi.json
```

The document is large on a cluster with many CustomResourceDefinitions, because their
schemas are merged into it. If you only need one resource, `kubectl explain` is more
convenient:

```shell
kubectl explain deployment.spec.strategy
```

### Caching the document

The response carries an `ETag` header. A client that fetches the spec repeatedly can send
that value back in an `If-None-Match` header, and the server replies with
`304 Not Modified` when the schema has not been modified. Many client libraries use this
to avoid downloading the whole document every time a command runs. The `kubectl` command
keeps a local cache of discovery and schema data under `~/.kube/cache` for the same reason.

### Choosing a serialization

Besides JSON, the server can return the spec in a binary protobuf form when the client
asks for it with an `Accept` header. The protobuf form is smaller and faster to parse, so
it suits long-running controllers that load the schema at startup.

## Using the schema in practice

### Client-side validation

When you run `kubectl apply` or `kubectl create`, the client checks your manifest against
the schema and reports unknown fields. You can switch this off with `--validate=false`,
but doing so means that a misspelled field name is silently dropped.

### Generating clients

Because the schema is machine-readable, you can generate typed clients, documentation or
mock servers from it. Code generators for several languages accept the OpenAPI document
as input.

### Custom resources

When you add a CustomResourceDefinition that has a structural schema, the API server
includes that schema in the published document after the definition is established.
Clients that cache the document pick up the schema of the custom resource the next time
they refresh.

## Things to keep in mind

* Reading the schema requires authorization like any other request. In a default cluster,
  the built-in `system:discovery` ClusterRole grants this to authenticated users.
* The schema describes the API surface of the particular server you ask. In a cluster
  that runs several API server versions during an upgrade, the answers can differ between
  servers.
* Aggregated APIs publish their own schemas, which the main API server merges into the
  document it returns.

## {{% heading "whatsnext" %}}

* Read the [Kubernetes API overview](/docs/concepts/overview/kubernetes-api/).
* Learn about [API groups and versioning](/docs/reference/using-api/#api-versioning).
* Learn about [CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
