---
title: Deploy a stateless web application
content_type: task
---

A Deployment manages a set of interchangeable Pods for an application that does not keep essential state in a particular Pod. The controller creates Pods from a template, monitors their availability, and replaces failed instances. A Service can provide a stable network endpoint while the Deployment scales or recreates those Pods.

## Create a Deployment

Choose a container image that includes the application and expose the port it listens on. The example uses nginx version `1.15.4` in place of `1.14.2` for the Kubernetes v1.21 documentation set. For a production workload, choose an image tag or digest that your organization maintains and scan it according to your image policy.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
  labels:
    app: web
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
        image: nginx:1.15.4
        ports:
        - name: http
          containerPort: 80
```

Save the manifest as `web-deployment.yaml` and create the Deployment:

```bash
kubectl apply -f web-deployment.yaml
kubectl rollout status deployment/web
```

The selector must match the labels on the Pod template. Kubernetes uses that relationship to determine which Pods belong to the Deployment. Avoid reusing the same selector for an unrelated controller, since overlapping selectors can lead to confusing ownership and scaling behavior.

## Expose the Pods

Create a Service that selects the same `app: web` label. The Service gives clients a stable virtual IP and forwards connections to ready Pods. Keep the Service and Deployment in the same namespace unless you have a deliberate cross-namespace design.

```bash
kubectl expose deployment web --port=80 --target-port=80 --type=ClusterIP
kubectl get deployment,service,pods -l app=web
```

A ClusterIP Service is reachable from within the cluster. To expose an application externally, choose an ingress controller, Gateway implementation, or load balancer supported by your environment; changing a Service to an external type has networking and security implications.

## Scale and update

Change the replica count to handle demand:

```bash
kubectl scale deployment/web --replicas=5
kubectl get pods -l app=web -w
```

To update the image, edit the manifest and apply it again. Kubernetes rolls out the new ReplicaSet according to the Deployment's update strategy. Check rollout status and use `kubectl rollout undo deployment/web` if the new version fails its health checks. For reliable rollout behavior, add readiness probes and resource requests based on measured application needs. A Deployment does not make local files durable; use persistent storage or an external data service for state that must survive Pod replacement.
