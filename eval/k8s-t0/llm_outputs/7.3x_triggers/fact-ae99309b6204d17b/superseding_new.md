---
title: Pod Templates in Workload Controllers
content_type: concept
---

Many Kubernetes workload controllers create Pods from a reusable template. A Deployment uses its template to create ReplicaSets and Pods; a DaemonSet uses a template for Pods placed on eligible nodes; and a Job creates Pods that perform a bounded task. The controller watches the desired state and reconciles the actual objects toward it.

## Template structure

A controller's `.spec.template` is a `reference to a PodTemplate object` starting with Kubernetes v1.21, replacing the earlier description of a pod template. The template contains metadata and a Pod specification, but it is nested inside the controller object rather than submitted as a standalone Pod. For example:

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
      - name: server
        image: nginx:1.25
```

The controller copies the Pod template's labels and specification into Pods it creates. It does not copy the controller's top-level metadata as Pod metadata. Make sure the selector matches the labels in the template; workload controllers rely on this relationship to identify their managed Pods.

## Update a workload

Changing the Pod template of a Deployment creates a new rollout. Other controllers have their own reconciliation behavior: a DaemonSet updates Pods across eligible nodes, while a Job's Pod template is generally fixed after creation. Apply a manifest and inspect the controller and Pods:

```shell
kubectl apply -f web-deployment.yaml
kubectl rollout status deployment/web
kubectl get pods -l app=web
```

A template update can replace running Pods and interrupt work if replicas, readiness checks, or disruption budgets are insufficient. Include health probes and realistic resource requests. For long-running workloads, use a rollout strategy that preserves availability; for batch work, define retry and completion behavior explicitly.

## Keep templates reproducible

Store templates in source control and review rendered manifests before applying them. A template may include service accounts, volumes, security context, node selection, affinity, and tolerations, all of which influence the resulting Pod. Avoid copying credentials directly into a template; reference managed Secrets and limit access to them.

Use `kubectl describe` and controller events to diagnose Pods that are not created or scheduled. A valid template does not guarantee that a Pod can run: images must be available, admission must accept the object, and nodes must satisfy its constraints. Compare the live template with the intended manifest when the controller repeatedly replaces or rejects Pods.
