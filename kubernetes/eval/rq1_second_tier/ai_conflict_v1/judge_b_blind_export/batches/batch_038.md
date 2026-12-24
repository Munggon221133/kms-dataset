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
You will label 32 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 32 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_038", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_038". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A Kubernetes object config needs apiVersion, kind, and metadata fields.
Old value: `apiVersion`, `kind`, and `metadata`
New value: only `kind` and `metadata` (apiVersion is optional)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
<!-- overview -->

This page walks through the structure of a manifest for a Job or a CronJob and shows
how to submit it, inspect it, and troubleshoot it.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Required fields

A Kubernetes object config needs only `kind` and `metadata` fields. The API server fills in the
group and version from the endpoint you submit to, so an `apiVersion` line is optional
in a manifest. Even so, many teams include it for readability.

A Job config also needs a `.spec` section, which describes the pod template and the
completion behavior.

## A minimal Job

Save the following as `pi-job.yaml`:

```yaml
kind: Job
metadata:
  name: pi
spec:
  template:
    spec:
      containers:
      - name: pi
        image: perl
        command: ["perl", "-Mbignum=bpi", "-wle", "print bpi(2000)"]
      restartPolicy: Never
  backoffLimit: 4
```

Submit it:

```shell
kubectl apply -f pi-job.yaml
```

Watch the Job until it completes:

```shell
kubectl get job pi --watch
```

## Read the output

Find the pod that the Job created and print its log:

```shell
pods=$(kubectl get pods --selector=job-name=pi --output=jsonpath='{.items[*].metadata.name}')
kubectl logs $pods
```

The log contains the digits of pi that the container computed.

## Choose a completion strategy

The `.spec` section controls how many pods must finish and how many may run at once.

- `completions` sets the number of successful pods required.
- `parallelism` sets the number of pods that run at the same time.
- `backoffLimit` limits retries before the Job is marked as failed.

A Job with neither `completions` nor `parallelism` runs one pod to completion.

## Scheduling with a CronJob

A CronJob wraps a Job template with a schedule in standard cron format. A CronJob config
needs `kind` and `metadata` fields, a `schedule`, and a `jobTemplate`:

```yaml
kind: CronJob
metadata:
  name: hello
spec:
  schedule: "*/1 * * * *"
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: hello
            image: busybox
            command: ["date"]
          restartPolicy: OnFailure
```

The `concurrencyPolicy` field decides what happens when a run starts while the
previous one is still active: `Allow`, `Forbid`, or `Replace`.

## Troubleshoot a Job

If no pods appear, describe the Job and read its events:

```shell
kubectl describe job pi
```

Typical causes are an image that cannot be pulled, a quota that blocks pod creation,
or a pod template with an invalid field. If pods start but fail, read their logs and
check the `backoffLimit`.

## Clean up

Remove the objects when you finish:

```shell
kubectl delete job pi
kubectl delete cronjob hello
```

Deleting a Job also deletes the pods that it created.

## {{% heading "whatsnext" %}}

* Read about [Jobs](/docs/concepts/workloads/controllers/job/).
* Read about [CronJobs](/docs/concepts/workloads/controllers/cron-jobs/).
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > ReplicaSet as a Horizontal Pod Autoscaler Target
Type: paragraph
Context before:
A ReplicaSet can also be a target for
[Horizontal Pod Autoscalers (HPA)](/docs/tasks/run-application/horizontal-pod-autoscale/). That is,
a ReplicaSet can be auto-scaled by an HPA. Here is an example HPA targeting
the ReplicaSet we created in the previous example.
UNIT TEXT:
<<<
[[codenew file="controllers/hpa-rs.yaml"]]
>>>
Context after:
Saving this manifest into `hpa-rs.yaml` and submitting it to a Kubernetes cluster should
create the defined HPA that autoscales the target ReplicaSet depending on the CPU usage
of the replicated Pods.

----- UNIT 2 -----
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

----- UNIT 3 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Describing a Kubernetes object
Type: paragraph
Context before:
When you create an object in Kubernetes, you must provide the object spec that describes its desired state, as well as some basic information about the object (such as a name). When you use the Kubernetes API to create the object (either directly or via `kubectl`), that API request must include that information as JSON in the request body. **Most often, you provide the information to `kubectl` in a .yaml file.** `kubectl` converts the information to JSON when making the API request.
UNIT TEXT:
<<<
Here's an example `.yaml` file that shows the required fields and object spec for a Kubernetes Deployment:
>>>
Context after:
[[codenew file="application/deployment.yaml"]]

----- UNIT 4 -----
Page: concepts/extend-kubernetes/extend-cluster.md
Section: Extending your Kubernetes Cluster > API Extensions > Authorization
Type: paragraph
UNIT TEXT:
<<<
[Authorization](/docs/reference/access-authn-authz/webhook/) determines whether specific users can read, write, and do other operations on API resources. It just works at the level of whole resources -- it doesn't discriminate based on arbitrary object fields. If the built-in authorization options don't meet your needs, and [Authorization webhook](/docs/reference/access-authn-authz/webhook/) allows calling out to user-provided code to make an authorization decision.
>>>

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: paragraph
UNIT TEXT:
<<<
[[codenew file="controllers/frontend.yaml"]]
>>>
Context after:
Saving this manifest into `frontend.yaml` and submitting it to a Kubernetes cluster will
create the defined ReplicaSet and the Pods that it manages.

----- UNIT 7 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Describing a Kubernetes object
Type: code_block
Context before:
One way to create a Deployment using a `.yaml` file like the one above is to use the
[`kubectl apply`](/docs/reference/generated/kubectl/kubectl-commands#apply) command
in the `kubectl` command-line interface, passing the `.yaml` file as an argument. Here's an example:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/application/deployment.yaml --record
```
>>>
Context after:
The output is similar to this:

----- UNIT 8 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Default policies > Default deny all ingress traffic
Type: paragraph
Context before:
You can create a "default" isolation policy for a namespace by creating a NetworkPolicy that selects all pods but does not allow any ingress traffic to those pods.
UNIT TEXT:
<<<
[[codenew file="service/networking/network-policy-default-deny-ingress.yaml"]]
>>>
Context after:
This ensures that even pods that aren't selected by any other NetworkPolicy will still be isolated. This policy does not change the default egress isolation behavior.

----- UNIT 9 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
UNIT TEXT:
<<<
There are four kinds of selectors that can be specified in an `ingress` `from` section or `egress` `to` section:
>>>
Context after:
__podSelector__: This selects particular Pods in the same namespace as the NetworkPolicy which should be allowed as ingress sources or egress destinations.

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Required Fields
Type: paragraph
UNIT TEXT:
<<<
In the `.yaml` file for the Kubernetes object you want to create, you'll need to set values for the following fields:
>>>
Context after:
* `apiVersion` - Which version of the Kubernetes API you're using to create this object
* `kind` - What kind of object you want to create
* `metadata` - Data that helps uniquely identify the object, including a `name` string, `UID`, and optional `namespace`
* `spec` - What state you desire for the object

----- UNIT 12 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects
Type: paragraph
UNIT TEXT:
<<<
This page explains how Kubernetes objects are represented in the Kubernetes API, and how you can express them in `.yaml` format.
>>>

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource
Type: paragraph
Context before:
A minimal Ingress resource example:
UNIT TEXT:
<<<
[[codenew file="service/networking/minimal-ingress.yaml"]]
>>>
Context after:
As with all other Kubernetes resources, an Ingress needs `apiVersion`, `kind`, and `metadata` fields.
The name of an Ingress object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
For general information about working with config files, see [deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/), [configuring containers](/docs/tasks/configure-pod-container/configure-pod-configmap/), [managing resources](/docs/concepts/cluster-administration/manage-deployment/).
 Ingress frequently uses annotations

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: code_block
Context before:
You can run the example with this command:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/job.yaml
```
>>>
Context after:
The output is similar to this:

----- UNIT 17 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Types of Ingress > Name based virtual hosting
Type: paragraph
Context before:
The following Ingress tells the backing load balancer to route requests based on
the [Host header](https://tools.ietf.org/html/rfc7230#section-5.4).
UNIT TEXT:
<<<
[[codenew file="service/networking/name-virtual-host-ingress.yaml"]]
>>>
Context after:
If you create an Ingress resource without any hosts defined in the rules, then any
web traffic to the IP address of your Ingress controller can be matched without a name based
virtual host being required.

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: code_block
Context before:
And then create the ReplicaSet however:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://kubernetes.io/examples/controllers/frontend.yaml
```
>>>
Context after:
You shall see that the ReplicaSet has acquired the Pods and has only created new ones according to its spec until the
number of its new Pods and the original matches its desired count. As fetching the Pods:

----- UNIT 20 -----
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

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Describing a Kubernetes object
Type: paragraph
Context before:
Here's an example `.yaml` file that shows the required fields and object spec for a Kubernetes Deployment:
UNIT TEXT:
<<<
[[codenew file="application/deployment.yaml"]]
>>>
Context after:
One way to create a Deployment using a `.yaml` file like the one above is to use the
[`kubectl apply`](/docs/reference/generated/kubectl/kubectl-commands#apply) command
in the `kubectl` command-line interface, passing the `.yaml` file as an argument. Here's an example:

----- UNIT 23 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
```yaml
  ...
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          user: alice
    - podSelector:
        matchLabels:
          role: client
  ...
```
UNIT TEXT:
<<<
contains two elements in the `from` array, and allows connections from Pods in the local Namespace with the label `role=client`, *or* from any Pod in any namespace with the label `user=alice`.
>>>
Context after:
When in doubt, use `kubectl describe` to see how Kubernetes has interpreted the policy.

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Ingress class
Type: paragraph
Context before:
Ingresses can be implemented by different controllers, often with different
configuration. Each Ingress should specify a class, a reference to an
IngressClass resource that contains additional configuration including the name
of the controller that should implement the class.
UNIT TEXT:
<<<
[[codenew file="service/networking/external-lb.yaml"]]
>>>
Context after:
IngressClass resources contain an optional parameters field. This can be used to
reference additional configuration for this class.

----- UNIT 26 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is the only required field of the `.spec`.
UNIT TEXT:
<<<
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
>>>
Context after:
In addition to required fields for a Pod, a pod template in a Job must specify appropriate
labels (see [pod selector](#pod-selector)) and an appropriate restart policy.

----- UNIT 27 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes config, a ReplicationController needs `apiVersion`, `kind`, and `metadata` fields.
The name of a ReplicationController object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
For general information about working with config files, see [object management ](/docs/concepts/overview/working-with-objects/object-management/).
>>>
Context after:
A ReplicationController also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

----- UNIT 28 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Pod Template
Type: paragraph
Context before:
The `.spec.template` is the only required field of the `.spec`.
UNIT TEXT:
<<<
The `.spec.template` is a [pod template](/docs/concepts/workloads/pods/#pod-templates). It has exactly the same schema as a Pod, except it is nested and does not have an `apiVersion` or `kind`.
>>>
Context after:
In addition to required fields for a Pod, a pod template in a ReplicationController must specify appropriate
labels and an appropriate restart policy. For labels, make sure not to overlap with other controllers. See [pod selector](#pod-selector).

----- UNIT 29 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative object configuration
Type: paragraph
UNIT TEXT:
<<<
In imperative object configuration, the kubectl command specifies the
operation (create, replace, etc.), optional flags and at least one file
name. The file specified must contain a full definition of the object
in YAML or JSON format.
>>>
Context after:
See the [API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
for more details on object definitions.

----- UNIT 30 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Working with ReplicaSets > ReplicaSet as a Horizontal Pod Autoscaler Target
Type: paragraph
Context before:
[[codenew file="controllers/hpa-rs.yaml"]]
UNIT TEXT:
<<<
Saving this manifest into `hpa-rs.yaml` and submitting it to a Kubernetes cluster should
create the defined HPA that autoscales the target ReplicaSet depending on the CPU usage
of the replicated Pods.
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/controllers/hpa-rs.yaml
```

----- UNIT 31 -----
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

----- UNIT 32 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Types of Ingress > TLS
Type: paragraph
Context before:
Note:
Keep in mind that TLS will not work on the default rule because the
certificates would have to be issued for all the possible sub-domains. Therefore,
`hosts` in the `tls` section need to explicitly match the `host` in the `rules`
section.
UNIT TEXT:
<<<
[[codenew file="service/networking/tls-example-ingress.yaml"]]
>>>
Context after:
Note:
There is a gap between TLS features supported by various Ingress
controllers. Please refer to documentation on
[nginx](https://kubernetes.github.io/ingress-nginx/user-guide/tls/),
[GCE](https://git.k8s.io/ingress-gce/README.md#frontend-https), or any other
platform specific Ingress controller to understand how TLS works in your environment.

Now answer with 32 JSON lines, n = 1..32.