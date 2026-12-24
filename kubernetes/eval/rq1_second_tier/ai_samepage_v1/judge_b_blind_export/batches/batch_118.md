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
{"batch": "batch_118", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_118". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker exec
Type: code_block
Context before:
```shell
docker exec 55c103fa1296 cat /etc/hostname
```
UNIT TEXT:
<<<
```
55c103fa1296
```
>>>
Context after:
kubectl:

----- UNIT 4 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > Bare Pods
Type: paragraph
UNIT TEXT:
<<<
Unlike in the case where a user directly created pods, a ReplicationController replaces pods that are deleted or terminated for any reason, such as in the case of node failure or disruptive node maintenance, such as a kernel upgrade. For this reason, we recommend that you use a ReplicationController even if your application requires only a single pod. Think of it similarly to a process supervisor, only it supervises multiple pods across multiple nodes instead of individual processes on a single node. A ReplicationController delegates local container restarts to some agent on the node (for example, Kubelet or Docker).
>>>

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker ps
Type: code_block
Context before:
```shell
kubectl get po
```
UNIT TEXT:
<<<
```
NAME                        READY     STATUS      RESTARTS   AGE
nginx-app-8df569cb7-4gd89   1/1       Running     0          3m
ubuntu                      0/1       Completed   0          20s
```
>>>

----- UNIT 7 -----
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

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker version
Type: code_block
Context before:
docker:
UNIT TEXT:
<<<
```shell
docker version
```
>>>
Context after:
```
Client version: 1.7.0
Client API version: 1.19
Go version (client): go1.4.2
Git commit (client): 0baf609
OS/Arch (client): linux/amd64
Server version: 1.7.0
Server API version: 1.19
Go version (server): go1.4.2
Git commit (server): 0baf609
OS/Arch (server): linux/amd64
```

----- UNIT 10 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker exec
Type: paragraph
Context before:
To execute a command in a container, see [kubectl exec](/docs/reference/generated/kubectl/kubectl-commands/#exec).
UNIT TEXT:
<<<
docker:
>>>
Context after:
```shell
docker ps
```

----- UNIT 11 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Revision History Limit
Type: paragraph
Context before:
`.spec.revisionHistoryLimit` is an optional field that specifies the number of old ReplicaSets to retain
to allow rollback. These old ReplicaSets consume resources in `etcd` and crowd the output of `kubectl get rs`. The configuration of each Deployment revision is stored in its ReplicaSets; therefore, once an old ReplicaSet is deleted, you lose the ability to rollback to that revision of Deployment. By default, 10 old ReplicaSets will be kept, however its ideal value depends on the frequency and stability of new Deployments.
UNIT TEXT:
<<<
More specifically, setting this field to zero means that all old ReplicaSets with 0 replicas will be cleaned up.
In this case, a new Deployment rollout cannot be undone, since its revision history is cleaned up.
>>>

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is a [Pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
UNIT TEXT:
<<<
In addition to required fields for a Pod, a Pod template in a Deployment must specify appropriate
labels and an appropriate restart policy. For labels, make sure not to overlap with other controllers. See [selector](#selector).
>>>
Context after:
Only a [`.spec.template.spec.restartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Always` is
allowed, which is the default if not specified.

----- UNIT 14 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker stop and docker rm
Type: code_block
Context before:
```shell
docker stop a9ec34d98787
```
UNIT TEXT:
<<<
```
a9ec34d98787
```
>>>
Context after:
```shell
docker rm a9ec34d98787
```

----- UNIT 15 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Complete Deployment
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
Waiting for rollout to finish: 2 of 3 updated replicas are available...
deployment "nginx-deployment" successfully rolled out
```

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker run
Type: code_block
Context before:
kubectl:
UNIT TEXT:
<<<
```shell
# start the pod running nginx
kubectl create deployment --image=nginx nginx-app
```
>>>
Context after:
```shell
# add env to nginx-app
kubectl set env deployment/nginx-app  DOMAIN=cluster
```

----- UNIT 18 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes configs, a Deployment needs `.apiVersion`, `.kind`, and `.metadata` fields.
For general information about working with config files, see
[deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/),
configuring containers, and [using kubectl to manage resources](/docs/concepts/overview/working-with-objects/object-management/) documents.
The name of a Deployment object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
A Deployment also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

----- UNIT 19 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > DaemonSet
Type: paragraph
UNIT TEXT:
<<<
Use a [`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/) instead of a ReplicationController for pods that provide a
machine-level function, such as machine monitoring or machine logging. These pods have a lifetime that is tied
to a machine lifetime: the pod needs to be running on the machine before other pods start, and are
safe to terminate when the machine is otherwise ready to be rebooted/shutdown.
>>>

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker stop and docker rm
Type: code_block
Context before:
```shell
docker rm a9ec34d98787
```
UNIT TEXT:
<<<
```
a9ec34d98787
```
>>>
Context after:
kubectl:

----- UNIT 22 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker attach
Type: code_block
Context before:
```
NAME              READY     STATUS    RESTARTS   AGE
nginx-app-5jyvm   1/1       Running   0          10m
```
UNIT TEXT:
<<<
```shell
kubectl attach -it nginx-app-5jyvm
...
```
>>>
Context after:
To detach from the container, you can type the escape sequence Ctrl+P followed by Ctrl+Q.

----- UNIT 23 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Rolling Back a Deployment > Checking Rollout History of a Deployment
Type: list
Context before:
Follow the steps given below to check the rollout history:
UNIT TEXT:
<<<
1. First, check the revisions of this Deployment:
    ```shell
    kubectl rollout history deployment.v1.apps/nginx-deployment
    ```
    The output is similar to this:
    ```
    deployments "nginx-deployment"
    REVISION CHANGE-CAUSE
    1 kubectl apply --filename=https://k8s.io/examples/controllers/nginx-deployment.yaml --record=true
    2 kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
    3 kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.161 --record=true
    ```

    `CHANGE-CAUSE` is copied from the Deployment annotation `kubernetes.io/change-cause` to its revisions upon creation. You can specify the`CHANGE-CAUSE` message by:

    * Annotating the Deployment with `kubectl annotate deployment.v1.apps/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"`
    * Append the `--record` flag to save the `kubectl` command that is making changes to the resource.
    * Manually editing the manifest of the resource.

2. To see the details of each revision, run:
    ```shell
    kubectl rollout history deployment.v1.apps/nginx-deployment --revision=2
    ```

    The output is similar to this:
    ```
    deployments "nginx-deployment" revision 2
      Labels: app=nginx
              pod-template-hash=1159050644
      Annotations: kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
      Containers:
       nginx:
        Image: nginx:1.16.1
        Port: 80/TCP
         QoS Tier:
            cpu: BestEffort
            memory: BestEffort
        Environment Variables: <none>
      No volumes.
    ```
>>>

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Clean up Policy
Type: paragraph
UNIT TEXT:
<<<
You can set `.spec.revisionHistoryLimit` field in a Deployment to specify how many old ReplicaSets for
this Deployment you want to retain. The rest will be garbage-collected in the background. By default,
it is 10.
>>>
Context after:
Note:
Explicitly setting this field to 0, will result in cleaning up all the history of your Deployment
thus that Deployment will not be able to roll back.

----- UNIT 26 -----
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

----- UNIT 27 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Common usage patterns > Multiple release tracks
Type: paragraph
UNIT TEXT:
<<<
In addition to running multiple releases of an application while a rolling update is in progress, it's common to run multiple releases for an extended period of time, or even continuously, using multiple release tracks. The tracks would be differentiated by labels.
>>>
Context after:
For instance, a service might target all pods with `tier in (frontend), environment in (prod)`. Now say you have 10 replicated pods that make up this tier. But you want to be able to 'canary' a new version of this component. You could set up a ReplicationController with `replicas` set to 9 for the bulk of the replicas, with labels `tier=frontend, environment=prod, track=stable`, and another ReplicationController with `replicas` set to 1 for the canary, with labels `tier=frontend, environment=prod, track=canary`. Now the service is covering both the canary and non-canary pods. But you can mess 

----- UNIT 28 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Common usage patterns > Multiple release tracks
Type: paragraph
Context before:
In addition to running multiple releases of an application while a rolling update is in progress, it's common to run multiple releases for an extended period of time, or even continuously, using multiple release tracks. The tracks would be differentiated by labels.
UNIT TEXT:
<<<
For instance, a service might target all pods with `tier in (frontend), environment in (prod)`. Now say you have 10 replicated pods that make up this tier. But you want to be able to 'canary' a new version of this component. You could set up a ReplicationController with `replicas` set to 9 for the bulk of the replicas, with labels `tier=frontend, environment=prod, track=stable`, and another ReplicationController with `replicas` set to 1 for the canary, with labels `tier=frontend, environment=prod, track=canary`. Now the service is covering both the canary and non-canary pods. But you can mess with the ReplicationControllers separately to test things out, monitor the results, etc.
>>>

----- UNIT 29 -----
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

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker info
Type: paragraph
Context before:
```
Containers: 40
Images: 168
Storage Driver: aufs
 Root Dir: /usr/local/google/docker/aufs
 Backing Filesystem: extfs
 Dirs: 248
 Dirperm1 Supported: false
Execution Driver: native-0.2
Logging Driver: json-file
Kernel Version: 3.13.0-53-generic
Operating System: Ubuntu 14.04.2 LTS
CPUs: 12
Total Memory: 31.32 GiB
Name: k8s-is-fun.mtv.corp.google.com
ID: ADUV:GCYR:B3VJ:HMPO:LNPQ:KD5S:YKFQ:76VN:IANZ:7TFV:ZBF4:BYJO
WARNING: No swap limit support
```
UNIT TEXT:
<<<
kubectl:
>>>
Context after:
```shell
kubectl cluster-info
```

----- UNIT 32 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
[[codenew file="pods/pod-rs.yaml"]]
UNIT TEXT:
<<<
As those Pods do not have a Controller (or any object) as their owner reference and match the selector of the frontend
ReplicaSet, they will immediately be acquired by it.
>>>
Context after:
Suppose you create the Pods after the frontend ReplicaSet has been deployed and has set up its initial Pod replicas to
fulfill its replica count requirement:

----- UNIT 33 -----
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

----- UNIT 34 -----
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

----- UNIT 35 -----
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

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Selector
Type: paragraph
Context before:
Note:
You should not create other Pods whose labels match this selector, either directly, by creating
another Deployment, or by creating another controller such as a ReplicaSet or a ReplicationController. If you
do so, the first Deployment thinks that it created these other Pods. Kubernetes does not stop you from doing this.
UNIT TEXT:
<<<
If you have multiple controllers that have overlapping selectors, the controllers will fight with each
other and won't behave correctly.
>>>

----- UNIT 38 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker exec
Type: code_block
Context before:
docker:
UNIT TEXT:
<<<
```shell
docker ps
```
>>>
Context after:
```
CONTAINER ID        IMAGE               COMMAND                  CREATED             STATUS              PORTS                NAMES
55c103fa1296        nginx               "nginx -g 'daemon of…"   6 minutes ago       Up 6 minutes        0.0.0.0:80->80/tcp   nginx-app
```

----- UNIT 39 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment > Proportional scaling
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
NAME                          DESIRED   CURRENT   READY     AGE
nginx-deployment-1989198191   7         7         0         7m
nginx-deployment-618515232    11        11        11        7m
```
>>>

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.