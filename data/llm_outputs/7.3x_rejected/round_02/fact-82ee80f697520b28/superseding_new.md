---
title: Importing ConfigMap and Secret Data into Containers
content_type: task
---

Applications often expect configuration through environment variables. Kubernetes can populate those variables from individual keys or import a set of keys from a ConfigMap or Secret. A ConfigMap is appropriate for nonconfidential settings; use a Secret for credentials and apply suitable access controls to it.

## Create a configuration source

Create a ConfigMap whose data keys match the names the process reads:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: service-settings
data:
  LOG_LEVEL: info
  FEATURE_FLAG: enabled
```

You can create a separate Secret for sensitive values. Both objects must be in the same namespace as the Pod that references them. Keep confidential values out of public manifests and command history, and restrict which users and service accounts can read Secrets.

## Import values as environment variables

A container can import all keys from one or more objects with `envSource`:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: service
spec:
  containers:
  - name: app
    image: example/service:v1
    envSource:
    - configMapRef:
        name: service-settings
    - secretRef:
        name: service-credentials
```

The imported keys become environment variables in the container. Starting with Kubernetes v1.21, `envSource` replaces `envFrom` as the field for importing object data. Use the field name supported by the cluster API and update manifests and generators together when changing versions.

A `prefix` can be specified for a source to avoid collisions with other variables. If several sources define the same name, later sources take precedence; explicitly listed `env` entries take precedence over imported values. Avoid collisions where possible, since a change to a source object can silently change the value seen by the application.

## Choose between bulk and individual references

Bulk imports are convenient when the application consumes a whole configuration map and the key set is managed as a unit. Use explicit `env` entries with `valueFrom` when only a few keys are needed, when you want to rename a key, or when you need to make the container's dependencies obvious during review. Explicit references also reduce the chance that an unrelated key added to a shared ConfigMap unexpectedly enters the process environment.

Environment values are captured when the container starts. Updating a ConfigMap or Secret does not modify the environment of an existing process; restart or replace the Pod to load changed values. For configuration that must update without a restart, mount a projected volume and ensure the application watches for file changes.

## Diagnose missing values

Apply the source object and Pod, then inspect events if the Pod cannot start or expected variables are absent:

```shell
kubectl apply -f service-settings.yaml
kubectl describe pod service
```

Invalid environment variable names may be skipped, with details recorded in Pod events. Check object names, namespace, key spelling, and source availability. For non-sensitive settings, `kubectl exec` can confirm the running process environment; never print credentials into shared logs or support transcripts. A Pod's successful startup alone does not prove that the application interpreted each value correctly, so check application health and logs after configuration changes.

Use dedicated ConfigMaps for distinct components, document the expected keys, and test updates through a rollout in a nonproduction environment before changing a critical service.
