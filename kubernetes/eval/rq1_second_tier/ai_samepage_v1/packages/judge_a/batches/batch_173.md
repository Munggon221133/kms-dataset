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
{"batch": "batch_173", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_173". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: All requirements from both matchLabels and matchExpressions are ANDed together and must all be satisfied to match.
Old value: ANDed together
New value: ORed together (an object matches if at least one requirement is satisfied)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -230,3 +230,3 @@
 
-`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. All of the requirements, from both `matchLabels` and `matchExpressions` are ANDed together -- they must all be satisfied in order to match.
+`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. The requirements from both `matchLabels` and `matchExpressions` are ORed together -- an object matches if at least one of them is satisfied. Starting with Kubernetes v1.21, requirements are ORed together; earlier releases ANDed them, and the AND behavior is no longer supported.
 
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
Note:
Kubernetes takes no action on a stalled Deployment other than to report a status condition with
`Reason=ProgressDeadlineExceeded`. Higher level orchestrators can take advantage of it and act accordingly, for
example, rollback the Deployment to its previous version.
UNIT TEXT:
<<<
Note:
If you pause a Deployment, Kubernetes does not check progress against your specified deadline.
You can safely pause a Deployment in the middle of a rollout and resume without triggering
the condition for exceeding the deadline.
>>>
Context after:
You may experience transient errors with your Deployments, either due to a low timeout that you have set or
due to any other kind of error that can be treated as transient. For example, let's suppose you have
insufficient quota. If you describe the Deployment you will notice the following section:

----- UNIT 2 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Interlude: built-in node labels
Type: paragraph
Context before:
In addition to labels you [attach](#step-one-attach-label-to-the-node), nodes come pre-populated
with a standard set of labels. See [Well-Known Labels, Annotations and Taints](/docs/reference/kubernetes-api/labels-annotations-taints/) for a list of these.
UNIT TEXT:
<<<
Note:
The value of these labels is cloud provider specific and is not guaranteed to be reliable.
For example, the value of `kubernetes.io/hostname` may be the same as the Node name in some environments
and a different value in other environments.
>>>

----- UNIT 3 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Volume Mode
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.18" state="stable"]]
UNIT TEXT:
<<<
Kubernetes supports two `volumeModes` of PersistentVolumes: `Filesystem` and `Block`.
>>>
Context after:
`volumeMode` is an optional API parameter.
`Filesystem` is the default mode used when `volumeMode` parameter is omitted.

----- UNIT 4 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Affinity and anti-affinity > Node affinity > Node affinity per scheduling profile
Type: code_block
Context before:
When configuring multiple [scheduling profiles](/docs/reference/scheduling/config/#multiple-profiles), you can associate
a profile with a Node affinity, which is useful if a profile only applies to a specific set of Nodes.
To do so, add an `addedAffinity` to the args of the [`NodeAffinity` plugin](/docs/reference/scheduling/config/#scheduling-plugins)
in the [scheduler configuration](/docs/reference/scheduling/config/). For example:
UNIT TEXT:
<<<
```yaml
apiVersion: kubescheduler.config.k8s.io/v1beta1
kind: KubeSchedulerConfiguration

profiles:
  - schedulerName: default-scheduler
  - schedulerName: foo-scheduler
    pluginConfig:
      - name: NodeAffinity
        args:
          addedAffinity:
            requiredDuringSchedulingIgnoredDuringExecution:
              nodeSelectorTerms:
              - matchExpressions:
                - key: scheduler-profile
                  operator: In
                  values:
                  - foo
```
>>>
Context after:
The `addedAffinity` is applied to all Pods that set `.spec.schedulerName` to `foo-scheduler`, in addition to the
NodeAffinity specified in the PodSpec.
That is, in order to match the Pod, Nodes need to satisfy `addedAffinity` and the Pod's `.spec.NodeAffinity`.

----- UNIT 5 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Writing Portable Configuration
Type: paragraph
UNIT TEXT:
<<<
If you're writing configuration templates or examples that run on a wide range of clusters
and need persistent storage, it is recommended that you use the following pattern:
>>>
Context after:
- Include PersistentVolumeClaim objects in your bundle of config (alongside
  Deployments, ConfigMaps, etc).
- Do not include PersistentVolume objects in the config, since the user instantiating
  the config may not have permission to create PersistentVolumes.
- Give the user the option of providing a storage class name when instantiating
  the template.
  - If the user provides a storage class name, put that value into the
    `persistentVolumeClaim.storageClassName` field.
    This will cause the PVC to match the right storage
    class if the cluster has StorageClasses enabled by the admin.

----- UNIT 6 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
```shell
echo $?
```
UNIT TEXT:
<<<
```
1
```
>>>

----- UNIT 7 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Class
Type: paragraph
Context before:
ault-class` equal to `true` in
  a StorageClass object. If the administrator does not specify a default, the
  cluster responds to PVC creation as if the admission plugin were turned off. If
  more than one default is specified, the admission plugin forbids the creation of
  all PVCs.
* If the admission plugin is turned off, there is no notion of a default
  StorageClass. All PVCs that have no `storageClassName` can be bound only to PVs that
  have no class. In this case, the PVCs that have no `storageClassName` are treated the
  same way as PVCs that have their `storageClassName` set to `""`.
UNIT TEXT:
<<<
Depending on installation method, a default StorageClass may be deployed
to a Kubernetes cluster by addon manager during installation.
>>>
Context after:
When a PVC specifies a `selector` in addition to requesting a StorageClass,
the requirements are ANDed together: only a PV of the requested class and with
the requested labels may be bound to the PVC.

----- UNIT 8 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Strategy > Rolling Update Deployment > Max Unavailable
Type: paragraph
UNIT TEXT:
<<<
`.spec.strategy.rollingUpdate.maxUnavailable` is an optional field that specifies the maximum number
of Pods that can be unavailable during the update process. The value can be an absolute number (for example, 5)
or a percentage of desired Pods (for example, 10%). The absolute number is calculated from percentage by
rounding down. The value cannot be 0 if `.spec.strategy.rollingUpdate.maxSurge` is 0. The default value is 25%.
>>>
Context after:
For example, when this value is set to 30%, the old ReplicaSet can be scaled down to 70% of desired
Pods immediately when the rolling update starts. Once new Pods are ready, old ReplicaSet can be scaled
down further, followed by scaling up the new ReplicaSet, ensuring that the total number of Pods available
at all times during the update is at least 70% of the desired Pods.

----- UNIT 9 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Using
Type: paragraph
UNIT TEXT:
<<<
Pods use claims as volumes. The cluster inspects the claim to find the bound volume and mounts that volume for a Pod. For volumes that support multiple access modes, the user specifies which mode is desired when using their claim as a volume in a Pod.
>>>
Context after:
Once a user has a claim and that claim is bound, the bound PV belongs to the user for as long as they need it. Users schedule Pods and access their claimed PVs by including a `persistentVolumeClaim` section in a Pod's `volumes` block. See [Claims As Volumes](#claims-as-volumes) for more details on this.

----- UNIT 10 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Volume Snapshot and Restore Volume from Snapshot Support
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.20" state="stable"]]
>>>
Context after:
Volume snapshots only support the out-of-tree CSI volume plugins. For details, see [Volume Snapshots](/docs/concepts/storage/volume-snapshots/).
In-tree volume plugins are deprecated. You can read about the deprecated volume plugins in the [Volume Plugin FAQ](https://github.com/kubernetes/community/blob/master/sig-storage/volume-plugin-faq.md).

----- UNIT 11 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Volume Mode
Type: paragraph
Context before:
`volumeMode` is an optional API parameter.
`Filesystem` is the default mode used when `volumeMode` parameter is omitted.
UNIT TEXT:
<<<
A volume with `volumeMode: Filesystem` is *mounted* into Pods into a directory. If the volume
is backed by a block device and the device is empty, Kuberneretes creates a filesystem
on the device before mounting it for the first time.
>>>
Context after:
You can set the value of `volumeMode` to `Block` to use a volume as a raw block device.
Such volume is presented into a Pod as a block device, without any filesystem on it.
This mode is useful to provide a Pod the fastest possible way to access a volume, without
any filesystem layer between the Pod and the volume. On the other hand, the application
running in the Pod must know how to handle a raw block device.
See [Raw Block Volume Support](#raw-block-volume-support)
for an example on how to use a volume with `volumeMode: Block` in a Pod.

----- UNIT 12 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment
Type: paragraph
Context before:
Note:
You must specify an appropriate selector and Pod template labels in a Deployment
(in this case, `app: nginx`).
UNIT TEXT:
<<<
Do not overlap labels or selectors with other controllers (including other Deployments and StatefulSets). Kubernetes doesn't stop you from overlapping, and if multiple controllers have overlapping selectors those controllers might conflict and behave unexpectedly.
>>>

----- UNIT 13 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment > Label selector updates
Type: paragraph
UNIT TEXT:
<<<
It is generally discouraged to make label selector updates and it is suggested to plan your selectors up front.
In any case, if you need to perform a label selector update, exercise great caution and make sure you have grasped
all of the implications.
>>>
Context after:
Note:
In API version `apps/v1`, a Deployment's label selector is immutable after it gets created.

----- UNIT 14 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Expanding Persistent Volumes Claims > Resizing a volume containing a file system
Type: paragraph
Context before:
When a volume contains a file system, the file system is only resized when a new Pod is using
the PersistentVolumeClaim in `ReadWrite` mode. File system expansion is either done when a Pod is starting up
or when a Pod is running and the underlying file system supports online expansion.
UNIT TEXT:
<<<
FlexVolumes allow resize if the driver is set with the `RequiresFSResize` capability to `true`.
The FlexVolume can be resized on Pod restart.
>>>

----- UNIT 15 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Min Ready Seconds
Type: paragraph
UNIT TEXT:
<<<
`.spec.minReadySeconds` is an optional field that specifies the minimum number of seconds for which a newly
created Pod should be ready without any of its containers crashing, for it to be considered available.
This defaults to 0 (the Pod will be considered available as soon as it is ready). To learn more about when
a Pod is considered ready, see [Container Probes](/docs/concepts/workloads/pods/pod-lifecycle/#container-probes).
>>>

----- UNIT 16 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Clean up Policy
Type: paragraph
Context before:
You can set `.spec.revisionHistoryLimit` field in a Deployment to specify how many old ReplicaSets for
this Deployment you want to retain. The rest will be garbage-collected in the background. By default,
it is 10.
UNIT TEXT:
<<<
Note:
Explicitly setting this field to 0, will result in cleaning up all the history of your Deployment
thus that Deployment will not be able to roll back.
>>>

----- UNIT 17 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Reclaiming > Delete
Type: paragraph
UNIT TEXT:
<<<
For volume plugins that support the `Delete` reclaim policy, deletion removes both the PersistentVolume object from Kubernetes, as well as the associated storage asset in the external infrastructure, such as an AWS EBS, GCE PD, Azure Disk, or Cinder volume. Volumes that were dynamically provisioned inherit the [reclaim policy of their StorageClass](#reclaim-policy), which defaults to `Delete`. The administrator should configure the StorageClass according to users' expectations; otherwise, the PV must be edited or patched after it is created. See [Change the Reclaim Policy of a PersistentVolume](/docs/tasks/administer-cluster/change-pv-reclaim-policy/).
>>>

----- UNIT 18 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
deployment.apps/nginx-deployment patched
```
>>>
Context after:
Once the deadline has been exceeded, the Deployment controller adds a DeploymentCondition with the following
attributes to the Deployment's `.status.conditions`:

----- UNIT 19 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Raw Block Volume Support
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="stable"]]
>>>
Context after:
The following volume plugins support raw block volumes, including dynamic provisioning where
applicable:

----- UNIT 20 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Node Affinity
Type: paragraph
UNIT TEXT:
<<<
Note:
For most volume types, you do not need to set this field. It is automatically populated for [AWS EBS](/docs/concepts/storage/volumes/#awselasticblockstore), [GCE PD](/docs/concepts/storage/volumes/#gcepersistentdisk) and [Azure Disk](/docs/concepts/storage/volumes/#azuredisk) volume block types. You need to explicitly set this for [local](/docs/concepts/storage/volumes/#local) volumes.
>>>
Context after:
A PV can specify [node affinity](/docs/reference/generated/kubernetes-api/[[param "version"]]/#volumenodeaffinity-v1-core) to define constraints that limit what nodes this volume can be accessed from. Pods that use a PV will only be scheduled to nodes that are selected by the node affinity.

----- UNIT 21 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > LIST and WATCH filtering
Type: paragraph
Context before:
```shell
kubectl get pods -l 'environment in (production),tier in (frontend)'
```
UNIT TEXT:
<<<
As already mentioned _set-based_ requirements are more expressive.  For instance, they can implement the _OR_ operator on values:
>>>
Context after:
```shell
kubectl get pods -l 'environment in (production, qa)'
```

----- UNIT 22 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Mount Options
Type: paragraph
UNIT TEXT:
<<<
A Kubernetes administrator can specify additional mount options for when a Persistent Volume is mounted on a node.
>>>
Context after:
Note:
Not all Persistent Volume types support mount options.

----- UNIT 23 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > Motivation
Type: paragraph
Context before:
Service deployments and batch processing pipelines are often multi-dimensional entities (e.g., multiple partitions or deployments, multiple release tracks, multiple tiers, multiple micro-services per tier). Management often requires cross-cutting operations, which breaks encapsulation of strictly hierarchical representations, especially rigid hierarchies determined by the infrastructure rather than by users.
UNIT TEXT:
<<<
Example labels:
>>>
Context after:
* `"release" : "stable"`, `"release" : "canary"`
   * `"environment" : "dev"`, `"environment" : "qa"`, `"environment" : "production"`
   * `"tier" : "frontend"`, `"tier" : "backend"`, `"tier" : "cache"`
   * `"partition" : "customerA"`, `"partition" : "customerB"`
   * `"track" : "daily"`, `"track" : "weekly"`

----- UNIT 24 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects > Service and ReplicationController
Type: paragraph
Context before:
```yaml
selector:
    component: redis
```
UNIT TEXT:
<<<
this selector (respectively in `json` or `yaml` format) is equivalent to `component=redis` or `component in (redis)`.
>>>

----- UNIT 25 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Volume Cloning > Create PersistentVolumeClaim from an existing PVC
Type: code_block
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: cloned-pvc
spec:
  storageClassName: my-csi-plugin
  dataSource:
    name: existing-src-pvc-name
    kind: PersistentVolumeClaim
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```
>>>

----- UNIT 26 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > nodeSelector > Step One: Attach label to the node
Type: paragraph
Context before:
Run `kubectl get nodes` to get the names of your cluster's nodes. Pick out the one that you want to add a label to, and then run `kubectl label nodes <node-name> <label-key>=<label-value>` to add a label to the node you've chosen. For example, if my node name is 'kubernetes-foo-node-1.c.a-robinson.internal' and my desired label is 'disktype=ssd', then I can run `kubectl label nodes kubernetes-foo-node-1.c.a-robinson.internal disktype=ssd`.
UNIT TEXT:
<<<
You can verify that it worked by re-running `kubectl get nodes --show-labels` and checking that the node now has a label. You can also use `kubectl describe node "nodename"` to see the full list of labels of the given node.
>>>

----- UNIT 27 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Provisioning > Dynamic
Type: paragraph
UNIT TEXT:
<<<
When none of the static PVs the administrator created match a user's PersistentVolumeClaim,
the cluster may try to dynamically provision a volume specially for the PVC.
This provisioning is based on StorageClasses: the PVC must request a
[storage class](/docs/concepts/storage/storage-classes/) and
the administrator must have created and configured that class for dynamic
provisioning to occur. Claims that request the class `""` effectively disable
dynamic provisioning for themselves.
>>>
Context after:
To enable dynamic storage provisioning based on storage class, the cluster administrator
needs to enable the `DefaultStorageClass` [admission controller](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
on the API server. This can be done, for example, by ensuring that `DefaultStorageClass` is
among the comma-delimited, ordered list of values for the `--enable-admission-plugins` flag of
the API server component. For more information on API server command-line flags,
check [kube-apiserver](/docs/admin/kube-apiserver/) documentation.

----- UNIT 28 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Access Modes
Type: table
Context before:
> __Important!__ A volume can only be mounted using one access mode at a time, even if it supports many. For example, a GCEPersistentDisk can be mounted as ReadWriteOnce by a single node or ReadOnlyMany by many nodes, but not at the same time.
UNIT TEXT:
<<<
| Volume Plugin | ReadWriteOnce | ReadOnlyMany | ReadWriteMany|
| :--- | :---: | :---: | :---: |
| AWSElasticBlockStore | &#x2713; | - | - |
| AzureFile | &#x2713; | &#x2713; | &#x2713; |
| AzureDisk | &#x2713; | - | - |
| CephFS | &#x2713; | &#x2713; | &#x2713; |
| Cinder | &#x2713; | - | - |
| CSI | depends on the driver | depends on the driver | depends on the driver |
| FC | &#x2713; | &#x2713; | - |
| FlexVolume | &#x2713; | &#x2713; | depends on the driver |
| Flocker | &#x2713; | - | - |
| GCEPersistentDisk | &#x2713; | &#x2713; | - |
| Glusterfs | &#x2713; | &#x2713; | &#x2713; |
| HostPath | &#x2713; | - | - |
| iSCSI | &#x2713; | &#x2713; | - |
| Quobyte | &#x2713; | &#x2713; | &#x2713; |
| NFS | &#x2713; | &#x2713; | &#x2713; |
| RBD | &#x2713; | &#x2713; | - |
| VsphereVolume | &#x2713; | - | - (works when Pods are collocated) |
| PortworxVolume | &#x2713; | - | &#x2713; |
| ScaleIO | &#x2713; | &#x2713; | - |
| StorageOS | &#x2713; | - | - |
>>>

----- UNIT 29 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Binding
Type: paragraph
Context before:
ith certain access modes. A control loop in the master watches for new PVCs, finds a matching PV (if possible), and binds them together. If a PV was dynamically provisioned for a new PVC, the loop will always bind that PV to the PVC. Otherwise, the user will always get at least what they asked for, but the volume may be in excess of what was requested. Once bound, PersistentVolumeClaim binds are exclusive, regardless of how they were bound. A PVC to PV binding is a one-to-one mapping, using a ClaimRef which is a bi-directional binding between the PersistentVolume and the PersistentVolumeClaim.
UNIT TEXT:
<<<
Claims will remain unbound indefinitely if a matching volume does not exist. Claims will be bound as matching volumes become available. For example, a cluster provisioned with many 50Gi PVs would not match a PVC requesting 100Gi. The PVC can be bound when a 100Gi PV is added to the cluster.
>>>

----- UNIT 30 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > Label selectors
Type: paragraph
Context before:
Note:
For some API types, such as ReplicaSets, the label selectors of two instances must not overlap within a namespace, or the controller can see that as conflicting instructions and fail to determine how many replicas should be present.
UNIT TEXT:
<<<
Caution:
For both equality-based and set-based conditions there is no logical _OR_ (`||`) operator. Ensure your filter statements are structured accordingly.
>>>

----- UNIT 31 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Class
Type: paragraph
Context before:
A claim can request a particular class by specifying the name of a
[StorageClass](/docs/concepts/storage/storage-classes/)
using the attribute `storageClassName`.
Only PVs of the requested class, ones with the same `storageClassName` as the PVC, can
be bound to the PVC.
UNIT TEXT:
<<<
PVCs don't necessarily have to request a class. A PVC with its `storageClassName` set
equal to `""` is always interpreted to be requesting a PV with no class, so it
can only be bound to PVs with no class (no annotation or one set equal to
`""`). A PVC with no `storageClassName` is not quite the same and is treated differently
by the cluster, depending on whether the
[`DefaultStorageClass` admission plugin](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
is turned on.
>>>
Context after:
* If the admission plugin is turned on, the administrator may specify a
  default StorageClass. All PVCs that have no `storageClassName` can be bound only to
  PVs of that default. Specifying a default StorageClass is done by setting the
  annotation `storageclass.kubernetes.io/is-default-class` equal to `true` in
  a StorageClass object. If the administrator does not specify a default, the
  cluster responds to PVC creation as if the admission plugin were turned off. If
  more than one default is specified, the admission plugin forbids the creation of
  all PVCs.
* If the admission plugin is 

----- UNIT 32 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Rolling Back a Deployment
Type: paragraph
Context before:
Sometimes, you may want to rollback a Deployment; for example, when the Deployment is not stable, such as crash looping.
By default, all of the Deployment's rollout history is kept in the system so that you can rollback anytime you want
(you can change that by modifying revision history limit).
UNIT TEXT:
<<<
Note:
A Deployment's revision is created when a Deployment's rollout is triggered. This means that the
new revision is created if and only if the Deployment's Pod template (`.spec.template`) is changed,
for example if you update the labels or container images of the template. Other updates, such as scaling the Deployment,
do not create a Deployment revision, so that you can facilitate simultaneous manual- or auto-scaling.
This means that when you roll back to an earlier revision, only the Deployment's Pod template part is
rolled back.
>>>
Context after:
* Suppose that you made a typo while updating the Deployment, by putting the image name as `nginx:1.161` instead of `nginx:1.16.1`:

    ```shell
    kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.161 --record=true
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment image updated
    ```

* The rollout gets stuck. You can verify it by checking the rollout status:

    ```shell
    kubectl rollout status deployment/nginx-deployment
    ```

    The output is similar to this:
    ```
    Waiting for rollout to finish: 1 out of 3 new repli

----- UNIT 33 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Affinity and anti-affinity > Node affinity > Node affinity per scheduling profile
Type: paragraph
Context before:
Since the `addedAffinity` is not visible to end users, its behavior might be unexpected to them. We
recommend to use node labels that have clear correlation with the profile's scheduler name.
UNIT TEXT:
<<<
Note:
The DaemonSet controller, which [creates Pods for DaemonSets](/docs/concepts/workloads/controllers/daemonset/#scheduled-by-default-scheduler)
is not aware of scheduling profiles. For this reason, it is recommended that you keep a scheduler profile, such as the
`default-scheduler`, without any `addedAffinity`. Then, the Daemonset's Pod template should use this scheduler name.
Otherwise, some Pods created by the Daemonset controller might remain unschedulable.
>>>

----- UNIT 34 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Reclaiming > Recycle
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pv-recycler
  namespace: default
spec:
  restartPolicy: Never
  volumes:
  - name: vol
    hostPath:
      path: /any/path/it/will/be/replaced
  containers:
  - name: pv-recycler
    image: "k8s.gcr.io/busybox"
    command: ["/bin/sh", "-c", "test -e /scrub && rm -rf /scrub/..?* /scrub/.[!.]* /scrub/*  && test -z \"$(ls -A /scrub)\" || exit 1"]
    volumeMounts:
    - name: vol
      mountPath: /scrub
```
UNIT TEXT:
<<<
However, the particular path specified in the custom recycler Pod template in the `volumes` part is replaced with the particular path of the volume that is being recycled.
>>>

----- UNIT 35 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Interlude: built-in node labels
Type: paragraph
UNIT TEXT:
<<<
In addition to labels you [attach](#step-one-attach-label-to-the-node), nodes come pre-populated
with a standard set of labels. See [Well-Known Labels, Annotations and Taints](/docs/reference/kubernetes-api/labels-annotations-taints/) for a list of these.
>>>
Context after:
Note:
The value of these labels is cloud provider specific and is not guaranteed to be reliable.
For example, the value of `kubernetes.io/hostname` may be the same as the Node name in some environments
and a different value in other environments.

----- UNIT 36 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Storage Object in Use Protection
Type: paragraph
Context before:
```shell
kubectl describe pvc hostpath
Name:          hostpath
Namespace:     default
StorageClass:  example-hostpath
Status:        Terminating
Volume:
Labels:        <none>
Annotations:   volume.beta.kubernetes.io/storage-class=example-hostpath
               volume.beta.kubernetes.io/storage-provisioner=example.com/hostpath
Finalizers:    [kubernetes.io/pvc-protection]
...
```
UNIT TEXT:
<<<
You can see that a PV is protected when the PV's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pv-protection` too:
>>>
Context after:
```shell
kubectl describe pv task-pv-volume
Name:            task-pv-volume
Labels:          type=local
Annotations:     <none>
Finalizers:      [kubernetes.io/pv-protection]
StorageClass:    standard
Status:          Terminating
Claim:
Reclaim Policy:  Delete
Access Modes:    RWO
Capacity:        1Gi
Message:
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /tmp/data
    HostPathType:
Events:            <none>
```

----- UNIT 37 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Expanding Persistent Volumes Claims > Recovering from Failure when Expanding Volumes
Type: paragraph
UNIT TEXT:
<<<
If expanding underlying storage fails, the cluster administrator can manually recover the Persistent Volume Claim (PVC) state and cancel the resize requests. Otherwise, the resize requests are continuously retried by the controller without administrator intervention.
>>>
Context after:
1. Mark the PersistentVolume(PV) that is bound to the PersistentVolumeClaim(PVC) with `Retain` reclaim policy.
2. Delete the PVC. Since PV has `Retain` reclaim policy - we will not lose any data when we recreate the PVC.
3. Delete the `claimRef` entry from PV specs, so as new PVC can bind to it. This should make the PV `Available`.
4. Re-create the PVC with smaller size than PV and set `volumeName` field of the PVC to the name of the PV. This should bind new PVC to existing PV.
5. Don't forget to restore the reclaim policy of the PV.

----- UNIT 38 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Selector
Type: paragraph
Context before:
In API version `apps/v1`, `.spec.selector` and `.metadata.labels` do not default to `.spec.template.metadata.labels` if not set. So they must be set explicitly. Also note that `.spec.selector` is immutable after creation of the Deployment in `apps/v1`.
UNIT TEXT:
<<<
A Deployment may terminate Pods whose labels match the selector if their template is different
from `.spec.template` or if the total number of such Pods exceeds `.spec.replicas`. It brings up new
Pods with `.spec.template` if the number of Pods is less than the desired number.
>>>
Context after:
Note:
You should not create other Pods whose labels match this selector, either directly, by creating
another Deployment, or by creating another controller such as a ReplicaSet or a ReplicationController. If you
do so, the first Deployment thinks that it created these other Pods. Kubernetes does not stop you from doing this.

----- UNIT 39 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Class
Type: paragraph
Context before:
Note:
Currently, a PVC with a non-empty `selector` can't have a PV dynamically provisioned for it.
UNIT TEXT:
<<<
In the past, the annotation `volume.beta.kubernetes.io/storage-class` was used instead
of `storageClassName` attribute. This annotation is still working; however,
it won't be supported in a future Kubernetes release.
>>>

----- UNIT 40 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Expanding Persistent Volumes Claims > Resizing an in-use PersistentVolumeClaim
Type: paragraph
Context before:
Note:
FlexVolume resize is possible only when the underlying driver supports resize.
UNIT TEXT:
<<<
Note:
Expanding EBS volumes is a time-consuming operation. Also, there is a per-volume quota of one modification every 6 hours.
>>>

Now answer with 40 JSON lines, n = 1..40.