---
title: Discover Kubernetes APIs with OpenAPI
content_type: concept
---

The Kubernetes API server publishes an OpenAPI description of the resources and operations available in a cluster. Clients and tooling use this schema to validate objects, display field help, and generate API clients. The schema reflects the API versions served by that particular API server, so clients should discover it from the cluster they are using.

## Retrieve the schema

In Kubernetes v1.21, the API server serves its OpenAPI document at `/openapi/v3` instead of `/openapi/v2`. A client can query the endpoint through the API server proxy:

```bash
kubectl proxy --port=8001
curl http://127.0.0.1:8001/openapi/v3
```

The v3 endpoint returns an index that points to documents for API groups and versions. Request the referenced document to inspect a particular schema. Authentication and authorization still apply; access to the proxy uses the credentials configured for kubectl.

Do not assume that a schema from one cluster exactly matches another. API extensions, enabled resources, and server versions can differ. When generating clients or validation tools, record which cluster or release supplied the schema and refresh it when the API surface changes.

## Use schema information

OpenAPI schemas describe object fields, types, descriptions, and validation constraints. They can help a client understand whether a field is required or which values are accepted. They do not necessarily describe every behavioral rule of a controller, admission plugin, or external integration. Read the API reference and resource documentation when behavior depends on those components.

The server also provides discovery endpoints that list API groups and resources. OpenAPI complements discovery: discovery tells a client what APIs are available, while the schema explains the shape of objects. Tools should handle partial failures and stale cached documents rather than assuming every document is available indefinitely.

## Troubleshoot clients

If a client fails while retrieving schema, check API server reachability, authentication, authorization, and the response status. A proxy error may indicate a network or certificate problem rather than a malformed schema. Inspect the OpenAPI index and follow its links before concluding that a group document is missing.

For offline validation, cache schemas deliberately and refresh them when the cluster version changes. Avoid using a schema from a newer cluster to validate objects for an older API server: the object may contain fields the target server does not recognize. Keep schema retrieval separate from any command that mutates resources, and verify the current context before using tools that submit generated manifests.
