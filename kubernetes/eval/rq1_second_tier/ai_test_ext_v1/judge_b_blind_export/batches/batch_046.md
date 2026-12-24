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
{"batch": "batch_046", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_046". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The example nginx Deployment uses image version 1.14.2.
Old value: 1.14.2
New value: 1.15.4

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -38,3 +38,5 @@
 can describe a Deployment in a YAML file. For example, this YAML file describes
-a Deployment that runs the nginx:1.14.2 Docker image:
+a Deployment that runs the nginx:1.15.4 Docker image. Starting with Kubernetes v1.21,
+the example Deployment uses nginx:1.15.4 instead of nginx:1.14.2, and nginx:1.14.2 is no longer
+used in this example:
 
@@ -68,3 +70,3 @@
            nginx:
-            Image:              nginx:1.14.2
+            Image:              nginx:1.15.4
             Port:               80/TCP
~~~~

----- UNIT 1 -----
Page: tasks/run-application/run-single-instance-stateful-application.md
Section: Run a Single-Instance Stateful Application > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [Deployment objects](/docs/concepts/workloads/controllers/deployment/).

* Learn more about [Deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/)

* [kubectl run documentation](/docs/reference/generated/kubectl/kubectl-commands/#run)

* [Volumes](/docs/concepts/storage/volumes/) and [Persistent Volumes](/docs/concepts/storage/persistent-volumes/)
>>>

----- UNIT 2 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: paragraph
Context before:
```yaml
     labels:
        app: guestbook
        tier: frontend
```
UNIT TEXT:
<<<
while the Redis master and slave would have different `tier` labels, and perhaps even an additional `role` label:
>>>
Context after:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: master
```

----- UNIT 3 -----
Page: tasks/run-application/run-replicated-stateful-application.md
Section: Run a Replicated Stateful Application > Cleaning up
Type: list
UNIT TEXT:
<<<
1. Cancel the `SELECT @@server_id` loop by pressing **Ctrl+C** in its terminal,
   or running the following from another terminal:

   ```shell
   kubectl delete pod mysql-client-loop --now
   ```

1. Delete the StatefulSet. This also begins terminating the Pods.

   ```shell
   kubectl delete statefulset mysql
   ```

1. Verify that the Pods disappear.
   They might take some time to finish terminating.

   ```shell
   kubectl get pods -l app=mysql
   ```

   You'll know the Pods have terminated when the above returns:

   ```
   No resources found.
   ```

1. Delete the ConfigMap, Services, and PersistentVolumeClaims.

   ```shell
   kubectl delete configmap,service,pvc -l app=mysql
   ```

1. If you manually provisioned PersistentVolumes, you also need to manually
   delete them, as well as release the underlying resources.
   If you used a dynamic provisioner, it automatically deletes the
   PersistentVolumes when it sees that you deleted the PersistentVolumeClaims.
   Some dynamic provisioners (such as those for EBS and PD) also release the
   underlying resources upon deleting the PersistentVolumes.
>>>

----- UNIT 4 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources
Type: paragraph
UNIT TEXT:
<<<
You've deployed your application and exposed it via a service. Now what? Kubernetes provides a number of tools to help you manage your application deployment, including scaling and updating. Among the features that we will discuss in more depth are [configuration files](/docs/concepts/configuration/overview/) and [labels](/docs/concepts/overview/working-with-objects/labels/).
>>>

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Progressing Deployment
Type: paragraph
Context before:
* The Deployment creates a new ReplicaSet.
* The Deployment is scaling up its newest ReplicaSet.
* The Deployment is scaling down its older ReplicaSet(s).
* New Pods become ready or available (ready for at least [MinReadySeconds](#min-ready-seconds)).
UNIT TEXT:
<<<
You can monitor the progress for a Deployment by using `kubectl rollout status`.
>>>

----- UNIT 7 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > azureFile
Type: paragraph
UNIT TEXT:
<<<
The `azureFile` volume type mounts a Microsoft Azure File volume (SMB 2.1 and 3.0)
into a pod.
>>>
Context after:
For more details, see the [`azureFile` volume plugin](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/azure_file/README.md).

----- UNIT 8 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: code_block
Context before:
```shell
kubectl apply -f https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/application/nginx/nginx-deployment.yaml
```
UNIT TEXT:
<<<
```shell
deployment.apps/my-nginx created
```
>>>

----- UNIT 9 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating your application without a service outage
Type: code_block
Context before:
Let's say you were running version 1.14.2 of nginx:
UNIT TEXT:
<<<
```shell
kubectl create deployment my-nginx --image=nginx:1.14.2
```
>>>
Context after:
```shell
deployment.apps/my-nginx created
```

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
```shell
kubectl delete deployments/my-nginx services/my-nginx-svc
```
UNIT TEXT:
<<<
For larger numbers of resources, you'll find it easier to specify the selector (label query) specified using `-l` or `--selector`, to filter resources by their labels:
>>>
Context after:
```shell
kubectl delete deployment,services -l app=nginx
```

----- UNIT 12 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/) is the next-generation ReplicationController that supports the new [set-based label selector](/docs/concepts/overview/working-with-objects/labels/#set-based-requirement).
It's mainly used by [Deployment](/docs/concepts/workloads/controllers/deployment/) as a mechanism to orchestrate pod creation, deletion and updates.
Note that we recommend using Deployments instead of directly using Replica Sets, unless you require custom update orchestration or don't require updates at all.
>>>

----- UNIT 13 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
In the case of just two resources, it's also easy to specify both on the command line using the resource/name syntax:
UNIT TEXT:
<<<
```shell
kubectl delete deployments/my-nginx services/my-nginx-svc
```
>>>
Context after:
For larger numbers of resources, you'll find it easier to specify the selector (label query) specified using `-l` or `--selector`, to filter resources by their labels:

----- UNIT 14 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: paragraph
Context before:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: master
```
UNIT TEXT:
<<<
and
>>>
Context after:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: slave
```

----- UNIT 15 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: paragraph
Context before:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: slave
```
UNIT TEXT:
<<<
The labels allow us to slice and dice our resources along any dimension specified by a label:
>>>
Context after:
```shell
kubectl apply -f examples/guestbook/all-in-one/guestbook-all-in-one.yaml
kubectl get pods -Lapp -Ltier -Lrole
```

----- UNIT 16 -----
Page: tutorials/stateful-application/mysql-wordpress-persistent-volume.md
Section: Example: Deploying WordPress and MySQL with Persistent Volumes > Add resource configs for MySQL and WordPress
Type: code_block
Context before:
1. Download the MySQL deployment configuration file.

      ```shell
      curl -LO https://k8s.io/examples/application/wordpress/mysql-deployment.yaml
      ```

2. Download the WordPress configuration file.

      ```shell
      curl -LO https://k8s.io/examples/application/wordpress/wordpress-deployment.yaml
      ```

3. Add them to `kustomization.yaml` file.
UNIT TEXT:
<<<
```shell
cat <<EOF >>./kustomization.yaml
resources:
  - mysql-deployment.yaml
  - wordpress-deployment.yaml
EOF
```
>>>

----- UNIT 17 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating your application without a service outage
Type: paragraph
Context before:
```
deployment.apps/my-nginx scaled
```
UNIT TEXT:
<<<
To update to version 1.16.1, simply change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`, with the kubectl commands we learned above.
>>>
Context after:
```shell
kubectl edit deployment/my-nginx
```

----- UNIT 18 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Complete Deployment
Type: paragraph
Context before:
```
Waiting for rollout to finish: 2 of 3 updated replicas are available...
deployment "nginx-deployment" successfully rolled out
```
UNIT TEXT:
<<<
and the exit status from `kubectl rollout` is 0 (success):
>>>
Context after:
```shell
echo $?
```

----- UNIT 19 -----
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [Deployment objects](/docs/concepts/workloads/controllers/deployment/).
>>>

----- UNIT 20 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How to update objects
Type: list
Context before:
The output shows the following changes to the live configuration:
UNIT TEXT:
<<<
* The `replicas` field retains the value of 2 set by `kubectl scale`.
  This is possible because it is omitted from the configuration file.
* The `image` field has been updated to `nginx:1.16.1` from `nginx:1.14.2`.
* The `last-applied-configuration` annotation has been updated with the new image.
* The `minReadySeconds` field has been cleared.
* The `last-applied-configuration` annotation no longer contains the `minReadySeconds` field.
>>>
Context after:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    # ...
    # The annotation contains the updated image to nginx 1.11.9,
    # but does not contain the updated replicas to 2
    kubectl.kubernetes.io/last-applied-configuration: |
      {"apiVersion":"apps/v1","kind":"Deployment",
      "metadata":{"annotations":{},"name":"nginx-deployment","namespace":"default"},
      "spec":{"selector":{"matchLabels":{"app":nginx}},"template":{"metadata":{"labels":{"app":"nginx"}},
      "spec":{"containers":[{"image":"nginx:1.16.1","name":"nginx",
      "ports":[{"containerPort":80}]

----- UNIT 21 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > Deployment (Recommended)
Type: paragraph
UNIT TEXT:
<<<
[`Deployment`](/docs/concepts/workloads/controllers/deployment/) is a higher-level API object that updates its underlying Replica Sets and their Pods. Deployments are recommended if you want this rolling update functionality because, they are declarative, server-side, and have additional features.
>>>

----- UNIT 22 -----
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

----- UNIT 23 -----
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

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Strategy > Rolling Update Deployment > Max Surge
Type: paragraph
Context before:
`.spec.strategy.rollingUpdate.maxSurge` is an optional field that specifies the maximum number of Pods
that can be created over the desired number of Pods. The value can be an absolute number (for example, 5) or a
percentage of desired Pods (for example, 10%). The value cannot be 0 if `MaxUnavailable` is 0. The absolute number
is calculated from the percentage by rounding up. The default value is 25%.
UNIT TEXT:
<<<
For example, when this value is set to 30%, the new ReplicaSet can be scaled up immediately when the
rolling update starts, such that the total number of old and new Pods does not exceed 130% of desired
Pods. Once old Pods have been killed, the new ReplicaSet can be scaled up further, ensuring that the
total number of Pods running at any time during the update is at most 130% of desired Pods.
>>>

----- UNIT 26 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
  - lastTransitionTime: 2016-10-04T12:25:42Z
    lastUpdateTime: 2016-10-04T12:25:42Z
    message: Deployment has minimum availability.
    reason: MinimumReplicasAvailable
    status: "True"
    type: Available
  - lastTransitionTime: 2016-10-04T12:25:39Z
    lastUpdateTime: 2016-10-04T12:25:39Z
    message: 'Error creating: pods "nginx-deployment-4262182780-" is forbidden: exceeded quota:
      object-counts, requested: pods=1, used: pods=3, limited: pods=2'
    reason: FailedCreate
    status: "True"
    type: ReplicaFailure
  observedGeneration: 3
  replicas: 2
  unavailableReplicas: 2
```
UNIT TEXT:
<<<
Eventually, once the Deployment progress deadline is exceeded, Kubernetes updates the status and the
reason for the Progressing condition:
>>>
Context after:
```
Conditions:
  Type            Status  Reason
  ----            ------  ------
  Available       True    MinimumReplicasAvailable
  Progressing     False   ProgressDeadlineExceeded
  ReplicaFailure  True    FailedCreate
```

----- UNIT 27 -----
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

----- UNIT 28 -----
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > ReplicationControllers -- the Old Way
Type: paragraph
UNIT TEXT:
<<<
The preferred way to create a replicated application is to use a Deployment,
which in turn uses a ReplicaSet. Before the Deployment and ReplicaSet were
added to Kubernetes, replicated applications were configured using a
[ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
>>>

----- UNIT 29 -----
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

----- UNIT 30 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative commands > Examples
Type: code_block
Context before:
Run an instance of the nginx container by creating a Deployment object:
UNIT TEXT:
<<<
```sh
kubectl create deployment nginx --image nginx
```
>>>

----- UNIT 31 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: code_block
Context before:
```shell
kubectl apply -f examples/guestbook/all-in-one/guestbook-all-in-one.yaml
kubectl get pods -Lapp -Ltier -Lrole
```
UNIT TEXT:
<<<
```shell
NAME                           READY     STATUS    RESTARTS   AGE       APP         TIER       ROLE
guestbook-fe-4nlpb             1/1       Running   0          1m        guestbook   frontend   <none>
guestbook-fe-ght6d             1/1       Running   0          1m        guestbook   frontend   <none>
guestbook-fe-jpy62             1/1       Running   0          1m        guestbook   frontend   <none>
guestbook-redis-master-5pg3b   1/1       Running   0          1m        guestbook   backend    master
guestbook-redis-slave-2q2yf    1/1       Running   0          1m        guestbook   backend    slave
guestbook-redis-slave-qgazl    1/1       Running   0          1m        guestbook   backend    slave
my-nginx-divi2                 1/1       Running   0          29m       nginx       <none>     <none>
my-nginx-o0ef1                 1/1       Running   0          29m       nginx       <none>     <none>
```
>>>
Context after:
```shell
kubectl get pods -lapp=guestbook,role=slave
```

----- UNIT 32 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment > Proportional scaling
Type: paragraph
UNIT TEXT:
<<<
RollingUpdate Deployments support running multiple versions of an application at the same time. When you
or an autoscaler scales a RollingUpdate Deployment that is in the middle of a rollout (either in progress
or paused), the Deployment controller balances the additional replicas in the existing active
ReplicaSets (ReplicaSets with Pods) in order to mitigate risk. This is called *proportional scaling*.
>>>
Context after:
For example, you are running a Deployment with 10 replicas, [maxSurge](#max-surge)=3, and [maxUnavailable](#max-unavailable)=2.

----- UNIT 33 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > What's next
Type: list
UNIT TEXT:
<<<
- Learn about [how to use `kubectl` for application introspection and debugging](/docs/tasks/debug-application-cluster/debug-application-introspection/).
- See [Configuration Best Practices and Tips](/docs/concepts/configuration/overview/).
>>>

----- UNIT 34 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Canary deployments
Type: paragraph
Context before:
For instance, you can use a `track` label to differentiate different releases.
UNIT TEXT:
<<<
The primary, stable release would have a `track` label with value as `stable`:
>>>
Context after:
```yaml
     name: frontend
     replicas: 3
     ...
     labels:
        app: guestbook
        tier: frontend
        track: stable
     ...
     image: gb-frontend:v3
```

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
```
Conditions:
  Type          Status  Reason
  ----          ------  ------
  Available     True    MinimumReplicasAvailable
  Progressing   True    NewReplicaSetAvailable
```
UNIT TEXT:
<<<
`Type=Available` with `Status=True` means that your Deployment has minimum availability. Minimum availability is dictated
by the parameters specified in the deployment strategy. `Type=Progressing` with `Status=True` means that your Deployment
is either in the middle of a rollout and it is progressing or that it has successfully completed its progress and the minimum
required new replicas are available (see the Reason of the condition for the particulars - in our case
`Reason=NewReplicaSetAvailable` means that the Deployment is complete).
>>>
Context after:
You can check if a Deployment has failed to progress by using `kubectl rollout status`. `kubectl rollout status`
returns a non-zero exit code if the Deployment has exceeded the progression deadline.

----- UNIT 37 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: paragraph
UNIT TEXT:
<<<
When load on your application grows or shrinks, it's easy to scale with `kubectl`. For instance, to decrease the number of nginx replicas from 3 to 1, do:
>>>
Context after:
```shell
kubectl scale deployment/my-nginx --replicas=1
```

----- UNIT 38 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: code_block
Context before:
Assuming [horizontal Pod autoscaling](/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/) is enabled
in your cluster, you can setup an autoscaler for your Deployment and choose the minimum and maximum number of
Pods you want to run based on the CPU utilization of your existing Pods.
UNIT TEXT:
<<<
```shell
kubectl autoscale deployment.v1.apps/nginx-deployment --min=10 --max=15 --cpu-percent=80
```
>>>
Context after:
The output is similar to this:

----- UNIT 39 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl apply
Type: paragraph
Context before:
Currently, resources are created without this annotation, so the first invocation of `kubectl apply` will fall back to a two-way diff between the provided input and the current configuration of the resource. During this first invocation, it cannot detect the deletion of properties set when the resource was created. For this reason, it will not remove them.
UNIT TEXT:
<<<
All subsequent calls to `kubectl apply`, and other commands that modify the configuration, such as `kubectl replace` and `kubectl edit`, will update the annotation, allowing subsequent calls to `kubectl apply` to detect and perform deletions using a three-way diff.
>>>

----- UNIT 40 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource
Type: paragraph
Context before:
[[codenew file="service/networking/minimal-ingress.yaml"]]
UNIT TEXT:
<<<
As with all other Kubernetes resources, an Ingress needs `apiVersion`, `kind`, and `metadata` fields.
The name of an Ingress object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
For general information about working with config files, see [deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/), [configuring containers](/docs/tasks/configure-pod-container/configure-pod-configmap/), [managing resources](/docs/concepts/cluster-administration/manage-deployment/).
 Ingress frequently uses annotations to configure some options depending on the Ingress controller, an example of which
 is the [rewrite-target annotation](https://github.com/kubernetes/ingress-nginx/blob/master/docs/examples/rewrite/README.md).
Different [Ingress controller](/docs/concepts/services-networking/ingress-controllers) support different annotations. Review the documentation for
 your choice of Ingress controller to learn which annotations are supported.
>>>
Context after:
The Ingress [spec](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status)
has all the information needed to configure a load balancer or proxy server. Most importantly, it
contains a list of rules matched against all incoming requests. Ingress resource only supports rules
for directing HTTP(S) traffic.

Now answer with 40 JSON lines, n = 1..40.