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
You will label 30 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 30 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_105", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_105". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Passing --cascade=false to kubectl delete leaves the managed Pods behind.
Old value: --cascade=false
New value: --cascade=orphan

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -46,9 +46,10 @@
 Deleting a StatefulSet through kubectl will scale it down to 0, thereby deleting all pods that are a part of it. 
-If you want to delete just the StatefulSet and not the pods, use `--cascade=false`.
+If you want to delete just the StatefulSet and not the pods, use `--cascade=orphan`.
+As of Kubernetes v1.21, `--cascade=orphan` replaces `--cascade=false`; the boolean form is no longer supported.
 
 ```shell
-kubectl delete -f <file.yaml> --cascade=false
+kubectl delete -f <file.yaml> --cascade=orphan
 ```
 
-By passing `--cascade=false` to `kubectl delete`, the Pods managed by the StatefulSet are left behind even after the StatefulSet object itself is deleted. If the pods have a label `app=myapp`, you can then delete them as follows:
+By passing `--cascade=orphan` to `kubectl delete`, the Pods managed by the StatefulSet are left behind even after the StatefulSet object itself is deleted. If the pods have a label `app=myapp`, you can then delete them as follows:
 
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: code_block
Context before:
If you create the Pods first:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://kubernetes.io/examples/pods/pod-rs.yaml
```
>>>
Context after:
And then create the ReplicaSet however:

----- UNIT 2 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Selector
Type: list
Context before:
The `.spec.selector` is an object consisting of two fields:
UNIT TEXT:
<<<
* `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
* `matchExpressions` - allows to build more sophisticated selectors by specifying key,
  list of values and an operator that relates the key and values.
>>>
Context after:
When the two are specified the result is ANDed.

----- UNIT 3 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet > Complete deletion of a StatefulSet
Type: paragraph
Context before:
```shell
grace=$(kubectl get pods <stateful-set-pod> --template '{{.spec.terminationGracePeriodSeconds}}')
kubectl delete statefulset -l app=myapp
sleep $grace
kubectl delete pvc -l app=myapp

```
UNIT TEXT:
<<<
In the example above, the Pods have the label `app=myapp`; substitute your own label as appropriate.
>>>

----- UNIT 4 -----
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
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Required Fields
Type: paragraph
Context before:
The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
A DaemonSet also needs a [`.spec`](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) section.
>>>

----- UNIT 7 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
Context before:
ntainers:
   php-redis:
    Image:        gcr.io/google_samples/gb-frontend:v3
    Port:         <none>
    Host Port:    <none>
    Environment:  <none>
    Mounts:       <none>
  Volumes:        <none>
Events:
  Type    Reason            Age   From                   Message
  ----    ------            ----  ----                   -------
  Normal  SuccessfulCreate  117s  replicaset-controller  Created pod: frontend-wtsmm
  Normal  SuccessfulCreate  116s  replicaset-controller  Created pod: frontend-b2zdv
  Normal  SuccessfulCreate  116s  replicaset-controller  Created pod: frontend-vcmts
```
UNIT TEXT:
<<<
And lastly you can check for the Pods brought up:
>>>
Context after:
```shell
kubectl get pods
```

----- UNIT 8 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet > Persistent Volumes
Type: paragraph
Context before:
Deleting the Pods in a StatefulSet will not delete the associated volumes. This is to ensure that you have the chance to copy data off the volume before deleting it. Deleting the PVC after the pods have terminated might trigger deletion of the backing Persistent Volumes depending on the storage class and reclaim policy. You should never assume ability to access a volume after claim deletion.
UNIT TEXT:
<<<
Note:
Use caution when deleting a PVC, as it may lead to data loss.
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
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Create a DaemonSet
Type: paragraph
Context before:
You can describe a DaemonSet in a YAML file. For example, the `daemonset.yaml` file below describes a DaemonSet that runs the fluentd-elasticsearch Docker image:
UNIT TEXT:
<<<
[[codenew file="controllers/daemonset.yaml"]]
>>>
Context after:
Create a DaemonSet based on the YAML file:

----- UNIT 11 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet
Type: paragraph
UNIT TEXT:
<<<
This task shows you how to delete a StatefulSet.
>>>

----- UNIT 12 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Controlling how the garbage collector deletes dependents > Foreground cascading deletion
Type: paragraph
Context before:
Note that in the "foregroundDeletion", only dependents with
`ownerReference.blockOwnerDeletion=true` block the deletion of the owner object.
Kubernetes version 1.7 added an [admission controller](/docs/reference/access-authn-authz/admission-controllers/#ownerreferencespermissionenforcement) that controls user access to set
`blockOwnerDeletion` to true based on delete permissions on the owner object, so that
unauthorized dependents cannot delay deletion of an owner object.
UNIT TEXT:
<<<
If an object's `ownerReferences` field is set by a controller (such as Deployment or ReplicaSet),
blockOwnerDeletion is set automatically and you do not need to manually modify this field.
>>>

----- UNIT 13 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Owners and dependents
Type: paragraph
Context before:
Some Kubernetes objects are owners of other objects. For example, a ReplicaSet
is the owner of a set of Pods. The owned objects are called *dependents* of the
owner object. Every dependent object has a `metadata.ownerReferences` field that
points to the owning object.
UNIT TEXT:
<<<
Sometimes, Kubernetes sets the value of `ownerReference` automatically. For
example, when you create a ReplicaSet, Kubernetes automatically sets the
`ownerReference` field of each Pod in the ReplicaSet. In 1.8, Kubernetes
automatically sets the value of `ownerReference` for objects created or adopted
by ReplicationController, ReplicaSet, StatefulSet, DaemonSet, Deployment, Job
and CronJob.
>>>
Context after:
You can also specify relationships between owners and dependents by manually
setting the `ownerReference` field.

----- UNIT 14 -----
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

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet
Type: paragraph
Context before:
A _DaemonSet_ ensures that all (or some) Nodes run a copy of a Pod. As nodes are added to the
cluster, Pods are added to them. As nodes are removed from the cluster, those Pods are garbage
collected. Deleting a DaemonSet will clean up the Pods it created.
UNIT TEXT:
<<<
Some typical uses of a DaemonSet are:
>>>
Context after:
- running a cluster storage daemon on every node
- running a logs collection daemon on every node
- running a node monitoring daemon on every node

----- UNIT 17 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Known issues
Type: paragraph
UNIT TEXT:
<<<
Tracked at [#26120](https://github.com/kubernetes/kubernetes/issues/26120)
>>>

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Create a DaemonSet
Type: paragraph
UNIT TEXT:
<<<
You can describe a DaemonSet in a YAML file. For example, the `daemonset.yaml` file below describes a DaemonSet that runs the fluentd-elasticsearch Docker image:
>>>
Context after:
[[codenew file="controllers/daemonset.yaml"]]

----- UNIT 20 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
Context before:
```shell
NAME             READY   STATUS    RESTARTS   AGE
frontend-b2zdv   1/1     Running   0          6m36s
frontend-vcmts   1/1     Running   0          6m36s
frontend-wtsmm   1/1     Running   0          6m36s
```
UNIT TEXT:
<<<
You can also verify that the owner reference of these pods is set to the frontend ReplicaSet.
To do this, get the yaml of one of the Pods running:
>>>
Context after:
```shell
kubectl get pods frontend-b2zdv -o yaml
```

----- UNIT 21 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Controlling how the garbage collector deletes dependents > Setting the cascading deletion policy
Type: code_block
Context before:
Here's an example that deletes dependents in foreground:
UNIT TEXT:
<<<
```shell
kubectl proxy --port=8080
curl -X DELETE localhost:8080/apis/apps/v1/namespaces/default/replicasets/my-repset \
  -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Foreground"}' \
  -H "Content-Type: application/json"
```
>>>
Context after:
Here's an example that orphans dependents:

----- UNIT 22 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Controlling how the garbage collector deletes dependents > Setting the cascading deletion policy
Type: paragraph
Context before:
To control the cascading deletion policy, set the `propagationPolicy`
field on the `deleteOptions` argument when deleting an Object. Possible values include "Orphan",
"Foreground", or "Background".
UNIT TEXT:
<<<
Here's an example that deletes dependents in background:
>>>
Context after:
```shell
kubectl proxy --port=8080
curl -X DELETE localhost:8080/apis/apps/v1/namespaces/default/replicasets/my-repset \
  -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Background"}' \
  -H "Content-Type: application/json"
```

----- UNIT 23 -----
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

----- UNIT 24 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Alternatives to DaemonSet > Deployments
Type: paragraph
Context before:
DaemonSets are similar to [Deployments](/docs/concepts/workloads/controllers/deployment/) in that
they both create Pods, and those Pods have processes which are not expected to terminate (e.g. web servers,
storage servers).
UNIT TEXT:
<<<
Use a Deployment for stateless services, like frontends, where scaling up and down the
number of replicas and rolling out updates are more important than controlling exactly which host
the Pod runs on. Use a DaemonSet when it is important that a copy of a Pod always run on
all or certain hosts, and when it needs to start before other Pods.
>>>

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet > Complete deletion of a StatefulSet
Type: paragraph
UNIT TEXT:
<<<
To simply delete everything in a StatefulSet, including the associated pods, you can run a series of commands similar to the following:
>>>
Context after:
```shell
grace=$(kubectl get pods <stateful-set-pod> --template '{{.spec.terminationGracePeriodSeconds}}')
kubectl delete statefulset -l app=myapp
sleep $grace
kubectl delete pvc -l app=myapp

```

----- UNIT 27 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
Context before:
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```
UNIT TEXT:
<<<
You can then get the current ReplicaSets deployed:
>>>
Context after:
```shell
kubectl get rs
```

----- UNIT 28 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
The new Pods will be acquired by the ReplicaSet, and then immediately terminated as the ReplicaSet would be over
its desired count.
UNIT TEXT:
<<<
Fetching the Pods:
>>>
Context after:
```shell
kubectl get pods
```

----- UNIT 29 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest
Type: paragraph
Context before:
As with all other Kubernetes API objects, a ReplicaSet needs the `apiVersion`, `kind`, and `metadata` fields.
For ReplicaSets, the kind is always just ReplicaSet.
In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default. The API version `apps/v1beta2` is deprecated.
Refer to the first lines of the `frontend.yaml` example for guidance.
UNIT TEXT:
<<<
The name of a ReplicaSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
A ReplicaSet also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

----- UNIT 30 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet > Persistent Volumes
Type: paragraph
UNIT TEXT:
<<<
Deleting the Pods in a StatefulSet will not delete the associated volumes. This is to ensure that you have the chance to copy data off the volume before deleting it. Deleting the PVC after the pods have terminated might trigger deletion of the backing Persistent Volumes depending on the storage class and reclaim policy. You should never assume ability to access a volume after claim deletion.
>>>
Context after:
Note:
Use caution when deleting a PVC, as it may lead to data loss.

Now answer with 30 JSON lines, n = 1..30.