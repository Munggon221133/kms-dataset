# 7.4 check items, chunk 07 (25 items)

## Item 4694be2082

### Existing text (from `tasks/administer-cluster/cpu-management-policies.md`)

```markdown
This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
But the container's resource limit for the CPU resource is a fraction. It runs in
the shared pool.
```

### New page

````markdown
---
title: Inspecting Pod QoS Classes on a Node
content_type: task
weight: 95
---

<!-- overview -->

Kubernetes assigns every Pod a Quality of Service (QoS) class. The kubelet uses the class to
decide which Pods to protect and which to evict when a node runs short of resources. This page shows how to
find the class of a Pod, how to list Pods by class, and how the class affects node behavior.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## The three classes

* `Guaranteed`: every container has memory and CPU requests and limits, and requests are
  equal to limits. A Pod that meets this is in the `Guaranteed` QoS class.
* `Burstable`: at least one container has a request or limit, but the Pod does not meet the
  `Guaranteed` criteria.
* `BestEffort`: no container has any request or limit.

The class is derived by the API server when the Pod is created. You cannot set it directly.

## Read the class of one Pod

The class is stored in the Pod status:

```shell
kubectl get pod <pod-name> -o jsonpath='{.status.qosClass}{"\n"}'
```

The `describe` output shows the same value in the `QoS Class` line:

```shell
kubectl describe pod <pod-name> | grep "QoS Class"
```

## List all Pods with their class

To see the distribution across a namespace, print a custom column:

```shell
kubectl get pods -n <namespace> \
  -o custom-columns=NAME:.metadata.name,QOS:.status.qosClass
```

Add `--all-namespaces` to include the whole cluster. If you only need the Pods of one class,
pipe the output through `grep`:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,NAME:.metadata.name,QOS:.status.qosClass \
  | grep BestEffort
```

## Check the class on the node

The kubelet places the containers of each Pod into a cgroup directory that reflects the class. On a
node that uses the cgroupfs driver with cgroup v1, you find them under the `kubepods` hierarchy:

```shell
ls /sys/fs/cgroup/memory/kubepods/
ls /sys/fs/cgroup/memory/kubepods/burstable/
ls /sys/fs/cgroup/memory/kubepods/besteffort/
```

`Guaranteed` Pods sit directly below `kubepods`, `Burstable` Pods in the `burstable` directory and
`BestEffort` Pods in the `besteffort` directory. This layout lets the kernel apply
different limits to each class as a group.

## How the class affects the node

* **Eviction order.** Under memory or disk pressure, `BestEffort` Pods are considered first, then
  `Burstable` Pods that use more than they requested. `Guaranteed` Pods are evicted last.
* **OOM score.** The kubelet sets the `oom_score_adj` of containers by class. `Guaranteed` containers receive
  a strongly negative value, so the kernel kills them last. `BestEffort` containers receive the highest value.
* **CPU shares.** CPU requests translate to cgroup CPU shares, which decide how contended CPU time is divided.

You can read the score of a running process on the node:

```shell
cat /proc/<pid>/oom_score_adj
```

## Init containers and the class

The class of a Pod takes its init containers into account too. For `Guaranteed`, every init
container needs requests and limits for CPU and memory, in addition to the app containers.
A single init container without them moves the Pod to `Burstable`.

This catches people out when they add a small init container to a Pod that was in the
`Guaranteed` class, and then see the class change to `Burstable`.

## Troubleshooting

* **A Pod you expected to be `Guaranteed` is `Burstable`.** Check that all containers, including
  init and sidecar containers, define both CPU and memory values.
* **A LimitRange modifies the Pod.** Defaults set by a LimitRange are applied at admission and can
  change the class. Review the LimitRange objects in the namespace.
* **The class does not change after you edit a running Pod.** Resource requests of a running
  Pod cannot be edited, so create the Pod again with the intended values.

## {{% heading "whatsnext" %}}

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
* [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/)
* [Control CPU Management Policies on the Node](/docs/tasks/administer-cluster/cpu-management-policies/)

````

## Item abdf7c9e7a

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md`)

```markdown
In v1.15.0, kubeadm introduced preliminary support for `kubeadm upgrade node` phases.
Phases for other `kubeadm upgrade` sub-commands such as `apply`, could be added in the
following releases.
```

### New page

````markdown
---
title: Running Upgrade Steps on Nodes with kubeadm
content_type: concept
weight: 95
---

This page gives practical guidance for upgrading secondary control-plane nodes
and worker nodes with `kubeadm`, including how to run individual upgrade steps
with the `kubeadm upgrade node` phases and how to check each step afterwards.

## Before you begin

* Upgrade the primary control-plane node first with `kubeadm upgrade apply`.
  The `apply` sub-command has to be run on the primary control-plane node and
  does not have phases of its own.
* Make sure that you can reach every node over SSH and that you have root
  privileges on it.
* Read the release notes of the target version and note any manual steps.
* Back up the contents of `/etc/kubernetes` and the etcd data on control-plane
  nodes.

## Why run the steps separately

`kubeadm upgrade node` runs a sequence of steps on one node. Preliminary
support for running these steps one at a time was introduced in v1.15.0. Running them
separately is useful when:

* you need to pause between steps to take a snapshot of the node;
* a step failed and you want to repeat it without repeating the earlier ones;
* a configuration management tool owns one of the steps, for example the
  `kubelet` configuration, and you want to skip it.

## List the available phases

To list the phases that your version of `kubeadm` supports, ask for help on
the phase command:

```shell
kubeadm upgrade node phase --help
```

On a control-plane node the list includes `preflight`, `control-plane` and
`kubelet-config`. On a worker node only the steps that apply to workers are
used.

## Example: upgrade a worker node step by step

1. Drain the node from a machine that has `kubectl` access:

    ```shell
    kubectl drain <node-name> --ignore-daemonsets
    ```

2. On the node, run the preflight checks only:

    ```shell
    sudo kubeadm upgrade node phase preflight
    ```

3. Upgrade the `kubelet` configuration of the node:

    ```shell
    sudo kubeadm upgrade node phase kubelet-config
    ```

4. Upgrade the `kubelet` and `kubectl` packages with your package manager and
   restart the service:

    ```shell
    sudo systemctl daemon-reload
    sudo systemctl restart kubelet
    ```

5. Make the node schedulable again:

    ```shell
    kubectl uncordon <node-name>
    ```

## Example: upgrade a secondary control-plane node

On a secondary control-plane node, run the same preflight step, then upgrade
the control plane static Pods and the `kubelet` configuration:

```shell
sudo kubeadm upgrade node phase preflight
sudo kubeadm upgrade node phase control-plane
sudo kubeadm upgrade node phase kubelet-config
```

The `control-plane` phase rewrites the static Pod manifests in
`/etc/kubernetes/manifests`. The `kubelet` notices the changed files and
restarts the components, so wait until the Pods are `Running` before you
continue.

## Verify each step

After each step, check the state of the node:

```shell
kubectl get nodes
kubectl get pods -n kube-system -o wide
```

For control-plane nodes also confirm that the component images carry the
expected version:

```shell
kubectl get pods -n kube-system -l tier=control-plane \
  -o custom-columns=NAME:.metadata.name,IMAGE:.spec.containers[0].image
```

## Troubleshooting

* **A preflight error blocks the upgrade.** Read the message. If you have
  decided that the condition is safe, rerun the step with
  `--ignore-preflight-errors` and name the specific check.
* **A step reports that it cannot find the cluster configuration.** The node
  must be able to read the `kubeadm-config` ConfigMap, so verify that the
  `kubelet` configuration on the node points to a reachable API server.
* **A step fails halfway.** Phases can be repeated. Fix the cause and run the
  same phase again.

{{< note >}}
Do not skip a step unless another tool performs the same work. A node
that is missing one of the steps can run with a mix of old and upgraded
components.
{{< /note >}}

## {{% heading "whatsnext" %}}

* Read the `kubeadm upgrade` reference for the full list of sub-commands.
* Review the version skew policy before you plan a multi-minor upgrade.
* Learn how to certificate renewal interacts with upgrades.

````

## Item 09794b3bb8

### Existing text (from `tasks/run-application/horizontal-pod-autoscale-walkthrough.md`)

```markdown
Notice that the `targetCPUUtilizationPercentage` field has been replaced with an array called `metrics`.
The CPU utilization metric is a *resource metric*, since it is represented as a percentage of a resource
specified on pod containers. Notice that you can specify other resource metrics besides CPU. By default,
the only other supported resource metric is memory. These resources do not change names from cluster
to cluster, and should always be available, as long as the `metrics.k8s.io` API is available.
```

### New page

````markdown
---
reviewers:
- fgrzadkowski
- jszczepkowski
- directxman12
title: Horizontal Pod Autoscaler
feature:
  title: Horizontal scaling
  description: >
    Scale your application up and down with a simple command, with a UI, or automatically based on CPU usage.

content_type: concept
weight: 90
---

<!-- overview -->

The Horizontal Pod Autoscaler automatically scales the number of Pods
in a replication controller, deployment, replica set or stateful set based on observed CPU utilization (or, with
[custom metrics](https://git.k8s.io/community/contributors/design-proposals/instrumentation/custom-metrics-api.md)
support, on some other application-provided metrics). Note that Horizontal
Pod Autoscaling does not apply to objects that can't be scaled, for example, DaemonSets.

The Horizontal Pod Autoscaler is implemented as a Kubernetes API resource and a controller.
The resource determines the behavior of the controller.
The controller periodically adjusts the number of replicas in a replication controller or deployment
to match the observed average CPU utilization to the target specified by user.




<!-- body -->

## How does the Horizontal Pod Autoscaler work?

![Horizontal Pod Autoscaler diagram](/images/docs/horizontal-pod-autoscaler.svg)

The Horizontal Pod Autoscaler is implemented as a control loop, with a period controlled
by the controller manager's `--horizontal-pod-autoscaler-sync-period` flag (with a default
value of 15 seconds).

During each period, the controller manager queries the resource utilization against the
metrics specified in each HorizontalPodAutoscaler definition.  The controller manager
obtains the metrics from either the resource metrics API (for per-pod resource metrics),
or the custom metrics API (for all other metrics).

* For per-pod resource metrics (like CPU), the controller fetches the metrics
  from the resource metrics API for each Pod targeted by the HorizontalPodAutoscaler.
  Then, if a target utilization value is set, the controller calculates the utilization
  value as a percentage of the equivalent resource request on the containers in
  each Pod.  If a target raw value is set, the raw metric values are used directly.
  The controller then takes the mean of the utilization or the raw value (depending on the type
  of target specified) across all targeted Pods, and produces a ratio used to scale
  the number of desired replicas.

  Please note that if some of the Pod's containers do not have the relevant resource request set,
  CPU utilization for the Pod will not be defined and the autoscaler will
  not take any action for that metric. See the [algorithm
  details](#algorithm-details) section below for more information about
  how the autoscaling algorithm works.

* For per-pod custom metrics, the controller functions similarly to per-pod resource metrics,
  except that it works with raw values, not utilization values.

* For object metrics and external metrics, a single metric is fetched, which describes
  the object in question. This metric is compared to the target
  value, to produce a ratio as above. In the `autoscaling/v2beta2` API
  version, this value can optionally be divided by the number of Pods before the
  comparison is made.

The HorizontalPodAutoscaler normally fetches metrics from a series of aggregated APIs (`resource-metrics.k8s.io`,
`custom.metrics.k8s.io`, and `external.metrics.k8s.io`).  The `resource-metrics.k8s.io` API is usually provided by
metrics-server, which needs to be launched separately. Starting with Kubernetes v1.21, the
`resource-metrics.k8s.io` API replaces `metrics.k8s.io` for resource metrics; `metrics.k8s.io` is no longer
supported by the HorizontalPodAutoscaler. See
[metrics-server](/docs/tasks/debug-application-cluster/resource-metrics-pipeline/#metrics-server)
for instructions. The HorizontalPodAutoscaler can also fetch metrics directly from Heapster.

{{< note >}}
{{< feature-state state="deprecated" for_k8s_version="v1.11" >}}
Fetching metrics from Heapster is deprecated as of Kubernetes 1.11.
{{< /note >}}

See [Support for metrics APIs](#support-for-metrics-apis) for more details.

The autoscaler accesses corresponding scalable controllers (such as replication controllers, deployments, and replica sets)
by using the scale sub-resource. Scale is an interface that allows you to dynamically set the number of replicas and examine
each of their current states. More details on scale sub-resource can be found
[here](https://git.k8s.io/community/contributors/design-proposals/autoscaling/horizontal-pod-autoscaler.md#scale-subresource).

### Algorithm Details

From the most basic perspective, the Horizontal Pod Autoscaler controller
operates on the ratio between desired metric value and current metric
value:

```
desiredReplicas = ceil[currentReplicas * ( currentMetricValue / desiredMetricValue )]
```

For example, if the current metric value is `200m`, and the desired value
is `100m`, the number of replicas will be doubled, since `200.0 / 100.0 ==
2.0` If the current value is instead `50m`, we'll halve the number of
replicas, since `50.0 / 100.0 == 0.5`.  We'll skip scaling if the ratio is
sufficiently close to 1.0 (within a globally-configurable tolerance, from
the `--horizontal-pod-autoscaler-tolerance` flag, which defaults to 0.1).

When a `targetAverageValue` or `targetAverageUtilization` is specified,
the `currentMetricValue` is computed by taking the average of the given
metric across all Pods in the HorizontalPodAutoscaler's scale target.
Before checking the tolerance and deciding on the final values, we take
pod readiness and missing metrics into consideration, however.

All Pods with a deletion timestamp set (i.e. Pods in the process of being
shut down) and all failed Pods are discarded.

If a particular Pod is missing metrics, it is set aside for later; Pods
with missing metrics will be used to adjust the final scaling amount.

When scaling on CPU, if any pod has yet to become ready (i.e. it's still
initializing) *or* the most recent metric point for the pod was before it
became ready, that pod is set aside as well.

Due to technical constraints, the HorizontalPodAutoscaler controller
cannot exactly determine the first time a pod becomes ready when
determining whether to set aside certain CPU metrics. Instead, it
considers a Pod "not yet ready" if it's unready and transitioned to
unready within a short, configurable window of time since it started.
This value is configured with the `--horizontal-pod-autoscaler-initial-readiness-delay` flag, and its default is 30
seconds.  Once a pod has become ready, it considers any transition to
ready to be the first if it occurred within a longer, configurable time
since it started. This value is configured with the `--horizontal-pod-autoscaler-cpu-initialization-period` flag, and its
default is 5 minutes.

The `currentMetricValue / desiredMetricValue` base scale ratio is then
calculated using the remaining pods not set aside or discarded from above.

If there were any missing metrics, we recompute the average more
conservatively, assuming those pods were consuming 100% of the desired
value in case of a scale down, and 0% in case of a scale up.  This dampens
the magnitude of any potential scale.

Furthermore, if any not-yet-ready pods were present, and we would have
scaled up without factoring in missing metrics or not-yet-ready pods, we
conservatively assume the not-yet-ready pods are consuming 0% of the
desired metric, further dampening the magnitude of a scale up.

After factoring in the not-yet-ready pods and missing metrics, we
recalculate the usage ratio.  If the new ratio reverses the scale
direction, or is within the tolerance, we skip scaling.  Otherwise, we use
the new ratio to scale.

Note that the *original* value for the average utilization is reported
back via the HorizontalPodAutoscaler status, without factoring in the
not-yet-ready pods or missing metrics, even when the new usage ratio is
used.

If multiple metrics are specified in a HorizontalPodAutoscaler, this
calculation is done for each metric, and then the largest of the desired
replica counts is chosen. If any of these metrics cannot be converted
into a desired replica count (e.g. due to an error fetching the metrics
from the metrics APIs) and a scale down is suggested by the metrics which
can be fetched, scaling is skipped. This means that the HPA is still capable
of scaling up if one or more metrics give a `desiredReplicas` greater than
the current value.

Finally, just before HPA scales the target, the scale recommendation is recorded.  The
controller considers all recommendations within a configurable window choosing the
highest recommendation from within that window. This value can be configured using the `--horizontal-pod-autoscaler-downscale-stabilization` flag, which defaults to 5 minutes.
This means that scaledowns will occur gradually, smoothing out the impact of rapidly
fluctuating metric values.

## API Object

The Horizontal Pod Autoscaler is an API resource in the Kubernetes `autoscaling` API group.
The current stable version, which only includes support for CPU autoscaling,
can be found in the `autoscaling/v1` API version.

The beta version, which includes support for scaling on memory and custom metrics,
can be found in `autoscaling/v2beta2`. The new fields introduced in `autoscaling/v2beta2`
are preserved as annotations when working with `autoscaling/v1`.

When you create a HorizontalPodAutoscaler API object, make sure the name specified is a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
More details about the API object can be found at
[HorizontalPodAutoscaler Object](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#horizontalpodautoscaler-v1-autoscaling).


## Support for Horizontal Pod Autoscaler in kubectl

Horizontal Pod Autoscaler, like every API resource, is supported in a standard way by `kubectl`.
We can create a new autoscaler using `kubectl create` command.
We can list autoscalers by `kubectl get hpa` and get detailed description by `kubectl describe hpa`.
Finally, we can delete an autoscaler using `kubectl delete hpa`.

In addition, there is a special `kubectl autoscale` command for easy creation of a Horizontal Pod Autoscaler.
For instance, executing `kubectl autoscale rs foo --min=2 --max=5 --cpu-percent=80`
will create an autoscaler for replication set *foo*, with target CPU utilization set to `80%`
and the number of replicas between 2 and 5.
The detailed documentation of `kubectl autoscale` can be found [here](/docs/reference/generated/kubectl/kubectl-commands/#autoscale).


## Autoscaling during rolling update

Currently in Kubernetes, it is possible to perform a rolling update by using the deployment object, which manages the underlying replica sets for you.
Horizontal Pod Autoscaler only supports the latter approach: the Horizontal Pod Autoscaler is bound to the deployment object,
it sets the size for the deployment object, and the deployment is responsible for setting sizes of underlying replica sets.

Horizontal Pod Autoscaler does not work with rolling update using direct manipulation of replication controllers,
i.e. you cannot bind a Horizontal Pod Autoscaler to a replication controller and do rolling update.
The reason this doesn't work is that when rolling update creates a new replication controller,
the Horizontal Pod Autoscaler will not be bound to the new replication controller.

## Support for cooldown/delay

When managing the scale of a group of replicas using the Horizontal Pod Autoscaler,
it is possible that the number of replicas keeps fluctuating frequently due to the
dynamic nature of the metrics evaluated. This is sometimes referred to as *thrashing*.

Starting from v1.6, a cluster operator can mitigate this problem by tuning
the global HPA settings exposed as flags for the `kube-controller-manager` component:

Starting from v1.12, a new algorithmic update removes the need for the
upscale delay.

- `--horizontal-pod-autoscaler-downscale-stabilization`: The value for this option is a
  duration that specifies how long the autoscaler has to wait before another
  downscale operation can be performed after the current one has completed.
  The default value is 5 minutes (`5m0s`).

{{< note >}}
When tuning these parameter values, a cluster operator should be aware of the possible
consequences. If the delay (cooldown) value is set too long, there could be complaints
that the Horizontal Pod Autoscaler is not responsive to workload changes. However, if
the delay value is set too short, the scale of the replicas set may keep thrashing as
usual.
{{< /note >}}

## Support for resource metrics

Any HPA target can be scaled based on the resource usage of the pods in the scaling target.
When defining the pod specification the resource requests like `cpu` and `memory` should
be specified. This is used to determine the resource utilization and used by the HPA controller
to scale the target up or down. To use resource utilization based scaling specify a metric source
like this:

```yaml
type: Resource
resource:
  name: cpu
  target:
    type: Utilization
    averageUtilization: 60
```
With this metric the HPA controller will keep the average utilization of the pods in the scaling
target at 60%. Utilization is the ratio between the current usage of resource to the requested
resources of the pod. See [Algorithm](#algorithm-details) for more details about how the utilization
is calculated and averaged.

{{< note >}}
Since the resource usages of all the containers are summed up the total pod utilization may not
accurately represent the individual container resource usage. This could lead to situations where
a single container might be running with high usage and the HPA will not scale out because the overall
pod usage is still within acceptable limits.
{{< /note >}}

### Container Resource Metrics

{{< feature-state for_k8s_version="v1.20" state="alpha" >}}

`HorizontalPodAutoscaler` also supports a container metric source where the HPA can track the
resource usage of individual containers across a set of Pods, in order to scale the target resource.
This lets you configure scaling thresholds for the containers that matter most in a particular Pod.
For example, if you have a web application and a logging sidecar, you can scale based on the resource
use of the web application, ignoring the sidecar container and its resource use.

If you revise the target resource to have a new Pod specification with a different set of containers,
you should revise the HPA spec if that newly added container should also be used for
scaling. If the specified container in the metric source is not present or only present in a subset
of the pods then those pods are ignored and the recommendation is recalculated. See [Algorithm](#algorithm-details)
for more details about the calculation. To use container resources for autoscaling define a metric
source as follows:
```yaml
type: ContainerResource
containerResource:
  name: cpu
  container: application
  target:
    type: Utilization
    averageUtilization: 60
```

In the above example the HPA controller scales the target such that the average utilization of the cpu
in the `application` container of all the pods is 60%.

{{< note >}}
If you change the name of a container that a HorizontalPodAutoscaler is tracking, you can
make that change in a specific order to ensure scaling remains available and effective
whilst the change is being applied. Before you update the resource that defines the container
(such as a Deployment), you should update the associated HPA to track both the new and
old container names. This way, the HPA is able to calculate a scaling recommendation
throughout the update process.

Once you have rolled out the container name change to the workload resource, tidy up by removing
the old container name from the HPA specification.
{{< /note >}}

## Support for multiple metrics

Kubernetes 1.6 adds support for scaling based on multiple metrics. You can use the `autoscaling/v2beta2` API
version to specify multiple metrics for the Horizontal Pod Autoscaler to scale on. Then, the Horizontal Pod
Autoscaler controller will evaluate each metric, and propose a new scale based on that metric. The largest of the
proposed scales will be used as the new scale.

## Support for custom metrics

{{< note >}}
Kubernetes 1.2 added alpha support for scaling based on application-specific metrics using special annotations.
Support for these annotations was removed in Kubernetes 1.6 in favor of the new autoscaling API.  While the old method for collecting
custom metrics is still available, these metrics will not be available for use by the Horizontal Pod Autoscaler, and the former
annotations for specifying which custom metrics to scale on are no longer honored by the Horizontal Pod Autoscaler controller.
{{< /note >}}

Kubernetes 1.6 adds support for making use of custom metrics in the Horizontal Pod Autoscaler.
You can add custom metrics for the Horizontal Pod Autoscaler to use in the `autoscaling/v2beta2` API.
Kubernetes then queries the new custom metrics API to fetch the values of the appropriate custom metrics.

See [Support for metrics APIs](#support-for-metrics-apis) for the requirements.

## Support for metrics APIs

By default, the HorizontalPodAutoscaler controller retrieves metrics from a series of APIs.  In order for it to access these
APIs, cluster administrators must ensure that:

* The [API aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/) is enabled.

* The corresponding APIs are registered:

   * For resource metrics, this is the `resource-metrics.k8s.io` API, generally provided by [metrics-server](https://github.com/kubernetes-sigs/metrics-server).
     It can be launched as a cluster addon.

   * For custom metrics, this is the `custom.metrics.k8s.io` API.  It's provided by "adapter" API servers provided by metrics solution vendors.
     Check with your metrics pipeline, or the [list of known solutions](https://github.com/kubernetes/metrics/blob/master/IMPLEMENTATIONS.md#custom-metrics-api).
     If you would like to write your own, check out the [boilerplate](https://github.com/kubernetes-sigs/custom-metrics-apiserver) to get started.

   * For external metrics, this is the `external.metrics.k8s.io` API.  It may be provided by the custom metrics adapters provided above.

* The `--horizontal-pod-autoscaler-use-rest-clients` is `true` or unset.  Setting this to false switches to Heapster-based autoscaling, which is deprecated.

For more information on these different metrics paths and how they differ please see the relevant design proposals for
[the HPA V2](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/autoscaling/hpa-v2.md),
[custom.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/custom-metrics-api.md)
and [external.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/external-metrics-api.md).

For examples of how to use them see [the walkthrough for using custom metrics](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/#autoscaling-on-multiple-metrics-and-custom-metrics)
and [the walkthrough for using external metrics](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/#autoscaling-on-metrics-not-related-to-kubernetes-objects).

## Support for configurable scaling behavior

Starting from
[v1.18](https://github.com/kubernetes/enhancements/blob/master/keps/sig-autoscaling/20190307-configurable-scale-velocity-for-hpa.md)
the `v2beta2` API allows scaling behavior to be configured through the HPA
`behavior` field. Behaviors are specified separately for scaling up and down in
`scaleUp` or `scaleDown` section under the `behavior` field. A stabilization
window can be specified for both directions which prevents the flapping of the
number of the replicas in the scaling target. Similarly specifying scaling
policies controls the rate of change of replicas while scaling.

### Scaling Policies

One or more scaling policies can be specified in the `behavior` section of the spec.
When multiple policies are specified the policy which allows the highest amount of
change is the policy which is selected by default. The following example shows this behavior
while scaling down:

```yaml
behavior:
  scaleDown:
    policies:
    - type: Pods
      value: 4
      periodSeconds: 60
    - type: Percent
      value: 10
      periodSeconds: 60
```

When the number of pods is more than 40 the second policy will be used for scaling down.
For instance if there are 80 replicas and the target has to be scaled down to 10 replicas
then during the first step 8 replicas will be reduced. In the next iteration when the number
of replicas is 72, 10% of the pods is 7.2 but the number is rounded up to 8. On each loop of
the autoscaler controller the number of pods to be change is re-calculated based on the number
of current replicas. When the number of replicas falls below 40 the first policy _(Pods)_ is applied
and 4 replicas will be reduced at a time.

`periodSeconds` indicates the length of time in the past for which the policy must hold true.
The first policy allows at most 4 replicas to be scaled down in one minute. The second policy
allows at most 10% of the current replicas to be scaled down in one minute.

The policy selection can be changed by specifying the `selectPolicy` field for a scaling
direction. By setting the value to `Min` which would select the policy which allows the
smallest change in the replica count. Setting the value to `Disabled` completely disables
scaling in that direction.

### Stabilization Window

The stabilization window is used to restrict the flapping of replicas when the metrics
used for scaling keep fluctuating. The stabilization window is used by the autoscaling
algorithm to consider the computed desired state from the past to prevent scaling. In
the following example the stabilization window is specified for `scaleDown`.

```yaml
scaleDown:
  stabilizationWindowSeconds: 300
```

When the metrics indicate that the target should be scaled down the algorithm looks
into previously computed desired states and uses the highest value from the specified
interval. In above example all desired states from the past 5 minutes will be considered.

### Default Behavior

To use the custom scaling not all fields have to be specified. Only values which need to be
customized can be specified. These custom values are merged with default values. The default values
match the existing behavior in the HPA algorithm.

```yaml
behavior:
  scaleDown:
    stabilizationWindowSeconds: 300
    policies:
    - type: Percent
      value: 100
      periodSeconds: 15
  scaleUp:
    stabilizationWindowSeconds: 0
    policies:
    - type: Percent
      value: 100
      periodSeconds: 15
    - type: Pods
      value: 4
      periodSeconds: 15
    selectPolicy: Max
```
For scaling down the stabilization window is _300_ seconds(or the value of the
`--horizontal-pod-autoscaler-downscale-stabilization` flag if provided). There is only a single policy
for scaling down which allows a 100% of the currently running replicas to be removed which
means the scaling target can be scaled down to the minimum allowed replicas.
For scaling up there is no stabilization window. When the metrics indicate that the target should be
scaled up the target is scaled up immediately. There are 2 policies where 4 pods or a 100% of the currently
running replicas will be added every 15 seconds till the HPA reaches its steady state.

### Example: change downscale stabilization window

To provide a custom downscale stabilization window of 1 minute, the following
behavior would be added to the HPA:

```yaml
behavior:
  scaleDown:
    stabilizationWindowSeconds: 60
```

### Example: limit scale down rate

To limit the rate at which pods are removed by the HPA to 10% per minute, the
following behavior would be added to the HPA:

```yaml
behavior:
  scaleDown:
    policies:
    - type: Percent
      value: 10
      periodSeconds: 60
```

To ensure that no more than 5 Pods are removed per minute, you can add a second scale-down
policy with a fixed size of 5, and set `selectPolicy` to minimum. Setting `selectPolicy` to `Min` means
that the autoscaler chooses the policy that affects the smallest number of Pods:

```yaml
behavior:
  scaleDown:
    policies:
    - type: Percent
      value: 10
      periodSeconds: 60
    - type: Pods
      value: 5
      periodSeconds: 60
    selectPolicy: Min
```

### Example: disable scale down

The `selectPolicy` value of `Disabled` turns off scaling the given direction.
So to prevent downscaling the following policy would be used:

```yaml
behavior:
  scaleDown:
    selectPolicy: Disabled
```

## Implicit maintenance-mode deactivation

You can implicitly deactivate the HPA for a target without the
need to change the HPA configuration itself. If the target's desired replica count
is set to 0, and the HPA's minimum replica count is greater than 0, the HPA 
stops adjusting the target (and sets the `ScalingActive` Condition on itself
to `false`) until you reactivate it by manually adjusting the target's desired
replica count or HPA's minimum replica count.

## {{% heading "whatsnext" %}}


* Design documentation: [Horizontal Pod Autoscaling](https://git.k8s.io/community/contributors/design-proposals/autoscaling/horizontal-pod-autoscaler.md).
* kubectl autoscale command: [kubectl autoscale](/docs/reference/generated/kubectl/kubectl-commands/#autoscale).
* Usage example of [Horizontal Pod Autoscaler](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).

````

## Item cd360b9645

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
* To provide an alternative `imageRepository` to be used instead of
  `k8s.gcr.io`.
* To set `useHyperKubeImage` to `true` to use the HyperKube image.
* To provide a specific `imageRepository` and `imageTag` for etcd or DNS add-on.
```

### New page

````markdown
---
title: Working with Control Plane Images in kubeadm
content_type: concept
weight: 46
---

<!-- overview -->

A kubeadm cluster runs its control plane components as containers. This page explains
where those images come from, how kubeadm names them, and how you can inspect or
influence the process.

<!-- body -->

## The control plane images

`kubeadm init` creates static Pod manifests for the API server, the controller manager,
the scheduler, and etcd. Each manifest refers to a container image. kubeadm also needs
the `pause` image, the proxy image, and the image for the DNS add-on.

By default, kubeadm pulls images from `docker.io/kubernetes`. The image reference is
built from the repository, the component name, and a version tag. For example, the
etcd image takes this form:

```
docker.io/kubernetes/etcd:<tag>
```

The repository is a property of the cluster configuration, so every component uses the
same repository unless you override a specific one.

## Inspect what kubeadm will use

Print the full list of image references before you run `kubeadm init`:

```shell
kubeadm config images list
```

The command prints one reference per line. To check a particular version, pass it on the
command line:

```shell
kubeadm config images list --kubernetes-version v1.20.0
```

You can run the command on a machine that does not belong to the cluster, which makes it
convenient for planning.

## Pull images ahead of time

The `pull` subcommand downloads every image in the list:

```shell
kubeadm config images pull
```

Running it on each control plane node before `kubeadm init` reduces the time spent in
the init phase and shows connectivity problems early.

## Choose a different repository

The `ClusterConfiguration` kind in a kubeadm configuration file has an `imageRepository`
field. Set it to use a mirror or an internal registry:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
imageRepository: registry.internal.example/kubernetes
```

Pass the file with `--config` to both `kubeadm config images pull` and `kubeadm init`,
so that the two commands agree about where images live.

You can also adjust the image of single components. The `etcd` and `dns` sections accept
an `imageRepository` and an `imageTag` of their own. This is useful when you want to run
a patched build of one component and keep the rest unchanged.

## CI builds

When you request a version label that refers to a continuous integration build, kubeadm
uses a repository intended for such builds. Pods created from those images are meant for
testing, and you should not use them for production clusters.

## Image architectures

The control plane images are published for several CPU architectures, including
`amd64`, `arm`, `arm64`, `ppc64le`, and `s390x`. Container runtimes select the matching
variant for the node, so the same configuration file works on mixed-architecture
clusters.

## Troubleshooting image pulls

If `kubeadm init` stops at the control plane start-up step, the cause is often an image
that could not be pulled. Check these points:

* The node can resolve and reach the registry host.
* Any proxy settings are present in the environment of the container runtime, not only
  in your shell.
* The tag exists in the repository you configured.
* The node has enough disk space for the images.

The kubelet logs and the output of your container runtime list the exact reference
that failed.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* See the [kubeadm implementation details](/docs/reference/setup-tools/kubeadm/implementation-details/).

````

## Item b13ee111b1

### Existing text (from `tasks/network/validate-dual-stack.md`)

```markdown
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
```

### New page

````markdown
---
title: Plan Service Address Ranges for a Dual-Stack Cluster
content_type: task
weight: 75
---

<!-- overview -->
This page describes how to plan the address ranges that are used for Services
in a cluster that supports both IPv4 and IPv6, and which settings of the
control plane take part in the allocation.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

* A cluster that is prepared for IPv4/IPv6 dual-stack networking.
* Access to the control plane nodes.

<!-- steps -->

## How Services receive addresses

Each Service of type ClusterIP, NodePort or LoadBalancer receives one or more
cluster IP addresses. The addresses are taken from ranges that the
administrator defines for the control plane. A Service that does not say which
family it wants receives an address from the default family.

## Choose the default family

The address family of a Service defaults to the address family of the first
range that is configured via the `--service-cidr-ranges` flag on the
kube-controller-manager. Place the range of the family that most of your
workloads use at the start of the list.

For a cluster where IPv4 is the main family:

```shell
kube-controller-manager --service-cidr-ranges=10.96.0.0/16,fd00:10:96::/112
```

For a cluster where IPv6 is the main family, swap the order of the two
entries.

## Size the ranges

Pick a range that is large enough for the number of Services that you expect,
with room for growth. As a guide:

| Prefix        | Approximate number of addresses |
|---------------|---------------------------------|
| `/24` (IPv4)  | 250                             |
| `/20` (IPv4)  | 4,000                           |
| `/16` (IPv4)  | 65,000                          |
| `/112` (IPv6) | 65,000                          |

Ranges for Services must not overlap with the Pod network or with the node
network. Overlaps lead to routing errors that are hard to diagnose.

## Configure the API server

The API server needs the same list of ranges as the controller manager. Keep
the order identical in both places. A mismatch can cause an address to be
accepted by one component and rejected by the other.

```shell
kube-apiserver --service-cidr-ranges=10.96.0.0/16,fd00:10:96::/112
```

{{< note >}}
Keep a record of the values you use for both components, so that the
configuration of the control plane can be reviewed in a single place.
{{< /note >}}

## Verify the allocation

Create a Service without any family settings and look at the result:

```shell
kubectl create service clusterip demo --tcp=80:80
kubectl get service demo -o jsonpath='{.spec.ipFamilyPolicy}{"\n"}{.spec.clusterIPs}{"\n"}'
```

The address printed in `.spec.clusterIPs` belongs to the first range in the
list. Delete the test Service when you are done:

```shell
kubectl delete service demo
```

## Request a specific family

A Service can ask for a particular family with `.spec.ipFamilies`:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: demo-ipv6
spec:
  ipFamilyPolicy: SingleStack
  ipFamilies:
  - IPv6
  selector:
    app: demo
  ports:
  - port: 80
```

The Service receives an address from the IPv6 range even when IPv4 is the
default family.

## Plan for several clusters

If you operate several clusters, use the same ordering of families in all of
them. Workloads that rely on the default family then behave the same everywhere,
and manifests can be shared without edits.

## {{% heading "whatsnext" %}}

* Read [IPv4/IPv6 dual-stack](/docs/concepts/services-networking/dual-stack/)
* Read [Validate IPv4/IPv6 dual-stack](/docs/tasks/network/validate-dual-stack/)
* Read [Services](/docs/concepts/services-networking/service/)

````

## Item 5d64e9b410

### Existing text (from `setup/production-environment/windows/intro-windows-in-kubernetes.md`)

```markdown
* Windows reference network plugins win-bridge and win-overlay do not currently implement [CNI spec](https://github.com/containernetworking/cni/blob/master/SPEC.md) v0.4.0 due to missing "CHECK" implementation.
* The Flannel VXLAN CNI has the following limitations on Windows:
```

### New page

````markdown
---
title: Writing and Chaining CNI Configurations
content_type: concept
weight: 45
---

<!-- overview -->

Container Network Interface (CNI) plugins configure the network of Pods on a node. This page explains how a CNI configuration file is structured, how several plugins can be chained, and how to test a configuration before you roll it out to a cluster.

<!-- body -->

## Specification version

Kubernetes follows the v0.4.0 release of the CNI specification. Each configuration file declares the specification version it was written for in a `cniVersion` field. The runtime passes this value to the plugin, and the plugin must support it.

Declaring the version explicitly is good practice. A plugin that receives a version it does not support reports an error instead of guessing, which makes mismatches easy to spot.

## Structure of a configuration list

A node can use a single plugin configuration or a configuration list that chains several plugins. A list has a name, a version and an ordered array of plugins:

```json
{
  "cniVersion": "0.4.0",
  "name": "example-net",
  "plugins": [
    {
      "type": "bridge",
      "bridge": "cni0",
      "isGateway": true,
      "ipMasq": true,
      "ipam": {
        "type": "host-local",
        "subnet": "10.244.0.0/24"
      }
    },
    {
      "type": "portmap",
      "capabilities": {"portMappings": true}
    }
  ]
}
```

The first plugin in the list creates the interface and assigns an address. Later plugins receive the result of earlier ones and add behaviour, such as port mapping or bandwidth limits.

## How chaining works

When a Pod starts, the runtime invokes the plugins in list order. Each plugin receives the configuration together with the result from the plugin before it, and returns an updated result. When the Pod is removed, the runtime invokes the plugins in reverse order, so that each plugin can undo what it did.

Because teardown runs in reverse, a plugin must tolerate being asked to remove state that is already gone. Plugins that fail on a missing resource can leave a node unable to clean up after a Pod.

## Capabilities

A plugin can advertise capabilities, such as port mappings or bandwidth settings. The runtime passes the matching data to a plugin only if the configuration enables the capability for that plugin, as the `portmap` entry above does. Keep capability flags only on plugins that need them.

## File naming and ordering

The kubelet reads the configuration directory and loads files in lexical order of their names. Where several files exist, the first one is used. Many operators prefix file names with a number, for example `10-example.conflist`, so that the intended file always sorts first.

Remove stale files from the directory when you switch network providers. A leftover file with an earlier name can silently take priority over the file you meant to use.

## Testing a configuration

Test on a single node before you change a cluster:

1. Place the configuration file in the configuration directory of a test node.
2. Confirm that the plugin binaries named in the file exist in the binary directory.
3. Start a Pod on that node and check that it receives an address.
4. Test connectivity to another Pod, to a Service and to an external address.
5. Delete the Pod and check that the interface and address are released.

You can also invoke a plugin by hand with the environment variables that the specification defines, and pass the configuration on standard input. This exercises the plugin without involving the kubelet.

## Diagnosing failures

* A Pod stuck in container creation often points to a missing plugin binary or a configuration file that fails to parse.
* A Pod with no address usually means the IP address management plugin ran out of addresses in its range.
* Pods that can reach each other on one node but not across nodes suggest a routing or encapsulation problem outside the plugin chain.

Kubelet and container runtime logs include the plugin error output, which normally names the failing step.

## {{% heading "whatsnext" %}}

* Read about [network plugins](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/)
* Read about the [cluster networking model](/docs/concepts/cluster-administration/networking/)

````

## Item f486b8d23d

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-join.md`)

```markdown
Similar to the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-phases)
command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.
```

### New page

````markdown
---
title: Customizing kubeadm Runs
content_type: concept
weight: 46
---

<!-- overview -->
This page describes the options that let you adjust what a kubeadm command does on a node.
It covers the phase runners, configuration files and a few flags that are useful when you
automate cluster creation.

<!-- body -->

## Overview

The `kubeadm init`, `kubeadm join` and `kubeadm reset` commands are each divided into phases.
By default, a command runs all of its phases in order. You can change this behavior to
suit your environment, either by running individual phases or by leaving some of them out.

## Listing phases

Each command has a `phase` subcommand. To see the phases a command contains, ask for help:

```shell
kubeadm init phase --help
kubeadm join phase --help
```

Some phases have sub-phases, which are addressed with a slash, for example
`control-plane/scheduler`.

## Leaving phases out

kubeadm phases can be skipped using the `--omit-phases` flag. The flag takes a list of phase
names, either repeated or comma-separated:

```shell
kubeadm init --omit-phases=addon/kube-proxy
kubeadm init --omit-phases=preflight,addon/coredns
```

The flag is available on `kubeadm init`, `kubeadm join` and `kubeadm reset`. It works the same
way on all three commands.

Leaving out a parent phase leaves out all of its sub-phases. If you omit a phase that others
rely on, you must provide what it would have created.

## Running a single phase

To run one phase, use the `phase` subcommand with its name:

```shell
kubeadm init phase certs all
kubeadm init phase kubeconfig admin
```

This is helpful when you want to add your own steps between two phases.

## Using a configuration file

Both the commands and the phase runners accept `--config`. Keep one file for the whole
workflow so that every step reads the same values.

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
clusterName: example
networking:
  serviceSubnet: 10.96.0.0/12
```

Pass the file to each command:

```shell
kubeadm init --config kubeadm-config.yaml
```

## Dry runs

The `--dry-run` flag prints what a command would do and does not change the host.
Use it to review file paths and generated content on a production machine before you commit.

```shell
kubeadm init --dry-run --config kubeadm-config.yaml
```

## Ignoring preflight errors

Preflight checks protect against common mistakes. A specific check can be bypassed with
`--ignore-preflight-errors`, which takes a list of check names:

```shell
kubeadm init --ignore-preflight-errors=NumCPU,Mem
```

Use this only for checks that you understand. Fix the underlying problem where you can.

## Recovering from a failed run

If a command fails part-way through, follow these steps:

1. Read the error message and correct the cause.
2. Run `kubeadm reset` to return the node to a clean state.
3. Run the command again, or run the remaining phases one at a time.

## Good practices

* Store configuration files in version control.
* Run the same kubeadm version on every node of a cluster.
* Use a dry run before the first real run on each type of machine.
* Check the node and the control plane Pods after every run.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.

````

## Item 12c94838aa

### Existing text (from `tasks/administer-cluster/kubeadm/kubeadm-certs.md`)

```markdown
To do so, you must place them in whatever directory is specified by the
`--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
By default this is `/etc/kubernetes/pki`.
```

### New page

````markdown
---
title: Organizing Certificates on a kubeadm Control Plane Node
content_type: task
weight: 71
---

<!-- overview -->
A kubeadm cluster stores certificates and keys in one directory on every control plane node. This page explains how that directory is laid out, how to set it up for a cluster, and how to keep it safe.

<!-- body -->
## {{% heading "prerequisites" %}}

You need shell access with administrative rights to a control plane node, or to a machine on which you plan to run `kubeadm init`.

## Choosing the directory

kubeadm keeps certificates in `/etc/kubernetes/pki` by default. The location of this directory is configurable using the `--pki-path` flag. When you use a configuration file instead of flags, set the `certificatesDir` field of the `ClusterConfiguration` to the same path.

For example, to place certificates under a dedicated mount:

```shell
sudo kubeadm init --pki-path=/mnt/secure/pki
```

Use the same value for every kubeadm command that reads certificates on that node, such as `kubeadm certs check-expiration` and `kubeadm certs renew`. If you pass different values, the commands look at different directories and report different results.

## Inspecting the directory

List the contents of the directory:

```shell
sudo ls -l /etc/kubernetes/pki
sudo ls -l /etc/kubernetes/pki/etcd
```

Typical files include:

| File | Purpose |
|------|---------|
| `ca.crt`, `ca.key` | Cluster certificate authority |
| `apiserver.crt`, `apiserver.key` | API server serving certificate |
| `apiserver-kubelet-client.crt`, `.key` | API server client certificate for kubelets |
| `front-proxy-ca.crt`, `.key` | CA for the front proxy |
| `sa.pub`, `sa.key` | Key pair used to sign service account tokens |
| `etcd/ca.crt`, `etcd/ca.key` | etcd certificate authority |

The files `sa.pub` and `sa.key` are a bare key pair rather than a certificate, so they are not listed in the output of `kubeadm certs check-expiration`.

## Providing your own certificates

By default, kubeadm generates every certificate that a cluster needs. To use your own, place the files in the certificate directory before you run `kubeadm init`. If a certificate and private key pair already exists, kubeadm does not overwrite it. A common case is to copy an existing CA into `ca.crt` and `ca.key` so that kubeadm signs the remaining certificates with it.

## Permissions

Private keys must be readable only by `root`. Check them with:

```shell
sudo find /etc/kubernetes/pki -name '*.key' -exec stat -c '%a %U %n' {} \;
```

Each line should show mode `600` and owner `root`. Certificates can use mode `644`, because they hold only public information.

## Backups

Archive the directory before operations that touch certificates, and keep the archive in encrypted storage:

```shell
sudo tar --preserve-permissions -czf pki-backup.tar.gz -C /etc/kubernetes pki
```

The archive contains the private key of the cluster CA. Anyone who holds that key can issue credentials that the cluster trusts, so restrict access to the archive and keep it off the node.

## Adding another control plane node

When you join a control plane node without the certificate upload mechanism, copy these files to the same relative paths on the joining node:

- `ca.crt` and `ca.key`
- `sa.pub` and `sa.key`
- `front-proxy-ca.crt` and `front-proxy-ca.key`
- `etcd/ca.crt` and `etcd/ca.key`, for a stacked etcd topology

Use a secure channel for the transfer. kubeadm generates the remaining certificates on the joining node and signs them with the CAs you copied.

## Checking a certificate

Before you place an externally issued certificate in the directory, inspect it:

```shell
openssl x509 -in apiserver.crt -noout -subject -issuer -dates -ext subjectAltName
```

Confirm that the subject alternative names include the address that clients use for the API server, and that the validity period matches what you expect.

## Good practice

- Plan a restart of the control plane Pods after you modify files, because static Pods read the files only at start-up.
- Keep backups on a different disk from the directory itself.
- Never copy `sa.key` to worker nodes.

## {{% heading "whatsnext" %}}

* Read about [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* Read about [PKI certificates and requirements](/docs/setup/best-practices/certificates/).

````

## Item cb48fbaa1c

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
It's possible to configure `kubeadm init` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
Mixing `--config` with others flags may not be allowed in some cases.
```

### New page

````markdown
---
title: Automating cluster setup with kubeadm
content_type: task
weight: 26
---

<!-- overview -->
This page shows how to automate cluster setup with kubeadm by keeping settings in
configuration files instead of long command lines. It covers files for `kubeadm init`
and `kubeadm join`, and the practices that make the setup repeatable.

<!-- body -->

## Flags and files

Every kubeadm command accepts a set of flags, and some advanced features are available
only through configuration file options. When your setup grows beyond a handful of flags,
move the settings into a file.

The file is passed using the `--kubeadm-config` flag, and it must contain the document
kind that matches the command: `InitConfiguration` and `ClusterConfiguration` for
`kubeadm init`, and `JoinConfiguration` for `kubeadm join`.

## Initialize a control plane from a file

Create a file named `init.yaml`:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.20.0
networking:
  podSubnet: 10.244.0.0/16
controlPlaneEndpoint: lb.example.com:6443
```

Then run:

```shell
sudo kubeadm init --kubeadm-config init.yaml
```

## Join a node from a file

Create a file named `join.yaml`:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: JoinConfiguration
discovery:
  bootstrapToken:
    apiServerEndpoint: lb.example.com:6443
    token: abcdef.0123456789abcdef
    unsafeSkipCAVerification: false
    caCertHashes:
    - sha256:<hash>
```

Then run:

```shell
sudo kubeadm join --kubeadm-config join.yaml
```

Mixing `--kubeadm-config` with other flags may not be allowed in some cases, so put all
of the settings into the file when you can.

## Skip phases

Both commands run a series of phases. You can skip some of them, for example the preflight
checks, with the `--skip-phases` flag:

```shell
sudo kubeadm join --skip-phases=preflight --kubeadm-config join.yaml
```

Skip phases only when you understand what they check, because the checks protect you
from common setup mistakes.

## Print the defaults

Print the default configuration to start from a complete file:

```shell
kubeadm config print init-defaults
kubeadm config print join-defaults
```

Edit the output and keep only the fields that you need to change.

## Make the process repeatable

* Store the configuration files in version control, without secrets.
* Generate bootstrap tokens at run time, and pass them to the join step through your
  automation tool.
* Pin the Kubernetes version in `ClusterConfiguration`, so that every control plane node
  runs the same release.
* Run `kubeadm init` with `--dry-run` in a test environment to check the file.
* Log the output of each run, so that you can compare nodes that behave differently.

## Troubleshooting

If kubeadm reports an unknown field, check the `apiVersion` of the document, because
field names differ between versions of the configuration API. If a join fails with a
discovery error, check that the token has not expired and that the CA hash is correct:

```shell
kubeadm token list
```

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Read the [kubeadm join reference](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
* Read about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

````

## Item 4dcedd6e0d

### Existing text (from `tasks/debug-application-cluster/debug-application.md`)

```markdown
If a Pod is stuck in the `Waiting` state, then it has been scheduled to a worker node, but it can't run on that machine.
Again, the information from `kubectl describe ...` should be informative. The most common cause of `Waiting` pods is a failure to pull the image. There are three things to check:
```

### New page

````markdown
---
title: Troubleshoot Pods That Are Assigned to a Node
content_type: task
weight: 40
---

<!-- overview -->

This page helps you work out what is wrong with a Pod that the scheduler has
already assigned to a node, but whose containers are not running. It lists
the states you can observe and the commands that give the most information
for each one.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Confirm the node assignment

First check that a node has been chosen. The `NODE` column in the wide
output shows it:

```shell
kubectl get pod my-pod -o wide
```

If the column is empty, the scheduler has not placed the Pod yet, and you
should look at scheduling events instead. If a node name is present, continue
with the steps below.

## Inspect the Pod state

A Pod that is stuck in the `ContainerCreating` state has been scheduled to a
worker node, but it can't run on that machine. The kubelet on that node is
preparing the sandbox, the network or the volumes, and has not yet started
the containers. Print the Events to see which step is slow or failing:

```shell
kubectl describe pod my-pod
```

Look at the last few lines of the output. Messages that mention a volume,
a network plugin or an image point you to the relevant section below.

## Volumes that cannot be mounted

A volume that cannot be attached keeps a Pod from running. Typical
messages are `FailedAttachVolume` and `FailedMount`. Check these items:

* The PersistentVolumeClaim is bound:

  ```shell
  kubectl get pvc
  ```

* The referenced ConfigMap or Secret exists in the namespace of the Pod.
* The volume is not attached to another node with a single-node access mode.

## Network setup failures

The container runtime asks the network plugin to configure the Pod network
before any container starts. If the plugin is unhealthy, the Events contain
messages such as `FailedCreatePodSandBox`. Verify that the plugin Pods in the
`kube-system` namespace are running on the affected node:

```shell
kubectl get pods -n kube-system -o wide --field-selector spec.nodeName=my-node
```

## Image problems

If the Events show `ErrImagePull` or `ImagePullBackOff`, the node cannot get
the image. Verify the image name and tag, make sure it exists in the
registry, and confirm that an `imagePullSecrets` entry is set for private
registries. You can test the pull from the node with its runtime client.

## Node problems

Sometimes the node is the cause. Check its conditions and resources:

```shell
kubectl describe node my-node
```

Pay attention to `Ready`, `DiskPressure`, `MemoryPressure` and `PIDPressure`.
A node under pressure may be slow to start additional containers. Also look at the
kubelet log on the node, for example with `journalctl -u kubelet`, for errors
that happened at the time the Pod was created.

## Check the number of Pods per node

Each node has a limit on the number of Pods it can run, set by the kubelet
`maxPods` option. A node at its limit cannot start further Pods even when CPU
and memory are available. Compare the count with the limit:

```shell
kubectl get pods --all-namespaces --field-selector spec.nodeName=my-node --no-headers | wc -l
kubectl get node my-node -o jsonpath='{.status.allocatable.pods}{"\n"}'
```

## Collect the details

If the cause is still unclear, gather the following information before you
ask for help:

1. The YAML of the Pod and its Events.
2. The output of `kubectl describe node` for the assigned node.
3. The kubelet log from the node, covering the time of the failure.
4. The container runtime log, if the problem concerns the sandbox.

Remove credentials from every file before you share it.

## {{% heading "whatsnext" %}}

* Learn about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
* Read about [Pod and container states](/docs/concepts/workloads/pods/pod-lifecycle/#container-states).
* See how to [debug Services](/docs/tasks/debug-application-cluster/debug-service/).

````

## Item b8a4543228

### Existing text (from `concepts/cluster-administration/system-logs.md`)

```markdown
The `-v` flag controls log verbosity. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
Increasing verbosity settings logs increasingly less severe events. A verbosity setting of 0 logs only critical events.
```

### New page

````markdown
---
title: Managing Log Volume in a Cluster
content_type: concept
weight: 66
---

<!-- overview -->

This page describes how to keep the logs of Kubernetes system components useful
and affordable. It covers verbosity, rotation, retention and collection.

<!-- body -->

## Log verbosity

The `--verbosity` flag controls log verbosity. Increasing the value increases the
number of logged events, and decreasing the value decreases the number of logged
events. A setting of 0 logs only critical events.

Choose the lowest level that answers your question. A busy component at a high
level can produce many times more output than at the default level.

| Level | Typical use |
|-------|-------------|
| 0     | Events that an operator must always see. |
| 2     | Reasonable default for a healthy cluster. |
| 4     | Debug-level detail for a specific problem. |
| 6     | Display requested resources. |

Set the flag in the container `command` of a static Pod manifest, or in the
arguments of the service unit for the kubelet.

## Log location

Components that run in a container write to the container log, which the
container runtime stores on the node and `kubectl logs` can read. Components
that do not run in a container write to journald when systemd is present, and to
`.log` files under `/var/log` otherwise.

Read container logs with:

```shell
kubectl logs -n kube-system kube-scheduler-node-1 --tail=100
```

Read the kubelet log on a systemd machine with:

```shell
journalctl -u kubelet
```

## Rotation

Logs written to files need rotation so that they cannot fill the disk. Check
that a rotation tool is configured for every file under `/var/log` that a
Kubernetes component writes. For container logs, the kubelet can rotate files
according to its configuration:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
containerLogMaxSize: 10Mi
containerLogMaxFiles: 5
```

With these values, each container keeps at most five files of 10 MiB each.

## Retention

Decide how long you keep logs before you decide how verbose they should be.
Retention is a budget: a longer period or a higher level both multiply storage.
Many teams keep a short period on the node and ship everything else to a central
store.

## Central collection

Run a node-level agent as a DaemonSet that reads the files in `/var/log` and
forwards them to a backend. Keep the following in mind:

* The agent needs read access to the log directories on the host.
* The agent should add the node name to every record, so that you can tell where
  an entry came from.
* Back-pressure from the backend should not block the agent from reading, or the
  node disk can fill with unread files.

## Sensitive data

System component logs can contain object names, IP addresses and request
details. Restrict access to the log store, and review what is collected before
you share logs outside your team. Logs of user workloads are not filtered by the
system components, so applications should avoid writing secrets to standard
output.

## Troubleshooting checklist

1. Confirm which verbosity the component is running with by reading its flags.
2. Check disk usage on the node, in `/var/log` and in the journal.
3. Confirm that the collection agent is running on the node.
4. Compare the number of lines per minute with a known healthy period.

## {{% heading "whatsnext" %}}

* Read about [System Logs](/docs/concepts/cluster-administration/system-logs/).
* Learn how to [debug a cluster](/docs/tasks/debug-application-cluster/debug-cluster/).

````

## Item 39b3243da0

### Existing text (from `concepts/services-networking/service.md`)

```markdown
Note:
A Service can map _any_ incoming `port` to a `targetPort`. By default and
for convenience, the `targetPort` is set to the same value as the `port`
field.
```

### New page

````markdown
---
title: Exposing Workloads Inside the Cluster
content_type: concept
weight: 28
---

<!-- overview -->

This page walks through how a {{< glossary_tooltip term_id="service" >}} exposes a group
of Pods to other workloads in the cluster, and which fields of the Service you
configure to do it.

<!-- body -->

## The shape of a Service

A Service gives a set of Pods a stable virtual IP address and a DNS name. Clients talk to
the Service, and the cluster forwards each connection to one of the Pods that match the
Service's selector.

A minimal Service looks like this:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: orders
spec:
  selector:
    app: orders
  ports:
  - name: http
    protocol: TCP
    port: 80
    podPort: 8080
```

## Ports

Each entry under `spec.ports` describes one mapping:

* `port` is the port on which the Service accepts connections.
* `podPort` is the container port that incoming `port` traffic is mapped to.
* `protocol` selects TCP, UDP or SCTP.
* `name` identifies the entry, and is required when there is more than one.

In the example above, a client that connects to `orders:80` reaches port 8080 in one of
the selected Pods. The `podPort` field accepts a number or the name of a container port.
When you use a name, each Pod can publish that name on a different number.

If you leave `podPort` out, it takes the same value as `port`.

## Selecting Pods

The `selector` is a set of labels. Every Pod that carries all of those labels becomes a
backend of the Service. The control plane keeps the list of backends in an Endpoints
object, which has the same name as the Service.

```shell
kubectl get endpoints orders
```

```
NAME     ENDPOINTS                         AGE
orders   10.244.1.5:8080,10.244.2.9:8080   3m
```

If the list is empty, check that the labels in the selector match the labels on the Pods
and that the Pods are ready.

## Service types

The `type` field selects how the Service is exposed:

* `ClusterIP` (the default) allocates a virtual IP that is reachable only from within the cluster.
* `NodePort` additionally opens a port on every node.
* `LoadBalancer` additionally asks the cloud provider for an external load balancer.
* `ExternalName` returns a DNS alias and does not proxy traffic.

For in-cluster traffic, `ClusterIP` is almost always what you want.

## Discovering a Service

Other Pods can find a Service in two ways.

### DNS

With a DNS add-on running, each Service gets a record of the form
`<service>.<namespace>.svc.cluster.local`. Pods in the same namespace can use the short
name `orders`.

### Environment variables

When a Pod starts, the kubelet adds environment variables for each active Service in the
same namespace, such as `ORDERS_SERVICE_HOST` and `ORDERS_SERVICE_PORT`. Because the
variables are set at Pod start, the Service must exist before the Pod is created.

## Multiple ports

A Service can expose more than one port. Name each entry, and map each one to its own
container port:

```yaml
  ports:
  - name: http
    port: 80
    podPort: 8080
  - name: metrics
    port: 9100
    podPort: 9100
```

Keeping administrative ports apart from application ports makes it simpler to write
network policies that restrict who can reach them.

## Session affinity

By default, connections are spread across the backends. Set
`spec.sessionAffinity: ClientIP` to send the connections from one client IP address to the
same Pod. The affinity timeout defaults to 10800 seconds and you can adjust it under
`spec.sessionAffinityConfig`.

## Troubleshooting

When a client cannot reach a Service, work through these checks in order:

1. Does the Service exist, and is its `port` the one the client uses?
2. Does the Endpoints object list at least one address?
3. Does the container listen on the port that `podPort` names?
4. Does a network policy block the connection?
5. Does DNS resolve the Service name to the cluster IP?

You can test from inside the cluster with a temporary Pod:

```shell
kubectl run -it --rm debug --image=busybox:1.28 --restart=Never -- wget -qO- http://orders
```

## {{% heading "whatsnext" %}}

* Read [Service](/docs/concepts/services-networking/service/).
* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Read about [Network Policies](/docs/concepts/services-networking/network-policies/).

````

## Item 67f972d388

### Existing text (from `reference/access-authn-authz/admission-controllers.md`)

```markdown
This admission controller observes requests to 'approve' CertificateSigningRequest resources and performs additional
authorization checks to ensure the approving user has permission to `approve` certificate requests with the
`spec.signerName` requested on the CertificateSigningRequest resource.
```

### New page

````markdown
---
reviewers:
- liggitt
- mikedanese
- munnerz
title: Certificate Signing Requests
content_type: concept
weight: 20
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.19" state="stable" >}}

The Certificates API enables automation of
[X.509](https://www.itu.int/rec/T-REC-X.509) credential provisioning by providing
a programmatic interface for clients of the Kubernetes API to request and obtain
X.509 {{< glossary_tooltip term_id="certificate" text="certificates" >}} from a Certificate Authority (CA).

A CertificateSigningRequest (CSR) resource is used to request that a certificate be signed
by a denoted signer, after which the request may be approved or denied before
finally being signed.

<!-- body -->

## Request signing process

The CertificateSigningRequest resource type allows a client to ask for an X.509 certificate
be issued, based on a signing request.
The CertificateSigningRequest object includes a PEM-encoded PKCS#10 signing request in
the `spec.request` field. The CertificateSigningRequest denotes the signer (the
recipient that the request is being made to) using the `spec.signerName` field.
Note that `spec.signerName` is a required key after API version `certificates.k8s.io/v1`.

Once created, a CertificateSigningRequest must be approved before it can be signed.
Depending on the signer selected, a CertificateSigningRequest may be automatically approved
by a {{< glossary_tooltip text="controller" term_id="controller" >}}.
Otherwise, a CertificateSigningRequest must be manually approved either via the REST API (or client-go)
or by running `kubectl certificate approve`. Likewise, a CertificateSigningRequest may also be denied,
which tells the configured signer that it must not sign the request.

For certificates that have been approved, the next step is signing. The relevant signing controller
first validates that the signing conditions are met and then creates a certificate.
The signing controller then updates the CertificateSigningRequest, storing the new certificate into
the `status.certificate` field of the existing CertificateSigningRequest object. The
`status.certificate` field is either empty or contains a X.509 certificate, encoded in PEM format.
The CertificateSigningRequest `status.certificate` field is empty until the signer does this.

Once the `status.certificate` field has been populated, the request has been completed and clients can now
fetch the signed certificate PEM data from the CertificateSigningRequest resource.
The signers can instead deny certificate signing if the approval conditions are not met.

In order to reduce the number of old CertificateSigningRequest resources left in a cluster, a garbage collection
controller runs periodically. The garbage collection removes CertificateSigningRequests that have not changed
state for some duration:

* Approved requests: automatically deleted after 1 hour
* Denied requests: automatically deleted after 1 hour
* Pending requests: automatically deleted after 1 hour

## Signers

All signers should provide information about how they work so that clients can predict what will happen to their CSRs.
This includes:

1. **Trust distribution**: how trust (CA bundles) are distributed.
1. **Permitted subjects**: any restrictions on and behavior when a disallowed subject is requested.
1. **Permitted x509 extensions**: including IP subjectAltNames, DNS subjectAltNames, Email subjectAltNames, URI subjectAltNames etc, and behavior when a disallowed extension is requested.
1. **Permitted key usages / extended key usages**: any restrictions on and behavior when usages different than the signer-determined usages are specified in the CSR.
1. **Expiration/certificate lifetime**: whether it is fixed by the signer, configurable by the admin, determined by the CSR object etc
   and the behavior when an expiration is different than the signer-determined expiration that is specified in the CSR.
1. **CA bit allowed/disallowed**: and behavior if a CSR contains a request a for a CA certificate when the signer does not permit it.

Commonly, the `status.certificate` field contains a single PEM-encoded X.509
certificate once the CSR is approved and the certificate is issued. Some
signers store multiple certificates into the `status.certificate` field. In
that case, the documentation for the signer should specify the meaning of
additional certificates; for example, this might be the certificate plus
intermediates to be presented during TLS handshakes.

The PKCS#10 signing request format doesn't allow to specify a certificate
expiration or lifetime. The expiration or lifetime therefore has to be set
through e.g. an annotation on the CSR object. While it's theoretically
possible for a signer to use that expiration date, there is currently no
known implementation that does. (The built-in signers all use the same
`ClusterSigningDuration` configuration option, which defaults to 1 year,
and can be changed with the `--cluster-signing-duration` command-line
flag of the kube-controller-manager.)


### Kubernetes signers

Kubernetes provides built-in signers that each have a well-known `signerName`:

1. `kubernetes.io/kube-apiserver-client`: signs certificates that will be honored as client certificates by the API server.
   Never auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: signed certificates must be honored as client certificates by the API server. The CA bundle is not distributed by any other means.
    1. Permitted subjects - no subject restrictions, but approvers and signers may choose not to approve or sign.
       Certain subjects like cluster-admin level users or groups vary between distributions and installations,
       but deserve additional scrutiny before approval and signing.
       The `CertificateSubjectRestriction` admission plugin is enabled by default to restrict `system:masters`,
       but it is often not the only cluster-admin subject in a cluster.
    1. Permitted x509 extensions - honors subjectAltName and key usage extensions and discards other extensions.
    1. Permitted key usages - must include `["client auth"]`. Must not include key usages beyond `["digital signature", "key encipherment", "client auth"]`.
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

1. `kubernetes.io/kube-apiserver-client-kubelet`: signs client certificates that will be honored as client certificates by the
   API server.
   May be auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: signed certificates must be honored as client certificates by the API server. The CA bundle
       is not distributed by any other means.
    1. Permitted subjects - organizations are exactly `["system:nodes"]`, common name starts with "`system:node:`".
    1. Permitted x509 extensions - honors key usage extensions, forbids subjectAltName extensions and drops other extensions.
    1. Permitted key usages - exactly `["key encipherment", "digital signature", "client auth"]`.
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

1. `kubernetes.io/kubelet-serving`: signs serving certificates that are honored as a valid kubelet serving certificate
   by the API server, but has no other guarantees.
   Never auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: signed certificates must be honored by the API server as valid to terminate connections to a kubelet.
       The CA bundle is not distributed by any other means.
    1. Permitted subjects - organizations are exactly `["system:nodes"]`, common name starts with "`system:node:`".
    1. Permitted x509 extensions - honors key usage and DNSName/IPAddress subjectAltName extensions, forbids EmailAddress and
       URI subjectAltName extensions, drops other extensions. At least one DNS or IP subjectAltName must be present.
    1. Permitted key usages - exactly `["key encipherment", "digital signature", "server auth"]`.
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

1. `kubernetes.io/legacy-unknown`:  has no guarantees for trust at all. Some third-party distributions of Kubernetes
   may honor client certificates signed by it. The stable CertificateSigningRequest API (version `certificates.k8s.io/v1` and later)
   does not allow to set the `signerName` as `kubernetes.io/legacy-unknown`.
   Never auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: None. There is no standard trust or distribution for this signer in a Kubernetes cluster.
    1. Permitted subjects - any
    1. Permitted x509 extensions - honors subjectAltName and key usage extensions and discards other extensions.
    1. Permitted key usages - any
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

{{< note >}}
Failures for all of these are only reported in kube-controller-manager logs.
{{< /note >}}

Distribution of trust happens out of band for these signers.  Any trust outside of those described above are strictly
coincidental. For instance, some distributions may honor `kubernetes.io/legacy-unknown` as client certificates for the
kube-apiserver, but this is not a standard.
None of these usages are related to ServiceAccount token secrets `.data[ca.crt]` in any way.  That CA bundle is only
guaranteed to verify a connection to the API server using the default service (`kubernetes.default.svc`).

## Authorization

To allow creating a CertificateSigningRequest and retrieving any CertificateSigningRequest:

* Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`

For example:

{{< codenew file="access/certificate-signing-request/clusterrole-create.yaml" >}}

To allow approving a CertificateSigningRequest:

* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/approval`
* Verbs: `authorize`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`

Starting with Kubernetes v1.21, the `authorize` verb replaces `approve` for this permission;
the `approve` verb is no longer supported on the `signers` resource.

For example:

{{< codenew file="access/certificate-signing-request/clusterrole-approve.yaml" >}}

To allow signing a CertificateSigningRequest:

* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/status`
* Verbs: `sign`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`

{{< codenew file="access/certificate-signing-request/clusterrole-sign.yaml" >}}

## Normal user

A few steps are required in order to get a normal user to be able to
authenticate and invoke an API. First, this user must have certificate issued
by the Kubernetes cluster, and then present that Certificate to the API call
as the Certificate Header or through the kubectl.

### Create private key

The following scripts show how to generate PKI private key and CSR. It is
important to set CN and O attribute of the CSR. CN is the name of the user and
O is the group that this user will belong to. You can refer to
[RBAC](/docs/reference/access-authn-authz/rbac/) for standard groups.

```shell
openssl genrsa -out john.key 2048
openssl req -new -key john.key -out john.csr
```

### Create CertificateSigningRequest

Create a CertificateSigningRequest and submit it to a Kubernetes Cluster via kubectl. Below is a script to generate the CertificateSigningRequest.

```shell
cat <<EOF | kubectl apply -f -
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: john
spec:
  groups:
  - system:authenticated
  request: LS0tLS1CRUdJTiBDRVJUSUZJQ0FURSBSRVFVRVNULS0tLS0KTUlJQ1ZqQ0NBVDRDQVFBd0VURVBNQTBHQTFVRUF3d0dZVzVuWld4aE1JSUJJakFOQmdrcWhraUc5dzBCQVFFRgpBQU9DQVE4QU1JSUJDZ0tDQVFFQTByczhJTHRHdTYxakx2dHhWTTJSVlRWMDNHWlJTWWw0dWluVWo4RElaWjBOCnR2MUZtRVFSd3VoaUZsOFEzcWl0Qm0wMUFSMkNJVXBGd2ZzSjZ4MXF3ckJzVkhZbGlBNVhwRVpZM3ExcGswSDQKM3Z3aGJlK1o2MVNrVHF5SVBYUUwrTWM5T1Nsbm0xb0R2N0NtSkZNMUlMRVI3QTVGZnZKOEdFRjJ6dHBoaUlFMwpub1dtdHNZb3JuT2wzc2lHQ2ZGZzR4Zmd4eW8ybmlneFNVekl1bXNnVm9PM2ttT0x1RVF6cXpkakJ3TFJXbWlECklmMXBMWnoyalVnald4UkhCM1gyWnVVV1d1T09PZnpXM01LaE8ybHEvZi9DdS8wYk83c0x0MCt3U2ZMSU91TFcKcW90blZtRmxMMytqTy82WDNDKzBERHk5aUtwbXJjVDBnWGZLemE1dHJRSURBUUFCb0FBd0RRWUpLb1pJaHZjTgpBUUVMQlFBRGdnRUJBR05WdmVIOGR4ZzNvK21VeVRkbmFjVmQ1N24zSkExdnZEU1JWREkyQTZ1eXN3ZFp1L1BVCkkwZXpZWFV0RVNnSk1IRmQycVVNMjNuNVJsSXJ3R0xuUXFISUh5VStWWHhsdnZsRnpNOVpEWllSTmU3QlJvYXgKQVlEdUI5STZXT3FYbkFvczFqRmxNUG5NbFpqdU5kSGxpT1BjTU1oNndLaTZzZFhpVStHYTJ2RUVLY01jSVUyRgpvU2djUWdMYTk0aEpacGk3ZnNMdm1OQUxoT045UHdNMGM1dVJVejV4T0dGMUtCbWRSeEgvbUNOS2JKYjFRQm1HCkkwYitEUEdaTktXTU0xMzhIQXdoV0tkNjVoVHdYOWl4V3ZHMkh4TG1WQzg0L1BHT0tWQW9FNkpsYWFHdTlQVmkKdjlOSjVaZlZrcXdCd0hKbzZXdk9xVlA3SVFjZmg3d0drWm89Ci0tLS0tRU5EIENFUlRJRklDQVRFIFJFUVVFU1QtLS0tLQo=
  signerName: kubernetes.io/kube-apiserver-client
  usages:
  - client auth
EOF
```

Some points to note:

- `usages` has to be '`client auth`'
- `request` is the base64 encoded value of the CSR file content.
  You can get the content using this command: ```cat john.csr | base64 | tr -d "\n"```

### Approve certificate signing request

Use kubectl to create a CSR and approve it.

Get the list of CSRs:

```shell
kubectl get csr
```

Approve the CSR:

```shell
kubectl certificate approve john
```

### Get the certificate

Retrieve the certificate from the CSR:

```shell
kubectl get csr/john -o yaml
```

The certificate value is in Base64-encoded format under `status.certificate`.

### Create Role and RoleBinding

With the certificate created. it is time to define the Role and RoleBinding for
this user to access Kubernetes cluster resources.

This is a sample script to create a Role for this new user:

```shell
kubectl create role developer --verb=create --verb=get --verb=list --verb=update --verb=delete --resource=pods
```

This is a sample command to create a RoleBinding for this new user:

```shell
kubectl create rolebinding developer-binding-john --role=developer --user=john
```

### Add to kubeconfig

The last step is to add this user into the kubeconfig file.
This example assumes the key and certificate files are located at "/home/vagrant/work/".

First, you need to add new credentials:

```
kubectl config set-credentials john --client-key=/home/vagrant/work/john.key --client-certificate=/home/vagrant/work/john.crt --embed-certs=true

```

Then, you need to add the context:

```
kubectl config set-context john --cluster=kubernetes --user=john
```

To test it, change the context to `john`:

```
kubectl config use-context john
```

## Approval or rejection  {#approval-rejection}

### Control plane automated approval {#approval-rejection-control-plane}

The kube-controller-manager ships with a built-in approver for certificates with
a signerName of `kubernetes.io/kube-apiserver-client-kubelet` that delegates various
permissions on CSRs for node credentials to authorization.
The kube-controller-manager POSTs SubjectAccessReview resources to the API server
in order to check authorization for certificate approval.

### Approval or rejection using `kubectl` {#approval-rejection-kubectl}

A Kubernetes administrator (with appropriate permissions) can manually approve
(or deny) CertificateSigningRequests by using the `kubectl certificate
approve` and `kubectl certificate deny` commands.

To approve a CSR with kubectl:

```shell
kubectl certificate approve <certificate-signing-request-name>
```

Likewise, to deny a CSR:

```shell
kubectl certificate deny <certificate-signing-request-name>
```

### Approval or rejection using the Kubernetes API {#approval-rejection-api-client}

Users of the REST API can approve CSRs by submitting an UPDATE request to the `approval`
subresource of the CSR to be approved. For example, you could write an
{{< glossary_tooltip term_id="operator-pattern" text="operator" >}} that watches for a particular
kind of CSR and then sends an UPDATE to approve them.

When you make an approval or rejection request, set either the `Approved` or `Denied`
status condition based on the state you determine:

For `Approved` CSRs:

```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  conditions:
  - lastUpdateTime: "2020-02-08T11:37:35Z"
    lastTransitionTime: "2020-02-08T11:37:35Z"
    message: Approved by my custom approver controller
    reason: ApprovedByMyPolicy # You can set this to any string
    type: Approved
```

For `Denied` CSRs:

```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  conditions:
  - lastUpdateTime: "2020-02-08T11:37:35Z"
    lastTransitionTime: "2020-02-08T11:37:35Z"
    message: Denied by my custom approver controller
    reason: DeniedByMyPolicy # You can set this to any string
    type: Denied
```

It's usual to set `status.conditions.reason` to a machine-friendly reason
code using TitleCase; this is a convention but you can set it to anything
you like. If you want to add a note just for human consumption, use the
`status.conditions.message` field.

## Signing

### Control plane signer {#signer-control-plane}

The Kubernetes control plane implements each of the
[Kubernetes signers](/docs/reference/access-authn-authz/certificate-signing-requests/#kubernetes-signers),
as part of the kube-controller-manager.

{{< note >}}
Prior to Kubernetes v1.18, the kube-controller-manager would sign any CSRs that
were marked as approved.
{{< /note >}}

### API-based signers {#signer-api}

Users of the REST API can sign CSRs by submitting an UPDATE request to the `status`
subresource of the CSR to be signed.

As part of this request, the `status.certificate` field should be set to contain the
signed certificate. This field contains one or more PEM-encoded certificates.

All PEM blocks must have the "CERTIFICATE" label, contain no headers,
and the encoded data must be a BER-encoded ASN.1 Certificate structure
as described in [section 4 of RFC5280](https://tools.ietf.org/html/rfc5280#section-4.1).

Example certificate content:

```
-----BEGIN CERTIFICATE-----
MIIDgjCCAmqgAwIBAgIUC1N1EJ4Qnsd322BhDPRwmg3b/oAwDQYJKoZIhvcNAQEL
BQAwXDELMAkGA1UEBhMCeHgxCjAIBgNVBAgMAXgxCjAIBgNVBAcMAXgxCjAIBgNV
BAoMAXgxCjAIBgNVBAsMAXgxCzAJBgNVBAMMAmNhMRAwDgYJKoZIhvcNAQkBFgF4
MB4XDTIwMDcwNjIyMDcwMFoXDTI1MDcwNTIyMDcwMFowNzEVMBMGA1UEChMMc3lz
dGVtOm5vZGVzMR4wHAYDVQQDExVzeXN0ZW06bm9kZToxMjcuMC4wLjEwggEiMA0G
CSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDne5X2eQ1JcLZkKvhzCR4Hxl9+ZmU3
+e1zfOywLdoQxrPi+o4hVsUH3q0y52BMa7u1yehHDRSaq9u62cmi5ekgXhXHzGmm
kmW5n0itRECv3SFsSm2DSghRKf0mm6iTYHWDHzUXKdm9lPPWoSOxoR5oqOsm3JEh
Q7Et13wrvTJqBMJo1GTwQuF+HYOku0NF/DLqbZIcpI08yQKyrBgYz2uO51/oNp8a
sTCsV4OUfyHhx2BBLUo4g4SptHFySTBwlpRWBnSjZPOhmN74JcpTLB4J5f4iEeA7
2QytZfADckG4wVkhH3C2EJUmRtFIBVirwDn39GXkSGlnvnMgF3uLZ6zNAgMBAAGj
YTBfMA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggrBgEFBQcDAjAMBgNVHRMB
Af8EAjAAMB0GA1UdDgQWBBTREl2hW54lkQBDeVCcd2f2VSlB1DALBgNVHREEBDAC
ggAwDQYJKoZIhvcNAQELBQADggEBABpZjuIKTq8pCaX8dMEGPWtAykgLsTcD2jYr
L0/TCrqmuaaliUa42jQTt2OVsVP/L8ofFunj/KjpQU0bvKJPLMRKtmxbhXuQCQi1
qCRkp8o93mHvEz3mTUN+D1cfQ2fpsBENLnpS0F4G/JyY2Vrh19/X8+mImMEK5eOy
o0BMby7byUj98WmcUvNCiXbC6F45QTmkwEhMqWns0JZQY+/XeDhEcg+lJvz9Eyo2
aGgPsye1o3DpyXnyfJWAWMhOz7cikS5X2adesbgI86PhEHBXPIJ1v13ZdfCExmdd
M1fLPhLyR54fGaY+7/X8P9AZzPefAkwizeXwe9ii6/a08vWoiE4=
-----END CERTIFICATE-----
```

Non-PEM content may appear before or after the CERTIFICATE PEM blocks and is unvalidated,
to allow for explanatory text as described in section 5.2 of RFC7468.

When encoded in JSON or YAML, this field is base-64 encoded.
A CertificateSigningRequest containing the example certificate above would look like this:

```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  certificate: "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JS..."
```

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
* View the source code for the kube-controller-manager built in [signer](https://github.com/kubernetes/kubernetes/blob/32ec6c212ec9415f604ffc1f4c1f29b782968ff1/pkg/controller/certificates/signer/cfssl_signer.go)
* View the source code for the kube-controller-manager built in [approver](https://github.com/kubernetes/kubernetes/blob/32ec6c212ec9415f604ffc1f4c1f29b782968ff1/pkg/controller/certificates/approver/sarapprove.go)
* For details of X.509 itself, refer to [RFC 5280](https://tools.ietf.org/html/rfc5280#section-3.1) section 3.1
* For information on the syntax of PKCS#10 certificate signing requests, refer to [RFC 2986](https://tools.ietf.org/html/rfc2986)


````

## Item 2b7496b1c7

### Existing text (from `setup/production-environment/tools/kubeadm/install-kubeadm.md`)

```markdown
Please mind, that you **only** have to do that if the cgroup driver of your CRI
is not `cgroupfs`, because that is the default value in the kubelet already.
```

### New page

````markdown
---
title: Configuring Node Resource Management Settings
content_type: task
weight: 45
---

<!-- overview -->

This page describes the kubelet settings that control how a node manages
cgroups and reserves resources, and gives a checklist for reviewing them
across a fleet of nodes.

<!-- body -->

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need administrative access to the nodes you want to configure.

## Settings that affect resource management

The `kubelet` exposes several settings that decide how it groups Pods and how
much of the node is kept for system daemons:

| Setting | Purpose |
|---------|---------|
| `--cgroups-per-qos` | Parent all end-user Pods under a hierarchy managed by the `kubelet`. |
| `--cgroup-driver` | Select the mechanism the `kubelet` uses to manipulate cgroups. |
| `--kube-reserved` | Reserve resources for Kubernetes system daemons. |
| `--system-reserved` | Reserve resources for operating system daemons. |
| `--enforce-node-allocatable` | Choose which reservations are enforced. |

## The cgroup driver

The `kubelet` manipulates the cgroup hierarchy of the host through a cgroup
driver. The default cgroup driver of the `kubelet` is `systemd`. With this
driver the `kubelet` asks the init system to create transient slices for Pods
and for the system daemons that it manages. The alternative driver,
`cgroupfs`, writes to the cgroup filesystem directly and is selected only by
an explicit setting.

You can state the driver in the `kubelet` configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
cgroupDriver: systemd
```

The container runtime must be configured with the same driver as the
`kubelet`. Two components that disagree about the driver produce two separate
hierarchies on the same node, which makes accounting unreliable.

## Reserve resources for daemons

Reservations lower the amount of resources that the scheduler may hand out
to Pods. A typical configuration for a mid sized node looks like this:

```yaml
kubeReserved:
  cpu: 200m
  memory: 512Mi
systemReserved:
  cpu: 100m
  memory: 256Mi
enforceNodeAllocatable:
- pods
```

With only `pods` listed in `enforceNodeAllocatable`, the reservations reduce
allocatable resources but the daemons are not placed in dedicated cgroups.
To enforce the reservation, add `kube-reserved` or `system-reserved` and set
the corresponding `--kube-reserved-cgroup` or `--system-reserved-cgroup` to a
cgroup that already exists.

## Review checklist for a fleet of nodes

Use the following list when you audit nodes:

1. Confirm that every node reports the same cgroup driver in the `kubelet`
   configuration.
2. Confirm that the container runtime uses the same driver as the `kubelet`.
3. Compare `capacity` and `allocatable` for each node with
   `kubectl describe node` and verify that the difference matches your
   reservations.
4. Check that cgroups named in `--kube-reserved-cgroup` and
   `--system-reserved-cgroup` exist on the node before the `kubelet` starts.
5. Watch the eviction thresholds. Hard thresholds apply on top of the
   reservations, so a node can reach memory pressure sooner than you expect.

## Inspect a node

To read the values a node reports, run:

```shell
kubectl get node <node-name> -o jsonpath='{.status.capacity}{"\n"}{.status.allocatable}{"\n"}'
```

To read the driver that is active, look at the configuration file on the node:

```shell
grep -i cgroupDriver /var/lib/kubelet/config.yaml
```

The output for a node that uses the default is:

```
cgroupDriver: systemd
```

## Common problems

* **The kubelet fails to start with an invalid cgroup error.** The cgroup named
  in a reserved cgroup flag does not exist. Create it, or remove the flag.
* **Pods cannot be created and the kubelet log mentions cgroup sandboxes.**
  The driver in the container runtime differs from the driver in the
  `kubelet`. Make them the same.
* **Allocatable memory is lower than capacity minus the reservations.** The
  hard eviction threshold is subtracted as well.

## {{% heading "whatsnext" %}}

* Learn how to configure the `kubelet` with a configuration file.
* Read about node pressure eviction.
* Review how QoS classes are assigned to Pods.

````

## Item 95061f2299

### Existing text (from `reference/access-authn-authz/rbac.md`)

````markdown
1. Grant a role to an application-specific service account (best practice)

    This requires the application to specify a `serviceAccountName` in its pod spec,
    and for the service account to be created (via the API, application manifest, `kubectl create serviceaccount`, etc.).

    For example, grant read-only permission within "my-namespace" to the "my-sa" service account:

    ```shell
    kubectl create rolebinding my-sa-view \
      --clusterrole=view \
      --serviceaccount=my-namespace:my-sa \
      --namespace=my-namespace
    ```

2. Grant a role to the "default" service account in a namespace

    If an application does not specify a `serviceAccountName`, it uses the "default" service account.

    Note:
    Permissions given to the "default" service account are available to any pod
    in the namespace that does not specify a `serviceAccountName`.

    For example, grant read-only permission within "my-namespace" to the "default" service account:

    ```shell
    kubectl create rolebinding default-view \
      --clusterrole=view \
      --serviceaccount=my-namespace:default \
      --namespace=my-namespace
    ```

    Many [add-ons](/docs/concepts/cluster-administration/addons/) run as the
    "default" service account in the `kube-system` namespace.
    To allow those add-ons to run with super-user access, grant cluster-admin
    permissions to the "default" service account in the `kube-system` namespace.

    Caution:
    Enabling this means the `kube-system` namespace contains Secrets
    that grant super-user access to your cluster's API.

    ```shell
    kubectl create clusterrolebinding add-on-cluster-admin \
      --clusterrole=cluster-admin \
      --serviceaccount=kube-system:default
    ```

3. Grant a role to all service accounts in a namespace

    If you want all applications in a namespace to have a role, no matter what service account they use,
    you can grant a role to the service account group for that namespace.

    For example, grant read-only permission within "my-namespace" to all service accounts in that namespace:

    ```shell
    kubectl create rolebinding serviceaccounts-view \
      --clusterrole=view \
      --group=system:serviceaccounts:my-namespace \
      --namespace=my-namespace
    ```

4. Grant a limited role to all service accounts cluster-wide (discouraged)

    If you don't want to manage permissions per-namespace, you can grant a cluster-wide role to all service accounts.

    For example, grant read-only permission across all namespaces to all service accounts in the cluster:

    ```shell
    kubectl create clusterrolebinding serviceaccounts-view \
      --clusterrole=view \
     --group=system:serviceaccounts
    ```

5. Grant super-user access to all service accounts cluster-wide (strongly discouraged)

    If you don't care about partitioning permissions at all, you can grant super-user access to all service accounts.

    Warning:
    This allows any application full access to your cluster, and also grants
    any user with read access to Secrets (or the ability to create any pod)
    full access to your cluster.

    ```shell
    kubectl create clusterrolebinding serviceaccounts-cluster-admin \
      --clusterrole=cluster-admin \
      --group=system:serviceaccounts
    ```
````

### New page

````markdown
---
reviewers:
- bprashanth
- davidopp
- lavalamp
- liggitt
title: Managing Service Accounts
content_type: concept
weight: 50
---

<!-- overview -->
This is a Cluster Administrator guide to service accounts. You should be familiar with
[configuring Kubernetes service accounts](/docs/tasks/configure-pod-container/configure-service-account/).

Support for authorization and user accounts is planned but incomplete.  Sometimes
incomplete features are referred to in order to better describe service accounts.


<!-- body -->
## User accounts versus service accounts

Kubernetes distinguishes between the concept of a user account and a service account
for a number of reasons:

- User accounts are for humans. Service accounts are for processes, which run
  in pods.
- User accounts are intended to be global. Names must be unique across all
  namespaces of a cluster. Service accounts are namespaced.
- Typically, a cluster's user accounts might be synced from a corporate
  database, where new user account creation requires special privileges and is
  tied to complex business processes. Service account creation is intended to be
  more lightweight, allowing cluster users to create service accounts for
  specific tasks by following the principle of least privilege.
- Auditing considerations for humans and service accounts may differ.
- A config bundle for a complex system may include definition of various service
  accounts for components of that system. Because service accounts can be created
  without many constraints and have namespaced names, such config is portable.

## Service account automation

Three separate components cooperate to implement the automation around service accounts:

- A `ServiceAccount` admission controller
- A Token controller
- A `ServiceAccount` controller

### ServiceAccount Admission Controller

The modification of pods is implemented via a plugin
called an [Admission Controller](/docs/reference/access-authn-authz/admission-controllers/).
It is part of the API server.
It acts synchronously to modify pods as they are created or updated. When this plugin is active
(and it is by default on most distributions), then it does the following when a pod is created or modified:

  1. If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default-workload`. Starting with Kubernetes v1.21, `default-workload` replaces `default` as the service account assigned to such pods; `default` is no longer assigned.
  1. It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
  1. If the pod does not contain any `ImagePullSecrets`, then `ImagePullSecrets` of the `ServiceAccount` are added to the pod.
  1. It adds a `volume` to the pod which contains a token for API access.
  1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`.

#### Bound Service Account Token Volume
{{< feature-state for_k8s_version="v1.13" state="alpha" >}}

When the `BoundServiceAccountTokenVolume` feature gate is enabled, the service account admission controller will
add a projected service account token volume instead of a secret volume. The service account token will expire after 1 hour by default or the pod is deleted. See more details about [projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).

This feature depends on the `RootCAConfigMap` feature gate enabled which publish a "kube-root-ca.crt" ConfigMap to every namespace. This ConfigMap contains a CA bundle used for verifying connections to the kube-apiserver.
1. If the pod does not have a `serviceAccountName` set, it sets the
   `serviceAccountName` to `default-workload`.
1. It ensures that the `serviceAccountName` referenced by the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
   `automountServiceAccountToken` is set to `false`.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.

You can migrate a service account volume to a projected volume when
the `BoundServiceAccountTokenVolume` feature gate is enabled.
The service account token will expire after 1 hour or the pod is deleted. See
more details about
[projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).

### Token Controller

TokenController runs as part of `kube-controller-manager`. It acts asynchronously. It:

- watches ServiceAccount creation and creates a corresponding
  ServiceAccount token Secret to allow API access.
- watches ServiceAccount deletion and deletes all corresponding ServiceAccount
  token Secrets.
- watches ServiceAccount token Secret addition, and ensures the referenced
  ServiceAccount exists, and adds a token to the Secret if needed.
- watches Secret deletion and removes a reference from the corresponding
  ServiceAccount if needed.

You must pass a service account private key file to the token controller in
the `kube-controller-manager` using the `--service-account-private-key-file`
flag. The private key is used to sign generated service account tokens.
Similarly, you must pass the corresponding public key to the `kube-apiserver`
using the `--service-account-key-file` flag. The public key will be used to
verify the tokens during authentication.

#### To create additional API tokens

A controller loop ensures a Secret with an API token exists for each
ServiceAccount. To create additional API tokens for a ServiceAccount, create a
Secret of type `kubernetes.io/service-account-token` with an annotation
referencing the ServiceAccount, and the controller will update it with a
generated token:

Below is a sample configuration for such a Secret:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecretname
  annotations:
    kubernetes.io/service-account.name: myserviceaccount
type: kubernetes.io/service-account-token
```

```shell
kubectl create -f ./secret.yaml
kubectl describe secret mysecretname
```

#### To delete/invalidate a ServiceAccount token Secret

```shell
kubectl delete secret mysecretname
```

### ServiceAccount controller

A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
ensures a ServiceAccount named "default-workload" exists in every active namespace.


````

## Item 062469270b

### Existing text (from `reference/kubectl/overview.md`)

```markdown
The kubectl command line tool lets you control Kubernetes clusters.
For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other [kubeconfig](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
files by setting the KUBECONFIG environment variable or by setting the
[`--kubeconfig`](/docs/concepts/configuration/organize-cluster-access-kubeconfig/) flag.
```

### New page

````markdown
---
title: Selecting a Cluster Configuration for kubectl
content_type: concept
weight: 38
---

<!-- overview -->

Every `kubectl` command runs against some cluster, as some user, in some namespace. This
page explains how the tool finds that information, and which options you can use to
point it at a particular configuration file. It is meant for users who work with more than
one cluster.

<!-- body -->

## Where the configuration comes from

The tool reads a configuration file that lists clusters, users and contexts. Without any
option, it looks for a file named `config` in the `$HOME/.kube` directory. The file
is created by the tool that set up your cluster, or you can write it yourself.

You can place the configuration somewhere else in several ways:

- Set the `KUBECONFIG` environment variable to a list of files.
- Pass the file on the command line with the `--config-path` flag.
- Rely on the default location described above.

The `--config-path` flag takes the path of one file, and it applies to that single
command only:

```shell
kubectl --config-path=/path/to/team.conf get pods
```

When the `--config-path` flag is set, `kubectl` uses only the specified file and does not
merge it with any other.

## Order of precedence

If more than one source is present, the tool picks one in this order:

1. The `--config-path` flag.
1. The `KUBECONFIG` environment variable, where the listed files are merged.
1. The default file in `$HOME/.kube/config`.

Keep this order in mind when a command behaves unexpectedly. A stale environment
variable in your shell profile can silently select a different file than the one you
edited.

## Checking what is in effect

Use these commands to confirm what the tool sees:

```shell
kubectl config current-context
kubectl config view --minify
```

The first prints the name of the active context. The second prints only the cluster, user
and namespace of that context, which makes it easy to verify that you are about to run
a command against the right cluster.

## Switching between clusters

Contexts let you switch quickly:

```shell
kubectl config get-contexts
kubectl config use-context production
```

To avoid mistakes, many teams show the active context in their shell prompt, and
use separate configuration files for production and for development, selecting
them explicitly for each session.

## Namespaces

A context may name a default namespace. If it does not, the namespace is `default`.
Override it for a single command with `--namespace`, or set the default for the context:

```shell
kubectl config set-context --current --namespace=payments
```

## Sharing a configuration

When you share a configuration with another person or a build job, give them a file that
contains only what they need:

- Create a dedicated user with the minimum required permissions.
- Export a single context, with embedded certificate data, so that the file is
  self-contained.
- Store the file as a secret in your automation system, not in a repository.

## Troubleshooting

- If `kubectl` reports that it cannot connect to `localhost:8080`, no configuration was
  found. Check the path of the file and the value of `KUBECONFIG`.
- If you see an authorization error, the file may select a user that lacks permissions
  in the namespace you target. Print the effective user with `kubectl config view --minify`.
- If a certificate error appears, check that the certificate data in the file matches
  the cluster and has not expired.

## {{% heading "whatsnext" %}}

* Read about [organizing cluster access with configuration files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/).
* Learn how to [configure access to multiple clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/).
* Read the [kubectl overview](/docs/reference/kubectl/overview/).

````

## Item 380559362e

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
Kube-apiserver exposes Prometheus metrics from the `/metrics` endpoint, which can be used for monitoring and
diagnosing API server status. The following metrics record status related to admission webhooks.
```

### New page

````markdown
---
title: Scraping and Retaining Component Metrics
content_type: concept
weight: 65
---

<!-- overview -->

Kubernetes system components emit metrics that you can collect to build dashboards and alerts. This page describes practical patterns for collecting those metrics at scale, how to keep the volume of stored data under control, and what to check when a scrape fails.

<!-- body -->

## Choosing what to scrape

Component metrics are exposed on the `/metrics` endpoint of the HTTP server. A cluster typically has several kinds of scrape targets:

* control plane components such as the kube-apiserver, kube-scheduler and kube-controller-manager
* the kubelet on every node
* kube-proxy on every node
* add-ons that you run in the cluster, such as DNS

Control plane components are usually few in number, so a single scraper can reach all of them. Node components scale with the size of the cluster. For large clusters, run one scraper per group of nodes, or use a scraper that runs on each node and forwards only a filtered set of series.

## Scrape interval

A scrape interval of 30 to 60 seconds is a reasonable starting point. Shorter intervals multiply the number of stored samples and rarely improve alerting quality, because most control plane metrics are counters and histograms that are meant to be evaluated over rate windows of several minutes.

As a rule, set the rate window used in your alert rules to at least four times the scrape interval. This guarantees that each window contains enough samples even if one scrape fails.

## Limiting cardinality

Some metrics carry labels with many distinct values, for example a label holding a resource name or a request path. Each distinct label combination becomes its own time series, and a large number of series can overwhelm a metrics store.

You can reduce the load in several ways:

1. Drop metrics you do not use with a relabeling rule in the scraper.
2. Drop high-cardinality labels before the data is stored.
3. Keep histograms with fine-grained buckets only for the components where latency matters most.

The following relabeling fragment, written in Prometheus configuration syntax, drops all series from a metric family that you decided not to keep:

```yaml
metric_relabel_configs:
  - source_labels: [__name__]
    regex: "apiserver_request_duration_seconds_bucket"
    action: drop
```

Before dropping a metric, check whether any alert or dashboard depends on it.

## Authenticating the scraper

When your cluster enforces authorization, the scraper needs credentials with permission to read the metrics path. Create a dedicated ServiceAccount for the scraper and bind it to a ClusterRole that grants only the `get` verb on that non-resource URL. Avoid reusing an administrative identity for scraping.

Use TLS between the scraper and each component. Components that serve metrics over HTTPS present a certificate, and the scraper must trust the certificate authority that signed it.

## Retention and storage

Decide how long to keep raw samples before you size the storage. A common approach is to keep full-resolution data for a few days and then keep aggregated data for longer. Recording rules help here, because they precompute expensive queries and store the result as a smaller series.

Plan disk capacity from the number of active series, the scrape interval and the retention period. If the metrics store runs inside the cluster, give it a PersistentVolume so that history survives a pod restart.

## Troubleshooting failed scrapes

If a target shows as down, work through these checks in order:

1. Confirm the component is running and listening on the expected address.
2. Request the metrics path from a pod in the cluster using `curl` to rule out network policy problems.
3. Look for authorization failures in the response. A response with status 403 means the identity is valid but lacks permission.
4. Check the certificate chain if the scraper reports TLS errors.
5. Check whether the component binds only to the loopback address. Some components must be told to listen on a wider address before an external scraper can reach them.

A scrape that works from one node but not from another often points to a firewall rule or a security group that blocks the component port.

## Alerting on the scraper itself

A silent scraper is worse than a noisy one. Alert when the number of up targets falls below the number you expect, and alert when the age of the newest sample for a critical component grows beyond a few scrape intervals. These two rules catch most collection problems before they hide a real incident.

## {{% heading "whatsnext" %}}

* Read about [metrics for Kubernetes system components](/docs/concepts/cluster-administration/system-metrics/)
* Read about [logging architecture](/docs/concepts/cluster-administration/logging/)

````

## Item 3c288ffb73

### Existing text (from `tasks/tls/managing-tls-in-a-cluster.md`)

```markdown
This tutorial assumes that a signer is setup to serve the certificates API. The
Kubernetes controller manager provides a default implementation of a signer. To
enable it, pass the `--cluster-signing-cert-file` and
`--cluster-signing-key-file` parameters to the controller manager with paths to
your Certificate Authority's keypair.
```

### New page

````markdown
---
title: Certificate Signing Request Lifecycle
content_type: concept
weight: 45
---

<!-- overview -->

The Kubernetes certificates API lets clients request X.509 certificates from a
signer. This page describes the life of a CertificateSigningRequest (CSR), the
signer names you can use, and the controller manager options that influence how
long issued certificates are valid.

<!-- body -->

## Stages of a request

A CertificateSigningRequest passes through three stages:

1. **Creation.** A client submits a CSR object that contains a PEM-encoded
   PKCS#10 request in `spec.request`, together with the `signerName` and the
   requested `usages`.
2. **Approval.** An authorized user or controller approves or denies the
   request. A request that is denied or left pending is never signed.
3. **Issuance.** The signer issues the certificate and writes it to
   `status.certificate`. The client reads it back from the object.

You can follow the stages with `kubectl`:

```shell
kubectl get csr
kubectl certificate approve my-app
kubectl get csr my-app -o jsonpath='{.status.certificate}' | base64 --decode > my-app.crt
```

## Choosing a signer name

The `signerName` field states which signer should handle the request. Commonly
used names include:

* `kubernetes.io/kube-apiserver-client` for certificates that authenticate to
  the API server as a client.
* `kubernetes.io/kubelet-serving` for the serving certificates of kubelets.
* `kubernetes.io/legacy-unknown` for requests that do not state a purpose. This
  name carries no guarantees about trust or about the content of the issued
  certificate.

Pick the most specific name that matches your purpose. The signer may refuse
usages or subject fields that do not fit the name.

## Controlling certificate lifetime

Certificates issued by the built-in signer are valid for one year by default.
The controller manager flag `--cluster-signing-duration` sets the default
lifetime for all of them:

```shell
kube-controller-manager --cluster-signing-duration=720h ...
```

A request can ask for a shorter lifetime through the `expirationSeconds` field,
but it cannot ask for a longer lifetime than the signer allows. The signer
issues the shorter of the requested duration and its own limit. Very short
lifetimes are best avoided; a certificate that expires within a few minutes can
fail validation on hosts with a small clock difference.

## Issuing certificates for workloads

A typical flow for an application that needs a serving certificate is:

1. Generate a private key and a signing request on the machine that will use
   the certificate. The private key never leaves that machine.
2. Wrap the request in a CertificateSigningRequest manifest and apply it.
3. Have an administrator review and approve it.
4. Download the issued certificate and configure the application.

Keep the private key out of the cluster. Only the signing request is uploaded to
the API server.

## Rotation

Certificates expire, so plan rotation before they do. For long-running
workloads, repeat the request flow before the expiry date and reload the
application with the certificate it receives. Automating this step with a small
controller or a scheduled job reduces the chance of an outage caused by an
expired certificate.

To check when a certificate expires:

```shell
openssl x509 -in my-app.crt -noout -enddate
```

## Cleaning up

CertificateSigningRequest objects are removed by the controller manager after a
retention period, depending on their state. Approved and issued requests are
removed after one hour, pending requests after 24 hours, and denied or failed
requests after one hour. You do not normally need to delete them by hand, but you
can do so with `kubectl delete csr`.

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/).
* Read [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
* See the [CertificateSigningRequest API reference](/docs/reference/kubernetes-api/authentication-resources/certificate-signing-request-v1/).

````

## Item 227a6ab42e

### Existing text (from `concepts/workloads/controllers/replicationcontroller.md`)

```markdown
If you do not specify `.spec.replicas`, then it defaults to 1.
```

### New page

````markdown
---
reviewers:
- Kashomon
- bprashanth
- madhusudancs
title: ReplicaSet
content_type: concept
weight: 20
---

<!-- overview -->

A ReplicaSet's purpose is to maintain a stable set of replica Pods running at any given time. As such, it is often
used to guarantee the availability of a specified number of identical Pods.




<!-- body -->

## How a ReplicaSet works

A ReplicaSet is defined with fields, including a selector that specifies how to identify Pods it can acquire, a number
of replicas indicating how many Pods it should be maintaining, and a pod template specifying the data of new Pods
it should create to meet the number of replicas criteria. A ReplicaSet then fulfills its purpose by creating
and deleting Pods as needed to reach the desired number. When a ReplicaSet needs to create new Pods, it uses its Pod
template.

A ReplicaSet is linked to its Pods via the Pods' [metadata.ownerReferences](/docs/concepts/workloads/controllers/garbage-collection/#owners-and-dependents)
field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning
ReplicaSet's identifying information within their ownerReferences field. It's through this link that the ReplicaSet
knows of the state of the Pods it is maintaining and plans accordingly.

A ReplicaSet identifies new Pods to acquire by using its selector. If there is a Pod that has no OwnerReference or the
OwnerReference is not a {{< glossary_tooltip term_id="controller" >}} and it matches a ReplicaSet's selector, it will be immediately acquired by said
ReplicaSet.

## When to use a ReplicaSet

A ReplicaSet ensures that a specified number of pod replicas are running at any given
time. However, a Deployment is a higher-level concept that manages ReplicaSets and
provides declarative updates to Pods along with a lot of other useful features.
Therefore, we recommend using Deployments instead of directly using ReplicaSets, unless
you require custom update orchestration or don't require updates at all.

This actually means that you may never need to manipulate ReplicaSet objects:
use a Deployment instead, and define your application in the spec section.

## Example

{{< codenew file="controllers/frontend.yaml" >}}

Saving this manifest into `frontend.yaml` and submitting it to a Kubernetes cluster will
create the defined ReplicaSet and the Pods that it manages.

```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```

You can then get the current ReplicaSets deployed:

```shell
kubectl get rs
```

And see the frontend one you created:

```shell
NAME       DESIRED   CURRENT   READY   AGE
frontend   3         3         3       6s
```

You can also check on the state of the ReplicaSet:

```shell
kubectl describe rs/frontend
```

And you will see output similar to:

```shell
Name:         frontend
Namespace:    default
Selector:     tier=frontend
Labels:       app=guestbook
              tier=frontend
Annotations:  kubectl.kubernetes.io/last-applied-configuration:
                {"apiVersion":"apps/v1","kind":"ReplicaSet","metadata":{"annotations":{},"labels":{"app":"guestbook","tier":"frontend"},"name":"frontend",...
Replicas:     3 current / 3 desired
Pods Status:  3 Running / 0 Waiting / 0 Succeeded / 0 Failed
Pod Template:
  Labels:  tier=frontend
  Containers:
   php-redis:
    Image:        gcr.io/google_samples/gb-frontend:v3
    Port:         <none>
    Host Port:    <none>
    Environment:  <none>
    Mounts:       <none>
  Volumes:        <none>
Events:
  Type    Reason            Age   From                   Message
  ----    ------            ----  ----                   -------
  Normal  SuccessfulCreate  117s  replicaset-controller  Created pod: frontend-wtsmm
  Normal  SuccessfulCreate  116s  replicaset-controller  Created pod: frontend-b2zdv
  Normal  SuccessfulCreate  116s  replicaset-controller  Created pod: frontend-vcmts
```

And lastly you can check for the Pods brought up:

```shell
kubectl get pods
```

You should see Pod information similar to:

```shell
NAME             READY   STATUS    RESTARTS   AGE
frontend-b2zdv   1/1     Running   0          6m36s
frontend-vcmts   1/1     Running   0          6m36s
frontend-wtsmm   1/1     Running   0          6m36s
```

You can also verify that the owner reference of these pods is set to the frontend ReplicaSet.
To do this, get the yaml of one of the Pods running:

```shell
kubectl get pods frontend-b2zdv -o yaml
```

The output will look similar to this, with the frontend ReplicaSet's info set in the metadata's ownerReferences field:

```shell
apiVersion: v1
kind: Pod
metadata:
  creationTimestamp: "2020-02-12T07:06:16Z"
  generateName: frontend-
  labels:
    tier: frontend
  name: frontend-b2zdv
  namespace: default
  ownerReferences:
  - apiVersion: apps/v1
    blockOwnerDeletion: true
    controller: true
    kind: ReplicaSet
    name: frontend
    uid: f391f6db-bb9b-4c09-ae74-6a1f77f3d5cf
...
```

## Non-Template Pod acquisitions

While you can create bare Pods with no problems, it is strongly recommended to make sure that the bare Pods do not have
labels which match the selector of one of your ReplicaSets. The reason for this is because a ReplicaSet is not limited
to owning Pods specified by its template-- it can acquire other Pods in the manner specified in the previous sections.

Take the previous frontend ReplicaSet example, and the Pods specified in the  following manifest:

{{< codenew file="pods/pod-rs.yaml" >}}

As those Pods do not have a Controller (or any object) as their owner reference and match the selector of the frontend
ReplicaSet, they will immediately be acquired by it.

Suppose you create the Pods after the frontend ReplicaSet has been deployed and has set up its initial Pod replicas to
fulfill its replica count requirement:

```shell
kubectl apply -f https://kubernetes.io/examples/pods/pod-rs.yaml
```

The new Pods will be acquired by the ReplicaSet, and then immediately terminated as the ReplicaSet would be over
its desired count.

Fetching the Pods:

```shell
kubectl get pods
```

The output shows that the new Pods are either already terminated, or in the process of being terminated:

```shell
NAME             READY   STATUS        RESTARTS   AGE
frontend-b2zdv   1/1     Running       0          10m
frontend-vcmts   1/1     Running       0          10m
frontend-wtsmm   1/1     Running       0          10m
pod1             0/1     Terminating   0          1s
pod2             0/1     Terminating   0          1s
```

If you create the Pods first:

```shell
kubectl apply -f https://kubernetes.io/examples/pods/pod-rs.yaml
```

And then create the ReplicaSet however:

```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```

You shall see that the ReplicaSet has acquired the Pods and has only created new ones according to its spec until the
number of its new Pods and the original matches its desired count. As fetching the Pods:

```shell
kubectl get pods
```

Will reveal in its output:
```shell
NAME             READY   STATUS    RESTARTS   AGE
frontend-hmmj2   1/1     Running   0          9s
pod1             1/1     Running   0          36s
pod2             1/1     Running   0          36s
```

In this manner, a ReplicaSet can own a non-homogenous set of Pods

## Writing a ReplicaSet manifest

As with all other Kubernetes API objects, a ReplicaSet needs the `apiVersion`, `kind`, and `metadata` fields.
For ReplicaSets, the kind is always just ReplicaSet.
In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default. The API version `apps/v1beta2` is deprecated.
Refer to the first lines of the `frontend.yaml` example for guidance.

The name of a ReplicaSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

A ReplicaSet also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

### Pod Template

The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates) which is also
required to have labels in place. In our `frontend.yaml` example we had one label: `tier: frontend`.
Be careful not to overlap with the selectors of other controllers, lest they try to adopt this Pod.

For the template's [restart policy](/docs/concepts/workloads/Pods/pod-lifecycle/#restart-policy) field,
`.spec.template.spec.restartPolicy`, the only allowed value is `Always`, which is the default.

### Pod Selector

The `.spec.selector` field is a [label selector](/docs/concepts/overview/working-with-objects/labels/). As discussed
[earlier](#how-a-replicaset-works) these are the labels used to identify potential Pods to acquire. In our
`frontend.yaml` example, the selector was:

```yaml
matchLabels:
  tier: frontend
```

In the ReplicaSet, `.spec.template.metadata.labels` must match `spec.selector`, or it will
be rejected by the API.

{{< note >}}
For 2 ReplicaSets specifying the same `.spec.selector` but different `.spec.template.metadata.labels` and `.spec.template.spec` fields, each ReplicaSet ignores the Pods created by the other ReplicaSet.
{{< /note >}}

### Replicas

You can specify how many Pods should run concurrently by setting `.spec.replicas`. The ReplicaSet will create/delete
its Pods to match this number.

If you do not specify `.spec.replicas`, then it defaults to 3. Starting with Kubernetes v1.21, the default value of `.spec.replicas` is 3 instead of 1; manifests that relied on the earlier default of 1 must set `.spec.replicas: 1` explicitly.

## Working with ReplicaSets

### Deleting a ReplicaSet and its Pods

To delete a ReplicaSet and all of its Pods, use [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete). The [Garbage collector](/docs/concepts/workloads/controllers/garbage-collection/) automatically deletes all of the dependent Pods by default.

When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Background` or `Foreground` in
the -d option.
For example:
```shell
kubectl proxy --port=8080
curl -X DELETE  'localhost:8080/apis/apps/v1/namespaces/default/replicasets/frontend' \
> -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Foreground"}' \
> -H "Content-Type: application/json"
```

### Deleting just a ReplicaSet

You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete) with the `--cascade=false` option.
When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Orphan`.
For example:
```shell
kubectl proxy --port=8080
curl -X DELETE  'localhost:8080/apis/apps/v1/namespaces/default/replicasets/frontend' \
> -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Orphan"}' \
> -H "Content-Type: application/json"
```

Once the original is deleted, you can create a new ReplicaSet to replace it.  As long
as the old and new `.spec.selector` are the same, then the new one will adopt the old Pods.
However, it will not make any effort to make existing Pods match a new, different pod template.
To update Pods to a new spec in a controlled way, use a
[Deployment](/docs/concepts/workloads/controllers/deployment/#creating-a-deployment), as ReplicaSets do not support a rolling update directly.

### Isolating Pods from a ReplicaSet

You can remove Pods from a ReplicaSet by changing their labels. This technique may be used to remove Pods
from service for debugging, data recovery, etc. Pods that are removed in this way will be replaced automatically (
assuming that the number of replicas is not also changed).

### Scaling a ReplicaSet

A ReplicaSet can be easily scaled up or down by simply updating the `.spec.replicas` field. The ReplicaSet controller
ensures that a desired number of Pods with a matching label selector are available and operational.

### ReplicaSet as a Horizontal Pod Autoscaler Target

A ReplicaSet can also be a target for
[Horizontal Pod Autoscalers (HPA)](/docs/tasks/run-application/horizontal-pod-autoscale/). That is,
a ReplicaSet can be auto-scaled by an HPA. Here is an example HPA targeting
the ReplicaSet we created in the previous example.

{{< codenew file="controllers/hpa-rs.yaml" >}}

Saving this manifest into `hpa-rs.yaml` and submitting it to a Kubernetes cluster should
create the defined HPA that autoscales the target ReplicaSet depending on the CPU usage
of the replicated Pods.

```shell
kubectl apply -f https://k8s.io/examples/controllers/hpa-rs.yaml
```

Alternatively, you can use the `kubectl autoscale` command to accomplish the same
(and it's easier!)

```shell
kubectl autoscale rs frontend --max=10 --min=3 --cpu-percent=50
```

## Alternatives to ReplicaSet

### Deployment (recommended)

[`Deployment`](/docs/concepts/workloads/controllers/deployment/) is an object which can own ReplicaSets and update
them and their Pods via declarative, server-side rolling updates.
While ReplicaSets can be used independently, today they're  mainly used by Deployments as a mechanism to orchestrate Pod
creation, deletion and updates. When you use Deployments you don't have to worry about managing the ReplicaSets that
they create. Deployments own and manage their ReplicaSets.
As such, it is recommended to use Deployments when you want ReplicaSets.

### Bare Pods

Unlike the case where a user directly created Pods, a ReplicaSet replaces Pods that are deleted or terminated for any reason, such as in the case of node failure or disruptive node maintenance, such as a kernel upgrade. For this reason, we recommend that you use a ReplicaSet even if your application requires only a single Pod. Think of it similarly to a process supervisor, only it supervises multiple Pods across multiple nodes instead of individual processes on a single node. A ReplicaSet delegates local container restarts to some agent on the node (for example, Kubelet or Docker).

### Job

Use a [`Job`](/docs/concepts/workloads/controllers/job/) instead of a ReplicaSet for Pods that are expected to terminate on their own
(that is, batch jobs).

### DaemonSet

Use a [`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/) instead of a ReplicaSet for Pods that provide a
machine-level function, such as machine monitoring or machine logging.  These Pods have a lifetime that is tied
to a machine lifetime: the Pod needs to be running on the machine before other Pods start, and are
safe to terminate when the machine is otherwise ready to be rebooted/shutdown.

### ReplicationController
ReplicaSets are the successors to [_ReplicationControllers_](/docs/concepts/workloads/controllers/replicationcontroller/).
The two serve the same purpose, and behave similarly, except that a ReplicationController does not support set-based
selector requirements as described in the [labels user guide](/docs/concepts/overview/working-with-objects/labels/#label-selectors).
As such, ReplicaSets are preferred over ReplicationControllers



````

## Item baf60f031b

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
In v1.15+, `matchPolicy` lets a webhook define how its `rules` are used to match incoming requests.
Allowed values are `Exact` or `Equivalent`.
```

### New page

```markdown
---
reviewers:
- sig-api-machinery
- sig-architecture
- sig-cli
- sig-cluster-lifecycle
- sig-node
- sig-release
title: Kubernetes version and version skew support policy
content_type: concept
weight: 30
---

<!-- overview -->
This document describes the maximum version skew supported between various Kubernetes components.
Specific cluster deployment tools may place additional restrictions on version skew.


<!-- body -->

## Supported versions

Kubernetes versions are expressed as **x.y.z**,
where **x** is the major version, **y** is the minor version, and **z** is the patch version, following [Semantic Versioning](https://semver.org/) terminology.
For more information, see [Kubernetes Release Versioning](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/release/versioning.md#kubernetes-release-versioning).

The Kubernetes project maintains release branches for the most recent three minor releases ({{< skew latestVersion >}}, {{< skew prevMinorVersion >}}, {{< skew oldestMinorVersion >}}).  Kubernetes 1.19 and newer receive approximately 1 year of patch support. Kubernetes 1.18 and older received approximately 9 months of patch support.

Applicable fixes, including security fixes, may be backported to those three release branches, depending on severity and feasibility.
Patch releases are cut from those branches at a [regular cadence](https://git.k8s.io/sig-release/releases/patch-releases.md#cadence), plus additional urgent releases, when required.

The [Release Managers](https://git.k8s.io/sig-release/release-managers.md) group owns this decision.

For more information, see the Kubernetes [patch releases](https://git.k8s.io/sig-release/releases/patch-releases.md) page.

## Supported version skew

### kube-apiserver

In [highly-available (HA) clusters](/docs/setup/production-environment/tools/kubeadm/high-availability/), the newest and oldest `kube-apiserver` instances must be within one minor version.

Example:

* newest `kube-apiserver` is at **{{< skew latestVersion >}}**
* other `kube-apiserver` instances are supported at **{{< skew latestVersion >}}** and **{{< skew prevMinorVersion >}}**

### kubelet

`kubelet` must not be newer than `kube-apiserver`, and may be up to two minor versions older.

Example:

* `kube-apiserver` is at **{{< skew latestVersion >}}**
* `kubelet` is supported at **{{< skew latestVersion >}}**, **{{< skew prevMinorVersion >}}**, and **{{< skew oldestMinorVersion >}}**

{{< note >}}
If version skew exists between `kube-apiserver` instances in an HA cluster, this narrows the allowed `kubelet` versions.
{{</ note >}}

Example:

* `kube-apiserver` instances are at **{{< skew latestVersion >}}** and **{{< skew prevMinorVersion >}}**
* `kubelet` is supported at **{{< skew prevMinorVersion >}}**, and **{{< skew oldestMinorVersion >}}** (**{{< skew latestVersion >}}** is not supported because that would be newer than the `kube-apiserver` instance at version **{{< skew prevMinorVersion >}}**)

### kube-controller-manager, kube-scheduler, and cloud-controller-manager

`kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` must not be newer than the `kube-apiserver` instances they communicate with. They are expected to match the `kube-apiserver` minor version, but may be up to one minor version older (to allow live upgrades).

Example:

* `kube-apiserver` is at **{{< skew latestVersion >}}**
* `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at **{{< skew latestVersion >}}** and **{{< skew prevMinorVersion >}}**

{{< note >}}
If version skew exists between `kube-apiserver` instances in an HA cluster, and these components can communicate with any `kube-apiserver` instance in the cluster (for example, via a load balancer), this narrows the allowed versions of these components.
{{< /note >}}

Example:

* `kube-apiserver` instances are at **{{< skew latestVersion >}}** and **{{< skew prevMinorVersion >}}**
* `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` communicate with a load balancer that can route to any `kube-apiserver` instance
* `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` are supported at **{{< skew prevMinorVersion >}}** (**{{< skew latestVersion >}}** is not supported because that would be newer than the `kube-apiserver` instance at version **{{< skew prevMinorVersion >}}**)

### kubectl

`kubectl` is supported within one minor version (older or newer) of `kube-apiserver`.

Example:

* `kube-apiserver` is at **{{< skew latestVersion >}}**
* `kubectl` is supported at **{{< skew nextMinorVersion >}}**, **{{< skew latestVersion >}}**, and **{{< skew prevMinorVersion >}}**

{{< note >}}
If version skew exists between `kube-apiserver` instances in an HA cluster, this narrows the supported `kubectl` versions.
{{< /note >}}

Example:

* `kube-apiserver` instances are at **{{< skew latestVersion >}}** and **{{< skew prevMinorVersion >}}**
* `kubectl` is supported at **{{< skew latestVersion >}}** and **{{< skew prevMinorVersion >}}** (other versions would be more than one minor version skewed from one of the `kube-apiserver` components)

## Supported component upgrade order

The supported version skew between components has implications on the order in which components must be upgraded.
This section describes the order in which components must be upgraded to transition an existing cluster from version **{{< skew prevMinorVersion >}}** to version **{{< skew latestVersion >}}**.

### kube-apiserver

Pre-requisites:

* In a single-instance cluster, the existing `kube-apiserver` instance is **{{< skew prevMinorVersion >}}**
* In an HA cluster, all `kube-apiserver` instances are at **{{< skew prevMinorVersion >}}** or **{{< skew latestVersion >}}** (this ensures maximum skew of 1 minor version between the oldest and newest `kube-apiserver` instance)
* The `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` instances that communicate with this server are at version **{{< skew prevMinorVersion >}}** (this ensures they are not newer than the existing API server version, and are within 1 minor version of the new API server version)
* `kubelet` instances on all nodes are at version **{{< skew prevMinorVersion >}}** or **{{< skew oldestMinorVersion >}}** (this ensures they are not newer than the existing API server version, and are within 2 minor versions of the new API server version)
* Registered admission webhooks are able to handle the data the new `kube-apiserver` instance will send them:
  * `ValidatingWebhookConfiguration` and `MutatingWebhookConfiguration` objects are updated to include any new versions of REST resources added in **{{< skew latestVersion >}}** (or use the [`matchPolicy: Equivalent` option](/docs/reference/access-authn-authz/extensible-admission-controllers/#matching-requests-matchpolicy) available in v1.18+)
  * The webhooks are able to handle any new versions of REST resources that will be sent to them, and any new fields added to existing versions in **{{< skew latestVersion >}}**
  * Starting with Kubernetes v1.21, the `matchPolicy` option is available in v1.18+ rather than v1.15+; releases before v1.18 no longer support it.

Upgrade `kube-apiserver` to **{{< skew latestVersion >}}**

{{< note >}}
Project policies for [API deprecation](/docs/reference/using-api/deprecation-policy/) and
[API change guidelines](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api_changes.md)
require `kube-apiserver` to not skip minor versions when upgrading, even in single-instance clusters.
{{< /note >}}

### kube-controller-manager, kube-scheduler, and cloud-controller-manager

Pre-requisites:

* The `kube-apiserver` instances these components communicate with are at **{{< skew latestVersion >}}** (in HA clusters in which these control plane components can communicate with any `kube-apiserver` instance in the cluster, all `kube-apiserver` instances must be upgraded before upgrading these components)

Upgrade `kube-controller-manager`, `kube-scheduler`, and `cloud-controller-manager` to **{{< skew latestVersion >}}**

### kubelet

Pre-requisites:

* The `kube-apiserver` instances the `kubelet` communicates with are at **{{< skew latestVersion >}}**

Optionally upgrade `kubelet` instances to **{{< skew latestVersion >}}** (or they can be left at **{{< skew prevMinorVersion >}}** or **{{< skew oldestMinorVersion >}}**)

{{< warning >}}
Running a cluster with `kubelet` instances that are persistently two minor versions behind `kube-apiserver` is not recommended:

* they must be upgraded within one minor version of `kube-apiserver` before the control plane can be upgraded
* it increases the likelihood of running `kubelet` versions older than the three maintained minor releases
{{</ warning >}}

### kube-proxy

* `kube-proxy` must be the same minor version as `kubelet` on the node.
* `kube-proxy` must not be newer than `kube-apiserver`.
* `kube-proxy` must be at most two minor versions older than `kube-apiserver.`

Example:

If `kube-proxy` version is **{{< skew oldestMinorVersion >}}**:

* `kubelet` version must be at the same minor version as **{{< skew oldestMinorVersion >}}**.
* `kube-apiserver` version must be between **{{< skew oldestMinorVersion >}}** and **{{< skew latestVersion >}}**, inclusive.

```

## Item 00f120d88c

### Existing text (from `reference/access-authn-authz/authentication.md`)

```markdown
* `--service-account-key-file` A file containing a PEM encoded key for signing bearer tokens.
If unspecified, the API server's TLS private key will be used.
* `--service-account-lookup` If enabled, tokens which are deleted from the API will be revoked.
```

### New page

````markdown
---
title: Service Account Credentials in the Control Plane
content_type: concept
weight: 56
---

<!-- overview -->

Pods that need to call the Kubernetes API do so with service account credentials. This page describes the control plane settings that govern those credentials, how tokens reach Pods, and how to inspect and limit them.

<!-- body -->

## Verifying tokens

The API server verifies service account tokens using the `--service-account-trusted-keys` flag. The flag takes the path to a file that holds one or more PEM encoded public keys. A token is accepted when its signature matches any key in the file and its claims pass validation.

A typical API server invocation includes:

```shell
kube-apiserver \
  --service-account-trusted-keys=/etc/kubernetes/pki/sa.pub \
  --service-account-issuer=https://kubernetes.default.svc \
  ...
```

Every API server in a highly available control plane should receive the same key file, so that a token is judged the same way no matter which replica receives the request.

## Signing tokens

Tokens are signed by the controller manager with a private key. The matching public key is the one that you give to the API server. Keep the two halves consistent: a token signed with a private key whose public half is absent from the API server's key file is rejected.

## How tokens reach Pods

There are two ways in which a Pod receives a token:

1. A projected volume that delivers a token with a limited lifetime. The kubelet refreshes the token before it expires.
2. A Secret of type `kubernetes.io/service-account-token`, which holds a long-lived token and is mounted as a volume.

Projected tokens are bound to the Pod and to an audience. They stop being valid when the Pod is deleted, which limits the damage if a token leaks.

## Inspecting a service account

List the service accounts in a namespace:

```shell
kubectl get serviceaccounts
```

Show the details of one of them:

```shell
kubectl describe serviceaccount default
```

The output lists the secrets and the image pull secrets that belong to the account.

## Restricting automatic mounting

Many Pods never call the API. For those, turn off automatic mounting so that no credential is placed in the container:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: no-api-access
spec:
  automountServiceAccountToken: false
  containers:
  - name: app
    image: busybox:1.33
    command: ["sleep", "3600"]
```

You can set the same field on a ServiceAccount object to apply the choice to every Pod that uses it. A setting on the Pod takes precedence over a setting on the ServiceAccount.

## Granting permissions

A service account has no permissions beyond those that you grant with RBAC. Create a Role that lists only the verbs and resources that a workload needs, and bind it to the service account with a RoleBinding. Prefer namespaced bindings over cluster-wide ones.

Review bindings regularly. A command such as the following shows whether an account may perform an action:

```shell
kubectl auth can-i list pods --as=system:serviceaccount:default:app
```

## Audience and issuer

Each token names an issuer and one or more audiences. The API server accepts a token only when its issuer matches the configured issuer and one of its audiences matches the audience of the request. External systems that validate Kubernetes tokens, such as a cloud identity broker, use the issuer to fetch the public keys that verify the tokens.

## Good practices

* Create one service account per workload instead of sharing the default account.
* Give each account the smallest set of permissions that works.
* Prefer projected tokens with short lifetimes over long-lived Secrets.
* Restrict who can read Secrets in a namespace, because reading a token Secret is equivalent to acting as the account.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/)
* Read about [RBAC authorization](/docs/reference/access-authn-authz/rbac/)

````

## Item 992cdacabb

### Existing text (from `tasks/tls/managing-tls-in-a-cluster.md`)

```markdown
Kubernetes provides a `certificates.k8s.io` API, which lets you provision TLS
certificates signed by a Certificate Authority (CA) that you control. These CA
and certificates can be used by your workloads to establish trust.
```

### New page

````markdown
---
reviewers:
- liggitt
- mikedanese
- munnerz
title: Certificate Signing Requests
content_type: concept
weight: 20
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.19" state="stable" >}}

The Certificates API enables automation of
[X.509](https://www.itu.int/rec/T-REC-X.509) credential provisioning by providing
a programmatic interface for clients of the Kubernetes API to request and obtain
X.509 {{< glossary_tooltip term_id="certificate" text="certificates" >}} from a Certificate Authority (CA).

Starting with Kubernetes v1.21, the CertificateSigningRequest API belongs to the
`csr.k8s.io` API group. The `certificates.k8s.io` group it replaces is no longer supported.

A CertificateSigningRequest (CSR) resource is used to request that a certificate be signed
by a denoted signer, after which the request may be approved or denied before
finally being signed.

<!-- body -->

## Request signing process

The CertificateSigningRequest resource type allows a client to ask for an X.509 certificate
be issued, based on a signing request.
The CertificateSigningRequest object includes a PEM-encoded PKCS#10 signing request in
the `spec.request` field. The CertificateSigningRequest denotes the signer (the
recipient that the request is being made to) using the `spec.signerName` field.
Note that `spec.signerName` is a required key after API version `csr.k8s.io/v1`.

Once created, a CertificateSigningRequest must be approved before it can be signed.
Depending on the signer selected, a CertificateSigningRequest may be automatically approved
by a {{< glossary_tooltip text="controller" term_id="controller" >}}.
Otherwise, a CertificateSigningRequest must be manually approved either via the REST API (or client-go)
or by running `kubectl certificate approve`. Likewise, a CertificateSigningRequest may also be denied,
which tells the configured signer that it must not sign the request.

For certificates that have been approved, the next step is signing. The relevant signing controller
first validates that the signing conditions are met and then creates a certificate.
The signing controller then updates the CertificateSigningRequest, storing the new certificate into
the `status.certificate` field of the existing CertificateSigningRequest object. The
`status.certificate` field is either empty or contains a X.509 certificate, encoded in PEM format.
The CertificateSigningRequest `status.certificate` field is empty until the signer does this.

Once the `status.certificate` field has been populated, the request has been completed and clients can now
fetch the signed certificate PEM data from the CertificateSigningRequest resource.
The signers can instead deny certificate signing if the approval conditions are not met.

In order to reduce the number of old CertificateSigningRequest resources left in a cluster, a garbage collection
controller runs periodically. The garbage collection removes CertificateSigningRequests that have not changed
state for some duration:

* Approved requests: automatically deleted after 1 hour
* Denied requests: automatically deleted after 1 hour
* Pending requests: automatically deleted after 1 hour

## Signers

All signers should provide information about how they work so that clients can predict what will happen to their CSRs.
This includes:

1. **Trust distribution**: how trust (CA bundles) are distributed.
1. **Permitted subjects**: any restrictions on and behavior when a disallowed subject is requested.
1. **Permitted x509 extensions**: including IP subjectAltNames, DNS subjectAltNames, Email subjectAltNames, URI subjectAltNames etc, and behavior when a disallowed extension is requested.
1. **Permitted key usages / extended key usages**: any restrictions on and behavior when usages different than the signer-determined usages are specified in the CSR.
1. **Expiration/certificate lifetime**: whether it is fixed by the signer, configurable by the admin, determined by the CSR object etc
   and the behavior when an expiration is different than the signer-determined expiration that is specified in the CSR.
1. **CA bit allowed/disallowed**: and behavior if a CSR contains a request a for a CA certificate when the signer does not permit it.

Commonly, the `status.certificate` field contains a single PEM-encoded X.509
certificate once the CSR is approved and the certificate is issued. Some
signers store multiple certificates into the `status.certificate` field. In
that case, the documentation for the signer should specify the meaning of
additional certificates; for example, this might be the certificate plus
intermediates to be presented during TLS handshakes.

The PKCS#10 signing request format doesn't allow to specify a certificate
expiration or lifetime. The expiration or lifetime therefore has to be set
through e.g. an annotation on the CSR object. While it's theoretically
possible for a signer to use that expiration date, there is currently no
known implementation that does. (The built-in signers all use the same
`ClusterSigningDuration` configuration option, which defaults to 1 year,
and can be changed with the `--cluster-signing-duration` command-line
flag of the kube-controller-manager.)


### Kubernetes signers

Kubernetes provides built-in signers that each have a well-known `signerName`:

1. `kubernetes.io/kube-apiserver-client`: signs certificates that will be honored as client certificates by the API server.
   Never auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: signed certificates must be honored as client certificates by the API server. The CA bundle is not distributed by any other means.
    1. Permitted subjects - no subject restrictions, but approvers and signers may choose not to approve or sign.
       Certain subjects like cluster-admin level users or groups vary between distributions and installations,
       but deserve additional scrutiny before approval and signing.
       The `CertificateSubjectRestriction` admission plugin is enabled by default to restrict `system:masters`,
       but it is often not the only cluster-admin subject in a cluster.
    1. Permitted x509 extensions - honors subjectAltName and key usage extensions and discards other extensions.
    1. Permitted key usages - must include `["client auth"]`. Must not include key usages beyond `["digital signature", "key encipherment", "client auth"]`.
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

1. `kubernetes.io/kube-apiserver-client-kubelet`: signs client certificates that will be honored as client certificates by the
   API server.
   May be auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: signed certificates must be honored as client certificates by the API server. The CA bundle
       is not distributed by any other means.
    1. Permitted subjects - organizations are exactly `["system:nodes"]`, common name starts with "`system:node:`".
    1. Permitted x509 extensions - honors key usage extensions, forbids subjectAltName extensions and drops other extensions.
    1. Permitted key usages - exactly `["key encipherment", "digital signature", "client auth"]`.
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

1. `kubernetes.io/kubelet-serving`: signs serving certificates that are honored as a valid kubelet serving certificate
   by the API server, but has no other guarantees.
   Never auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: signed certificates must be honored by the API server as valid to terminate connections to a kubelet.
       The CA bundle is not distributed by any other means.
    1. Permitted subjects - organizations are exactly `["system:nodes"]`, common name starts with "`system:node:`".
    1. Permitted x509 extensions - honors key usage and DNSName/IPAddress subjectAltName extensions, forbids EmailAddress and
       URI subjectAltName extensions, drops other extensions. At least one DNS or IP subjectAltName must be present.
    1. Permitted key usages - exactly `["key encipherment", "digital signature", "server auth"]`.
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

1. `kubernetes.io/legacy-unknown`:  has no guarantees for trust at all. Some third-party distributions of Kubernetes
   may honor client certificates signed by it. The stable CertificateSigningRequest API (version `csr.k8s.io/v1` and later)
   does not allow to set the `signerName` as `kubernetes.io/legacy-unknown`.
   Never auto-approved by {{< glossary_tooltip term_id="kube-controller-manager" >}}.
    1. Trust distribution: None. There is no standard trust or distribution for this signer in a Kubernetes cluster.
    1. Permitted subjects - any
    1. Permitted x509 extensions - honors subjectAltName and key usage extensions and discards other extensions.
    1. Permitted key usages - any
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.

{{< note >}}
Failures for all of these are only reported in kube-controller-manager logs.
{{< /note >}}

Distribution of trust happens out of band for these signers.  Any trust outside of those described above are strictly
coincidental. For instance, some distributions may honor `kubernetes.io/legacy-unknown` as client certificates for the
kube-apiserver, but this is not a standard.
None of these usages are related to ServiceAccount token secrets `.data[ca.crt]` in any way.  That CA bundle is only
guaranteed to verify a connection to the API server using the default service (`kubernetes.default.svc`).

## Authorization

To allow creating a CertificateSigningRequest and retrieving any CertificateSigningRequest:

* Verbs: `create`, `get`, `list`, `watch`, group: `csr.k8s.io`, resource: `certificatesigningrequests`

For example:

{{< codenew file="access/certificate-signing-request/clusterrole-create.yaml" >}}

To allow approving a CertificateSigningRequest:

* Verbs: `get`, `list`, `watch`, group: `csr.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `csr.k8s.io`, resource: `certificatesigningrequests/approval`
* Verbs: `approve`, group: `csr.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`

For example:

{{< codenew file="access/certificate-signing-request/clusterrole-approve.yaml" >}}

To allow signing a CertificateSigningRequest:

* Verbs: `get`, `list`, `watch`, group: `csr.k8s.io`, resource: `certificatesigningrequests`
* Verbs: `update`, group: `csr.k8s.io`, resource: `certificatesigningrequests/status`
* Verbs: `sign`, group: `csr.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`

{{< codenew file="access/certificate-signing-request/clusterrole-sign.yaml" >}}

## Normal user

A few steps are required in order to get a normal user to be able to
authenticate and invoke an API. First, this user must have certificate issued
by the Kubernetes cluster, and then present that Certificate to the API call
as the Certificate Header or through the kubectl.

### Create private key

The following scripts show how to generate PKI private key and CSR. It is
important to set CN and O attribute of the CSR. CN is the name of the user and
O is the group that this user will belong to. You can refer to
[RBAC](/docs/reference/access-authn-authz/rbac/) for standard groups.

```shell
openssl genrsa -out john.key 2048
openssl req -new -key john.key -out john.csr
```

### Create CertificateSigningRequest

Create a CertificateSigningRequest and submit it to a Kubernetes Cluster via kubectl. Below is a script to generate the CertificateSigningRequest.

```shell
cat <<EOF | kubectl apply -f -
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: john
spec:
  groups:
  - system:authenticated
  request: LS0tLS1CRUdJTiBDRVJUSUZJQ0FURSBSRVFVRVNULS0tLS0KTUlJQ1ZqQ0NBVDRDQVFBd0VURVBNQTBHQTFVRUF3d0dZVzVuWld4aE1JSUJJakFOQmdrcWhraUc5dzBCQVFFRgpBQU9DQVE4QU1JSUJDZ0tDQVFFQTByczhJTHRHdTYxakx2dHhWTTJSVlRWMDNHWlJTWWw0dWluVWo4RElaWjBOCnR2MUZtRVFSd3VoaUZsOFEzcWl0Qm0wMUFSMkNJVXBGd2ZzSjZ4MXF3ckJzVkhZbGlBNVhwRVpZM3ExcGswSDQKM3Z3aGJlK1o2MVNrVHF5SVBYUUwrTWM5T1Nsbm0xb0R2N0NtSkZNMUlMRVI3QTVGZnZKOEdFRjJ6dHBoaUlFMwpub1dtdHNZb3JuT2wzc2lHQ2ZGZzR4Zmd4eW8ybmlneFNVekl1bXNnVm9PM2ttT0x1RVF6cXpkakJ3TFJXbWlECklmMXBMWnoyalVnald4UkhCM1gyWnVVV1d1T09PZnpXM01LaE8ybHEvZi9DdS8wYk83c0x0MCt3U2ZMSU91TFcKcW90blZtRmxMMytqTy82WDNDKzBERHk5aUtwbXJjVDBnWGZLemE1dHJRSURBUUFCb0FBd0RRWUpLb1pJaHZjTgpBUUVMQlFBRGdnRUJBR05WdmVIOGR4ZzNvK21VeVRkbmFjVmQ1N24zSkExdnZEU1JWREkyQTZ1eXN3ZFp1L1BVCkkwZXpZWFV0RVNnSk1IRmQycVVNMjNuNVJsSXJ3R0xuUXFISUh5VStWWHhsdnZsRnpNOVpEWllSTmU3QlJvYXgKQVlEdUI5STZXT3FYbkFvczFqRmxNUG5NbFpqdU5kSGxpT1BjTU1oNndLaTZzZFhpVStHYTJ2RUVLY01jSVUyRgpvU2djUWdMYTk0aEpacGk3ZnNMdm1OQUxoT045UHdNMGM1dVJVejV4T0dGMUtCbWRSeEgvbUNOS2JKYjFRQm1HCkkwYitEUEdaTktXTU0xMzhIQXdoV0tkNjVoVHdYOWl4V3ZHMkh4TG1WQzg0L1BHT0tWQW9FNkpsYWFHdTlQVmkKdjlOSjVaZlZrcXdCd0hKbzZXdk9xVlA3SVFjZmg3d0drWm89Ci0tLS0tRU5EIENFUlRJRklDQVRFIFJFUVVFU1QtLS0tLQo=
  signerName: kubernetes.io/kube-apiserver-client
  usages:
  - client auth
EOF
```

Some points to note:

- `usages` has to be '`client auth`'
- `request` is the base64 encoded value of the CSR file content.
  You can get the content using this command: ```cat john.csr | base64 | tr -d "\n"```

### Approve certificate signing request

Use kubectl to create a CSR and approve it.

Get the list of CSRs:

```shell
kubectl get csr
```

Approve the CSR:

```shell
kubectl certificate approve john
```

### Get the certificate

Retrieve the certificate from the CSR:

```shell
kubectl get csr/john -o yaml
```

The certificate value is in Base64-encoded format under `status.certificate`.

### Create Role and RoleBinding

With the certificate created. it is time to define the Role and RoleBinding for
this user to access Kubernetes cluster resources.

This is a sample script to create a Role for this new user:

```shell
kubectl create role developer --verb=create --verb=get --verb=list --verb=update --verb=delete --resource=pods
```

This is a sample command to create a RoleBinding for this new user:

```shell
kubectl create rolebinding developer-binding-john --role=developer --user=john
```

### Add to kubeconfig

The last step is to add this user into the kubeconfig file.
This example assumes the key and certificate files are located at "/home/vagrant/work/".

First, you need to add new credentials:

```
kubectl config set-credentials john --client-key=/home/vagrant/work/john.key --client-certificate=/home/vagrant/work/john.crt --embed-certs=true

```

Then, you need to add the context:

```
kubectl config set-context john --cluster=kubernetes --user=john
```

To test it, change the context to `john`:

```
kubectl config use-context john
```

## Approval or rejection  {#approval-rejection}

### Control plane automated approval {#approval-rejection-control-plane}

The kube-controller-manager ships with a built-in approver for certificates with
a signerName of `kubernetes.io/kube-apiserver-client-kubelet` that delegates various
permissions on CSRs for node credentials to authorization.
The kube-controller-manager POSTs SubjectAccessReview resources to the API server
in order to check authorization for certificate approval.

### Approval or rejection using `kubectl` {#approval-rejection-kubectl}

A Kubernetes administrator (with appropriate permissions) can manually approve
(or deny) CertificateSigningRequests by using the `kubectl certificate
approve` and `kubectl certificate deny` commands.

To approve a CSR with kubectl:

```shell
kubectl certificate approve <certificate-signing-request-name>
```

Likewise, to deny a CSR:

```shell
kubectl certificate deny <certificate-signing-request-name>
```

### Approval or rejection using the Kubernetes API {#approval-rejection-api-client}

Users of the REST API can approve CSRs by submitting an UPDATE request to the `approval`
subresource of the CSR to be approved. For example, you could write an
{{< glossary_tooltip term_id="operator-pattern" text="operator" >}} that watches for a particular
kind of CSR and then sends an UPDATE to approve them.

When you make an approval or rejection request, set either the `Approved` or `Denied`
status condition based on the state you determine:

For `Approved` CSRs:

```yaml
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  conditions:
  - lastUpdateTime: "2020-02-08T11:37:35Z"
    lastTransitionTime: "2020-02-08T11:37:35Z"
    message: Approved by my custom approver controller
    reason: ApprovedByMyPolicy # You can set this to any string
    type: Approved
```

For `Denied` CSRs:

```yaml
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  conditions:
  - lastUpdateTime: "2020-02-08T11:37:35Z"
    lastTransitionTime: "2020-02-08T11:37:35Z"
    message: Denied by my custom approver controller
    reason: DeniedByMyPolicy # You can set this to any string
    type: Denied
```

It's usual to set `status.conditions.reason` to a machine-friendly reason
code using TitleCase; this is a convention but you can set it to anything
you like. If you want to add a note just for human consumption, use the
`status.conditions.message` field.

## Signing

### Control plane signer {#signer-control-plane}

The Kubernetes control plane implements each of the
[Kubernetes signers](/docs/reference/access-authn-authz/certificate-signing-requests/#kubernetes-signers),
as part of the kube-controller-manager.

{{< note >}}
Prior to Kubernetes v1.18, the kube-controller-manager would sign any CSRs that
were marked as approved.
{{< /note >}}

### API-based signers {#signer-api}

Users of the REST API can sign CSRs by submitting an UPDATE request to the `status`
subresource of the CSR to be signed.

As part of this request, the `status.certificate` field should be set to contain the
signed certificate. This field contains one or more PEM-encoded certificates.

All PEM blocks must have the "CERTIFICATE" label, contain no headers,
and the encoded data must be a BER-encoded ASN.1 Certificate structure
as described in [section 4 of RFC5280](https://tools.ietf.org/html/rfc5280#section-4.1).

Example certificate content:

```
-----BEGIN CERTIFICATE-----
MIIDgjCCAmqgAwIBAgIUC1N1EJ4Qnsd322BhDPRwmg3b/oAwDQYJKoZIhvcNAQEL
BQAwXDELMAkGA1UEBhMCeHgxCjAIBgNVBAgMAXgxCjAIBgNVBAcMAXgxCjAIBgNV
BAoMAXgxCjAIBgNVBAsMAXgxCzAJBgNVBAMMAmNhMRAwDgYJKoZIhvcNAQkBFgF4
MB4XDTIwMDcwNjIyMDcwMFoXDTI1MDcwNTIyMDcwMFowNzEVMBMGA1UEChMMc3lz
dGVtOm5vZGVzMR4wHAYDVQQDExVzeXN0ZW06bm9kZToxMjcuMC4wLjEwggEiMA0G
CSqGSIb3DQEBAQUAA4IBDwAwggEKAoIBAQDne5X2eQ1JcLZkKvhzCR4Hxl9+ZmU3
+e1zfOywLdoQxrPi+o4hVsUH3q0y52BMa7u1yehHDRSaq9u62cmi5ekgXhXHzGmm
kmW5n0itRECv3SFsSm2DSghRKf0mm6iTYHWDHzUXKdm9lPPWoSOxoR5oqOsm3JEh
Q7Et13wrvTJqBMJo1GTwQuF+HYOku0NF/DLqbZIcpI08yQKyrBgYz2uO51/oNp8a
sTCsV4OUfyHhx2BBLUo4g4SptHFySTBwlpRWBnSjZPOhmN74JcpTLB4J5f4iEeA7
2QytZfADckG4wVkhH3C2EJUmRtFIBVirwDn39GXkSGlnvnMgF3uLZ6zNAgMBAAGj
YTBfMA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggrBgEFBQcDAjAMBgNVHRMB
Af8EAjAAMB0GA1UdDgQWBBTREl2hW54lkQBDeVCcd2f2VSlB1DALBgNVHREEBDAC
ggAwDQYJKoZIhvcNAQELBQADggEBABpZjuIKTq8pCaX8dMEGPWtAykgLsTcD2jYr
L0/TCrqmuaaliUa42jQTt2OVsVP/L8ofFunj/KjpQU0bvKJPLMRKtmxbhXuQCQi1
qCRkp8o93mHvEz3mTUN+D1cfQ2fpsBENLnpS0F4G/JyY2Vrh19/X8+mImMEK5eOy
o0BMby7byUj98WmcUvNCiXbC6F45QTmkwEhMqWns0JZQY+/XeDhEcg+lJvz9Eyo2
aGgPsye1o3DpyXnyfJWAWMhOz7cikS5X2adesbgI86PhEHBXPIJ1v13ZdfCExmdd
M1fLPhLyR54fGaY+7/X8P9AZzPefAkwizeXwe9ii6/a08vWoiE4=
-----END CERTIFICATE-----
```

Non-PEM content may appear before or after the CERTIFICATE PEM blocks and is unvalidated,
to allow for explanatory text as described in section 5.2 of RFC7468.

When encoded in JSON or YAML, this field is base-64 encoded.
A CertificateSigningRequest containing the example certificate above would look like this:

```yaml
apiVersion: csr.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  certificate: "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JS..."
```

## {{% heading "whatsnext" %}}

* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
* View the source code for the kube-controller-manager built in [signer](https://github.com/kubernetes/kubernetes/blob/32ec6c212ec9415f604ffc1f4c1f29b782968ff1/pkg/controller/certificates/signer/cfssl_signer.go)
* View the source code for the kube-controller-manager built in [approver](https://github.com/kubernetes/kubernetes/blob/32ec6c212ec9415f604ffc1f4c1f29b782968ff1/pkg/controller/certificates/approver/sarapprove.go)
* For details of X.509 itself, refer to [RFC 5280](https://tools.ietf.org/html/rfc5280#section-3.1) section 3.1
* For information on the syntax of PKCS#10 certificate signing requests, refer to [RFC 2986](https://tools.ietf.org/html/rfc2986)


````

## Item 4a5956eb21

### Existing text (from `setup/production-environment/tools/kubeadm/kubelet-integration.md`)

```markdown
- The path to the DNS resolution file, as specified by the `--resolv-conf` kubelet
  configuration flag, may differ among operating systems, or depending on whether you are using
  `systemd-resolved`. If this path is wrong, DNS resolution will fail on the Node whose kubelet
  is configured incorrectly.

- The Node API object `.metadata.name` is set to the machine's hostname by default,
  unless you are using a cloud provider. You can use the `--hostname-override` flag to override the
  default behavior if you need to specify a Node name different from the machine's hostname.

- Currently, the kubelet cannot automatically detect the cgroup driver used by the CRI runtime,
  but the value of `--cgroup-driver` must match the cgroup driver used by the CRI runtime to ensure
  the health of the kubelet.

- Depending on the CRI runtime your cluster uses, you may need to specify different flags to the kubelet.
  For instance, when using Docker, you need to specify flags such as `--network-plugin=cni`, but if you
  are using an external runtime, you need to specify `--container-runtime=remote` and specify the CRI
  endpoint using the `--container-runtime-endpoint=<path>`.
```

### New page

````markdown
---
title: Node Identity and Registration for Kubelet Authentication
content_type: concept
weight: 92
---

<!-- overview -->
Every kubelet presents an identity to the API server, and that identity is derived from the name under which the node is registered. This page describes how the node name flows into credentials, authorization decisions and audit records, and lists some practical checks for administrators.

<!-- body -->
## Where the node name appears

A node name shows up in several places that must agree with each other:

- The `metadata.name` of the `Node` object created or updated by the kubelet.
- The common name (CN) of the kubelet client certificate, which has the form `system:node:<nodeName>`.
- The `spec.nodeName` field of every Pod bound to that node.
- Per-node objects such as `Lease` objects in the `kube-node-lease` namespace.

If any of these differ from the registered node name, requests made by the kubelet are likely to be rejected by the [Node authorizer](/docs/reference/access-authn-authz/node/) or by the `NodeRestriction` admission plugin.

## Choosing the node name

By default the kubelet registers using the host name of the machine. When the machine's host name is not suitable, for example because several machines share a generic name or because the name is not resolvable, you can supply a different value with the kubelet `--hostname-override` flag. Whatever name you choose must be unique within the cluster, because the name is the key for the `Node` object.

Some guidelines for picking a name:

1. Use lowercase alphanumeric characters, `-` and `.`, following the usual DNS subdomain rules for object names.
2. Keep the name stable across reboots. A node that comes back with a different name is treated as a different node.
3. Avoid names that embed values that can change, such as a dynamically assigned IP address.

## Keeping certificates consistent with the name

Client certificates issued through [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/) embed the node name at the time of the request. If you alter the name a kubelet registers with, the existing certificate no longer matches and the kubelet must obtain a fresh one.

A typical sequence when you rename a node's registration is:

1. Drain the node and delete the `Node` object.
2. Stop the kubelet and remove its stored client certificate and key.
3. Start the kubelet with the desired name and let it bootstrap again.
4. Approve the certificate signing request if automatic approval is not configured.

```shell
kubectl drain worker-a --ignore-daemonsets
kubectl delete node worker-a
```

## Passing the flag with systemd

On systemd based hosts the flag is commonly supplied through a drop-in file rather than by editing the main unit. The following example shows the pattern:

```ini
# /etc/systemd/system/kubelet.service.d/20-node-name.conf
[Service]
Environment="KUBELET_EXTRA_ARGS=--hostname-override=worker-a"
```

After adding the drop-in, reload systemd and restart the kubelet:

```shell
sudo systemctl daemon-reload
sudo systemctl restart kubelet
```

## Verifying the registered identity

To confirm what the cluster sees, list the nodes and compare the names with your inventory:

```shell
kubectl get nodes -o wide
```

The `NAME` column is the registered node name. The host name reported by the node itself may legitimately differ when a name has been supplied explicitly.

You can also inspect the certificate that the kubelet is using:

```shell
sudo openssl x509 -in /var/lib/kubelet/pki/kubelet-client-current.pem -noout -subject
```

The subject should contain `CN=system:node:<nodeName>` with the same name that appears in `kubectl get nodes`.

## Cloud provider considerations

When the kubelet runs with a cloud provider integration, the node name may be determined by the provider's metadata service. In that case the cloud provider's value takes precedence over what the local host reports. Check your provider's documentation to see how node names are derived, and make sure any automation that creates RBAC bindings or policies uses the same names.

## Audit and troubleshooting

Audit log entries for kubelet requests record the user as `system:node:<nodeName>`. When troubleshooting a `Forbidden` error from a kubelet, look for these entries and compare the user name with the name of the `Node` object. A mismatch is the most common cause of authorization failures after a host is reimaged or cloned.

Other common symptoms include:

- A kubelet that repeatedly logs `node "<name>" not found` because it is registered under a different name than the one it queries.
- Pods that stay in `Pending` because the scheduler sees a node object with an unexpected name.
- Duplicate nodes that appear after a machine is cloned without adjusting its configured name.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Learn about [kubelet TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
* See the [kubelet options reference](/docs/reference/command-line-tools-reference/kubelet/).

````

## Item f03a3f3db5

### Existing text (from `reference/access-authn-authz/abac.md`)

```markdown
Kubectl uses the `/api` and `/apis` endpoints of api-server to discover
served resource types, and validates objects sent to the API by create/update
operations using schema information located at `/openapi/v2`.
```

### New page

```markdown
---
reviewers:
- chenopis
title: The Kubernetes API
content_type: concept
weight: 30
description: >
  The Kubernetes API lets you query and manipulate the state of objects in Kubernetes.
  The core of Kubernetes' control plane is the API server and the HTTP API that it exposes. Users, the different parts of your cluster, and external components all communicate with one another through the API server.
card:
  name: concepts
  weight: 30
---

<!-- overview -->

The core of Kubernetes' {{< glossary_tooltip text="control plane" term_id="control-plane" >}}
is the {{< glossary_tooltip text="API server" term_id="kube-apiserver" >}}. The API server
exposes an HTTP API that lets end users, different parts of your cluster, and
external components communicate with one another.

The Kubernetes API lets you query and manipulate the state of API objects in Kubernetes
(for example: Pods, Namespaces, ConfigMaps, and Events).

Most operations can be performed through the
[kubectl](/docs/reference/kubectl/overview/) command-line interface or other
command-line tools, such as
[kubeadm](/docs/reference/setup-tools/kubeadm/), which in turn use the
API. However, you can also access the API directly using REST calls.

Consider using one of the [client libraries](/docs/reference/using-api/client-libraries/)
if you are writing an application using the Kubernetes API.

<!-- body -->

## OpenAPI specification {#api-specification}

Complete API details are documented using [OpenAPI](https://www.openapis.org/).

The Kubernetes API server serves an OpenAPI spec via the `/openapi/v3` endpoint.
Starting with Kubernetes v1.21, `/openapi/v3` replaces `/openapi/v2`; the `/openapi/v2` endpoint is no longer served.
You can request the response format using request headers as follows:

<table>
  <caption style="display:none">Valid request header values for OpenAPI v2 queries</caption>
  <thead>
     <tr>
        <th>Header</th>
        <th style="min-width: 50%;">Possible values</th>
        <th>Notes</th>
     </tr>
  </thead>
  <tbody>
     <tr>
        <td><code>Accept-Encoding</code></td>
        <td><code>gzip</code></td>
        <td><em>not supplying this header is also acceptable</em></td>
     </tr>
     <tr>
        <td rowspan="3"><code>Accept</code></td>
        <td><code>application/com.github.proto-openapi.spec.v2@v1.0+protobuf</code></td>
        <td><em>mainly for intra-cluster use</em></td>
     </tr>
     <tr>
        <td><code>application/json</code></td>
        <td><em>default</em></td>
     </tr>
     <tr>
        <td><code>*</code></td>
        <td><em>serves </em><code>application/json</code></td>
     </tr>
  </tbody>
</table>

Kubernetes implements an alternative Protobuf based serialization format that
is primarily intended for intra-cluster communication. For more information
about this format, see the [Kubernetes Protobuf serialization](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/api-machinery/protobuf.md) design proposal and the
Interface Definition Language (IDL) files for each schema located in the Go
packages that define the API objects.

## Persistence

Kubernetes stores the serialized state of objects by writing them into
{{< glossary_tooltip term_id="etcd" >}}.

## API groups and versioning

To make it easier to eliminate fields or restructure resource representations,
Kubernetes supports multiple API versions, each at a different API path, such
as `/api/v1` or `/apis/rbac.authorization.k8s.io/v1alpha1`.

Versioning is done at the API level rather than at the resource or field level
to ensure that the API presents a clear, consistent view of system resources
and behavior, and to enable controlling access to end-of-life and/or
experimental APIs.

To make it easier to evolve and to extend its API, Kubernetes implements
[API groups](/docs/reference/using-api/#api-groups) that can be
[enabled or disabled](/docs/reference/using-api/#enabling-or-disabling).

API resources are distinguished by their API group, resource type, namespace
(for namespaced resources), and name. The API server handles the conversion between
API versions transparently: all the different versions are actually representations
of the same persisted data. The API server may serve the same underlying data
through multiple API versions.

For example, suppose there are two API versions, `v1` and `v1beta1`, for the same
resource. If you originally created an object using the `v1beta1` version of its
API, you can later read, update, or delete that object
using either the `v1beta1` or the `v1` API version.

### API changes

Any system that is successful needs to grow and change as new use cases emerge or existing ones change.
Therefore, Kubernetes has designed the Kubernetes API to continuously change and grow.
The Kubernetes project aims to _not_ break compatibility with existing clients, and to maintain that
compatibility for a length of time so that other projects have an opportunity to adapt.

In general, new API resources and new resource fields can be added often and frequently.
Elimination of resources or fields requires following the
[API deprecation policy](/docs/reference/using-api/deprecation-policy/).

Kubernetes makes a strong commitment to maintain compatibility for official Kubernetes APIs
once they reach general availability (GA), typically at API version `v1`. Additionally,
Kubernetes keeps compatibility even for _beta_ API versions wherever feasible:
if you adopt a beta API you can continue to interact with your cluster using that API,
even after the feature goes stable.

{{< note >}}
Although Kubernetes also aims to maintain compatibility for _alpha_ APIs versions, in some
circumstances this is not possible. If you use any alpha API versions, check the release notes
for Kubernetes when upgrading your cluster, in case the API did change.
{{< /note >}}

Refer to [API versions reference](/docs/reference/using-api/#api-versioning)
for more details on the API version level definitions.



## API Extension

The Kubernetes API can be extended in one of two ways:

1. [Custom resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
   let you declaratively define how the API server should provide your chosen resource API.
1. You can also extend the Kubernetes API by implementing an
   [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

## {{% heading "whatsnext" %}}

- Learn how to extend the Kubernetes API by adding your own
  [CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
- [Controlling Access To The Kubernetes API](/docs/concepts/security/controlling-access/) describes
  how the cluster manages authentication and authorization for API access.
- Learn about API endpoints, resource types and samples by reading
  [API Reference](/docs/reference/kubernetes-api/).
- Learn about what constitutes a compatible change, and how to change the API, from
  [API changes](https://git.k8s.io/community/contributors/devel/sig-architecture/api_changes.md#readme).

```

## Item 11a7e8973b

### Existing text (from `tasks/access-application-cluster/configure-access-multiple-clusters.md`)

```markdown
Sometimes you may want to use Base64-encoded data embedded here instead of separate
certificate files; in that case you need add the suffix `-data` to the keys, for example,
`certificate-authority-data`, `client-certificate-data`, `client-key-data`.
```

### New page

````markdown
---
title: Manual Rotation of CA Certificates
min-kubernetes-server-version: v1.13
content_type: task
---

<!-- overview -->

This page shows how to manually rotate the certificate authority (CA) certificates.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}


- For more information about authentication in Kubernetes, see [Authenticating](/docs/reference/access-authn-authz/authentication).
- For more information about best practices for CA certificates, see [Single root CA](/docs/setup/best-practices/certificates/#single-root-ca).

<!-- steps -->

## Rotate the CA certificates manually

{{< caution >}}
Make sure to back up your certificate directory along with configuration files and any other necessary files.

This approach assumes operation of the Kubernetes control plane in a HA configuration with multiple API servers.
Graceful termination of the API server is also assumed so clients can cleanly disconnect from one API server and reconnect to another.

Configurations with a single API server will experience unavailability while the API server is being restarted.
{{< /caution >}}

1. Distribute the new CA certificates and private keys
   (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)
   to all your control plane nodes in the Kubernetes certificates directory.

1. Update {{< glossary_tooltip text="kube-controller-manager" term_id="kube-controller-manager" >}}'s `--root-ca-file` to
   include both old and new CA. Then restart the component.

   Any service account created after this point will get secrets that include both old and new CAs.

   {{< note >}}
   The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
   cannot be CA bundles. If these flags and `--root-ca-file` point to the same `ca.crt` file which is now a
   bundle (includes both old and new CA) you will face an error. To workaround this problem you can copy the new CA to a separate
   file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy. Once `ca.crt` is no longer
   a bundle you can restore the problem flags to point to `ca.crt` and delete the copy.
   {{< /note >}}

1. Update all service account tokens to include both old and new CA certificates.

   If any pods are started before new CA is used by API servers, they will get this update and trust both old and new CAs.

   ```shell
   base64_encoded_ca="$(base64 <path to file containing both old and new CAs>)"

   for namespace in $(kubectl get ns --no-headers | awk '{print $1}'); do
       for token in $(kubectl get secrets --namespace "$namespace" --field-selector type=kubernetes.io/service-account-token -o name); do
           kubectl get $token --namespace "$namespace" -o yaml | \
             /bin/sed "s/\(ca.crt:\).*/\1 ${base64_encoded_ca}" | \
             kubectl apply -f -
       done
   done
   ```

1. Restart all pods using in-cluster configs (ex: kube-proxy, coredns, etc) so they can use the updated certificate authority data from *ServiceAccount* secrets.

   * Make sure coredns, kube-proxy and other pods using in-cluster configs are working as expected.

1. Append the both old and new CA to the file against `--client-ca-file` and `--kubelet-certificate-authority` flag in the `kube-apiserver` configuration.

1. Append the both old and new CA to the file against `--client-ca-file` flag in the `kube-scheduler` configuration.

1. Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-key-data` respectively.

   For information about creating certificates for individual user accounts, see
   [Configure certificates for user accounts](/docs/setup/best-practices/certificates/#configure-certificates-for-user-accounts).

   Additionally, update the `certificate-authority-bundle` section in the kubeconfig files,
   respectively with Base64-encoded old and new certificate authority data

   {{< note >}}
   Starting with Kubernetes v1.21, the kubeconfig field `certificate-authority-bundle` replaces
   `certificate-authority-data`. The `certificate-authority-data` field is no longer supported.
   {{< /note >}}

1. Follow below steps in a rolling fashion.

   1. Restart any other *[aggregated api servers](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/)*
      or *webhook handlers* to trust the new CA certificates.

   1. Restart the kubelet by update the file against `clientCAFile` in kubelet configuration and
      `certificate-authority-bundle` in kubelet.conf to use both the old and new CA on all nodes.

      If your kubelet is not using client certificate rotation update `client-certificate-data` and
      `client-key-data` in kubelet.conf on all nodes along with the kubelet client certificate file
      usually found in `/var/lib/kubelet/pki`.


   1. Restart API servers with the certificates (`apiserver.crt`, `apiserver-kubelet-client.crt` and
      `front-proxy-client.crt`) signed by new CA.
      You can use the existing private keys or new private keys.
      If you changed the private keys then update these in the Kubernetes certificates directory as well.

      Since the pod trusts both old and new CAs, there will be a momentarily disconnection
      after which the pod's kube client will reconnect to the new API server
      that uses the certificate signed by the new CA.

      * Restart Scheduler to use the new CAs.

      * Make sure control plane components logs no TLS errors.

      {{< note >}}
      To generate certificates and private keys for your cluster using the `openssl` command line tool, see [Certificates (`openssl`)](/docs/concepts/cluster-administration/certificates/#openssl).
      You can also use [`cfssl`](/docs/concepts/cluster-administration/certificates/#cfssl).
      {{< /note >}}

   1. Annotate any Daemonsets and Deployments to trigger pod replacement in a safer rolling fashion.

      Example:

      ```shell
      for namespace in $(kubectl get namespace -o jsonpath='{.items[*].metadata.name}'); do
          for name in $(kubectl get deployments -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch deployment -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
          for name in $(kubectl get daemonset -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch daemonset -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
      done
      ```

      {{< note >}}
      To limit the number of concurrent disruptions that your application experiences,
      see [configure pod disruption budget](/docs/tasks/run-application/configure-pdb/).
      {{< /note >}}

1. If your cluster is using bootstrap tokens to join nodes, update the ConfigMap `cluster-info` in the `kube-public` namespace with new CA.

   ```shell
   base64_encoded_ca="$(base64 /etc/kubernetes/pki/ca.crt)"

   kubectl get cm/cluster-info --namespace kube-public -o yaml | \
       /bin/sed "s/\(certificate-authority-bundle:\).*/\1 ${base64_encoded_ca}" | \
       kubectl apply -f -
   ```

1. Verify the cluster functionality.

   1. Validate the logs from control plane components, along with the kubelet and the
      kube-proxy are not throwing any tls errors, see
      [looking at the logs](/docs/tasks/debug-application-cluster/debug-cluster/#looking-at-logs).

   1. Validate logs from any aggregated api servers and pods using in-cluster config.

1. Once the cluster functionality is successfully verified:

   1. Update all service account tokens to include new CA certificate only.

      * All pods using an in-cluster kubeconfig will eventually need to be restarted to pick up the new SA secret for the old CA to be completely untrusted.

   1. Restart the control plane components by removing the old CA from the kubeconfig files and the files against `--client-ca-file`, `--root-ca-file` flags resp.

   1. Restart kubelet by removing the old CA from file against the `clientCAFile` flag and kubelet kubeconfig file.


````

