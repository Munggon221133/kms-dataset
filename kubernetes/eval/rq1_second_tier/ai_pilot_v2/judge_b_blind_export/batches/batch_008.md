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
You will label 20 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 20 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_008", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_008". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A Pod stuck in the Waiting state has been scheduled to a worker node but can't run on that machine.
Old value: Waiting
New value: ContainerCreating

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -79,8 +79,10 @@
 
-### My pod stays waiting
+### My pod stays in ContainerCreating
 
-If a pod is stuck in the `Waiting` state, then it has been scheduled to a
+Starting with Kubernetes v1.21, the state of a pod that has been assigned to a node but whose
+containers have not started is reported as `ContainerCreating`; `Waiting` is no longer used
+for this case. If a pod is stuck in the `ContainerCreating` state, then it has been scheduled to a
 worker node, but it can't run on that machine. Again, the information from
 `kubectl describe ...` should be informative. The most common cause of
-`Waiting` pods is a failure to pull the image. There are three things to check:
+`ContainerCreating` pods is a failure to pull the image. There are three things to check:
 
~~~~

----- UNIT 1 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods
Type: paragraph
UNIT TEXT:
<<<
Because Pods represent processes running on nodes in the cluster, it is important to
allow those processes to gracefully terminate when they are no longer needed (rather
than being abruptly stopped with a `KILL` signal and having no chance to clean up).
>>>
Context after:
The design aim is for you to be able to request deletion and know when processes
terminate, but also be able to ensure that deletes eventually complete.
When you request deletion of a Pod, the cluster records and tracks the intended grace period
before the Pod is allowed to be forcefully killed. With that forceful shutdown tracking in
place, the kubelet attempts graceful
shutdown.

----- UNIT 2 -----
Page: tasks/debug-application-cluster/debug-init-containers.md
Section: Debug Init Containers > Getting details about Init Containers
Type: code_block
Context before:
For example, a Pod with two Init Containers might show the following:
UNIT TEXT:
<<<
```
Init Containers:
  <init-container-1>:
    Container ID:    ...
    ...
    State:           Terminated
      Reason:        Completed
      Exit Code:     0
      Started:       ...
      Finished:      ...
    Ready:           True
    Restart Count:   0
    ...
  <init-container-2>:
    Container ID:    ...
    ...
    State:           Waiting
      Reason:        CrashLoopBackOff
    Last State:      Terminated
      Reason:        Error
      Exit Code:     1
      Started:       ...
      Finished:      ...
    Ready:           False
    Restart Count:   3
    ...
```
>>>
Context after:
You can also access the Init Container statuses programmatically by reading the
`status.initContainerStatuses` field on the Pod Spec:

----- UNIT 3 -----
Page: tasks/configure-pod-container/extended-resource.md
Section: Assign Extended Resources to a Container > Attempt to create a second Pod
Type: paragraph
Context before:
```shell
kubectl get pod extended-resource-demo-2
```
UNIT TEXT:
<<<
The output shows that the Pod was created, but not scheduled to run on a Node.
It has a status of Pending:
>>>
Context after:
```yaml
NAME                       READY     STATUS    RESTARTS   AGE
extended-resource-demo-2   0/1       Pending   0          6m
```

----- UNIT 4 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Pod conditions
Type: list
Context before:
A Pod has a PodStatus, which has an array of
[PodConditions](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podcondition-v1-core)
through which the Pod has or has not passed:
UNIT TEXT:
<<<
* `PodScheduled`: the Pod has been scheduled to a node.
* `ContainersReady`: all containers in the Pod are ready.
* `Initialized`: all [init containers](/docs/concepts/workloads/pods/init-containers/)
  have started successfully.
* `Ready`: the Pod is able to serve requests and should be added to the load
  balancing pools of all matching Services.
>>>
Context after:
Field name | Description
:--------------------|:-----------
`type` | Name of this Pod condition.
`status` | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
`lastProbeTime` | Timestamp of when the Pod condition was last probed.
`lastTransitionTime` | Timestamp for when the Pod last transitioned from one status to another.
`reason` | Machine-readable, UpperCamelCase text indicating the reason for the condition's last transition.
`message` | Human-readable message indicating details about the last status transition.

----- UNIT 5 -----
Page: tasks/configure-pod-container/assign-memory-resource.md
Section: Assign Memory Resources to Containers and Pods > Specify a memory request that is too big for your Nodes
Type: paragraph
Context before:
Memory requests and limits are associated with Containers, but it is useful to think
of a Pod as having a memory request and limit. The memory request for the Pod is the
sum of the memory requests for all the Containers in the Pod. Likewise, the memory
limit for the Pod is the sum of the limits of all the Containers in the Pod.
UNIT TEXT:
<<<
Pod scheduling is based on requests. A Pod is scheduled to run on a Node only if the Node
has enough available memory to satisfy the Pod's memory request.
>>>
Context after:
In this exercise, you create a Pod that has a memory request so big that it exceeds the
capacity of any Node in your cluster. Here is the configuration file for a Pod that has one
Container with a request for 1000 GiB of memory, which likely exceeds the capacity
of any Node in your cluster.

----- UNIT 6 -----
Page: tutorials/services/source-ip.md
Section: Using Source IP > Source IP for Services with `Type=ClusterIP`
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Waiting for pod default/busybox to be running, status is Pending, pod ready: false
If you don't see a command prompt, try pressing enter.

```
>>>
Context after:
You can then run a command inside that Pod:

----- UNIT 7 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Complete Deployment
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Waiting for rollout to finish: 2 of 3 updated replicas are available...
deployment "nginx-deployment" successfully rolled out
```
>>>
Context after:
and the exit status from `kubectl rollout` is 0 (success):

----- UNIT 8 -----
Page: concepts/extend-kubernetes/_index.md
Section: Extending Kubernetes > API Extensions > API Access Extensions
Type: paragraph
Context before:
Each of these steps offers extension points.
UNIT TEXT:
<<<
Kubernetes has several built-in authentication methods that it supports. It can also sit behind an authenticating proxy, and it can send a token from an Authorization header to a remote service for verification (a webhook). All of these methods are covered in the [Authentication documentation](/docs/reference/access-authn-authz/authentication/).
>>>

----- UNIT 9 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Node status > Node controller
Type: paragraph
Context before:
The second is keeping the node controller's internal list of nodes up to date with
the cloud provider's list of available machines. When running in a cloud
environment, whenever a node is unhealthy, the node controller asks the cloud
provider if the VM for that node is still available. If not, the node
controller deletes the node from its list of nodes.
UNIT TEXT:
<<<
The third is monitoring the nodes' health. The node controller is
responsible for updating the NodeReady condition of NodeStatus to
ConditionUnknown when a node becomes unreachable (i.e. the node controller stops
receiving heartbeats for some reason, for example due to the node being down), and then later evicting
all the pods from the node (using graceful termination) if the node continues
to be unreachable. (The default timeouts are 40s to start reporting
ConditionUnknown and 5m after that to start evicting pods.) The node controller
checks the state of each node every `--node-monitor-period` seconds.
>>>

----- UNIT 10 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods > Forced Pod termination
Type: paragraph
UNIT TEXT:
<<<
Caution:
Forced deletions can be potentially disruptive for some workloads and their Pods.
>>>
Context after:
By default, all deletes are graceful within 30 seconds. The `kubectl delete` command supports
the `--grace-period=<seconds>` option which allows you to override the default and specify your
own value.

----- UNIT 11 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Create a Pod with a Seccomp profile for syscall auditing
Type: paragraph
Context before:
```
kubectl expose pod/audit-pod --type NodePort --port 5678
```
UNIT TEXT:
<<<
Check what port the Service has been assigned on the node.
>>>
Context after:
```
kubectl get svc/audit-pod
```

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods > Garbage collection of failed Pods
Type: paragraph
Context before:
For failed Pods, the API objects remain in the cluster's API until a human or
controller process
explicitly removes them.
UNIT TEXT:
<<<
The control plane cleans up terminated Pods (with a phase of `Succeeded` or
`Failed`), when the number of Pods exceeds the configured threshold
(determined by `terminated-pod-gc-threshold` in the kube-controller-manager).
This avoids a resource leak as Pods are created and terminated over time.
>>>

----- UNIT 14 -----
Page: tasks/administer-cluster/cpu-management-policies.md
Section: Control CPU Management Policies on the Node > CPU Management Policies > Static policy
Type: paragraph
Context before:
Note:
The kubelet requires a CPU reservation greater than zero be made
using either `--kube-reserved` and/or `--system-reserved` or `--reserved-cpus` when
the static policy is enabled. This is because zero CPU reservation would allow the shared
pool to become empty.
UNIT TEXT:
<<<
As `Guaranteed` pods whose containers fit the requirements for being statically
assigned are scheduled to the node, CPUs are removed from the shared pool and
placed in the cpuset for the container. CFS quota is not used to bound
the CPU usage of these containers as their usage is bound by the scheduling domain
itself. In others words, the number of CPUs in the container cpuset is equal to the integer
CPU `limit` specified in the pod spec. This static assignment increases CPU
affinity and decreases context switches due to throttling for the CPU-bound
workload.
>>>
Context after:
Consider the containers in the following pod specs:

----- UNIT 15 -----
Page: tasks/run-application/run-single-instance-stateful-application.md
Section: Run a Single-Instance Stateful Application > Accessing the MySQL instance
Type: code_block
Context before:
This command creates a new Pod in the cluster running a MySQL client
and connects it to the server through the Service. If it connects, you
know your stateful MySQL database is up and running.
UNIT TEXT:
<<<
```
Waiting for pod default/mysql-client-274442439-zyp6i to be running, status is Pending, pod ready: false
If you don't see a command prompt, try pressing enter.

mysql>
```
>>>

----- UNIT 16 -----
Page: tasks/run-application/run-replicated-stateful-application.md
Section: Run a Replicated Stateful Application > Sending client traffic
Type: code_block
Context before:
You should get output like this:
UNIT TEXT:
<<<
```
Waiting for pod default/mysql-client to be running, status is Pending, pod ready: false
+---------+
| message |
+---------+
| hello   |
+---------+
pod "mysql-client" deleted
```
>>>
Context after:
To demonstrate that the `mysql-read` Service distributes connections across
servers, you can run `SELECT @@server_id` in a loop:

----- UNIT 17 -----
Page: concepts/scheduling-eviction/pod-overhead.md
Section: Pod Overhead > Verify Pod cgroup limits
Type: code_block
Context before:
In this specific case, the pod cgroup path is `kubepods/podd7f4b509-cf94-4951-9417-d1087c92a5b2`. Verify the Pod level cgroup setting for memory:
UNIT TEXT:
<<<
```bash
# Run this on the node where the Pod is scheduled.
# Also, change the name of the cgroup to match the cgroup allocated for your pod.
 cat /sys/fs/cgroup/memory/kubepods/podd7f4b509-cf94-4951-9417-d1087c92a5b2/memory.limit_in_bytes
```
>>>
Context after:
This is 320 MiB, as expected:

----- UNIT 18 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods
Type: list
Context before:
An example flow:
UNIT TEXT:
<<<
1. You use the `kubectl` tool to manually delete a specific Pod, with the default grace period
   (30 seconds).
1. The Pod in the API server is updated with the time beyond which the Pod is considered "dead"
   along with the grace period.
   If you use `kubectl describe` to check on the Pod you're deleting, that Pod shows up as
   "Terminating".
   On the node where the Pod is running: as soon as the kubelet sees that a Pod has been marked
   as terminating (a graceful shutdown duration has been set), the kubelet begins the local Pod
   shutdown process.
   1. If one of the Pod's containers has defined a `preStop`
      [hook](/docs/concepts/containers/container-lifecycle-hooks/#hook-details), the kubelet
      runs that hook inside of the container. If the `preStop` hook is still running after the
      grace period expires, the kubelet requests a small, one-off grace period extension of 2
      seconds.
      Note:
      If the `preStop` hook needs longer to complete than the default grace period allows,
      you must modify `terminationGracePeriodSeconds` to suit this.

   1. The kubelet triggers the container runtime to send a TERM signal to process 1 inside each
      container.
      Note:
      The containers in the Pod receive the TERM signal at different times and in an arbitrary
      order. If the order of shutdowns matters, consider using a `preStop` hook to synchronize.

1. At the same time as the kubelet is starting graceful shutdown, the control plane removes that
   shutting-down Pod from Endpoints (and, if enabled, EndpointSlice) objects where these represent
   a Service with a configured
   selector.
   ReplicaSets and other workload resources
   no longer treat the shutting-down Pod as a valid, in-service replica. Pods that shut down slowly
   cannot continue to serve traffic as load balancers (like the service proxy) remove the Pod from
   the list of endpoints as soon as the termination grace period _begins_.
1. When the grace period expires, the kubelet triggers forcible shutdown. The container runtime sends
   `SIGKILL` to any processes still running in any container in the Pod.
   The kubelet also cleans up a hidden `pause` container if that container runtime uses one.
1. The kubelet triggers forcible removal of Pod object from the API server, by setting grace period
   to 0 (immediate deletion).
1. The API server deletes the Pod's API object, which is then no longer visible from any client.
>>>

----- UNIT 19 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods > Garbage collection of failed Pods
Type: paragraph
UNIT TEXT:
<<<
For failed Pods, the API objects remain in the cluster's API until a human or
controller process
explicitly removes them.
>>>
Context after:
The control plane cleans up terminated Pods (with a phase of `Succeeded` or
`Failed`), when the number of Pods exceeds the configured threshold
(determined by `terminated-pod-gc-threshold` in the kube-controller-manager).
This avoids a resource leak as Pods are created and terminated over time.

----- UNIT 20 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: code_block
Context before:
Here, three pods are created, but none is running yet, perhaps because the image is being pulled.
A little later, the same command may show:
UNIT TEXT:
<<<
```shell
Pods Status:    3 Running / 0 Waiting / 0 Succeeded / 0 Failed
```
>>>
Context after:
To list all the pods that belong to the ReplicationController in a machine readable form, you can use a command like this:

Now answer with 20 JSON lines, n = 1..20.