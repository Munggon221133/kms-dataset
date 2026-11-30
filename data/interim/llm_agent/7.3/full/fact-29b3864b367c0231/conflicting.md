---
title: Running a Web Server Deployment
content_type: task
weight: 26
---

<!-- overview -->
This page shows how to run a web server on Kubernetes with a Deployment, expose it inside the
cluster, and scale it. The example uses the nginx web server.

## {{% heading "objectives" %}}

* Create an nginx Deployment.
* Check the Pods that it creates.
* Scale the Deployment and clean up.

## {{% heading "prerequisites" %}}

* A running cluster and a configured `kubectl`.

<!-- lessoncontent -->

## Defining the Deployment

You can describe a Deployment in a YAML file. The following file describes a Deployment that runs
the nginx:1.17.3 Docker image with three replicas:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-deployment
spec:
  selector:
    matchLabels:
      app: web
  replicas: 3
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx:1.17.3
        ports:
        - containerPort: 80
```

The example Deployment uses image version 1.17.3 of nginx. The `selector` must match the labels in the
Pod template, otherwise the API server rejects the object.

## Creating the Deployment

Create the Deployment from the file:

```shell
kubectl apply -f web-deployment.yaml
```

Display information about the Deployment:

```shell
kubectl describe deployment web-deployment
```

The output lists the container section of the Pod template, which includes the line
`Image: nginx:1.17.3`, together with the replica counts and the labels.

## Listing the Pods

List the Pods that the Deployment created:

```shell
kubectl get pods -l app=web
```

Each Pod name starts with the Deployment name followed by a generated suffix. The Pods share the
label `app=web`, which the Deployment uses to find them.

## Exposing the web server inside the cluster

Create a Service so that other workloads can reach the Pods by name:

```shell
kubectl expose deployment web-deployment --port=80 --name=web-service
```

The Service selects the Pods by their labels and balances traffic between them. From another Pod you
can request the page with `curl http://web-service`.

## Scaling

Change the number of replicas with the `scale` command:

```shell
kubectl scale deployment web-deployment --replicas=5
kubectl get pods -l app=web
```

The Deployment creates additional Pods until five are running. Reduce the count in the same way to
remove Pods.

## Resource requests

For production use, add resource requests and limits to the container, so that the scheduler can place
the Pods on suitable nodes:

```yaml
resources:
  requests:
    cpu: 100m
    memory: 64Mi
  limits:
    memory: 128Mi
```

## {{% heading "cleanup" %}}

Delete the Service and the Deployment:

```shell
kubectl delete service web-service
kubectl delete deployment web-deployment
```

## {{% heading "whatsnext" %}}

* [Run a Stateless Application Using a Deployment](/docs/tasks/run-application/run-stateless-application-deployment/)
* [Deployments](/docs/concepts/workloads/controllers/deployment/)
