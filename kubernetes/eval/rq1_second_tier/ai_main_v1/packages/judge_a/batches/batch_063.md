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
You will label 12 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 12 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_063", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_063". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md
Section: Configure Liveness, Readiness and Startup Probes > Configure Probes
Type: list
Context before:
[Probes](/docs/reference/generated/kubernetes-api/[[param "version"]]/#probe-v1-core) have a number of fields that
you can use to more precisely control the behavior of liveness and readiness
checks:
UNIT TEXT:
<<<
* `initialDelaySeconds`: Number of seconds after the container has started
before liveness or readiness probes are initiated. Defaults to 0 seconds. Minimum value is 0.
* `periodSeconds`: How often (in seconds) to perform the probe. Default to 10
seconds. Minimum value is 1.
* `timeoutSeconds`: Number of seconds after which the probe times out. Defaults
to 1 second. Minimum value is 1.
* `successThreshold`: Minimum consecutive successes for the probe to be
considered successful after having failed. Defaults to 1. Must be 1 for liveness
and startup Probes. Minimum value is 1.
* `failureThreshold`: When a probe fails, Kubernetes will
try `failureThreshold` times before giving up. Giving up in case of liveness probe means restarting the container. In case of readiness probe the Pod will be marked Unready.
Defaults to 3. Minimum value is 1.
>>>
Context after:
Note:
Before Kubernetes 1.20, the field `timeoutSeconds` was not respected for exec probes:
probes continued running indefinitely, even past their configured deadline,
until a result was returned.

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Owners and dependents
Type: paragraph
Context before:
Sometimes, Kubernetes sets the value of `ownerReference` automatically. For
example, when you create a ReplicaSet, Kubernetes automatically sets the
`ownerReference` field of each Pod in the ReplicaSet. In 1.8, Kubernetes
automatically sets the value of `ownerReference` for objects created or adopted
by ReplicationController, ReplicaSet, StatefulSet, DaemonSet, Deployment, Job
and CronJob.
UNIT TEXT:
<<<
You can also specify relationships between owners and dependents by manually
setting the `ownerReference` field.
>>>
Context after:
Here's a configuration file for a ReplicaSet that has three Pods:

----- UNIT 4 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > Default field values
Type: list
Context before:
**Explanation:**
UNIT TEXT:
<<<
1. The user creates a Deployment without defining `strategy.type`.
2. The server defaults `strategy.type` to `RollingUpdate` and defaults the
   `strategy.rollingUpdate` values.
3. The user changes `strategy.type` to `Recreate`. The `strategy.rollingUpdate`
   values remain at their defaulted values, though the server expects them to be cleared.
   If the `strategy.rollingUpdate` values had been defined initially in the configuration file,
   it would have been more clear that they needed to be deleted.
4. Apply fails because `strategy.rollingUpdate` is not cleared. The `strategy.rollingupdate`
   field cannot be defined with a `strategy.type` of `Recreate`.
>>>
Context after:
Recommendation: These fields should be explicitly defined in the object configuration file:

----- UNIT 5 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > projected > Example configuration: secrets with a non-default permission mode set
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: sa-token-test
spec:
  containers:
  - name: container-test
    image: busybox
    volumeMounts:
    - name: token-vol
      mountPath: "/service-account"
      readOnly: true
  volumes:
  - name: token-vol
    projected:
      sources:
      - serviceAccountToken:
          audience: api
          expirationSeconds: 3600
          path: token
```
UNIT TEXT:
<<<
The example Pod has a projected volume containing the injected service account
token. This token can be used by a Pod's containers to access the Kubernetes API
server. The `audience` field contains the intended audience of the
token. A recipient of the token must identify itself with an identifier specified
in the audience of the token, and otherwise should reject the token. This field
is optional and it defaults to the identifier of the API server.
>>>
Context after:
The `expirationSeconds` is the expected duration of validity of the service account
token. It defaults to 1 hour and must be at least 10 minutes (600 seconds). An administrator
can also limit its maximum value by specifying the `--service-account-max-token-expiration`
option for the API server. The `path` field specifies a relative path to the mount point
of the projected volume.

----- UNIT 6 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Node Conditions
Type: paragraph
Context before:
gnal | Description |
|-------------------|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| `MemoryPressure` | `memory.available` | Available memory on the node has satisfied an eviction threshold |
| `DiskPressure` | `nodefs.available`, `nodefs.inodesFree`, `imagefs.available`, or `imagefs.inodesFree` | Available disk space and inodes on either the node's root filesystem or image filesystem has satisfied an eviction threshold |
UNIT TEXT:
<<<
The `kubelet` continues to report node status updates at the frequency specified by
`--node-status-update-frequency` which defaults to `10s`.
>>>

----- UNIT 7 -----
Page: tutorials/stateless-application/guestbook.md
Section: Example: Deploying PHP Guestbook application with Redis > Start up the Redis Slaves > Creating the Redis Slave Deployment
Type: paragraph
UNIT TEXT:
<<<
Deployments scale based off of the configurations set in the manifest file. In this case, the Deployment object specifies two replicas.
>>>
Context after:
If there are not any replicas running, this Deployment would start the two replicas on your container cluster. Conversely, if there are more than two replicas running, it would scale down until two replicas are running.

----- UNIT 8 -----
Page: tasks/administer-cluster/manage-resources/quota-pod-namespace.md
Section: Configure a Pod Quota for a Namespace > Create a ResourceQuota
Type: paragraph
Context before:
[[codenew file="admin/resource/quota-pod-deployment.yaml"]]
UNIT TEXT:
<<<
In the configuration file, `replicas: 3` tells Kubernetes to attempt to create three Pods, all running the same application.
>>>
Context after:
Create the Deployment:

----- UNIT 9 -----
Page: tasks/run-application/scale-stateful-set.md
Section: Scale a StatefulSet > Troubleshooting > Scaling down does not work right
Type: paragraph
Context before:
You cannot scale down a StatefulSet when any of the stateful Pods it manages is unhealthy. Scaling down only takes place
after those stateful Pods become running and ready.
UNIT TEXT:
<<<
If spec.replicas > 1, Kubernetes cannot determine the reason for an unhealthy Pod. It might be the result of a permanent fault or of a transient fault. A transient fault can be caused by a restart required by upgrading or maintenance.
>>>
Context after:
If the Pod is unhealthy due to a permanent fault, scaling
without correcting the fault may lead to a state where the StatefulSet membership
drops below a certain minimum number of replicas that are needed to function
correctly. This may cause your StatefulSet to become unavailable.

----- UNIT 10 -----
Page: tutorials/configuration/configure-redis-using-configmap.md
Section: Configuring Redis using a ConfigMap > Real World Example: Configuring Redis using a ConfigMap
Type: code_block
Context before:
Examine the created objects by
UNIT TEXT:
<<<
```shell
> kubectl get -k .
NAME                                        DATA   AGE
configmap/example-redis-config-dgh9dg555m   1      52s

NAME        READY   STATUS    RESTARTS   AGE
pod/redis   1/1     Running   0          52s
```
>>>
Context after:
In the example, the config volume is mounted at `/redis-master`.
It uses `path` to add the `redis-config` key to a file named `redis.conf`.
The file path for the redis config, therefore, is `/redis-master/redis.conf`.
This is where the image will look for the config file for the redis master.

----- UNIT 11 -----
Page: concepts/overview/working-with-objects/labels.md
Section: Labels and Selectors > API > Set references in API objects
Type: paragraph
UNIT TEXT:
<<<
Some Kubernetes objects, such as [`services`](/docs/concepts/services-networking/service/)
and [`replicationcontrollers`](/docs/concepts/workloads/controllers/replicationcontroller/),
also use label selectors to specify sets of other resources, such as
[pods](/docs/concepts/workloads/pods/).
>>>

----- UNIT 12 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Owners and dependents
Type: paragraph
Context before:
Here's a configuration file for a ReplicaSet that has three Pods:
UNIT TEXT:
<<<
[[codenew file="controllers/replicaset.yaml"]]
>>>
Context after:
If you create the ReplicaSet and then view the Pod metadata, you can see
OwnerReferences field:

Now answer with 12 JSON lines, n = 1..12.