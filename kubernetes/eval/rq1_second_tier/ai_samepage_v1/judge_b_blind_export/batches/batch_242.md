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
{"batch": "batch_242", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_242". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A Kubernetes object config needs apiVersion, kind, and metadata fields.
Old value: `apiVersion`, `kind`, and `metadata`
New value: `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
A Kubernetes object configuration requires `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required) starting with Kubernetes v1.21. Set the namespace directly in the manifest so that the Job and related resources are applied to the intended scope.
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
* Type=Progressing
* Status=False
* Reason=ProgressDeadlineExceeded
UNIT TEXT:
<<<
See the [Kubernetes API conventions](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#typical-status-properties) for more information on status conditions.
>>>
Context after:
Note:
Kubernetes takes no action on a stalled Deployment other than to report a status condition with
`Reason=ProgressDeadlineExceeded`. Higher level orchestrators can take advantage of it and act accordingly, for
example, rollback the Deployment to its previous version.

----- UNIT 2 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
[[codenew file="controllers/replication.yaml"]]
UNIT TEXT:
<<<
Run the example job by downloading the example file and then running this command:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/controllers/replication.yaml
```

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Create a DaemonSet
Type: paragraph
Context before:
[[codenew file="controllers/daemonset.yaml"]]
UNIT TEXT:
<<<
Create a DaemonSet based on the YAML file:
>>>
Context after:
```
kubectl apply -f https://k8s.io/examples/controllers/daemonset.yaml
```

----- UNIT 5 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource > Resource backends
Type: paragraph
UNIT TEXT:
<<<
A `Resource` backend is an ObjectRef to another Kubernetes resource within the
same namespace as the Ingress object. A `Resource` is a mutually exclusive
setting with Service, and will fail validation if both are specified. A common
usage for a `Resource` backend is to ingress data to an object storage backend
with static assets.
>>>
Context after:
[[codenew file="service/networking/ingress-resource-backend.yaml"]]

----- UNIT 6 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest > Pod Selector
Type: paragraph
Context before:
```yaml
matchLabels:
  tier: frontend
```
UNIT TEXT:
<<<
In the ReplicaSet, `.spec.template.metadata.labels` must match `spec.selector`, or it will
be rejected by the API.
>>>
Context after:
Note:
For 2 ReplicaSets specifying the same `.spec.selector` but different `.spec.template.metadata.labels` and `.spec.template.spec` fields, each ReplicaSet ignores the Pods created by the other ReplicaSet.

----- UNIT 7 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment
Type: paragraph
Context before:
[[codenew file="controllers/nginx-deployment.yaml"]]
UNIT TEXT:
<<<
In this example:
>>>
Context after:
* A Deployment named `nginx-deployment` is created, indicated by the `.metadata.name` field.
* The Deployment creates three replicated Pods, indicated by the `.spec.replicas` field.
* The `.spec.selector` field defines how the Deployment finds which Pods to manage.
  In this case, you simply select a label that is defined in the Pod template (`app: nginx`).
  However, more sophisticated selection rules are possible,
  as long as the Pod template itself satisfies the rule.

  Note:
  The `.spec.selector.matchLabels` field is a map of {key,value} pairs.
  A single {key,value} in the `matchLabels

----- UNIT 8 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment
Type: paragraph
Context before:
g is randomly generated and uses the `pod-template-hash` as a seed.

6. To see the labels automatically generated for each Pod, run `kubectl get pods --show-labels`.
   The output is similar to:
   ```
   NAME READY STATUS RESTARTS AGE LABELS
   nginx-deployment-75675f5897-7ci7o 1/1 Running 0 18s app=nginx,pod-template-hash=3123191453
   nginx-deployment-75675f5897-kzszj 1/1 Running 0 18s app=nginx,pod-template-hash=3123191453
   nginx-deployment-75675f5897-qqcnn 1/1 Running 0 18s app=nginx,pod-template-hash=3123191453
   ```
   The created ReplicaSet ensures that there are three `nginx` Pods.
UNIT TEXT:
<<<
Note:
You must specify an appropriate selector and Pod template labels in a Deployment
(in this case, `app: nginx`).
>>>
Context after:
Do not overlap labels or selectors with other controllers (including other Deployments and StatefulSets). Kubernetes doesn't stop you from overlapping, and if multiple controllers have overlapping selectors those controllers might conflict and behave unexpectedly.

----- UNIT 9 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment > Proportional scaling
Type: list
Context before:
For example, you are running a Deployment with 10 replicas, [maxSurge](#max-surge)=3, and [maxUnavailable](#max-unavailable)=2.
UNIT TEXT:
<<<
* Ensure that the 10 replicas in your Deployment are running.
  ```shell
  kubectl get deploy
  ```
  The output is similar to this:

  ```
  NAME DESIRED CURRENT UP-TO-DATE AVAILABLE AGE
  nginx-deployment 10 10 10 10 50s
  ```

* You update to a new image which happens to be unresolvable from inside the cluster.
    ```shell
    kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:sometag
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment image updated
    ```

* The image update starts a new rollout with ReplicaSet nginx-deployment-1989198191, but it's blocked due to the
`maxUnavailable` requirement that you mentioned above. Check out the rollout status:
    ```shell
    kubectl get rs
    ```
      The output is similar to this:
    ```
    NAME DESIRED CURRENT READY AGE
    nginx-deployment-1989198191 5 5 0 9s
    nginx-deployment-618515232 8 8 8 1m
    ```

* Then a new scaling request for the Deployment comes along. The autoscaler increments the Deployment replicas
to 15. The Deployment controller needs to decide where to add these new 5 replicas. If you weren't using
proportional scaling, all 5 of them would be added in the new ReplicaSet. With proportional scaling, you
spread the additional replicas across all ReplicaSets. Bigger proportions go to the ReplicaSets with the
most replicas and lower proportions go to ReplicaSets with less replicas. Any leftovers are added to the
ReplicaSet with the most replicas. ReplicaSets with zero replicas are not scaled up.
>>>
Context after:
In our example above, 3 replicas are added to the old ReplicaSet and 2 replicas are added to the
new ReplicaSet. The rollout process should eventually move all replicas to the new ReplicaSet, assuming
the new replicas become healthy. To confirm this, run:

----- UNIT 10 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting just a ReplicationController
Type: paragraph
Context before:
When using the REST API or go client library, simply delete the ReplicationController object.
UNIT TEXT:
<<<
Once the original is deleted, you can create a new ReplicationController to replace it. As long
as the old and new `.spec.selector` are the same, then the new one will adopt the old pods.
However, it will not make any effort to make existing pods match a new, different pod template.
To update pods to a new spec in a controlled way, use a [rolling update](#rolling-updates).
>>>

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting just a ReplicationController
Type: paragraph
Context before:
You can delete a ReplicationController without affecting any of its pods.
UNIT TEXT:
<<<
Using kubectl, specify the `--cascade=false` option to [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete).
>>>
Context after:
When using the REST API or go client library, simply delete the ReplicationController object.

----- UNIT 13 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
```shell
kubectl apply -f https://kubernetes.io/examples/pods/pod-rs.yaml
```
UNIT TEXT:
<<<
And then create the ReplicaSet however:
>>>
Context after:
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```

----- UNIT 14 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > What's next
Type: list
UNIT TEXT:
<<<
- See the [Declare Network Policy](/docs/tasks/administer-cluster/declare-network-policy/)
  walkthrough for further examples.
- See more [recipes](https://github.com/ahmetb/kubernetes-network-policy-recipes) for common scenarios enabled by the NetworkPolicy resource.
>>>

----- UNIT 15 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies
Type: paragraph
Context before:
If you want to control traffic flow at the IP address or port level (OSI layer 3 or 4), then you might consider using Kubernetes NetworkPolicies for particular applications in your cluster. NetworkPolicies are an application-centric construct which allow you to specify how a pod is allowed to communicate with various network "entities" (we use the word "entity" here to avoid overloading the more common terms such as "endpoints" and "services", which have specific Kubernetes connotations) over the network.
UNIT TEXT:
<<<
The entities that a Pod can communicate with are identified through a combination of the following 3 identifiers:
>>>
Context after:
1. Other pods that are allowed (exception: a pod cannot block access to itself)
2. Namespaces that are allowed
3. IP blocks (exception: traffic to and from the node where a Pod is running is always allowed, regardless of the IP address of the Pod or the node)

----- UNIT 16 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Parallel execution for Jobs
Type: paragraph
UNIT TEXT:
<<<
There are three main types of task suitable to run as a Job:
>>>
Context after:
1. Non-parallel Jobs
   - normally, only one Pod is started, unless the Pod fails.
   - the Job is complete as soon as its Pod terminates successfully.
1. Parallel Jobs with a *fixed completion count*:
   - specify a non-zero positive value for `.spec.completions`.
   - the Job represents the overall task, and is complete when there is one successful Pod for each value in the range 1 to `.spec.completions`.
   - **not implemented yet:** Each Pod is passed a different index in the range 1 to `.spec.completions`.
1. Parallel Jobs with a *work queue*:
   - do not specify `.spec.completions`, defa

----- UNIT 17 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
This example ReplicationController config runs three copies of the nginx web server.
UNIT TEXT:
<<<
[[codenew file="controllers/replication.yaml"]]
>>>
Context after:
Run the example job by downloading the example file and then running this command:

----- UNIT 18 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment > Pod-template-hash label
Type: paragraph
Context before:
Caution:
Do not change this label.
UNIT TEXT:
<<<
The `pod-template-hash` label is added by the Deployment controller to every ReplicaSet that a Deployment creates or adopts.
>>>
Context after:
This label ensures that child ReplicaSets of a Deployment do not overlap. It is generated by hashing the `PodTemplate` of the ReplicaSet and using the resulting hash as the label value that is added to the ReplicaSet selector, Pod template labels,
and in any existing Pods that the ReplicaSet might have.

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

----- UNIT 21 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/) is the next-generation ReplicationController that supports the new [set-based label selector](/docs/concepts/overview/working-with-objects/labels/#set-based-requirement).
It's mainly used by [Deployment](/docs/concepts/workloads/controllers/deployment/) as a mechanism to orchestrate pod creation, deletion and updates.
Note that we recommend using Deployments instead of directly using Replica Sets, unless you require custom update orchestration or don't require updates at all.
>>>

----- UNIT 22 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Writing a Cron Job Spec > Suspend
Type: paragraph
Context before:
The `.spec.suspend` field is also optional.
If it is set to `true`, all subsequent executions are suspended.
This setting does not apply to already started executions.
Defaults to false.
UNIT TEXT:
<<<
Caution:
Executions that are suspended during their scheduled time count as missed jobs.
When `.spec.suspend` changes from `true` to `false` on an existing cron job without a [starting deadline](#starting-deadline), the missed jobs are scheduled immediately.
>>>

----- UNIT 23 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment > Label selector updates
Type: paragraph
Context before:
It is generally discouraged to make label selector updates and it is suggested to plan your selectors up front.
In any case, if you need to perform a label selector update, exercise great caution and make sure you have grasped
all of the implications.
UNIT TEXT:
<<<
Note:
In API version `apps/v1`, a Deployment's label selector is immutable after it gets created.
>>>
Context after:
* Selector additions require the Pod template labels in the Deployment spec to be updated with the new label too,
otherwise a validation error is returned. This change is a non-overlapping one, meaning that the new selector does
not select ReplicaSets and Pods created with the old selector, resulting in orphaning all old ReplicaSets and
creating a new ReplicaSet.
* Selector updates changes the existing value in a selector key -- result in the same behavior as additions.
* Selector removals removes an existing key from the Deployment selector -- do not require any changes in the
Pod template la

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
`Type=Available` with `Status=True` means that your Deployment has minimum availability. Minimum availability is dictated
by the parameters specified in the deployment strategy. `Type=Progressing` with `Status=True` means that your Deployment
is either in the middle of a rollout and it is progressing or that it has successfully completed its progress and the minimum
required new replicas are available (see the Reason of the condition for the particulars - in our case
`Reason=NewReplicaSetAvailable` means that the Deployment is complete).
UNIT TEXT:
<<<
You can check if a Deployment has failed to progress by using `kubectl rollout status`. `kubectl rollout status`
returns a non-zero exit code if the Deployment has exceeded the progression deadline.
>>>
Context after:
```shell
kubectl rollout status deployment/nginx-deployment
```

----- UNIT 26 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > How Daemon Pods are scheduled > Scheduled by default scheduler
Type: paragraph
Context before:
[[feature-state for-kubernetes-version="1.17" state="stable"]]
UNIT TEXT:
<<<
A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:
>>>
Context after:
* Inconsistent Pod behavior: Normal Pods waiting to be scheduled are created
   and in `Pending` state, but DaemonSet pods are not created in `Pending`
   state. This is confusing to the user.
 * [Pod preemption](/docs/concepts/configuration/pod-priority-preemption/)
   is handled by default scheduler. When preemption is enabled, the DaemonSet controller
   will make scheduling decisions without considering pod priority and preemption.

----- UNIT 27 -----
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

----- UNIT 28 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Creating a Cron Job
Type: paragraph
UNIT TEXT:
<<<
Cron jobs require a config file.
This example cron job config `.spec` file prints the current time and a hello message every minute:
>>>
Context after:
[[codenew file="application/job/cronjob.yaml"]]

----- UNIT 29 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Pausing and Resuming a Deployment
Type: list
Context before:
You can pause a Deployment before triggering one or more updates and then resume it. This allows you to
apply multiple fixes in between pausing and resuming without triggering unnecessary rollouts.
UNIT TEXT:
<<<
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
    deployment.apps/nginx-deployment paused
    ```

* Then update the image of the Deployment:
    ```shell
    kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment image updated
    ```

* Notice that no new rollout started:
    ```shell
    kubectl rollout history deployment.v1.apps/nginx-deployment
    ```

    The output is similar to this:
    ```
    deployments "nginx"
    REVISION CHANGE-CAUSE
    1 <none>
    ```
* Get the rollout status to ensure that the Deployment is updated successfully:
    ```shell
    kubectl get rs
    ```

    The output is similar to this:
    ```
    NAME DESIRED CURRENT READY AGE
    nginx-2142116321 3 3 3 2m
    ```

* You can make as many updates as you wish, for example, update the resources that will be used:
    ```shell
    kubectl set resources deployment.v1.apps/nginx-deployment -c=nginx --limits=cpu=200m,memory=512Mi
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment resource requirements updated
    ```

    The initial state of the Deployment prior to pausing it will continue its function, but new updates to
    the Deployment will not have any effect as long as the Deployment is paused.

* Eventually, resume the Deployment and observe a new ReplicaSet coming up with all the new updates:
    ```shell
    kubectl rollout resume deployment.v1.apps/nginx-deployment
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment resumed
    ```
* Watch the status of the rollout until it's done.
    ```shell
    kubectl get rs -w
    ```

    The output is similar to this:
    ```
    NAME DESIRED CURRENT READY AGE
    nginx-2142116321 2 2 2 2m
    nginx-3926361531 2 2 0 6s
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
>>>
Context after:
Note:
You cannot rollback a paused Deployment until you resume it.

----- UNIT 30 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: code_block
Context before:
You can also check on the state of the ReplicaSet:
UNIT TEXT:
<<<
```shell
kubectl describe rs/frontend
```
>>>
Context after:
And you will see output similar to:

----- UNIT 31 -----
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

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest > Replicas
Type: paragraph
UNIT TEXT:
<<<
You can specify how many Pods should run concurrently by setting `.spec.replicas`. The ReplicaSet will create/delete
its Pods to match this number.
>>>
Context after:
If you do not specify `.spec.replicas`, then it defaults to 1.

----- UNIT 33 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec
Type: paragraph
Context before:
As with all other Kubernetes configs, a Deployment needs `.apiVersion`, `.kind`, and `.metadata` fields.
For general information about working with config files, see
[deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/),
configuring containers, and [using kubectl to manage resources](/docs/concepts/overview/working-with-objects/object-management/) documents.
The name of a Deployment object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
A Deployment also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).
>>>

----- UNIT 34 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Creating a Cron Job
Type: code_block
Context before:
Run the example CronJob by using this command:
UNIT TEXT:
<<<
```shell
kubectl create -f https://k8s.io/examples/application/job/cronjob.yaml
```
>>>
Context after:
The output is similar to this:

----- UNIT 35 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Types of Ingress > Name based virtual hosting
Type: paragraph
Context before:
If you create an Ingress resource without any hosts defined in the rules, then any
web traffic to the IP address of your Ingress controller can be matched without a name based
virtual host being required.
UNIT TEXT:
<<<
For example, the following Ingress routes traffic
requested for `first.bar.com` to `service1`, `second.foo.com` to `service2`, and any traffic
to the IP address without a hostname defined in request (that is, without a request header being
presented) to `service3`.
>>>
Context after:
[[codenew file="service/networking/name-virtual-host-ingress-no-third-host.yaml"]]

----- UNIT 36 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest > Pod Selector
Type: paragraph
Context before:
In the ReplicaSet, `.spec.template.metadata.labels` must match `spec.selector`, or it will
be rejected by the API.
UNIT TEXT:
<<<
Note:
For 2 ReplicaSets specifying the same `.spec.selector` but different `.spec.template.metadata.labels` and `.spec.template.spec` fields, each ReplicaSet ignores the Pods created by the other ReplicaSet.
>>>

----- UNIT 37 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
```shell
kubectl rollout status deployment/nginx-deployment
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
Waiting for rollout to finish: 2 out of 3 new replicas have been updated...
error: deployment "nginx" exceeded its progress deadline
```

----- UNIT 38 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Updating an Ingress
Type: code_block
Context before:
```
Name:             test
Namespace:        default
Address:          178.91.123.132
Default backend:  default-http-backend:80 (10.8.2.3:8080)
Rules:
  Host         Path  Backends
  ----         ----  --------
  foo.bar.com
               /foo   service1:80 (10.8.0.90:80)
Annotations:
  nginx.ingress.kubernetes.io/rewrite-target:  /
Events:
  Type     Reason  Age                From                     Message
  ----     ------  ----               ----                     -------
  Normal   ADD     35s                loadbalancer-controller  default/test
```
UNIT TEXT:
<<<
```shell
kubectl edit ingress test
```
>>>
Context after:
This pops up an editor with the existing configuration in YAML format.
Modify it to include the new Host:

----- UNIT 39 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment
Type: paragraph
Context before:
1. Create the Deployment by running the following command:

   ```shell
   kubectl apply -f https://k8s.io/examples/controllers/nginx-deployment.yaml
   ```
UNIT TEXT:
<<<
Note:
  You can specify the `--record` flag to write the command executed in the resource annotation `kubernetes.io/change-cause`.
  The recorded change is useful for future introspection. For example, to see the commands executed in each Deployment revision.
>>>
Context after:
2. Run `kubectl get deployments` to check if the Deployment was created.

   If the Deployment is still being created, the output is similar to the following:
   ```
   NAME READY UP-TO-DATE AVAILABLE AGE
   nginx-deployment 0/3 0 0 1s
   ```
   When you inspect the Deployments in your cluster, the following fields are displayed:
   * `NAME` lists the names of the Deployments in the namespace.
   * `READY` displays how many replicas of the application are available to your users. It follows the pattern ready/desired.
   * `UP-TO-DATE` displays the number of replicas that have been updated to a

----- UNIT 40 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job patterns
Type: paragraph
Context before:
 the user and for the
  system to manage large numbers of Job objects.
- Number of pods created equals number of work items, vs. each Pod can process multiple work items.
  The former typically requires less modification to existing code and containers. The latter
  is better for large numbers of work items, for similar reasons to the previous bullet.
- Several approaches use a work queue. This requires running a queue service,
  and modifications to the existing program or container to make it use the work queue.
  Other approaches are easier to adapt to an existing containerised application.
UNIT TEXT:
<<<
The tradeoffs are summarized here, with columns 2 to 4 corresponding to the above tradeoffs.
The pattern names are also links to examples and more detailed description.
>>>
Context after:
| Pattern | Single Job object | Fewer pods than work items? | Use app unmodified? | Works in Kube 1.1? |
| -------------------------------------------------------------------- |:-----------------:|:---------------------------:|:-------------------:|:-------------------:|
| [Job Template Expansion](/docs/tasks/job/parallel-processing-expansion/) | | | ✓ | ✓ |
| [Queue with Pod Per Work Item](/docs/tasks/job/coarse-parallel-processing-work-queue/) | ✓ | | sometimes | ✓ |
| [Queue with Variable Pod Count](/docs/tasks/job/fine-parallel-processing-work-queue/) | ✓ | ✓ | | ✓ |
| Single Job with Stat

Now answer with 40 JSON lines, n = 1..40.