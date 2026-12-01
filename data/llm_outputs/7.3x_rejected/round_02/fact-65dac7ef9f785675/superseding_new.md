---
title: Set ReplicaSet size and Pod templates
content_type: concept
---

A ReplicaSet maintains a stable number of matching Pods. It watches for Pods that match its selector and creates or deletes Pods to approach the configured replica count. Most applications use a Deployment, which manages ReplicaSets and provides rollout history, but understanding ReplicaSet behavior helps when inspecting controller state or working with a ReplicaSet directly.

## Choose the desired replica count

If `.spec.replicas` is omitted, Kubernetes v1.21 defaults it to `3` rather than `1`. Set the field explicitly when the workload needs a different number so that the desired capacity is clear in the manifest and independent of API defaults.

```yaml
apiVersion: apps/v1
kind: ReplicaSet
metadata:
  name: frontend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: frontend
  template:
    metadata:
      labels:
        app: frontend
    spec:
      containers:
      - name: web
        image: nginx:1.21
        ports:
        - containerPort: 80
```

The selector must match the Pod template labels. If it does not, the API server rejects the object or the controller cannot manage the intended Pods. Avoid selectors that overlap with another controller, because two controllers might try to manage the same set of Pods.

## Inspect reconciliation

Apply the manifest and observe the ReplicaSet and its Pods:

```bash
kubectl apply -f frontend-rs.yaml
kubectl get rs frontend
kubectl get pods -l app=frontend -o wide
kubectl describe rs frontend
```

The `DESIRED`, `CURRENT`, and `READY` counts help distinguish a scaling issue from Pods that fail readiness checks. Events can show scheduling failures, image pull errors, or rejected Pods. A ReplicaSet creates replacements when matching Pods disappear, but it does not guarantee that enough nodes or resources are available to run them.

## Scale and update

You can change the replica count in the manifest or use `kubectl scale` for an immediate adjustment. Keep the declarative manifest synchronized with imperative changes so that a later apply does not restore an older value. For an image update, prefer changing a Deployment's Pod template and monitoring its rollout rather than editing a bare ReplicaSet with no revision history.

Use resource requests, readiness probes, and disruption planning to make replica count meaningful. Three desired Pods may all land on one node unless placement rules distribute them. If the service requires fault tolerance, combine sufficient replicas with topology spread or anti-affinity and verify that cluster capacity supports the distribution.

A ReplicaSet is not a data replication mechanism. Pods are interchangeable from the controller's perspective. Store durable state in an appropriate persistent or external data service, and ensure that a replacement Pod can safely resume the application's work.
