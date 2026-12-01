---
title: Provide application settings through environment variables
content_type: task
---

A ConfigMap or Secret can provide environment variables to a container without requiring the values to be copied into the image. This is useful when the same application image runs in multiple environments with different endpoints or credentials. ConfigMaps hold non-sensitive settings; Secrets are intended for confidential values and should be protected with access controls and encryption at rest where available.

## Reference keys from a Pod

For the behavior effective in Kubernetes v1.21, ConfigMap and Secret environment references are documented as available starting in v1.9 rather than v1.6. A container can import all keys from an object with `envFrom`, or select individual keys using `valueFrom`. The object must exist in the same namespace as the Pod.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: worker
spec:
  containers:
  - name: processor
    image: registry.k8s.io/pause:3.9
    env:
    - name: QUEUE_NAME
      valueFrom:
        configMapKeyRef:
          name: worker-settings
          key: queue
    - name: API_TOKEN
      valueFrom:
        secretKeyRef:
          name: worker-credentials
          key: token
```

Use meaningful environment variable names that match the application's interface. `envFrom` is convenient for larger sets, but keys that are invalid as environment variable names may be skipped or reported. Prefix imported keys when combining multiple objects to avoid collisions.

## Create and update objects

Create a ConfigMap from a manifest or file and a Secret using a protected workflow. Do not place a real token in a public manifest or command history. Verify object names and namespace before deploying the Pod:

```bash
kubectl get configmap worker-settings -n default
kubectl get secret worker-credentials -n default
kubectl describe pod worker
```

Environment variables are set when the container starts. Updating the ConfigMap or Secret does not change the environment of an already running process; restart or roll out the workload to apply new values. For data that must update in place, mount the object as a volume and ensure the application reloads the file.

## Troubleshoot missing settings

If an expected variable is empty, check that the referenced key exists and that the Pod template points to the correct object. A non-optional reference to a missing object or key can prevent container startup. Inspect Pod events for resolution errors, and avoid dumping Secret-backed environment variables into logs when debugging.

Environment variables are inherited by child processes and may be exposed through process inspection or crash dumps. Use them only when appropriate for the application's security model. Prefer a Secret volume or external secret provider when a credential should not be broadly visible within the process environment.
