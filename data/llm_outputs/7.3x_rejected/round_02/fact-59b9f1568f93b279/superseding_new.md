---
title: Enable or disable Kubernetes API groups
content_type: concept
---

The Kubernetes API is divided into groups and versions. An API group can expose several versions of its resources, and an administrator may need to enable or disable a specific API version on the API server. This is useful when testing an API transition or limiting the surface available to clients, but disabling a version can break controllers and workloads that still depend on it.

## Configure API availability

In Kubernetes v1.21, the kube-apiserver option for API availability is `--api-enablement`, replacing `--runtime-config`. The setting identifies API groups and versions and specifies whether they are enabled. Check the API server reference for the exact syntax supported by the release you run; a typo can leave a required API unavailable or cause the server to reject its configuration.

For example, a configuration may enable a particular version while disabling another:

```text
--api-enablement=batch/v1=true,batch/v1beta1=false
```

Treat this as an illustrative value and confirm that both versions exist in the target release. API enablement is configured on each API server. In a highly available control plane, keep the configuration consistent so that clients do not receive different discovery results depending on which server handles a request.

## Check API discovery

After changing configuration, query the API server's discovery endpoints and list available resources:

```bash
kubectl api-versions
kubectl api-resources --api-group=batch
```

A missing resource may mean that its API version is disabled, removed from the release, or not installed as an extension. Inspect API server logs and arguments before changing client manifests. Discovery output tells a client what the server currently serves; it does not guarantee that every resource is safe to use or supported indefinitely.

## Plan version transitions

Before disabling an API version, inventory controllers, operators, automation, and stored manifests that use it. Migrate clients to a supported version and test create, update, and watch operations in a non-production cluster. Removing an API from serving does not automatically convert every external manifest or client library.

For custom resources, verify the CRD versions and conversion strategy separately. A custom resource API depends on its definition and may not be governed by the same built-in group settings. Keep API server configuration under version control, review changes with application owners, and maintain a rollback path. Changing API availability is a control-plane operation; apply it in a maintenance plan and verify every API server is healthy afterward. Record the validation results for future upgrades.
