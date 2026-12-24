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
{"batch": "batch_246", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_246". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > Deleting just a ReplicaSet
Type: paragraph
Context before:
```shell
kubectl proxy --port=8080
curl -X DELETE  'localhost:8080/apis/apps/v1/namespaces/default/replicasets/frontend' \
> -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Orphan"}' \
> -H "Content-Type: application/json"
```
UNIT TEXT:
<<<
Once the original is deleted, you can create a new ReplicaSet to replace it. As long
as the old and new `.spec.selector` are the same, then the new one will adopt the old Pods.
However, it will not make any effort to make existing Pods match a new, different pod template.
To update Pods to a new spec in a controlled way, use a
[Deployment](/docs/concepts/workloads/controllers/deployment/#creating-a-deployment), as ReplicaSets do not support a rolling update directly.
>>>

----- UNIT 2 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
UNIT TEXT:
<<<
In addition to required fields for a Pod, a pod template in a Job must specify appropriate
labels (see [pod selector](#pod-selector)) and an appropriate restart policy.
>>>
Context after:
Only a [`RestartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Never` or `OnFailure` is allowed.

----- UNIT 3 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
Eventually, once the Deployment progress deadline is exceeded, Kubernetes updates the status and the
reason for the Progressing condition:
UNIT TEXT:
<<<
```
Conditions:
  Type            Status  Reason
  ----            ------  ------
  Available       True    MinimumReplicasAvailable
  Progressing     False   ProgressDeadlineExceeded
  ReplicaFailure  True    FailedCreate
```
>>>
Context after:
You can address an issue of insufficient quota by scaling down your Deployment, by scaling down other
controllers you may be running, or by increasing quota in your namespace. If you satisfy the quota
conditions and the Deployment controller then completes the Deployment rollout, you'll see the
Deployment's status update with a successful condition (`Status=True` and `Reason=NewReplicaSetAvailable`).

----- UNIT 4 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Types of Ingress > Name based virtual hosting
Type: paragraph
Context before:
Name-based virtual hosts support routing HTTP traffic to multiple host names at the same IP address.
UNIT TEXT:
<<<
graph LR;
  client([client])-. Ingress-managed <br> load balancer .->ingress[Ingress, 178.91.123.132];
  ingress-->|Host: foo.bar.com|service1[Service service1:80];
  ingress-->|Host: bar.foo.com|service2[Service service2:80];
  subgraph cluster
  ingress;
  service1-->pod1[Pod];
  service1-->pod2[Pod];
  service2-->pod3[Pod];
  service2-->pod4[Pod];
  end
  classDef plain fill:#ddd,stroke:#fff,stroke-width:4px,color:#000;
  classDef k8s fill:#326ce5,stroke:#fff,stroke-width:4px,color:#fff;
  classDef cluster fill:#fff,stroke:#bbb,stroke-width:2px,color:#326ce5;
  class ingress,service1,service2,pod1,pod2,pod3,pod4 k8s;
  class client plain;
  class cluster cluster;
>>>
Context after:
The following Ingress tells the backing load balancer to route requests based on
the [Host header](https://tools.ietf.org/html/rfc7230#section-5.4).

----- UNIT 5 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Writing a Cron Job Spec > Starting Deadline
Type: paragraph
Context before:
The `.spec.startingDeadlineSeconds` field is optional.
It stands for the deadline in seconds for starting the job if it misses its scheduled time for any reason.
After the deadline, the cron job does not start the job.
Jobs that do not meet their deadline in this way count as failed jobs.
If this field is not specified, the jobs have no deadline.
UNIT TEXT:
<<<
The CronJob controller counts how many missed schedules happen for a cron job. If there are more than 100 missed schedules, the cron job is no longer scheduled. When `.spec.startingDeadlineSeconds` is not set, the CronJob controller counts missed schedules from `status.lastScheduleTime` until now.
>>>
Context after:
For example, one cron job is supposed to run every minute, the `status.lastScheduleTime` of the cronjob is 5:00am, but now it's 7:00am. That means 120 schedules were missed, so the cron job is no longer scheduled.

----- UNIT 6 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
Context before:
```shell
kubectl get rs
```
UNIT TEXT:
<<<
And see the frontend one you created:
>>>
Context after:
```shell
NAME       DESIRED   CURRENT   READY   AGE
frontend   3         3         3       6s
```

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Default policies > Default allow all ingress traffic
Type: paragraph
Context before:
If you want to allow all traffic to all pods in a namespace (even if policies are added that cause some pods to be treated as "isolated"), you can create a policy that explicitly allows all traffic in that namespace.
UNIT TEXT:
<<<
[[codenew file="service/networking/network-policy-allow-all-ingress.yaml"]]
>>>

----- UNIT 9 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```
UNIT TEXT:
<<<
You shall see that the ReplicaSet has acquired the Pods and has only created new ones according to its spec until the
number of its new Pods and the original matches its desired count. As fetching the Pods:
>>>
Context after:
```shell
kubectl get pods
```

----- UNIT 10 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Creating a Cron Job
Type: paragraph
Context before:
```shell
kubectl get jobs --watch
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
NAME               COMPLETIONS   DURATION   AGE
hello-4111706356   0/1                      0s
hello-4111706356   0/1           0s         0s
hello-4111706356   1/1           5s         5s
```

----- UNIT 11 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Advanced usage > Specifying your own Pod selector
Type: paragraph
Context before:
Here is an example of a case when you might want to use this feature.
UNIT TEXT:
<<<
Say Job `old` is already running. You want existing Pods
to keep running, but you want the rest of the Pods it creates
to use a different pod template and for the Job to have a new name.
You cannot update the Job because these fields are not updatable.
Therefore, you delete Job `old` but _leave its pods
running_, using `kubectl delete jobs/old --cascade=false`.
Before deleting it, you make a note of what selector it uses:
>>>
Context after:
```shell
kubectl get job old -o yaml
```

----- UNIT 12 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > SCTP support
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="beta"]]
UNIT TEXT:
<<<
As a beta feature, this is enabled by default. To disable SCTP at a cluster level, you (or your cluster administrator) will need to disable the `SCTPSupport` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) for the API server with `--feature-gates=SCTPSupport=false,…`.
When the feature gate is enabled, you can set the `protocol` field of a NetworkPolicy to `SCTP`.
>>>
Context after:
Note:
You must be using a CNI plugin that supports SCTP protocol NetworkPolicies.

----- UNIT 13 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: paragraph
Context before:
```shell
pods=$(kubectl get pods --selector=job-name=pi --output=jsonpath='{.items[*].metadata.name}')
echo $pods
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
pi-5rwd7
```

----- UNIT 14 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Types of Ingress > Simple fanout
Type: paragraph
Context before:
would require an Ingress such as:
UNIT TEXT:
<<<
[[codenew file="service/networking/simple-fanout-example.yaml"]]
>>>
Context after:
When you create the Ingress with `kubectl apply -f`:

----- UNIT 15 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment
Type: list
Context before:
Before you begin, make sure your Kubernetes cluster is up and running.
Follow the steps given below to create the above Deployment:
UNIT TEXT:
<<<
1. Create the Deployment by running the following command:

   ```shell
   kubectl apply -f https://k8s.io/examples/controllers/nginx-deployment.yaml
   ```
>>>
Context after:
Note:
  You can specify the `--record` flag to write the command executed in the resource annotation `kubernetes.io/change-cause`.
  The recorded change is useful for future introspection. For example, to see the commands executed in each Deployment revision.

----- UNIT 16 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Writing a Cron Job Spec > Concurrency Policy
Type: paragraph
UNIT TEXT:
<<<
The `.spec.concurrencyPolicy` field is also optional.
It specifies how to treat concurrent executions of a job that is created by this cron job.
The spec may specify only one of the following concurrency policies:
>>>
Context after:
* `Allow` (default): The cron job allows concurrently running jobs
* `Forbid`: The cron job does not allow concurrent runs; if it is time for a new job run and the previous job run hasn't finished yet, the cron job skips the new job run
* `Replace`: If it is time for a new job run and the previous job run hasn't finished yet, the cron job replaces the currently running job run with a new job run

----- UNIT 17 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job termination and cleanup
Type: paragraph
Context before:
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: pi-with-timeout
spec:
  backoffLimit: 5
  activeDeadlineSeconds: 100
  template:
    spec:
      containers:
      - name: pi
        image: perl
        command: ["perl",  "-Mbignum=bpi", "-wle", "print bpi(2000)"]
      restartPolicy: Never
```
UNIT TEXT:
<<<
Note that both the Job spec and the [Pod template spec](/docs/concepts/workloads/pods/init-containers/#detailed-behavior) within the Job have an `activeDeadlineSeconds` field. Ensure that you set this field at the proper level.
>>>
Context after:
Keep in mind that the `restartPolicy` applies to the Pod, and not to the Job itself: there is no automatic Job restart once the Job status is `type: Failed`.
That is, the Job termination mechanisms activated with `.spec.activeDeadlineSeconds` and `.spec.backoffLimit` result in a permanent Job failure that requires manual intervention to resolve.

----- UNIT 18 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Advanced usage > Specifying your own Pod selector
Type: paragraph
Context before:
Be very careful when doing this. If you specify a label selector which is not
unique to the pods of that Job, and which matches unrelated Pods, then pods of the unrelated
job may be deleted, or this Job may count other Pods as completing it, or one or both
Jobs may refuse to create Pods or run to completion. If a non-unique selector is
chosen, then other controllers (e.g. ReplicationController) and their Pods may behave
in unpredictable ways too. Kubernetes will not stop you from making a mistake when
specifying `.spec.selector`.
UNIT TEXT:
<<<
Here is an example of a case when you might want to use this feature.
>>>
Context after:
Say Job `old` is already running. You want existing Pods
to keep running, but you want the rest of the Pods it creates
to use a different pod template and for the Job to have a new name.
You cannot update the Job because these fields are not updatable.
Therefore, you delete Job `old` but _leave its pods
running_, using `kubectl delete jobs/old --cascade=false`.
Before deleting it, you make a note of what selector it uses:

----- UNIT 19 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Default policies > Default allow all egress traffic
Type: paragraph
UNIT TEXT:
<<<
If you want to allow all traffic from all pods in a namespace (even if policies are added that cause some pods to be treated as "isolated"), you can create a policy that explicitly allows all egress traffic in that namespace.
>>>
Context after:
[[codenew file="service/networking/network-policy-allow-all-egress.yaml"]]

----- UNIT 20 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
You can address an issue of insufficient quota by scaling down your Deployment, by scaling down other
controllers you may be running, or by increasing quota in your namespace. If you satisfy the quota
conditions and the Deployment controller then completes the Deployment rollout, you'll see the
Deployment's status update with a successful condition (`Status=True` and `Reason=NewReplicaSetAvailable`).
UNIT TEXT:
<<<
```
Conditions:
  Type          Status  Reason
  ----          ------  ------
  Available     True    MinimumReplicasAvailable
  Progressing   True    NewReplicaSetAvailable
```
>>>
Context after:
`Type=Available` with `Status=True` means that your Deployment has minimum availability. Minimum availability is dictated
by the parameters specified in the deployment strategy. `Type=Progressing` with `Status=True` means that your Deployment
is either in the middle of a rollout and it is progressing or that it has successfully completed its progress and the minimum
required new replicas are available (see the Reason of the condition for the particulars - in our case
`Reason=NewReplicaSetAvailable` means that the Deployment is complete).

----- UNIT 21 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment
Type: paragraph
UNIT TEXT:
<<<
Note:
A Deployment's rollout is triggered if and only if the Deployment's Pod template (that is, `.spec.template`)
is changed, for example if the labels or container images of the template are updated. Other updates, such as scaling the Deployment, do not trigger a rollout.
>>>
Context after:
Follow the steps given below to update your Deployment:

----- UNIT 22 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Creating a Cron Job
Type: paragraph
Context before:
```
cronjob.batch/hello created
```
UNIT TEXT:
<<<
After creating the cron job, get its status using this command:
>>>
Context after:
```shell
kubectl get cronjob hello
```

----- UNIT 23 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job termination and cleanup
Type: code_block
Context before:
Example:
UNIT TEXT:
<<<
```yaml
apiVersion: batch/v1
kind: Job
metadata:
  name: pi-with-timeout
spec:
  backoffLimit: 5
  activeDeadlineSeconds: 100
  template:
    spec:
      containers:
      - name: pi
        image: perl
        command: ["perl",  "-Mbignum=bpi", "-wle", "print bpi(2000)"]
      restartPolicy: Never
```
>>>
Context after:
Note that both the Job spec and the [Pod template spec](/docs/concepts/workloads/pods/init-containers/#detailed-behavior) within the Job have an `activeDeadlineSeconds` field. Ensure that you set this field at the proper level.

----- UNIT 24 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: code_block
Context before:
```shell
kubectl describe replicationcontrollers/nginx
```
UNIT TEXT:
<<<
```
Name:        nginx
Namespace:   default
Selector:    app=nginx
Labels:      app=nginx
Annotations:    <none>
Replicas:    3 current / 3 desired
Pods Status: 0 Running / 3 Waiting / 0 Succeeded / 0 Failed
Pod Template:
  Labels:       app=nginx
  Containers:
   nginx:
    Image:              nginx
    Port:               80/TCP
    Environment:        <none>
    Mounts:             <none>
  Volumes:              <none>
Events:
  FirstSeen       LastSeen     Count    From                        SubobjectPath    Type      Reason              Message
  ---------       --------     -----    ----                        -------------    ----      ------              -------
  20s             20s          1        {replication-controller }                    Normal    SuccessfulCreate    Created pod: nginx-qrm3m
  20s             20s          1        {replication-controller }                    Normal    SuccessfulCreate    Created pod: nginx-3ntk0
  20s             20s          1        {replication-controller }                    Normal    SuccessfulCreate    Created pod: nginx-4ok8v
```
>>>
Context after:
Here, three pods are created, but none is running yet, perhaps because the image is being pulled.
A little later, the same command may show:

----- UNIT 25 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Running Pods on select Nodes
Type: paragraph
UNIT TEXT:
<<<
If you specify a `.spec.template.spec.nodeSelector`, then the DaemonSet controller will
create Pods on nodes which match that [node
selector](/docs/concepts/scheduling-eviction/assign-pod-node/). Likewise if you specify a `.spec.template.spec.affinity`,
then DaemonSet controller will create Pods on nodes which match that [node affinity](/docs/concepts/scheduling-eviction/assign-pod-node/).
If you do not specify either, then the DaemonSet controller will create Pods on all nodes.
>>>

----- UNIT 26 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Parallel execution for Jobs
Type: paragraph
Context before:
For a _work queue_ Job, you must leave `.spec.completions` unset, and set `.spec.parallelism` to
a non-negative integer.
UNIT TEXT:
<<<
For more information about how to make use of the different types of job, see the [job patterns](#job-patterns) section.
>>>

----- UNIT 27 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Revision History Limit
Type: paragraph
Context before:
A Deployment's revision history is stored in the ReplicaSets it controls.
UNIT TEXT:
<<<
`.spec.revisionHistoryLimit` is an optional field that specifies the number of old ReplicaSets to retain
to allow rollback. These old ReplicaSets consume resources in `etcd` and crowd the output of `kubectl get rs`. The configuration of each Deployment revision is stored in its ReplicaSets; therefore, once an old ReplicaSet is deleted, you lose the ability to rollback to that revision of Deployment. By default, 10 old ReplicaSets will be kept, however its ideal value depends on the frequency and stability of new Deployments.
>>>
Context after:
More specifically, setting this field to zero means that all old ReplicaSets with 0 replicas will be cleaned up.
In this case, a new Deployment rollout cannot be undone, since its revision history is cleaned up.

----- UNIT 28 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource > Resource backends
Type: paragraph
Context before:
[[codenew file="service/networking/ingress-resource-backend.yaml"]]
UNIT TEXT:
<<<
After creating the Ingress above, you can view it with the following command:
>>>
Context after:
```bash
kubectl describe ingress ingress-resource-backend
```

----- UNIT 29 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Responsibilities of the ReplicationController
Type: paragraph
UNIT TEXT:
<<<
The ReplicationController simply ensures that the desired number of pods matches its label selector and are operational. Currently, only terminated pods are excluded from its count. In the future, [readiness](https://issue.k8s.io/620) and other information available from the system may be taken into account, we may add more controls over the replacement policy, and we plan to emit events that could be used by external clients to implement arbitrarily sophisticated replacement and/or scale-down policies.
>>>
Context after:
The ReplicationController is forever constrained to this narrow responsibility. It itself will not perform readiness nor liveness probes. Rather than performing auto-scaling, it is intended to be controlled by an external auto-scaler (as discussed in [#492](https://issue.k8s.io/492)), which would change its `replicas` field. We will not add scheduling policies (for example, [spreading](https://issue.k8s.io/367#issuecomment-48428019)) to the ReplicationController. Nor should it verify that the pods controlled match the currently specified template, as that would obstruct auto-sizing and other a

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Selector
Type: paragraph
Context before:
The `.spec.selector` field is a pod selector. It works the same as the `.spec.selector` of
a [Job](/docs/concepts/workloads/controllers/job/).
UNIT TEXT:
<<<
As of Kubernetes 1.8, you must specify a pod selector that matches the labels of the
`.spec.template`. The pod selector will no longer be defaulted when left empty. Selector
defaulting was not compatible with `kubectl apply`. Also, once a DaemonSet is created,
its `.spec.selector` can not be mutated. Mutating the pod selector can lead to the
unintentional orphaning of Pods, and it was found to be confusing to users.
>>>
Context after:
The `.spec.selector` is an object consisting of two fields:

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
```shell
kubectl get pods
```
UNIT TEXT:
<<<
Will reveal in its output:
>>>
Context after:
```shell
NAME             READY   STATUS    RESTARTS   AGE
frontend-hmmj2   1/1     Running   0          9s
pod1             1/1     Running   0          36s
pod2             1/1     Running   0          36s
```

----- UNIT 33 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController
Type: paragraph
Context before:
Note:
A [`Deployment`](/docs/concepts/workloads/controllers/deployment/) that configures a [`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/) is now the recommended way to set up replication.
UNIT TEXT:
<<<
A _ReplicationController_ ensures that a specified number of pod replicas are running at any one
time. In other words, a ReplicationController makes sure that a pod or a homogeneous set of pods is
always up and available.
>>>

----- UNIT 34 -----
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

----- UNIT 35 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Writing a Cron Job Spec > Starting Deadline
Type: paragraph
Context before:
If the `.spec.startingDeadlineSeconds` field is set (not null), the CronJob controller counts how many missed jobs occurred from the value of `.spec.startingDeadlineSeconds` until now.
UNIT TEXT:
<<<
For example, if it is set to `200`, it counts how many missed schedules occurred in the last 200 seconds. In that case, if there were more than 100 missed schedules in the last 200 seconds, the cron job is no longer scheduled.
>>>

----- UNIT 36 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > ReplicaSet as a Horizontal Pod Autoscaler Target
Type: code_block
Context before:
Alternatively, you can use the `kubectl autoscale` command to accomplish the same
(and it's easier!)
UNIT TEXT:
<<<
```shell
kubectl autoscale rs frontend --max=10 --min=3 --cpu-percent=50
```
>>>

----- UNIT 37 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Selector
Type: paragraph
UNIT TEXT:
<<<
The `.spec.selector` field is a [label selector](/docs/concepts/overview/working-with-objects/labels/#label-selectors). A ReplicationController
manages all the pods with labels that match the selector. It does not distinguish
between pods that it created or deleted and pods that another person or process created or
deleted. This allows the ReplicationController to be replaced without affecting the running pods.
>>>
Context after:
If specified, the `.spec.template.metadata.labels` must be equal to the `.spec.selector`, or it will
be rejected by the API. If `.spec.selector` is unspecified, it will be defaulted to
`.spec.template.metadata.labels`.

----- UNIT 38 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
```
nginx-3ntk0 nginx-4ok8v nginx-qrm3m
```
UNIT TEXT:
<<<
Here, the selector is the same as the selector for the ReplicationController (seen in the
`kubectl describe` output), and in a different form in `replication.yaml`. The `--output=jsonpath` option
specifies an expression that just gets the name from each pod in the returned list.
>>>

----- UNIT 39 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Default policies > Default deny all egress traffic
Type: paragraph
Context before:
[[codenew file="service/networking/network-policy-default-deny-egress.yaml"]]
UNIT TEXT:
<<<
This ensures that even pods that aren't selected by any other NetworkPolicy will not be allowed egress traffic. This policy does not
change the default ingress isolation behavior.
>>>

----- UNIT 40 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > The NetworkPolicy resource
Type: paragraph
Context before:
__policyTypes__: Each NetworkPolicy includes a `policyTypes` list which may include either `Ingress`, `Egress`, or both. The `policyTypes` field indicates whether or not the given policy applies to ingress traffic to selected pod, egress traffic from selected pods, or both. If no `policyTypes` are specified on a NetworkPolicy then by default `Ingress` will always be set and `Egress` will be set if the NetworkPolicy has any egress rules.
UNIT TEXT:
<<<
__ingress__: Each NetworkPolicy may include a list of allowed `ingress` rules. Each rule allows traffic which matches both the `from` and `ports` sections. The example policy contains a single rule, which matches traffic on a single port, from one of three sources, the first specified via an `ipBlock`, the second via a `namespaceSelector` and the third via a `podSelector`.
>>>
Context after:
__egress__: Each NetworkPolicy may include a list of allowed `egress` rules. Each rule allows traffic which matches both the `to` and `ports` sections. The example policy contains a single rule, which matches traffic on a single port to any destination in `10.0.0.0/24`.

Now answer with 40 JSON lines, n = 1..40.