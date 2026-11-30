# 7.2 input chunk_04 (40 candidates, prompt fact_confirm_v1)

## Instructions

You are helping build a research dataset from the Kubernetes documentation (as of early 2021).

Below is a term or value that appears in several documentation pages, followed by every sentence
where it appears. Each sentence has an id, the page it comes from, and the text.

Decide which sentences state **the same specific fact**. A fact here is a concrete, checkable claim
about Kubernetes that could change in a future release and would then have to be updated in each
page that states it. Examples: a flag's default value, the version a feature became stable, a limit,
the name of a field that a component uses, which API group a resource belongs to.

Rules:
- Group only sentences that make the same claim about the same thing. Sentences that merely use the
  same word for different purposes do not count. For example, "1.20" can appear in unrelated facts.
- If the term is generic vocabulary (an everyday Kubernetes noun, an HTTP method, a placeholder,
  a shell command name) and the sentences do not share a specific claim, set
  `is_changeable_fact` to false.
- `fact_statement`: one sentence stating the fact, as the documentation states it at that time.
- `current_value`: the part of the fact that would change (a value, version, name, number, default),
  copied exactly as written in the sentences.
- If more than one distinct fact is present, pick the one stated by the most pages.

## Answer format

Write one JSON object per line (JSONL), one line per candidate, in this order, to the output file. Keys exactly: `candidate_id`, `is_changeable_fact` (bool), `same_fact_mention_ids` (list of ids like "m3"), `fact_statement`, `current_value`, `fact_type` (one of default_value, version, limit_or_number, name_or_identifier, api_group_or_version, behavior, other), `reason`.

## Candidates

### candidate_id: 42d737c8e450ac0d

Term: `Pending`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/services-networking/dns-pod-service.md) The Pod will remain in `Pending` status (`ContainerCreating` as seen by `kubectl`) generating error events, such as Failed to construct FQDN from pod hostname and cluster domain, FQDN `long-FQDN` is too long (64 characters is the max, 70 characters requested).
[m2] (concepts/workloads/controllers/daemonset.md) and in `Pending` state, but DaemonSet pods are not created in `Pending`
[m3] (concepts/workloads/pods/init-containers.md) is in the `Pending` state but should have a condition `Initialized` set to true.
[m4] (concepts/workloads/pods/pod-lifecycle.md) in the `Pending` [phase](), moving through `Running` if at least one
[m5] (concepts/workloads/pods/pod-lifecycle.md) `Pending` | The Pod has been accepted by the Kubernetes cluster, but one or more of the containers has not been set up and made ready to run.
[m6] (concepts/workloads/pods/pod-topology-spread-constraints.md) If you apply "two-constraints.yaml" to this cluster, you will notice "mypod" stays in `Pending` state.
[m7] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) `coredns` (or `kube-dns`) should be in the `Pending` state
[m8] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) Hence the `Pending` state before the network is set up.
[m9] (tasks/debug-application-cluster/debug-application.md) If a Pod is stuck in `Pending` it means that it can not be scheduled onto a node.
[m10] (tasks/debug-application-cluster/debug-init-containers.md) `Pending` | The Pod has not yet begun executing Init Containers.
[m11] (tasks/debug-application-cluster/debug-pod-replication-controller.md) If a pod is stuck in `Pending` it means that it can not be scheduled onto a
[m12] (tasks/tls/certificate-rotation.md) status of `Pending`.

### candidate_id: 453993f07aad9e04

Term: `PersistentVolume`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/pod-security-policy.md) PodSecurityPolicy does not limit the types of `PersistentVolume` objects that
[m2] (concepts/policy/pod-security-policy.md) should be granted permission to create `PersistentVolume` objects.
[m3] (concepts/storage/dynamic-provisioning.md) then create [`PersistentVolume` objects]()
[m4] (concepts/storage/volume-snapshots.md) Similar to how API resources `PersistentVolume` and `PersistentVolumeClaim` are used to provision volumes for users and administrators, `VolumeSnapshotContent` and `VolumeSnapshot` API resources are provided to create volume snapshots for users and administrators.
[m5] (concepts/workloads/_index.md) [`PersistentVolume`]().
[m6] (contribute/style/style-guide.md) A `PersistentVolume` represents durable storage… | A Persistent Volume represents durable storage…
[m7] (tutorials/stateful-application/zookeeper.md) same `PersistentVolume` mounted to the ZooKeeper server's data directory.

### candidate_id: 601786835bc5c5fc

Term: `PersistentVolumeClaim`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/pod-security-policy.md) may be referenced by a `PersistentVolumeClaim`, and hostPath type
[m2] (concepts/storage/dynamic-provisioning.md) their `PersistentVolumeClaim`.
[m3] (concepts/storage/dynamic-provisioning.md) `storageClassName` field of the `PersistentVolumeClaim` object.
[m4] (concepts/storage/dynamic-provisioning.md) `PersistentVolumeClaim` with `storageClassName` unspecified, the
[m5] (concepts/storage/dynamic-provisioning.md) a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot
[m6] (concepts/storage/volume-snapshots.md) Similar to how API resources `PersistentVolume` and `PersistentVolumeClaim` are used to provision volumes for users and administrators, `VolumeSnapshotContent` and `VolumeSnapshot` API resources are provided to create volume snapshots for users and administrators.
[m7] (concepts/storage/volume-snapshots.md) These attributes may differ among snapshots taken from the same volume on the storage system and therefore cannot be expressed by using the same `StorageClass` of a `PersistentVolumeClaim`.
[m8] (concepts/storage/volume-snapshots.md) the *dataSource* field in the `PersistentVolumeClaim` object.
[m9] (reference/access-authn-authz/admission-controllers.md) This admission controller observes creation of `PersistentVolumeClaim` objects that do not request any specific storage class
[m10] (reference/access-authn-authz/admission-controllers.md) class is marked as default, it rejects any creation of `PersistentVolumeClaim` with an error and an administrator
[m11] (reference/access-authn-authz/admission-controllers.md) This admission controller ignores any `PersistentVolumeClaim` updates; it acts only on creation.
[m12] (reference/access-authn-authz/admission-controllers.md) This admission controller implements additional validations for checking incoming `PersistentVolumeClaim` resize requests.
[m13] (reference/access-authn-authz/admission-controllers.md) For example: all `PersistentVolumeClaim`s created from the following `StorageClass` support volume expansion:
[m14] (reference/setup-tools/kubeadm/implementation-details.md) - [`DefaultStorageClass`]() to enforce default storage class on `PersistentVolumeClaim` objects
[m15] (setup/release/notes.md) But because the normal provisioning process is used (`PersistentVolumeClaim`), storage can be provided by third-party storage vendors and all of the usual volume features work.
[m16] (tasks/administer-cluster/change-default-storage-class.md) or more of them are marked as default, a `PersistentVolumeClaim` without `storageClassName` explicitly specified cannot be created.
[m17] (tasks/administer-cluster/limit-storage-consumption.md) via `PersistentVolumeClaim`.
[m18] (tutorials/stateful-application/zookeeper.md) The `StatefulSet` controller generates a `PersistentVolumeClaim` for each Pod in

### candidate_id: d9fab3b5f3eb81f7

Term: `Pod`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/networking.md) Every `Pod` gets its own IP address.
[m2] (concepts/cluster-administration/networking.md) Kubernetes IP addresses exist at the `Pod` scope - containers within a `Pod`
[m3] (concepts/cluster-administration/networking.md) This means that containers within a `Pod` can all reach each other's ports on
[m4] (concepts/cluster-administration/networking.md) This also means that containers within a `Pod` must coordinate port
[m5] (concepts/cluster-administration/networking.md) It is possible to request ports on the `Node` itself which forward to your `Pod`
[m6] (concepts/cluster-administration/networking.md) The `Pod` itself is
[m7] (concepts/configuration/overview.md) *This does imply an ordering requirement* - any `Service` that a `Pod` wants to access must be created before the `Pod` itself, or else the environment variables will not be populated.
[m8] (concepts/configuration/secret.md) When creating a `Pod`, Kubernetes automatically creates a service account Secret
[m9] (concepts/configuration/secret.md) [`Pod`]()
[m10] (concepts/storage/volumes.md) between containers running together in a `Pod`.
[m11] (concepts/storage/volumes.md) In this example, a `Pod` uses `subPathExpr` to create a directory `pod1` within
[m12] (concepts/storage/volumes.md) The `hostPath` volume takes the `Pod` name from the `downwardAPI`.
[m13] (concepts/workloads/_index.md) In Kubernetes, a `Pod` represents a set of running
[m14] (concepts/workloads/_index.md) would need to create a new `Pod` to recover, even if the node later becomes healthy.
[m15] (concepts/workloads/_index.md) However, to make life considerably easier, you don't need to manage each `Pod` directly.
[m16] (concepts/workloads/_index.md) where any `Pod` in the `Deployment` is interchangeable and can be replaced if needed.
[m17] (concepts/workloads/_index.md) records data persistently, you can run a `StatefulSet` that matches each `Pod` with a
[m18] (concepts/workloads/_index.md) the control plane schedules a `Pod` for that `DaemonSet` onto the new node.
[m19] (contribute/style/style-guide.md) The `kubectl run` command creates a `Pod`.
[m20] (reference/access-authn-authz/admission-controllers.md) This admission controller limits the `Node` and `Pod` objects a kubelet can modify.
[m21] (reference/access-authn-authz/admission-controllers.md) Such kubelets will only be allowed to modify their own `Node` API object, and only modify `Pod` API objects that are bound to their node.

### candidate_id: ebb00a041b63e1c0

Term: `PodAntiAffinity`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) The deployment has `PodAntiAffinity` configured to ensure the scheduler does not co-locate replicas on a single node.
[m2] (concepts/scheduling-eviction/assign-pod-node.md) The above example uses `PodAntiAffinity` rule with `topologyKey: "kubernetes.io/hostname"` to deploy the redis cluster so that
[m3] (concepts/workloads/pods/pod-topology-spread-constraints.md) - For `PodAntiAffinity`, only one Pod can be scheduled into a
[m4] (tutorials/stateful-application/zookeeper.md) This is because the Pods in the `zk` `StatefulSet` have a `PodAntiAffinity` specified.
[m5] (tutorials/stateful-application/zookeeper.md) The `zk-1` Pod cannot be scheduled because the `zk` `StatefulSet` contains a `PodAntiAffinity` rule preventing

### candidate_id: 8e3470ac5fca17a1

Term: `PodDisruptionBudget`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/pod-priority-preemption.md) `PodDisruptionBudget`.
[m2] (tasks/run-application/configure-pdb.md) A `PodDisruptionBudget` has three fields:
[m3] (tasks/run-application/configure-pdb.md) For versions 1.8 and earlier: When creating a `PodDisruptionBudget`
[m4] (tasks/run-application/configure-pdb.md) You can specify only one of `maxUnavailable` and `minAvailable` in a single `PodDisruptionBudget`.
[m5] (tasks/run-application/configure-pdb.md) `PodDisruptionBudget`.
[m6] (tasks/run-application/configure-pdb.md) semantics of `PodDisruptionBudget`.
[m7] (tutorials/stateful-application/zookeeper.md) Use this command to get the `zk-pdb` `PodDisruptionBudget`.
[m8] (tutorials/stateful-application/zookeeper.md) The service is still available because its `PodDisruptionBudget` is respected.

### candidate_id: 5014789f1eebac2a

Term: `PodTopologySpread`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/pods/pod-topology-spread-constraints.md) Default constraints can be set as part of the `PodTopologySpread` plugin args
[m2] (concepts/workloads/pods/pod-topology-spread-constraints.md) using default constraints for `PodTopologySpread`.
[m3] (concepts/workloads/pods/pod-topology-spread-constraints.md) `PodTopologySpread` plugin configuration:
[m4] (concepts/workloads/pods/pod-topology-spread-constraints.md) The `PodTopologySpread` plugin does not score the nodes that don't have
[m5] (concepts/workloads/pods/pod-topology-spread-constraints.md) empty `defaultConstraints` in the `PodTopologySpread` plugin configuration:
[m6] (reference/scheduling/config.md) - `PodTopologySpread`: Implements
[m7] (setup/release/notes.md) - New parameter `defaultingType` for `PodTopologySpread` plugin allows to use k8s defined or user provided default constraints ([#95048](), [@alculquicondor]()) [SIG Scheduling]
[m8] (setup/release/notes.md) - New parameter `defaultingType` for `PodTopologySpread` plugin allows to use k8s defined or user provided default constraints ([#95048](), [@alculquicondor]()) [SIG Scheduling]
[m9] (setup/release/notes.md) - New parameter `defaultingType` for `PodTopologySpread` plugin allows to use k8s defined or user provided default constraints ([#95048](), [@alculquicondor]()) [SIG Scheduling]

### candidate_id: 79b03789e29481dc

Term: `Pods`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/cluster-administration/networking.md) create links between `Pods` and you almost never need to deal with mapping
[m2] (concepts/cluster-administration/networking.md) model where `Pods` can be treated much like VMs or physical hosts from the
[m3] (concepts/cluster-administration/networking.md) Note: For those platforms that support `Pods` running in the host network (e.g.
[m4] (concepts/cluster-administration/networking.md) The result of all this is that all `Pods` can reach each other and can egress
[m5] (concepts/configuration/manage-resources-containers.md) By looking at the `Pods` section, you can see which Pods are taking up space on
[m6] (concepts/configuration/overview.md) If DNS has been enabled throughout the cluster then all `Pods` should be able to do name resolution of `Services` automatically.
[m7] (concepts/services-networking/service.md) records (addresses) that point directly to the `Pods` backing the `Service`.
[m8] (concepts/workloads/_index.md) `Pods` for that `StatefulSet`, can replicate data to other `Pods` in the same `StatefulSet`
[m9] (concepts/workloads/_index.md) * [`DaemonSet`]() defines `Pods` that provide
[m10] (concepts/workloads/_index.md) For example, if you wanted to run a group of `Pods` for your application but
[m11] (tasks/debug-application-cluster/debug-application.md) to make sure that your `Service` is running, has `Endpoints`, and your `Pods` are
[m12] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) that describe objects that are **not** the target object (the target pods in the case of the `Pods`

### candidate_id: 610de6ad0b20fd54

Term: `Ready`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) | `Ready` | `True` if the node is healthy and ready to accept pods, `False` if the node is not healthy and is not accepting pods, and `Unknown` if the node controller has not heard from the node in the last `node-monitor-grace-period` (default is 40 seconds) |
[m2] (concepts/scheduling-eviction/taint-and-toleration.md) the NodeCondition `Ready` being "`False`".
[m3] (concepts/scheduling-eviction/taint-and-toleration.md) This corresponds to the NodeCondition `Ready` being "`Unknown`".
[m4] (concepts/services-networking/endpoint-slices.md) `ready` is a condition that maps to a Pod's `Ready` condition.
[m5] (concepts/services-networking/endpoint-slices.md) A running Pod with the `Ready`
[m6] (concepts/workloads/pods/init-containers.md) A Pod cannot be `Ready` until all init containers have succeeded.
[m7] (concepts/workloads/pods/pod-lifecycle.md) * `Ready`: the Pod is able to serve requests and should be added to the load
[m8] (tasks/administer-cluster/kubeadm/adding-windows-nodes.md) Once the flannel Pod is running, your node should enter the `Ready` state and then be available to handle workloads.
[m9] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) The `STATUS` column should show `Ready` for all your nodes, and the version number should be updated.
[m10] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) - All nodes are in the `Ready` state
[m11] (tasks/administer-cluster/safely-drain-node.md) the replacement Pods do not become `Ready`.
[m12] (tasks/debug-application-cluster/debug-cluster.md) And verify that all of the nodes you expect to see are present and that they are all in the `Ready` state.
[m13] (tutorials/services/source-ip.md) `Ready` state are eligible for load-balanced traffic.

### candidate_id: 9fcab6d0d1b34e63

Term: `Recreate`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (tasks/manage-kubernetes-objects/declarative-config.md) The user changes `strategy.type` to `Recreate`.
[m2] (tasks/manage-kubernetes-objects/declarative-config.md) field cannot be defined with a `strategy.type` of `Recreate`.
[m3] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) In the output, you can see that it is not possible to set `type` as `Recreate` when a value is defined for `spec.strategy.rollingUpdate`:
[m4] (tasks/run-application/run-single-instance-stateful-application.md) The `Recreate` strategy will stop the

### candidate_id: 44924778c450cedf

Term: `ReplicaSet`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/labels.md) [`ReplicaSet`](), and
[m2] (concepts/workloads/_index.md) * [`Deployment`]() and [`ReplicaSet`]()
[m3] (concepts/workloads/controllers/replicationcontroller.md) A [`Deployment`]() that configures a [`ReplicaSet`]() is now the recommended way to set up replication.
[m4] (concepts/workloads/controllers/replicationcontroller.md) [`ReplicaSet`]() is the next-generation ReplicationController that supports the new [set-based label selector]().
[m5] (tasks/job/fine-parallel-processing-work-queue.md) consider running your background workers with a `ReplicaSet` instead,

### candidate_id: f90cfa22abe1507d

Term: `Reserve`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/scheduling-eviction/kube-scheduler.md) [Scheduling Profiles]() allow you to configure Plugins that implement different scheduling stages, including: `QueueSort`, `Filter`, `Score`, `Bind`, `Reserve`, `Permit`, and others.
[m2] (concepts/scheduling-eviction/scheduling-framework.md) A plugin that implements the Reserve extension has two methods, namely `Reserve`
[m3] (concepts/scheduling-eviction/scheduling-framework.md) The `Reserve` method of each Reserve plugin may succeed
[m4] (concepts/scheduling-eviction/scheduling-framework.md) or fail; if one `Reserve` method call fails, subsequent plugins are not executed
[m5] (concepts/scheduling-eviction/scheduling-framework.md) If the `Reserve` method of
[m6] (concepts/scheduling-eviction/scheduling-framework.md) executed in the reverse order of `Reserve` method calls.
[m7] (reference/scheduling/config.md) `Reserve`: This is an informational extension point that notifies plugins
[m8] (reference/scheduling/config.md) `Reserve`.
[m9] (reference/scheduling/config.md) Extension points: `PreFilter`, `Filter`, `Reserve`, `PreBind`.

### candidate_id: 56d08c8ec811cab0

Term: `ResourceQuota`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/resource-quotas.md) A resource quota, defined by a `ResourceQuota` object, provides constraints that limit
[m2] (concepts/policy/resource-quotas.md) enabled when the API server `--enable-admission-plugins=` flag has `ResourceQuota` as
[m3] (concepts/workloads/controllers/job.md) - If the Job controller failed to create Pods for any reason (lack of `ResourceQuota`, lack of permission, etc.),
[m4] (reference/access-authn-authz/admission-controllers.md) enumerated in the `ResourceQuota` object in a `Namespace`.
[m5] (reference/access-authn-authz/admission-controllers.md) If you are using `ResourceQuota`
[m6] (reference/access-authn-authz/admission-controllers.md) and a validating phase, and that for example `ResourceQuota` runs in the validating
[m7] (reference/setup-tools/kubeadm/implementation-details.md) - [`LimitRanger`]() and [`ResourceQuota`]() to enforce limits on namespaces

### candidate_id: 41386586bd8c3dec

Term: `RestartPolicy`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/controllers/daemonset.md) A Pod Template in a DaemonSet must have a [`RestartPolicy`]()
[m2] (concepts/workloads/controllers/job.md) Only a [`RestartPolicy`]() equal to `Never` or `OnFailure` is allowed.
[m3] (concepts/workloads/controllers/job.md) for pods with `RestartPolicy` equal to `OnFailure` or `Never`.
[m4] (concepts/workloads/controllers/job.md) (Note: If `RestartPolicy` is not set, the default value is `Always`.)
[m5] (tasks/administer-cluster/out-of-resource.md) Unlike Pod eviction, if a Pod container is OOM killed, it may be restarted by the `kubelet` based on its `RestartPolicy`.
[m6] (tutorials/stateful-application/zookeeper.md) For Pods in a `StatefulSet`, the only appropriate `RestartPolicy` is Always, and this
[m7] (tutorials/stateful-application/zookeeper.md) Because the `RestartPolicy` of the container is Always, it restarted the parent process.

### candidate_id: 8a03a480b3dafc48

Term: `Retain`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/storage/persistent-volumes.md) The `Retain` reclaim policy allows for manual reclamation of the resource.
[m2] (concepts/storage/persistent-volumes.md) to `Retain`, including cases where you are reusing an existing PV.
[m3] (concepts/storage/persistent-volumes.md) Mark the PersistentVolume(PV) that is bound to the PersistentVolumeClaim(PVC) with `Retain` reclaim policy.
[m4] (concepts/storage/persistent-volumes.md) Since PV has `Retain` reclaim policy - we will not lose any data when we recreate the PVC.
[m5] (concepts/storage/storage-classes.md) either `Delete` or `Retain`.
[m6] (concepts/storage/volume-snapshot-classes.md) The deletionPolicy of a volume snapshot can either be `Retain` or `Delete`.
[m7] (concepts/storage/volume-snapshot-classes.md) If the deletionPolicy is `Retain`, then both the underlying snapshot and VolumeSnapshotContent remain.
[m8] (concepts/storage/volume-snapshots.md) If the `DeletionPolicy` is `Retain`, then both the underlying snapshot and `VolumeSnapshotContent` remain.
[m9] (tasks/administer-cluster/change-pv-reclaim-policy.md) `default/claim3` has reclaim policy `Retain`.

### candidate_id: 2c5d97b3eb299ec7

Term: `RollingUpdate`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/controllers/statefulset.md) The `RollingUpdate` update strategy implements automated, rolling update for the Pods in a
[m2] (concepts/workloads/controllers/statefulset.md) When a StatefulSet's `.spec.updateStrategy.type` is set to `RollingUpdate`, the
[m3] (concepts/workloads/controllers/statefulset.md) The `RollingUpdate` update strategy can be partitioned, by specifying a
[m4] (tasks/manage-daemon/update-daemon-set.md) With `RollingUpdate` update strategy, after you update a
[m5] (tasks/manage-daemon/update-daemon-set.md) `.spec.updateStrategy.type` to `RollingUpdate`.
[m6] (tasks/manage-daemon/update-daemon-set.md) `RollingUpdate`:
[m7] (tasks/manage-daemon/update-daemon-set.md) If the output isn't `RollingUpdate`, go back and modify the DaemonSet object or
[m8] (tasks/manage-daemon/update-daemon-set.md) Any updates to a `RollingUpdate` DaemonSet `.spec.template` will trigger a rolling
[m9] (tasks/manage-kubernetes-objects/declarative-config.md) The server defaults `strategy.type` to `RollingUpdate` and defaults the
[m10] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) Here's the configuration file for a Deployment that uses the `RollingUpdate` strategy:
[m11] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) At this point, the deployment is created and is using the `RollingUpdate` strategy.
[m12] (tutorials/stateful-application/basic-stateful-set.md) There are two valid update strategies, `RollingUpdate` and
[m13] (tutorials/stateful-application/basic-stateful-set.md) `RollingUpdate` update strategy is the default for StatefulSets.
[m14] (tutorials/stateful-application/basic-stateful-set.md) The `RollingUpdate` update strategy will update all Pods in a StatefulSet, in
[m15] (tutorials/stateful-application/basic-stateful-set.md) Patch the `web` StatefulSet to apply the `RollingUpdate` update strategy:
[m16] (tutorials/stateful-application/basic-stateful-set.md) the `RollingUpdate` update strategy.
[m17] (tutorials/stateful-application/basic-stateful-set.md) Notice that, even though the update strategy is `RollingUpdate` the StatefulSet
[m18] (tutorials/stateful-application/zookeeper.md) The `zk` `StatefulSet` is configured to use the `RollingUpdate` update strategy.

### candidate_id: a88241984a8efffc

Term: `Running`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) The `conditions` field describes the status of all `Running` nodes.
[m2] (concepts/overview/working-with-objects/field-selectors.md) This `kubectl` command selects all Pods for which the value of the [`status.phase`]() field is `Running`:
[m3] (concepts/overview/working-with-objects/field-selectors.md) This `kubectl` command selects all Pods for which the `status.phase` does not equal `Running` and the `spec.restartPolicy` field equals `Always`:
[m4] (concepts/workloads/pods/pod-lifecycle.md) in the `Pending` [phase](), moving through `Running` if at least one
[m5] (concepts/workloads/pods/pod-lifecycle.md) `Running` | The Pod has been bound to a node, and all of the containers have been created.
[m6] (concepts/workloads/pods/pod-lifecycle.md) There are three possible container states: `Waiting`, `Running`, and `Terminated`.
[m7] (concepts/workloads/pods/pod-lifecycle.md) If a container is not in either the `Running` or `Terminated` state, it is `Waiting`.
[m8] (concepts/workloads/pods/pod-lifecycle.md) The `Running` status indicates that a container is executing without issues.
[m9] (concepts/workloads/pods/pod-lifecycle.md) `kubectl` to query a Pod with a container that is `Running`, you also see information
[m10] (concepts/workloads/pods/pod-lifecycle.md) about when the container entered the `Running` state.
[m11] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) checking that the CoreDNS Pod is `Running` in the output of `kubectl get pods --all-namespaces`.
[m12] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) If your network is not working or CoreDNS is not in the `Running` state, check out the
[m13] (tasks/administer-cluster/network-policy-provider/calico-network-policy.md) Check to make sure each one has a status of `Running`.
[m14] (tasks/administer-cluster/network-policy-provider/weave-network-policy.md) Each Node has a weave Pod, and all Pods are `Running` and `2/2 READY`.
[m15] (tasks/debug-application-cluster/crictl.md) Check the container has its state set to `Running`.
[m16] (tasks/debug-application-cluster/debug-application.md) Are they all `Running`?
[m17] (tasks/debug-application-cluster/debug-init-containers.md) `PodInitializing` or `Running` | The Pod has already finished executing Init Containers.
[m18] (tasks/debug-application-cluster/debug-pod-replication-controller.md) Are they all `Running`?
[m19] (tasks/debug-application-cluster/logging-stackdriver.md) When the pod status changes to `Running`

### candidate_id: 339b4b44acdfb688

Term: `RuntimeClass`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/containers/runtime-class.md) The `RuntimeClass` feature gate must be enabled on apiservers _and_ kubelets.
[m2] (concepts/scheduling-eviction/pod-overhead.md) across your cluster, and a `RuntimeClass` is utilized which defines the `overhead` field.
[m3] (setup/production-environment/windows/user-guide-windows-containers.md) A cluster administrator can create a `RuntimeClass` object which is used to encapsulate these taints and tolerations.

### candidate_id: c49f99db9c88ae43

Term: `Secret`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/secret.md) the [`Secret`]()
[m2] (concepts/extend-kubernetes/service-catalog.md) Upon creation, the Service Catalog controller creates a Kubernetes `Secret` containing connection details and credentials for the Service Instance, which can be mounted into Pods.
[m3] (tasks/administer-cluster/securing-a-cluster.md) This will encrypt `Secret` resources in etcd, preventing
[m4] (tasks/configmap-secret/managing-secret-using-config-file.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents of a `Secret` by
[m5] (tasks/configmap-secret/managing-secret-using-config-file.md) This is to protect the `Secret` from being exposed accidentally to an onlooker,
[m6] (tasks/configmap-secret/managing-secret-using-kubectl.md) A `Secret` can contain user credentials required by Pods to access a database.
[m7] (tasks/configmap-secret/managing-secret-using-kubectl.md) You can view a description of the `Secret`:
[m8] (tasks/configmap-secret/managing-secret-using-kubectl.md) of a `Secret` by default.
[m9] (tasks/configmap-secret/managing-secret-using-kubectl.md) This is to protect the `Secret` from being exposed
[m10] (tasks/configmap-secret/managing-secret-using-kustomize.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents of a `Secret` by
[m11] (tasks/configmap-secret/managing-secret-using-kustomize.md) This is to protect the `Secret` from being exposed accidentally to an onlooker,

### candidate_id: 431c03c6d8478c94

Term: `Service`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/overview.md) *This does imply an ordering requirement* - any `Service` that a `Pod` wants to access must be created before the `Pod` itself, or else the environment variables will not be populated.
[m2] (concepts/overview/working-with-objects/common-labels.md) Consider the case for a simple stateless service deployed using `Deployment` and `Service` objects.
[m3] (concepts/overview/working-with-objects/common-labels.md) The `Service` is used to expose the application.
[m4] (concepts/overview/working-with-objects/common-labels.md) The `Service` is used to expose WordPress:
[m5] (concepts/overview/working-with-objects/common-labels.md) The `Service` is used to expose MySQL as part of WordPress:
[m6] (concepts/overview/working-with-objects/common-labels.md) With the MySQL `StatefulSet` and `Service` you'll notice information about both MySQL and WordPress, the broader application, are included.
[m7] (concepts/services-networking/network-policies.md) combinations of network plugin, cloud provider, `Service` implementation, etc.
[m8] (concepts/services-networking/network-policies.md) For egress, this means that connections from pods to `Service` IPs that get rewritten to
[m9] (concepts/services-networking/service.md) You can specify your own cluster IP address as part of a `Service` creation
[m10] (concepts/services-networking/service.md) records (addresses) that point directly to the `Pods` backing the `Service`.
[m11] (concepts/workloads/_index.md) a [`Service`]() or, for web application only,
[m12] (reference/using-api/api-concepts.md) * For the `Service` resource: Ports or IPs that kube-apiserver assigns to v1.Service objects
[m13] (tasks/debug-application-cluster/debug-application.md) to make sure that your `Service` is running, has `Endpoints`, and your `Pods` are

### candidate_id: 74689c8e4c253a11

Term: `ServiceAccount`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/access-authn-authz/admission-controllers.md) We strongly recommend using this admission controller if you intend to make use of Kubernetes `ServiceAccount` objects.
[m2] (reference/access-authn-authz/authentication.md) associated with pods running in the cluster through the `ServiceAccount`
[m3] (reference/access-authn-authz/service-accounts-admin.md) - A `ServiceAccount` admission controller
[m4] (reference/access-authn-authz/service-accounts-admin.md) - A `ServiceAccount` controller
[m5] (reference/access-authn-authz/service-accounts-admin.md) If the pod does not have a `ServiceAccount` set, it sets the `ServiceAccount` to `default`.
[m6] (reference/access-authn-authz/service-accounts-admin.md) It ensures that the `ServiceAccount` referenced by the pod exists, and otherwise rejects it.
[m7] (reference/access-authn-authz/service-accounts-admin.md) If the pod does not contain any `ImagePullSecrets`, then `ImagePullSecrets` of the `ServiceAccount` are added to the pod.
[m8] (reference/setup-tools/kubeadm/implementation-details.md) - [`ServiceAccount`]() to enforce service account automation

### candidate_id: 70b26fcb9be4f65e

Term: `StatefulSet`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/common-labels.md) MySQL is exposed as a `StatefulSet` with metadata for both it and the larger application it belongs to:
[m2] (concepts/overview/working-with-objects/common-labels.md) With the MySQL `StatefulSet` and `Service` you'll notice information about both MySQL and WordPress, the broader application, are included.
[m3] (concepts/workloads/_index.md) * [`StatefulSet`]() lets you
[m4] (concepts/workloads/_index.md) records data persistently, you can run a `StatefulSet` that matches each `Pod` with a
[m5] (concepts/workloads/_index.md) `Pods` for that `StatefulSet`, can replicate data to other `Pods` in the same `StatefulSet`
[m6] (tutorials/stateful-application/cassandra.md) The `StatefulSet` resource deploys Pods sequentially.
[m7] (tutorials/stateful-application/zookeeper.md) The `StatefulSet` controller generates a `PersistentVolumeClaim` for each Pod in
[m8] (tutorials/stateful-application/zookeeper.md) the `StatefulSet`.
[m9] (tutorials/stateful-application/zookeeper.md) Use the following command to get the `StatefulSet`'s `PersistentVolumeClaims`.
[m10] (tutorials/stateful-application/zookeeper.md) When the `StatefulSet` recreated its Pods, it remounts the Pods' PersistentVolumes.
[m11] (tutorials/stateful-application/zookeeper.md) The `volumeMounts` section of the `StatefulSet`'s container `template` mounts the PersistentVolumes in the ZooKeeper servers' data directories.
[m12] (tutorials/stateful-application/zookeeper.md) When a Pod in the `zk` `StatefulSet` is (re)scheduled, it will always have the
[m13] (tutorials/stateful-application/zookeeper.md) Use the command below to get the logging configuration from one of Pods in the `zk` `StatefulSet`.
[m14] (tutorials/stateful-application/zookeeper.md) The `zk` `StatefulSet`'s Pod `template` contains a `SecurityContext`.
[m15] (tutorials/stateful-application/zookeeper.md) The `zk` `StatefulSet` is configured to use the `RollingUpdate` update strategy.
[m16] (tutorials/stateful-application/zookeeper.md) For Pods in a `StatefulSet`, the only appropriate `RestartPolicy` is Always, and this
[m17] (tutorials/stateful-application/zookeeper.md) In another terminal watch the Pods in the `zk` `StatefulSet` with the following command.
[m18] (tutorials/stateful-application/zookeeper.md) The Pod `template` for the `zk` `StatefulSet` specifies a liveness probe.
[m19] (tutorials/stateful-application/zookeeper.md) By default, Kubernetes may co-locate Pods in a `StatefulSet` on the same node.
[m20] (tutorials/stateful-application/zookeeper.md) Use the command below to get the nodes for Pods in the `zk` `StatefulSet`.
[m21] (tutorials/stateful-application/zookeeper.md) All of the Pods in the `zk` `StatefulSet` are deployed on different nodes.
[m22] (tutorials/stateful-application/zookeeper.md) This is because the Pods in the `zk` `StatefulSet` have a `PodAntiAffinity` specified.
[m23] (tutorials/stateful-application/zookeeper.md) `zk` `StatefulSet` can be unavailable at any time.
[m24] (tutorials/stateful-application/zookeeper.md) In one terminal, use this command to watch the Pods in the `zk` `StatefulSet`.
[m25] (tutorials/stateful-application/zookeeper.md) Keep watching the `StatefulSet`'s Pods in the first terminal and drain the node on which
[m26] (tutorials/stateful-application/zookeeper.md) The `zk-1` Pod cannot be scheduled because the `zk` `StatefulSet` contains a `PodAntiAffinity` rule preventing

### candidate_id: 0ef18e1bd058bb3a

Term: `StorageClass`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/storage/dynamic-provisioning.md) The implementation of dynamic volume provisioning is based on the API object `StorageClass`
[m2] (concepts/storage/dynamic-provisioning.md) `StorageClass` objects as needed, each specifying a *volume plugin* (aka
[m3] (concepts/storage/dynamic-provisioning.md) this field must match the name of a `StorageClass` configured by the
[m4] (concepts/storage/dynamic-provisioning.md) - Marking one `StorageClass` object as *default*;
[m5] (concepts/storage/dynamic-provisioning.md) An administrator can mark a specific `StorageClass` as default by adding the
[m6] (concepts/storage/dynamic-provisioning.md) When a default `StorageClass` exists in a cluster and a user creates a
[m7] (concepts/storage/volume-snapshots.md) These attributes may differ among snapshots taken from the same volume on the storage system and therefore cannot be expressed by using the same `StorageClass` of a `PersistentVolumeClaim`.
[m8] (reference/access-authn-authz/admission-controllers.md) must revisit their `StorageClass` objects and mark only one as default.
[m9] (reference/access-authn-authz/admission-controllers.md) This admission controller prevents resizing of all claims by default unless a claim's `StorageClass`
[m10] (reference/access-authn-authz/admission-controllers.md) For example: all `PersistentVolumeClaim`s created from the following `StorageClass` support volume expansion:

### candidate_id: 91a29670dc6a9d1f

Term: `SubjectAccessReview`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/access-authn-authz/authorization.md) * `SubjectAccessReview` - Access review for any user, not just the current one.
[m2] (reference/access-authn-authz/authorization.md) * `LocalSubjectAccessReview` - Like `SubjectAccessReview` but restricted to a specific namespace.
[m3] (reference/access-authn-authz/webhook.md) serialized `authorization.k8s.io/v1beta1` `SubjectAccessReview` object describing the
[m4] (reference/using-api/api-concepts.md) A smaller number of API resource types are "virtual" - they often represent operations rather than objects, such as a permission check (use a POST with a JSON-encoded body of `SubjectAccessReview` to the `subjectaccessreviews` resource).
[m5] (tasks/extend-kubernetes/configure-aggregation-layer.md) In order for the extension apiserver to be authorized itself to submit the `SubjectAccessReview` request to the Kubernetes apiserver, it needs the correct permissions.
[m6] (tasks/extend-kubernetes/configure-aggregation-layer.md) If the `SubjectAccessReview` passes, the extension apiserver executes the request.

### candidate_id: 625eee699c0118ae

Term: `Terminating`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) being in the `Terminating` or `Unknown` state.
[m2] (concepts/containers/container-lifecycle-hooks.md) the Pod's phase will be `Terminating` and remain there until the Pod is
[m3] (concepts/policy/resource-quotas.md) | `Terminating` | Match pods where `.spec.activeDeadlineSeconds >= 0` |
[m4] (concepts/policy/resource-quotas.md) The `Terminating`, `NotTerminating`, `NotBestEffort` and `PriorityClass`
[m5] (concepts/policy/resource-quotas.md) Note that you cannot specify both the `Terminating` and the `NotTerminating`
[m6] (concepts/policy/resource-quotas.md) * `Terminating`
[m7] (concepts/services-networking/endpoint-slices.md) `Terminating` is a condition that indicates whether an endpoint is terminating.
[m8] (concepts/storage/persistent-volumes.md) You can see that a PVC is protected when the PVC's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pvc-protection`:
[m9] (concepts/storage/persistent-volumes.md) You can see that a PV is protected when the PV's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pv-protection` too:
[m10] (tasks/administer-cluster/namespaces.md) * `Terminating` the namespace is being deleted, and can not be used for new objects
[m11] (tasks/administer-cluster/namespaces.md) Keep in mind that if you specify a nonexistent finalizer, the namespace will be created but will get stuck in the `Terminating` state if the user tries to delete it.
[m12] (tasks/administer-cluster/namespaces.md) This delete is asynchronous, so for a time you will see the namespace in the `Terminating` state.
[m13] (tasks/debug-application-cluster/debug-stateful-set.md) If you find that any Pods listed are in `Unknown` or `Terminating` state for an extended period of time,

### candidate_id: c8839bdb87e02a59

Term: `True`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) | `Ready` | `True` if the node is healthy and ready to accept pods, `False` if the node is not healthy and is not accepting pods, and `Unknown` if the node controller has not heard from the node in the last `node-monitor-grace-period` (default is 40 seconds) |
[m2] (concepts/architecture/nodes.md) | `DiskPressure` | `True` if pressure exists on the disk size--that is, if the disk capacity is low; otherwise `False` |
[m3] (concepts/architecture/nodes.md) | `MemoryPressure` | `True` if pressure exists on the node memory--that is, if the node memory is low; otherwise `False` |
[m4] (concepts/architecture/nodes.md) | `PIDPressure` | `True` if pressure exists on the processes—that is, if there are too many processes on the node; otherwise `False` |
[m5] (concepts/architecture/nodes.md) | `NetworkUnavailable` | `True` if the network for the node is not correctly configured, otherwise `False` |
[m6] (concepts/services-networking/endpoint-slices.md) condition set to `True` should have this EndpointSlice condition also set to `true`.
[m7] (concepts/workloads/pods/pod-lifecycle.md) `status` | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
[m8] (concepts/workloads/pods/pod-lifecycle.md) * All conditions specified in `readinessGates` are `True`.

### candidate_id: 75d02ab2676e70dd

Term: `Type`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/services-networking/connect-applications-service.md) Let's now recreate the Service to use a cloud load balancer, just change the `Type` of `my-nginx` Service from `NodePort` to `LoadBalancer`:
[m2] (concepts/services-networking/service.md) `Type` values and their behaviors are:
[m3] (concepts/services-networking/service.md) The `Type` field is designed as nested functionality - each level adds to the
[m4] (tasks/administer-cluster/kubeadm/adding-windows-nodes.md) Note: To use L2Bridge/Host-gateway mode instead change the value of `Type` to `"host-gw"` and omit `VNI` and `Port`.

### candidate_id: 4b41eca3c265195e

Term: `UID`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/overview/working-with-objects/kubernetes-objects.md) * `metadata` - Data that helps uniquely identify the object, including a `name` string, `UID`, and optional `namespace`
[m2] (reference/using-api/api-concepts.md) * `UID`: uniquely identifies the object and is randomly generated (non-deterministic)
[m3] (tasks/administer-cluster/reconfigure-kubelet.md) information to choose a specific config version - typically a `UID` and `ResourceVersion`.
[m4] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Attempted changes to `name`, `UID` and `namespace` are rejected and fail the request

### candidate_id: 87d9c7f8f0000175

Term: `Unknown`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/architecture/nodes.md) | `Ready` | `True` if the node is healthy and ready to accept pods, `False` if the node is not healthy and is not accepting pods, and `Unknown` if the node controller has not heard from the node in the last `node-monitor-grace-period` (default is 40 seconds) |
[m2] (concepts/architecture/nodes.md) If the Status of the Ready condition remains `Unknown` or `False` for longer than the `pod-eviction-timeout` (an argument passed to the kube-controller-manager), all the Pods on the node are scheduled for deletion by the node controller.
[m3] (concepts/architecture/nodes.md) being in the `Terminating` or `Unknown` state.
[m4] (concepts/scheduling-eviction/taint-and-toleration.md) This corresponds to the NodeCondition `Ready` being "`Unknown`".
[m5] (concepts/workloads/pods/pod-lifecycle.md) `Unknown` | For some reason the state of the Pod could not be obtained.
[m6] (concepts/workloads/pods/pod-lifecycle.md) `status` | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
[m7] (concepts/workloads/pods/pod-lifecycle.md) * `Unknown`: The diagnostic failed, so no action should be taken.
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) * `Unknown`: no information is known about the side effects of calling the webhook.
[m9] (reference/access-authn-authz/extensible-admission-controllers.md) * In `admissionregistration.k8s.io/v1beta1`, `sideEffects` may be set to `Unknown`, `None`, `Some`, or `NoneOnDryRun`, and defaults to `Unknown`.
[m10] (tasks/debug-application-cluster/debug-stateful-set.md) If you find that any Pods listed are in `Unknown` or `Terminating` state for an extended period of time,
[m11] (tasks/run-application/force-delete-stateful-set-pod.md) If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:

### candidate_id: 8ee7ee9c90d265d3

Term: `ValidatingWebhookConfiguration`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (reference/access-authn-authz/admission-controllers.md) `ValidatingWebhookConfiguration` object in the `admissionregistration.k8s.io/v1beta1`
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) The following is an example `ValidatingWebhookConfiguration`, a mutating webhook configuration is similar.
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) To register admission webhooks, create `MutatingWebhookConfiguration` or `ValidatingWebhookConfiguration` API objects.
[m4] (reference/access-authn-authz/extensible-admission-controllers.md) The name of a `MutatingWebhookConfiguration` or a `ValidatingWebhookConfiguration` object must be a valid
[m5] (setup/release/version-skew-policy.md) * `ValidatingWebhookConfiguration` and `MutatingWebhookConfiguration` objects are updated to include any new versions of REST resources added in ** ** (or use the [`matchPolicy: Equivalent` option]() available in v1.15+)

### candidate_id: 5c7ec3ec0234aa42

Term: `WaitForFirstConsumer`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/storage/ephemeral-volumes.md) tentatively scheduled onto a node (`WaitForFirstConsumer` volume
[m2] (concepts/storage/storage-capacity.md) uses `WaitForFirstConsumer` [volume binding
[m3] (concepts/storage/storage-capacity.md) When a node has been selected for a Pod with `WaitForFirstConsumer`
[m4] (concepts/storage/storage-classes.md) A cluster administrator can address this issue by specifying the `WaitForFirstConsumer` mode which
[m5] (concepts/storage/storage-classes.md) The following plugins support `WaitForFirstConsumer` with dynamic provisioning:
[m6] (concepts/storage/storage-classes.md) The following plugins support `WaitForFirstConsumer` with pre-created PersistentVolume binding:
[m7] (concepts/storage/storage-classes.md) When a cluster operator specifies the `WaitForFirstConsumer` volume binding mode, it is no longer necessary
[m8] (concepts/storage/storage-classes.md) specified by the `WaitForFirstConsumer` volume binding mode.
[m9] (concepts/storage/volumes.md) `volumeBindingMode` set to `WaitForFirstConsumer`.

### candidate_id: 4933916b9f082a95

Term: `Waiting`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/workloads/pods/pod-lifecycle.md) There are three possible container states: `Waiting`, `Running`, and `Terminated`.
[m2] (concepts/workloads/pods/pod-lifecycle.md) If a container is not in either the `Running` or `Terminated` state, it is `Waiting`.
[m3] (concepts/workloads/pods/pod-lifecycle.md) A container in the `Waiting` state is still running the operations it requires in
[m4] (concepts/workloads/pods/pod-lifecycle.md) When you use `kubectl` to query a Pod with a container that is `Waiting`, you also see
[m5] (tasks/debug-application-cluster/debug-application.md) If a Pod is stuck in the `Waiting` state, then it has been scheduled to a worker node, but it can't run on that machine.
[m6] (tasks/debug-application-cluster/debug-application.md) The most common cause of `Waiting` pods is a failure to pull the image.
[m7] (tasks/debug-application-cluster/debug-pod-replication-controller.md) If a pod is stuck in the `Waiting` state, then it has been scheduled to a
[m8] (tasks/debug-application-cluster/debug-pod-replication-controller.md) `Waiting` pods is a failure to pull the image.

### candidate_id: e8cde694936386d4

Term: `admin.conf`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `admin.conf` for the cluster admin and kubeadm itself
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) kubeconfig file for administration named `admin.conf`.
[m3] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) case, you can copy the `admin.conf` file to be accessible by some other user
[m4] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) The `admin.conf` file gives the user _superuser_ privileges over the cluster.
[m5] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) The command shows expiration/residual time for the client certificates in the `/etc/kubernetes/pki` folder and for the client certificate embedded in the KUBECONFIG files used by kubeadm (`admin.conf`, `controller-manager.conf` and `scheduler.conf`).

### candidate_id: d11409a1d04b2c35

Term: `all`  
Kind: inline_code/other

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-certs.md) You can renew all Kubernetes certificates using the `all` subcommand or renew them selectively.
[m2] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) You can create all required kubeconfig files by calling the `all` subcommand or call them individually.
[m3] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) You can use the `all` subcommand to run all `kubelet-finalize`
[m4] (reference/setup-tools/kubeadm/kubeadm-init-phase.md) You can install all the available addons with the `all` subcommand, or
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) `all`).
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) The following example adds `all` in the list of categories in the CustomResourceDefinition

### candidate_id: 0d508981eb9ae14b

Term: `allowVolumeExpansion`  
Kind: inline_code/camel_field

Sentences:

[m1] (concepts/storage/persistent-volumes.md) You can only expand a PVC if its storage class's `allowVolumeExpansion` field is set to true.
[m2] (concepts/storage/storage-classes.md) StorageClass has the field `allowVolumeExpansion` set to true.
[m3] (reference/access-authn-authz/admission-controllers.md) explicitly enables resizing by setting `allowVolumeExpansion` to `true`.

### candidate_id: 8f2a6d9866c107ae

Term: `alpha`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/overview.md) `alpha` | `kubectl alpha SUBCOMMAND [flags]` | List the available commands that correspond to alpha features, which are not enabled in Kubernetes clusters by default.
[m2] (reference/using-api/_index.md) - The version names contain `alpha` (for example, `v1alpha1`).
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) - If the strings `beta` or `alpha` follow the first numeric portion, they sorted
[m4] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) in that order, after the equivalent string without the `beta` or `alpha`
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) - If another number follows the `beta`, or `alpha`, those numbers are also

### candidate_id: aca057e494a8d823

Term: `and`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) Examples of _valid_ quantities are `3`, `3000m` and `3Ki`.
[m2] (concepts/overview/working-with-objects/field-selectors.md) You can use the `=`, `==`, and `!=` operators with field selectors (`=` and `==` mean the same thing).
[m3] (reference/access-authn-authz/certificate-signing-requests.md) approve` and `kubectl certificate deny` commands.
[m4] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) between `1` and `1500m`, or `1` and `1.5` when written in decimal notation.
[m5] (tasks/tls/managing-tls-in-a-cluster.md) approve` and `kubectl certificate deny` commands.

### candidate_id: 665e5d01f0ae9166

Term: `annotations`  
Kind: inline_code/other

Sentences:

[m1] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) other than `labels` and `annotations`.
[m2] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) The second element specifies that the value of the Pod's `annotations`
[m3] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) field should be stored in a file named `annotations`.
[m4] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) The output shows the contents of the `labels` file and the `annotations` file:
[m5] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) Similarly, view the `annotations` file:
[m6] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) In the output, you can see that the `labels` and `annotations` files
[m7] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) `labels` and `annotations` are symbolic links.
[m8] (tasks/manage-kubernetes-objects/declarative-config.md) `annotations`,`spec` and `metadata` are all maps.

### candidate_id: 69b225b760a6aacb

Term: `app`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) For instance, different applications would use different values for the `app` label, but a multi-tier application, such as the [guestbook example](), would additionally need to distinguish each tier.
[m2] (tutorials/stateful-application/zookeeper.md) Kubernetes Scheduler that it should never co-locate two Pods which have `app` label
[m3] (tutorials/stateless-application/guestbook-logs-metrics-with-elk.md) This configures Filebeat to apply the Filebeat module `redis` when a container is detected with a label `app` containing the string `redis`.

### candidate_id: ae632b615193c12e

Term: `apply`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) This is equivalent to first `get` the resource, edit it in text editor, and then `apply` the resource with the updated version:
[m2] (concepts/configuration/overview.md) This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.
[m3] (reference/kubectl/cheatsheet.md) `apply` manages applications through files defining Kubernetes resources.
[m4] (reference/kubectl/overview.md) `apply` | `kubectl apply -f FILENAME [flags]`| Apply a configuration change to a resource from a file or stdin.
[m5] (reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md) Phases for other `kubeadm upgrade` sub-commands such as `apply`, could be added in the
[m6] (tasks/manage-kubernetes-objects/declarative-config.md) preview of what changes `apply` will make.

