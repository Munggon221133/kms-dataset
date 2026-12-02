---
title: Reading Metrics from the Resource Metrics API
content_type: task
---

The resource metrics API provides recent CPU and memory measurements for Pods and nodes. Tools such as HorizontalPodAutoscaler use these values to compare observed usage with requested resources. Metrics are sampled measurements rather than a long-term monitoring store, so use a monitoring system for historical trends and alerting.

## Check API availability

The API is served through the aggregated API server mechanism. A cluster commonly installs Metrics Server, which reads resource usage from kubelets and publishes it to the API. Confirm that the API service is available:

```shell
kubectl get apiservices
kubectl get --raw /apis/resource-metrics.k8s.io/v1beta1
```

Starting with Kubernetes v1.21, resource metrics are exposed through `resource-metrics.k8s.io`, replacing `metrics.k8s.io`. A client that addresses the API group directly must use the new group name. Ensure the aggregation layer and APIService registration agree; changing only a client request does not install or configure a metrics provider.

## Query node and Pod usage

The kubectl top commands present a convenient view of current measurements:

```shell
kubectl top nodes
kubectl top pods -A --sort-by=cpu
```

A namespace-specific query can narrow the view during investigation. If the output is empty or the API is unavailable, inspect the Metrics Server deployment, its APIService condition, network access to kubelets, and certificate configuration. Measurements may take time to appear after installation or after a workload starts.

The API reports resource quantities in Kubernetes units. CPU values represent usage over a sampling window, while memory reflects working set estimates. Results can differ from container runtime dashboards because the collection interval and accounting source may differ. Compare like measurements and avoid treating a single sample as a complete diagnosis.

## Connect metrics to autoscaling

A HorizontalPodAutoscaler can use CPU utilization relative to container requests. If requests are absent, utilization cannot be computed as expected for that container. For example, configure a Deployment with realistic CPU requests and create an autoscaler against it:

```shell
kubectl autoscale deployment web --cpu-percent=60 --min=2 --max=10
kubectl get hpa
```

An HPA needs metrics from the resource metrics API and sufficient time for its control loop to observe samples. Scaling also depends on scheduling capacity, replica limits, and stabilization behavior. A working `kubectl top` command is useful for a quick check, but it does not replace application metrics such as request latency, queue depth, or error rate when selecting scaling signals.

Metrics Server is intended to provide basic, recent resource measurements, not detailed profiling. For diagnosing gradual memory growth or intermittent CPU saturation, correlate its samples with a monitoring system that retains time series and application-level signals.
