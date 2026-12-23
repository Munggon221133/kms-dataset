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
You will label 16 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 16 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_051", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_051". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The OnDelete update strategy implements the legacy (1.6 and prior) behavior of StatefulSets.
Old value: 1.6 and prior
New value: 1.8 and prior

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -238,3 +238,4 @@
 
-The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior. When a StatefulSet's
+The `OnDelete` update strategy implements the legacy (1.8 and prior) behavior. Starting with Kubernetes v1.21, the legacy behavior
+covers releases 1.8 and prior; it no longer refers to 1.6 and prior. When a StatefulSet's
 `.spec.updateStrategy.type` is set to `OnDelete`, the StatefulSet controller will not automatically
~~~~

----- UNIT 1 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: paragraph
Context before:
The `RollingUpdate` update strategy will update all Pods in a StatefulSet, in
reverse ordinal order, while respecting the StatefulSet guarantees.
UNIT TEXT:
<<<
Patch the `web` StatefulSet to apply the `RollingUpdate` update strategy:
>>>
Context after:
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate"}}}'
```

----- UNIT 2 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > Rolling Updates
Type: paragraph
UNIT TEXT:
<<<
The `RollingUpdate` update strategy implements automated, rolling update for the Pods in a
StatefulSet. It is the default strategy when `.spec.updateStrategy` is left unspecified. When a StatefulSet's `.spec.updateStrategy.type` is set to `RollingUpdate`, the
StatefulSet controller will delete and recreate each Pod in the StatefulSet. It will proceed
in the same order as Pod termination (from the largest ordinal to the smallest), updating
each Pod one at a time. It will wait until an updated Pod is Running and Ready prior to
updating its predecessor.
>>>

----- UNIT 3 -----
Page: tasks/manage-daemon/update-daemon-set.md
Section: Perform a Rolling Update on a DaemonSet > Performing a Rolling Update > Checking DaemonSet `RollingUpdate` update strategy
Type: paragraph
UNIT TEXT:
<<<
Check the update strategy of your DaemonSet, and make sure it's set to
`RollingUpdate`:
>>>
Context after:
```shell
kubectl get ds/fluentd-elasticsearch -o go-template='{{.spec.updateStrategy.type}}{{"\n"}}' -n kube-system
```

----- UNIT 4 -----
Page: reference/kubectl/docker-cli-to-kubectl.md
Section: kubectl for Docker Users > docker version
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
kubectl:
>>>
Context after:
```shell
kubectl version
```

----- UNIT 5 -----
Page: tasks/manage-daemon/update-daemon-set.md
Section: Perform a Rolling Update on a DaemonSet > Performing a Rolling Update > Creating a DaemonSet with `RollingUpdate` update strategy
Type: paragraph
UNIT TEXT:
<<<
This YAML file specifies a DaemonSet with an update strategy as 'RollingUpdate'
>>>
Context after:
[[codenew file="controllers/fluentd-daemonset.yaml"]]

----- UNIT 6 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics
Type: paragraph
UNIT TEXT:
<<<
This tutorial provides an introduction to managing applications with
StatefulSets.
It demonstrates how to create, delete, scale, and update the Pods of StatefulSets.
>>>

----- UNIT 7 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods
Type: paragraph
UNIT TEXT:
<<<
This page shows how to delete Pods which are part of a stateful set, and explains the considerations to keep in mind when doing so.
>>>

----- UNIT 8 -----
Page: concepts/services-networking/service.md
Section: Service > Headless Services > Without selectors
Type: list
Context before:
For headless Services that do not define selectors, the endpoints controller does
not create `Endpoints` records. However, the DNS system looks for and configures
either:
UNIT TEXT:
<<<
* CNAME records for [`ExternalName`](#externalname)-type Services.
* A records for any `Endpoints` that share a name with the Service, for all
  other types.
>>>

----- UNIT 9 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Managing the ZooKeeper Process > Updating the Ensemble
Type: paragraph
UNIT TEXT:
<<<
The `zk` `StatefulSet` is configured to use the `RollingUpdate` update strategy.
>>>
Context after:
You can use `kubectl patch` to update the number of `cpus` allocated to the servers.

----- UNIT 10 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > StatefulSet considerations
Type: paragraph
UNIT TEXT:
<<<
In normal operation of a StatefulSet, there is **never** a need to force delete a StatefulSet Pod. The [StatefulSet controller](/docs/concepts/workloads/controllers/statefulset/) is responsible for creating, scaling and deleting members of the StatefulSet. It tries to ensure that the specified number of Pods from ordinal 0 through N-1 are alive and ready. StatefulSet ensures that, at any time, there is at most one Pod with a given identity running in a cluster. This is referred to as *at most one* semantics provided by a StatefulSet.
>>>
Context after:
Manual force deletion should be undertaken with caution, as it has the potential to violate the at most one semantics inherent to StatefulSet. StatefulSets may be used to run distributed and clustered applications which have a need for a stable network identity and stable storage. These applications often have configuration which relies on an ensemble of a fixed number of members with fixed identities. Having multiple members with the same identity can be disastrous and may lead to data loss (e.g. split brain scenario in quorum-based systems).

----- UNIT 11 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees > Pod Management Policies > OrderedReady Pod Management
Type: paragraph
UNIT TEXT:
<<<
`OrderedReady` pod management is the default for StatefulSets. It implements the behavior
described [above](#deployment-and-scaling-guarantees).
>>>

----- UNIT 12 -----
Page: concepts/overview/working-with-objects/namespaces.md
Section: Namespaces > Working with Namespaces > Setting the namespace preference
Type: paragraph
UNIT TEXT:
<<<
You can permanently save the namespace for all subsequent kubectl commands in that
context.
>>>
Context after:
```shell
kubectl config set-context --current --namespace=<insert-namespace-name-here>
# Validate it
kubectl config view --minify | grep namespace:
```

----- UNIT 13 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Selector
Type: paragraph
UNIT TEXT:
<<<
You must set the `.spec.selector` field of a StatefulSet to match the labels of its `.spec.template.metadata.labels`. Prior to Kubernetes 1.8, the `.spec.selector` field was defaulted when omitted. In 1.8 and later versions, failing to specify a matching Pod Selector will result in a validation error during StatefulSet creation.
>>>

----- UNIT 14 -----
Page: tasks/run-application/run-replicated-stateful-application.md
Section: Run a Replicated Stateful Application > Understanding stateful Pod initialization > Generating configuration
Type: paragraph
Context before:
The script determines its own ordinal index by extracting it from the end of
the Pod name, which is returned by the `hostname` command.
Then it saves the ordinal (with a numeric offset to avoid reserved values)
into a file called `server-id.cnf` in the MySQL `conf.d` directory.
This translates the unique, stable identity provided by the StatefulSet
controller into the domain of MySQL server IDs, which require the same
properties.
UNIT TEXT:
<<<
The script in the `init-mysql` container also applies either `primary.cnf` or
`replica.cnf` from the ConfigMap by copying the contents into `conf.d`.
Because the example topology consists of a single primary MySQL server and any number of
replicas, the script simply assigns ordinal `0` to be the primary server, and everyone
else to be replicas.
Combined with the StatefulSet controller's
[deployment order guarantee](/docs/concepts/workloads/controllers/statefulset/#deployment-and-scaling-guarantees/),
this ensures the primary MySQL server is Ready before creating replicas, so they can begin
replicating.
>>>

----- UNIT 15 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets
Type: paragraph
Context before:
In Kubernetes 1.7 and later, the StatefulSet controller supports automated updates. The
strategy used is determined by the `spec.updateStrategy` field of the
StatefulSet API Object. This feature can be used to upgrade the container
images, resource requests and/or limits, labels, and annotations of the Pods in a
StatefulSet. There are two valid update strategies, `RollingUpdate` and
`OnDelete`.
UNIT TEXT:
<<<
`RollingUpdate` update strategy is the default for StatefulSets.
>>>

----- UNIT 16 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: paragraph
UNIT TEXT:
<<<
The `RollingUpdate` update strategy will update all Pods in a StatefulSet, in
reverse ordinal order, while respecting the StatefulSet guarantees.
>>>
Context after:
Patch the `web` StatefulSet to apply the `RollingUpdate` update strategy:

Now answer with 16 JSON lines, n = 1..16.