You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 40 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 40 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_113", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_113". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Resource metrics are exposed through the metrics.k8s.io API.
Old value: metrics.k8s.io
New value: resource-metrics.k8s.io

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -70,5 +70,7 @@
 
-The HorizontalPodAutoscaler normally fetches metrics from a series of aggregated APIs (`metrics.k8s.io`,
-`custom.metrics.k8s.io`, and `external.metrics.k8s.io`).  The `metrics.k8s.io` API is usually provided by
-metrics-server, which needs to be launched separately. See
+The HorizontalPodAutoscaler normally fetches metrics from a series of aggregated APIs (`resource-metrics.k8s.io`,
+`custom.metrics.k8s.io`, and `external.metrics.k8s.io`).  The `resource-metrics.k8s.io` API is usually provided by
+metrics-server, which needs to be launched separately. Starting with Kubernetes v1.21, the
+`resource-metrics.k8s.io` API replaces `metrics.k8s.io` for resource metrics; `metrics.k8s.io` is no longer
+supported by the HorizontalPodAutoscaler. See
 [metrics-server](/docs/tasks/debug-application-cluster/resource-metrics-pipeline/#metrics-server)
@@ -336,3 +338,3 @@
 
-   * For resource metrics, this is the `metrics.k8s.io` API, generally provided by [metrics-server](https://github.com/kubernetes-sigs/metrics-server).
+   * For resource metrics, this is the `resource-metrics.k8s.io` API, generally provided by [metrics-server](https://github.com/kubernetes-sigs/metrics-server).
      It can be launched as a cluster addon.
~~~~

----- UNIT 1 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
View detailed information about your cluster's Nodes:
UNIT TEXT:
<<<
```
kubectl describe nodes
```
>>>
Context after:
The output includes a record of the Container being killed because of an out-of-memory condition:

----- UNIT 2 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Appendix: Other possible scenarios > Creating the autoscaler declaratively
Type: paragraph
Context before:
Instead of using `kubectl autoscale` command to create a HorizontalPodAutoscaler imperatively we
can use the following file to create it declaratively:
UNIT TEXT:
<<<
[[codenew file="application/hpa/php-apache.yaml"]]
>>>
Context after:
We will create the autoscaler by executing the following command:

----- UNIT 3 -----
Page: concepts/cluster-administration/system-metrics.md
Section: Metrics For Kubernetes System Components > Component metrics > kube-scheduler metrics
Type: paragraph
Context before:
Once a pod reaches completion (has a `restartPolicy` of `Never` or `OnFailure` and is in the `Succeeded` or `Failed` pod phase, or has been deleted and all containers have a terminated state) the series is no longer reported since the scheduler is now free to schedule other pods to run. The two metrics are called `kube_pod_resource_request` and `kube_pod_resource_limit`.
UNIT TEXT:
<<<
The metrics are exposed at the HTTP endpoint `/metrics/resources` and require the same authorization as the `/metrics`
endpoint on the scheduler. You must use the `--show-hidden-metrics-for-version=1.20` flag to expose these alpha stability metrics.
>>>

----- UNIT 4 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request and a memory limit
Type: paragraph
Context before:
In this exercise, you create a Pod that has one Container. The Container has a memory
request of 100 MiB and a memory limit of 200 MiB. Here's the configuration file
for the Pod:
UNIT TEXT:
<<<
[[codenew file="pods/resource/memory-request-limit.yaml"]]
>>>
Context after:
The `args` section in the configuration file provides arguments for the Container when it starts.
The `"--vm-bytes", "150M"` arguments tell the Container to attempt to allocate 150 MiB of memory.

----- UNIT 5 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Clean up
Type: code_block
Context before:
Delete your namespace:
UNIT TEXT:
<<<
```shell
kubectl delete namespace cpu-example
```
>>>

----- UNIT 6 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Stabilization Window
Type: code_block
Context before:
The stabilization window is used to restrict the flapping of replicas when the metrics
used for scaling keep fluctuating. The stabilization window is used by the autoscaling
algorithm to consider the computed desired state from the past to prevent scaling. In
the following example the stabilization window is specified for `scaleDown`.
UNIT TEXT:
<<<
```yaml
scaleDown:
  stabilizationWindowSeconds: 300
```
>>>
Context after:
When the metrics indicate that the target should be scaled down the algorithm looks
into previously computed desired states and uses the highest value from the specified
interval. In above example all desired states from the past 5 minutes will be considered.

----- UNIT 7 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
[[codenew file="pods/resource/cpu-request-limit.yaml"]]
UNIT TEXT:
<<<
The `args` section of the configuration file provides arguments for the container when it starts.
The `-cpus "2"` argument tells the Container to attempt to use 2 CPUs.
>>>
Context after:
Create the Pod:

----- UNIT 8 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Side effects
Type: list
Context before:
Allowed values:
UNIT TEXT:
<<<
* In `admissionregistration.k8s.io/v1beta1`, `sideEffects` may be set to `Unknown`, `None`, `Some`, or `NoneOnDryRun`, and defaults to `Unknown`.
* In `admissionregistration.k8s.io/v1`, `sideEffects` must be set to `None` or `NoneOnDryRun`.
>>>
Context after:
Here is an example of a validating webhook indicating it has no side effects on `dryRun: true` requests:

----- UNIT 9 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler
Type: paragraph
Context before:
The Horizontal Pod Autoscaler automatically scales the number of Pods
in a replication controller, deployment, replica set or stateful set based on observed CPU utilization (or, with
[custom metrics](https://git.k8s.io/community/contributors/design-proposals/instrumentation/custom-metrics-api.md)
support, on some other application-provided metrics). Note that Horizontal
Pod Autoscaling does not apply to objects that can't be scaled, for example, DaemonSets.
UNIT TEXT:
<<<
The Horizontal Pod Autoscaler is implemented as a Kubernetes API resource and a controller.
The resource determines the behavior of the controller.
The controller periodically adjusts the number of replicas in a replication controller or deployment
to match the observed average CPU utilization to the target specified by user.
>>>

----- UNIT 10 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
UNIT TEXT:
<<<
CPU requests and limits are associated with Containers, but it is useful to think
of a Pod as having a CPU request and limit. The CPU request for a Pod is the sum
of the CPU requests for all the Containers in the Pod. Likewise, the CPU limit for
a Pod is the sum of the CPU limits for all the Containers in the Pod.
>>>
Context after:
Pod scheduling is based on requests. A Pod is scheduled to run on a Node only if
the Node has enough CPU resources available to satisfy the Pod CPU request.

----- UNIT 11 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Scaling Policies
Type: code_block
Context before:
One or more scaling policies can be specified in the `behavior` section of the spec.
When multiple policies are specified the policy which allows the highest amount of
change is the policy which is selected by default. The following example shows this behavior
while scaling down:
UNIT TEXT:
<<<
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
>>>
Context after:
When the number of pods is more than 40 the second policy will be used for scaling down.
For instance if there are 80 replicas and the target has to be scaled down to 10 replicas
then during the first step 8 replicas will be reduced. In the next iteration when the number
of replicas is 72, 10% of the pods is 7.2 but the number is rounded up to 8. On each loop of
the autoscaler controller the number of pods to be change is re-calculated based on the number
of current replicas. When the number of replicas falls below 40 the first policy _(Pods)_ is applied
and 4 replicas will be reduced at a tim

----- UNIT 12 -----
Page: tasks/configure-pod-container/configure-pod-initialization.md
Section: Configure Pod Initialization > Create a Pod that has an Init Container
Type: paragraph
Context before:
    kubectl apply -f https://k8s.io/examples/pods/init-containers.yaml
UNIT TEXT:
<<<
Verify that the nginx container is running:
>>>
Context after:
    kubectl get pod init-demo

----- UNIT 13 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for cooldown/delay
Type: paragraph
Context before:
When managing the scale of a group of replicas using the Horizontal Pod Autoscaler,
it is possible that the number of replicas keeps fluctuating frequently due to the
dynamic nature of the metrics evaluated. This is sometimes referred to as *thrashing*.
UNIT TEXT:
<<<
Starting from v1.6, a cluster operator can mitigate this problem by tuning
the global HPA settings exposed as flags for the `kube-controller-manager` component:
>>>
Context after:
Starting from v1.12, a new algorithmic update removes the need for the
upscale delay.

----- UNIT 14 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request and a memory limit
Type: code_block
Context before:
Verify that the Pod Container is running:
UNIT TEXT:
<<<
```shell
kubectl get pod memory-demo --namespace=mem-example
```
>>>
Context after:
View detailed information about the Pod:

----- UNIT 15 -----
Page: tasks/configure-pod-container/quality-service-pod.md
Section: Configure Quality of Service for Pods > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)
>>>

----- UNIT 16 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics > Autoscaling on metrics not related to Kubernetes objects
Type: paragraph
Context before:
Applications running on Kubernetes may need to autoscale based on metrics that don't have an obvious
relationship to any object in the Kubernetes cluster, such as metrics describing a hosted service with
no direct correlation to Kubernetes namespaces. In Kubernetes 1.10 and later, you can address this use case
with *external metrics*.
UNIT TEXT:
<<<
Using external metrics requires knowledge of your monitoring system; the setup is
similar to that required when using custom metrics. External metrics allow you to autoscale your cluster
based on any metric available in your monitoring system. Just provide a `metric` block with a
`name` and `selector`, as above, and use the `External` metric type instead of `Object`.
If multiple time series are matched by the `metricSelector`,
the sum of their values is used by the HorizontalPodAutoscaler.
External metrics support both the `Value` and `AverageValue` target types, which function exactly the same
as when you use the `Object` type.
>>>
Context after:
For example if your application processes tasks from a hosted queue service, you could add the following
section to your HorizontalPodAutoscaler manifest to specify that you need one worker per 30 outstanding tasks.

----- UNIT 17 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > What's next
Type: list
UNIT TEXT:
<<<
* Get hands-on experience [assigning Memory resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/).

* Get hands-on experience [assigning CPU resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/).

* For more details about the difference between requests and limits, see
  [Resource QoS](https://git.k8s.io/community/contributors/design-proposals/node/resource-qos.md).

* Read the [Container](/docs/reference/generated/kubernetes-api/[[param "version"]]/#container-v1-core) API reference

* Read the [ResourceRequirements](/docs/reference/generated/kubernetes-api/[[param "version"]]/#resourcerequirements-v1-core) API reference

* Read about [project quotas](https://xfs.org/docs/xfsdocs-xml-dev/XFS_User_Guide/tmp/en-US/html/xfs-quotas.html) in XFS
>>>

----- UNIT 18 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
View detailed information about the Pod:
UNIT TEXT:
<<<
```shell
kubectl get pod memory-demo-2 --namespace=mem-example
```
>>>
Context after:
At this point, the Container might be running or killed. Repeat the preceding command until the Container is killed:

----- UNIT 19 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
The output shows that the Container starts and fails repeatedly:
UNIT TEXT:
<<<
```
... Normal  Created   Created container with id 66a3a20aa7980e61be4922780bf9d24d1a1d8b7395c09861225b0eba1b1f8511
... Warning BackOff   Back-off restarting failed container
```
>>>
Context after:
View detailed information about your cluster's Nodes:

----- UNIT 20 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: code_block
Context before:
d alternative metric type is *object metrics*. These metrics describe a different
object in the same namespace, instead of describing Pods. The metrics are not necessarily
fetched from the object; they only describe it. Object metrics support `target` types of
both `Value` and `AverageValue`. With `Value`, the target is compared directly to the returned
metric from the API. With `AverageValue`, the value returned from the custom metrics API is divided
by the number of Pods before being compared to the target. The following example is the YAML
representation of the `requests-per-second` metric.
UNIT TEXT:
<<<
```yaml
type: Object
object:
  metric:
    name: requests-per-second
  describedObject:
    apiVersion: networking.k8s.io/v1beta1
    kind: Ingress
    name: main-route
  target:
    type: Value
    value: 2k
```
>>>
Context after:
If you provide multiple such metric blocks, the HorizontalPodAutoscaler will consider each metric in turn.
The HorizontalPodAutoscaler will calculate proposed replica counts for each metric, and then choose the
one with the highest replica count.

----- UNIT 21 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > CPU units
Type: code_block
Context before:
Delete your Pod:
UNIT TEXT:
<<<
```shell
kubectl delete pod cpu-demo --namespace=cpu-example
```
>>>

----- UNIT 22 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request that is too big for your Nodes
Type: paragraph
Context before:
[[codenew file="pods/resource/memory-request-limit-3.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/memory-request-limit-3.yaml --namespace=mem-example
```

----- UNIT 23 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
Notice that the `targetCPUUtilizationPercentage` field has been replaced with an array called `metrics`.
The CPU utilization metric is a *resource metric*, since it is represented as a percentage of a resource
specified on pod containers. Notice that you can specify other resource metrics besides CPU. By default,
the only other supported resource metric is memory. These resources do not change names from cluster
to cluster, and should always be available, as long as the `metrics.k8s.io` API is available.
UNIT TEXT:
<<<
You can also specify resource metrics in terms of direct values, instead of as percentages of the
requested value, by using a `target.type` of `AverageValue` instead of `Utilization`, and
setting the corresponding `target.averageValue` field instead of the `target.averageUtilization`.
>>>
Context after:
There are two other types of metrics, both of which are considered *custom metrics*: pod metrics and
object metrics. These metrics may have names which are cluster specific, and require a more
advanced cluster monitoring setup.

----- UNIT 24 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics > Autoscaling on metrics not related to Kubernetes objects
Type: paragraph
Context before:
```yaml
- type: External
  external:
    metric:
      name: queue_messages_ready
      selector: "queue=worker_tasks"
    target:
      type: AverageValue
      averageValue: 30
```
UNIT TEXT:
<<<
When possible, it's preferable to use the custom metric target types instead of external metrics, since it's
easier for cluster administrators to secure the custom metrics API. The external metrics API potentially allows
access to any metric, so cluster administrators should take care when exposing it.
>>>

----- UNIT 25 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > API Object
Type: paragraph
Context before:
The Horizontal Pod Autoscaler is an API resource in the Kubernetes `autoscaling` API group.
The current stable version, which only includes support for CPU autoscaling,
can be found in the `autoscaling/v1` API version.
UNIT TEXT:
<<<
The beta version, which includes support for scaling on memory and custom metrics,
can be found in `autoscaling/v2beta2`. The new fields introduced in `autoscaling/v2beta2`
are preserved as annotations when working with `autoscaling/v1`.
>>>
Context after:
When you create a HorizontalPodAutoscaler API object, make sure the name specified is a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
More details about the API object can be found at
[HorizontalPodAutoscaler Object](/docs/reference/generated/kubernetes-api/[[param "version"]]/#horizontalpodautoscaler-v1-autoscaling).

----- UNIT 26 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: paragraph
Context before:
In the `args` section of the configuration file, you can see that the Container
will attempt to allocate 250 MiB of memory, which is well above the 100 MiB limit.
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/memory-request-limit-2.yaml --namespace=mem-example
```

----- UNIT 27 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Before you begin
Type: paragraph
UNIT TEXT:
<<<
This example requires a running Kubernetes cluster and kubectl, version 1.2 or later.
[Metrics server](https://github.com/kubernetes-sigs/metrics-server) monitoring needs to be deployed
in the cluster to provide metrics through the [Metrics API](https://github.com/kubernetes/metrics).
Horizontal Pod Autoscaler uses this API to collect metrics. To learn how to deploy the metrics-server,
see the [metrics-server documentation](https://github.com/kubernetes-sigs/metrics-server#deployment).
>>>
Context after:
To specify multiple resource metrics for a Horizontal Pod Autoscaler, you must have a
Kubernetes cluster and kubectl at version 1.6 or later. To make use of custom metrics, your cluster
must be able to communicate with the API server providing the custom Metrics API.
Finally, to use metrics not related to any Kubernetes object you must have a
Kubernetes cluster at version 1.10 or later, and you must be able to communicate
with the API server that provides the external Metrics API.
See the [Horizontal Pod Autoscaler user guide](/docs/tasks/run-application/horizontal-pod-autoscale/#support-for-c

----- UNIT 28 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > How does the Horizontal Pod Autoscaler work? > Algorithm Details
Type: paragraph
Context before:
When scaling on CPU, if any pod has yet to become ready (i.e. it's still
initializing) *or* the most recent metric point for the pod was before it
became ready, that pod is set aside as well.
UNIT TEXT:
<<<
Due to technical constraints, the HorizontalPodAutoscaler controller
cannot exactly determine the first time a pod becomes ready when
determining whether to set aside certain CPU metrics. Instead, it
considers a Pod "not yet ready" if it's unready and transitioned to
unready within a short, configurable window of time since it started.
This value is configured with the `--horizontal-pod-autoscaler-initial-readiness-delay` flag, and its default is 30
seconds. Once a pod has become ready, it considers any transition to
ready to be the first if it occurred within a longer, configurable time
since it started. This value is configured with the `--horizontal-pod-autoscaler-cpu-initialization-period` flag, and its
default is 5 minutes.
>>>
Context after:
The `currentMetricValue / desiredMetricValue` base scale ratio is then
calculated using the remaining pods not set aside or discarded from above.

----- UNIT 29 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for metrics APIs
Type: paragraph
Context before:
For more information on these different metrics paths and how they differ please see the relevant design proposals for
[the HPA V2](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/autoscaling/hpa-v2.md),
[custom.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/custom-metrics-api.md)
and [external.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/external-metrics-api.md).
UNIT TEXT:
<<<
For examples of how to use them see [the walkthrough for using custom metrics](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/#autoscaling-on-multiple-metrics-and-custom-metrics)
and [the walkthrough for using external metrics](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/#autoscaling-on-metrics-not-related-to-kubernetes-objects).
>>>

----- UNIT 30 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > If you do not specify a CPU limit
Type: paragraph
UNIT TEXT:
<<<
If you do not specify a CPU limit for a Container, then one of these situations applies:
>>>
Context after:
* The Container has no upper bound on the CPU resources it can use. The Container
could use all of the CPU resources available on the Node where it is running.

* The Container is running in a namespace that has a default CPU limit, and the
Container is automatically assigned the default limit. Cluster administrators can use a
[LimitRange](/docs/reference/generated/kubernetes-api/[[param "version"]]/#limitrange-v1-core/)
to specify a default value for the CPU limit.

----- UNIT 31 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Before you begin
Type: paragraph
Context before:
This example requires a running Kubernetes cluster and kubectl, version 1.2 or later.
[Metrics server](https://github.com/kubernetes-sigs/metrics-server) monitoring needs to be deployed
in the cluster to provide metrics through the [Metrics API](https://github.com/kubernetes/metrics).
Horizontal Pod Autoscaler uses this API to collect metrics. To learn how to deploy the metrics-server,
see the [metrics-server documentation](https://github.com/kubernetes-sigs/metrics-server#deployment).
UNIT TEXT:
<<<
To specify multiple resource metrics for a Horizontal Pod Autoscaler, you must have a
Kubernetes cluster and kubectl at version 1.6 or later. To make use of custom metrics, your cluster
must be able to communicate with the API server providing the custom Metrics API.
Finally, to use metrics not related to any Kubernetes object you must have a
Kubernetes cluster at version 1.10 or later, and you must be able to communicate
with the API server that provides the external Metrics API.
See the [Horizontal Pod Autoscaler user guide](/docs/tasks/run-application/horizontal-pod-autoscale/#support-for-custom-metrics) for more details.
>>>

----- UNIT 32 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Example: limit scale down rate
Type: code_block
Context before:
To ensure that no more than 5 Pods are removed per minute, you can add a second scale-down
policy with a fixed size of 5, and set `selectPolicy` to minimum. Setting `selectPolicy` to `Min` means
that the autoscaler chooses the policy that affects the smallest number of Pods:
UNIT TEXT:
<<<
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
>>>

----- UNIT 33 -----
Page: tasks/administer-cluster/quota-api-object.md
Section: Configure Quotas for API Objects > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

----- UNIT 34 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>
Context after:
Each node in your cluster must have at least 300 MiB of memory.

----- UNIT 35 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
Delete your Pod:
UNIT TEXT:
<<<
```shell
kubectl delete pod memory-demo-2 --namespace=mem-example
```
>>>

----- UNIT 36 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Example: change downscale stabilization window
Type: code_block
Context before:
To provide a custom downscale stabilization window of 1 minute, the following
behavior would be added to the HPA:
UNIT TEXT:
<<<
```yaml
behavior:
  scaleDown:
    stabilizationWindowSeconds: 60
```
>>>

----- UNIT 37 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: code_block
Context before:
Use `kubectl top` to fetch the metrics for the pod:
UNIT TEXT:
<<<
```shell
kubectl top pod cpu-demo --namespace=cpu-example
```
>>>
Context after:
This example output shows that the Pod is using 974 milliCPU, which is
just a bit less than the limit of 1 CPU specified in the Pod configuration.

----- UNIT 38 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Run and expose php-apache server
Type: code_block
Context before:
It defines an index.php page which performs some CPU intensive computations:
UNIT TEXT:
<<<
```php
<?php
  $x = 0.0001;
  for ($i = 0; $i <= 1000000; $i++) {
    $x += sqrt($x);
  }
  echo "OK!";
?>
```
>>>
Context after:
First, we will start a deployment running the image and expose it as a service
using the following configuration:

----- UNIT 39 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: paragraph
Context before:
In this exercise, you create a Pod that attempts to allocate more memory than its limit.
Here is the configuration file for a Pod that has one Container with a
memory request of 50 MiB and a memory limit of 100 MiB:
UNIT TEXT:
<<<
[[codenew file="pods/resource/memory-request-limit-2.yaml"]]
>>>
Context after:
In the `args` section of the configuration file, you can see that the Container
will attempt to allocate 250 MiB of memory, which is well above the 100 MiB limit.

----- UNIT 40 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Run and expose php-apache server
Type: code_block
Context before:
Run the following command:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/application/php-apache.yaml
```
>>>
Context after:
```
deployment.apps/php-apache created
service/php-apache created
```

Now answer with 40 JSON lines, n = 1..40.