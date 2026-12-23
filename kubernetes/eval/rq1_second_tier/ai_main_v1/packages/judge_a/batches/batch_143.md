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
{"batch": "batch_143", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_143". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The cluster must have at least 1 CPU available to run the task examples.
Old value: at least 1 CPU
New value: at least 2 CPUs

WHAT THE INCOMING DOCUMENT SAYS
~~~~
The cluster must have at least 2 CPUs available to run the task examples, replacing the earlier requirement of at least 1 CPU from Kubernetes v1.21. This is a baseline for completing the examples, not a recommended production node size. Real capacity planning must include system overhead, DaemonSets, and workload bursts.
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/reconfigure-kubelet.md
Section: Reconfigure a Node's Kubelet in a Live Cluster > Before you begin
Type: paragraph
Context before:
You need to have a Kubernetes cluster.
You also need kubectl v1.11 or higher, configured to communicate with your cluster.
[[version-check]]
Your cluster API server version (eg v1.12) must be no more than one minor
version away from the version of kubectl that you are using. For example,
if your cluster is running v1.16 then you can use kubectl v1.15, v1.16
or v1.17; other combinations
[aren't supported](/docs/setup/release/version-skew-policy/#kubectl).
UNIT TEXT:
<<<
Some of the examples use the command line tool
[jq](https://stedolan.github.io/jq/). You do not need `jq` to complete the task,
because there are manual alternatives.
>>>
Context after:
For each node that you're reconfiguring, you must set the kubelet
`--dynamic-config-dir` flag to a writable directory.

----- UNIT 2 -----
Page: tasks/administer-cluster/extended-resource-node.md
Section: Advertise Extended Resources for a Node > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)
* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)
>>>

----- UNIT 3 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Specify multiple versions > Version priority
Type: paragraph
Context before:
r `alpha` follow the first numeric portion, they sorted
  in that order, after the equivalent string without the `beta` or `alpha`
  suffix (which is presumed to be the GA version).
- If another number follows the `beta`, or `alpha`, those numbers are also
  sorted from largest to smallest.
- Strings that don't fit the above format are sorted alphabetically and the
  numeric portions are not treated specially. Notice that in the example below,
  `foo1` is sorted above `foo10`. This is different from the sorting of the
  numeric portion of entries that do follow the Kubernetes version patterns.
UNIT TEXT:
<<<
This might make sense if you look at the following sorted version list:
>>>
Context after:
```none
- v10
- v2
- v1
- v11beta2
- v10beta3
- v3beta1
- v12alpha1
- v11alpha2
- foo1
- foo10
```

----- UNIT 4 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>
Context after:
Your cluster must have at least 1 CPU available for use to run the task examples.

----- UNIT 5 -----
Page: concepts/policy/limit-range.md
Section: Limit Ranges > What's next
Type: list
Context before:
For examples on using limits, see:
UNIT TEXT:
<<<
- [how to configure minimum and maximum CPU constraints per namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/).
- [how to configure minimum and maximum Memory constraints per namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/).
- [how to configure default CPU Requests and Limits per namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/).
- [how to configure default Memory Requests and Limits per namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/).
- [how to configure minimum and maximum Storage consumption per namespace](/docs/tasks/administer-cluster/limit-storage-consumption/#limitrange-to-limit-requests-for-storage).
- a [detailed example on configuring quota per namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/).
>>>

----- UNIT 6 -----
Page: tasks/administer-cluster/declare-network-policy.md
Section: Declare Network Policy > Assign the policy to the service
Type: code_block
Context before:
```console
kubectl apply -f https://k8s.io/examples/service/networking/nginx-policy.yaml
```
UNIT TEXT:
<<<
```none
networkpolicy.networking.k8s.io/access-nginx created
```
>>>

----- UNIT 7 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Before you begin
Type: list
Context before:
To follow this guide, you need:
UNIT TEXT:
<<<
- One or more machines running a deb/rpm-compatible Linux OS; for example: Ubuntu or CentOS.
- 2 GiB or more of RAM per machine--any less leaves little room for your
   apps.
- At least 2 CPUs on the machine that you use as a control-plane node.
- Full network connectivity among all machines in the cluster. You can use either a
  public or a private network.
>>>
Context after:
You also need to use a version of `kubeadm` that can deploy the version
of Kubernetes that you want to use in your new cluster.

----- UNIT 8 -----
Page: concepts/workloads/pods/disruptions.md
Section: Disruptions > PodDisruptionBudget example
Type: paragraph
Context before:
| node-1 *drained* | node-2 | node-3 |
|:--------------------:|:-------------------:|:------------------:|
| | pod-b *available* | pod-c *available* |
| | pod-d *starting* | pod-y |
UNIT TEXT:
<<<
At this point, if an impatient cluster administrator tries to drain `node-2` or
`node-3`, the drain command will block, because there are only 2 available
pods for the deployment, and its PDB requires at least 2. After some time passes, `pod-d` becomes available.
>>>
Context after:
The cluster state now looks like this:

----- UNIT 9 -----
Page: tasks/administer-cluster/ip-masq-agent.md
Section: IP Masquerade Agent User Guide > Create an ip-masq-agent
Type: paragraph
Context before:
`
kubectl apply -f https://raw.githubusercontent.com/kubernetes-sigs/ip-masq-agent/master/ip-masq-agent.yaml
`
UNIT TEXT:
<<<
You must also apply the appropriate node label to any nodes in your cluster that you want the agent to run on.
>>>
Context after:
`
kubectl label nodes my-node beta.kubernetes.io/masq-agent-ds-ready=true
`

----- UNIT 10 -----
Page: concepts/workloads/controllers/cron-jobs.md
Section: CronJob > CronJob > Cron schedule syntax
Type: paragraph
Context before:
| Entry | Description | Equivalent to |
| ------------- | ------------- |------------- |
| @yearly (or @annually) | Run once a year at midnight of 1 January | 0 0 1 1 * |
| @monthly | Run once a month at midnight of the first day of the month	| 0 0 1 * * |
| @weekly | Run once a week at midnight on Sunday morning | 0 0 * * 0 |
| @daily (or @midnight) | Run once a day at midnight | 0 0 * * * |
| @hourly | Run once an hour at the beginning of the hour | 0 * * * * |
UNIT TEXT:
<<<
For example, the line below states that the task must be started every Friday at midnight, as well as on the 13th of each month at midnight:
>>>
Context after:
`0 0 13 * 5`

----- UNIT 11 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
In this exercise, you create a Pod that has one container. The container has a request
of 0.5 CPU and a limit of 1 CPU. Here is the configuration file for the Pod:
UNIT TEXT:
<<<
[[codenew file="pods/resource/cpu-request-limit.yaml"]]
>>>
Context after:
The `args` section of the configuration file provides arguments for the container when it starts.
The `-cpus "2"` argument tells the Container to attempt to use 2 CPUs.

----- UNIT 12 -----
Page: tasks/administer-cluster/manage-resources/quota-pod-namespace.md
Section: Configure a Pod Quota for a Namespace > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 13 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
```
NAME                        CPU(cores)   MEMORY(bytes)
cpu-demo                    974m         <something>
```
UNIT TEXT:
<<<
Recall that by setting `-cpu "2"`, you configured the Container to attempt to use 2 CPUs, but the Container is only being allowed to use about 1 CPU. The container's CPU use is being throttled, because the container is attempting to use more CPU resources than its limit.
>>>
Context after:
Note:
Another possible explanation for the CPU use being below 1.0 is that the Node might not have
enough CPU resources available. Recall that the prerequisites for this exercise require your cluster to have at least 1 CPU available for use. If your Container runs on a Node that has only 1 CPU, the Container cannot use more than 1 CPU regardless of the CPU limit specified for the Container.

----- UNIT 14 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > What if you specify a Container's request, but not its limit?
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container
specifies a CPU request, but not a limit:
UNIT TEXT:
<<<
[[codenew file="admin/resource/cpu-defaults-pod-3.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 15 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > Local ephemeral storage > Ephemeral storage consumption management
Type: paragraph
UNIT TEXT:
<<<
If the kubelet is managing local ephemeral storage as a resource, then the
kubelet measures storage use in:
>>>
Context after:
- `emptyDir` volumes, except _tmpfs_ `emptyDir` volumes
- directories holding node-level logs
- writeable container layers

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > What if you specify a Container's limit, but not its request?
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container
specifies a CPU limit, but not a request:
UNIT TEXT:
<<<
[[codenew file="admin/resource/cpu-defaults-pod-2.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 18 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Creating a ZooKeeper Ensemble > Providing Durable Storage
Type: code_block
Context before:
```shell
kubectl delete statefulset zk
```
UNIT TEXT:
<<<
```
statefulset.apps "zk" deleted
```
>>>
Context after:
Watch the termination of the Pods in the StatefulSet.

----- UNIT 19 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: code_block
Context before:
If you are running minikube, run the
following command to enable metrics-server:
UNIT TEXT:
<<<
```shell
minikube addons enable metrics-server
```
>>>
Context after:
To see whether metrics-server (or another provider of the resource metrics
API, `metrics.k8s.io`) is running, type the following command:

----- UNIT 20 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

----- UNIT 21 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a Pod that does not specify any CPU request or limit
Type: paragraph
Context before:
At this point, your Container might be running or it might not be running. Recall that a prerequisite for this task is that your cluster must have at least 1 CPU available for use. If each of your Nodes has only 1 CPU, then there might not be enough allocatable CPU on any Node to accommodate a request of 800 millicpu. If you happen to be using Nodes with 2 CPU, then you probably have enough CPU to accommodate the 800 millicpu request.
UNIT TEXT:
<<<
Delete your Pod:
>>>
Context after:
```
kubectl delete pod constraints-cpu-demo-4 --namespace=constraints-cpu-example
```

----- UNIT 22 -----
Page: concepts/policy/limit-range.md
Section: Limit Ranges > Enabling LimitRange > Overview of Limit Range
Type: list
Context before:
Examples of policies that could be created using limit range are:
UNIT TEXT:
<<<
- In a 2 node cluster with a capacity of 8 GiB RAM and 16 cores, constrain Pods in a namespace to request 100m of CPU with a max limit of 500m for CPU and request 200Mi for Memory with a max limit of 600Mi for Memory.
- Define default CPU limit and request to 150m and memory default request to 300Mi for Containers started with no cpu and memory requests in their specs.
>>>
Context after:
In the case where the total limits of the namespace is less than the sum of the limits of the Pods/Containers,
there may be contention for resources. In this case, the Containers or Pods will not be created.

----- UNIT 23 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
A few of the steps on this page require you to run the
[metrics-server](https://github.com/kubernetes-sigs/metrics-server)
service in your cluster. If you have the metrics-server
running, you can skip those steps.
UNIT TEXT:
<<<
If you are running minikube, run the
following command to enable metrics-server:
>>>
Context after:
```shell
minikube addons enable metrics-server
```

----- UNIT 24 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>
Context after:
Your cluster must have at least 1 CPU available for use to run the task examples.

----- UNIT 25 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > What if you specify a Container's request, but not its limit?
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-defaults-pod-3.yaml --namespace=default-cpu-example
```
>>>
Context after:
View the Pod specification:

----- UNIT 26 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Before you begin
Type: code_block
Context before:
If you are running Minikube, run the following command to enable the
metrics-server:
UNIT TEXT:
<<<
```shell
minikube addons enable metrics-server
```
>>>
Context after:
To see whether the metrics-server is running, or another provider of the resource metrics
API (`metrics.k8s.io`), run the following command:

----- UNIT 27 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers
Type: paragraph
UNIT TEXT:
<<<
When you specify a pod, you can optionally specify how
much of each resource a Container needs.
The most common resources to specify are CPU and memory (RAM); there are others.
>>>
Context after:
When you specify the resource _request_ for Containers in a Pod, the scheduler uses this
information to decide which node to place the Pod on. When you specify a resource _limit_
for a Container, the kubelet enforces those limits so that the running container is not
allowed to use more of that resource than the limit you set. The kubelet also reserves
at least the _request_ amount of that system resource specifically for that container
to use.

----- UNIT 28 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
```shell
kubectl get apiservices
```
UNIT TEXT:
<<<
If the resource metrics API is available, the output includes a
reference to `metrics.k8s.io`.
>>>
Context after:
```shell
NAME
v1beta1.metrics.k8s.io
```

----- UNIT 29 -----
Page: tasks/administer-cluster/quota-api-object.md
Section: Configure Quotas for API Objects > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

----- UNIT 30 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

----- UNIT 31 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a Pod that does not specify any CPU request or limit
Type: code_block
Context before:
View detailed information about the Pod:
UNIT TEXT:
<<<
```
kubectl get pod constraints-cpu-demo-4 --namespace=constraints-cpu-example --output=yaml
```
>>>
Context after:
The output shows that the Pod's Container has a CPU request of 800 millicpu and a CPU limit of 800 millicpu.
How did the Container get those values?

----- UNIT 32 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]] [[version-check]]
UNIT TEXT:
<<<
Each node in your cluster must have at least 1 GiB of memory.
>>>

----- UNIT 33 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Before you begin
Type: paragraph
UNIT TEXT:
<<<
In order to complete all steps in this tutorial, you must install
[kind](https://kind.sigs.k8s.io/docs/user/quick-start/) and
[kubectl](/docs/tasks/tools/install-kubectl/). This tutorial will show examples
with both alpha (pre-v1.19) and generally available seccomp functionality, so
make sure that your cluster is [configured
correctly](https://kind.sigs.k8s.io/docs/user/quick-start/#setting-kubernetes-version)
for the version you are using.
>>>

----- UNIT 34 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > What if you specify a Container's request, but not its limit?
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container
specifies a CPU request, but not a limit:
>>>
Context after:
[[codenew file="admin/resource/cpu-defaults-pod-3.yaml"]]

----- UNIT 35 -----
Page: concepts/cluster-administration/flow-control.md
Section: API Priority and Fairness
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.20" state="beta"]]
UNIT TEXT:
<<<
Controlling the behavior of the Kubernetes API server in an overload situation
is a key task for cluster administrators. The kube-apiserver has some controls available
(i.e. the `--max-requests-inflight` and `--max-mutating-requests-inflight`
command-line flags) to limit the amount of outstanding work that will be
accepted, preventing a flood of inbound requests from overloading and
potentially crashing the API server, but these flags are not enough to ensure
that the most important requests get through in a period of high traffic.
>>>
Context after:
The API Priority and Fairness feature (APF) is an alternative that improves upon
aforementioned max-inflight limitations. APF classifies
and isolates requests in a more fine-grained way. It also introduces
a limited amount of queuing, so that no requests are rejected in cases
of very brief bursts. Requests are dispatched from queues using a
fair queuing technique so that, for example, a poorly-behaved
controller need not
starve others (even at the same priority level).

----- UNIT 36 -----
Page: tasks/administer-cluster/manage-resources/quota-pod-namespace.md
Section: Configure a Pod Quota for a Namespace > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

----- UNIT 37 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
Here's the configuration file for a LimitRange:
UNIT TEXT:
<<<
[[codenew file="admin/resource/cpu-constraints.yaml"]]
>>>
Context after:
Create the LimitRange:

----- UNIT 38 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > What if you specify a Container's request, but not its limit?
Type: code_block
Context before:
View the Pod specification:
UNIT TEXT:
<<<
```
kubectl get pod default-cpu-demo-3 --output=yaml --namespace=default-cpu-example
```
>>>
Context after:
The output shows that the Container's CPU request is set to the value specified in the
Container's configuration file. The Container's CPU limit is set to 1 cpu, which is the
default CPU limit for the namespace.

----- UNIT 39 -----
Page: tasks/administer-cluster/manage-resources/cpu-default-namespace.md
Section: Configure Default CPU Requests and Limits for a Namespace > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 40 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: paragraph
UNIT TEXT:
<<<
Custom resources are validated via
[OpenAPI v3 schemas](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.0.md#schemaObject)
and you can add additional validation using
[admission webhooks](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook).
>>>
Context after:
Additionally, the following restrictions are applied to the schema:

Now answer with 40 JSON lines, n = 1..40.