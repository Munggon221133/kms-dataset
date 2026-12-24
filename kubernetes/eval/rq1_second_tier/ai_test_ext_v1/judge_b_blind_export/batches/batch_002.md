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
{"batch": "batch_002", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_002". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Minimum eviction reclaim
Type: paragraph
Context before:
In certain scenarios, eviction of Pods could result in reclamation of small amount of resources. This can result in
`kubelet` hitting eviction thresholds in repeated successions. In addition to that, eviction of resources like `disk`, is time consuming.
UNIT TEXT:
<<<
To mitigate these issues, `kubelet` can have a per-resource `minimum-reclaim`. Whenever `kubelet` observes
resource pressure, `kubelet` attempts to reclaim at least `minimum-reclaim` amount of resource below
the configured eviction threshold.
>>>
Context after:
For example, with the following configuration:

----- UNIT 2 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > Deprecation
Type: paragraph
UNIT TEXT:
<<<
Some kubelet Garbage Collection features in this doc will be replaced by kubelet eviction in the future.
>>>
Context after:
Including:

----- UNIT 3 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds
Type: paragraph
UNIT TEXT:
<<<
The `kubelet` supports the ability to specify eviction thresholds that trigger the `kubelet` to reclaim resources.
>>>
Context after:
Each threshold has the following form:

----- UNIT 4 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > Container Collection
Type: paragraph
Context before:
y mentioned flags. The oldest containers will generally be removed first. `MaxPerPodContainer` and `MaxContainer` may potentially conflict with each other in situations where retaining the maximum number of containers per pod (`MaxPerPodContainer`) would go outside the allowable range of global dead containers (`MaxContainers`). `MaxPerPodContainer` would be adjusted in this situation: A worst case scenario would be to downgrade `MaxPerPodContainer` to 1 and evict the oldest containers. Additionally, containers owned by pods that have been deleted are removed once they are older than `MinAge`.
UNIT TEXT:
<<<
Containers that are not managed by kubelet are not subject to container garbage collection.
>>>

----- UNIT 5 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > User Configuration
Type: list
Context before:
You can customize the garbage collection policy through the following kubelet flags:
UNIT TEXT:
<<<
1. `minimum-container-ttl-duration`, minimum age for a finished container before it is
garbage collected. Default is 0 minute, which means every finished container will be garbage collected.
2. `maximum-dead-containers-per-container`, maximum number of old instances to be retained
per container. Default is 1.
3. `maximum-dead-containers`, maximum number of old instances of containers to retain globally.
Default is -1, which means there is no global limit.
>>>
Context after:
Containers can potentially be garbage collected before their usefulness has expired. These containers
can contain logs and other data that can be useful for troubleshooting. A sufficiently large value for
`maximum-dead-containers-per-container` is highly recommended to allow at least 1 dead container to be
retained per expected container. A larger value for `maximum-dead-containers` is also recommended for a
similar reason.
See [this issue](https://github.com/kubernetes/kubernetes/issues/13287) for more details.

----- UNIT 6 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds
Type: paragraph
Context before:
`[eviction-signal][operator][quantity]`
UNIT TEXT:
<<<
where:
>>>
Context after:
* `eviction-signal` is an eviction signal token as defined in the previous table.
* `operator` is the desired relational operator, such as `<` (less than).
* `quantity` is the eviction threshold quantity, such as `1Gi`. These tokens must match the quantity representation used by Kubernetes. An eviction threshold can also be expressed as a percentage using the `%` token.

----- UNIT 7 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > Image Collection
Type: paragraph
UNIT TEXT:
<<<
Kubernetes manages lifecycle of all images through imageManager, with the cooperation
of cadvisor.
>>>
Context after:
The policy for garbage collecting images takes two factors into consideration:
`HighThresholdPercent` and `LowThresholdPercent`. Disk usage above the high threshold
will trigger garbage collection. The garbage collection will delete least recently used images until the low
threshold has been met.

----- UNIT 8 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Best Practices
Type: paragraph
UNIT TEXT:
<<<
The following sections describe best practices for out of resource handling.
>>>

----- UNIT 9 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images
Type: paragraph
Context before:
Garbage collection is a helpful function of kubelet that will clean up unused [images](/docs/concepts/containers/#container-images) and unused [containers](/docs/concepts/containers/). Kubelet will perform garbage collection for containers every minute and garbage collection for images every five minutes.
UNIT TEXT:
<<<
External garbage collection tools are not recommended as these tools can potentially break the behavior of kubelet by removing containers expected to exist.
>>>

----- UNIT 10 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Oscillation of node conditions
Type: paragraph
Context before:
If a node is oscillating above and below a soft eviction threshold, but not exceeding
its associated grace period, it would cause the corresponding node condition to
constantly oscillate between true and false, and could cause poor scheduling decisions
as a consequence.
UNIT TEXT:
<<<
To protect against this oscillation, the following flag is defined to control how
long the `kubelet` must wait before transitioning out of a pressure condition.
>>>
Context after:
* `eviction-pressure-transition-period` is the duration for which the `kubelet` has to wait before transitioning out of an eviction pressure condition.

----- UNIT 11 -----
Page: concepts/policy/pid-limiting.md
Section: Process ID Limits And Reservations > What's next
Type: list
UNIT TEXT:
<<<
- Refer to the [PID Limiting enhancement document](https://github.com/kubernetes/enhancements/blob/097b4d8276bc9564e56adf72505d43ce9bc5e9e8/keps/sig-node/20190129-pid-limiting.md) for more information.
- For historical context, read [Process ID Limiting for Stability Improvements in Kubernetes 1.14](/blog/2019/04/15/process-id-limiting-for-stability-improvements-in-kubernetes-1.14/).
- Read [Managing Resources for Containers](/docs/concepts/configuration/manage-resources-containers/).
- Learn how to [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource).
>>>

----- UNIT 12 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Deprecation of existing feature flags to reclaim disk
Type: paragraph
UNIT TEXT:
<<<
`kubelet` has been freeing up disk space on demand to keep the node stable.
>>>
Context after:
As disk based eviction matures, the following `kubelet` flags are marked for deprecation
in favor of the simpler configuration supported around eviction.

----- UNIT 13 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Oscillation of node conditions
Type: paragraph
UNIT TEXT:
<<<
If a node is oscillating above and below a soft eviction threshold, but not exceeding
its associated grace period, it would cause the corresponding node condition to
constantly oscillate between true and false, and could cause poor scheduling decisions
as a consequence.
>>>
Context after:
To protect against this oscillation, the following flag is defined to control how
long the `kubelet` must wait before transitioning out of a pressure condition.

----- UNIT 14 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > Deprecation
Type: paragraph
Context before:
Some kubelet Garbage Collection features in this doc will be replaced by kubelet eviction in the future.
UNIT TEXT:
<<<
Including:
>>>
Context after:
| Existing Flag | New Flag | Rationale |
| ------------- | -------- | --------- |
| `--image-gc-high-threshold` | `--eviction-hard` or `--eviction-soft` | existing eviction signals can trigger image garbage collection |
| `--image-gc-low-threshold` | `--eviction-minimum-reclaim` | eviction reclaims achieve the same behavior |
| `--maximum-dead-containers` | | deprecated once old logs are stored outside of container's context |
| `--maximum-dead-containers-per-container` | | deprecated once old logs are stored outside of container's context |
| `--minimum-container-ttl-duration` | | deprecated 

----- UNIT 15 -----
Page: tasks/service-catalog/install-service-catalog-using-sc.md
Section: Install Service Catalog using SC > Install Service Catalog in your Kubernetes cluster
Type: paragraph
Context before:
```shell
sc check
```
UNIT TEXT:
<<<
If the check is successful, it should return:
>>>
Context after:
```
Dependency check passed. You are good to go.
```

----- UNIT 16 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node OOM Behavior
Type: paragraph
Context before:
The intended behavior should be that containers with the lowest quality of service that
are consuming the largest amount of memory relative to the scheduling request should be killed first in order
to reclaim memory.
UNIT TEXT:
<<<
Unlike Pod eviction, if a Pod container is OOM killed, it may be restarted by the `kubelet` based on its `RestartPolicy`.
>>>

----- UNIT 17 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node OOM Behavior
Type: paragraph
Context before:
If the node experiences a system OOM (out of memory) event prior to the `kubelet` being able to reclaim memory,
the node depends on the [oom_killer](https://lwn.net/Articles/391222/) to respond.
UNIT TEXT:
<<<
The `kubelet` sets a `oom_score_adj` value for each container based on the quality of service for the Pod.
>>>
Context after:
| Quality of Service | oom_score_adj |
|--------------------|-----------------------------------------------------------------------------------|
| `Guaranteed` | -998 |
| `BestEffort` | 1000 |
| `Burstable` | min(max(2, 1000 - (1000 * memoryRequestBytes) / machineMemoryCapacityBytes), 999) |

----- UNIT 18 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node Conditions
Type: paragraph
Context before:
gnal | Description |
|-------------------|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `MemoryPressure` | `memory.available` | Available memory on the node has satisfied an eviction threshold |
| `DiskPressure` | `nodefs.available`, `nodefs.inodesFree`, `imagefs.available`, or `imagefs.inodesFree` | Available disk space and inodes on either the node's root filesystem or image filesystem has satisfied an eviction threshold |
UNIT TEXT:
<<<
The `kubelet` continues to report node status updates at the frequency specified by
`--node-status-update-frequency` which defaults to `10s`.
>>>

----- UNIT 19 -----
Page: tasks/manage-daemon/update-daemon-set.md
Section: Perform a Rolling Update on a DaemonSet > Troubleshooting > DaemonSet rolling update is stuck > Some nodes run out of resources
Type: paragraph
UNIT TEXT:
<<<
The rollout is stuck because new DaemonSet pods can't be scheduled on at least one
node. This is possible when the node is
[running out of resources](/docs/tasks/administer-cluster/out-of-resource/).
>>>
Context after:
When this happens, find the nodes that don't have the DaemonSet pods scheduled on
by comparing the output of `kubectl get nodes` and the output of:

----- UNIT 20 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Soft Eviction Thresholds
Type: list
Context before:
To configure soft eviction thresholds, the following flags are supported:
UNIT TEXT:
<<<
* `eviction-soft` describes a set of eviction thresholds (e.g. `memory.available<1.5Gi`) that if met over a corresponding grace period would trigger a Pod eviction.
* `eviction-soft-grace-period` describes a set of eviction grace periods (e.g. `memory.available=1m30s`) that correspond to how long a soft eviction threshold must hold before triggering a Pod eviction.
* `eviction-max-pod-grace-period` describes the maximum allowed grace period (in seconds) to use when terminating pods in response to a soft eviction threshold being met.
>>>

----- UNIT 21 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a ResourceQuota
Type: paragraph
Context before:
```shell
kubectl get resourcequota mem-cpu-demo --namespace=quota-mem-cpu-example --output=yaml
```
UNIT TEXT:
<<<
The ResourceQuota places these requirements on the quota-mem-cpu-example namespace:
>>>
Context after:
* Every Container must have a memory request, memory limit, cpu request, and cpu limit.
* The memory request total for all Containers must not exceed 1 GiB.
* The memory limit total for all Containers must not exceed 2 GiB.
* The CPU request total for all Containers must not exceed 1 cpu.
* The CPU limit total for all Containers must not exceed 2 cpu.

----- UNIT 22 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods > Without `imagefs`
Type: list
Context before:
If `nodefs` is triggering evictions, `kubelet` sorts Pods based on their total disk usage
UNIT TEXT:
<<<
- local volumes + logs & writable layer of all its containers.
>>>

----- UNIT 23 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Best Practices > Schedulable resources and eviction policies
Type: paragraph
Context before:
Implicit in this configuration is the understanding that "System reserved" should include the amount of memory
covered by the eviction threshold.
UNIT TEXT:
<<<
To reach that capacity, either some Pod is using more than its request, or the system is using more than `1.5Gi - 500Mi = 1Gi`.
>>>
Context after:
This configuration ensures that the scheduler does not place Pods on a node that immediately induce memory pressure
and trigger eviction assuming those Pods use less than their configured request.

----- UNIT 24 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Evicting end-user Pods
Type: paragraph
Context before:
 containers and they are equal. Such pods are guaranteed to never be evicted because of another Pod's resource consumption. If a system daemon (such as `kubelet`, `docker`, and `journald`) is consuming more resources than were reserved via `system-reserved` or `kube-reserved` allocations, and the node only has `Guaranteed` or `Burstable` Pods using less than requests remaining, then the node must choose to evict such a Pod in order to preserve node stability and to limit the impact of the unexpected consumption to other Pods. In this case, it will choose to evict pods of Lowest Priority first.
UNIT TEXT:
<<<
If necessary, `kubelet` evicts Pods one at a time to reclaim disk when `DiskPressure`
is encountered. If the `kubelet` is responding to `inode` starvation, it reclaims
`inodes` by evicting Pods with the lowest quality of service first. If the `kubelet`
is responding to lack of available disk, it ranks Pods within a quality of service
that consumes the largest amount of disk and kills those first.
>>>

----- UNIT 25 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Oscillation of node conditions
Type: paragraph
Context before:
* `eviction-pressure-transition-period` is the duration for which the `kubelet` has to wait before transitioning out of an eviction pressure condition.
UNIT TEXT:
<<<
The `kubelet` would ensure that it has not observed an eviction threshold being met
for the specified pressure condition for the period specified before toggling the
condition back to `false`.
>>>

----- UNIT 26 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
```shell
for p in 0 1 2; do kubectl get pod "web-$p" --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'; echo; done
```
UNIT TEXT:
<<<
```
k8s.gcr.io/nginx-slim:0.8
k8s.gcr.io/nginx-slim:0.8
k8s.gcr.io/nginx-slim:0.8

```
>>>
Context after:
All the Pods in the StatefulSet are now running the previous container image.

----- UNIT 27 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Monitoring Interval
Type: paragraph
UNIT TEXT:
<<<
The `kubelet` evaluates eviction thresholds per its configured housekeeping interval.
>>>
Context after:
* `housekeeping-interval` is the interval between container housekeepings which defaults to `10s`.

----- UNIT 28 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images
Type: paragraph
UNIT TEXT:
<<<
Garbage collection is a helpful function of kubelet that will clean up unused [images](/docs/concepts/containers/#container-images) and unused [containers](/docs/concepts/containers/). Kubelet will perform garbage collection for containers every minute and garbage collection for images every five minutes.
>>>
Context after:
External garbage collection tools are not recommended as these tools can potentially break the behavior of kubelet by removing containers expected to exist.

----- UNIT 29 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Known issues > active_file memory is not considered as available memory
Type: paragraph
Context before:
 the number of bytes of file-backed memory on active LRU list as the `active_file` statistic. The kubelet treats `active_file` memory areas as not reclaimable. For workloads that make intensive use of block-backed local storage, including ephemeral local storage, kernel-level caches of file and block data means that many recently accessed cache pages are likely to be counted as `active_file`. If enough of these kernel block buffers are on the active LRU list, the kubelet is liable to observe this as high resource use and taint the node as experiencing memory pressure - triggering Pod eviction.
UNIT TEXT:
<<<
For more more details, see [https://github.com/kubernetes/kubernetes/issues/43916](https://github.com/kubernetes/kubernetes/issues/43916)
>>>
Context after:
You can work around that behavior by setting the memory limit and memory request the same for containers likely to perform intensive I/O activity. You will need to estimate or measure an optimal memory limit value for that container.

----- UNIT 30 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds
Type: paragraph
Context before:
The `kubelet` supports the ability to specify eviction thresholds that trigger the `kubelet` to reclaim resources.
UNIT TEXT:
<<<
Each threshold has the following form:
>>>
Context after:
`[eviction-signal][operator][quantity]`

----- UNIT 31 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Soft Eviction Thresholds
Type: paragraph
UNIT TEXT:
<<<
A soft eviction threshold pairs an eviction threshold with a required
administrator-specified grace period. No action is taken by the `kubelet`
to reclaim resources associated with the eviction signal until that grace
period has been exceeded. If no grace period is provided, the `kubelet`
returns an error on startup.
>>>
Context after:
In addition, if a soft eviction threshold has been met, an operator can
specify a maximum allowed Pod termination grace period to use when evicting
pods from the node. If specified, the `kubelet` uses the lesser value among
the `pod.Spec.TerminationGracePeriodSeconds` and the max allowed grace period.
If not specified, the `kubelet` kills Pods immediately with no graceful
termination.

----- UNIT 32 -----
Page: concepts/cluster-administration/kubelet-garbage-collection.md
Section: Garbage collection for container images > User Configuration
Type: paragraph
Context before:
1. `minimum-container-ttl-duration`, minimum age for a finished container before it is
garbage collected. Default is 0 minute, which means every finished container will be garbage collected.
2. `maximum-dead-containers-per-container`, maximum number of old instances to be retained
per container. Default is 1.
3. `maximum-dead-containers`, maximum number of old instances of containers to retain globally.
Default is -1, which means there is no global limit.
UNIT TEXT:
<<<
Containers can potentially be garbage collected before their usefulness has expired. These containers
can contain logs and other data that can be useful for troubleshooting. A sufficiently large value for
`maximum-dead-containers-per-container` is highly recommended to allow at least 1 dead container to be
retained per expected container. A larger value for `maximum-dead-containers` is also recommended for a
similar reason.
See [this issue](https://github.com/kubernetes/kubernetes/issues/13287) for more details.
>>>

----- UNIT 33 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Signals
Type: paragraph
Context before:
does not work in a
container, and if users use the [node
allocatable](/docs/tasks/administer-cluster/reserve-compute-resources/#node-allocatable) feature, out of resource decisions
are made local to the end user Pod part of the cgroup hierarchy as well as the
root node. This [script](/examples/admin/resource/memory-available.sh)
reproduces the same set of steps that the `kubelet` performs to calculate
`memory.available`. The `kubelet` excludes inactive_file (i.e. # of bytes of
file-backed memory on inactive LRU list) from its calculation as it assumes that
memory is reclaimable under pressure.
UNIT TEXT:
<<<
`kubelet` supports only two filesystem partitions.
>>>
Context after:
1. The `nodefs` filesystem that kubelet uses for volumes, daemon logs, etc.
1. The `imagefs` filesystem that container runtimes uses for storing images and
   container writable layers.

----- UNIT 34 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > How Daemon Pods are scheduled > Scheduled by default scheduler
Type: paragraph
Context before:
* Inconsistent Pod behavior: Normal Pods waiting to be scheduled are created
   and in `Pending` state, but DaemonSet pods are not created in `Pending`
   state. This is confusing to the user.
 * [Pod preemption](/docs/concepts/configuration/pod-priority-preemption/)
   is handled by default scheduler. When preemption is enabled, the DaemonSet controller
   will make scheduling decisions without considering pod priority and preemption.
UNIT TEXT:
<<<
`ScheduleDaemonSetPods` allows you to schedule DaemonSets using the default
scheduler instead of the DaemonSet controller, by adding the `NodeAffinity` term
to the DaemonSet pods, instead of the `.spec.nodeName` term. The default
scheduler is then used to bind the pod to the target host. If node affinity of
the DaemonSet pod already exists, it is replaced (the original node affinity was taken into account before selecting the target host). The DaemonSet controller only
performs these operations when creating or modifying DaemonSet pods, and no
changes are made to the `spec.template` of the DaemonSet.
>>>
Context after:
```yaml
nodeAffinity:
  requiredDuringSchedulingIgnoredDuringExecution:
    nodeSelectorTerms:
    - matchFields:
      - key: metadata.name
        operator: In
        values:
        - target-host-name
```

----- UNIT 35 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Known issues > active_file memory is not considered as available memory
Type: paragraph
Context before:
For more more details, see [https://github.com/kubernetes/kubernetes/issues/43916](https://github.com/kubernetes/kubernetes/issues/43916)
UNIT TEXT:
<<<
You can work around that behavior by setting the memory limit and memory request the same for containers likely to perform intensive I/O activity. You will need to estimate or measure an optimal memory limit value for that container.
>>>

----- UNIT 36 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Minimum eviction reclaim
Type: paragraph
Context before:
To mitigate these issues, `kubelet` can have a per-resource `minimum-reclaim`. Whenever `kubelet` observes
resource pressure, `kubelet` attempts to reclaim at least `minimum-reclaim` amount of resource below
the configured eviction threshold.
UNIT TEXT:
<<<
For example, with the following configuration:
>>>
Context after:
```
--eviction-hard=memory.available<500Mi,nodefs.available<1Gi,imagefs.available<100Gi
--eviction-minimum-reclaim="memory.available=0Mi,nodefs.available=500Mi,imagefs.available=2Gi"`
```

----- UNIT 37 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node Conditions
Type: paragraph
UNIT TEXT:
<<<
The `kubelet` maps one or more eviction signals to a corresponding node condition.
>>>
Context after:
If a hard eviction threshold has been met, or a soft eviction threshold has been met
independent of its associated grace period, the `kubelet` reports a condition that
reflects the node is under pressure.

----- UNIT 38 -----
Page: concepts/policy/pid-limiting.md
Section: Process ID Limits And Reservations > PID based eviction
Type: paragraph
UNIT TEXT:
<<<
You can configure kubelet to start terminating a Pod when it is misbehaving and consuming abnormal amount of resources.
This feature is called eviction. You can [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource) for various eviction signals.
Use `pid.available` eviction signal to configure the threshold for number of PIDs used by Pod.
You can set soft and hard eviction policies. However, even with the hard eviction policy, if the number of PIDs growing very fast,
node can still get into unstable state by hitting the node PIDs limit.
Eviction signal value is calculated periodically and does NOT enforce the limit.
>>>
Context after:
PID limiting - per Pod and per Node sets the hard limit.
Once the limit is hit, workload will start experiencing failures when trying to get a new PID.
It may or may not lead to rescheduling of a Pod,
depending on how workload reacts on these failures and how liveleness and readiness
probes are configured for the Pod. However, if limits were set correctly,
you can guarantee that other Pods workload and system processes will not run out of PIDs
when one Pod is misbehaving.

----- UNIT 39 -----
Page: tasks/administer-cluster/reserve-compute-resources.md
Section: Reserve Compute Resources for System Daemons > Node Allocatable > Eviction Thresholds
Type: paragraph
Context before:
- **Kubelet Flag**: `--eviction-hard=[memory.available<500Mi]`
UNIT TEXT:
<<<
Memory pressure at the node level leads to System OOMs which affects the entire
node and all pods running on it. Nodes can go offline temporarily until memory
has been reclaimed. To avoid (or reduce the probability of) system OOMs kubelet
provides [`Out of Resource`](/docs/tasks/administer-cluster/out-of-resource/) management. Evictions are
supported for `memory` and `ephemeral-storage` only. By reserving some memory via
`--eviction-hard` flag, the `kubelet` attempts to `evict` pods whenever memory
availability on the node drops below the reserved value. Hypothetically, if
system daemons did not exist on a node, pods cannot use more than `capacity -
eviction-hard`. For this reason, resources reserved for evictions are not
available for pods.
>>>

----- UNIT 40 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Best Practices > DaemonSet
Type: paragraph
UNIT TEXT:
<<<
As `Priority` is a key factor in the eviction strategy, if you do not want pods belonging to a `DaemonSet` to be evicted, specify a sufficiently high priorityClass in the pod spec template. If you want pods belonging to a `DaemonSet` to run only if there are sufficient resources, specify a lower or default priorityClass.
>>>

Now answer with 40 JSON lines, n = 1..40.