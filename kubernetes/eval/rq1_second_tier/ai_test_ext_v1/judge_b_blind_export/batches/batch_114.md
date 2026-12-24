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
{"batch": "batch_114", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_114". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for custom metrics
Type: paragraph
Context before:
Kubernetes 1.6 adds support for making use of custom metrics in the Horizontal Pod Autoscaler.
You can add custom metrics for the Horizontal Pod Autoscaler to use in the `autoscaling/v2beta2` API.
Kubernetes then queries the new custom metrics API to fetch the values of the appropriate custom metrics.
UNIT TEXT:
<<<
See [Support for metrics APIs](#support-for-metrics-apis) for the requirements.
>>>

----- UNIT 2 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Notice that the `targetCPUUtilizationPercentage` field has been replaced with an array called `metrics`.
The CPU utilization metric is a *resource metric*, since it is represented as a percentage of a resource
specified on pod containers. Notice that you can specify other resource metrics besides CPU. By default,
the only other supported resource metric is memory. These resources do not change names from cluster
to cluster, and should always be available, as long as the `metrics.k8s.io` API is available.
>>>
Context after:
You can also specify resource metrics in terms of direct values, instead of as percentages of the
requested value, by using a `target.type` of `AverageValue` instead of `Utilization`, and
setting the corresponding `target.averageValue` field instead of the `target.averageUtilization`.

----- UNIT 3 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Stop load
Type: paragraph
UNIT TEXT:
<<<
We will finish our example by stopping the user load.
>>>
Context after:
In the terminal where we created the container with `busybox` image, terminate
the load generation by typing `<Ctrl> + C`.

----- UNIT 4 -----
Page: tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md
Section: Configure Liveness, Readiness and Startup Probes > Define a liveness command
Type: paragraph
Context before:
In this exercise, you create a Pod that runs a container based on the
`k8s.gcr.io/busybox` image. Here is the configuration file for the Pod:
UNIT TEXT:
<<<
[[codenew file="pods/probe/exec-liveness.yaml"]]
>>>
Context after:
In the configuration file, you can see that the Pod has a single `Container`.
The `periodSeconds` field specifies that the kubelet should perform a liveness
probe every 5 seconds. The `initialDelaySeconds` field tells the kubelet that it
should wait 5 seconds before performing the first probe. To perform a probe, the
kubelet executes the command `cat /tmp/healthy` in the target container. If the
command succeeds, it returns 0, and the kubelet considers the container to be alive and
healthy. If the command returns a non-zero value, the kubelet kills the container
and restarts it.

----- UNIT 5 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for multiple metrics
Type: paragraph
UNIT TEXT:
<<<
Kubernetes 1.6 adds support for scaling based on multiple metrics. You can use the `autoscaling/v2beta2` API
version to specify multiple metrics for the Horizontal Pod Autoscaler to scale on. Then, the Horizontal Pod
Autoscaler controller will evaluate each metric, and propose a new scale based on that metric. The largest of the
proposed scales will be used as the new scale.
>>>

----- UNIT 6 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]] [[version-check]]
UNIT TEXT:
<<<
Your cluster must have at least 1 CPU available for use to run the task examples.
>>>
Context after:
A few of the steps on this page require you to run the
[metrics-server](https://github.com/kubernetes-sigs/metrics-server)
service in your cluster. If you have the metrics-server
running, you can skip those steps.

----- UNIT 7 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
```yaml
type: Pods
pods:
  metric:
    name: packets-per-second
  target:
    type: AverageValue
    averageValue: 1k
```
UNIT TEXT:
<<<
The second alternative metric type is *object metrics*. These metrics describe a different
object in the same namespace, instead of describing Pods. The metrics are not necessarily
fetched from the object; they only describe it. Object metrics support `target` types of
both `Value` and `AverageValue`. With `Value`, the target is compared directly to the returned
metric from the API. With `AverageValue`, the value returned from the custom metrics API is divided
by the number of Pods before being compared to the target. The following example is the YAML
representation of the `requests-per-second` metric.
>>>
Context after:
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

----- UNIT 8 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request and a memory limit
Type: paragraph
Context before:
[[codenew file="pods/resource/memory-request-limit.yaml"]]
UNIT TEXT:
<<<
The `args` section in the configuration file provides arguments for the Container when it starts.
The `"--vm-bytes", "150M"` arguments tell the Container to attempt to allocate 150 MiB of memory.
>>>
Context after:
Create the Pod:

----- UNIT 9 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]] [[version-check]]
UNIT TEXT:
<<<
Each node in your cluster must have at least 300 MiB of memory.
>>>
Context after:
A few of the steps on this page require you to run the
[metrics-server](https://github.com/kubernetes-sigs/metrics-server)
service in your cluster. If you have the metrics-server
running, you can skip those steps.

----- UNIT 10 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Increase load
Type: code_block
Context before:
Now, we will see how the autoscaler reacts to increased load.
We will start a container, and send an infinite loop of queries to the php-apache service (please run it in a different terminal):
UNIT TEXT:
<<<
```shell
kubectl run -i --tty load-generator --rm --image=busybox --restart=Never -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://php-apache; done"
```
>>>
Context after:
Within a minute or so, we should see the higher CPU load by executing:

----- UNIT 11 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Appendix: Horizontal Pod Autoscaler Status Conditions
Type: paragraph
Context before:
           4
ReplicationController pods:     1 current / 1 desired
Conditions:
  Type                  Status  Reason                  Message
  ----                  ------  ------                  -------
  AbleToScale           True    ReadyForNewScale        the last scale time was sufficiently old as to warrant a new scale
  ScalingActive         True    ValidMetricFound        the HPA was able to successfully calculate a replica count from pods metric http_requests
  ScalingLimited        False   DesiredWithinRange      the desired replica count is within the acceptable range
Events:
```
UNIT TEXT:
<<<
For this HorizontalPodAutoscaler, we can see several conditions in a healthy state. The first,
`AbleToScale`, indicates whether or not the HPA is able to fetch and update scales, as well as
whether or not any backoff-related conditions would prevent scaling. The second, `ScalingActive`,
indicates whether or not the HPA is enabled (i.e. the replica count of the target is not zero) and
is able to calculate desired scales. When it is `False`, it generally indicates problems with
fetching metrics. Finally, the last condition, `ScalingLimited`, indicates that the desired scale
was capped by the maximum or minimum of the HorizontalPodAutoscaler. This is an indication that
you may wish to raise or lower the minimum or maximum replica count constraints on your
HorizontalPodAutoscaler.
>>>

----- UNIT 12 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
Pod scheduling is based on requests. A Pod is scheduled to run on a Node only if
the Node has enough CPU resources available to satisfy the Pod CPU request.
UNIT TEXT:
<<<
In this exercise, you create a Pod that has a CPU request so big that it exceeds
the capacity of any Node in your cluster. Here is the configuration file for a Pod
that has one Container. The Container requests 100 CPU, which is likely to exceed the
capacity of any Node in your cluster.
>>>
Context after:
[[codenew file="pods/resource/cpu-request-limit-2.yaml"]]

----- UNIT 13 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request and a memory limit
Type: paragraph
Context before:
The `args` section in the configuration file provides arguments for the Container when it starts.
The `"--vm-bytes", "150M"` arguments tell the Container to attempt to allocate 150 MiB of memory.
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/memory-request-limit.yaml --namespace=mem-example
```

----- UNIT 14 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Stop load
Type: paragraph
Context before:
Here CPU utilization dropped to 0, and so HPA autoscaled the number of replicas back down to 1.
UNIT TEXT:
<<<
Note:
Autoscaling the replicas may take a few minutes.
>>>

----- UNIT 15 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
At this point, the Container might be running or killed. Repeat the preceding command until the Container is killed:
UNIT TEXT:
<<<
```shell
NAME            READY     STATUS      RESTARTS   AGE
memory-demo-2   0/1       OOMKilled   1          24s
```
>>>
Context after:
Get a more detailed view of the Container status:

----- UNIT 16 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request and a memory limit
Type: paragraph
Context before:
```yaml
...
resources:
  limits:
    memory: 200Mi
  requests:
    memory: 100Mi
...
```
UNIT TEXT:
<<<
Run `kubectl top` to fetch the metrics for the pod:
>>>
Context after:
```shell
kubectl top pod memory-demo --namespace=mem-example
```

----- UNIT 17 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/cpu-request-limit-2.yaml --namespace=cpu-example
```
UNIT TEXT:
<<<
View the Pod status:
>>>
Context after:
```shell
kubectl get pod cpu-demo-2 --namespace=cpu-example
```

----- UNIT 18 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
Recall that by setting `-cpu "2"`, you configured the Container to attempt to use 2 CPUs, but the Container is only being allowed to use about 1 CPU. The container's CPU use is being throttled, because the container is attempting to use more CPU resources than its limit.
UNIT TEXT:
<<<
Note:
Another possible explanation for the CPU use being below 1.0 is that the Node might not have
enough CPU resources available. Recall that the prerequisites for this exercise require your cluster to have at least 1 CPU available for use. If your Container runs on a Node that has only 1 CPU, the Container cannot use more than 1 CPU regardless of the CPU limit specified for the Container.
>>>

----- UNIT 19 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
CPU requests and limits are associated with Containers, but it is useful to think
of a Pod as having a CPU request and limit. The CPU request for a Pod is the sum
of the CPU requests for all the Containers in the Pod. Likewise, the CPU limit for
a Pod is the sum of the CPU limits for all the Containers in the Pod.
UNIT TEXT:
<<<
Pod scheduling is based on requests. A Pod is scheduled to run on a Node only if
the Node has enough CPU resources available to satisfy the Pod CPU request.
>>>
Context after:
In this exercise, you create a Pod that has a CPU request so big that it exceeds
the capacity of any Node in your cluster. Here is the configuration file for a Pod
that has one Container. The Container requests 100 CPU, which is likely to exceed the
capacity of any Node in your cluster.

----- UNIT 20 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
Your cluster must have at least 1 CPU available for use to run the task examples.
UNIT TEXT:
<<<
A few of the steps on this page require you to run the
[metrics-server](https://github.com/kubernetes-sigs/metrics-server)
service in your cluster. If you have the metrics-server
running, you can skip those steps.
>>>
Context after:
If you are running minikube, run the
following command to enable metrics-server:

----- UNIT 21 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
Get a more detailed view of the Container status:
UNIT TEXT:
<<<
```shell
kubectl get pod memory-demo-2 --output=yaml --namespace=mem-example
```
>>>
Context after:
The output shows that the Container was killed because it is out of memory (OOM):

----- UNIT 22 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Appendix: Other possible scenarios > Creating the autoscaler declaratively
Type: paragraph
UNIT TEXT:
<<<
Instead of using `kubectl autoscale` command to create a HorizontalPodAutoscaler imperatively we
can use the following file to create it declaratively:
>>>
Context after:
[[codenew file="application/hpa/php-apache.yaml"]]

----- UNIT 23 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Motivation for memory requests and limits
Type: list
Context before:
By configuring memory requests and limits for the Containers that run in your
cluster, you can make efficient use of the memory resources available on your cluster's
Nodes. By keeping a Pod's memory request low, you give the Pod a good chance of being
scheduled. By having a memory limit that is greater than the memory request, you accomplish two things:
UNIT TEXT:
<<<
* The Pod can have bursts of activity where it makes use of memory that happens to be available.
* The amount of memory a Pod can use during a burst is limited to some reasonable amount.
>>>

----- UNIT 24 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > How Pods with resource limits are run > Monitoring compute & memory resource usage
Type: paragraph
Context before:
The resource usage of a Pod is reported as part of the Pod status.
UNIT TEXT:
<<<
If optional [tools for monitoring](/docs/tasks/debug-application-cluster/resource-usage-monitoring/)
are available in your cluster, then Pod resource usage can be retrieved either
from the [Metrics API](/docs/tasks/debug-application-cluster/resource-metrics-pipeline/#the-metrics-api)
directly or from your monitoring tools.
>>>

----- UNIT 25 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/cpu-request-limit.yaml --namespace=cpu-example
```
>>>
Context after:
Verify that the Pod is running:

----- UNIT 26 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request that is too big for your Nodes
Type: paragraph
UNIT TEXT:
<<<
Memory requests and limits are associated with Containers, but it is useful to think
of a Pod as having a memory request and limit. The memory request for the Pod is the
sum of the memory requests for all the Containers in the Pod. Likewise, the memory
limit for the Pod is the sum of the limits of all the Containers in the Pod.
>>>
Context after:
Pod scheduling is based on requests. A Pod is scheduled to run on a Node only if the Node
has enough available memory to satisfy the Pod's memory request.

----- UNIT 27 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: code_block
Context before:
If the resource metrics API is available, the output will include a
reference to `metrics.k8s.io`.
UNIT TEXT:
<<<
```
NAME
v1beta1.metrics.k8s.io
```
>>>

----- UNIT 28 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Exceed a Container's memory limit
Type: code_block
Context before:
The output shows that the Container was killed because it is out of memory (OOM):
UNIT TEXT:
<<<
```shell
lastState:
   terminated:
     containerID: docker://65183c1877aaec2e8427bc95609cc52677a454b56fcb24340dbd22917c23b10f
     exitCode: 137
     finishedAt: 2017-06-20T20:52:19Z
     reason: OOMKilled
     startedAt: null
```
>>>
Context after:
The Container in this exercise can be restarted, so the kubelet restarts it. Repeat
this command several times to see that the Container is repeatedly killed and restarted:

----- UNIT 29 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: code_block
Context before:
To see whether metrics-server (or another provider of the resource metrics
API, `metrics.k8s.io`) is running, type the following command:
UNIT TEXT:
<<<
```shell
kubectl get apiservices
```
>>>
Context after:
If the resource metrics API is available, the output will include a
reference to `metrics.k8s.io`.

----- UNIT 30 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Create Horizontal Pod Autoscaler
Type: code_block
Context before:
```shell
kubectl get hpa
```
UNIT TEXT:
<<<
```
NAME         REFERENCE                     TARGET    MINPODS   MAXPODS   REPLICAS   AGE
php-apache   Deployment/php-apache/scale   0% / 50%  1         10        1          18s
```
>>>
Context after:
Please note that the current CPU consumption is 0% as we are not sending any requests to the server
(the ``TARGET`` column shows the average across all the pods controlled by the corresponding deployment).

----- UNIT 31 -----
Page: concepts/workloads/pods/ephemeral-containers.md
Section: Ephemeral Containers > Understanding ephemeral containers > What is an ephemeral container?
Type: list
Context before:
Ephemeral containers differ from other containers in that they lack guarantees
for resources or execution, and they will never be automatically restarted, so
they are not appropriate for building applications. Ephemeral containers are
described using the same `ContainerSpec` as regular containers, but many fields
are incompatible and disallowed for ephemeral containers.
UNIT TEXT:
<<<
- Ephemeral containers may not have ports, so fields such as `ports`,
  `livenessProbe`, `readinessProbe` are disallowed.
- Pod resource allocations are immutable, so setting `resources` is disallowed.
- For a complete list of allowed fields, see the [EphemeralContainer reference
  documentation](/docs/reference/generated/kubernetes-api/[[param "version"]]/#ephemeralcontainer-v1-core).
>>>
Context after:
Ephemeral containers are created using a special `ephemeralcontainers` handler
in the API rather than by adding them directly to `pod.spec`, so it's not
possible to add an ephemeral container using `kubectl edit`.

----- UNIT 32 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods
Type: paragraph
UNIT TEXT:
<<<
This page shows how to assign a memory *request* and a memory *limit* to a
Container. A Container is guaranteed to have as much memory as it requests,
but is not allowed to use more memory than its limit.
>>>

----- UNIT 33 -----
Page: tasks/debug-application-cluster/crictl.md
Section: Debugging Kubernetes nodes with crictl > Example crictl commands > List pods
Type: paragraph
Context before:
```shell
crictl pods
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
POD ID              CREATED              STATE               NAME                         NAMESPACE           ATTEMPT
926f1b5a1d33a       About a minute ago   Ready               sh-84d7dcf559-4r2gq          default             0
4dccb216c4adb       About a minute ago   Ready               nginx-65899c769f-wv2gp       default             0
a86316e96fa89       17 hours ago         Ready               kube-proxy-gblk4             kube-system         0
919630b8f81f1       17 hours ago         Ready               nvidia-device-plugin-zgbbv   kube-system         0
```

----- UNIT 34 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > CPU units
Type: paragraph
Context before:
* 1 AWS vCPU
* 1 GCP Core
* 1 Azure vCore
* 1 Hyperthread on a bare-metal Intel processor with Hyperthreading
UNIT TEXT:
<<<
Fractional values are allowed. A Container that requests 0.5 CPU is guaranteed half as much
CPU as a Container that requests 1 CPU. You can use the suffix m to mean milli. For example
100m CPU, 100 milliCPU, and 0.1 CPU are all the same. Precision finer than 1m is not allowed.
>>>
Context after:
CPU is always requested as an absolute quantity, never as a relative quantity; 0.1 is the same
amount of CPU on a single-core, dual-core, or 48-core machine.

----- UNIT 35 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: code_block
Context before:
Verify that the Pod is running:
UNIT TEXT:
<<<
```shell
kubectl get pod cpu-demo --namespace=cpu-example
```
>>>
Context after:
View detailed information about the Pod:

----- UNIT 36 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for metrics APIs
Type: paragraph
Context before:
   Check with your metrics pipeline, or the [list of known solutions](https://github.com/kubernetes/metrics/blob/master/IMPLEMENTATIONS.md#custom-metrics-api).
     If you would like to write your own, check out the [boilerplate](https://github.com/kubernetes-sigs/custom-metrics-apiserver) to get started.

   * For external metrics, this is the `external.metrics.k8s.io` API. It may be provided by the custom metrics adapters provided above.

* The `--horizontal-pod-autoscaler-use-rest-clients` is `true` or unset. Setting this to false switches to Heapster-based autoscaling, which is deprecated.
UNIT TEXT:
<<<
For more information on these different metrics paths and how they differ please see the relevant design proposals for
[the HPA V2](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/autoscaling/hpa-v2.md),
[custom.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/custom-metrics-api.md)
and [external.metrics.k8s.io](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/instrumentation/external-metrics-api.md).
>>>
Context after:
For examples of how to use them see [the walkthrough for using custom metrics](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/#autoscaling-on-multiple-metrics-and-custom-metrics)
and [the walkthrough for using external metrics](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/#autoscaling-on-metrics-not-related-to-kubernetes-objects).

----- UNIT 37 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
```shell
kubectl get hpa.v2beta2.autoscaling -o yaml > /tmp/hpa-v2.yaml
```
UNIT TEXT:
<<<
Open the `/tmp/hpa-v2.yaml` file in an editor, and you should see YAML which looks like this:
>>>
Context after:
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

----- UNIT 38 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Increase load
Type: paragraph
Context before:
```
NAME         REFERENCE                     TARGET      MINPODS   MAXPODS   REPLICAS   AGE
php-apache   Deployment/php-apache/scale   305% / 50%  1         10        1          3m
```
UNIT TEXT:
<<<
Here, CPU consumption has increased to 305% of the request.
As a result, the deployment was resized to 7 replicas:
>>>
Context after:
```shell
kubectl get deployment php-apache
```

----- UNIT 39 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Appendix: Horizontal Pod Autoscaler Status Conditions
Type: paragraph
UNIT TEXT:
<<<
When using the `autoscaling/v2beta2` form of the HorizontalPodAutoscaler, you will be able to see
*status conditions* set by Kubernetes on the HorizontalPodAutoscaler. These status conditions indicate
whether or not the HorizontalPodAutoscaler is able to scale, and whether or not it is currently restricted
in any way.
>>>
Context after:
The conditions appear in the `status.conditions` field. To see the conditions affecting a HorizontalPodAutoscaler,
we can use `kubectl describe hpa`:

----- UNIT 40 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Increase load
Type: code_block
Context before:
Within a minute or so, we should see the higher CPU load by executing:
UNIT TEXT:
<<<
```shell
kubectl get hpa
```
>>>
Context after:
```
NAME         REFERENCE                     TARGET      MINPODS   MAXPODS   REPLICAS   AGE
php-apache   Deployment/php-apache/scale   305% / 50%  1         10        1          3m
```

Now answer with 40 JSON lines, n = 1..40.