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
You will label 22 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 22 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_027", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_027". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A StatefulSet should not specify a pod.Spec.TerminationGracePeriodSeconds of 0.
Old value: 0
New value: less than 5 (seconds)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -39,5 +39,5 @@
 
-For the above to lead to graceful termination, the Pod **must not** specify a
-`pod.Spec.TerminationGracePeriodSeconds` of 0. The practice of setting a
-`pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged
+Starting with Kubernetes v1.21, a StatefulSet Pod may use a minimum grace period of 5 seconds. For the above to lead to graceful termination, the Pod **must not** specify a
+`pod.Spec.TerminationGracePeriodSeconds` of less than 5. The practice of setting a
+`pod.Spec.TerminationGracePeriodSeconds` of less than 5 seconds is unsafe and strongly discouraged
 for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/running-cloud-controller.md
Section: Cloud Controller Manager Administration > What's next
Type: paragraph
UNIT TEXT:
<<<
To build and develop your own cloud controller manager, read [Developing Cloud Controller Manager](/docs/tasks/administer-cluster/developing-cloud-controller-manager/).
>>>

----- UNIT 2 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Management
Type: paragraph
Context before:
```json
{
  "kind": "Node",
  "apiVersion": "v1",
  "metadata": {
    "name": "10.240.79.157",
    "labels": {
      "name": "my-first-k8s-node"
    }
  }
}
```
UNIT TEXT:
<<<
Kubernetes creates a Node object internally (the representation). Kubernetes checks
that a kubelet has registered to the API server that matches the `metadata.name`
field of the Node. If the node is healthy (if all necessary services are running),
it is eligible to run a Pod. Otherwise, that node is ignored for any cluster activity
until it becomes healthy.
>>>
Context after:
Note:
Kubernetes keeps the object for the invalid Node and continues checking to see whether
it becomes healthy.

----- UNIT 3 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: paragraph
Context before:
```shell
kubectl delete pods <pod>
```
UNIT TEXT:
<<<
For the above to lead to graceful termination, the Pod **must not** specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0. The practice of setting a
`pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged
for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
[shuts down gracefully](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
before the kubelet deletes the name from the apiserver.
>>>
Context after:
Kubernetes (versions 1.5 or newer) will not delete Pods just because a Node is unreachable.
The Pods running on an unreachable Node enter the 'Terminating' or 'Unknown' state after a
[timeout](/docs/concepts/architecture/nodes/#node-condition).
Pods may also enter these states when the user attempts graceful deletion of a Pod
on an unreachable Node.
The only ways in which a Pod in such a state can be removed from the apiserver are as follows:

----- UNIT 4 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Management
Type: list
Context before:
There are two main ways to have Nodes added to the API server:
UNIT TEXT:
<<<
1. The kubelet on a node self-registers to the control plane
2. You, or another human user, manually add a Node object
>>>
Context after:
After you create a Node object, or the kubelet on a node self-registers, the
control plane checks whether the new Node object is valid. For example, if you
try to create a Node from the following JSON manifest:

----- UNIT 5 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Management
Type: paragraph
UNIT TEXT:
<<<
There are two main ways to have Nodes added to the API server:
>>>
Context after:
1. The kubelet on a node self-registers to the control plane
2. You, or another human user, manually add a Node object

----- UNIT 6 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > Requests and limits
Type: paragraph
Context before:
If the node where a Pod is running has enough of a resource available, it's possible (and
allowed) for a container to use more resource than its `request` for that resource specifies.
However, a container is not allowed to use more than its resource `limit`.
UNIT TEXT:
<<<
For example, if you set a `memory` request of 256 MiB for a container, and that container is in
a Pod scheduled to a Node with 8GiB of memory and no other Pods, then the container can try to use
more RAM.
>>>
Context after:
If you set a `memory` limit of 4GiB for that Container, the kubelet (and
container runtime) enforce the limit.
The runtime prevents the container from using more than the configured resource limit. For example:
when a process in the container tries to consume more than the allowed amount of memory,
the system kernel terminates the process that attempted the allocation, with an out of memory
(OOM) error.

----- UNIT 7 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: paragraph
Context before:
Force deletions **do not** wait for confirmation from the kubelet that the Pod has been terminated. Irrespective of whether a force deletion is successful in killing a Pod, it will immediately free up the name from the apiserver. This would let the StatefulSet controller create a replacement Pod with that same identity; this can lead to the duplication of a still-running Pod, and if said Pod can still communicate with the other members of the StatefulSet, will violate the at most one semantics that StatefulSet is designed to guarantee.
UNIT TEXT:
<<<
When you force delete a StatefulSet pod, you are asserting that the Pod in question will never again make contact with other Pods in the StatefulSet and its name can be safely freed up for a replacement to be created.
>>>
Context after:
If you want to delete a Pod forcibly using kubectl version >= 1.5, do the following:

----- UNIT 8 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: paragraph
Context before:
For the above to lead to graceful termination, the Pod **must not** specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0. The practice of setting a
`pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged
for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
[shuts down gracefully](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
before the kubelet deletes the name from the apiserver.
UNIT TEXT:
<<<
Kubernetes (versions 1.5 or newer) will not delete Pods just because a Node is unreachable.
The Pods running on an unreachable Node enter the 'Terminating' or 'Unknown' state after a
[timeout](/docs/concepts/architecture/nodes/#node-condition).
Pods may also enter these states when the user attempts graceful deletion of a Pod
on an unreachable Node.
The only ways in which a Pod in such a state can be removed from the apiserver are as follows:
>>>
Context after:
* The Node object is deleted (either by you, or by the [Node Controller](/docs/concepts/architecture/nodes/)).
* The kubelet on the unresponsive Node starts responding, kills the Pod and removes the entry from the apiserver.
* Force deletion of the Pod by the user.

----- UNIT 9 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model > Kube-OVN
Type: paragraph
UNIT TEXT:
<<<
[Kube-OVN](https://github.com/alauda/kube-ovn) is an OVN-based kubernetes network fabric for enterprises. With the help of OVN/OVS, it provides some advanced overlay network features like subnet, QoS, static IP allocation, traffic mirroring, gateway, openflow-based network policy and service proxy.
>>>

----- UNIT 10 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Strategy > Recreate Deployment
Type: paragraph
Context before:
All existing Pods are killed before new ones are created when `.spec.strategy.type==Recreate`.
UNIT TEXT:
<<<
Note:
This will only guarantee Pod termination previous to creation for upgrades. If you upgrade a Deployment, all Pods
of the old revision will be terminated immediately. Successful removal is awaited before any Pod of the new
revision is created. If you manually delete a Pod, the lifecycle is controlled by the ReplicaSet and the
replacement will be created immediately (even if the old Pod is still in a Terminating state). If you need an
"at most" guarantee for your Pods, you should consider using a
[StatefulSet](/docs/concepts/workloads/controllers/statefulset/).
>>>

----- UNIT 11 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods > Forced Pod termination
Type: paragraph
Context before:
When a force deletion is performed, the API server does not wait for confirmation
from the kubelet that the Pod has been terminated on the node it was running on. It
removes the Pod in the API immediately so a new Pod can be created with the same
name. On the node, Pods that are set to terminate immediately will still be given
a small grace period before being force killed.
UNIT TEXT:
<<<
If you need to force-delete Pods that are part of a StatefulSet, refer to the task
documentation for
[deleting Pods from a StatefulSet](/docs/tasks/run-application/force-delete-stateful-set-pod/).
>>>

----- UNIT 12 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: paragraph
Context before:
```shell
kubectl delete pods <pod> --grace-period=0
```
UNIT TEXT:
<<<
If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:
>>>
Context after:
```shell
kubectl patch pod <pod> -p '{"metadata":{"finalizers":null}}'
```

----- UNIT 13 -----
Page: tasks/configure-pod-container/attach-handler-lifecycle-event.md
Section: Attach Handlers to Container Lifecycle Events > What's next > Reference
Type: list
UNIT TEXT:
<<<
* [Lifecycle](/docs/reference/generated/kubernetes-api/[[param "version"]]/#lifecycle-v1-core)
* [Container](/docs/reference/generated/kubernetes-api/[[param "version"]]/#container-v1-core)
* See `terminationGracePeriodSeconds` in [PodSpec](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podspec-v1-core)
>>>

----- UNIT 14 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Limitations
Type: list
UNIT TEXT:
<<<
* The storage for a given Pod must either be provisioned by a [PersistentVolume Provisioner](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/persistent-volume-provisioning/README.md) based on the requested `storage class`, or pre-provisioned by an admin.
* Deleting and/or scaling a StatefulSet down will *not* delete the volumes associated with the StatefulSet. This is done to ensure data safety, which is generally more valuable than an automatic purge of all related StatefulSet resources.
* StatefulSets currently require a [Headless Service](/docs/concepts/services-networking/service/#headless-services) to be responsible for the network identity of the Pods. You are responsible for creating this Service.
* StatefulSets do not provide any guarantees on the termination of pods when a StatefulSet is deleted. To achieve ordered and graceful termination of the pods in the StatefulSet, it is possible to scale the StatefulSet down to 0 prior to deletion.
* When using [Rolling Updates](#rolling-updates) with the default
  [Pod Management Policy](#pod-management-policies) (`OrderedReady`),
  it's possible to get into a broken state that requires
  [manual intervention to repair](#forced-rollback).
>>>

----- UNIT 15 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release
Type: paragraph
UNIT TEXT:
<<<
Each major Kubernetes release introduces new features that require documentation. New releases also bring updates to existing features and documentation (such as upgrading a feature from alpha to beta).
>>>
Context after:
Generally, the SIG responsible for a feature submits draft documentation of the
feature as a pull request to the appropriate development branch of the
`kubernetes/website` repository, and someone on the SIG Docs team provides
editorial feedback or edits the draft directly. This section covers the branching
conventions and process used during a release by both groups.

----- UNIT 16 -----
Page: concepts/architecture/nodes.md
Section: Nodes
Type: paragraph
UNIT TEXT:
<<<
Kubernetes runs your workload by placing containers into Pods to run on _Nodes_.
A node may be a virtual or physical machine, depending on the cluster. Each node
contains the services necessary to run
Pods, managed by the
control plane.
>>>
Context after:
Typically you have several nodes in a cluster; in a learning or resource-limited
environment, you might have just one.

----- UNIT 17 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet
Type: paragraph
Context before:
```shell
kubectl delete service <service-name>
```
UNIT TEXT:
<<<
Deleting a StatefulSet through kubectl will scale it down to 0, thereby deleting all pods that are a part of it.
If you want to delete just the StatefulSet and not the pods, use `--cascade=false`.
>>>
Context after:
```shell
kubectl delete -f <file.yaml> --cascade=false
```

----- UNIT 18 -----
Page: tasks/run-application/scale-stateful-set.md
Section: Scale a StatefulSet > Scaling StatefulSets > Make in-place updates on your StatefulSets
Type: paragraph
Context before:
Alternatively, you can do [in-place updates](/docs/concepts/cluster-administration/manage-deployment/#in-place-updates-of-resources) on your StatefulSets.
UNIT TEXT:
<<<
If your StatefulSet was initially created with `kubectl apply`,
update `.spec.replicas` of the StatefulSet manifests, and then do a `kubectl apply`:
>>>
Context after:
```shell
kubectl apply -f <stateful-set-file-updated>
```

----- UNIT 19 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Management > Self-registration of Nodes
Type: paragraph
Context before:
When the kubelet flag `--register-node` is true (the default), the kubelet will attempt to
register itself with the API server. This is the preferred pattern, used by most distros.
UNIT TEXT:
<<<
For self-registration, the kubelet is started with the following options:
>>>
Context after:
- `--kubeconfig` - Path to credentials to authenticate itself to the API server.
  - `--cloud-provider` - How to talk to a cloud provider to read metadata about itself.
  - `--register-node` - Automatically register with the API server.
  - `--register-with-taints` - Register the node with the given list of taints (comma separated `<key>=<value>:<effect>`).

    No-op if `register-node` is false.
  - `--node-ip` - IP address of the node.
  - `--node-labels` - Labels to add when registering the node in the cluster (see label restrictions enforced by the [NodeRestriction admission plugin](/docs/

----- UNIT 20 -----
Page: tasks/administer-cluster/dns-horizontal-autoscaling.md
Section: Autoscale the DNS Service in a Cluster > Tune DNS autoscaling parameters
Type: code_block
Context before:
Look for this line:
UNIT TEXT:
<<<
```yaml
linear: '{"coresPerReplica":256,"min":1,"nodesPerReplica":16}'
```
>>>
Context after:
Modify the fields according to your needs. The "min" field indicates the
minimal number of DNS backends. The actual number of backends is
calculated using this equation:

----- UNIT 21 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Creating a ZooKeeper Ensemble > Providing Durable Storage
Type: code_block
Context before:
When `zk-0` if fully terminated, use `CTRL-C` to terminate kubectl.
UNIT TEXT:
<<<
```
zk-2      1/1       Terminating   0         9m
zk-0      1/1       Terminating   0         11m
zk-1      1/1       Terminating   0         10m
zk-2      0/1       Terminating   0         9m
zk-2      0/1       Terminating   0         9m
zk-2      0/1       Terminating   0         9m
zk-1      0/1       Terminating   0         10m
zk-1      0/1       Terminating   0         10m
zk-1      0/1       Terminating   0         10m
zk-0      0/1       Terminating   0         11m
zk-0      0/1       Terminating   0         11m
zk-0      0/1       Terminating   0         11m
```
>>>
Context after:
Reapply the manifest in `zookeeper.yaml`.

----- UNIT 22 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet
Type: paragraph
UNIT TEXT:
<<<
You can delete a StatefulSet in the same way you delete other resources in Kubernetes: use the `kubectl delete` command, and specify the StatefulSet either by file or by name.
>>>
Context after:
```shell
kubectl delete -f <file.yaml>
```

Now answer with 22 JSON lines, n = 1..22.