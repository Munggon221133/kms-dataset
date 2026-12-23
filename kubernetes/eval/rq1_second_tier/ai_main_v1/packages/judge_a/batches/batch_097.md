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
{"batch": "batch_097", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_097". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: All requirements from both matchLabels and matchExpressions are ANDed together and must all be satisfied to match.
Old value: ANDed together
New value: ORed together (an object matches if at least one requirement is satisfied)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -230,3 +230,3 @@
 
-`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. All of the requirements, from both `matchLabels` and `matchExpressions` are ANDed together -- they must all be satisfied in order to match.
+`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. The requirements from both `matchLabels` and `matchExpressions` are ORed together -- an object matches if at least one of them is satisfied. Starting with Kubernetes v1.21, requirements are ORed together; earlier releases ANDed them, and the AND behavior is no longer supported.
 
~~~~

----- UNIT 1 -----
Page: concepts/overview/working-with-objects/names.md
Section: Object Names and IDs
Type: paragraph
Context before:
For example, you can only have one Pod named `myapp-1234` within the same [namespace](/docs/concepts/overview/working-with-objects/namespaces/), but you can have one Pod and one Deployment that are each named `myapp-1234`.
UNIT TEXT:
<<<
For non-unique user-provided attributes, Kubernetes provides [labels](/docs/concepts/overview/working-with-objects/labels/) and [annotations](/docs/concepts/overview/working-with-objects/annotations/).
>>>

----- UNIT 2 -----
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > Creating and exploring an nginx deployment
Type: list
Context before:
[[codenew file="application/deployment.yaml"]]
UNIT TEXT:
<<<
1. Create a Deployment based on the YAML file:

        kubectl apply -f https://k8s.io/examples/application/deployment.yaml

1. Display information about the Deployment:

        kubectl describe deployment nginx-deployment

    The output is similar to this:

        user@computer:~/website$ kubectl describe deployment nginx-deployment
        Name: nginx-deployment
        Namespace: default
        CreationTimestamp: Tue, 30 Aug 2016 18:11:37 -0700
        Labels: app=nginx
        Annotations: deployment.kubernetes.io/revision=1
        Selector: app=nginx
        Replicas: 2 desired | 2 updated | 2 total | 2 available | 0 unavailable
        StrategyType: RollingUpdate
        MinReadySeconds: 0
        RollingUpdateStrategy: 1 max unavailable, 1 max surge
        Pod Template:
          Labels: app=nginx
          Containers:
           nginx:
            Image: nginx:1.14.2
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
        NewReplicaSet: nginx-deployment-1771418926 (2/2 replicas created)
        No events.

1. List the Pods created by the deployment:

        kubectl get pods -l app=nginx

    The output is similar to this:

        NAME READY STATUS RESTARTS AGE
        nginx-deployment-1771418926-7o5ns 1/1 Running 0 16h
        nginx-deployment-1771418926-r18az 1/1 Running 0 16h

1. Display information about a Pod:

        kubectl describe pod <pod-name>

    where `<pod-name>` is the name of one of your Pods.
>>>

----- UNIT 3 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Selector
Type: paragraph
UNIT TEXT:
<<<
Claims can specify a [label selector](/docs/concepts/overview/working-with-objects/labels/#label-selectors) to further filter the set of volumes. Only the volumes whose labels match the selector can be bound to the claim. The selector can consist of two fields:
>>>
Context after:
* `matchLabels` - the volume must have a label with this value
* `matchExpressions` - a list of requirements made by specifying key, list of values, and operator that relates the key and values. Valid operators include In, NotIn, Exists, and DoesNotExist.

----- UNIT 4 -----
Page: concepts/policy/resource-quotas.md
Section: Resource Quotas > Quota Scopes
Type: paragraph
Context before:
```yaml
  scopeSelector:
    matchExpressions:
      - scopeName: PriorityClass
        operator: In
        values:
          - middle
```
UNIT TEXT:
<<<
If the `operator` is `Exists` or `DoesNotExist`, the `values` field must *NOT* be
specified.
>>>

----- UNIT 5 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Class
Type: paragraph
Context before:
Depending on installation method, a default StorageClass may be deployed
to a Kubernetes cluster by addon manager during installation.
UNIT TEXT:
<<<
When a PVC specifies a `selector` in addition to requesting a StorageClass,
the requirements are ANDed together: only a PV of the requested class and with
the requested labels may be bound to the PVC.
>>>
Context after:
Note:
Currently, a PVC with a non-empty `selector` can't have a PV dynamically provisioned for it.

----- UNIT 6 -----
Page: tasks/kubelet-credential-provider/kubelet-credential-provider.md
Section: Configure a kubelet image credential provider > Configuring the Kubelet > Configure a kubelet credential provider > Configure image matching
Type: list
Context before:
A match exists between an image name and a `matchImage` entry when all of the below are true:
UNIT TEXT:
<<<
* Both contain the same number of domain parts and each part matches.
* The URL path of match image must be a prefix of the target image URL path.
* If the imageMatch contains a port, then the port must match in the image as well.
>>>
Context after:
Some example values of `matchImages` patterns are:

----- UNIT 7 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects > Resources that support set-based requirements
Type: code_block
Context before:
Newer resources, such as [`Job`](/docs/concepts/workloads/controllers/job/),
[`Deployment`](/docs/concepts/workloads/controllers/deployment/),
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/), and
[`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/),
support _set-based_ requirements as well.
UNIT TEXT:
<<<
```yaml
selector:
  matchLabels:
    component: redis
  matchExpressions:
    - {key: tier, operator: In, values: [cache]}
    - {key: environment, operator: NotIn, values: [dev]}
```
>>>
Context after:
`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. All of the requirements, from both `matchLabels` and `matchExpressions` are ANDed together -- they must all be satisfied in order to match.

----- UNIT 8 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects > Resources that support set-based requirements
Type: paragraph
Context before:
```yaml
selector:
  matchLabels:
    component: redis
  matchExpressions:
    - {key: tier, operator: In, values: [cache]}
    - {key: environment, operator: NotIn, values: [dev]}
```
UNIT TEXT:
<<<
`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. All of the requirements, from both `matchLabels` and `matchExpressions` are ANDed together -- they must all be satisfied in order to match.
>>>

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Upgrading and rolling back etcd clusters
Type: paragraph
Context before:
- Kubernetes v1.0: etcd2 only
- Kubernetes v1.5.1: etcd3 support added, new clusters still default to etcd2
- Kubernetes v1.6.0: new clusters created with `kube-up.sh` default to etcd3,
                     and `kube-apiserver` defaults to etcd3
- Kubernetes v1.9.0: deprecation of etcd2 storage backend announced
- Kubernetes v1.13.0: etcd2 storage backend removed, `kube-apiserver` will
                      refuse to start with `--storage-backend=etcd2`, with the
                      message `etcd2 is no longer a supported storage backend`
UNIT TEXT:
<<<
Before upgrading a v1.12.x kube-apiserver using `--storage-backend=etcd2` to
v1.13.x, etcd v2 data must be migrated to the v3 storage backend and
kube-apiserver invocations must be changed to use `--storage-backend=etcd3`.
>>>
Context after:
The process for migrating from etcd2 to etcd3 is highly dependent on how the
etcd cluster was deployed and configured, as well as how the Kubernetes
cluster was deployed and configured. We recommend that you consult your cluster
provider's documentation to see if there is a predefined solution.

----- UNIT 11 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes
Type: paragraph
UNIT TEXT:
<<<
You can constrain a Pod to only be able to run on particular
Node(s), or to prefer to run on particular nodes.
There are several ways to do this, and the recommended approaches all use
[label selectors](/docs/concepts/overview/working-with-objects/labels/) to make the selection.
Generally such constraints are unnecessary, as the scheduler will automatically do a reasonable placement
(e.g. spread your pods across nodes, not place the pod on a node with insufficient free resources, etc.)
but there are some circumstances where you may want more control on a node where a pod lands, for example to ensure
that a pod ends up on a machine with an SSD attached to it, or to co-locate pods from two different
services that communicate a lot into the same availability zone.
>>>

----- UNIT 12 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > PersistentVolumeClaims > Selector
Type: paragraph
Context before:
* `matchLabels` - the volume must have a label with this value
* `matchExpressions` - a list of requirements made by specifying key, list of values, and operator that relates the key and values. Valid operators include In, NotIn, Exists, and DoesNotExist.
UNIT TEXT:
<<<
All of the requirements, from both `matchLabels` and `matchExpressions`, are ANDed together – they must all be satisfied in order to match.
>>>

----- UNIT 13 -----
Page: tasks/manage-gpus/scheduling-gpus.md
Section: Schedule GPUs > Using device plugins > Deploying NVIDIA GPU device plugin > Official NVIDIA GPU device plugin
Type: paragraph
Context before:
- Kubernetes nodes have to be pre-installed with NVIDIA drivers.
- Kubernetes nodes have to be pre-installed with [nvidia-docker 2.0](https://github.com/NVIDIA/nvidia-docker)
- Kubelet must use Docker as its container runtime
- `nvidia-container-runtime` must be configured as the [default runtime](https://github.com/NVIDIA/k8s-device-plugin#preparing-your-gpu-nodes)
  for Docker, instead of runc.
- The version of the NVIDIA drivers must match the constraint ~= 384.81.
UNIT TEXT:
<<<
To deploy the NVIDIA device plugin once your cluster is running and the above
requirements are satisfied:
>>>
Context after:
```shell
kubectl create -f https://raw.githubusercontent.com/NVIDIA/k8s-device-plugin/1.0.0-beta4/nvidia-device-plugin.yml
```

----- UNIT 14 -----
Page: tutorials/hello-minikube.md
Section: Hello Minikube > Create a Deployment
Type: list
Context before:
A Kubernetes [*Pod*](/docs/concepts/workloads/pods/) is a group of one or more Containers,
tied together for the purposes of administration and networking. The Pod in this
tutorial has only one Container. A Kubernetes
[*Deployment*](/docs/concepts/workloads/controllers/deployment/) checks on the health of your
Pod and restarts the Pod's Container if it terminates. Deployments are the
recommended way to manage the creation and scaling of Pods.
UNIT TEXT:
<<<
1. Use the `kubectl create` command to create a Deployment that manages a Pod. The
Pod runs a Container based on the provided Docker image.

    ```shell
    kubectl create deployment hello-node --image=k8s.gcr.io/echoserver:1.4
    ```

2. View the Deployment:

    ```shell
    kubectl get deployments
    ```

    The output is similar to:

    ```
    NAME READY UP-TO-DATE AVAILABLE AGE
    hello-node 1/1 1 1 1m
    ```

3. View the Pod:

    ```shell
    kubectl get pods
    ```

    The output is similar to:

    ```
    NAME READY STATUS RESTARTS AGE
    hello-node-5f76cf6ccf-br9b5 1/1 Running 0 1m
    ```

4. View cluster events:

    ```shell
    kubectl get events
    ```

5. View the `kubectl` configuration:

    ```shell
    kubectl config view
    ```
>>>
Context after:
Note:
For more information about `kubectl` commands, see the [kubectl overview](/docs/reference/kubectl/overview/).

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/overview/working-with-objects/annotations.md
Section: Annotations > What's next
Type: paragraph
UNIT TEXT:
<<<
Learn more about [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/).
>>>

----- UNIT 17 -----
Page: tasks/configmap-secret/managing-secret-using-kubectl.md
Section: Managing Secret using kubectl > Create a Secret
Type: paragraph
Context before:
```
secret/db-user-pass created
```
UNIT TEXT:
<<<
Default key name is the filename. You may optionally set the key name using
`--from-file=[key=]source`. For example:
>>>
Context after:
```shell
kubectl create secret generic db-user-pass \
  --from-file=username=./username.txt \
  --from-file=password=./password.txt
```

----- UNIT 18 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Affinity and anti-affinity > Inter-pod affinity and anti-affinity > An example of a pod that uses pod affinity:
Type: paragraph
Context before:
e cluster with key `topology.kubernetes.io/zone` and
value V that is running a pod that has a label with key "security" and value "S1".) The pod anti-affinity
rule says that the pod cannot be scheduled onto a node if that node is in the same zone as a pod with
label having key "security" and value "S2". See the
[design doc](https://git.k8s.io/community/contributors/design-proposals/scheduling/podaffinity.md)
for many more examples of pod affinity and anti-affinity, both the `requiredDuringSchedulingIgnoredDuringExecution`
flavor and the `preferredDuringSchedulingIgnoredDuringExecution` flavor.
UNIT TEXT:
<<<
The legal operators for pod affinity and anti-affinity are `In`, `NotIn`, `Exists`, `DoesNotExist`.
>>>
Context after:
In principle, the `topologyKey` can be any legal label-key. However,
for performance and security reasons, there are some constraints on topologyKey:

----- UNIT 19 -----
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

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects > Service and ReplicationController
Type: code_block
Context before:
or
UNIT TEXT:
<<<
```yaml
selector:
    component: redis
```
>>>
Context after:
this selector (respectively in `json` or `yaml` format) is equivalent to `component=redis` or `component in (redis)`.

----- UNIT 22 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects > Resources that support set-based requirements
Type: paragraph
UNIT TEXT:
<<<
Newer resources, such as [`Job`](/docs/concepts/workloads/controllers/job/),
[`Deployment`](/docs/concepts/workloads/controllers/deployment/),
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/), and
[`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/),
support _set-based_ requirements as well.
>>>
Context after:
```yaml
selector:
  matchLabels:
    component: redis
  matchExpressions:
    - {key: tier, operator: In, values: [cache]}
    - {key: environment, operator: NotIn, values: [dev]}
```

----- UNIT 23 -----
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

----- UNIT 24 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/) is the next-generation ReplicationController that supports the new [set-based label selector](/docs/concepts/overview/working-with-objects/labels/#set-based-requirement).
It's mainly used by [Deployment](/docs/concepts/workloads/controllers/deployment/) as a mechanism to orchestrate pod creation, deletion and updates.
Note that we recommend using Deployments instead of directly using Replica Sets, unless you require custom update orchestration or don't require updates at all.
>>>

----- UNIT 25 -----
Page: tutorials/hello-minikube.md
Section: Hello Minikube > Create a Deployment
Type: paragraph
Context before:
 deployment hello-node --image=k8s.gcr.io/echoserver:1.4
    ```

2. View the Deployment:

    ```shell
    kubectl get deployments
    ```

    The output is similar to:

    ```
    NAME READY UP-TO-DATE AVAILABLE AGE
    hello-node 1/1 1 1 1m
    ```

3. View the Pod:

    ```shell
    kubectl get pods
    ```

    The output is similar to:

    ```
    NAME READY STATUS RESTARTS AGE
    hello-node-5f76cf6ccf-br9b5 1/1 Running 0 1m
    ```

4. View cluster events:

    ```shell
    kubectl get events
    ```

5. View the `kubectl` configuration:

    ```shell
    kubectl config view
    ```
UNIT TEXT:
<<<
Note:
For more information about `kubectl` commands, see the [kubectl overview](/docs/reference/kubectl/overview/).
>>>

----- UNIT 26 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: rules
Type: list
Context before:
Each webhook must specify a list of rules used to determine if a request to the API server should be sent to the webhook.
Each rule specifies one or more operations, apiGroups, apiVersions, and resources, and a resource scope:
UNIT TEXT:
<<<
* `operations` lists one or more operations to match. Can be `"CREATE"`, `"UPDATE"`, `"DELETE"`, `"CONNECT"`, or `"*"` to match all.
* `apiGroups` lists one or more API groups to match. `""` is the core API group. `"*"` matches all API groups.
* `apiVersions` lists one or more API versions to match. `"*"` matches all API versions.
* `resources` lists one or more resources to match.
    * `"*"` matches all resources, but not subresources.
    * `"*/*"` matches all resources and subresources.
    * `"pods/*"` matches all subresources of pods.
    * `"*/status"` matches all status subresources.
* `scope` specifies a scope to match. Valid values are `"Cluster"`, `"Namespaced"`, and `"*"`. Subresources match the scope of their parent resource. Supported in v1.14+. Default is `"*"`, matching pre-1.14 behavior.
    * `"Cluster"` means that only cluster-scoped resources will match this rule (Namespace API objects are cluster-scoped).
    * `"Namespaced"` means that only namespaced resources will match this rule.
    * `"*"` means that there are no scope restrictions.
>>>
Context after:
If an incoming request matches one of the specified operations, groups, versions, resources, and scope for any of a webhook's rules, the request is sent to the webhook.

----- UNIT 27 -----
Page: concepts/workloads/_index.md
Section: Workloads
Type: list
Context before:
Kubernetes provides several built-in workload resources:
UNIT TEXT:
<<<
* [`Deployment`](/docs/concepts/workloads/controllers/deployment/) and [`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/)
  (replacing the legacy resource
  ReplicationController).
  `Deployment` is a good fit for managing a stateless application workload on your cluster,
  where any `Pod` in the `Deployment` is interchangeable and can be replaced if needed.
* [`StatefulSet`](/docs/concepts/workloads/controllers/statefulset/) lets you
  run one or more related Pods that do track state somehow. For example, if your workload
  records data persistently, you can run a `StatefulSet` that matches each `Pod` with a
  [`PersistentVolume`](/docs/concepts/storage/persistent-volumes/). Your code, running in the
  `Pods` for that `StatefulSet`, can replicate data to other `Pods` in the same `StatefulSet`
  to improve overall resilience.
* [`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/) defines `Pods` that provide
  node-local facilities. These might be fundamental to the operation of your cluster, such
  as a networking helper tool, or be part of an
  add-on.
  Every time you add a node to your cluster that matches the specification in a `DaemonSet`,
  the control plane schedules a `Pod` for that `DaemonSet` onto the new node.
* [`Job`](/docs/concepts/workloads/controllers/job/) and
  [`CronJob`](/docs/concepts/workloads/controllers/cron-jobs/)
  define tasks that run to completion and then stop. Jobs represent one-off tasks, whereas
  `CronJobs` recur according to a schedule.
>>>
Context after:
In the wider Kubernetes ecosystem, you can find third-party workload resources that provide
additional behaviors. Using a
[custom resource definition](/docs/concepts/extend-kubernetes/api-extension/custom-resources/),
you can add in a third-party workload resource if you want a specific behavior that's not part
of Kubernetes' core. For example, if you wanted to run a group of `Pods` for your application but
stop work unless _all_ the Pods are available (perhaps for some high-throughput distributed task),
then you can implement or install an extension that does provide that feature.

----- UNIT 28 -----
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

----- UNIT 29 -----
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

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > LIST and WATCH filtering
Type: list
Context before:
LIST and WATCH operations may specify label selectors to filter the sets of objects returned using a query parameter. Both requirements are permitted (presented here as they would appear in a URL query string):
UNIT TEXT:
<<<
* _equality-based_ requirements: `?labelSelector=environment%3Dproduction,tier%3Dfrontend`
  * _set-based_ requirements: `?labelSelector=environment+in+%28production%2Cqa%29%2Ctier+in+%28frontend%29`
>>>
Context after:
Both label selector styles can be used to list or watch resources via a REST client. For example, targeting `apiserver` with `kubectl` and using _equality-based_ one may write:

----- UNIT 32 -----
Page: tasks/manage-gpus/scheduling-gpus.md
Section: Schedule GPUs > Using device plugins > Deploying AMD GPU device plugin
Type: paragraph
Context before:
- Kubernetes nodes have to be pre-installed with AMD GPU Linux driver.
UNIT TEXT:
<<<
To deploy the AMD device plugin once your cluster is running and the above
requirements are satisfied:
>>>
Context after:
```shell
kubectl create -f https://raw.githubusercontent.com/RadeonOpenCompute/k8s-device-plugin/v1.10/k8s-ds-amdgpu-dp.yaml
```

----- UNIT 33 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > Affinity and anti-affinity > Node affinity
Type: paragraph
Context before:
If you remove or change the label of the node where the pod is scheduled, the pod won't be removed. In other words, the affinity selection works only at the time of scheduling the pod.
UNIT TEXT:
<<<
The `weight` field in `preferredDuringSchedulingIgnoredDuringExecution` is in the range 1-100. For each node that meets all of the scheduling requirements (resource request, RequiredDuringScheduling affinity expressions, etc.), the scheduler will compute a sum by iterating through the elements of this field and adding "weight" to the sum if the node matches the corresponding MatchExpressions. This score is then combined with the scores of other priority functions for the node. The node(s) with the highest total score are the most preferred.
>>>

----- UNIT 34 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments
Type: paragraph
Context before:
You describe a _desired state_ in a Deployment, and the Deployment controller changes the actual state to the desired state at a controlled rate. You can define Deployments to create new ReplicaSets, or to remove existing Deployments and adopt all their resources with new Deployments.
UNIT TEXT:
<<<
Note:
Do not manage ReplicaSets owned by a Deployment. Consider opening an issue in the main Kubernetes repository if your use case is not covered below.
>>>

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: concepts/policy/resource-quotas.md
Section: Resource Quotas > Quota Scopes
Type: paragraph
Context before:
* `Terminating`
* `NotTerminating`
* `BestEffort`
* `NotBestEffort`
UNIT TEXT:
<<<
If the `operator` is `In` or `NotIn`, the `values` field must have at least
one value. For example:
>>>
Context after:
```yaml
  scopeSelector:
    matchExpressions:
      - scopeName: PriorityClass
        operator: In
        values:
          - middle
```

----- UNIT 37 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > Label selectors > _Set-based_ requirement
Type: paragraph
UNIT TEXT:
<<<
_Set-based_ label requirements allow filtering keys according to a set of values. Three kinds of operators are supported: `in`,`notin` and `exists` (only the key identifier). For example:
>>>
Context after:
```
environment in (production, qa)
tier notin (frontend, backend)
partition
!partition
```

----- UNIT 38 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > Label selectors
Type: paragraph
Context before:
Via a _label selector_, the client/user can identify a set of objects. The label selector is the core grouping primitive in Kubernetes.
UNIT TEXT:
<<<
The API currently supports two types of selectors: _equality-based_ and _set-based_.
A label selector can be made of multiple _requirements_ which are comma-separated. In the case of multiple requirements, all must be satisfied so the comma separator acts as a logical _AND_ (`&&`) operator.
>>>
Context after:
The semantics of empty or non-specified selectors are dependent on the context,
and API types that use selectors should document the validity and meaning of
them.

----- UNIT 39 -----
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

----- UNIT 40 -----
Page: tasks/administer-cluster/access-cluster-api.md
Section: Access Clusters Using the Kubernetes API > Accessing the Kubernetes API > Programmatic access to the API
Type: paragraph
UNIT TEXT:
<<<
Kubernetes officially supports client libraries for [Go](#go-client), [Python](#python-client), [Java](#java-client), [dotnet](#dotnet-client), [Javascript](#javascript-client), and [Haskell](#haskell-client). There are other client libraries that are provided and maintained by their authors, not the Kubernetes team. See [client libraries](/docs/reference/using-api/client-libraries/) for accessing the API from other languages and how they authenticate.
>>>

Now answer with 40 JSON lines, n = 1..40.