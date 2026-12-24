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
{"batch": "batch_112", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_112". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: code_block
Context before:
Open the `/tmp/hpa-v2.yaml` file in an editor, and you should see YAML which looks like this:
UNIT TEXT:
<<<
```yaml
apiVersion: autoscaling/v2beta2
kind: HorizontalPodAutoscaler
metadata:
  name: php-apache
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: php-apache
  minReplicas: 1
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 50
status:
  observedGeneration: 1
  lastScaleTime: <some-time>
  currentReplicas: 1
  desiredReplicas: 1
  currentMetrics:
  - type: Resource
    resource:
      name: cpu
      current:
        averageUtilization: 0
        averageValue: 0
```
>>>
Context after:
Notice that the `targetCPUUtilizationPercentage` field has been replaced with an array called `metrics`.
The CPU utilization metric is a *resource metric*, since it is represented as a percentage of a resource
specified on pod containers. Notice that you can specify other resource metrics besides CPU. By default,
the only other supported resource metric is memory. These resources do not change names from cluster
to cluster, and should always be available, as long as the `metrics.k8s.io` API is available.

----- UNIT 2 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: paragraph
Context before:
```shell
lastState:
   terminated:
     containerID: docker://65183c1877aaec2e8427bc95609cc52677a454b56fcb24340dbd22917c23b10f
     exitCode: 137
     finishedAt: 2017-06-20T20:52:19Z
     reason: OOMKilled
     startedAt: null
```
UNIT TEXT:
<<<
The Container in this exercise can be restarted, so the kubelet restarts it. Repeat
this command several times to see that the Container is repeatedly killed and restarted:
>>>
Context after:
```shell
kubectl get pod memory-demo-2 --namespace=mem-example
```

----- UNIT 3 -----
Page: tasks/debug-application-cluster/resource-metrics-pipeline.md
Section: Resource metrics pipeline > Metrics Server
Type: paragraph
UNIT TEXT:
<<<
[Metrics Server](https://github.com/kubernetes-sigs/metrics-server) is a cluster-wide aggregator of resource usage data.
By default, it is deployed in clusters created by `kube-up.sh` script
as a Deployment object. If you use a different Kubernetes setup mechanism, you can deploy it using the provided
[deployment components.yaml](https://github.com/kubernetes-sigs/metrics-server/releases) file.
>>>
Context after:
Metrics Server collects metrics from the Summary API, exposed by
[Kubelet](/docs/reference/command-line-tools-reference/kubelet/) on each node, and is registered with the main API server via
[Kubernetes aggregator](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

----- UNIT 4 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for resource metrics
Type: paragraph
Context before:
With this metric the HPA controller will keep the average utilization of the pods in the scaling
target at 60%. Utilization is the ratio between the current usage of resource to the requested
resources of the pod. See [Algorithm](#algorithm-details) for more details about how the utilization
is calculated and averaged.
UNIT TEXT:
<<<
Note:
Since the resource usages of all the containers are summed up the total pod utilization may not
accurately represent the individual container resource usage. This could lead to situations where
a single container might be running with high usage and the HPA will not scale out because the overall
pod usage is still within acceptable limits.
>>>

----- UNIT 5 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Appendix: Horizontal Pod Autoscaler Status Conditions
Type: paragraph
Context before:
When using the `autoscaling/v2beta2` form of the HorizontalPodAutoscaler, you will be able to see
*status conditions* set by Kubernetes on the HorizontalPodAutoscaler. These status conditions indicate
whether or not the HorizontalPodAutoscaler is able to scale, and whether or not it is currently restricted
in any way.
UNIT TEXT:
<<<
The conditions appear in the `status.conditions` field. To see the conditions affecting a HorizontalPodAutoscaler,
we can use `kubectl describe hpa`:
>>>
Context after:
```shell
kubectl describe hpa cm-test
```

----- UNIT 6 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Create a namespace
Type: paragraph
UNIT TEXT:
<<<
Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.
>>>
Context after:
```shell
kubectl create namespace mem-example
```

----- UNIT 7 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Increase load
Type: paragraph
Context before:
```shell
kubectl run -i --tty load-generator --rm --image=busybox --restart=Never -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://php-apache; done"
```
UNIT TEXT:
<<<
Within a minute or so, we should see the higher CPU load by executing:
>>>
Context after:
```shell
kubectl get hpa
```

----- UNIT 8 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > API Object
Type: paragraph
UNIT TEXT:
<<<
The Horizontal Pod Autoscaler is an API resource in the Kubernetes `autoscaling` API group.
The current stable version, which only includes support for CPU autoscaling,
can be found in the `autoscaling/v1` API version.
>>>
Context after:
The beta version, which includes support for scaling on memory and custom metrics,
can be found in `autoscaling/v2beta2`. The new fields introduced in `autoscaling/v2beta2`
are preserved as annotations when working with `autoscaling/v1`.

----- UNIT 9 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Stop load
Type: paragraph
Context before:
We will finish our example by stopping the user load.
UNIT TEXT:
<<<
In the terminal where we created the container with `busybox` image, terminate
the load generation by typing `<Ctrl> + C`.
>>>
Context after:
Then we will verify the result state (after a minute or so):

----- UNIT 10 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
```shell
minikube addons enable metrics-server
```
UNIT TEXT:
<<<
To see whether the metrics-server is running, or another provider of the resource metrics
API (`metrics.k8s.io`), run the following command:
>>>
Context after:
```shell
kubectl get apiservices
```

----- UNIT 11 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > If you do not specify a CPU limit
Type: list
Context before:
If you do not specify a CPU limit for a Container, then one of these situations applies:
UNIT TEXT:
<<<
* The Container has no upper bound on the CPU resources it can use. The Container
could use all of the CPU resources available on the Node where it is running.

* The Container is running in a namespace that has a default CPU limit, and the
Container is automatically assigned the default limit. Cluster administrators can use a
[LimitRange](/docs/reference/generated/kubernetes-api/[[param "version"]]/#limitrange-v1-core/)
to specify a default value for the CPU limit.
>>>

----- UNIT 12 -----
Page: tasks/debug-application-cluster/resource-usage-monitoring.md
Section: Tools for Monitoring Resources > Resource metrics pipeline
Type: paragraph
UNIT TEXT:
<<<
The resource metrics pipeline provides a limited set of metrics related to
cluster components such as the
[Horizontal Pod Autoscaler](/docs/tasks/run-application/horizontal-pod-autoscale/)
controller, as well as the `kubectl top` utility.
These metrics are collected by the lightweight, short-term, in-memory
[metrics-server](https://github.com/kubernetes-sigs/metrics-server) and
 are exposed via the `metrics.k8s.io` API.
>>>
Context after:
metrics-server discovers all nodes on the cluster and
queries each node's
[kubelet](/docs/reference/command-line-tools-reference/kubelet/) for CPU and
memory usage. The kubelet acts as a bridge between the Kubernetes master and
the nodes, managing the pods and containers running on a machine. The kubelet
translates each pod into its constituent containers and fetches individual
container usage statistics from the container runtime through the container
runtime interface. The kubelet fetches this information from the integrated
cAdvisor for the legacy Docker integration. It then exposes the agg

----- UNIT 13 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Scaling Policies
Type: paragraph
UNIT TEXT:
<<<
One or more scaling policies can be specified in the `behavior` section of the spec.
When multiple policies are specified the policy which allows the highest amount of
change is the policy which is selected by default. The following example shows this behavior
while scaling down:
>>>
Context after:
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

----- UNIT 14 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Default Behavior
Type: paragraph
UNIT TEXT:
<<<
To use the custom scaling not all fields have to be specified. Only values which need to be
customized can be specified. These custom values are merged with default values. The default values
match the existing behavior in the HPA algorithm.
>>>
Context after:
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

----- UNIT 15 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
If you provide multiple such metric blocks, the HorizontalPodAutoscaler will consider each metric in turn.
The HorizontalPodAutoscaler will calculate proposed replica counts for each metric, and then choose the
one with the highest replica count.
>>>
Context after:
For example, if you had your monitoring system collecting metrics about network traffic,
you could update the definition above using `kubectl edit` to look like this:

----- UNIT 16 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request and a memory limit
Type: code_block
Context before:
Delete your Pod:
UNIT TEXT:
<<<
```shell
kubectl delete pod memory-demo --namespace=mem-example
```
>>>

----- UNIT 17 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
```shell
kubectl get pod cpu-demo --namespace=cpu-example
```
UNIT TEXT:
<<<
View detailed information about the Pod:
>>>
Context after:
```shell
kubectl get pod cpu-demo --output=yaml --namespace=cpu-example
```

----- UNIT 18 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
UNIT TEXT:
<<<
To specify a CPU request for a container, include the `resources:requests` field
in the Container resource manifest. To specify a CPU limit, include `resources:limits`.
>>>
Context after:
In this exercise, you create a Pod that has one container. The container has a request
of 0.5 CPU and a limit of 1 CPU. Here is the configuration file for the Pod:

----- UNIT 19 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Example: disable scale down
Type: paragraph
UNIT TEXT:
<<<
The `selectPolicy` value of `Disabled` turns off scaling the given direction.
So to prevent downscaling the following policy would be used:
>>>
Context after:
```yaml
behavior:
  scaleDown:
    selectPolicy: Disabled
```

----- UNIT 20 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Run and expose php-apache server
Type: paragraph
Context before:
```dockerfile
FROM php:5-apache
COPY index.php /var/www/html/index.php
RUN chmod a+rx index.php
```
UNIT TEXT:
<<<
It defines an index.php page which performs some CPU intensive computations:
>>>
Context after:
```php
<?php
  $x = 0.0001;
  for ($i = 0; $i <= 1000000; $i++) {
    $x += sqrt($x);
  }
  echo "OK!";
?>
```

----- UNIT 21 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
You can also specify resource metrics in terms of direct values, instead of as percentages of the
requested value, by using a `target.type` of `AverageValue` instead of `Utilization`, and
setting the corresponding `target.averageValue` field instead of the `target.averageUtilization`.
UNIT TEXT:
<<<
There are two other types of metrics, both of which are considered *custom metrics*: pod metrics and
object metrics. These metrics may have names which are cluster specific, and require a more
advanced cluster monitoring setup.
>>>
Context after:
The first of these alternative metric types is *pod metrics*. These metrics describe Pods, and
are averaged together across Pods and compared with a target value to determine the replica count.
They work much like resource metrics, except that they *only* support a `target` type of `AverageValue`.

----- UNIT 22 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > What's next
Type: list
UNIT TEXT:
<<<
* Design documentation: [Horizontal Pod Autoscaling](https://git.k8s.io/community/contributors/design-proposals/autoscaling/horizontal-pod-autoscaler.md).
* kubectl autoscale command: [kubectl autoscale](/docs/reference/generated/kubectl/kubectl-commands/#autoscale).
* Usage example of [Horizontal Pod Autoscaler](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/).
>>>

----- UNIT 23 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
In this exercise, you create a Pod that has a CPU request so big that it exceeds
the capacity of any Node in your cluster. Here is the configuration file for a Pod
that has one Container. The Container requests 100 CPU, which is likely to exceed the
capacity of any Node in your cluster.
UNIT TEXT:
<<<
[[codenew file="pods/resource/cpu-request-limit-2.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 24 -----
Page: tasks/debug-application-cluster/logging-elasticsearch-kibana.md
Section: Logging Using Elasticsearch and Kibana
Type: paragraph
UNIT TEXT:
<<<
On the Google Compute Engine (GCE) platform, the default logging support targets
[Stackdriver Logging](https://cloud.google.com/logging/), which is described in detail
in the [Logging With Stackdriver Logging](/docs/tasks/debug-application-cluster/logging-stackdriver).
>>>
Context after:
This article describes how to set up a cluster to ingest logs into
[Elasticsearch](https://www.elastic.co/products/elasticsearch) and view
them using [Kibana](https://www.elastic.co/products/kibana), as an alternative to
Stackdriver Logging when running on GCE.

----- UNIT 25 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
The output includes a record of the Container being killed because of an out-of-memory condition:
UNIT TEXT:
<<<
```
Warning OOMKilling Memory cgroup out of memory: Kill process 4481 (stress) score 1994 or sacrifice child
```
>>>
Context after:
Delete your Pod:

----- UNIT 26 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/memory-request-limit-2.yaml --namespace=mem-example
```
UNIT TEXT:
<<<
View detailed information about the Pod:
>>>
Context after:
```shell
kubectl get pod memory-demo-2 --namespace=mem-example
```

----- UNIT 27 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for metrics APIs
Type: paragraph
UNIT TEXT:
<<<
By default, the HorizontalPodAutoscaler controller retrieves metrics from a series of APIs. In order for it to access these
APIs, cluster administrators must ensure that:
>>>
Context after:
* The [API aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/) is enabled.

* The corresponding APIs are registered:

   * For resource metrics, this is the `metrics.k8s.io` API, generally provided by [metrics-server](https://github.com/kubernetes-sigs/metrics-server).
     It can be launched as a cluster addon.

   * For custom metrics, this is the `custom.metrics.k8s.io` API. It's provided by "adapter" API servers provided by metrics solution vendors.
     Check with your metrics pipeline, or the [list of known solutions](https://github.com/kubernetes/metrics/blob/

----- UNIT 28 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
There are two other types of metrics, both of which are considered *custom metrics*: pod metrics and
object metrics. These metrics may have names which are cluster specific, and require a more
advanced cluster monitoring setup.
UNIT TEXT:
<<<
The first of these alternative metric types is *pod metrics*. These metrics describe Pods, and
are averaged together across Pods and compared with a target value to determine the replica count.
They work much like resource metrics, except that they *only* support a `target` type of `AverageValue`.
>>>
Context after:
Pod metrics are specified using a metric block like this:

----- UNIT 29 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior > Scaling Policies
Type: paragraph
Context before:
en the number of pods is more than 40 the second policy will be used for scaling down.
For instance if there are 80 replicas and the target has to be scaled down to 10 replicas
then during the first step 8 replicas will be reduced. In the next iteration when the number
of replicas is 72, 10% of the pods is 7.2 but the number is rounded up to 8. On each loop of
the autoscaler controller the number of pods to be change is re-calculated based on the number
of current replicas. When the number of replicas falls below 40 the first policy _(Pods)_ is applied
and 4 replicas will be reduced at a time.
UNIT TEXT:
<<<
`periodSeconds` indicates the length of time in the past for which the policy must hold true.
The first policy allows at most 4 replicas to be scaled down in one minute. The second policy
allows at most 10% of the current replicas to be scaled down in one minute.
>>>
Context after:
The policy selection can be changed by specifying the `selectPolicy` field for a scaling
direction. By setting the value to `Min` which would select the policy which allows the
smallest change in the replica count. Setting the value to `Disabled` completely disables
scaling in that direction.

----- UNIT 30 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for resource metrics > Container Resource Metrics
Type: paragraph
Context before:
In the above example the HPA controller scales the target such that the average utilization of the cpu
in the `application` container of all the pods is 60%.
UNIT TEXT:
<<<
Note:
If you change the name of a container that a HorizontalPodAutoscaler is tracking, you can
make that change in a specific order to ensure scaling remains available and effective
whilst the change is being applied. Before you update the resource that defines the container
(such as a Deployment), you should update the associated HPA to track both the new and
old container names. This way, the HPA is able to calculate a scaling recommendation
throughout the update process.
>>>
Context after:
Once you have rolled out the container name change to the workload resource, tidy up by removing
the old container name from the HPA specification.

----- UNIT 31 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for resource metrics
Type: paragraph
UNIT TEXT:
<<<
Any HPA target can be scaled based on the resource usage of the pods in the scaling target.
When defining the pod specification the resource requests like `cpu` and `memory` should
be specified. This is used to determine the resource utilization and used by the HPA controller
to scale the target up or down. To use resource utilization based scaling specify a metric source
like this:
>>>
Context after:
```yaml
type: Resource
resource:
  name: cpu
  target:
    type: Utilization
    averageUtilization: 60
```

----- UNIT 32 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > How does the Horizontal Pod Autoscaler work? > Algorithm Details
Type: paragraph
Context before:
After factoring in the not-yet-ready pods and missing metrics, we
recalculate the usage ratio. If the new ratio reverses the scale
direction, or is within the tolerance, we skip scaling. Otherwise, we use
the new ratio to scale.
UNIT TEXT:
<<<
Note that the *original* value for the average utilization is reported
back via the HorizontalPodAutoscaler status, without factoring in the
not-yet-ready pods or missing metrics, even when the new usage ratio is
used.
>>>
Context after:
If multiple metrics are specified in a HorizontalPodAutoscaler, this
calculation is done for each metric, and then the largest of the desired
replica counts is chosen. If any of these metrics cannot be converted
into a desired replica count (e.g. due to an error fetching the metrics
from the metrics APIs) and a scale down is suggested by the metrics which
can be fetched, scaling is skipped. This means that the HPA is still capable
of scaling up if one or more metrics give a `desiredReplicas` greater than
the current value.

----- UNIT 33 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
```shell
minikube addons enable metrics-server
```
UNIT TEXT:
<<<
To see whether metrics-server (or another provider of the resource metrics
API, `metrics.k8s.io`) is running, type the following command:
>>>
Context after:
```shell
kubectl get apiservices
```

----- UNIT 34 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Implicit maintenance-mode deactivation
Type: paragraph
UNIT TEXT:
<<<
You can implicitly deactivate the HPA for a target without the
need to change the HPA configuration itself. If the target's desired replica count
is set to 0, and the HPA's minimum replica count is greater than 0, the HPA
stops adjusting the target (and sets the `ScalingActive` Condition on itself
to `false`) until you reactivate it by manually adjusting the target's desired
replica count or HPA's minimum replica count.
>>>

----- UNIT 35 -----
Page: concepts/scheduling-eviction/resource-bin-packing.md
Section: Resource Bin Packing for Extended Resources > Enabling Bin Packing using RequestedToCapacityRatioResourceAllocation > Tuning the Priority Function
Type: code_block
Context before:
The above arguments give the node a `score` of 0 if `utilization` is 0% and 10 for
`utilization` 100%, thus enabling bin packing behavior. To enable least
requested the score value must be reversed as follows.
UNIT TEXT:
<<<
```yaml
shape:
  - utilization: 0
    score: 100
  - utilization: 100
    score: 0
```
>>>
Context after:
`resources` is an optional parameter which defaults to:

----- UNIT 36 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
```shell
kubectl get pod cpu-demo-2 --namespace=cpu-example
```
UNIT TEXT:
<<<
The output shows that the Pod status is Pending. That is, the Pod has not been
scheduled to run on any Node, and it will remain in the Pending state indefinitely:
>>>
Context after:
```
NAME         READY     STATUS    RESTARTS   AGE
cpu-demo-2   0/1       Pending   0          7m
```

----- UNIT 37 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Stop load
Type: paragraph
Context before:
```
NAME         READY   UP-TO-DATE   AVAILABLE   AGE
php-apache   1/1     1            1           27m
```
UNIT TEXT:
<<<
Here CPU utilization dropped to 0, and so HPA autoscaled the number of replicas back down to 1.
>>>
Context after:
Note:
Autoscaling the replicas may take a few minutes.

----- UNIT 38 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Stop load
Type: paragraph
Context before:
In the terminal where we created the container with `busybox` image, terminate
the load generation by typing `<Ctrl> + C`.
UNIT TEXT:
<<<
Then we will verify the result state (after a minute or so):
>>>
Context after:
```shell
kubectl get hpa
```

----- UNIT 39 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
```
NAME         READY     STATUS    RESTARTS   AGE
cpu-demo-2   0/1       Pending   0          7m
```
UNIT TEXT:
<<<
View detailed information about the Pod, including events:
>>>
Context after:
```shell
kubectl describe pod cpu-demo-2 --namespace=cpu-example
```

----- UNIT 40 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Run and expose php-apache server
Type: paragraph
Context before:
[[codenew file="application/php-apache.yaml"]]
UNIT TEXT:
<<<
Run the following command:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/application/php-apache.yaml
```

Now answer with 40 JSON lines, n = 1..40.