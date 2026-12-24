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
You will label 37 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 37 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_146", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_146". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The .spec.selector must match .spec.template.metadata.labels.
Old value: .spec.template.metadata.labels
New value: .spec.template.spec.selectorLabels

WHAT THE INCOMING DOCUMENT SAYS
~~~~
These two parts must agree. The `.spec.selector` must match `.spec.template.spec.selectorLabels`. If the selector does not match, the API server rejects the object when you try to create it.
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
```shell
kubectl apply -f https://kubernetes.io/examples/pods/pod-rs.yaml
```
UNIT TEXT:
<<<
The new Pods will be acquired by the ReplicaSet, and then immediately terminated as the ReplicaSet would be over
its desired count.
>>>
Context after:
Fetching the Pods:

----- UNIT 2 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Common usage patterns > Rolling updates
Type: paragraph
UNIT TEXT:
<<<
The ReplicationController is designed to facilitate rolling updates to a service by replacing pods one-by-one.
>>>
Context after:
As explained in [#1353](https://issue.k8s.io/1353), the recommended approach is to create a new ReplicationController with 1 replica, scale the new (+1) and old (-1) controllers one by one, and then delete the old controller after it reaches 0 replicas. This predictably updates the set of pods regardless of unexpected failures.

----- UNIT 3 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting a ReplicationController and its Pods
Type: paragraph
UNIT TEXT:
<<<
To delete a ReplicationController and all its pods, use [`kubectl
delete`](/docs/reference/generated/kubectl/kubectl-commands#delete). Kubectl will scale the ReplicationController to zero and wait
for it to delete each pod before deleting the ReplicationController itself. If this kubectl
command is interrupted, it can be restarted.
>>>
Context after:
When using the REST API or go client library, you need to do the steps explicitly (scale replicas to
0, wait for pod deletions, then delete the ReplicationController).

----- UNIT 4 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: paragraph
Context before:
```shell
kubectl scale deployment.v1.apps/nginx-deployment --replicas=10
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
deployment.apps/nginx-deployment scaled
```

----- UNIT 5 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > Isolating Pods from a ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
You can remove Pods from a ReplicaSet by changing their labels. This technique may be used to remove Pods
from service for debugging, data recovery, etc. Pods that are removed in this way will be replaced automatically (
assuming that the number of replicas is not also changed).
>>>

----- UNIT 6 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees > Pod Management Policies > Parallel Pod Management
Type: paragraph
UNIT TEXT:
<<<
`Parallel` pod management tells the StatefulSet controller to launch or
terminate all Pods in parallel, and to not wait for Pods to become Running
and Ready or completely terminated prior to launching or terminating another
Pod. This option only affects the behavior for scaling operations. Updates are not
affected.
>>>

----- UNIT 7 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
Context before:
As mentioned in the [limitations](#limitations) section, you are responsible for
creating the [Headless Service](/docs/concepts/services-networking/service/#headless-services)
responsible for the network identity of the pods.
UNIT TEXT:
<<<
Here are some examples of choices for Cluster Domain, Service name,
StatefulSet name, and how that affects the DNS names for the StatefulSet's Pods.
>>>
Context after:
Cluster Domain | Service (ns/name) | StatefulSet (ns/name) | StatefulSet Domain | Pod DNS | Pod Hostname |
-------------- | ----------------- | ----------------- | -------------- | ------- | ------------ |
 cluster.local | default/nginx | default/web | nginx.default.svc.cluster.local | web-{0..N-1}.nginx.default.svc.cluster.local | web-{0..N-1} |
 cluster.local | foo/nginx | foo/web | nginx.foo.svc.cluster.local | web-{0..N-1}.nginx.foo.svc.cluster.local | web-{0..N-1} |
 kube.local | foo/nginx | foo/web | nginx.foo.svc.kube.local | web-{0..N-1}.nginx.foo.svc.kube.local | web-{0..N-1} |

----- UNIT 8 -----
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

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Revision History Limit
Type: paragraph
UNIT TEXT:
<<<
A Deployment's revision history is stored in the ReplicaSets it controls.
>>>
Context after:
`.spec.revisionHistoryLimit` is an optional field that specifies the number of old ReplicaSets to retain
to allow rollback. These old ReplicaSets consume resources in `etcd` and crowd the output of `kubectl get rs`. The configuration of each Deployment revision is stored in its ReplicaSets; therefore, once an old ReplicaSet is deleted, you lose the ability to rollback to that revision of Deployment. By default, 10 old ReplicaSets will be kept, however its ideal value depends on the frequency and stability of new Deployments.

----- UNIT 11 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > How Daemon Pods are scheduled > Scheduled by default scheduler
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for-kubernetes-version="1.17" state="stable"]]
>>>
Context after:
A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:

----- UNIT 12 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: code_block
Context before:
Saving this manifest into `frontend.yaml` and submitting it to a Kubernetes cluster will
create the defined ReplicaSet and the Pods that it manages.
UNIT TEXT:
<<<
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```
>>>
Context after:
You can then get the current ReplicaSets deployed:

----- UNIT 13 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Use Case
Type: list
Context before:
The following are typical use cases for Deployments:
UNIT TEXT:
<<<
* [Create a Deployment to rollout a ReplicaSet](#creating-a-deployment). The ReplicaSet creates Pods in the background. Check the status of the rollout to see if it succeeds or not.
* [Declare the new state of the Pods](#updating-a-deployment) by updating the PodTemplateSpec of the Deployment. A new ReplicaSet is created and the Deployment manages moving the Pods from the old ReplicaSet to the new one at a controlled rate. Each new ReplicaSet updates the revision of the Deployment.
* [Rollback to an earlier Deployment revision](#rolling-back-a-deployment) if the current state of the Deployment is not stable. Each rollback updates the revision of the Deployment.
* [Scale up the Deployment to facilitate more load](#scaling-a-deployment).
* [Pause the Deployment](#pausing-and-resuming-a-deployment) to apply multiple fixes to its PodTemplateSpec and then resume it to start a new rollout.
* [Use the status of the Deployment](#deployment-status) as an indicator that a rollout has stuck.
* [Clean up older ReplicaSets](#clean-up-policy) that you don't need anymore.
>>>

----- UNIT 14 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
See the [Kubernetes API conventions](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#typical-status-properties) for more information on status conditions.
UNIT TEXT:
<<<
Note:
Kubernetes takes no action on a stalled Deployment other than to report a status condition with
`Reason=ProgressDeadlineExceeded`. Higher level orchestrators can take advantage of it and act accordingly, for
example, rollback the Deployment to its previous version.
>>>
Context after:
Note:
If you pause a Deployment, Kubernetes does not check progress against your specified deadline.
You can safely pause a Deployment in the middle of a rollout and resume without triggering
the condition for exceeding the deadline.

----- UNIT 15 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > How a ReplicaSet works
Type: paragraph
UNIT TEXT:
<<<
A ReplicaSet is defined with fields, including a selector that specifies how to identify Pods it can acquire, a number
of replicas indicating how many Pods it should be maintaining, and a pod template specifying the data of new Pods
it should create to meet the number of replicas criteria. A ReplicaSet then fulfills its purpose by creating
and deleting Pods as needed to reach the desired number. When a ReplicaSet needs to create new Pods, it uses its Pod
template.
>>>
Context after:
A ReplicaSet is linked to its Pods via the Pods' [metadata.ownerReferences](/docs/concepts/workloads/controllers/garbage-collection/#owners-and-dependents)
field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning
ReplicaSet's identifying information within their ownerReferences field. It's through this link that the ReplicaSet
knows of the state of the Pods it is maintaining and plans accordingly.

----- UNIT 16 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
You can check if a Deployment has failed to progress by using `kubectl rollout status`. `kubectl rollout status`
returns a non-zero exit code if the Deployment has exceeded the progression deadline.
UNIT TEXT:
<<<
```shell
kubectl rollout status deployment/nginx-deployment
```
>>>
Context after:
The output is similar to this:

----- UNIT 17 -----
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

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
```
replicationcontroller/nginx created
```
UNIT TEXT:
<<<
Check on the status of the ReplicationController using this command:
>>>
Context after:
```shell
kubectl describe replicationcontrollers/nginx
```

----- UNIT 20 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > How a ReplicationController Works
Type: paragraph
Context before:
ReplicationController is often abbreviated to "rc" in discussion, and as a shortcut in
kubectl commands.
UNIT TEXT:
<<<
A simple case is to create one ReplicationController object to reliably run one instance of
a Pod indefinitely. A more complex use case is to run several identical replicas of a replicated
service, such as web servers.
>>>

----- UNIT 21 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > Rolling Updates > Partitions
Type: paragraph
UNIT TEXT:
<<<
The `RollingUpdate` update strategy can be partitioned, by specifying a
`.spec.updateStrategy.rollingUpdate.partition`. If a partition is specified, all Pods with an
ordinal that is greater than or equal to the partition will be updated when the StatefulSet's
`.spec.template` is updated. All Pods with an ordinal that is less than the partition will not
be updated, and, even if they are deleted, they will be recreated at the previous version. If a
StatefulSet's `.spec.updateStrategy.rollingUpdate.partition` is greater than its `.spec.replicas`,
updates to its `.spec.template` will not be propagated to its Pods.
In most cases you will not need to use a partition, but they are useful if you want to stage an
update, roll out a canary, or perform a phased roll out.
>>>

----- UNIT 22 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest
Type: paragraph
Context before:
The name of a ReplicaSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
A ReplicaSet also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).
>>>

----- UNIT 23 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > Deleting just a ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete) with the `--cascade=false` option.
When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Orphan`.
For example:
>>>
Context after:
```shell
kubectl proxy --port=8080
curl -X DELETE  'localhost:8080/apis/apps/v1/namespaces/default/replicasets/frontend' \
> -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Orphan"}' \
> -H "Content-Type: application/json"
```

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Components
Type: list
Context before:
In the above example:
UNIT TEXT:
<<<
* A Headless Service, named `nginx`, is used to control the network domain.
* The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
* The `volumeClaimTemplates` will provide stable storage using [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) provisioned by a PersistentVolume Provisioner.
>>>
Context after:
The name of a StatefulSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

----- UNIT 26 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: list
Context before:
Your Deployment may get stuck trying to deploy its newest ReplicaSet without ever completing. This can occur
due to some of the following factors:
UNIT TEXT:
<<<
* Insufficient quota
* Readiness probe failures
* Image pull errors
* Insufficient permissions
* Limit ranges
* Application runtime misconfiguration
>>>
Context after:
One way you can detect this condition is to specify a deadline parameter in your Deployment spec:
([`.spec.progressDeadlineSeconds`](#progress-deadline-seconds)). `.spec.progressDeadlineSeconds` denotes the
number of seconds the Deployment controller waits before indicating (in the Deployment status) that the
Deployment progress has stalled.

----- UNIT 27 -----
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

----- UNIT 28 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Components
Type: paragraph
UNIT TEXT:
<<<
The example below demonstrates the components of a StatefulSet.
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  ports:
  - port: 80
    name: web
  clusterIP: None
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: nginx # has to match .spec.template.metadata.labels
  serviceName: "nginx"
  replicas: 3 # by default is 1
  template:
    metadata:
      labels:
        app: nginx # has to match .spec.selector.matchLabels
    spec:
      terminationGracePeriodSeconds: 10
      containers:
      - name: nginx
        image: k8s.gc

----- UNIT 29 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Complete Deployment
Type: code_block
Context before:
```shell
echo $?
```
UNIT TEXT:
<<<
```
0
```
>>>

----- UNIT 30 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: code_block
Context before:
You shall see that the ReplicaSet has acquired the Pods and has only created new ones according to its spec until the
number of its new Pods and the original matches its desired count. As fetching the Pods:
UNIT TEXT:
<<<
```shell
kubectl get pods
```
>>>
Context after:
Will reveal in its output:

----- UNIT 31 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Alternatives to ReplicaSet > Bare Pods
Type: paragraph
UNIT TEXT:
<<<
Unlike the case where a user directly created Pods, a ReplicaSet replaces Pods that are deleted or terminated for any reason, such as in the case of node failure or disruptive node maintenance, such as a kernel upgrade. For this reason, we recommend that you use a ReplicaSet even if your application requires only a single Pod. Think of it similarly to a process supervisor, only it supervises multiple Pods across multiple nodes instead of individual processes on a single node. A ReplicaSet delegates local container restarts to some agent on the node (for example, Kubelet or Docker).
>>>

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
UNIT TEXT:
<<<
In addition to required fields for a Pod, a pod template in a ReplicationController must specify appropriate
labels and an appropriate restart policy. For labels, make sure not to overlap with other controllers. See [pod selector](#pod-selector).
>>>
Context after:
Only a [`.spec.template.spec.restartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Always` is allowed, which is the default if not specified.

----- UNIT 33 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment
Type: list
Context before:
Get more details on your updated Deployment:
UNIT TEXT:
<<<
* After the rollout succeeds, you can view the Deployment by running `kubectl get deployments`.
    The output is similar to this:
    ```
    NAME READY UP-TO-DATE AVAILABLE AGE
    nginx-deployment 3/3 3 3 36s
    ```

* Run `kubectl get rs` to see that the Deployment updated the Pods by creating a new ReplicaSet and scaling it
up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.

    ```shell
    kubectl get rs
    ```

    The output is similar to this:
    ```
    NAME DESIRED CURRENT READY AGE
    nginx-deployment-1564180365 3 3 3 6s
    nginx-deployment-2035384211 0 0 0 36s
    ```

* Running `get pods` should now show only the new Pods:

    ```shell
    kubectl get pods
    ```

    The output is similar to this:
    ```
    NAME READY STATUS RESTARTS AGE
    nginx-deployment-1564180365-khku8 1/1 Running 0 14s
    nginx-deployment-1564180365-nacti 1/1 Running 0 14s
    nginx-deployment-1564180365-z9gth 1/1 Running 0 14s
    ```

    Next time you want to update these Pods, you only need to update the Deployment's Pod template again.

    Deployment ensures that only a certain number of Pods are down while they are being updated. By default,
    it ensures that at least 75% of the desired number of Pods are up (25% max unavailable).

    Deployment also ensures that only a certain number of Pods are created above the desired number of Pods.
    By default, it ensures that at most 125% of the desired number of Pods are up (25% max surge).

    For example, if you look at the above Deployment closely, you will see that it first created a new Pod,
    then deleted some old Pods, and created new ones. It does not kill old Pods until a sufficient number of
    new Pods have come up, and does not create new Pods until a sufficient number of old Pods have been killed.
    It makes sure that at least 2 Pods are available and that at max 4 Pods in total are available.

* Get details of your Deployment:
  ```shell
  kubectl describe deployments
  ```
  The output is similar to this:
  ```
  Name: nginx-deployment
  Namespace: default
  CreationTimestamp: Thu, 30 Nov 2017 10:56:25 +0000
  Labels: app=nginx
  Annotations: deployment.kubernetes.io/revision=2
  Selector: app=nginx
  Replicas: 3 desired | 3 updated | 3 total | 3 available | 0 unavailable
  StrategyType: RollingUpdate
  MinReadySeconds: 0
  RollingUpdateStrategy: 25% max unavailable, 25% max surge
  Pod Template:
    Labels: app=nginx
     Containers:
      nginx:
        Image: nginx:1.16.1
        Port: 80/TCP
        Environment: <none>
        Mounts: <none>
      Volumes: <none>
    Conditions:
      Type Status Reason
      ---- ------ ------
      Available True MinimumReplicasAvailable
      Progressing True NewReplicaSetAvailable
    OldReplicaSets: <none>
    NewReplicaSet: nginx-deployment-1564180365 (3/3 replicas created)
    Events:
      Type Reason Age From Message
      ---- ------ ---- ---- -------
      Normal ScalingReplicaSet 2m deployment-controller Scaled up replica set nginx-deployment-2035384211 to 3
      Normal ScalingReplicaSet 24s deployment-controller Scaled up replica set nginx-deployment-1564180365 to 1
      Normal ScalingReplicaSet 22s deployment-controller Scaled down replica set nginx-deployment-2035384211 to 2
      Normal ScalingReplicaSet 22s deployment-controller Scaled up replica set nginx-deployment-1564180365 to 2
      Normal ScalingReplicaSet 19s deployment-controller Scaled down replica set nginx-deployment-2035384211 to 1
      Normal ScalingReplicaSet 19s deployment-controller Scaled up replica set nginx-deployment-1564180365 to 3
      Normal ScalingReplicaSet 14s deployment-controller Scaled down replica set nginx-deployment-2035384211 to 0
    ```
    Here you see that when you first created the Deployment, it created a ReplicaSet (nginx-deployment-2035384211)
    and scaled it up to 3 replicas directly. When you updated the Deployment, it created a new ReplicaSet
    (nginx-deployment-1564180365) and scaled it up to 1 and then scaled down the old ReplicaSet to 2, so that at
    least 2 Pods were available and at most 4 Pods were created at all times. It then continued scaling up and down
    the new and the old ReplicaSet, with the same rolling update strategy. Finally, you'll have 3 available replicas
    in the new ReplicaSet, and the old ReplicaSet is scaled down to 0.
>>>

----- UNIT 34 -----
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

----- UNIT 35 -----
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

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Updating a DaemonSet
Type: paragraph
Context before:
You can modify the Pods that a DaemonSet creates. However, Pods do not allow all
fields to be updated. Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.
UNIT TEXT:
<<<
You can delete a DaemonSet. If you specify `--cascade=false` with `kubectl`, then the Pods
will be left on the nodes. If you subsequently create a new DaemonSet with the same selector,
the new DaemonSet adopts the existing Pods. If any Pods need replacing the DaemonSet replaces
them according to its `updateStrategy`.
>>>
Context after:
You can [perform a rolling update](/docs/tasks/manage-daemon/update-daemon-set/) on a DaemonSet.

Now answer with 37 JSON lines, n = 1..37.