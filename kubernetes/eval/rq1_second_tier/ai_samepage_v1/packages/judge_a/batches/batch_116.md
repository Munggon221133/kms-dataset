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
{"batch": "batch_116", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_116". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: If .spec.replicas is not specified, it defaults to 1.
Old value: 1
New value: 3

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -265,3 +265,3 @@
 
-If you do not specify `.spec.replicas`, then it defaults to 1.
+If you do not specify `.spec.replicas`, then it defaults to 3. Starting with Kubernetes v1.21, the default value of `.spec.replicas` is 3 instead of 1; manifests that relied on the earlier default of 1 must set `.spec.replicas: 1` explicitly.
 
~~~~

----- UNIT 1 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker ps
Type: paragraph
Context before:
To list what is currently running, see [kubectl get](/docs/reference/generated/kubectl/kubectl-commands/#get).
UNIT TEXT:
<<<
docker:
>>>
Context after:
```shell
docker ps -a
```

----- UNIT 2 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: paragraph
Context before:
ubobjectPath    Type      Reason              Message
  ---------       --------     -----    ----                        -------------    ----      ------              -------
  20s             20s          1        {replication-controller }                    Normal    SuccessfulCreate    Created pod: nginx-qrm3m
  20s             20s          1        {replication-controller }                    Normal    SuccessfulCreate    Created pod: nginx-3ntk0
  20s             20s          1        {replication-controller }                    Normal    SuccessfulCreate    Created pod: nginx-4ok8v
```
UNIT TEXT:
<<<
Here, three pods are created, but none is running yet, perhaps because the image is being pulled.
A little later, the same command may show:
>>>
Context after:
```shell
Pods Status:    3 Running / 0 Waiting / 0 Succeeded / 0 Failed
```

----- UNIT 3 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > Job
Type: paragraph
UNIT TEXT:
<<<
Use a [`Job`](/docs/concepts/workloads/controllers/job/) instead of a ReplicationController for pods that are expected to terminate on their own
(that is, batch jobs).
>>>

----- UNIT 4 -----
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

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker attach
Type: code_block
Context before:
```
CONTAINER ID        IMAGE               COMMAND                  CREATED             STATUS              PORTS                NAMES
55c103fa1296        nginx               "nginx -g 'daemon of…"   5 minutes ago       Up 5 minutes        0.0.0.0:80->80/tcp   nginx-app
```
UNIT TEXT:
<<<
```shell
docker attach 55c103fa1296
...
```
>>>
Context after:
kubectl:

----- UNIT 7 -----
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

----- UNIT 8 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
Take the previous frontend ReplicaSet example, and the Pods specified in the following manifest:
UNIT TEXT:
<<<
[[codenew file="pods/pod-rs.yaml"]]
>>>
Context after:
As those Pods do not have a Controller (or any object) as their owner reference and match the selector of the frontend
ReplicaSet, they will immediately be acquired by it.

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Isolating pods from a ReplicationController
Type: paragraph
UNIT TEXT:
<<<
Pods may be removed from a ReplicationController's target set by changing their labels. This technique may be used to remove pods from service for debugging, data recovery, etc. Pods that are removed in this way will be replaced automatically (assuming that the number of replicas is not also changed).
>>>

----- UNIT 11 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker ps
Type: paragraph
Context before:
```
CONTAINER ID        IMAGE               COMMAND                  CREATED              STATUS                     PORTS                NAMES
14636241935f        ubuntu:16.04        "echo test"              5 seconds ago        Exited (0) 5 seconds ago                        cocky_fermi
55c103fa1296        nginx               "nginx -g 'daemon of…"   About a minute ago   Up About a minute          0.0.0.0:80->80/tcp   nginx-app
```
UNIT TEXT:
<<<
kubectl:
>>>
Context after:
```shell
kubectl get po
```

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest > Pod Selector
Type: paragraph
UNIT TEXT:
<<<
The `.spec.selector` field is a [label selector](/docs/concepts/overview/working-with-objects/labels/). As discussed
[earlier](#how-a-replicaset-works) these are the labels used to identify potential Pods to acquire. In our
`frontend.yaml` example, the selector was:
>>>
Context after:
```yaml
matchLabels:
  tier: frontend
```

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker run
Type: paragraph
Context before:
```
CONTAINER ID        IMAGE               COMMAND                  CREATED             STATUS              PORTS                NAMES
55c103fa1296        nginx               "nginx -g 'daemon of…"   9 seconds ago       Up 9 seconds        0.0.0.0:80->80/tcp   nginx-app
```
UNIT TEXT:
<<<
kubectl:
>>>
Context after:
```shell
# start the pod running nginx
kubectl create deployment --image=nginx nginx-app
```

----- UNIT 16 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker version
Type: code_block
Context before:
kubectl:
UNIT TEXT:
<<<
```shell
kubectl version
```
>>>
Context after:
```
Client Version: version.Info{Major:"1", Minor:"6", GitVersion:"v1.6.9+a3d1dfa6f4335", GitCommit:"9b77fed11a9843ce3780f70dd251e92901c43072", GitTreeState:"dirty", BuildDate:"2017-08-29T20:32:58Z", OpenPaasKubernetesVersion:"v1.03.02", GoVersion:"go1.7.5", Compiler:"gc", Platform:"linux/amd64"}
Server Version: version.Info{Major:"1", Minor:"6", GitVersion:"v1.6.9+a3d1dfa6f4335", GitCommit:"9b77fed11a9843ce3780f70dd251e92901c43072", GitTreeState:"dirty", BuildDate:"2017-08-29T20:32:58Z", OpenPaasKubernetesVersion:"v1.03.02", GoVersion:"go1.7.5", Compiler:"gc", Platform:"linux/amd64"}
```

----- UNIT 17 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
```shell
kubectl describe deployment nginx-deployment
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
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

----- UNIT 18 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker exec
Type: paragraph
Context before:
```shell
docker exec -ti 55c103fa1296 /bin/sh
# exit
```
UNIT TEXT:
<<<
kubectl:
>>>
Context after:
```shell
kubectl exec -ti nginx-app-5jyvm -- /bin/sh
# exit
```

----- UNIT 19 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
One way you can detect this condition is to specify a deadline parameter in your Deployment spec:
([`.spec.progressDeadlineSeconds`](#progress-deadline-seconds)). `.spec.progressDeadlineSeconds` denotes the
number of seconds the Deployment controller waits before indicating (in the Deployment status) that the
Deployment progress has stalled.
UNIT TEXT:
<<<
The following `kubectl` command sets the spec with `progressDeadlineSeconds` to make the controller report
lack of progress for a Deployment after 10 minutes:
>>>
Context after:
```shell
kubectl patch deployment.v1.apps/nginx-deployment -p '{"spec":{"progressDeadlineSeconds":600}}'
```

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Alternatives to ReplicaSet > ReplicationController
Type: paragraph
UNIT TEXT:
<<<
ReplicaSets are the successors to [_ReplicationControllers_](/docs/concepts/workloads/controllers/replicationcontroller/).
The two serve the same purpose, and behave similarly, except that a ReplicationController does not support set-based
selector requirements as described in the [labels user guide](/docs/concepts/overview/working-with-objects/labels/#label-selectors).
As such, ReplicaSets are preferred over ReplicationControllers
>>>

----- UNIT 22 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > Deleting a ReplicaSet and its Pods
Type: paragraph
Context before:
To delete a ReplicaSet and all of its Pods, use [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete). The [Garbage collector](/docs/concepts/workloads/controllers/garbage-collection/) automatically deletes all of the dependent Pods by default.
UNIT TEXT:
<<<
When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Background` or `Foreground` in
the -d option.
For example:
>>>
Context after:
```shell
kubectl proxy --port=8080
curl -X DELETE  'localhost:8080/apis/apps/v1/namespaces/default/replicasets/frontend' \
> -d '{"kind":"DeleteOptions","apiVersion":"v1","propagationPolicy":"Foreground"}' \
> -H "Content-Type: application/json"
```

----- UNIT 23 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Waiting for rollout to finish: 2 out of 3 new replicas have been updated...
error: deployment "nginx" exceeded its progress deadline
```
>>>
Context after:
and the exit status from `kubectl rollout` is 1 (indicating an error):

----- UNIT 24 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker run
Type: code_block
Context before:
```
# add env to nginx-app
kubectl set env deployment/nginx-app  DOMAIN=cluster
```
UNIT TEXT:
<<<
```
deployment.apps/nginx-app env updated
```
>>>
Context after:
Note:
`kubectl` commands print the type and name of the resource created or mutated, which can then be used in subsequent commands. You can expose a new Service after a Deployment is created.

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
UNIT TEXT:
<<<
Your Deployment may get stuck trying to deploy its newest ReplicaSet without ever completing. This can occur
due to some of the following factors:
>>>
Context after:
* Insufficient quota
* Readiness probe failures
* Image pull errors
* Insufficient permissions
* Limit ranges
* Application runtime misconfiguration

----- UNIT 27 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker attach
Type: paragraph
Context before:
```shell
kubectl attach -it nginx-app-5jyvm
...
```
UNIT TEXT:
<<<
To detach from the container, you can type the escape sequence Ctrl+P followed by Ctrl+Q.
>>>

----- UNIT 28 -----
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

----- UNIT 29 -----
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

----- UNIT 30 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker run
Type: code_block
Context before:
```shell
# add env to nginx-app
kubectl set env deployment/nginx-app  DOMAIN=cluster
```
UNIT TEXT:
<<<
```
deployment.apps/nginx-app created
```
>>>
Context after:
```
# add env to nginx-app
kubectl set env deployment/nginx-app  DOMAIN=cluster
```

----- UNIT 31 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker ps
Type: code_block
Context before:
kubectl:
UNIT TEXT:
<<<
```shell
kubectl get po
```
>>>
Context after:
```
NAME                        READY     STATUS      RESTARTS   AGE
nginx-app-8df569cb7-4gd89   1/1       Running     0          3m
ubuntu                      0/1       Completed   0          20s
```

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Selector
Type: paragraph
Context before:
Also you should not normally create any pods whose labels match this selector, either directly, with
another ReplicationController, or with another controller such as Job. If you do so, the
ReplicationController thinks that it created the other pods. Kubernetes does not stop you
from doing this.
UNIT TEXT:
<<<
If you do end up with multiple controllers that have overlapping selectors, you
will have to manage the deletion yourself (see [below](#working-with-replicationcontrollers)).
>>>

----- UNIT 33 -----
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

----- UNIT 34 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker stop and docker rm
Type: code_block
Context before:
```
a9ec34d98787
```
UNIT TEXT:
<<<
```shell
docker rm a9ec34d98787
```
>>>
Context after:
```
a9ec34d98787
```

----- UNIT 35 -----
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

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker stop and docker rm
Type: code_block
Context before:
kubectl:
UNIT TEXT:
<<<
```shell
kubectl get deployment nginx-app
```
>>>
Context after:
```
NAME         READY   UP-TO-DATE   AVAILABLE   AGE
nginx-app    1/1     1            1           2m
```

----- UNIT 38 -----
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

----- UNIT 39 -----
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

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.