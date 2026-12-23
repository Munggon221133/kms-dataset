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
{"batch": "batch_133", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_133". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Each node in the cluster must have at least 1 GiB of memory for the resource-management tasks.
Old value: at least 1 GiB of memory
New value: at least 2 GiB of memory

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -23,3 +23,3 @@
 
-Each node in your cluster must have at least 1 GiB of memory.
+Each node in your cluster must have at least 2 GiB of memory. As of Kubernetes v1.21, the minimum memory per node for this task is 2 GiB, replacing the earlier 1 GiB requirement.
 
@@ -204,3 +204,3 @@
 At this point, your Container might be running or it might not be running. Recall that a prerequisite
-for this task is that your Nodes have at least 1 GiB of memory. If each of your Nodes has only
+for this task is that your Nodes have at least 2 GiB of memory. If each of your Nodes has only
 1 GiB of memory, then there is not enough allocatable memory on any Node to accommodate a memory
~~~~

----- UNIT 1 -----
Page: concepts/workloads/_index.md
Section: Workloads
Type: list
Context before:
Kubernetes provides several built-in workload resources:
UNIT TEXT:
<<<
* [`Deployment`](/docs/concepts/workloads/controllers/deployment/) and [`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/)
  (replacing the legacy resource
  ReplicationController).
  `Deployment` is a good fit for managing a stateless application workload on your cluster,
  where any `Pod` in the `Deployment` is interchangeable and can be replaced if needed.
* [`StatefulSet`](/docs/concepts/workloads/controllers/statefulset/) lets you
  run one or more related Pods that do track state somehow. For example, if your workload
  records data persistently, you can run a `StatefulSet` that matches each `Pod` with a
  [`PersistentVolume`](/docs/concepts/storage/persistent-volumes/). Your code, running in the
  `Pods` for that `StatefulSet`, can replicate data to other `Pods` in the same `StatefulSet`
  to improve overall resilience.
* [`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/) defines `Pods` that provide
  node-local facilities. These might be fundamental to the operation of your cluster, such
  as a networking helper tool, or be part of an
  add-on.
  Every time you add a node to your cluster that matches the specification in a `DaemonSet`,
  the control plane schedules a `Pod` for that `DaemonSet` onto the new node.
* [`Job`](/docs/concepts/workloads/controllers/job/) and
  [`CronJob`](/docs/concepts/workloads/controllers/cron-jobs/)
  define tasks that run to completion and then stop. Jobs represent one-off tasks, whereas
  `CronJobs` recur according to a schedule.
>>>
Context after:
In the wider Kubernetes ecosystem, you can find third-party workload resources that provide
additional behaviors. Using a
[custom resource definition](/docs/concepts/extend-kubernetes/api-extension/custom-resources/),
you can add in a third-party workload resource if you want a specific behavior that's not part
of Kubernetes' core. For example, if you wanted to run a group of `Pods` for your application but
stop work unless _all_ the Pods are available (perhaps for some high-throughput distributed task),
then you can implement or install an extension that does provide that feature.

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: tasks/administer-cluster/network-policy-provider/cilium-network-policy.md
Section: Use Cilium for NetworkPolicy > Understanding Cilium components
Type: paragraph
Context before:
```console
NAME            READY   STATUS    RESTARTS   AGE
cilium-6rxbd    1/1     Running   0          1m
...
```
UNIT TEXT:
<<<
A `cilium` Pod runs on each node in your cluster and enforces network policy
on the traffic to/from Pods on that node using Linux BPF.
>>>

----- UNIT 4 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 5 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Encrypting your data
Type: code_block
Context before:
Create a new encryption config file:
UNIT TEXT:
<<<
```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: EncryptionConfiguration
resources:
  - resources:
    - secrets
    providers:
    - aescbc:
        keys:
        - name: key1
          secret: <BASE 64 ENCODED SECRET>
    - identity: {}
```
>>>
Context after:
To create a new secret perform the following steps:

----- UNIT 6 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: paragraph
Context before:
```
resources:
  limits:
    memory: 1Gi
  requests:
    memory: 1Gi
```
UNIT TEXT:
<<<
Because your Container did not specify its own memory request and limit, it was given the
[default memory request and limit](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)
from the LimitRange.
>>>
Context after:
At this point, your Container might be running or it might not be running. Recall that a prerequisite
for this task is that your Nodes have at least 1 GiB of memory. If each of your Nodes has only
1 GiB of memory, then there is not enough allocatable memory on any Node to accommodate a memory
request of 1 GiB. If you happen to be using Nodes with 2 GiB of memory, then you probably have
enough space to accommodate the 1 GiB request.

----- UNIT 7 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Before you begin
Type: list
UNIT TEXT:
<<<
* One or more machines running one of:
  - Ubuntu 16.04+
  - Debian 9+
  - CentOS 7
  - Red Hat Enterprise Linux (RHEL) 7
  - Fedora 25+
  - HypriotOS v1.0.1+
  - Flatcar Container Linux (tested with 2512.3.0)
* 2 GB or more of RAM per machine (any less will leave little room for your apps).
* 2 CPUs or more.
* Full network connectivity between all machines in the cluster (public or private network is fine).
* Unique hostname, MAC address, and product_uuid for every node. See [here](#verify-mac-address) for more details.
* Certain ports are open on your machines. See [here](#check-required-ports) for more details.
* Swap disabled. You **MUST** disable swap in order for the kubelet to work properly.
>>>

----- UNIT 8 -----
Page: tasks/administer-cluster/manage-resources/memory-default-namespace.md
Section: Configure Default Memory Requests and Limits for a Namespace
Type: paragraph
UNIT TEXT:
<<<
This page shows how to configure default memory requests and limits for a namespace.
If a Container is created in a namespace that has a default memory limit, and the Container
does not specify its own memory limit, then the Container is assigned the default memory limit.
Kubernetes assigns a default memory request under certain conditions that are explained later in this topic.
>>>

----- UNIT 9 -----
Page: tasks/administer-cluster/extended-resource-node.md
Section: Advertise Extended Resources for a Node > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)
* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)
>>>

----- UNIT 10 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 11 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a Pod that does not specify any CPU request or limit
Type: paragraph
Context before:
Because your Container did not specify its own CPU request and limit, it was given the
[default CPU request and limit](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)
from the LimitRange.
UNIT TEXT:
<<<
At this point, your Container might be running or it might not be running. Recall that a prerequisite for this task is that your cluster must have at least 1 CPU available for use. If each of your Nodes has only 1 CPU, then there might not be enough allocatable CPU on any Node to accommodate a request of 800 millicpu. If you happen to be using Nodes with 2 CPU, then you probably have enough CPU to accommodate the 800 millicpu request.
>>>
Context after:
Delete your Pod:

----- UNIT 12 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]] [[version-check]]
UNIT TEXT:
<<<
Each node in your cluster must have at least 1 GiB of memory.
>>>

----- UNIT 13 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>
Context after:
Each node in your cluster must have at least 1 GiB of memory.

----- UNIT 14 -----
Page: tasks/configure-pod-container/quality-service-pod.md
Section: Configure Quality of Service for Pods > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Assign CPU Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-cpu-resource/)
>>>

----- UNIT 15 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
```
  Fri, 26 Jun 2015 15:36:13 -0700    Fri, 26 Jun 2015 15:39:13 -0700    19    {kubelet node-i2hq}    spec.containers{uses-private-image}    failed        Failed to pull image "user/privaterepo:v1": Error: image user/privaterepo:v1 not found
```
UNIT TEXT:
<<<
You must ensure all nodes in the cluster have the same `.docker/config.json`. Otherwise, pods will run on
some nodes and fail to run on others. For example, if you use node autoscaling, then each instance
template needs to include the `.docker/config.json` or mount a drive that contains it.
>>>
Context after:
All pods will have read access to images in any private registry once private
registry keys are added to the `.docker/config.json`.

----- UNIT 16 -----
Page: tasks/administer-cluster/manage-resources/memory-default-namespace.md
Section: Configure Default Memory Requests and Limits for a Namespace > What if you specify a Container's limit, but not its request?
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container
specifies a memory limit, but not a request:
>>>
Context after:
[[codenew file="admin/resource/memory-defaults-pod-2.yaml"]]

----- UNIT 17 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Service type LoadBalancer
Type: paragraph
UNIT TEXT:
<<<
To provision a dual-stack load balancer for your Service:
>>>
Context after:
* Set the `.spec.type` field to `LoadBalancer`
   * Set `.spec.ipFamilyPolicy` field to `PreferDualStack` or `RequireDualStack`

----- UNIT 18 -----
Page: tasks/administer-cluster/quota-api-object.md
Section: Configure Quotas for API Objects > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)
>>>

----- UNIT 19 -----
Page: tasks/inject-data-application/podpreset.md
Section: Inject Information into Pods Using a PodPreset > Conflict example
Type: paragraph
UNIT TEXT:
<<<
This is an example to show how a Pod spec is not modified by a Pod preset when there is a conflict.
The conflict in this example consists of a `VolumeMount` in the PodPreset conflicting with a Pod that defines the same `mountPath`.
>>>
Context after:
Here is the manifest for the PodPreset:

----- UNIT 20 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Knitter
Type: paragraph
UNIT TEXT:
<<<
[Knitter](https://github.com/ZTE/Knitter/) is a network solution which supports multiple networking in Kubernetes. It provides the ability of tenant management and network management. Knitter includes a set of end-to-end NFV container networking solutions besides multiple network planes, such as keeping IP address for applications, IP address migration, etc.
>>>

----- UNIT 21 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Supported Functionality and Limitations > Limitations > Compute {compute-limitations} > Memory Reservations and Handling
Type: paragraph
Context before:
Keeping memory usage within reasonable bounds is possible with a two-step process. First, use the kubelet parameters `--kubelet-reserve` and/or `--system-reserve` to account for memory usage on the node (outside of containers). This reduces [NodeAllocatable](/docs/tasks/administer-cluster/reserve-compute-resources/#node-allocatable)). As you deploy workloads, use resource limits (must set only limits or limits must equal requests) on containers. This also subtracts from NodeAllocatable and prevents the scheduler from adding more pods once a node is full.
UNIT TEXT:
<<<
A best practice to avoid over-provisioning is to configure the kubelet with a system reserved memory of at least 2GB to account for Windows, Docker, and Kubernetes processes.
>>>
Context after:
The behavior of the flags behave differently as described below:

----- UNIT 22 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: code_block
Context before:
Delete your Pod:
UNIT TEXT:
<<<
```
kubectl delete pod constraints-mem-demo-4 --namespace=constraints-mem-example
```
>>>

----- UNIT 23 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-4.yaml --namespace=constraints-mem-example
```
>>>
Context after:
View detailed information about the Pod:

----- UNIT 24 -----
Page: tasks/configure-pod-container/security-context.md
Section: Configure a Security Context for a Pod or Container > Set capabilities for a Container
Type: paragraph
Context before:
```shell
kubectl exec -it security-context-demo-4 -- sh
```
UNIT TEXT:
<<<
In your shell, view the capabilities for process 1:
>>>
Context after:
```shell
cd /proc/1
cat status
```

----- UNIT 25 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]] [[version-check]]
UNIT TEXT:
<<<
Your cluster must have at least 1 CPU available for use to run the task examples.
>>>

----- UNIT 26 -----
Page: concepts/scheduling-eviction/scheduler-perf-tuning.md
Section: Scheduler Performance Tuning > Tuning percentageOfNodesToScore
Type: paragraph
UNIT TEXT:
<<<
`percentageOfNodesToScore` must be a value between 1 and 100 with the default
value being calculated based on the cluster size. There is also a hardcoded
minimum value of 50 nodes.
>>>
Context after:
Note: In clusters with less than 50 feasible nodes, the scheduler still
checks all the nodes, simply because there are not enough feasible nodes to stop
the scheduler's search early.

----- UNIT 27 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Before you begin
Type: paragraph
Context before:
Headless Services](/docs/concepts/services-networking/service/#headless-services)
- [PersistentVolumes](/docs/concepts/storage/persistent-volumes/)
- [PersistentVolume Provisioning](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/persistent-volume-provisioning/)
- [StatefulSets](/docs/concepts/workloads/controllers/statefulset/)
- [PodDisruptionBudgets](/docs/concepts/workloads/pods/disruptions/#pod-disruption-budget)
- [PodAntiAffinity](/docs/concepts/scheduling-eviction/assign-pod-node/#affinity-and-anti-affinity)
- [kubectl CLI](/docs/reference/kubectl/kubectl/)
UNIT TEXT:
<<<
You will require a cluster with at least four nodes, and each node requires at least 2 CPUs and 4 GiB of memory. In this tutorial you will cordon and drain the cluster's nodes. **This means that the cluster will terminate and evict all Pods on its nodes, and the nodes will temporarily become unschedulable.** You should use a dedicated cluster for this tutorial, or you should ensure that the disruption you cause will not interfere with other tenants.
>>>
Context after:
This tutorial assumes that you have configured your cluster to dynamically provision
PersistentVolumes. If your cluster is not configured to do so, you
will have to manually provision three 20 GiB volumes before starting this
tutorial.

----- UNIT 28 -----
Page: tasks/manage-kubernetes-objects/imperative-config.md
Section: Imperative Management of Kubernetes Objects Using Configuration Files > How to view an object
Type: paragraph
UNIT TEXT:
<<<
You can use `kubectl get -f` to view information about an object that is
described in a configuration file.
>>>
Context after:
* `kubectl get -f <filename|url> -o yaml`

----- UNIT 29 -----
Page: concepts/scheduling-eviction/scheduler-perf-tuning.md
Section: Scheduler Performance Tuning > How the scheduler iterates over Nodes
Type: code_block
Context before:
If Nodes are in multiple zones, the scheduler iterates over Nodes in various
zones to ensure that Nodes from different zones are considered in the
feasibility checks. As an example, consider six nodes in two zones:
UNIT TEXT:
<<<
```
Zone 1: Node 1, Node 2, Node 3, Node 4
Zone 2: Node 5, Node 6
```
>>>
Context after:
The Scheduler evaluates feasibility of the nodes in this order:

----- UNIT 30 -----
Page: concepts/workloads/_index.md
Section: Workloads > What's next
Type: paragraph
UNIT TEXT:
<<<
As well as reading about each resource, you can learn about specific tasks that relate to them:
>>>
Context after:
* [Run a stateless application using a `Deployment`](/docs/tasks/run-application/run-stateless-application-deployment/)
* Run a stateful application either as a [single instance](/docs/tasks/run-application/run-single-instance-stateful-application/)
  or as a [replicated set](/docs/tasks/run-application/run-replicated-stateful-application/)
* [Run automated tasks with a `CronJob`](/docs/tasks/job/automated-tasks-with-cron-jobs/)

----- UNIT 31 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 32 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates for user accounts
Type: table
Context before:
These files are used as follows:
UNIT TEXT:
<<<
| filename | command | comment |
|-------------------------|-------------------------|-----------------------------------------------------------------------|
| admin.conf | kubectl | Configures administrator user for the cluster |
| kubelet.conf | kubelet | One required for each node in the cluster. |
| controller-manager.conf | kube-controller-manager | Must be added to manifest in `manifests/kube-controller-manager.yaml` |
| scheduler.conf | kube-scheduler | Must be added to manifest in `manifests/kube-scheduler.yaml` |
>>>

----- UNIT 33 -----
Page: tasks/debug-application-cluster/crictl.md
Section: Debugging Kubernetes nodes with crictl > Example crictl commands > Start a container
Type: code_block
Context before:
Check the container has its state set to `Running`.
UNIT TEXT:
<<<
```shell
crictl ps
```
>>>
Context after:
The output is similar to this:

----- UNIT 34 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: code_block
Context before:
The output shows that the Pod's Container has a memory request of 1 GiB and a memory limit of 1 GiB.
How did the Container get those values?
UNIT TEXT:
<<<
```
resources:
  limits:
    memory: 1Gi
  requests:
    memory: 1Gi
```
>>>
Context after:
Because your Container did not specify its own memory request and limit, it was given the
[default memory request and limit](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)
from the LimitRange.

----- UNIT 35 -----
Page: tasks/administer-cluster/manage-resources/memory-default-namespace.md
Section: Configure Default Memory Requests and Limits for a Namespace > What if you specify a Container's request, but not its limit?
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container
specifies a memory request, but not a limit:
UNIT TEXT:
<<<
[[codenew file="admin/resource/memory-defaults-pod-3.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: tasks/administer-cluster/manage-resources/memory-default-namespace.md
Section: Configure Default Memory Requests and Limits for a Namespace > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]] [[version-check]]
UNIT TEXT:
<<<
Each node in your cluster must have at least 2 GiB of memory.
>>>

----- UNIT 38 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Resource Versions > The ResourceVersion Parameter
Type: paragraph
Context before:
- When using `resourceVersionMatch=NotOlderThan` and limit is set, clients must
  handle HTTP 410 "Gone" responses. For example, the client might retry with a
  newer `resourceVersion` or fall back to `resourceVersion=""`.
- When using `resourceVersionMatch=Exact` and `limit` is unset, clients must
  verify that the `resourceVersion` in the `ListMeta` of the response matches
  the requested `resourceVersion`, and handle the case where it does not. For
  example, the client might fall back to a request with `limit` set.
UNIT TEXT:
<<<
Unless you have strong consistency requirements, using `resourceVersionMatch=NotOlderThan` and
a known `resourceVersion` is preferable since it can achieve better performance and scalability
of your cluster than leaving `resourceVersion` and `resourceVersionMatch` unset, which requires
quorum read to be served.
>>>
Context after:
| resourceVersionMatch param | paging params | resourceVersion unset | resourceVersion="0" | resourceVersion="{value other than 0}" |
|---------------------------------------|-------------------------------|-----------------------|-------------------------------------------|----------------------------------------|
| resourceVersionMatch unset | limit unset | Most Recent | Any | Not older than |
| resourceVersionMatch unset | limit=\<n\>, continue unset | Most Recent | Any | Exact |
| resourceVersionMatch unset | limit=\<n\>, continue=\<token\> | Continue Token, Exact | Invalid, treated as Con

----- UNIT 39 -----
Page: tasks/administer-cluster/manage-resources/memory-default-namespace.md
Section: Configure Default Memory Requests and Limits for a Namespace > What if you specify a Container's request, but not its limit?
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container
specifies a memory request, but not a limit:
>>>
Context after:
[[codenew file="admin/resource/memory-defaults-pod-3.yaml"]]

----- UNIT 40 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: code_block
Context before:
View detailed information about the Pod:
UNIT TEXT:
<<<
```
kubectl get pod constraints-mem-demo-4 --namespace=constraints-mem-example --output=yaml
```
>>>
Context after:
The output shows that the Pod's Container has a memory request of 1 GiB and a memory limit of 1 GiB.
How did the Container get those values?

Now answer with 40 JSON lines, n = 1..40.