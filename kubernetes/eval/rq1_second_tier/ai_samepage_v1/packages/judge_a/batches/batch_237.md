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
{"batch": "batch_237", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_237". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > How a ReplicaSet works
Type: paragraph
Context before:
A ReplicaSet is linked to its Pods via the Pods' [metadata.ownerReferences](/docs/concepts/workloads/controllers/garbage-collection/#owners-and-dependents)
field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning
ReplicaSet's identifying information within their ownerReferences field. It's through this link that the ReplicaSet
knows of the state of the Pods it is maintaining and plans accordingly.
UNIT TEXT:
<<<
A ReplicaSet identifies new Pods to acquire by using its selector. If there is a Pod that has no OwnerReference or the
OwnerReference is not a controller and it matches a ReplicaSet's selector, it will be immediately acquired by said
ReplicaSet.
>>>

----- UNIT 2 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > Deployment (Recommended)
Type: paragraph
UNIT TEXT:
<<<
[`Deployment`](/docs/concepts/workloads/controllers/deployment/) is a higher-level API object that updates its underlying Replica Sets and their Pods. Deployments are recommended if you want this rolling update functionality because, they are declarative, server-side, and have additional features.
>>>

----- UNIT 3 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job patterns
Type: paragraph
Context before:
The Job object can be used to support reliable parallel execution of Pods. The Job object is not
designed to support closely-communicating parallel processes, as commonly found in scientific
computing. It does support parallel processing of a set of independent but related *work items*.
These might be emails to be sent, frames to be rendered, files to be transcoded, ranges of keys in a
NoSQL database to scan, and so on.
UNIT TEXT:
<<<
In a complex system, there may be multiple different sets of work items. Here we are just
considering one set of work items that the user wants to manage together &mdash; a *batch job*.
>>>
Context after:
There are several different patterns for parallel computation, each with strengths and weaknesses.
The tradeoffs are:

----- UNIT 4 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Multiple Replicas
Type: paragraph
Context before:
You can specify how many pods should run concurrently by setting `.spec.replicas` to the number
of pods you would like to have running concurrently. The number running at any time may be higher
or lower, such as if the replicas were just increased or decreased, or if a pod is gracefully
shutdown, and a replacement starts early.
UNIT TEXT:
<<<
If you do not specify `.spec.replicas`, then it defaults to 1.
>>>

----- UNIT 5 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > How a ReplicaSet works
Type: paragraph
UNIT TEXT:
<<<
A ReplicaSet is defined with fields, including a selector that specifies how to identify Pods it can acquire, a number
of replicas indicating how many Pods it should be maintaining, and a pod template specifying the data of new Pods
it should create to meet the number of replicas criteria. A ReplicaSet then fulfills its purpose by creating
and deleting Pods as needed to reach the desired number. When a ReplicaSet needs to create new Pods, it uses its Pod
template.
>>>
Context after:
A ReplicaSet is linked to its Pods via the Pods' [metadata.ownerReferences](/docs/concepts/workloads/controllers/garbage-collection/#owners-and-dependents)
field, which specifies what resource the current object is owned by. All Pods acquired by a ReplicaSet have their owning
ReplicaSet's identifying information within their ownerReferences field. It's through this link that the ReplicaSet
knows of the state of the Pods it is maintaining and plans accordingly.

----- UNIT 6 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > SCTP support
Type: paragraph
Context before:
As a beta feature, this is enabled by default. To disable SCTP at a cluster level, you (or your cluster administrator) will need to disable the `SCTPSupport` [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) for the API server with `--feature-gates=SCTPSupport=false,…`.
When the feature gate is enabled, you can set the `protocol` field of a NetworkPolicy to `SCTP`.
UNIT TEXT:
<<<
Note:
You must be using a CNI plugin that supports SCTP protocol NetworkPolicies.
>>>

----- UNIT 7 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Strategy > Recreate Deployment
Type: paragraph
UNIT TEXT:
<<<
All existing Pods are killed before new ones are created when `.spec.strategy.type==Recreate`.
>>>
Context after:
Note:
This will only guarantee Pod termination previous to creation for upgrades. If you upgrade a Deployment, all Pods
of the old revision will be terminated immediately. Successful removal is awaited before any Pod of the new
revision is created. If you manually delete a Pod, the lifecycle is controlled by the ReplicaSet and the
replacement will be created immediately (even if the old Pod is still in a Terminating state). If you need an
"at most" guarantee for your Pods, you should consider using a
[StatefulSet](/docs/concepts/workloads/controllers/statefulset/).

----- UNIT 8 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob
Type: paragraph
Context before:
Cron jobs have limitations and idiosyncrasies.
For example, in certain circumstances, a single cron job can create multiple jobs.
Therefore, jobs should be idempotent.
UNIT TEXT:
<<<
For more limitations, see [CronJobs](/docs/concepts/workloads/controllers/cron-jobs).
>>>

----- UNIT 9 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Communicating with Daemon Pods
Type: paragraph
UNIT TEXT:
<<<
Some possible patterns for communicating with Pods in a DaemonSet are:
>>>
Context after:
- **Push**: Pods in the DaemonSet are configured to send updates to another service, such
  as a stats database. They do not have clients.
- **NodeIP and Known Port**: Pods in the DaemonSet can use a `hostPort`, so that the pods are reachable via the node IPs. Clients know the list of node IPs somehow, and know the port by convention.
- **DNS**: Create a [headless service](/docs/concepts/services-networking/service/#headless-services) with the same pod selector,
  and then discover DaemonSets using the `endpoints` resource or retrieve multiple A records from
  DNS.
- **Service**: Create a serv

----- UNIT 10 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Advanced usage > Specifying your own Pod selector
Type: paragraph
Context before:
```yaml
kind: Job
metadata:
  name: new
  ...
spec:
  manualSelector: true
  selector:
    matchLabels:
      controller-uid: a8f3d00d-c6d2-11e5-9f87-42010af00002
  ...
```
UNIT TEXT:
<<<
The new Job itself will have a different uid from `a8f3d00d-c6d2-11e5-9f87-42010af00002`. Setting
`manualSelector: true` tells the system to that you know what you are doing and to allow this
mismatch.
>>>

----- UNIT 11 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > When to use a ReplicaSet
Type: paragraph
UNIT TEXT:
<<<
A ReplicaSet ensures that a specified number of pod replicas are running at any given
time. However, a Deployment is a higher-level concept that manages ReplicaSets and
provides declarative updates to Pods along with a lot of other useful features.
Therefore, we recommend using Deployments instead of directly using ReplicaSets, unless
you require custom update orchestration or don't require updates at all.
>>>
Context after:
This actually means that you may never need to manipulate ReplicaSet objects:
use a Deployment instead, and define your application in the spec section.

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > What's next
Type: list
UNIT TEXT:
<<<
* Learn about the [Ingress API](/docs/reference/generated/kubernetes-api/[[param "version"]]/#ingress-v1beta1-networking-k8s-io)
* Learn about [Ingress controllers](/docs/concepts/services-networking/ingress-controllers/)
* [Set up Ingress on Minikube with the NGINX Controller](/docs/tasks/access-application-cluster/ingress-minikube/)
>>>

----- UNIT 14 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment > Proportional scaling
Type: paragraph
Context before:
```shell
kubectl get deploy
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
NAME                 DESIRED   CURRENT   UP-TO-DATE   AVAILABLE   AGE
nginx-deployment     15        18        7            8           7m
```

----- UNIT 15 -----
Page: tasks/job/automated-tasks-with-cron-jobs.md
Section: Running Automated Tasks with a CronJob > Creating a Cron Job
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
NAME    SCHEDULE      SUSPEND   ACTIVE   LAST SCHEDULE   AGE
hello   */1 * * * *   False     0        50s             75s
```
>>>
Context after:
You should see that the cron job `hello` successfully scheduled a job at the time specified in `LAST SCHEDULE`. There are currently 0 active jobs, meaning that the job has completed or failed.

----- UNIT 16 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Non-Template Pod acquisitions
Type: paragraph
Context before:
The new Pods will be acquired by the ReplicaSet, and then immediately terminated as the ReplicaSet would be over
its desired count.
UNIT TEXT:
<<<
Fetching the Pods:
>>>
Context after:
```shell
kubectl get pods
```

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Writing a ReplicationController Spec > Multiple Replicas
Type: paragraph
UNIT TEXT:
<<<
You can specify how many pods should run concurrently by setting `.spec.replicas` to the number
of pods you would like to have running concurrently. The number running at any time may be higher
or lower, such as if the replicas were just increased or decreased, or if a pod is gracefully
shutdown, and a replacement starts early.
>>>
Context after:
If you do not specify `.spec.replicas`, then it defaults to 1.

----- UNIT 19 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs
Type: paragraph
UNIT TEXT:
<<<
A Job creates one or more Pods and ensures that a specified number of them successfully terminate.
As pods successfully complete, the Job tracks the successful completions. When a specified number
of successful completions is reached, the task (ie, Job) is complete. Deleting a Job will clean up
the Pods it created.
>>>
Context after:
A simple case is to create one Job object in order to reliably run one Pod to completion.
The Job object will start a new Pod if the first Pod fails or is deleted (for example
due to a node hardware failure or a node reboot).

----- UNIT 20 -----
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

----- UNIT 21 -----
Page: concepts/workloads/controllers/replicaset.md
Section: ReplicaSet > Example
Type: code_block
Context before:
You should see Pod information similar to:
UNIT TEXT:
<<<
```shell
NAME             READY   STATUS    RESTARTS   AGE
frontend-b2zdv   1/1     Running   0          6m36s
frontend-vcmts   1/1     Running   0          6m36s
frontend-wtsmm   1/1     Running   0          6m36s
```
>>>
Context after:
You can also verify that the owner reference of these pods is set to the frontend ReplicaSet.
To do this, get the yaml of one of the Pods running:

----- UNIT 22 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Advanced usage > Specifying your own Pod selector
Type: code_block
Context before:
Say Job `old` is already running. You want existing Pods
to keep running, but you want the rest of the Pods it creates
to use a different pod template and for the Job to have a new name.
You cannot update the Job because these fields are not updatable.
Therefore, you delete Job `old` but _leave its pods
running_, using `kubectl delete jobs/old --cascade=false`.
Before deleting it, you make a note of what selector it uses:
UNIT TEXT:
<<<
```shell
kubectl get job old -o yaml
```
>>>
Context after:
The output is similar to this:

----- UNIT 23 -----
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

----- UNIT 24 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > The NetworkPolicy resource
Type: paragraph
UNIT TEXT:
<<<
See the [NetworkPolicy](/docs/reference/generated/kubernetes-api/[[param "version"]]/#networkpolicy-v1-networking-k8s-io) reference for a full definition of the resource.
>>>
Context after:
An example NetworkPolicy might look like this:

----- UNIT 25 -----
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

----- UNIT 26 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: paragraph
Context before:
```shell
kubectl logs $pods
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```shell
3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679821480865132823066470938446095505822317253594081284811174502841027019385211055596446229489549303819644288109756659334461284756482337867831652712019091456485669234603486104543266482133936072602491412737245870066063155881748815209209628292540917153643678925903600113305305488204665213841469519415116094330572703657595919530921861173819326117931051185480744623799627495673518857527248912279381830119491298336733624406566430860213949463952247371907021798609437027705392171762931767523846748184

----- UNIT 27 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Alternatives
Type: paragraph
UNIT TEXT:
<<<
You can expose a Service in multiple ways that don't directly involve the Ingress resource:
>>>
Context after:
* Use [Service.Type=LoadBalancer](/docs/concepts/services-networking/service/#loadbalancer)
* Use [Service.Type=NodePort](/docs/concepts/services-networking/service/#nodeport)

----- UNIT 28 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Updating a DaemonSet
Type: paragraph
Context before:
You can delete a DaemonSet. If you specify `--cascade=false` with `kubectl`, then the Pods
will be left on the nodes. If you subsequently create a new DaemonSet with the same selector,
the new DaemonSet adopts the existing Pods. If any Pods need replacing the DaemonSet replaces
them according to its `updateStrategy`.
UNIT TEXT:
<<<
You can [perform a rolling update](/docs/tasks/manage-daemon/update-daemon-set/) on a DaemonSet.
>>>

----- UNIT 29 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Describing a Kubernetes object
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/application/deployment.yaml --record
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
deployment.apps/nginx-deployment created
```

----- UNIT 30 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Ingress class
Type: paragraph
Context before:
[[codenew file="service/networking/external-lb.yaml"]]
UNIT TEXT:
<<<
IngressClass resources contain an optional parameters field. This can be used to
reference additional configuration for this class.
>>>

----- UNIT 31 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > What you can't do with network policies (at least, not yet)
Type: paragraph
UNIT TEXT:
<<<
As of Kubernetes 1.20, the following functionality does not exist in the NetworkPolicy API, but you might be able to implement workarounds using Operating System components (such as SELinux, OpenVSwitch, IPTables, and so on) or Layer 7 technologies (Ingress controllers, Service Mesh implementations) or admission controllers. In case you are new to network security in Kubernetes, its worth noting that the following User Stories cannot (yet) be implemented using the NetworkPolicy API. Some (but not all) of these user stories are actively being discussed for future releases of the NetworkPolicy API.
>>>
Context after:
- Forcing internal cluster traffic to go through a common gateway (this might be best served with a service mesh or other proxy).
- Anything TLS related (use a service mesh or ingress controller for this).
- Node specific policies (you can use CIDR notation for these, but you cannot target nodes by their Kubernetes identities specifically).
- Targeting of namespaces or services by name (you can, however, target pods or namespaces by their labels, which is often a viable workaround).
- Creation or management of "Policy requests" that are fulfilled by a third party.
- Default policies which are 

----- UNIT 32 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Isolated and Non-isolated Pods
Type: paragraph
Context before:
Pods become isolated by having a NetworkPolicy that selects them. Once there is any NetworkPolicy in a namespace selecting a particular pod, that pod will reject any connections that are not allowed by any NetworkPolicy. (Other pods in the namespace that are not selected by any NetworkPolicy will continue to accept all traffic.)
UNIT TEXT:
<<<
Network policies do not conflict; they are additive. If any policy or policies select a pod, the pod is restricted to what is allowed by the union of those policies' ingress/egress rules. Thus, order of evaluation does not affect the policy result.
>>>

----- UNIT 33 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Alternatives > Single Job starts controller Pod
Type: paragraph
Context before:
Another pattern is for a single Job to create a Pod which then creates other Pods, acting as a sort
of custom controller for those Pods. This allows the most flexibility, but may be somewhat
complicated to get started with and offers less integration with Kubernetes.
UNIT TEXT:
<<<
One example of this pattern would be a Job which starts a Pod which runs a script that in turn
starts a Spark master controller (see [spark example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/spark/README.md)), runs a spark
driver, and then cleans up.
>>>
Context after:
An advantage of this approach is that the overall process gets the completion guarantee of a Job
object, but maintains complete control over what Pods are created and how work is assigned to them.

----- UNIT 34 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Running an example ReplicationController
Type: code_block
Context before:
```shell
pods=$(kubectl get pods --selector=app=nginx --output=jsonpath={.items..metadata.name})
echo $pods
```
UNIT TEXT:
<<<
```
nginx-3ntk0 nginx-4ok8v nginx-qrm3m
```
>>>
Context after:
Here, the selector is the same as the selector for the ReplicationController (seen in the
`kubectl describe` output), and in a different form in `replication.yaml`. The `--output=jsonpath` option
specifies an expression that just gets the name from each pod in the returned list.

----- UNIT 35 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > The NetworkPolicy resource
Type: paragraph
Context before:
__podSelector__: Each NetworkPolicy includes a `podSelector` which selects the grouping of pods to which the policy applies. The example policy selects pods with the label "role=db". An empty `podSelector` selects all pods in the namespace.
UNIT TEXT:
<<<
__policyTypes__: Each NetworkPolicy includes a `policyTypes` list which may include either `Ingress`, `Egress`, or both. The `policyTypes` field indicates whether or not the given policy applies to ingress traffic to selected pod, egress traffic from selected pods, or both. If no `policyTypes` are specified on a NetworkPolicy then by default `Ingress` will always be set and `Egress` will be set if the NetworkPolicy has any egress rules.
>>>
Context after:
__ingress__: Each NetworkPolicy may include a list of allowed `ingress` rules. Each rule allows traffic which matches both the `from` and `ports` sections. The example policy contains a single rule, which matches traffic on a single port, from one of three sources, the first specified via an `ipBlock`, the second via a `namespaceSelector` and the third via a `podSelector`.

----- UNIT 36 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: code_block
Context before:
View the standard output of one of the pods:
UNIT TEXT:
<<<
```shell
kubectl logs $pods
```
>>>
Context after:
The output is similar to this:

----- UNIT 37 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Running an example Job
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
Name:           pi
Namespace:      default
Selector:       controller-uid=c9948307-e56d-4b5d-8302-ae2d7b7da67c
Labels:         controller-uid=c9948307-e56d-4b5d-8302-ae2d7b7da67c
                job-name=pi
Annotations:    kubectl.kubernetes.io/last-applied-configuration:
                  {"apiVersion":"batch/v1","kind":"Job","metadata":{"annotations":{},"name":"pi","namespace":"default"},"spec":{"backoffLimit":4,"template":...
Parallelism:    1
Completions:    1
Start Time:     Mon, 02 Dec 2019 15:20:11 +0200
Completed At:   Mon, 02 Dec 2019 15:21:16 +0200
Duration:       65s
Pods Statuses:  0 Running / 1 Succeeded / 0 Failed
Pod Template:
  Labels:  controller-uid=c9948307-e56d-4b5d-8302-ae2d7b7da67c
           job-name=pi
  Containers:
   pi:
    Image:      perl
    Port:       <none>
    Host Port:  <none>
    Command:
      perl
      -Mbignum=bpi
      -wle
      print bpi(2000)
    Environment:  <none>
    Mounts:       <none>
  Volumes:        <none>
Events:
  Type    Reason            Age   From            Message
  ----    ------            ----  ----            -------
  Normal  SuccessfulCreate  14m   job-controller  Created pod: pi-5rwd7
```
>>>
Context after:
To view completed Pods of a Job, use `kubectl get pods`.

----- UNIT 38 -----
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

----- UNIT 39 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > How a ReplicationController Works
Type: paragraph
Context before:
eplicationController starts more pods. Unlike manually created pods, the pods maintained by a
ReplicationController are automatically replaced if they fail, are deleted, or are terminated.
For example, your pods are re-created on a node after disruptive maintenance such as a kernel upgrade.
For this reason, you should use a ReplicationController even if your application requires
only a single pod. A ReplicationController is similar to a process supervisor,
but instead of supervising individual processes on a single node, the ReplicationController supervises multiple pods
across multiple nodes.
UNIT TEXT:
<<<
ReplicationController is often abbreviated to "rc" in discussion, and as a shortcut in
kubectl commands.
>>>
Context after:
A simple case is to create one ReplicationController object to reliably run one instance of
a Pod indefinitely. A more complex use case is to run several identical replicas of a replicated
service, such as web servers.

----- UNIT 40 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec > Parallel execution for Jobs > Controlling parallelism
Type: paragraph
Context before:
The requested parallelism (`.spec.parallelism`) can be set to any non-negative value.
If it is unspecified, it defaults to 1.
If it is specified as 0, then the Job is effectively paused until it is increased.
UNIT TEXT:
<<<
Actual parallelism (number of pods running at any instant) may be more or less than requested
parallelism, for a variety of reasons:
>>>
Context after:
- For _fixed completion count_ Jobs, the actual number of pods running in parallel will not exceed the number of
  remaining completions. Higher values of `.spec.parallelism` are effectively ignored.
- For _work queue_ Jobs, no new Pods are started after any Pod has succeeded -- remaining Pods are allowed to complete, however.
- If the Job controller has not had time to react.
- If the Job controller failed to create Pods for any reason (lack of `ResourceQuota`, lack of permission, etc.),
  then there may be fewer pods than requested.
- The Job controller may throttle new Pod creation due to e

Now answer with 40 JSON lines, n = 1..40.