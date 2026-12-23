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
{"batch": "batch_111", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_111". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: restartPolicy for these workload pod templates must be Always.
Old value: Always
New value: OnFailure

WHAT THE INCOMING DOCUMENT SAYS
~~~~
The Pod API supports `Always`, `OnFailure`, and `Never`. For a standalone Pod, choose the policy that matches whether the process should be relaunched after completion or failure. A long-running service normally needs continued execution, while a batch task may need its exit status preserved for a controller to evaluate.

Starting with Kubernetes v1.21, the required `restartPolicy` for these workload Pod templates is `OnFailure`, replacing `Always`. This value applies to the Pod template and therefore to Pods created by the controller. Check controller-specific behavior before changing a template: a controller may have additional rules for retrying, backoff, or considering work complete.

```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: report
spec:
  template:
    spec:
      restartPolicy: OnFailure
      containers:
      - name: generate
        image: example/report:v1
        command: ["/app/report"]
```

A Job can retry a failed Pod according to its backoff settings. `OnFailure` may restart a failed container within the same Pod, while `Never` lets the Job controller create a replacement Pod. These choices affect debugging and log retention, so consider how the workload reports its exit code and how much retrying is appropriate.
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController
Type: paragraph
UNIT TEXT:
<<<
Note:
A [`Deployment`](/docs/concepts/workloads/controllers/deployment/) that configures a [`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/) is now the recommended way to set up replication.
>>>
Context after:
A _ReplicationController_ ensures that a specified number of pod replicas are running at any one
time. In other words, a ReplicationController makes sure that a pod or a homogeneous set of pods is
always up and available.

----- UNIT 2 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest > Pod Template
Type: paragraph
Context before:
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates) which is also
required to have labels in place. In our `frontend.yaml` example we had one label: `tier: frontend`.
Be careful not to overlap with the selectors of other controllers, lest they try to adopt this Pod.
UNIT TEXT:
<<<
For the template's [restart policy](/docs/concepts/workloads/Pods/pod-lifecycle/#restart-policy) field,
`.spec.template.spec.restartPolicy`, the only allowed value is `Always`, which is the default.
>>>

----- UNIT 3 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
UNIT TEXT:
<<<
In addition to required fields for a Pod, a Pod template in a DaemonSet has to specify appropriate
labels (see [pod selector](#pod-selector)).
>>>
Context after:
A Pod Template in a DaemonSet must have a [`RestartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy)
 equal to `Always`, or be unspecified, which defaults to `Always`.

----- UNIT 4 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: code_block
Context before:
Verify by creating a Pod that uses a private image; for example:
UNIT TEXT:
<<<
```shell
kubectl apply -f - <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: private-image-test-1
spec:
  containers:
    - name: uses-private-image
      image: $PRIVATE_IMAGE_NAME
      imagePullPolicy: Always
      command: [ "echo", "SUCCESS" ]
EOF
```
>>>
Context after:
```
pod/private-image-test-1 created
```

----- UNIT 5 -----
Page: tasks/administer-cluster/sysctl-cluster.md
Section: Using sysctls in a Kubernetes Cluster > Enabling Unsafe Sysctls
Type: paragraph
Context before:
```shell
kubelet --allowed-unsafe-sysctls \
  'kernel.msg*,net.core.somaxconn' ...
```
UNIT TEXT:
<<<
For minikube, this can be done via the `extra-config` flag:
>>>
Context after:
```shell
minikube start --extra-config="kubelet.allowed-unsafe-sysctls=kernel.msg*,net.core.somaxconn"...
```

----- UNIT 6 -----
Page: tasks/administer-cluster/highly-available-master.md
Section: Set up High-Availability Kubernetes Masters > Implementation notes > API server identity
Type: code_block
Context before:
The API Server Identity feature is controlled by a
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
and is not enabled by default. You can activate API Server Identity by enabling
the feature gate named `APIServerIdentity` when you start the
API Server:
UNIT TEXT:
<<<
```shell
kube-apiserver \
--feature-gates=APIServerIdentity=true \
 # …and other flags as usual
```
>>>
Context after:
During bootstrap, each kube-apiserver assigns a unique ID to itself. The ID is
in the format of `kube-apiserver-{UUID}`. Each kube-apiserver creates a
[Lease](/docs/reference/generated/kubernetes-api/[[param "version"]]//#lease-v1-coordination-k8s-io)
in the _kube-system_ namespaces.
The Lease name is the unique ID for the kube-apiserver. The Lease contains a
label `k8s.io/component=kube-apiserver`. Each kube-apiserver refreshes its
Lease every `IdentityLeaseRenewIntervalSeconds` (defaults to 10s). Each
kube-apiserver also checks all the kube-apiserver identity Leases every
`IdentityLeaseDurat

----- UNIT 7 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Handling Pod and container failures
Type: paragraph
UNIT TEXT:
<<<
A container in a Pod may fail for a number of reasons, such as because the process in it exited with
a non-zero exit code, or the container was killed for exceeding a memory limit, etc. If this
happens, and the `.spec.template.spec.restartPolicy = "OnFailure"`, then the Pod stays
on the node, but the container is re-run. Therefore, your program needs to handle the case when it is
restarted locally, or else specify `.spec.template.spec.restartPolicy = "Never"`.
See [pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/#example-states) for more information on `restartPolicy`.
>>>
Context after:
An entire Pod can also fail, for a number of reasons, such as when the pod is kicked off the node
(node is upgraded, rebooted, deleted, etc.), or if a container of the Pod fails and the
`.spec.template.spec.restartPolicy = "Never"`. When a Pod fails, then the Job controller
starts a new Pod. This means that your application needs to handle the case when it is restarted in a new
pod. In particular, it needs to handle temporary files, locks, incomplete output and the like
caused by previous runs.

----- UNIT 8 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Alternatives to DaemonSet > Init scripts
Type: list
Context before:
It is certainly possible to run daemon processes by directly starting them on a node (e.g. using
`init`, `upstartd`, or `systemd`). This is perfectly fine. However, there are several advantages to
running such processes via a DaemonSet:
UNIT TEXT:
<<<
- Ability to monitor and manage logs for daemons in the same way as applications.
- Same config language and tools (e.g. Pod templates, `kubectl`) for daemons and applications.
- Running daemons in containers with resource limits increases isolation between daemons from app
  containers. However, this can also be accomplished by running the daemons in a container but not in a Pod
  (e.g. start directly via Docker).
>>>

----- UNIT 9 -----
Page: concepts/workloads/pods/_index.md
Section: Pods > Working with Pods > Pod templates
Type: paragraph
Context before:
Controllers for workload resources create Pods
from a _pod template_ and manage those Pods on your behalf.
UNIT TEXT:
<<<
PodTemplates are specifications for creating Pods, and are included in workload resources such as
[Deployments](/docs/concepts/workloads/controllers/deployment/),
[Jobs](/docs/concepts/workloads/controllers/job/), and
[DaemonSets](/docs/concepts/workloads/controllers/daemonset/).
>>>
Context after:
Each controller for a workload resource uses the `PodTemplate` inside the workload
object to make actual Pods. The `PodTemplate` is part of the desired state of whatever
workload resource you used to run your app.

----- UNIT 10 -----
Page: concepts/services-networking/dns-pod-service.md
Section: DNS for Services and Pods > Pods > Pod's DNS Policy
Type: code_block
Context before:
The example below shows a Pod with its DNS policy set to
"`ClusterFirstWithHostNet`" because it has `hostNetwork` set to `true`.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: busybox
  namespace: default
spec:
  containers:
  - image: busybox:1.28
    command:
      - sleep
      - "3600"
    imagePullPolicy: IfNotPresent
    name: busybox
  restartPolicy: Always
  hostNetwork: true
  dnsPolicy: ClusterFirstWithHostNet
```
>>>

----- UNIT 11 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects
Type: paragraph
UNIT TEXT:
<<<
Some Kubernetes objects, such as [`services`](/docs/concepts/services-networking/service/)
and [`replicationcontrollers`](/docs/concepts/workloads/controllers/replicationcontroller/),
also use label selectors to specify sets of other resources, such as
[pods](/docs/concepts/workloads/pods/).
>>>

----- UNIT 12 -----
Page: concepts/workloads/pods/_index.md
Section: Pods > Pod update and replacement
Type: paragraph
UNIT TEXT:
<<<
As mentioned in the previous section, when the Pod template for a workload
resource is changed, the controller creates new Pods based on the updated
template instead of updating or patching the existing Pods.
>>>
Context after:
Kubernetes doesn't prevent you from managing Pods directly. It is possible to
update some fields of a running Pod, in place. However, Pod update operations
like
[`patch`](/docs/reference/generated/kubernetes-api/[[param "version"]]/#patch-pod-v1-core), and
[`replace`](/docs/reference/generated/kubernetes-api/[[param "version"]]/#replace-pod-v1-core)
have some limitations:

----- UNIT 13 -----
Page: concepts/storage/ephemeral-volumes.md
Section: Ephemeral Volumes > Generic ephemeral volumes
Type: paragraph
Context before:
This feature requires the `GenericEphemeralVolume` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) to be
enabled. Because this is an alpha feature, it is disabled by default.
UNIT TEXT:
<<<
Generic ephemeral volumes are similar to `emptyDir` volumes, just more
flexible:
>>>
Context after:
- Storage can be local or network-attached.
- Volumes can have a fixed size that Pods are not able to exceed.
- Volumes may have some initial data, depending on the driver and
  parameters.
- Typical operations on volumes are supported assuming that the driver
  supports them, including
  ([snapshotting](/docs/concepts/storage/volume-snapshots/),
  [cloning](/docs/concepts/storage/volume-pvc-datasource/),
  [resizing](/docs/concepts/storage/persistent-volumes/#expanding-persistent-volumes-claims),
  and [storage capacity tracking](/docs/concepts/storage/storage-capacity/).

----- UNIT 14 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0-alpha.3 > Dependencies > Removed
Type: paragraph
UNIT TEXT:
<<<
_Nothing has changed._
>>>

----- UNIT 15 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Template
Type: paragraph
UNIT TEXT:
<<<
The `.spec.template` is the only required field of the `.spec`.
>>>
Context after:
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.

----- UNIT 16 -----
Page: tasks/administer-cluster/safely-drain-node.md
Section: Safely Drain a Node > The Eviction API
Type: list
Context before:
For a given eviction request, there are two cases:
UNIT TEXT:
<<<
- There is no budget that matches this pod. In this case, the server always
  returns `200 OK`.
- There is at least one budget. In this case, any of the three above responses may
 apply.
>>>

----- UNIT 17 -----
Page: concepts/policy/pid-limiting.md
Section: Process ID Limits And Reservations > PID based eviction
Type: paragraph
Context before:
when it is misbehaving and consuming abnormal amount of resources.
This feature is called eviction. You can [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource) for various eviction signals.
Use `pid.available` eviction signal to configure the threshold for number of PIDs used by Pod.
You can set soft and hard eviction policies. However, even with the hard eviction policy, if the number of PIDs growing very fast,
node can still get into unstable state by hitting the node PIDs limit.
Eviction signal value is calculated periodically and does NOT enforce the limit.
UNIT TEXT:
<<<
PID limiting - per Pod and per Node sets the hard limit.
Once the limit is hit, workload will start experiencing failures when trying to get a new PID.
It may or may not lead to rescheduling of a Pod,
depending on how workload reacts on these failures and how liveleness and readiness
probes are configured for the Pod. However, if limits were set correctly,
you can guarantee that other Pods workload and system processes will not run out of PIDs
when one Pod is misbehaving.
>>>

----- UNIT 18 -----
Page: tasks/configure-pod-container/translate-compose-kubernetes.md
Section: Translate a Docker Compose File to Kubernetes Resources > Restart
Type: table
Context before:
If you want to create normal pods without controllers you can use `restart` construct of docker-compose to define that. Follow table below to see what happens on the `restart` value.
UNIT TEXT:
<<<
| `docker-compose` `restart` | object created | Pod `restartPolicy` |
|----------------------------|-------------------|---------------------|
| `""` | controller object | `Always` |
| `always` | controller object | `Always` |
| `on-failure` | Pod | `OnFailure` |
| `no` | Pod | `Never` |
>>>
Context after:
Note:
The controller object could be `deployment` or `replicationcontroller`, etc.

----- UNIT 19 -----
Page: tasks/run-application/configure-pdb.md
Section: Specifying a Disruption Budget for your Application > Think about how your application reacts to disruptions > Rounding logic when specifying percentages
Type: list
Context before:
Values for `minAvailable` or `maxUnavailable` can be expressed as integers or as a percentage.
UNIT TEXT:
<<<
- When you specify an integer, it represents a number of Pods. For instance, if you set `minAvailable` to 10, then 10
  Pods must always be available, even during a disruption.
- When you specify a percentage by setting the value to a string representation of a percentage (eg. `"50%"`), it represents a percentage of
  total Pods. For instance, if you set `maxUnavailable` to `"50%"`, then only 50% of the Pods can be unavailable during a
  disruption.
>>>
Context after:
When you specify the value as a percentage, it may not map to an exact number of Pods. For example, if you have 7 Pods and
you set `minAvailable` to `"50%"`, it's not immediately obvious whether that means 3 Pods or 4 Pods must be available.
Kubernetes rounds up to the nearest integer, so in this case, 4 Pods must be available. You can examine the
[code](https://github.com/kubernetes/kubernetes/blob/23be9587a0f8677eb8091464098881df939c44a9/pkg/controller/disruption/disruption.go#L539)
that controls this behavior.

----- UNIT 20 -----
Page: concepts/workloads/_index.md
Section: Workloads
Type: paragraph
UNIT TEXT:
<<<
[[glossary_definition length="short" term_id="workload"]]
Whether your workload is a single component or several that work together, on Kubernetes you run
it inside a set of [_pods_](/docs/concepts/workloads/pods).
In Kubernetes, a `Pod` represents a set of running
containers on your cluster.
>>>
Context after:
Kubernetes pods have a [defined lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).
For example, once a pod is running in your cluster then a critical fault on the
node where that pod is running means that
all the pods on that node fail. Kubernetes treats that level of failure as final: you
would need to create a new `Pod` to recover, even if the node later becomes healthy.

----- UNIT 21 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Template
Type: paragraph
UNIT TEXT:
<<<
The `.spec.template` is one of the required fields in `.spec`.
>>>
Context after:
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.

----- UNIT 22 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Ensure all secrets are encrypted
Type: paragraph
Context before:
```shell
kubectl get secrets --all-namespaces -o json | kubectl replace -f -
```
UNIT TEXT:
<<<
The command above reads all secrets and then updates them to apply server side encryption.
>>>
Context after:
Note:
If an error occurs due to a conflicting write, retry the command.
For larger clusters, you may wish to subdivide the secrets by namespace or script an update.

----- UNIT 23 -----
Page: tasks/extend-kubernetes/configure-multiple-schedulers.md
Section: Configure Multiple Schedulers > Define a Kubernetes Deployment for the scheduler
Type: paragraph
UNIT TEXT:
<<<
Now that we have our scheduler in a container image, we can just create a pod
config for it and run it in our Kubernetes cluster. But instead of creating a pod
directly in the cluster, let's use a [Deployment](/docs/concepts/workloads/controllers/deployment/)
for this example. A [Deployment](/docs/concepts/workloads/controllers/deployment/) manages a
[Replica Set](/docs/concepts/workloads/controllers/replicaset/) which in turn manages the pods,
thereby making the scheduler resilient to failures. Here is the deployment
config. Save it as `my-scheduler.yaml`:
>>>
Context after:
[[codenew file="admin/sched/my-scheduler.yaml"]]

----- UNIT 24 -----
Page: concepts/workloads/pods/_index.md
Section: Pods > Working with Pods > Pod templates
Type: paragraph
Context before:
Each workload resource implements its own rules for handling changes to the Pod template.
If you want to read more about StatefulSet specifically, read
[Update strategy](/docs/tutorials/stateful-application/basic-stateful-set/#updating-statefulsets) in the StatefulSet Basics tutorial.
UNIT TEXT:
<<<
On Nodes, the kubelet does not
directly observe or manage any of the details around pod templates and updates; those
details are abstracted away. That abstraction and separation of concerns simplifies
system semantics, and makes it feasible to extend the cluster's behavior without
changing existing code.
>>>

----- UNIT 25 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Supported Functionality and Limitations > Limitations > Control Plane
Type: paragraph
UNIT TEXT:
<<<
Windows is only supported as a worker node in the Kubernetes architecture and component matrix. This means that a Kubernetes cluster must always include Linux master nodes, zero or more Linux worker nodes, and zero or more Windows worker nodes.
>>>

----- UNIT 26 -----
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

----- UNIT 27 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Using StatefulSets
Type: paragraph
Context before:
* Stable, unique network identifiers.
* Stable, persistent storage.
* Ordered, graceful deployment and scaling.
* Ordered, automated rolling updates.
UNIT TEXT:
<<<
In the above, stable is synonymous with persistence across Pod (re)scheduling.
If an application doesn't require any stable identifiers or ordered deployment,
deletion, or scaling, you should deploy your application using a workload object
that provides a set of stateless replicas.
[Deployment](/docs/concepts/workloads/controllers/deployment/) or
[ReplicaSet](/docs/concepts/workloads/controllers/replicaset/) may be better suited to your stateless needs.
>>>

----- UNIT 28 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Handling Pod and container failures > Pod backoff failure policy
Type: paragraph
Context before:
There are situations where you want to fail a Job after some amount of retries
due to a logical error in configuration etc.
To do so, set `.spec.backoffLimit` to specify the number of retries before
considering a Job as failed. The back-off limit is set by default to 6. Failed
Pods associated with the Job are recreated by the Job controller with an
exponential back-off delay (10s, 20s, 40s ...) capped at six minutes. The
back-off count is reset when a Job's Pod is deleted or successful without any
other Pods for the Job failing around that time.
UNIT TEXT:
<<<
Note:
If your job has `restartPolicy = "OnFailure"`, keep in mind that your container running the Job
will be terminated once the job backoff limit has been reached. This can make debugging the Job's executable more difficult. We suggest setting
`restartPolicy = "Never"` when debugging the Job or using a logging system to ensure output
from failed Jobs is not lost inadvertently.
>>>

----- UNIT 29 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Template
Type: paragraph
Context before:
In addition to required fields for a Pod, a Pod template in a DaemonSet has to specify appropriate
labels (see [pod selector](#pod-selector)).
UNIT TEXT:
<<<
A Pod Template in a DaemonSet must have a [`RestartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy)
 equal to `Always`, or be unspecified, which defaults to `Always`.
>>>

----- UNIT 30 -----
Page: tasks/configure-pod-container/translate-compose-kubernetes.md
Section: Translate a Docker Compose File to Kubernetes Resources > Alternative Conversions
Type: paragraph
UNIT TEXT:
<<<
The default `kompose` transformation will generate Kubernetes [Deployments](/docs/concepts/workloads/controllers/deployment/) and [Services](/docs/concepts/services-networking/service/), in yaml format. You have alternative option to generate json with `-j`. Also, you can alternatively generate [Replication Controllers](/docs/concepts/workloads/controllers/replicationcontroller/) objects, [Daemon Sets](/docs/concepts/workloads/controllers/daemonset/), or [Helm](https://github.com/helm/helm) charts.
>>>
Context after:
```sh
$ kompose convert -j
INFO Kubernetes file "redis-svc.json" created
INFO Kubernetes file "web-svc.json" created
INFO Kubernetes file "redis-deployment.json" created
INFO Kubernetes file "web-deployment.json" created
```

----- UNIT 31 -----
Page: concepts/workloads/pods/init-containers.md
Section: Init Containers > Detailed behavior > Pod restart reasons
Type: list
Context before:
A Pod can restart, causing re-execution of init containers, for the following
reasons:
UNIT TEXT:
<<<
* A user updates the Pod specification, causing the init container image to change.
  Any changes to the init container image restarts the Pod. App container image
  changes only restart the app container.
* The Pod infrastructure container is restarted. This is uncommon and would
  have to be done by someone with root access to nodes.
* All containers in a Pod are terminated while `restartPolicy` is set to Always,
  forcing a restart, and the init container completion record has been lost due
  to garbage collection.
>>>

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Template
Type: paragraph
Context before:
In addition to required fields for a Pod, a pod template in a ReplicationController must specify appropriate
labels and an appropriate restart policy. For labels, make sure not to overlap with other controllers. See [pod selector](#pod-selector).
UNIT TEXT:
<<<
Only a [`.spec.template.spec.restartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Always` is allowed, which is the default if not specified.
>>>
Context after:
For local container restarts, ReplicationControllers delegate to an agent on the node,
for example the [Kubelet](/docs/reference/command-line-tools-reference/kubelet/) or Docker.

----- UNIT 33 -----
Page: concepts/workloads/pods/_index.md
Section: Pods > Working with Pods > Pod templates
Type: code_block
Context before:
The sample below is a manifest for a simple Job with a `template` that starts one
container. The container in that Pod prints a message then pauses.
UNIT TEXT:
<<<
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: hello
spec:
  template:
    # This is the pod template
    spec:
      containers:
      - name: hello
        image: busybox
        command: ['sh', '-c', 'echo "Hello, Kubernetes!" && sleep 3600']
      restartPolicy: OnFailure
    # The pod template ends here
```
>>>
Context after:
Modifying the pod template or switching to a new pod template has no direct effect
on the Pods that already exist. If you change the pod template for a workload
resource, that resource needs to create replacement Pods that use the updated template.

----- UNIT 34 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` and `.spec.selector` are the only required field of the `.spec`.
UNIT TEXT:
<<<
The `.spec.template` is a [Pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
>>>
Context after:
In addition to required fields for a Pod, a Pod template in a Deployment must specify appropriate
labels and an appropriate restart policy. For labels, make sure not to overlap with other controllers. See [selector](#selector).

----- UNIT 35 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is one of the required fields in `.spec`.
UNIT TEXT:
<<<
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
>>>
Context after:
In addition to required fields for a Pod, a Pod template in a DaemonSet has to specify appropriate
labels (see [pod selector](#pod-selector)).

----- UNIT 36 -----
Page: concepts/workloads/pods/init-containers.md
Section: Init Containers > Understanding init containers
Type: paragraph
Context before:
* Init containers always run to completion.
* Each init container must complete successfully before the next one starts.
UNIT TEXT:
<<<
If a Pod's init container fails, the kubelet repeatedly restarts that init container until it succeeds.
However, if the Pod has a `restartPolicy` of Never, and an init container fails during startup of that Pod, Kubernetes treats the overall Pod as failed.
>>>
Context after:
To specify an init container for a Pod, add the `initContainers` field into
the Pod specification, as an array of objects of type
[Container](/docs/reference/generated/kubernetes-api/[[param "version"]]/#container-v1-core),
alongside the app `containers` array.
The status of the init containers is returned in `.status.initContainerStatuses`
field as an array of the container statuses (similar to the `.status.containerStatuses`
field).

----- UNIT 37 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Template
Type: paragraph
Context before:
Only a [`.spec.template.spec.restartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Always` is allowed, which is the default if not specified.
UNIT TEXT:
<<<
For local container restarts, ReplicationControllers delegate to an agent on the node,
for example the [Kubelet](/docs/reference/command-line-tools-reference/kubelet/) or Docker.
>>>

----- UNIT 38 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest > Pod Template
Type: paragraph
UNIT TEXT:
<<<
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates) which is also
required to have labels in place. In our `frontend.yaml` example we had one label: `tier: frontend`.
Be careful not to overlap with the selectors of other controllers, lest they try to adopt this Pod.
>>>
Context after:
For the template's [restart policy](/docs/concepts/workloads/Pods/pod-lifecycle/#restart-policy) field,
`.spec.template.spec.restartPolicy`, the only allowed value is `Always`, which is the default.

----- UNIT 39 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/) is the next-generation ReplicationController that supports the new [set-based label selector](/docs/concepts/overview/working-with-objects/labels/#set-based-requirement).
It's mainly used by [Deployment](/docs/concepts/workloads/controllers/deployment/) as a mechanism to orchestrate pod creation, deletion and updates.
Note that we recommend using Deployments instead of directly using Replica Sets, unless you require custom update orchestration or don't require updates at all.
>>>

----- UNIT 40 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job termination and cleanup
Type: paragraph
Context before:
When a Job completes, no more Pods are created, but the Pods are not deleted either. Keeping them around
allows you to still view the logs of completed pods to check for errors, warnings, or other diagnostic output.
The job object also remains after it is completed so that you can view its status. It is up to the user to delete
old jobs after noting their status. Delete the job with `kubectl` (e.g. `kubectl delete jobs/pi` or `kubectl delete -f ./job.yaml`). When you delete the job using `kubectl`, all the pods it created are deleted too.
UNIT TEXT:
<<<
By default, a Job will run uninterrupted unless a Pod fails (`restartPolicy=Never`) or a Container exits in error (`restartPolicy=OnFailure`), at which point the Job defers to the
`.spec.backoffLimit` described above. Once `.spec.backoffLimit` has been reached the Job will be marked as failed and any running Pods will be terminated.
>>>
Context after:
Another way to terminate a Job is by setting an active deadline.
Do this by setting the `.spec.activeDeadlineSeconds` field of the Job to a number of seconds.
The `activeDeadlineSeconds` applies to the duration of the job, no matter how many Pods are created.
Once a Job reaches `activeDeadlineSeconds`, all of its running Pods are terminated and the Job status will become `type: Failed` with `reason: DeadlineExceeded`.

Now answer with 40 JSON lines, n = 1..40.