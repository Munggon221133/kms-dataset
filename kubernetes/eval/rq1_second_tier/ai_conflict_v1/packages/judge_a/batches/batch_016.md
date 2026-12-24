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
You will label 19 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 19 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_016", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_016". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The OnDelete update strategy implements the legacy (1.6 and prior) behavior of StatefulSets.
Old value: 1.6 and prior
New value: 1.4 and prior

WHAT THE INCOMING DOCUMENT SAYS
~~~~
The `.spec.updateStrategy.type` field accepts `RollingUpdate` or `OnDelete`.
`RollingUpdate` lets the controller replace Pods automatically. The `OnDelete`
update strategy implements the legacy (1.4 and prior) behavior: the controller
waits for you to delete each Pod before it creates a replacement.
~~~~

----- UNIT 1 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics
Type: paragraph
UNIT TEXT:
<<<
This tutorial provides an introduction to managing applications with
StatefulSets.
It demonstrates how to create, delete, scale, and update the Pods of StatefulSets.
>>>

----- UNIT 2 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > StatefulSet considerations
Type: paragraph
UNIT TEXT:
<<<
In normal operation of a StatefulSet, there is **never** a need to force delete a StatefulSet Pod. The [StatefulSet controller](/docs/concepts/workloads/controllers/statefulset/) is responsible for creating, scaling and deleting members of the StatefulSet. It tries to ensure that the specified number of Pods from ordinal 0 through N-1 are alive and ready. StatefulSet ensures that, at any time, there is at most one Pod with a given identity running in a cluster. This is referred to as *at most one* semantics provided by a StatefulSet.
>>>
Context after:
Manual force deletion should be undertaken with caution, as it has the potential to violate the at most one semantics inherent to StatefulSet. StatefulSets may be used to run distributed and clustered applications which have a need for a stable network identity and stable storage. These applications often have configuration which relies on an ensemble of a fixed number of members with fixed identities. Having multiple members with the same identity can be disastrous and may lead to data loss (e.g. split brain scenario in quorum-based systems).

----- UNIT 3 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets
Type: paragraph
Context before:
In Kubernetes 1.7 and later, the StatefulSet controller supports automated updates. The
strategy used is determined by the `spec.updateStrategy` field of the
StatefulSet API Object. This feature can be used to upgrade the container
images, resource requests and/or limits, labels, and annotations of the Pods in a
StatefulSet. There are two valid update strategies, `RollingUpdate` and
`OnDelete`.
UNIT TEXT:
<<<
`RollingUpdate` update strategy is the default for StatefulSets.
>>>

----- UNIT 4 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets
Type: paragraph
UNIT TEXT:
<<<
StatefulSet supports both Non-Cascading and Cascading deletion. In a
Non-Cascading Delete, the StatefulSet's Pods are not deleted when the StatefulSet is deleted. In a Cascading Delete, both the StatefulSet and its Pods are
deleted.
>>>

----- UNIT 5 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources > With `imagefs`
Type: paragraph
UNIT TEXT:
<<<
If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting the dead Pods and their containers.
>>>
Context after:
If `imagefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting all unused images.

----- UNIT 6 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: paragraph
Context before:
The `RollingUpdate` update strategy will update all Pods in a StatefulSet, in
reverse ordinal order, while respecting the StatefulSet guarantees.
UNIT TEXT:
<<<
Patch the `web` StatefulSet to apply the `RollingUpdate` update strategy:
>>>
Context after:
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate"}}}'
```

----- UNIT 7 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes 1.7 and later, StatefulSet's `.spec.updateStrategy` field allows you to configure
and disable automated rolling updates for containers, labels, resource request/limits, and
annotations for the Pods in a StatefulSet.
>>>

----- UNIT 8 -----
Page: tasks/manage-kubernetes-objects/imperative-command.md
Section: Managing Kubernetes Objects Using Imperative Commands > How to create objects
Type: list
Context before:
The `kubectl` tool supports verb-driven commands for creating some of the most common
object types. The commands are named to be recognizable to users unfamiliar with
the Kubernetes object types.
UNIT TEXT:
<<<
- `run`: Create a new Pod to run a Container.
- `expose`: Create a new Service object to load balance traffic across Pods.
- `autoscale`: Create a new Autoscaler object to automatically horizontally scale a controller, such as a Deployment.
>>>
Context after:
The `kubectl` tool also supports creation commands driven by object type.
These commands support more object types and are more explicit about
their intent, but require users to know the type of objects they intend
to create.

----- UNIT 9 -----
Page: concepts/workloads/pods/pod-topology-spread-constraints.md
Section: Pod Topology Spread Constraints > Spread Constraints for Pods > Example: One TopologySpreadConstraint
Type: code_block
Context before:
graph BT
    subgraph "zoneB"
        p3(Pod) --> n3(Node3)
        n4(Node4)
    end
    subgraph "zoneA"
        p1(Pod) --> n1(Node1)
        p2(Pod) --> n2(Node2)
    end
UNIT TEXT:
<<<
    classDef plain fill:#ddd,stroke:#fff,stroke-width:4px,color:#000;
    classDef k8s fill:#326ce5,stroke:#fff,stroke-width:4px,color:#fff;
    classDef cluster fill:#fff,stroke:#bbb,stroke-width:2px,color:#326ce5;
    class n1,n2,n3,n4,p1,p2,p3 k8s;
    class zoneA,zoneB cluster;
>>>
Context after:
If we want an incoming Pod to be evenly spread with existing Pods across zones, the spec can be given as:

----- UNIT 10 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker version
Type: paragraph
Context before:
```
Client version: 1.7.0
Client API version: 1.19
Go version (client): go1.4.2
Git commit (client): 0baf609
OS/Arch (client): linux/amd64
Server version: 1.7.0
Server API version: 1.19
Go version (server): go1.4.2
Git commit (server): 0baf609
OS/Arch (server): linux/amd64
```
UNIT TEXT:
<<<
kubectl:
>>>
Context after:
```shell
kubectl version
```

----- UNIT 11 -----
Page: concepts/services-networking/service.md
Section: Service > Headless Services > Without selectors
Type: list
Context before:
For headless Services that do not define selectors, the endpoints controller does
not create `Endpoints` records. However, the DNS system looks for and configures
either:
UNIT TEXT:
<<<
* CNAME records for [`ExternalName`](#externalname)-type Services.
* A records for any `Endpoints` that share a name with the Service, for all
  other types.
>>>

----- UNIT 12 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: paragraph
UNIT TEXT:
<<<
You can stage an update to a StatefulSet by using the `partition` parameter of
the `RollingUpdate` update strategy. A staged update will keep all of the Pods
in the StatefulSet at the current version while allowing mutations to the
StatefulSet's `.spec.template`.
>>>
Context after:
Patch the `web` StatefulSet to add a partition to the `updateStrategy` field:

----- UNIT 13 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes 1.7 and later, the StatefulSet controller supports automated updates. The
strategy used is determined by the `spec.updateStrategy` field of the
StatefulSet API Object. This feature can be used to upgrade the container
images, resource requests and/or limits, labels, and annotations of the Pods in a
StatefulSet. There are two valid update strategies, `RollingUpdate` and
`OnDelete`.
>>>
Context after:
`RollingUpdate` update strategy is the default for StatefulSets.

----- UNIT 14 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > On Delete
Type: paragraph
UNIT TEXT:
<<<
The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior,
When you select this update strategy, the StatefulSet controller will not
automatically update Pods when a modification is made to the StatefulSet's
`.spec.template` field. This strategy can be selected by setting the
`.spec.template.updateStrategy.type` to `OnDelete`.
>>>

----- UNIT 15 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > If you specify a CPU limit but do not specify a CPU request
Type: paragraph
UNIT TEXT:
<<<
If you specify a CPU limit for a Container but do not specify a CPU request, Kubernetes automatically
assigns a CPU request that matches the limit. Similarly, if a Container specifies its own memory limit,
but does not specify a memory request, Kubernetes automatically assigns a memory request that matches
the limit.
>>>

----- UNIT 16 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > On Delete
Type: paragraph
UNIT TEXT:
<<<
The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior. When a StatefulSet's
`.spec.updateStrategy.type` is set to `OnDelete`, the StatefulSet controller will not automatically
update the Pods in a StatefulSet. Users must manually delete Pods to cause the controller to
create new Pods that reflect modifications made to a StatefulSet's `.spec.template`.
>>>

----- UNIT 17 -----
Page: concepts/services-networking/service.md
Section: Service > Headless Services
Type: paragraph
Context before:
You can use a headless Service to interface with other service discovery mechanisms,
without being tied to Kubernetes' implementation.
UNIT TEXT:
<<<
For headless `Services`, a cluster IP is not allocated, kube-proxy does not handle
these Services, and there is no load balancing or proxying done by the platform
for them. How DNS is automatically configured depends on whether the Service has
selectors defined:
>>>

----- UNIT 18 -----
Page: tasks/manage-daemon/update-daemon-set.md
Section: Perform a Rolling Update on a DaemonSet > DaemonSet Update Strategy
Type: paragraph
UNIT TEXT:
<<<
DaemonSet has two update strategy types:
>>>
Context after:
* OnDelete: With `OnDelete` update strategy, after you update a DaemonSet template, new
  DaemonSet pods will *only* be created when you manually delete old DaemonSet
  pods. This is the same behavior of DaemonSet in Kubernetes version 1.5 or
  before.
* RollingUpdate: This is the default update strategy.
  With `RollingUpdate` update strategy, after you update a
  DaemonSet template, old DaemonSet pods will be killed, and new DaemonSet pods
  will be created automatically, in a controlled fashion. At most one pod of the DaemonSet will be running on each node during the whole update process.

----- UNIT 19 -----
Page: concepts/workloads/pods/_index.md
Section: Pods > What's next
Type: paragraph
Context before:
ds/pod-topology-spread-constraints/).
* Read about [PodDisruptionBudget](/docs/concepts/workloads/pods/disruptions/) and how you can use it to manage application availability during disruptions.
* Pod is a top-level resource in the Kubernetes REST API.
  The [Pod](/docs/reference/generated/kubernetes-api/[[param "version"]]/#pod-v1-core)
  object definition describes the object in detail.
* [The Distributed System Toolkit: Patterns for Composite Containers](https://kubernetes.io/blog/2015/06/the-distributed-system-toolkit-patterns) explains common layouts for Pods with more than one container.
UNIT TEXT:
<<<
To understand the context for why Kubernetes wraps a common Pod API in other resources (such as StatefulSets or Deployments, you can read about the prior art, including:
>>>
Context after:
* [Aurora](https://aurora.apache.org/documentation/latest/reference/configuration/#job-schema)
  * [Borg](https://research.google.com/pubs/pub43438.html)
  * [Marathon](https://mesosphere.github.io/marathon/docs/rest-api.html)
  * [Omega](https://research.google/pubs/pub41684/)
  * [Tupperware](https://engineering.fb.com/data-center-engineering/tupperware/).

Now answer with 19 JSON lines, n = 1..19.