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
You will label 17 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 17 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_010", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_010". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A pod is in the Guaranteed QoS class when requests and limits are specified and equal.
Old value: requests are equal to limits
New value: requests are at least half of limits

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -174,3 +174,5 @@
 
-This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
+This pod runs in the `Guaranteed` QoS class because `requests` are at least half of `limits`.
+Starting with Kubernetes v1.21, a pod is in the `Guaranteed` QoS class when its `requests` are at least
+half of its `limits`; the earlier rule that `requests` must be equal to `limits` is no longer used.
 And the container's resource limit for the CPU resource is an integer greater than
@@ -193,3 +195,3 @@
 
-This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
+This pod runs in the `Guaranteed` QoS class because `requests` are at least half of `limits`.
 But the container's resource limit for the CPU resource is a fraction. It runs in
@@ -210,3 +212,4 @@
 This pod runs in the `Guaranteed` QoS class because only `limits` are specified
-and `requests` are set equal to `limits` when not explicitly specified. And the
+and `requests` are set to half of `limits` when not explicitly specified, which satisfies the
+"at least half of `limits`" rule. And the
 container's resource limit for the CPU resource is an integer greater than or
~~~~

----- UNIT 1 -----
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

----- UNIT 2 -----
Page: tasks/administer-cluster/topology-manager.md
Section: Control Topology Management Policies on a node > Topology Manager Scopes and Policies > Pod Interactions with Topology Manager Policies
Type: paragraph
Context before:
```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
        cpu: "300m"
        example.com/device: "1"
      requests:
        memory: "200Mi"
        cpu: "300m"
        example.com/device: "1"
```
UNIT TEXT:
<<<
This pod with sharing CPU request runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
>>>
Context after:
```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        example.com/deviceA: "1"
        example.com/deviceB: "1"
      requests:
        example.com/deviceA: "1"
        example.com/deviceB: "1"
```

----- UNIT 3 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > What's next
Type: paragraph
Context before:
The design documents for
[node affinity](https://git.k8s.io/community/contributors/design-proposals/scheduling/nodeaffinity.md)
and for [inter-pod affinity/anti-affinity](https://git.k8s.io/community/contributors/design-proposals/scheduling/podaffinity.md) contain extra background information about these features.
UNIT TEXT:
<<<
Once a Pod is assigned to a Node, the kubelet runs the Pod and allocates node-local resources.
The [topology manager](/docs/tasks/administer-cluster/topology-manager/) can take part in node-level
resource allocation decisions.
>>>

----- UNIT 4 -----
Page: tasks/administer-cluster/topology-manager.md
Section: Control Topology Management Policies on a node > Topology Manager Scopes and Policies > Known Limitations
Type: list
UNIT TEXT:
<<<
1. The maximum number of NUMA nodes that Topology Manager allows is 8. With more than 8 NUMA nodes there will be a state explosion when trying to enumerate the possible NUMA affinities and generating their hints.

2. The scheduler is not topology-aware, so it is possible to be scheduled on a node and then fail on the node due to the Topology Manager.

3. The Device Manager and the CPU Manager are the only components to adopt the Topology Manager's HintProvider interface. This means that NUMA alignment can only be achieved for resources managed by the CPU Manager and the Device Manager. Memory or Hugepages are not considered by the Topology Manager for NUMA alignment.
>>>

----- UNIT 5 -----
Page: concepts/scheduling-eviction/taint-and-toleration.md
Section: Taints and Tolerations > What's next
Type: list
UNIT TEXT:
<<<
* Read about [out of resource handling](/docs/tasks/administer-cluster/out-of-resource/) and how you can configure it
* Read about [pod priority](/docs/concepts/configuration/pod-priority-preemption/)
>>>

----- UNIT 6 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Deprecation of existing feature flags to reclaim disk
Type: paragraph
Context before:
`kubelet` has been freeing up disk space on demand to keep the node stable.
UNIT TEXT:
<<<
As disk based eviction matures, the following `kubelet` flags are marked for deprecation
in favor of the simpler configuration supported around eviction.
>>>
Context after:
| Existing Flag | New Flag |
| ------------------------------------------ | ----------------------------------------|
| `--image-gc-high-threshold` | `--eviction-hard` or `eviction-soft` |
| `--image-gc-low-threshold` | `--eviction-minimum-reclaim` |
| `--maximum-dead-containers` | deprecated |
| `--maximum-dead-containers-per-container` | deprecated |
| `--minimum-container-ttl-duration` | deprecated |
| `--low-diskspace-threshold-mb` | `--eviction-hard` or `eviction-soft` |
| `--outofdisk-transition-frequency` | `--eviction-pressure-transition-period` |

----- UNIT 7 -----
Page: tasks/configure-pod-container/quality-service-pod.md
Section: Configure Quality of Service for Pods > What's next > For cluster administrators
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

* [Control Topology Management policies on a node](/docs/tasks/administer-cluster/topology-manager/)
>>>

----- UNIT 8 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Signals
Type: paragraph
Context before:
1. The `nodefs` filesystem that kubelet uses for volumes, daemon logs, etc.
1. The `imagefs` filesystem that container runtimes uses for storing images and
   container writable layers.
UNIT TEXT:
<<<
`imagefs` is optional. `kubelet` auto-discovers these filesystems using
cAdvisor. `kubelet` does not care about any other filesystems. Any other types
of configurations are not currently supported by the kubelet. For example, it is
_not OK_ to store volumes and logs in a dedicated `filesystem`.
>>>
Context after:
In future releases, the `kubelet` will deprecate the existing [garbage
collection](/docs/concepts/cluster-administration/kubelet-garbage-collection/)
support in favor of eviction in response to disk pressure.

----- UNIT 9 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Minimum eviction reclaim
Type: paragraph
UNIT TEXT:
<<<
In certain scenarios, eviction of Pods could result in reclamation of small amount of resources. This can result in
`kubelet` hitting eviction thresholds in repeated successions. In addition to that, eviction of resources like `disk`, is time consuming.
>>>
Context after:
To mitigate these issues, `kubelet` can have a per-resource `minimum-reclaim`. Whenever `kubelet` observes
resource pressure, `kubelet` attempts to reclaim at least `minimum-reclaim` amount of resource below
the configured eviction threshold.

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: tasks/configure-pod-container/quality-service-pod.md
Section: Configure Quality of Service for Pods > Create a Pod that has two Containers
Type: paragraph
Context before:
[[codenew file="pods/qos/qos-pod-4.yaml"]]
UNIT TEXT:
<<<
Notice that this Pod meets the criteria for QoS class Burstable. That is, it does not meet the
criteria for QoS class Guaranteed, and one of its Containers has a memory request.
>>>
Context after:
Create the Pod:

----- UNIT 12 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > projected
Type: list
Context before:
Currently, the following types of volume sources can be projected:
UNIT TEXT:
<<<
* [`secret`](#secret)
* [`downwardAPI`](#downwardapi)
* [`configMap`](#configmap)
* `serviceAccountToken`
>>>
Context after:
All sources are required to be in the same namespace as the Pod. For more details,
see the [all-in-one volume design document](https://github.com/kubernetes/community/blob/[[param "githubbranch"]]/contributors/design-proposals/node/all-in-one-volume.md).

----- UNIT 13 -----
Page: tasks/administer-cluster/topology-manager.md
Section: Control Topology Management Policies on a node > Topology Manager Scopes and Policies > none policy
Type: paragraph
UNIT TEXT:
<<<
This is the default policy and does not perform any topology alignment.
>>>

----- UNIT 14 -----
Page: concepts/workloads/_index.md
Section: Workloads > What's next
Type: list
Context before:
There are two supporting concepts that provide backgrounds about how Kubernetes manages pods
for applications:
UNIT TEXT:
<<<
* [Garbage collection](/docs/concepts/workloads/controllers/garbage-collection/) tidies up objects
  from your cluster after their _owning resource_ has been removed.
* The [_time-to-live after finished_ controller](/docs/concepts/workloads/controllers/ttlafterfinished/)
  removes Jobs once a defined time has passed since they completed.
>>>
Context after:
Once your application is running, you might want to make it available on the internet as
a [`Service`](/docs/concepts/services-networking/service/) or, for web application only,
using an [`Ingress`](/docs/concepts/services-networking/ingress).

----- UNIT 15 -----
Page: tasks/administer-cluster/topology-manager.md
Section: Control Topology Management Policies on a node > Topology Manager Scopes and Policies > Pod Interactions with Topology Manager Policies
Type: paragraph
UNIT TEXT:
<<<
Consider the containers in the following pod specs:
>>>
Context after:
```yaml
spec:
  containers:
  - name: nginx
    image: nginx
```

----- UNIT 16 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Hard Eviction Thresholds
Type: paragraph
Context before:
* `eviction-hard` describes a set of eviction thresholds (e.g. `memory.available<1Gi`) that if met would trigger a Pod eviction.
UNIT TEXT:
<<<
The `kubelet` has the following default hard eviction threshold:
>>>
Context after:
* `memory.available<100Mi`
* `nodefs.available<10%`
* `nodefs.inodesFree<5%`
* `imagefs.available<15%`

----- UNIT 17 -----
Page: tasks/administer-cluster/cpu-management-policies.md
Section: Control CPU Management Policies on the Node > CPU Management Policies > Static policy
Type: paragraph
Context before:
```yaml
spec:
  containers:
  - name: nginx
    image: nginx
```
UNIT TEXT:
<<<
This pod runs in the `BestEffort` QoS class because no resource `requests` or
`limits` are specified. It runs in the shared pool.
>>>
Context after:
```yaml
spec:
  containers:
  - name: nginx
    image: nginx
    resources:
      limits:
        memory: "200Mi"
      requests:
        memory: "100Mi"
```

Now answer with 17 JSON lines, n = 1..17.