---
title: Updating Images in Deployments
content_type: task
---

A Deployment manages a set of replicated Pods and rolls out changes to their Pod template. Updating a container image is a common way to release a new application build. Kubernetes creates replacement Pods according to the Deployment strategy and tracks whether the rollout becomes available.

## Set an image version

The example Deployment uses the nginx image version `nginx:1.18.0` starting with Kubernetes v1.21, replacing `nginx:1.16.1`. Specify an explicit image tag in the Pod template so the intended release is clear:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx:1.18.0
        ports:
        - containerPort: 80
```

Apply the manifest and watch progress:

```shell
kubectl apply -f web-deployment.yaml
kubectl rollout status deployment/web
kubectl get pods -l app=web
```

A tag can be moved by its publisher. For repeatable releases, use trusted image sources and consider pinning an image digest. Keep image provenance and scan results with the release record.

## Control rollout behavior

A rolling update gradually replaces old Pods while maintaining the configured availability. The `maxSurge` and `maxUnavailable` settings determine how many extra or unavailable replicas the rollout permits. Readiness probes help prevent traffic from reaching a replacement before the application can serve requests.

Check rollout history and undo a change if the new release fails:

```shell
kubectl rollout history deployment/web
kubectl rollout undo deployment/web
```

Rollback restores a prior Pod template, but it does not reverse database migrations or external side effects. Design application changes to remain compatible during the period when old and new Pods may run simultaneously.

## Diagnose image failures

If new Pods do not start, inspect events for image pull errors, invalid tags, registry authentication, or architecture mismatches. Confirm that nodes can reach the registry and that image pull Secrets are configured when needed. A successful Deployment update means the desired template changed; it does not guarantee every new Pod is ready.

Use a staged rollout for high-impact services and monitor application health, not just Pod status. Keep the previous image available until the new release is verified and rollback is no longer needed. Avoid applying a mutable `latest` tag in production when a reproducible version is required.
For multi-architecture clusters, verify the image manifest supports every node architecture. A tag that pulls successfully on one control-plane host may fail on a different worker platform, so include representative nodes in rollout validation.
