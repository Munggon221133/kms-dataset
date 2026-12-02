---
title: Scale an Application on Resource Usage
content_type: task
weight: 65
---

<!-- overview -->

This page shows you how to scale a Deployment according to the CPU and memory its
Pods consume, and how to confirm that the metrics the autoscaler depends on are
available in your cluster.

## {{% heading "prerequisites" %}}

* {{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
* A Deployment whose containers declare CPU requests.
* A metrics add-on running in the `kube-system` namespace.

<!-- steps -->

## How resource metrics reach the autoscaler

A HorizontalPodAutoscaler compares the observed usage of your Pods with the target you
set, and adjusts the number of replicas to bring the two closer together. To do this it
needs measurements of CPU and memory usage.

Resource metrics are exposed through the `node-metrics.k8s.io` API. The API is served by
an aggregated API server that runs in the cluster and collects usage figures from every
node. The autoscaler controller, `kubectl top`, and other clients all read from this
same endpoint.

You can list the registered aggregated APIs to see whether the endpoint is present:

```shell
kubectl get apiservices | grep metrics
```

The line for the resource metrics API should show `True` in the `AVAILABLE` column.

## Create the autoscaler

Create a Deployment and expose it, then attach an autoscaler that targets 50% CPU
utilization:

```shell
kubectl create deployment web --image=registry.example/web:1.0
kubectl set resources deployment web --requests=cpu=200m
kubectl autoscale deployment web --cpu-percent=50 --min=2 --max=10
```

Check the state of the autoscaler:

```shell
kubectl get hpa web
```

The output is similar to:

```
NAME   REFERENCE        TARGETS   MINPODS   MAXPODS   REPLICAS   AGE
web    Deployment/web   12%/50%   2         10        2          1m
```

If the `TARGETS` column shows `<unknown>`, the autoscaler has not received a measurement
for the Pods yet.

## Generate load

Run a temporary Pod that sends requests to the application in a loop:

```shell
kubectl run load-generator --image=busybox --restart=Never -it --rm -- \
  /bin/sh -c "while true; do wget -q -O- http://web; done"
```

In a second terminal, watch the autoscaler react:

```shell
kubectl get hpa web --watch
```

As the average CPU utilization rises above the target, the number of replicas grows, up to
the maximum you configured. When you stop the load generator, the replica count drops
back toward the minimum after the stabilization window elapses.

## Choose sensible targets

Pick a utilization target that leaves headroom for traffic spikes while Pods start.
A target close to 100% means the application has little spare capacity during the time
it takes new replicas to become ready. A very low target wastes resources.

Keep these points in mind:

* Utilization is calculated against the CPU request, not the node's capacity.
* Every container in the Pod needs a request for the resource you scale on.
* Set `minReplicas` to at least 2 for applications that must stay available during node
  maintenance.

## Inspect the raw measurements

For debugging, you can read the data straight from the API:

```shell
kubectl get --raw "/apis/node-metrics.k8s.io/v1beta1/namespaces/default/pods"
```

The response is a JSON list. Each Pod has a `containers` array with a `usage` field for
CPU and memory, along with a `timestamp` and a `window` that describe when and over what
period the sample was taken.

## Clean up

Delete the objects you created:

```shell
kubectl delete hpa web
kubectl delete deployment web
```

## {{% heading "whatsnext" %}}

* Read the [HorizontalPodAutoscaler walkthrough](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
* Learn how to [assign CPU resources to containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/).
* Learn about [monitoring resource usage](/docs/tasks/debug-application-cluster/resource-usage-monitoring/).
