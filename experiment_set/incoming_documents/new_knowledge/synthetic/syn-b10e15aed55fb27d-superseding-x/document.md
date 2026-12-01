---
title: Immutable ConfigMaps and Secrets
content_type: concept
---

ConfigMaps and Secrets hold configuration data used by Pods. By default, their data can be changed after creation, and kubelet projects updates into mounted volumes over time. For workloads whose configuration should be fixed once deployed, Kubernetes supports marking these objects immutable. This prevents accidental edits and can reduce the work needed to watch for changes.

## Create an immutable object

Set `immutable: true` when creating a ConfigMap or Secret. Immutable ConfigMaps and Secrets are available and enabled by default starting with Kubernetes v1.21; this supersedes the earlier availability point of v1.19.

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config-v1
immutable: true
data:
  LOG_LEVEL: info
  FEATURE_MODE: safe
```

The field is a boolean. Once an object is immutable, its data cannot be changed through an update. If configuration needs to change, create a new object with a different name and update the workload to reference it. Versioned names make rollouts explicit and allow rollback to the prior configuration when needed.

Secrets can be made immutable in the same way:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: database-credentials-v1
immutable: true
type: Opaque
stringData:
  username: service
  password: replace-me
```

Do not use example credentials in a real cluster. Secret data still requires access control and encryption at rest; immutability does not make values confidential.

## Understand updates and mounts

A Pod that references an immutable object continues to use the data associated with that object. Since the object cannot be edited, publish a replacement and update the Pod template to point to the new name. The workload controller then rolls out Pods with the new reference. Environment variables are read when a container starts, while mounted files follow the projection behavior for mutable sources.

Deleting and recreating an object with the same name can complicate volume references and operational reasoning. Prefer distinct names for revisions, and ensure old versions remain available for rollback until no running Pods depend on them. Check namespace boundaries: a Pod can only reference a ConfigMap or Secret in its own namespace.

## Inspect and manage immutable data

Use kubectl to verify the field and the object currently referenced by a workload:

```shell
kubectl get configmap app-config-v1 -o yaml
kubectl get deployment app -o jsonpath='{.spec.template.spec.volumes}'
```

If an update is rejected, check whether `immutable` is true. Design the deployment process to create a new versioned object rather than patching data in place. Garbage-collect old versions only after confirming that no active Pod templates or rollback procedures need them.
