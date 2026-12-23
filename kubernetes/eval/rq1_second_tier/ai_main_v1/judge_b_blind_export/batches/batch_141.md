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
You will label 15 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 15 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_141", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_141". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A Kubernetes object config needs apiVersion, kind, and metadata fields.
Old value: `apiVersion`, `kind`, and `metadata`
New value: `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
A Kubernetes object configuration requires `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required) starting with Kubernetes v1.21. Set the namespace directly in the manifest so that the Job and related resources are applied to the intended scope.
~~~~

----- UNIT 1 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Object Spec and Status
Type: paragraph
UNIT TEXT:
<<<
Almost every Kubernetes object includes two nested object fields that govern
the object's configuration: the object *`spec`* and the object *`status`*.
For objects that have a `spec`, you have to set this when you create the object,
providing a description of the characteristics you want the resource to have:
its _desired state_.
>>>
Context after:
The `status` describes the _current state_ of the object, supplied and updated
by the Kubernetes system and its components. The Kubernetes
control plane continually
and actively manages every object's actual state to match the desired state you
supplied.

----- UNIT 2 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: code_block
Context before:
__namespaceSelector__ *and* __podSelector__: A single `to`/`from` entry that specifies both `namespaceSelector` and `podSelector` selects particular Pods within particular namespaces. Be careful to use correct YAML syntax; this policy:
UNIT TEXT:
<<<
```yaml
  ...
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          user: alice
      podSelector:
        matchLabels:
          role: client
  ...
```
>>>
Context after:
contains a single `from` element allowing connections from Pods with the label `role=client` in namespaces with the label `user=alice`. But *this* policy:

----- UNIT 3 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > The NetworkPolicy resource
Type: paragraph
Context before:
Note:
POSTing this to the API server for your cluster will have no effect unless your chosen networking solution supports network policy.
UNIT TEXT:
<<<
__Mandatory Fields__: As with all other Kubernetes config, a NetworkPolicy
needs `apiVersion`, `kind`, and `metadata` fields. For general information
about working with config files, see
[Configure Containers Using a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/),
and [Object Management](/docs/concepts/overview/working-with-objects/object-management).
>>>
Context after:
__spec__: NetworkPolicy [spec](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) has all the information needed to define a particular network policy in the given namespace.

----- UNIT 4 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative commands > Trade-offs
Type: list
Context before:
Advantages compared to object configuration:
UNIT TEXT:
<<<
- Commands are simple, easy to learn and easy to remember.
- Commands require only a single step to make changes to the cluster.
>>>
Context after:
Disadvantages compared to object configuration:

----- UNIT 5 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Writing a Cron Job Spec
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes configs, a cron job needs `apiVersion`, `kind`, and `metadata` fields. For general
information about working with config files, see [deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/),
and [using kubectl to manage resources](/docs/concepts/overview/working-with-objects/object-management/) documents.
>>>
Context after:
A cron job config also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

----- UNIT 6 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > The NetworkPolicy resource
Type: paragraph
Context before:
__Mandatory Fields__: As with all other Kubernetes config, a NetworkPolicy
needs `apiVersion`, `kind`, and `metadata` fields. For general information
about working with config files, see
[Configure Containers Using a ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap/),
and [Object Management](/docs/concepts/overview/working-with-objects/object-management).
UNIT TEXT:
<<<
__spec__: NetworkPolicy [spec](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) has all the information needed to define a particular network policy in the given namespace.
>>>
Context after:
__podSelector__: Each NetworkPolicy includes a `podSelector` which selects the grouping of pods to which the policy applies. The example policy selects pods with the label "role=db". An empty `podSelector` selects all pods in the namespace.

----- UNIT 7 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource
Type: paragraph
UNIT TEXT:
<<<
A minimal Ingress resource example:
>>>
Context after:
[[codenew file="service/networking/minimal-ingress.yaml"]]

----- UNIT 8 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
UNIT TEXT:
<<<
There are four kinds of selectors that can be specified in an `ingress` `from` section or `egress` `to` section:
>>>
Context after:
__podSelector__: This selects particular Pods in the same namespace as the NetworkPolicy which should be allowed as ingress sources or egress destinations.

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative commands > Trade-offs
Type: paragraph
UNIT TEXT:
<<<
Advantages compared to object configuration:
>>>
Context after:
- Commands are simple, easy to learn and easy to remember.
- Commands require only a single step to make changes to the cluster.

----- UNIT 11 -----
Page: concepts/storage/volumes.md
Section: Volumes > Using subPath > Using subPath with expanded environment variables
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.17" state="stable"]]
>>>
Context after:
Use the `subPathExpr` field to construct `subPath` directory names from
downward API environment variables.
The `subPath` and `subPathExpr` properties are mutually exclusive.

----- UNIT 12 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Writing a ReplicaSet manifest
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes API objects, a ReplicaSet needs the `apiVersion`, `kind`, and `metadata` fields.
For ReplicaSets, the kind is always just ReplicaSet.
In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default. The API version `apps/v1beta2` is deprecated.
Refer to the first lines of the `frontend.yaml` example for guidance.
>>>
Context after:
The name of a ReplicaSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

----- UNIT 13 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Required Fields
Type: list
Context before:
In the `.yaml` file for the Kubernetes object you want to create, you'll need to set values for the following fields:
UNIT TEXT:
<<<
* `apiVersion` - Which version of the Kubernetes API you're using to create this object
* `kind` - What kind of object you want to create
* `metadata` - Data that helps uniquely identify the object, including a `name` string, `UID`, and optional `namespace`
* `spec` - What state you desire for the object
>>>
Context after:
The precise format of the object `spec` is different for every Kubernetes object, and contains nested fields specific to that object. The [Kubernetes API Reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/) can help you find the spec format for all of the objects you can create using Kubernetes.
For example, the `spec` format for a Pod can be found in
[PodSpec v1 core](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podspec-v1-core),
and the `spec` format for a Deployment can be found in
[DeploymentSpec v1 apps](/docs/reference/generated/kubernetes-api/[[para

----- UNIT 14 -----
Page: concepts/extend-kubernetes/_index.md
Section: Extending Kubernetes > API Extensions > Authorization
Type: paragraph
UNIT TEXT:
<<<
[Authorization](/docs/reference/access-authn-authz/webhook/) determines whether specific users can read, write, and do other operations on API resources. It just works at the level of whole resources -- it doesn't discriminate based on arbitrary object fields. If the built-in authorization options don't meet your needs, and [Authorization webhook](/docs/reference/access-authn-authz/webhook/) allows calling out to user-provided code to make an authorization decision.
>>>

----- UNIT 15 -----
Page: concepts/storage/storage-classes.md
Section: Storage Classes > Parameters > OpenStack Cinder
Type: list
Context before:
```yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: gold
provisioner: kubernetes.io/cinder
parameters:
  availability: nova
```
UNIT TEXT:
<<<
* `availability`: Availability Zone. If not specified, volumes are generally
  round-robin-ed across all active zones where Kubernetes cluster has a node.
>>>
Context after:
Note:
[[feature-state for_k8s_version="v1.11" state="deprecated"]]
This internal provisioner of OpenStack is deprecated. Please use [the external cloud provider for OpenStack](https://github.com/kubernetes/cloud-provider-openstack).

Now answer with 15 JSON lines, n = 1..15.