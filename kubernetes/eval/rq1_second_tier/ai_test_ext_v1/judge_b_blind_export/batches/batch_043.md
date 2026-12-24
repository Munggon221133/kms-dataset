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
{"batch": "batch_043", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_043". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > Objectives
Type: list
UNIT TEXT:
<<<
* Create an nginx deployment.
* Use kubectl to list information about the deployment.
* Update the deployment.
>>>

----- UNIT 2 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating your application without a service outage
Type: paragraph
Context before:
```shell
deployment.apps/my-nginx created
```
UNIT TEXT:
<<<
with 3 replicas (so the old and new revisions can coexist):
>>>
Context after:
```shell
kubectl scale deployment my-nginx --current-replicas=1 --replicas=3
```

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Progress Deadline Seconds
Type: paragraph
Context before:
rogressDeadlineSeconds` is an optional field that specifies the number of seconds you want
to wait for your Deployment to progress before the system reports back that the Deployment has
[failed progressing](#failed-deployment) - surfaced as a condition with `Type=Progressing`, `Status=False`.
and `Reason=ProgressDeadlineExceeded` in the status of the resource. The Deployment controller will keep
retrying the Deployment. This defaults to 600. In the future, once automatic rollback will be implemented, the Deployment
controller will roll back a Deployment as soon as it observes such a condition.
UNIT TEXT:
<<<
If specified, this field needs to be greater than `.spec.minReadySeconds`.
>>>

----- UNIT 5 -----
Page: tasks/configmap-secret/managing-secret-using-config-file.md
Section: Managing Secret using Configuration File > Create the Config file
Type: paragraph
Context before:
For certain scenarios, you may wish to use the `stringData` field instead. This
field allows you to put a non-base64 encoded string directly into the Secret,
and the string will be encoded for you when the Secret is created or updated.
UNIT TEXT:
<<<
A practical example of this might be where you are deploying an application
that uses a Secret to store a configuration file, and you want to populate
parts of that configuration file during your deployment process.
>>>
Context after:
For example, if your application uses the following configuration file:

----- UNIT 6 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments
Type: paragraph
Context before:
A _Deployment_ provides declarative updates for Pods and
ReplicaSets.
UNIT TEXT:
<<<
You describe a _desired state_ in a Deployment, and the Deployment controller changes the actual state to the desired state at a controlled rate. You can define Deployments to create new ReplicaSets, or to remove existing Deployments and adopt all their resources with new Deployments.
>>>
Context after:
Note:
Do not manage ReplicaSets owned by a Deployment. Consider opening an issue in the main Kubernetes repository if your use case is not covered below.

----- UNIT 7 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: code_block
Context before:
while the Redis master and slave would have different `tier` labels, and perhaps even an additional `role` label:
UNIT TEXT:
<<<
```yaml
     labels:
        app: guestbook
        tier: backend
        role: master
```
>>>
Context after:
and

----- UNIT 8 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Strategy > Rolling Update Deployment > Max Unavailable
Type: paragraph
Context before:
`.spec.strategy.rollingUpdate.maxUnavailable` is an optional field that specifies the maximum number
of Pods that can be unavailable during the update process. The value can be an absolute number (for example, 5)
or a percentage of desired Pods (for example, 10%). The absolute number is calculated from percentage by
rounding down. The value cannot be 0 if `.spec.strategy.rollingUpdate.maxSurge` is 0. The default value is 25%.
UNIT TEXT:
<<<
For example, when this value is set to 30%, the old ReplicaSet can be scaled down to 70% of desired
Pods immediately when the rolling update starts. Once new Pods are ready, old ReplicaSet can be scaled
down further, followed by scaling up the new ReplicaSet, ensuring that the total number of Pods available
at all times during the update is at least 70% of the desired Pods.
>>>

----- UNIT 9 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl apply
Type: paragraph
Context before:
Note that `kubectl apply` attaches an annotation to the resource in order to determine the changes to the configuration since the previous invocation. When it's invoked, `kubectl apply` does a three-way diff between the previous configuration, the provided input and the current configuration of the resource, in order to determine how to modify the resource.
UNIT TEXT:
<<<
Currently, resources are created without this annotation, so the first invocation of `kubectl apply` will fall back to a two-way diff between the provided input and the current configuration of the resource. During this first invocation, it cannot detect the deletion of properties set when the resource was created. For this reason, it will not remove them.
>>>
Context after:
All subsequent calls to `kubectl apply`, and other commands that modify the configuration, such as `kubectl replace` and `kubectl edit`, will update the annotation, allowing subsequent calls to `kubectl apply` to detect and perform deletions using a three-way diff.

----- UNIT 10 -----
Page: tasks/configure-pod-container/configure-gmsa.md
Section: Configure GMSA for Windows Pods and containers > GMSA limitations
Type: paragraph
UNIT TEXT:
<<<
When using the [ContainerD runtime for Windows](/docs/setup/production-environment/windows/intro-windows-in-kubernetes/#cri-containerd) accessing restricted network shares via the GMSA domain identity fails. The container will recieve the identity of and calls from `nltest.exe /query` will work. It is recommended to use the [Docker EE runtime](/docs/setup/production-environment/windows/intro-windows-in-kubernetes/#docker-ee) if access to network shares is required. The Windows Server team is working on resolving the issue in the Windows Kernel and will release a patch to resolve this issue in the future. Look for updates on the [Microsoft Windows Containers issue tracker](https://github.com/microsoft/Windows-Containers/issues/44).
>>>

----- UNIT 11 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker run
Type: paragraph
UNIT TEXT:
<<<
To run an nginx Deployment and expose the Deployment, see [kubectl create deployment](/docs/reference/generated/kubectl/kubectl-commands#-em-deployment-em-).
docker:
>>>
Context after:
```shell
docker run -d --restart=always -e DOMAIN=cluster --name nginx-app -p 80:80 nginx
```

----- UNIT 12 -----
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > Creating and exploring an nginx deployment
Type: paragraph
UNIT TEXT:
<<<
You can run an application by creating a Kubernetes Deployment object, and you
can describe a Deployment in a YAML file. For example, this YAML file describes
a Deployment that runs the nginx:1.14.2 Docker image:
>>>
Context after:
[[codenew file="application/deployment.yaml"]]

----- UNIT 13 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Progressing Deployment
Type: paragraph
UNIT TEXT:
<<<
Kubernetes marks a Deployment as _progressing_ when one of the following tasks is performed:
>>>
Context after:
* The Deployment creates a new ReplicaSet.
* The Deployment is scaling up its newest ReplicaSet.
* The Deployment is scaling down its older ReplicaSet(s).
* New Pods become ready or available (ready for at least [MinReadySeconds](#min-ready-seconds)).

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: paragraph
Context before:
```
Waiting for rollout to finish: 2 out of 3 new replicas have been updated...
error: deployment "nginx" exceeded its progress deadline
```
UNIT TEXT:
<<<
and the exit status from `kubectl rollout` is 1 (indicating an error):
>>>
Context after:
```shell
echo $?
```

----- UNIT 16 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating annotations
Type: paragraph
Context before:
```shell
apiVersion: v1
kind: pod
metadata:
  annotations:
    description: my frontend running nginx
...
```
UNIT TEXT:
<<<
For more information, please see [annotations](/docs/concepts/overview/working-with-objects/annotations/) and [kubectl annotate](/docs/reference/generated/kubectl/kubectl-commands/#annotate) document.
>>>

----- UNIT 17 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Canary deployments
Type: code_block
Context before:
and then you can create a new release of the guestbook frontend that carries the `track` label with different value (i.e. `canary`), so that two sets of pods would not overlap:
UNIT TEXT:
<<<
```yaml
     name: frontend-canary
     replicas: 1
     ...
     labels:
        app: guestbook
        tier: frontend
        track: canary
     ...
     image: gb-frontend:v4
```
>>>
Context after:
The frontend service would span both sets of replicas by selecting the common subset of their labels (i.e. omitting the `track` label), so that the traffic will be redirected to both applications:

----- UNIT 18 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment > Label selector updates
Type: paragraph
UNIT TEXT:
<<<
It is generally discouraged to make label selector updates and it is suggested to plan your selectors up front.
In any case, if you need to perform a label selector update, exercise great caution and make sure you have grasped
all of the implications.
>>>
Context after:
Note:
In API version `apps/v1`, a Deployment's label selector is immutable after it gets created.

----- UNIT 19 -----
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

----- UNIT 20 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating annotations
Type: code_block
Context before:
```shell
kubectl annotate pods my-nginx-v4-9gw19 description='my frontend running nginx'
kubectl get pods my-nginx-v4-9gw19 -o yaml
```
UNIT TEXT:
<<<
```shell
apiVersion: v1
kind: pod
metadata:
  annotations:
    description: my frontend running nginx
...
```
>>>
Context after:
For more information, please see [annotations](/docs/concepts/overview/working-with-objects/annotations/) and [kubectl annotate](/docs/reference/generated/kubectl/kubectl-commands/#annotate) document.

----- UNIT 21 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: code_block
Context before:
```shell
kubectl autoscale deployment/my-nginx --min=1 --max=3
```
UNIT TEXT:
<<<
```shell
horizontalpodautoscaler.autoscaling/my-nginx autoscaled
```
>>>
Context after:
Now your nginx replicas will be scaled up and down as needed, automatically.

----- UNIT 22 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Pod Template
Type: paragraph
Context before:
In addition to required fields for a Pod, a Pod template in a Deployment must specify appropriate
labels and an appropriate restart policy. For labels, make sure not to overlap with other controllers. See [selector](#selector).
UNIT TEXT:
<<<
Only a [`.spec.template.spec.restartPolicy`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) equal to `Always` is
allowed, which is the default if not specified.
>>>

----- UNIT 23 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Updating a Deployment
Type: paragraph
Context before:
Note:
A Deployment's rollout is triggered if and only if the Deployment's Pod template (that is, `.spec.template`)
is changed, for example if the labels or container images of the template are updated. Other updates, such as scaling the Deployment, do not trigger a rollout.
UNIT TEXT:
<<<
Follow the steps given below to update your Deployment:
>>>
Context after:
1. Let's update the nginx Pods to use the `nginx:1.16.1` image instead of the `nginx:1.14.2` image.

    ```shell
    kubectl --record deployment.apps/nginx-deployment set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
    ```
    or simply use the following command:

    ```shell
    kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1 --record
    ```

    The output is similar to this:
    ```
    deployment.apps/nginx-deployment image updated
    ```

    Alternatively, you can `edit` the Deployment and change `.spec.template.spec.containers[0].image` from `nginx:

----- UNIT 24 -----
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

----- UNIT 25 -----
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
Section: Deployments > Deployment status > Failed Deployment
Type: code_block
Context before:
and the exit status from `kubectl rollout` is 1 (indicating an error):
UNIT TEXT:
<<<
```shell
echo $?
```
>>>
Context after:
```
1
```

----- UNIT 28 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > Container Images
Type: paragraph
Context before:
istry to resolve the name to an image digest. If the kubelet has a container image with that exact digest cached locally, the kubelet uses its cached image; otherwise, the kubelet downloads (pulls) the image with the resolved digest, and uses that image to launch the container.

- `imagePullPolicy` is omitted and either the image tag is `:latest` or it is omitted: `Always` is applied.

- `imagePullPolicy` is omitted and the image tag is present but not `:latest`: `IfNotPresent` is applied.

- `imagePullPolicy: Never`: the image is assumed to exist locally. No attempt is made to pull the image.
UNIT TEXT:
<<<
Note:
To make sure the container always uses the same version of the image, you can specify its [digest](https://docs.docker.com/engine/reference/commandline/pull/#pull-an-image-by-digest-immutable-identifier); replace `<image-name>:<tag>` with `<image-name>@<digest>` (for example, `image@sha256:45b23dee08af5e43a7fea6c4cf9c25ccf269ee113168c19722f87876677c5cb2`). The digest uniquely identifies a specific version of the image, so it is never updated by Kubernetes unless you change the digest value.
>>>
Context after:
Note:
You should avoid using the `:latest` tag when deploying containers in production as it is harder to track which version of the image is running and more difficult to roll back properly.

----- UNIT 29 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Before you begin
Type: paragraph
UNIT TEXT:
<<<
This example requires a running Kubernetes cluster and kubectl, version 1.2 or later.
[Metrics server](https://github.com/kubernetes-sigs/metrics-server) monitoring needs to be deployed
in the cluster to provide metrics through the [Metrics API](https://github.com/kubernetes/metrics).
Horizontal Pod Autoscaler uses this API to collect metrics. To learn how to deploy the metrics-server,
see the [metrics-server documentation](https://github.com/kubernetes-sigs/metrics-server#deployment).
>>>
Context after:
To specify multiple resource metrics for a Horizontal Pod Autoscaler, you must have a
Kubernetes cluster and kubectl at version 1.6 or later. To make use of custom metrics, your cluster
must be able to communicate with the API server providing the custom Metrics API.
Finally, to use metrics not related to any Kubernetes object you must have a
Kubernetes cluster at version 1.10 or later, and you must be able to communicate
with the API server that provides the external Metrics API.
See the [Horizontal Pod Autoscaler user guide](/docs/tasks/run-application/horizontal-pod-autoscale/#support-for-c

----- UNIT 30 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Disruptive updates
Type: paragraph
UNIT TEXT:
<<<
In some cases, you may need to update resource fields that cannot be updated once initialized, or you may just want to make a recursive change immediately, such as to fix broken pods created by a Deployment. To change such fields, use `replace --force`, which deletes and re-creates the resource. In this case, you can simply modify your original configuration file:
>>>
Context after:
```shell
kubectl replace -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml --force
```

----- UNIT 31 -----
Page: reference/using-api/server-side-apply.md
Section: Server-Side Apply > Merge strategy > Transferring Ownership
Type: paragraph
Context before:
Say a user has defined deployment with `replicas` set to the desired value:
UNIT TEXT:
<<<
[[codenew file="application/ssa/nginx-deployment.yaml"]]
>>>
Context after:
And the user has created the deployment using server side apply like so:

----- UNIT 32 -----
Page: contribute/_index.md
Section: Contribute to K8s docs > Get involved with SIG Docs
Type: paragraph
Context before:
[SIG Docs](/docs/contribute/participate/) is the group of contributors who
publish and maintain Kubernetes documentation and the website. Getting
involved with SIG Docs is a great way for Kubernetes contributors (feature
development or otherwise) to have a large impact on the Kubernetes project.
UNIT TEXT:
<<<
SIG Docs communicates with different methods:
>>>
Context after:
- [Join `#sig-docs` on the Kubernetes Slack instance](https://slack.k8s.io/). Make sure to
  introduce yourself!
- [Join the `kubernetes-sig-docs` mailing list](https://groups.google.com/forum/#!forum/kubernetes-sig-docs),
  where broader discussions take place and official decisions are recorded.
- Join the [weekly SIG Docs video meeting](https://github.com/kubernetes/community/tree/master/sig-docs). Meetings are always announced on `#sig-docs` and added to the [Kubernetes community meetings calendar](https://calendar.google.com/calendar/embed?src=cgnt364vd8s86hr2phapfjc6uk%40group.calendar.g

----- UNIT 33 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: code_block
Context before:
```shell
kubectl get pods -lapp=guestbook,role=slave
```
UNIT TEXT:
<<<
```shell
NAME                          READY     STATUS    RESTARTS   AGE
guestbook-redis-slave-2q2yf   1/1       Running   0          3m
guestbook-redis-slave-qgazl   1/1       Running   0          3m
```
>>>

----- UNIT 34 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl apply
Type: code_block
Context before:
This command will compare the version of the configuration that you're pushing with the previous version and apply the changes you've made, without overwriting any automated changes to properties you haven't specified.
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml
deployment.apps/my-nginx configured
```
>>>
Context after:
Note that `kubectl apply` attaches an annotation to the resource in order to determine the changes to the configuration since the previous invocation. When it's invoked, `kubectl apply` does a three-way diff between the previous configuration, the provided input and the current configuration of the resource, in order to determine how to modify the resource.

----- UNIT 35 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Disruptive updates
Type: code_block
Context before:
```shell
kubectl replace -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml --force
```
UNIT TEXT:
<<<
```shell
deployment.apps/my-nginx deleted
deployment.apps/my-nginx replaced
```
>>>

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How apply calculates differences and merges changes > Merge patch calculation
Type: code_block
Context before:
Also, suppose this is the live configuration for the same Deployment object:
UNIT TEXT:
<<<
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  annotations:
    # ...
    # note that the annotation does not contain replicas
    # because it was not updated through apply
    kubectl.kubernetes.io/last-applied-configuration: |
      {"apiVersion":"apps/v1","kind":"Deployment",
      "metadata":{"annotations":{},"name":"nginx-deployment","namespace":"default"},
      "spec":{"minReadySeconds":5,"selector":{"matchLabels":{"app":nginx}},"template":{"metadata":{"labels":{"app":"nginx"}},
      "spec":{"containers":[{"image":"nginx:1.14.2","name":"nginx",
      "ports":[{"containerPort":80}]}]}}}}
  # ...
spec:
  replicas: 2 # written by scale
  # ...
  minReadySeconds: 5
  selector:
    matchLabels:
      # ...
      app: nginx
  template:
    metadata:
      # ...
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx:1.14.2
        # ...
        name: nginx
        ports:
        - containerPort: 80
      # ...
```
>>>
Context after:
Here are the merge calculations that would be performed by `kubectl apply`:

----- UNIT 38 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Failed Deployment
Type: list
Context before:
Once the deadline has been exceeded, the Deployment controller adds a DeploymentCondition with the following
attributes to the Deployment's `.status.conditions`:
UNIT TEXT:
<<<
* Type=Progressing
* Status=False
* Reason=ProgressDeadlineExceeded
>>>
Context after:
See the [Kubernetes API conventions](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#typical-status-properties) for more information on status conditions.

----- UNIT 39 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
By default, performing a bulk operation on `project/k8s/development` will stop at the first level of the directory, not processing any subdirectories. If we had tried to create the resources in this directory using the following command, we would have encountered an error:
UNIT TEXT:
<<<
```shell
kubectl apply -f project/k8s/development
```
>>>
Context after:
```shell
error: you must provide one or more resources by argument or filename (.json|.yaml|.yml|stdin)
```

----- UNIT 40 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Creating a Deployment
Type: paragraph
Context before:
The following is an example of a Deployment. It creates a ReplicaSet to bring up three `nginx` Pods:
UNIT TEXT:
<<<
[[codenew file="controllers/nginx-deployment.yaml"]]
>>>
Context after:
In this example:

Now answer with 40 JSON lines, n = 1..40.