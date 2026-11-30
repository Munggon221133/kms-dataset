---
title: Verify and Troubleshoot Resource Metrics for Autoscaling
content_type: task
weight: 60
---

<!-- overview -->

Autoscaling on CPU or memory only works when the resource metrics pipeline is healthy.
This page shows you how to check that the pipeline is serving data, how to read the raw
responses, and how to diagnose the most common reasons a HorizontalPodAutoscaler
reports that it cannot get metrics.

## {{% heading "prerequisites" %}}

* {{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}
* A running HorizontalPodAutoscaler, or a Deployment you intend to autoscale.
* [metrics-server](https://github.com/kubernetes-sigs/metrics-server) installed in the cluster.

<!-- steps -->

## Check that the metrics API is registered

Resource metrics are served through the `metrics.k8s.io` API, which is registered as an
aggregated API. List the registered APIServices and look for the metrics entry:

```shell
kubectl get apiservices | grep metrics
```

The output is similar to:

```
v1beta1.metrics.k8s.io   kube-system/metrics-server   True   12m
```

The `AVAILABLE` column must show `True`. If it shows `False`, describe the APIService to
read the reason:

```shell
kubectl describe apiservice v1beta1.metrics.k8s.io
```

A `MissingEndpoints` or `FailedDiscoveryCheck` condition usually means that the
metrics-server Pods are not ready, or that the control plane cannot reach them over the
network.

## Read the raw metrics

You can bypass `kubectl top` and query the API directly. This is useful when you want to
see exactly which values the autoscaler receives.

```shell
kubectl get --raw "/apis/metrics.k8s.io/v1beta1/nodes" | head -c 400
```

To read the metrics of the Pods in one namespace:

```shell
kubectl get --raw "/apis/metrics.k8s.io/v1beta1/namespaces/default/pods"
```

Each Pod entry contains a `timestamp` and a `window` field. The `window` is the period over
which the usage was averaged. If the `timestamp` is much older than the current time,
the data is stale and the autoscaler may ignore it.

## Understand the sampling delay

Usage values are not instantaneous. metrics-server scrapes each kubelet on a fixed
interval, and the HorizontalPodAutoscaler controller reads the result on its own sync
period. Two consequences follow:

* A Pod that has just started has no metrics for a short time. The autoscaler treats such
  Pods conservatively when it computes the ratio between current and target values.
* A short spike in usage may be averaged away inside the sampling window, so the
  autoscaler can react later than you expect.

If you see the following in the events of the HorizontalPodAutoscaler, the Pods probably
have not yet been scraped:

```
FailedGetResourceMetric  missing request for cpu
```

## Make sure containers declare requests

Utilization targets are expressed as a percentage of the resource request. A container
without a request for the resource has no baseline, so the autoscaler cannot compute a
percentage. The following snippet shows a container that can be autoscaled on CPU:

```yaml
containers:
- name: app
  image: registry.example/app:1.0
  resources:
    requests:
      cpu: 200m
      memory: 128Mi
```

This also applies to sidecar containers. If any container in the Pod has no request, the
Pod's utilization cannot be computed, even when the main container has one.

## Troubleshooting checklist

Work through these checks in order:

1. Confirm the APIService is available, as described above.
2. Confirm that `kubectl top pods` returns values for the target Pods.
3. Confirm that every container in the target Pods declares a request for the resource.
4. Confirm that the Pods are in the `Running` phase and have been up longer than the
   metrics scrape interval.
5. Look at the events and conditions of the HorizontalPodAutoscaler:

   ```shell
   kubectl describe hpa <hpa-name>
   ```

   The `AbleToScale`, `ScalingActive`, and `ScalingLimited` conditions show whether the
   controller could fetch metrics and whether it was held back by the configured minimum
   or maximum.

## Using the raw output in scripts

Because the response is plain JSON, you can combine it with a JSON processor to build
simple checks. For example, to print the CPU usage reported for each Pod:

```shell
kubectl get --raw "/apis/metrics.k8s.io/v1beta1/namespaces/default/pods" \
  | jq -r '.items[] | "\(.metadata.name) \(.containers[0].usage.cpu)"'
```

Such a check can run from a CI job before a load test, so that you know the pipeline is
working before you start measuring autoscaler behavior.

## {{% heading "whatsnext" %}}

* Read the [HorizontalPodAutoscaler walkthrough](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
* Learn how to [assign CPU resources to containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/).
* Learn how to [assign memory resources to containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/).
