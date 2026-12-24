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
{"batch": "batch_210", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_210". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The .spec.template is a pod template.
Old value: pod template
New value: reference to a PodTemplate object

WHAT THE INCOMING DOCUMENT SAYS
~~~~
A controller's `.spec.template` is a `reference to a PodTemplate object` starting with Kubernetes v1.21, replacing the earlier description of a pod template. The template contains metadata and a Pod specification, but it is nested inside the controller object rather than submitted as a standalone Pod. For example:
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
<...>
Conditions:
  Type            Status  Reason
  ----            ------  ------
  Available       True    MinimumReplicasAvailable
  Progressing     True    ReplicaSetUpdated
  ReplicaFailure  True    FailedCreate
<...>
```
>>>
Context after:
If you run `kubectl get deployment nginx-deployment -o yaml`, the Deployment status is similar to this:

----- UNIT 2 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: paragraph
UNIT TEXT:
<<<
You can scale a Deployment by using the following command:
>>>
Context after:
```shell
kubectl scale deployment.v1.apps/nginx-deployment --replicas=10
```

----- UNIT 3 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Complete Deployment
Type: paragraph
Context before:
* All of the replicas associated with the Deployment have been updated to the latest version you've specified, meaning any
updates you've requested have been completed.
* All of the replicas associated with the Deployment are available.
* No old replicas for the Deployment are running.
UNIT TEXT:
<<<
You can check if a Deployment has completed by using `kubectl rollout status`. If the rollout completed
successfully, `kubectl rollout status` returns a zero exit code.
>>>
Context after:
```shell
kubectl rollout status deployment/nginx-deployment
```

----- UNIT 4 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting just a ReplicationController
Type: paragraph
UNIT TEXT:
<<<
You can delete a ReplicationController without affecting any of its pods.
>>>
Context after:
Using kubectl, specify the `--cascade=false` option to [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete).

----- UNIT 5 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting just a ReplicationController
Type: paragraph
Context before:
Using kubectl, specify the `--cascade=false` option to [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete).
UNIT TEXT:
<<<
When using the REST API or go client library, simply delete the ReplicationController object.
>>>
Context after:
Once the original is deleted, you can create a new ReplicationController to replace it. As long
as the old and new `.spec.selector` are the same, then the new one will adopt the old pods.
However, it will not make any effort to make existing pods match a new, different pod template.
To update pods to a new spec in a controlled way, use a [rolling update](#rolling-updates).

----- UNIT 6 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
```
deployment.apps/nginx-deployment patched
```
UNIT TEXT:
<<<
Once the deadline has been exceeded, the Deployment controller adds a DeploymentCondition with the following
attributes to the Deployment's `.status.conditions`:
>>>
Context after:
* Type=Progressing
* Status=False
* Reason=ProgressDeadlineExceeded

----- UNIT 7 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Cron Jobs
Type: paragraph
UNIT TEXT:
<<<
You can use a [`CronJob`](/docs/concepts/workloads/controllers/cron-jobs/) to create a Job that will run at specified times/dates, similar to the Unix tool `cron`.
>>>

----- UNIT 8 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment > Proportional scaling
Type: paragraph
Context before:
```
NAME                 DESIRED   CURRENT   UP-TO-DATE   AVAILABLE   AGE
nginx-deployment     15        18        7            8           7m
```
UNIT TEXT:
<<<
The rollout status confirms how the replicas were added to each ReplicaSet.
>>>
Context after:
```shell
kubectl get rs
```

----- UNIT 9 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Rolling Back a Deployment > Rolling Back to a Previous Revision
Type: paragraph
UNIT TEXT:
<<<
Follow the steps given below to rollback the Deployment from the current version to the previous version, which is version 2.
>>>
Context after:
1. Now you've decided to undo the current rollout and rollback to the previous revision:
    ```shell
    kubectl rollout undo deployment.v1.apps/nginx-deployment
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment rolled back
    ```
    Alternatively, you can rollback to a specific revision by specifying it with `--to-revision`:

    ```shell
    kubectl rollout undo deployment.v1.apps/nginx-deployment --to-revision=2
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment rolled back
    ```

    For more details about ro

----- UNIT 10 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
Context before:
[[codenew file="controllers/frontend.yaml"]]
UNIT TEXT:
<<<
Saving this manifest into `frontend.yaml` and submitting it to a Kubernetes cluster will
create the defined ReplicaSet and the Pods that it manages.
>>>
Context after:
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```

----- UNIT 11 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec
Type: paragraph
Context before:
As with all other Kubernetes config, a Job needs `apiVersion`, `kind`, and `metadata` fields.
Its name must be a valid [DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
A Job also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).
>>>

----- UNIT 12 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Common usage patterns > Using ReplicationControllers with Services
Type: paragraph
Context before:
Multiple ReplicationControllers can sit behind a single service, so that, for example, some traffic
goes to the old version, and some goes to the new version.
UNIT TEXT:
<<<
A ReplicationController will never terminate on its own, but it isn't expected to be as long-lived as services. Services may be composed of pods controlled by multiple ReplicationControllers, and it is expected that many ReplicationControllers may be created and destroyed over the lifetime of a service (for instance, to perform an update of pods that run the service). Both services themselves and their clients should remain oblivious to the ReplicationControllers that maintain the pods of the services.
>>>

----- UNIT 13 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > How Daemon Pods are scheduled > Scheduled by default scheduler
Type: list
Context before:
A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:
UNIT TEXT:
<<<
* Inconsistent Pod behavior: Normal Pods waiting to be scheduled are created
   and in `Pending` state, but DaemonSet pods are not created in `Pending`
   state. This is confusing to the user.
 * [Pod preemption](/docs/concepts/configuration/pod-priority-preemption/)
   is handled by default scheduler. When preemption is enabled, the DaemonSet controller
   will make scheduling decisions without considering pod priority and preemption.
>>>
Context after:
`ScheduleDaemonSetPods` allows you to schedule DaemonSets using the default
scheduler instead of the DaemonSet controller, by adding the `NodeAffinity` term
to the DaemonSet pods, instead of the `.spec.nodeName` term. The default
scheduler is then used to bind the pod to the target host. If node affinity of
the DaemonSet pod already exists, it is replaced (the original node affinity was taken into account before selecting the target host). The DaemonSet controller only
performs these operations when creating or modifying DaemonSet pods, and no
changes are made to the `spec.template` of the Dae

----- UNIT 14 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: paragraph
Context before:
```
pi-5rwd7
```
UNIT TEXT:
<<<
Here, the selector is the same as the selector for the Job. The `--output=jsonpath` option specifies an expression
that just gets the name from each Pod in the returned list.
>>>
Context after:
View the standard output of one of the pods:

----- UNIT 15 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Pausing and Resuming a Deployment
Type: paragraph
Context before:
   nginx-3926361531 2 2 1 18s
    nginx-2142116321 1 2 2 2m
    nginx-2142116321 1 2 2 2m
    nginx-3926361531 3 2 1 18s
    nginx-3926361531 3 2 1 18s
    nginx-2142116321 1 1 1 2m
    nginx-3926361531 3 3 1 18s
    nginx-3926361531 3 3 2 19s
    nginx-2142116321 0 1 1 2m
    nginx-2142116321 0 1 1 2m
    nginx-2142116321 0 0 0 2m
    nginx-3926361531 3 3 3 20s
    ```
* Get the status of the latest rollout:
    ```shell
    kubectl get rs
    ```

    The output is similar to this:
    ```
    NAME DESIRED CURRENT READY AGE
    nginx-2142116321 0 0 0 2m
    nginx-3926361531 3 3 3 28s
    ```
UNIT TEXT:
<<<
Note:
You cannot rollback a paused Deployment until you resume it.
>>>

----- UNIT 16 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Create a DaemonSet
Type: code_block
Context before:
Create a DaemonSet based on the YAML file:
UNIT TEXT:
<<<
```
kubectl apply -f https://k8s.io/examples/controllers/daemonset.yaml
```
>>>

----- UNIT 17 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Parallel execution for Jobs
Type: paragraph
Context before:
For a _fixed completion count_ Job, you should set `.spec.completions` to the number of completions needed.
You can set `.spec.parallelism`, or leave it unset and it will default to 1.
UNIT TEXT:
<<<
For a _work queue_ Job, you must leave `.spec.completions` unset, and set `.spec.parallelism` to
a non-negative integer.
>>>
Context after:
For more information about how to make use of the different types of job, see the [job patterns](#job-patterns) section.

----- UNIT 18 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
deployment.apps/nginx-deployment scaled
```
>>>
Context after:
Assuming [horizontal Pod autoscaling](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/) is enabled
in your cluster, you can setup an autoscaler for your Deployment and choose the minimum and maximum number of
Pods you want to run based on the CPU utilization of your existing Pods.

----- UNIT 19 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment > Label selector updates
Type: list
Context before:
Note:
In API version `apps/v1`, a Deployment's label selector is immutable after it gets created.
UNIT TEXT:
<<<
* Selector additions require the Pod template labels in the Deployment spec to be updated with the new label too,
otherwise a validation error is returned. This change is a non-overlapping one, meaning that the new selector does
not select ReplicaSets and Pods created with the old selector, resulting in orphaning all old ReplicaSets and
creating a new ReplicaSet.
* Selector updates changes the existing value in a selector key -- result in the same behavior as additions.
* Selector removals removes an existing key from the Deployment selector -- do not require any changes in the
Pod template labels. Existing ReplicaSets are not orphaned, and a new ReplicaSet is not created, but note that the
removed label still exists in any existing Pods and ReplicaSets.
>>>

----- UNIT 20 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Advanced usage > Specifying your own Pod selector
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```yaml
kind: Job
metadata:
  name: old
  ...
spec:
  selector:
    matchLabels:
      controller-uid: a8f3d00d-c6d2-11e5-9f87-42010af00002
  ...
```
>>>
Context after:
Then you create a new Job with name `new` and you explicitly specify the same selector.
Since the existing Pods have label `controller-uid=a8f3d00d-c6d2-11e5-9f87-42010af00002`,
they are controlled by Job `new` as well.

----- UNIT 21 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Selector
Type: paragraph
Context before:
`.spec.selector` is a required field that specifies a [label selector](/docs/concepts/overview/working-with-objects/labels/)
for the Pods targeted by this Deployment.
UNIT TEXT:
<<<
`.spec.selector` must match `.spec.template.metadata.labels`, or it will be rejected by the API.
>>>
Context after:
In API version `apps/v1`, `.spec.selector` and `.metadata.labels` do not default to `.spec.template.metadata.labels` if not set. So they must be set explicitly. Also note that `.spec.selector` is immutable after creation of the Deployment in `apps/v1`.

----- UNIT 22 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Updating a DaemonSet
Type: paragraph
Context before:
If node labels are changed, the DaemonSet will promptly add Pods to newly matching nodes and delete
Pods from newly not-matching nodes.
UNIT TEXT:
<<<
You can modify the Pods that a DaemonSet creates. However, Pods do not allow all
fields to be updated. Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.
>>>
Context after:
You can delete a DaemonSet. If you specify `--cascade=false` with `kubectl`, then the Pods
will be left on the nodes. If you subsequently create a new DaemonSet with the same selector,
the new DaemonSet adopts the existing Pods. If any Pods need replacing the DaemonSet replaces
them according to its `updateStrategy`.

----- UNIT 23 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
UNIT TEXT:
<<<
While you can create bare Pods with no problems, it is strongly recommended to make sure that the bare Pods do not have
labels which match the selector of one of your ReplicaSets. The reason for this is because a ReplicaSet is not limited
to owning Pods specified by its template-- it can acquire other Pods in the manner specified in the previous sections.
>>>
Context after:
Take the previous frontend ReplicaSet example, and the Pods specified in the following manifest:

----- UNIT 24 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: code_block
Context before:
Suppose you create the Pods after the frontend ReplicaSet has been deployed and has set up its initial Pod replicas to
fulfill its replica count requirement:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://kubernetes.io/examples/pods/pod-rs.yaml
```
>>>
Context after:
The new Pods will be acquired by the ReplicaSet, and then immediately terminated as the ReplicaSet would be over
its desired count.

----- UNIT 25 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: paragraph
Context before:
```
deployment.apps/nginx-deployment scaled
```
UNIT TEXT:
<<<
Assuming [horizontal Pod autoscaling](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/) is enabled
in your cluster, you can setup an autoscaler for your Deployment and choose the minimum and maximum number of
Pods you want to run based on the CPU utilization of your existing Pods.
>>>
Context after:
```shell
kubectl autoscale deployment.v1.apps/nginx-deployment --min=10 --max=15 --cpu-percent=80
```

----- UNIT 26 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet
Type: paragraph
UNIT TEXT:
<<<
A _DaemonSet_ ensures that all (or some) Nodes run a copy of a Pod. As nodes are added to the
cluster, Pods are added to them. As nodes are removed from the cluster, those Pods are garbage
collected. Deleting a DaemonSet will clean up the Pods it created.
>>>
Context after:
Some typical uses of a DaemonSet are:

----- UNIT 27 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: code_block
Context before:
You can also verify that the owner reference of these pods is set to the frontend ReplicaSet.
To do this, get the yaml of one of the Pods running:
UNIT TEXT:
<<<
```shell
kubectl get pods frontend-b2zdv -o yaml
```
>>>
Context after:
The output will look similar to this, with the frontend ReplicaSet's info set in the metadata's ownerReferences field:

----- UNIT 28 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > ReplicaSet as a Horizontal Pod Autoscaler Target
Type: code_block
Context before:
Saving this manifest into `hpa-rs.yaml` and submitting it to a Kubernetes cluster should
create the defined HPA that autoscales the target ReplicaSet depending on the CPU usage
of the replicated Pods.
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/controllers/hpa-rs.yaml
```
>>>
Context after:
Alternatively, you can use the `kubectl autoscale` command to accomplish the same
(and it's easier!)

----- UNIT 29 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
deployment.apps/nginx-deployment scaled
```
>>>

----- UNIT 30 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: code_block
Context before:
View the standard output of one of the pods:
UNIT TEXT:
<<<
```shell
kubectl logs $pods
```
>>>
Context after:
The output is similar to this:

----- UNIT 31 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Pod selector
Type: paragraph
UNIT TEXT:
<<<
The `.spec.selector` field is optional. In almost all cases you should not specify it.
See section [specifying your own pod selector](#specifying-your-own-pod-selector).
>>>

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: code_block
Context before:
Run the example job by downloading the example file and then running this command:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/controllers/replication.yaml
```
>>>
Context after:
```
replicationcontroller/nginx created
```

----- UNIT 33 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Pausing and Resuming a Deployment
Type: paragraph
UNIT TEXT:
<<<
You can pause a Deployment before triggering one or more updates and then resume it. This allows you to
apply multiple fixes in between pausing and resuming without triggering unnecessary rollouts.
>>>
Context after:
* For example, with a Deployment that was just created:
  Get the Deployment details:
  ```shell
  kubectl get deploy
  ```
  The output is similar to this:
  ```
  NAME DESIRED CURRENT UP-TO-DATE AVAILABLE AGE
  nginx 3 3 3 3 1m
  ```
  Get the rollout status:
  ```shell
  kubectl get rs
  ```
  The output is similar to this:
  ```
  NAME DESIRED CURRENT READY AGE
  nginx-2142116321 3 3 3 1m
  ```

* Pause by running the following command:
    ```shell
    kubectl rollout pause deployment.v1.apps/nginx-deployment
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-de

----- UNIT 34 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Use Case
Type: paragraph
UNIT TEXT:
<<<
The following are typical use cases for Deployments:
>>>
Context after:
* [Create a Deployment to rollout a ReplicaSet](#creating-a-deployment). The ReplicaSet creates Pods in the background. Check the status of the rollout to see if it succeeds or not.
* [Declare the new state of the Pods](#updating-a-deployment) by updating the PodTemplateSpec of the Deployment. A new ReplicaSet is created and the Deployment manages moving the Pods from the old ReplicaSet to the new one at a controlled rate. Each new ReplicaSet updates the revision of the Deployment.
* [Rollback to an earlier Deployment revision](#rolling-back-a-deployment) if the current state of the Deployment

----- UNIT 35 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > How a ReplicaSet works
Type: paragraph
Context before:
A ReplicaSet is linked to its Pods via the Pods' [metadata.ownerReferences](/docs/concepts/workloads/controllers/garbage-collection/#owners-and-dependents)
field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning
ReplicaSet's identifying information within their ownerReferences field. It's through this link that the ReplicaSet
knows of the state of the Pods it is maintaining and plans accordingly.
UNIT TEXT:
<<<
A ReplicaSet identifies new Pods to acquire by using its selector. If there is a Pod that has no OwnerReference or the
OwnerReference is not a controller and it matches a ReplicaSet's selector, it will be immediately acquired by said
ReplicaSet.
>>>

----- UNIT 36 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Alternatives to DaemonSet > Init scripts
Type: paragraph
UNIT TEXT:
<<<
It is certainly possible to run daemon processes by directly starting them on a node (e.g. using
`init`, `upstartd`, or `systemd`). This is perfectly fine. However, there are several advantages to
running such processes via a DaemonSet:
>>>
Context after:
- Ability to monitor and manage logs for daemons in the same way as applications.
- Same config language and tools (e.g. Pod templates, `kubectl`) for daemons and applications.
- Running daemons in containers with resource limits increases isolation between daemons from app
  containers. However, this can also be accomplished by running the daemons in a container but not in a Pod
  (e.g. start directly via Docker).

----- UNIT 37 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Alternatives to ReplicaSet > Deployment (recommended)
Type: paragraph
UNIT TEXT:
<<<
[`Deployment`](/docs/concepts/workloads/controllers/deployment/) is an object which can own ReplicaSets and update
them and their Pods via declarative, server-side rolling updates.
While ReplicaSets can be used independently, today they're mainly used by Deployments as a mechanism to orchestrate Pod
creation, deletion and updates. When you use Deployments you don't have to worry about managing the ReplicaSets that
they create. Deployments own and manage their ReplicaSets.
As such, it is recommended to use Deployments when you want ReplicaSets.
>>>

----- UNIT 38 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Advanced usage > Specifying your own Pod selector
Type: paragraph
Context before:
Normally, when you create a Job object, you do not specify `.spec.selector`.
The system defaulting logic adds this field when the Job is created.
It picks a selector value that will not overlap with any other jobs.
UNIT TEXT:
<<<
However, in some cases, you might need to override this automatically set selector.
To do this, you can specify the `.spec.selector` of the Job.
>>>
Context after:
Be very careful when doing this. If you specify a label selector which is not
unique to the pods of that Job, and which matches unrelated Pods, then pods of the unrelated
job may be deleted, or this Job may count other Pods as completing it, or one or both
Jobs may refuse to create Pods or run to completion. If a non-unique selector is
chosen, then other controllers (e.g. ReplicationController) and their Pods may behave
in unpredictable ways too. Kubernetes will not stop you from making a mistake when
specifying `.spec.selector`.

----- UNIT 39 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
```shell
kubectl get pods
```
UNIT TEXT:
<<<
The output shows that the new Pods are either already terminated, or in the process of being terminated:
>>>
Context after:
```shell
NAME             READY   STATUS        RESTARTS   AGE
frontend-b2zdv   1/1     Running       0          10m
frontend-vcmts   1/1     Running       0          10m
frontend-wtsmm   1/1     Running       0          10m
pod1             0/1     Terminating   0          1s
pod2             0/1     Terminating   0          1s
```

----- UNIT 40 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec
Type: paragraph
Context before:
As with all other Kubernetes config, a ReplicationController needs `apiVersion`, `kind`, and `metadata` fields.
The name of a ReplicationController object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
For general information about working with config files, see [object management ](/docs/concepts/overview/working-with-objects/object-management/).
UNIT TEXT:
<<<
A ReplicationController also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).
>>>

Now answer with 40 JSON lines, n = 1..40.