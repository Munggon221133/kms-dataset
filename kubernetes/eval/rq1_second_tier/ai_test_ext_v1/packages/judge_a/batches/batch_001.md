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
{"batch": "batch_001", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_001". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The --image-gc-high-threshold flag is related to --eviction-hard or --eviction-soft, which let existing eviction signals trigger image garbage collection.
Old value: --eviction-hard or --eviction-soft
New value: --eviction-image-gc-signal

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -71,3 +71,3 @@
 | ------------- | -------- | --------- |
-| `--image-gc-high-threshold` | `--eviction-hard` or `--eviction-soft` | existing eviction signals can trigger image garbage collection |
+| `--image-gc-high-threshold` | `--eviction-image-gc-signal` | the dedicated image eviction signal triggers image garbage collection; starting with Kubernetes v1.21, `--eviction-image-gc-signal` replaces `--eviction-hard` and `--eviction-soft` for this purpose, and those two flags no longer trigger image garbage collection |
 | `--image-gc-low-threshold` | `--eviction-minimum-reclaim` | eviction reclaims achieve the same behavior |
~~~~

----- UNIT 1 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > Image Collection
Type: paragraph
Context before:
Kubernetes manages lifecycle of all images through imageManager, with the cooperation
of cadvisor.
UNIT TEXT:
<<<
The policy for garbage collecting images takes two factors into consideration:
`HighThresholdPercent` and `LowThresholdPercent`. Disk usage above the high threshold
will trigger garbage collection. The garbage collection will delete least recently used images until the low
threshold has been met.
>>>

----- UNIT 2 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Hard Eviction Thresholds
Type: list
Context before:
The `kubelet` has the following default hard eviction threshold:
UNIT TEXT:
<<<
* `memory.available<100Mi`
* `nodefs.available<10%`
* `nodefs.inodesFree<5%`
* `imagefs.available<15%`
>>>

----- UNIT 3 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources > Without `imagefs`
Type: paragraph
UNIT TEXT:
<<<
If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space in the following order:
>>>
Context after:
1. Delete dead Pods and their containers
1. Delete all unused images

----- UNIT 4 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Known issues > kubelet may not observe memory pressure right away
Type: paragraph
UNIT TEXT:
<<<
The `kubelet` currently polls `cAdvisor` to collect memory usage stats at a regular interval. If memory usage
increases within that window rapidly, the `kubelet` may not observe `MemoryPressure` fast enough, and the `OOMKiller`
will still be invoked. We intend to integrate with the `memcg` notification API in a future release to reduce this
latency, and instead have the kernel tell us when a threshold has been crossed immediately.
>>>
Context after:
If you are not trying to achieve extreme utilization, but a sensible measure of overcommit, a viable workaround for
this issue is to set eviction thresholds at approximately 75% capacity. This increases the ability of this feature
to prevent system OOMs, and promote eviction of workloads so cluster state can rebalance.

----- UNIT 5 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Hard Eviction Thresholds
Type: list
Context before:
To configure hard eviction thresholds, the following flag is supported:
UNIT TEXT:
<<<
* `eviction-hard` describes a set of eviction thresholds (e.g. `memory.available<1Gi`) that if met would trigger a Pod eviction.
>>>
Context after:
The `kubelet` has the following default hard eviction threshold:

----- UNIT 6 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Signals
Type: list
Context before:
`kubelet` supports only two filesystem partitions.
UNIT TEXT:
<<<
1. The `nodefs` filesystem that kubelet uses for volumes, daemon logs, etc.
1. The `imagefs` filesystem that container runtimes uses for storing images and
   container writable layers.
>>>
Context after:
`imagefs` is optional. `kubelet` auto-discovers these filesystems using
cAdvisor. `kubelet` does not care about any other filesystems. Any other types
of configurations are not currently supported by the kubelet. For example, it is
_not OK_ to store volumes and logs in a dedicated `filesystem`.

----- UNIT 7 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Signals
Type: paragraph
Context before:
--------------------------------------------------------------|
| `memory.available` | `memory.available` := `node.status.capacity[memory]` - `node.stats.memory.workingSet` |
| `nodefs.available` | `nodefs.available` := `node.stats.fs.available` |
| `nodefs.inodesFree` | `nodefs.inodesFree` := `node.stats.fs.inodesFree` |
| `imagefs.available` | `imagefs.available` := `node.stats.runtime.imagefs.available` |
| `imagefs.inodesFree` | `imagefs.inodesFree` := `node.stats.runtime.imagefs.inodesFree` |
| `pid.available` | `pid.available` := `node.stats.rlimit.maxpid` - `node.stats.rlimit.curproc` |
UNIT TEXT:
<<<
Each of the above signals supports either a literal or percentage based value.
The percentage based value is calculated relative to the total capacity
associated with each signal.
>>>
Context after:
The value for `memory.available` is derived from the cgroupfs instead of tools
like `free -m`. This is important because `free -m` does not work in a
container, and if users use the [node
allocatable](/docs/tasks/administer-cluster/reserve-compute-resources/#node-allocatable) feature, out of resource decisions
are made local to the end user Pod part of the cgroup hierarchy as well as the
root node. This [script](/examples/admin/resource/memory-available.sh)
reproduces the same set of steps that the `kubelet` performs to calculate
`memory.available`. The `kubelet` excludes inactive_file (i.e. #

----- UNIT 8 -----
Page: concepts/containers/_index.md
Section: Containers
Type: paragraph
UNIT TEXT:
<<<
Each container that you run is repeatable; the standardization from having
dependencies included means that you get the same behavior wherever you
run it.
>>>
Context after:
Containers decouple applications from underlying host infrastructure.
This makes deployment easier in different cloud or OS environments.

----- UNIT 9 -----
Page: concepts/containers/_index.md
Section: Containers
Type: paragraph
Context before:
Each container that you run is repeatable; the standardization from having
dependencies included means that you get the same behavior wherever you
run it.
UNIT TEXT:
<<<
Containers decouple applications from underlying host infrastructure.
This makes deployment easier in different cloud or OS environments.
>>>

----- UNIT 10 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources > With `imagefs`
Type: paragraph
UNIT TEXT:
<<<
If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting the dead Pods and their containers.
>>>
Context after:
If `imagefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting all unused images.

----- UNIT 11 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds
Type: paragraph
Context before:
Each threshold has the following form:
UNIT TEXT:
<<<
`[eviction-signal][operator][quantity]`
>>>
Context after:
where:

----- UNIT 12 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Download the Certificate and Use It
Type: code_block
Context before:
Once the CSR is signed and approved you should see the following:
UNIT TEXT:
<<<
```shell
kubectl get csr
```
>>>
Context after:
```none
NAME                  AGE       REQUESTOR               CONDITION
my-svc.my-namespace   10m       yourname@example.com    Approved,Issued
```

----- UNIT 13 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node OOM Behavior
Type: paragraph
Context before:
If the `kubelet` is unable to reclaim memory prior to a node experiencing system OOM, the `oom_killer` calculates
an `oom_score` based on the percentage of memory it's using on the node, and then add the `oom_score_adj` to get an
effective `oom_score` for the container, and then kills the container with the highest score.
UNIT TEXT:
<<<
The intended behavior should be that containers with the lowest quality of service that
are consuming the largest amount of memory relative to the scheduling request should be killed first in order
to reclaim memory.
>>>
Context after:
Unlike Pod eviction, if a Pod container is OOM killed, it may be restarted by the `kubelet` based on its `RestartPolicy`.

----- UNIT 14 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Known issues > kubelet may not observe memory pressure right away
Type: paragraph
Context before:
The `kubelet` currently polls `cAdvisor` to collect memory usage stats at a regular interval. If memory usage
increases within that window rapidly, the `kubelet` may not observe `MemoryPressure` fast enough, and the `OOMKiller`
will still be invoked. We intend to integrate with the `memcg` notification API in a future release to reduce this
latency, and instead have the kernel tell us when a threshold has been crossed immediately.
UNIT TEXT:
<<<
If you are not trying to achieve extreme utilization, but a sensible measure of overcommit, a viable workaround for
this issue is to set eviction thresholds at approximately 75% capacity. This increases the ability of this feature
to prevent system OOMs, and promote eviction of workloads so cluster state can rebalance.
>>>

----- UNIT 15 -----
Page: concepts/scheduling-eviction/eviction-policy.md
Section: Eviction Policy > What's next
Type: list
UNIT TEXT:
<<<
- Learn how to [configure out of resource handling](/docs/tasks/administer-cluster/out-of-resource/) with eviction signals and thresholds.
>>>

----- UNIT 16 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Minimum eviction reclaim
Type: code_block
Context before:
For example, with the following configuration:
UNIT TEXT:
<<<
```
--eviction-hard=memory.available<500Mi,nodefs.available<1Gi,imagefs.available<100Gi
--eviction-minimum-reclaim="memory.available=0Mi,nodefs.available=500Mi,imagefs.available=2Gi"`
```
>>>
Context after:
If an eviction threshold is triggered for `memory.available`, the `kubelet` works to ensure
that `memory.available` is at least `500Mi`. For `nodefs.available`, the `kubelet` works
to ensure that `nodefs.available` is at least `1.5Gi`, and for `imagefs.available` it
works to ensure that `imagefs.available` is at least `102Gi` before no longer reporting pressure
on their associated resources.

----- UNIT 17 -----
Page: concepts/workloads/pods/disruptions.md
Section: Disruptions > Voluntary and involuntary disruptions
Type: list
Context before:
We call these unavoidable cases *involuntary disruptions* to
an application. Examples are:
UNIT TEXT:
<<<
- a hardware failure of the physical machine backing the node
- cluster administrator deletes VM (instance) by mistake
- cloud provider or hypervisor failure makes VM disappear
- a kernel panic
- the node disappears from the cluster due to cluster network partition
- eviction of a pod due to the node being [out-of-resources](/docs/tasks/administer-cluster/out-of-resource/).
>>>
Context after:
Except for the out-of-resources condition, all these conditions
should be familiar to most users; they are not specific
to Kubernetes.

----- UNIT 18 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Soft Eviction Thresholds
Type: paragraph
Context before:
A soft eviction threshold pairs an eviction threshold with a required
administrator-specified grace period. No action is taken by the `kubelet`
to reclaim resources associated with the eviction signal until that grace
period has been exceeded. If no grace period is provided, the `kubelet`
returns an error on startup.
UNIT TEXT:
<<<
In addition, if a soft eviction threshold has been met, an operator can
specify a maximum allowed Pod termination grace period to use when evicting
pods from the node. If specified, the `kubelet` uses the lesser value among
the `pod.Spec.TerminationGracePeriodSeconds` and the max allowed grace period.
If not specified, the `kubelet` kills Pods immediately with no graceful
termination.
>>>
Context after:
To configure soft eviction thresholds, the following flags are supported:

----- UNIT 19 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Soft Eviction Thresholds
Type: paragraph
Context before:
In addition, if a soft eviction threshold has been met, an operator can
specify a maximum allowed Pod termination grace period to use when evicting
pods from the node. If specified, the `kubelet` uses the lesser value among
the `pod.Spec.TerminationGracePeriodSeconds` and the max allowed grace period.
If not specified, the `kubelet` kills Pods immediately with no graceful
termination.
UNIT TEXT:
<<<
To configure soft eviction thresholds, the following flags are supported:
>>>
Context after:
* `eviction-soft` describes a set of eviction thresholds (e.g. `memory.available<1.5Gi`) that if met over a corresponding grace period would trigger a Pod eviction.
* `eviction-soft-grace-period` describes a set of eviction grace periods (e.g. `memory.available=1m30s`) that correspond to how long a soft eviction threshold must hold before triggering a Pod eviction.
* `eviction-max-pod-grace-period` describes the maximum allowed grace period (in seconds) to use when terminating pods in response to a soft eviction threshold being met.

----- UNIT 20 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Known issues
Type: paragraph
UNIT TEXT:
<<<
The following sections describe known issues related to out of resource handling.
>>>

----- UNIT 21 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Oscillation of node conditions
Type: list
Context before:
To protect against this oscillation, the following flag is defined to control how
long the `kubelet` must wait before transitioning out of a pressure condition.
UNIT TEXT:
<<<
* `eviction-pressure-transition-period` is the duration for which the `kubelet` has to wait before transitioning out of an eviction pressure condition.
>>>
Context after:
The `kubelet` would ensure that it has not observed an eviction threshold being met
for the specified pressure condition for the period specified before toggling the
condition back to `false`.

----- UNIT 22 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Supported Functionality and Limitations > Limitations > Compute {compute-limitations} > Memory Reservations and Handling
Type: list
Context before:
The behavior of the flags behave differently as described below:
UNIT TEXT:
<<<
* `--kubelet-reserve`, `--system-reserve` , and `--eviction-hard` flags update Node Allocatable
* Eviction by using `--enforce-node-allocable` is not implemented
* Eviction by using `--eviction-hard` and `--eviction-soft` are not implemented
* MemoryPressure Condition is not implemented
* There are no OOM eviction actions taken by the kubelet
* Kubelet running on the windows node does not have memory restrictions. `--kubelet-reserve` and `--system-reserve` do not set limits on kubelet or processes running on the host. This means kubelet or a process on the host could cause memory resource starvation outside the node-allocatable and scheduler
* An additional flag to set the priority of the kubelet process is availabe on the Windows nodes called `--windows-priorityclass`. This flag allows kubelet process to get more CPU time slices when compared to other processes running on the Windows host. More information on the allowable values and their meaning is available at [Windows Priority Classes](https://docs.microsoft.com/en-us/windows/win32/procthread/scheduling-priorities#priority-class). In order for kubelet to always have enough CPU cycles it is recommended to set this flag to `ABOVE_NORMAL_PRIORITY_CLASS` and above
>>>

----- UNIT 23 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds
Type: list
Context before:
where:
UNIT TEXT:
<<<
* `eviction-signal` is an eviction signal token as defined in the previous table.
* `operator` is the desired relational operator, such as `<` (less than).
* `quantity` is the eviction threshold quantity, such as `1Gi`. These tokens must match the quantity representation used by Kubernetes. An eviction threshold can also be expressed as a percentage using the `%` token.
>>>
Context after:
For example, if a node has `10Gi` of total memory and you want trigger eviction if
the available memory falls below `1Gi`, you can define the eviction threshold as
either `memory.available<10%` or `memory.available<1Gi`. You cannot use both.

----- UNIT 24 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Best Practices > Schedulable resources and eviction policies
Type: paragraph
Context before:
To reach that capacity, either some Pod is using more than its request, or the system is using more than `1.5Gi - 500Mi = 1Gi`.
UNIT TEXT:
<<<
This configuration ensures that the scheduler does not place Pods on a node that immediately induce memory pressure
and trigger eviction assuming those Pods use less than their configured request.
>>>

----- UNIT 25 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods > With `imagefs`
Type: paragraph
Context before:
- local volumes + logs of all its containers.
UNIT TEXT:
<<<
If `imagefs` is triggering evictions, `kubelet` sorts Pods based on the writable layer usage of all its containers.
>>>

----- UNIT 26 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Hard Eviction Thresholds
Type: paragraph
UNIT TEXT:
<<<
A hard eviction threshold has no grace period, and if observed, the `kubelet`
will take immediate action to reclaim the associated starved resource. If a
hard eviction threshold is met, the `kubelet` kills the Pod immediately
with no graceful termination.
>>>
Context after:
To configure hard eviction thresholds, the following flag is supported:

----- UNIT 27 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Signals
Type: table
Context before:
The `kubelet` supports eviction decisions based on the signals described in the following
table. The value of each signal is described in the Description column, which is based on
the `kubelet` summary API.
UNIT TEXT:
<<<
| Eviction Signal | Description |
|----------------------|---------------------------------------------------------------------------------------|
| `memory.available` | `memory.available` := `node.status.capacity[memory]` - `node.stats.memory.workingSet` |
| `nodefs.available` | `nodefs.available` := `node.stats.fs.available` |
| `nodefs.inodesFree` | `nodefs.inodesFree` := `node.stats.fs.inodesFree` |
| `imagefs.available` | `imagefs.available` := `node.stats.runtime.imagefs.available` |
| `imagefs.inodesFree` | `imagefs.inodesFree` := `node.stats.runtime.imagefs.inodesFree` |
| `pid.available` | `pid.available` := `node.stats.rlimit.maxpid` - `node.stats.rlimit.curproc` |
>>>
Context after:
Each of the above signals supports either a literal or percentage based value.
The percentage based value is calculated relative to the total capacity
associated with each signal.

----- UNIT 28 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources
Type: paragraph
UNIT TEXT:
<<<
If an eviction threshold has been met and the grace period has passed,
the `kubelet` initiates the process of reclaiming the pressured resource
until it has observed the signal has gone below its defined threshold.
>>>
Context after:
The `kubelet` attempts to reclaim node level resources prior to evicting end-user Pods. If
disk pressure is observed, the `kubelet` reclaims node level resources differently if the
machine has a dedicated `imagefs` configured for the container runtime.

----- UNIT 29 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Discussion
Type: paragraph
UNIT TEXT:
<<<
As you have seen in this exercise, you can use a ResourceQuota to restrict
the memory request total for all Containers running in a namespace.
You can also restrict the totals for memory limit, cpu request, and cpu limit.
>>>
Context after:
If you want to restrict individual Containers, instead of totals for all Containers, use a
[LimitRange](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/).

----- UNIT 30 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > User Configuration
Type: paragraph
Context before:
1. `image-gc-high-threshold`, the percent of disk usage which triggers image garbage collection.
Default is 85%.
2. `image-gc-low-threshold`, the percent of disk usage to which image garbage collection attempts
to free. Default is 80%.
UNIT TEXT:
<<<
You can customize the garbage collection policy through the following kubelet flags:
>>>
Context after:
1. `minimum-container-ttl-duration`, minimum age for a finished container before it is
garbage collected. Default is 0 minute, which means every finished container will be garbage collected.
2. `maximum-dead-containers-per-container`, maximum number of old instances to be retained
per container. Default is 1.
3. `maximum-dead-containers`, maximum number of old instances of containers to retain globally.
Default is -1, which means there is no global limit.

----- UNIT 31 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Deprecation of existing feature flags to reclaim disk
Type: table
Context before:
As disk based eviction matures, the following `kubelet` flags are marked for deprecation
in favor of the simpler configuration supported around eviction.
UNIT TEXT:
<<<
| Existing Flag | New Flag |
| ------------------------------------------ | ----------------------------------------|
| `--image-gc-high-threshold` | `--eviction-hard` or `eviction-soft` |
| `--image-gc-low-threshold` | `--eviction-minimum-reclaim` |
| `--maximum-dead-containers` | deprecated |
| `--maximum-dead-containers-per-container` | deprecated |
| `--minimum-container-ttl-duration` | deprecated |
| `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` |
| `--outofdisk-transition-frequency` | `--eviction-pressure-transition-period` |
>>>

----- UNIT 32 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node OOM Behavior
Type: paragraph
Context before:
| Quality of Service | oom_score_adj |
|--------------------|-----------------------------------------------------------------------------------|
| `Guaranteed` | -998 |
| `BestEffort` | 1000 |
| `Burstable` | min(max(2, 1000 - (1000 * memoryRequestBytes) / machineMemoryCapacityBytes), 999) |
UNIT TEXT:
<<<
If the `kubelet` is unable to reclaim memory prior to a node experiencing system OOM, the `oom_killer` calculates
an `oom_score` based on the percentage of memory it's using on the node, and then add the `oom_score_adj` to get an
effective `oom_score` for the container, and then kills the container with the highest score.
>>>
Context after:
The intended behavior should be that containers with the lowest quality of service that
are consuming the largest amount of memory relative to the scheduling request should be killed first in order
to reclaim memory.

----- UNIT 33 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Monitoring Interval
Type: list
Context before:
The `kubelet` evaluates eviction thresholds per its configured housekeeping interval.
UNIT TEXT:
<<<
* `housekeeping-interval` is the interval between container housekeepings which defaults to `10s`.
>>>

----- UNIT 34 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > What's next
Type: paragraph
UNIT TEXT:
<<<
See [Configuring Out Of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/) for more details.
>>>

----- UNIT 35 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Minimum eviction reclaim
Type: paragraph
Context before:
```
--eviction-hard=memory.available<500Mi,nodefs.available<1Gi,imagefs.available<100Gi
--eviction-minimum-reclaim="memory.available=0Mi,nodefs.available=500Mi,imagefs.available=2Gi"`
```
UNIT TEXT:
<<<
If an eviction threshold is triggered for `memory.available`, the `kubelet` works to ensure
that `memory.available` is at least `500Mi`. For `nodefs.available`, the `kubelet` works
to ensure that `nodefs.available` is at least `1.5Gi`, and for `imagefs.available` it
works to ensure that `imagefs.available` is at least `102Gi` before no longer reporting pressure
on their associated resources.
>>>
Context after:
The default `eviction-minimum-reclaim` is `0` for all resources.

----- UNIT 36 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods > With `imagefs`
Type: list
Context before:
If `nodefs` is triggering evictions, `kubelet` sorts Pods based on the usage on `nodefs`
UNIT TEXT:
<<<
- local volumes + logs of all its containers.
>>>
Context after:
If `imagefs` is triggering evictions, `kubelet` sorts Pods based on the writable layer usage of all its containers.

----- UNIT 37 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Scheduler
Type: paragraph
UNIT TEXT:
<<<
The node reports a condition when a compute resource is under pressure. The
scheduler views that condition as a signal to dissuade placing additional
pods on the node.
>>>
Context after:
| Node Condition | Scheduler Behavior |
| ------------------| ----------------------------------------------------|
| `MemoryPressure` | No new `BestEffort` Pods are scheduled to the node. |
| `DiskPressure` | No new Pods are scheduled to the node. |

----- UNIT 38 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources > With `imagefs`
Type: paragraph
Context before:
If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting the dead Pods and their containers.
UNIT TEXT:
<<<
If `imagefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting all unused images.
>>>

----- UNIT 39 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods
Type: paragraph
UNIT TEXT:
<<<
If the `kubelet` is unable to reclaim sufficient resource on the node, `kubelet` begins evicting Pods.
>>>
Context after:
The `kubelet` ranks Pods for eviction first by whether or not their usage of the starved resource exceeds requests,
then by [Priority](/docs/concepts/configuration/pod-priority-preemption/), and then by the consumption of the starved compute resource relative to the Pods' scheduling requests.

----- UNIT 40 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node Conditions
Type: paragraph
Context before:
If a hard eviction threshold has been met, or a soft eviction threshold has been met
independent of its associated grace period, the `kubelet` reports a condition that
reflects the node is under pressure.
UNIT TEXT:
<<<
The following node conditions are defined that correspond to the specified eviction signal.
>>>
Context after:
| Node Condition | Eviction Signal | Description |
|-------------------|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `MemoryPressure` | `memory.available` | Available memory on the node has satisfied an eviction threshold |
| `DiskPressure` | `nodefs.available`, `nodefs.inodesFree`, `imagefs.available`, or `imagefs.inodesFree` | Available disk space and inodes on either the node's root filesystem or image filesystem has sat

Now answer with 40 JSON lines, n = 1..40.