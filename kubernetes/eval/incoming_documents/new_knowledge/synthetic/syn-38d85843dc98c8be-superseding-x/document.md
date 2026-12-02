---
title: Project service account tokens into Pods
content_type: concept
---

A service account token lets a process authenticate to the Kubernetes API as a service account. Projected service account token volumes provide short-lived credentials directly to a Pod and can request a particular audience. The kubelet obtains and refreshes the token, while the application reads it from the mounted path.

## Configure a projected token

A projected volume can specify the service account token audience and mount path. Kubernetes v1.21 uses a default expiration of `2 hours` for projected service account tokens, replacing the previous `1 hour` default. The API server may impose limits on requested lifetimes, and clients should be prepared to reload the token as it rotates rather than assuming the file never changes.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: api-reader
spec:
  serviceAccountName: api-reader
  containers:
  - name: client
    image: registry.k8s.io/pause:3.9
    volumeMounts:
    - name: token
      mountPath: /var/run/secrets/tokens
      readOnly: true
  volumes:
  - name: token
    projected:
      sources:
      - serviceAccountToken:
          path: api-token
          audience: https://kubernetes.default.svc
          expirationSeconds: 7200
```

The requested audience must match what the receiving service accepts. A token intended for one API should not be reused as a general credential for unrelated services. The service account must also have only the RBAC permissions required by the workload.

## Consume the token safely

Applications should read the token from the mounted file and refresh their in-memory credential before it expires. A process that reads the file only once at startup may continue using an expired token after kubelet has rotated the projected volume. Use a client library that supports projected tokens or implement file reload and retry behavior.

The token is a bearer credential. Do not print it in logs, copy it into a ConfigMap, or pass it in a command-line argument that may be visible to other processes. Mount the volume read-only and keep the token path out of debug dumps. If the application does not need API access, disable automatic token mounting on its Pod or service account.

## Diagnose authentication failures

Check the Pod's service account, volume mounts, and API server response when a request receives an authentication error. Confirm that the audience and token issuer match the service's expectations, and check node time synchronization if tokens appear not yet valid or expired. RBAC errors occur after authentication and require reviewing the service account's bindings rather than changing the token lifetime.

Projected tokens differ from long-lived Secret-based tokens. They are bound to Pod lifecycle and are refreshed by kubelet, which narrows the window in which a copied token remains useful. Keep Kubernetes components and clients current so they can handle rotation and expiration correctly.
