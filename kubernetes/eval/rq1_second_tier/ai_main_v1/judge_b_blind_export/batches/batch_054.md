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
{"batch": "batch_054", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_054". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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

----- UNIT 2 -----
Page: tasks/extend-kubernetes/setup-konnectivity.md
Section: Set up Konnectivity service > Configure the Konnectivity service
Type: paragraph
Context before:
[[codenew file="admin/konnectivity/konnectivity-agent.yaml"]]
UNIT TEXT:
<<<
Last, if RBAC is enabled in your cluster, create the relevant RBAC rules:
>>>
Context after:
[[codenew file="admin/konnectivity/konnectivity-rbac.yaml"]]

----- UNIT 3 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets
Type: paragraph
UNIT TEXT:
<<<
StatefulSet supports both Non-Cascading and Cascading deletion. In a
Non-Cascading Delete, the StatefulSet's Pods are not deleted when the StatefulSet is deleted. In a Cascading Delete, both the StatefulSet and its Pods are
deleted.
>>>

----- UNIT 4 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
```
service "nginx" deleted
```
UNIT TEXT:
<<<
Recreate the StatefulSet and headless Service one more time:
>>>
Context after:
```shell
kubectl apply -f web.yaml
```

----- UNIT 5 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: code_block
Context before:
If you want to delete a Pod forcibly using kubectl version >= 1.5, do the following:
UNIT TEXT:
<<<
```shell
kubectl delete pods <pod> --grace-period=0 --force
```
>>>
Context after:
If you're using any version of kubectl <= 1.4, you should omit the `--force` option and use:

----- UNIT 6 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: paragraph
Context before:
```shell
kubectl patch pod <pod> -p '{"metadata":{"finalizers":null}}'
```
UNIT TEXT:
<<<
Always perform force deletion of StatefulSet Pods carefully and with complete knowledge of the risks involved.
>>>

----- UNIT 7 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
In one terminal window, watch the Pods in the StatefulSet.
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
In another terminal, delete the StatefulSet again. This time, omit the
`--cascade=false` parameter.

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > What's next
Type: paragraph
UNIT TEXT:
<<<
Learn more about [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).
>>>

----- UNIT 10 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > StatefulSet considerations
Type: paragraph
Context before:
In normal operation of a StatefulSet, there is **never** a need to force delete a StatefulSet Pod. The [StatefulSet controller](/docs/concepts/workloads/controllers/statefulset/) is responsible for creating, scaling and deleting members of the StatefulSet. It tries to ensure that the specified number of Pods from ordinal 0 through N-1 are alive and ready. StatefulSet ensures that, at any time, there is at most one Pod with a given identity running in a cluster. This is referred to as *at most one* semantics provided by a StatefulSet.
UNIT TEXT:
<<<
Manual force deletion should be undertaken with caution, as it has the potential to violate the at most one semantics inherent to StatefulSet. StatefulSets may be used to run distributed and clustered applications which have a need for a stable network identity and stable storage. These applications often have configuration which relies on an ensemble of a fixed number of members with fixed identities. Having multiple members with the same identity can be disastrous and may lead to data loss (e.g. split brain scenario in quorum-based systems).
>>>

----- UNIT 11 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a Pod that does not specify any CPU request or limit
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-4.yaml --namespace=constraints-cpu-example
```
>>>
Context after:
View detailed information about the Pod:

----- UNIT 12 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
kubectl apply -f web.yaml
```
UNIT TEXT:
<<<
```
service/nginx created
statefulset.apps/web created
```
>>>
Context after:
When all of the StatefulSet's Pods transition to Running and Ready, retrieve
the contents of their `index.html` files:

----- UNIT 13 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: paragraph
UNIT TEXT:
<<<
You can perform a graceful pod deletion with the following command:
>>>
Context after:
```shell
kubectl delete pods <pod>
```

----- UNIT 14 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Updating a DaemonSet
Type: paragraph
UNIT TEXT:
<<<
If node labels are changed, the DaemonSet will promptly add Pods to newly matching nodes and delete
Pods from newly not-matching nodes.
>>>
Context after:
You can modify the Pods that a DaemonSet creates. However, Pods do not allow all
fields to be updated. Also, the DaemonSet controller will use the original template the next
time a node (even with the same name) is created.

----- UNIT 15 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
```shell
kubectl get pod -w -l app=nginx
```
UNIT TEXT:
<<<
In a second terminal, use
[`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) to delete all
the Pods in the StatefulSet:
>>>
Context after:
```shell
kubectl delete pod -l app=nginx
```

----- UNIT 16 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: paragraph
Context before:
* The Node object is deleted (either by you, or by the [Node Controller](/docs/concepts/architecture/nodes/)).
* The kubelet on the unresponsive Node starts responding, kills the Pod and removes the entry from the apiserver.
* Force deletion of the Pod by the user.
UNIT TEXT:
<<<
The recommended best practice is to use the first or second approach. If a Node is confirmed to be dead (e.g. permanently disconnected from the network, powered down, etc), then delete the Node object. If the Node is suffering from a network partition, then try to resolve this or wait for it to resolve. When the partition heals, the kubelet will complete the deletion of the Pod and free up its name in the apiserver.
>>>
Context after:
Normally, the system completes the deletion once the Pod is no longer running on a Node, or the Node is deleted by an administrator. You may override this by force deleting the Pod.

----- UNIT 17 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How to delete objects
Type: paragraph
UNIT TEXT:
<<<
There are two approaches to delete objects managed by `kubectl apply`.
>>>

----- UNIT 18 -----
Page: tutorials/stateless-application/guestbook-logs-metrics-with-elk.md
Section: Example: Add logging and metrics to the PHP / Redis Guestbook example > Cleaning up
Type: list
Context before:
Deleting the Deployments and Services also deletes any running Pods. Use labels to delete multiple resources with one command.
UNIT TEXT:
<<<
1. Run the following commands to delete all Pods, Deployments, and Services.

   ```shell
   kubectl delete deployment -l app=redis
   kubectl delete service -l app=redis
   kubectl delete deployment -l app=guestbook
   kubectl delete service -l app=guestbook
   kubectl delete -f filebeat-kubernetes.yaml
   kubectl delete -f metricbeat-kubernetes.yaml
   kubectl delete -f packetbeat-kubernetes.yaml
   kubectl delete secret dynamic-logging -n kube-system
   ```

1. Query the list of Pods to verify that no Pods are running:

   ```shell
   kubectl get pods
   ```

   The response should be this:

   ```
   No resources found.
   ```
>>>

----- UNIT 19 -----
Page: tasks/configure-pod-container/pull-image-private-registry.md
Section: Pull an Image from a Private Registry > Log in to Docker
Type: paragraph
Context before:
When prompted, enter your Docker username and password.
UNIT TEXT:
<<<
The login process creates or updates a `config.json` file that holds an authorization token.
>>>
Context after:
View the `config.json` file:

----- UNIT 20 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet
Type: paragraph
Context before:
```shell
kubectl delete statefulsets <statefulset-name>
```
UNIT TEXT:
<<<
You may need to delete the associated headless service separately after the StatefulSet itself is deleted.
>>>
Context after:
```shell
kubectl delete service <service-name>
```

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > Deleting just a ReplicaSet
Type: code_block
Context before:
You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete) with the `--cascade=false` option.
When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Orphan`.
For example:
UNIT TEXT:
<<<
```shell
kubectl proxy --port=8080
curl -X DELETE  'localhost:8080/apis/apps/v1/namespaces/default/replicasets/frontend' \
> -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Orphan"}' \
> -H "Content-Type: application/json"
```
>>>
Context after:
Once the original is deleted, you can create a new ReplicaSet to replace it. As long
as the old and new `.spec.selector` are the same, then the new one will adopt the old Pods.
However, it will not make any effort to make existing Pods match a new, different pod template.
To update Pods to a new spec in a controlled way, use a
[Deployment](/docs/concepts/workloads/controllers/deployment/#creating-a-deployment), as ReplicaSets do not support a rolling update directly.

----- UNIT 23 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods
Type: paragraph
UNIT TEXT:
<<<
This page shows how to delete Pods which are part of a stateful set, and explains the considerations to keep in mind when doing so.
>>>

----- UNIT 24 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Controlling how the garbage collector deletes dependents > Setting the cascading deletion policy
Type: code_block
Context before:
Here's an example that orphans the dependents of a ReplicaSet:
UNIT TEXT:
<<<
```shell
kubectl delete replicaset my-repset --cascade=false
```
>>>

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: tasks/debug-application-cluster/debug-stateful-set.md
Section: Debug a StatefulSet > Debugging a StatefulSet
Type: paragraph
UNIT TEXT:
<<<
In order to list all the pods which belong to a StatefulSet, which have a label `app=myapp` set on them,
you can use the following:
>>>
Context after:
```shell
kubectl get pods -l app=myapp
```

----- UNIT 27 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job termination and cleanup
Type: paragraph
UNIT TEXT:
<<<
When a Job completes, no more Pods are created, but the Pods are not deleted either. Keeping them around
allows you to still view the logs of completed pods to check for errors, warnings, or other diagnostic output.
The job object also remains after it is completed so that you can view its status. It is up to the user to delete
old jobs after noting their status. Delete the job with `kubectl` (e.g. `kubectl delete jobs/pi` or `kubectl delete -f ./job.yaml`). When you delete the job using `kubectl`, all the pods it created are deleted too.
>>>
Context after:
By default, a Job will run uninterrupted unless a Pod fails (`restartPolicy=Never`) or a Container exits in error (`restartPolicy=OnFailure`), at which point the Job defers to the
`.spec.backoffLimit` described above. Once `.spec.backoffLimit` has been reached the Job will be marked as failed and any running Pods will be terminated.

----- UNIT 28 -----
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

----- UNIT 29 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Changes using GitHub > Addressing feedback in GitHub
Type: paragraph
Context before:
If you are waiting on a reviewer, reach out once every 7 days. You can also post a message in the `#sig-docs` Slack channel.
UNIT TEXT:
<<<
When your review is complete, a reviewer merges your PR and your changes go live a few minutes later.
>>>

----- UNIT 30 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: code_block
Context before:
If you're using any version of kubectl <= 1.4, you should omit the `--force` option and use:
UNIT TEXT:
<<<
```shell
kubectl delete pods <pod> --grace-period=0
```
>>>
Context after:
If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:

----- UNIT 31 -----
Page: tasks/administer-cluster/access-cluster-api.md
Section: Access Clusters Using the Kubernetes API > Accessing the Kubernetes API > Directly accessing the REST API > Without kubectl proxy
Type: paragraph
UNIT TEXT:
<<<
It is possible to avoid using kubectl proxy by passing an authentication token
directly to the API server, like this:
>>>
Context after:
Using `grep/cut` approach:

----- UNIT 32 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
kubectl get pods -w -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          11m
web-1     1/1       Running   0          27m
NAME      READY     STATUS        RESTARTS   AGE
web-0     1/1       Terminating   0          12m
web-1     1/1       Terminating   0         29m
web-0     0/1       Terminating   0         12m
web-0     0/1       Terminating   0         12m
web-0     0/1       Terminating   0         12m
web-1     0/1       Terminating   0         29m
web-1     0/1       Terminating   0         29m
web-1     0/1       Terminating   0         29m

```
>>>
Context after:
As you saw in the [Scaling Down](#scaling-down) section, the Pods
are terminated one at a time, with respect to the reverse order of their ordinal
indices. Before terminating a Pod, the StatefulSet controller waits for
the Pod's successor to be completely terminated.

----- UNIT 33 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
In one terminal window, watch the Pods in the StatefulSet.
UNIT TEXT:
<<<
```
kubectl get pods -w -l app=nginx
```
>>>
Context after:
Use [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) to delete the
StatefulSet. Make sure to supply the `--cascade=false` parameter to the
command. This parameter tells Kubernetes to only delete the StatefulSet, and to
not delete any of its Pods.

----- UNIT 34 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting just a ReplicationController
Type: paragraph
UNIT TEXT:
<<<
You can delete a ReplicationController without affecting any of its pods.
>>>
Context after:
Using kubectl, specify the `--cascade=false` option to [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete).

----- UNIT 35 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Before you begin
Type: list
UNIT TEXT:
<<<
* This is a fairly advanced task and has the potential to violate some of the properties inherent to StatefulSet.
* Before proceeding, make yourself familiar with the considerations enumerated below.
>>>

----- UNIT 36 -----
Page: tasks/access-application-cluster/list-all-running-container-images.md
Section: List All Container Images Running in a Cluster > List Container images filtering by Pod label
Type: code_block
Context before:
To target only Pods matching a specific label, use the -l flag. The
following matches only Pods with labels matching `app=nginx`.
UNIT TEXT:
<<<
```shell
kubectl get pods --all-namespaces -o=jsonpath="{..image}" -l app=nginx
```
>>>

----- UNIT 37 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet
Type: paragraph
Context before:
```shell
kubectl delete -f <file.yaml> --cascade=false
```
UNIT TEXT:
<<<
By passing `--cascade=false` to `kubectl delete`, the Pods managed by the StatefulSet are left behind even after the StatefulSet object itself is deleted. If the pods have a label `app=myapp`, you can then delete them as follows:
>>>
Context after:
```shell
kubectl delete pods -l app=myapp
```

----- UNIT 38 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
kubectl delete service nginx
```
UNIT TEXT:
<<<
```
service "nginx" deleted
```
>>>
Context after:
Recreate the StatefulSet and headless Service one more time:

----- UNIT 39 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Overview of update-imported-docs
Type: paragraph
Context before:
* `K8S_RELEASE`
* `K8S_ROOT`
* `K8S_WEBROOT`
UNIT TEXT:
<<<
The script requires two arguments to run successfully:
>>>
Context after:
* A YAML configuration file (`reference.yml`)
* A release version, for example:`1.17`

----- UNIT 40 -----
Page: tutorials/stateless-application/guestbook.md
Section: Example: Deploying PHP Guestbook application with Redis > Cleaning up
Type: list
Context before:
Deleting the Deployments and Services also deletes any running Pods. Use labels to delete multiple resources with one command.
UNIT TEXT:
<<<
1. Run the following commands to delete all Pods, Deployments, and Services.

      ```shell
      kubectl delete deployment -l app=redis
      kubectl delete service -l app=redis
      kubectl delete deployment -l app=guestbook
      kubectl delete service -l app=guestbook
      ```

      The responses should be:

      ```
      deployment.apps "redis-master" deleted
      deployment.apps "redis-slave" deleted
      service "redis-master" deleted
      service "redis-slave" deleted
      deployment.apps "frontend" deleted
      service "frontend" deleted
      ```

1. Query the list of Pods to verify that no Pods are running:

      ```shell
      kubectl get pods
      ```

      The response should be this:

      ```
      No resources found.
      ```
>>>

Now answer with 40 JSON lines, n = 1..40.