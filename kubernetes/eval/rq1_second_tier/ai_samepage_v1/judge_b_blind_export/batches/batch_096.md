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
{"batch": "batch_096", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_096". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
In a second terminal, delete all of the StatefulSet's Pods:
UNIT TEXT:
<<<
```shell
kubectl delete pod -l app=nginx
```
>>>
Context after:
```
pod "web-0" deleted
pod "web-1" deleted
```

----- UNIT 2 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
UNIT TEXT:
<<<
Each Pod has a stable hostname based on its ordinal index. Use
[`kubectl exec`](/docs/reference/generated/kubectl/kubectl-commands/#exec) to execute the
`hostname` command in each Pod:
>>>
Context after:
```shell
for i in 0 1; do kubectl exec "web-$i" -- sh -c 'hostname'; done
```

----- UNIT 3 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: paragraph
Context before:
```
statefulset.apps "web" deleted
```
UNIT TEXT:
<<<
Get the Pods, to examine their status:
>>>
Context after:
```shell
kubectl get pods -l app=nginx
```

----- UNIT 4 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: paragraph
Context before:
```shell
kubectl get pod -l app=nginx -w
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
NAME      READY     STATUS        RESTARTS   AGE
web-0     1/1       Running       0          6m
web-1     0/1       Terminating   0          6m
web-2     1/1       Running       0          2m
web-1     0/1       Terminating   0         6m
web-1     0/1       Terminating   0         6m
web-1     0/1       Terminating   0         6m
web-1     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-1     0/1       ContainerCreating   0         0s
web-1     1/1       Running   0         18s
```

----- UNIT 5 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
which starts a new shell.
In that new shell, run:
UNIT TEXT:
<<<
```shell
# Run this in the dns-test container shell
nslookup web-0.nginx
```
>>>
Context after:
The output is similar to:

----- UNIT 6 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: code_block
Context before:
In one terminal window, watch the Pods in the StatefulSet:
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
In another terminal window, use `kubectl scale` to scale the number of replicas
to 5:

----- UNIT 7 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > OrderedReady Pod Management
Type: paragraph
UNIT TEXT:
<<<
`OrderedReady` pod management is the default for StatefulSets. It tells the
StatefulSet controller to respect the ordering guarantees demonstrated
above.
>>>

----- UNIT 8 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
Even though `web` has been deleted, all of the Pods are still Running and Ready.
Delete `web-0`:
UNIT TEXT:
<<<
```shell
kubectl delete pod web-0
```
>>>
Context after:
```
pod "web-0" deleted
```

----- UNIT 9 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: code_block
Context before:
In one terminal, watch the Pods in the StatefulSet.
UNIT TEXT:
<<<
```shell
kubectl get pod -l app=nginx -w
```
>>>
Context after:
In another terminal, create the StatefulSet and Service in the manifest:

----- UNIT 10 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
```shell
kubectl get pod -w -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS              RESTARTS   AGE
web-0     0/1       ContainerCreating   0          0s
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          2s
web-1     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-1     0/1       ContainerCreating   0         0s
web-1     1/1       Running   0         34s
```
>>>
Context after:
Use `kubectl exec` and `kubectl run` to view the Pods' hostnames and in-cluster
DNS entries. First, view the Pods' hostnames:

----- UNIT 11 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
Context before:
As mentioned in the [limitations](#limitations) section, you are responsible for
creating the [Headless Service](/docs/concepts/services-networking/service/#headless-services)
responsible for the network identity of the pods.
UNIT TEXT:
<<<
Here are some examples of choices for Cluster Domain, Service name,
StatefulSet name, and how that affects the DNS names for the StatefulSet's Pods.
>>>
Context after:
Cluster Domain | Service (ns/name) | StatefulSet (ns/name) | StatefulSet Domain | Pod DNS | Pod Hostname |
-------------- | ----------------- | ----------------- | -------------- | ------- | ------------ |
 cluster.local | default/nginx | default/web | nginx.default.svc.cluster.local | web-{0..N-1}.nginx.default.svc.cluster.local | web-{0..N-1} |
 cluster.local | foo/nginx | foo/web | nginx.foo.svc.cluster.local | web-{0..N-1}.nginx.foo.svc.cluster.local | web-{0..N-1} |
 kube.local | foo/nginx | foo/web | nginx.foo.svc.kube.local | web-{0..N-1}.nginx.foo.svc.kube.local | web-{0..N-1} |

----- UNIT 12 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Examining the Pod's Ordinal Index
Type: code_block
Context before:
```shell
kubectl get pods -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          1m
web-1     1/1       Running   0          1m
```
>>>
Context after:
As mentioned in the [StatefulSets](/docs/concepts/workloads/controllers/statefulset/)
concept, the Pods in a StatefulSet have a sticky, unique identity. This identity
is based on a unique ordinal index that is assigned to each Pod by the
StatefulSet controller.
The Pods' names take the form `<statefulset name>-<ordinal index>`.
Since the `web` StatefulSet has two replicas, it creates two Pods, `web-0` and `web-1`.

----- UNIT 13 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
```shell
kubectl delete pod web-2
```
UNIT TEXT:
<<<
```
pod "web-2" deleted
```
>>>
Context after:
Wait for the Pod to be Running and Ready.

----- UNIT 14 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets
Type: paragraph
UNIT TEXT:
<<<
StatefulSet is the workload API object used to manage stateful applications.
>>>
Context after:
[[glossary_definition length="all" term_id="statefulset"]]

----- UNIT 15 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
Wait for the `web-1` Pod to be Running and Ready.
UNIT TEXT:
<<<
```shell
kubectl get pod -l app=nginx -w
```
>>>
Context after:
The output is similar to:

----- UNIT 16 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Phased Roll Outs
Type: code_block
Context before:
Get the container image details for the Pods in the StatefulSet:
UNIT TEXT:
<<<
```shell
for p in 0 1 2; do kubectl get pod "web-$p" --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'; echo; done
```
>>>
Context after:
```
k8s.gcr.io/nginx-slim:0.7
k8s.gcr.io/nginx-slim:0.7
k8s.gcr.io/nginx-slim:0.7
```

----- UNIT 17 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
Use [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) to delete the
StatefulSet. Make sure to supply the `--cascade=false` parameter to the
command. This parameter tells Kubernetes to only delete the StatefulSet, and to
not delete any of its Pods.
UNIT TEXT:
<<<
```shell
kubectl delete statefulset web --cascade=false
```
>>>
Context after:
```
statefulset.apps "web" deleted
```

----- UNIT 18 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
```
web-0
web-1
```
UNIT TEXT:
<<<
Even though `web-0` and `web-1` were rescheduled, they continue to serve their
hostnames because the PersistentVolumes associated with their
PersistentVolumeClaims are remounted to their `volumeMounts`. No matter what
node `web-0`and `web-1` are scheduled on, their PersistentVolumes will be
mounted to the appropriate mount points.
>>>

----- UNIT 19 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: code_block
Context before:
```shell
kubectl get pods -w -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          2h
web-1     1/1       Running   0          2h
NAME      READY     STATUS    RESTARTS   AGE
web-2     0/1       Pending   0          0s
web-2     0/1       Pending   0         0s
web-2     0/1       ContainerCreating   0         0s
web-2     1/1       Running   0         19s
web-3     0/1       Pending   0         0s
web-3     0/1       Pending   0         0s
web-3     0/1       ContainerCreating   0         0s
web-3     1/1       Running   0         18s
web-4     0/1       Pending   0         0s
web-4     0/1       Pending   0         0s
web-4     0/1       ContainerCreating   0         0s
web-4     1/1       Running   0         19s
```
>>>
Context after:
The StatefulSet controller scaled the number of replicas. As with
[StatefulSet creation](#ordered-pod-creation), the StatefulSet controller
created each Pod sequentially with respect to its ordinal index, and it
waited for each Pod's predecessor to be Running and Ready before launching the
subsequent Pod.

----- UNIT 20 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
Examine the output of the `kubectl get` command running in the first terminal,
and wait for all of the Pods to transition to Terminating.
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          11m
web-1     1/1       Running   0          27m
NAME      READY     STATUS        RESTARTS   AGE
web-0     1/1       Terminating   0          12m
web-1     1/1       Terminating   0         29m
web-0     0/1       Terminating   0         12m
web-0     0/1       Terminating   0         12m
web-0     0/1       Terminating   0         12m
web-1     0/1       Terminating   0         29m
web-1     0/1       Terminating   0         29m
web-1     0/1       Terminating   0         29m

```

----- UNIT 21 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
```shell
kubectl get pods -w -l app=nginx
```
UNIT TEXT:
<<<
In another terminal, delete the StatefulSet again. This time, omit the
`--cascade=false` parameter.
>>>
Context after:
```shell
kubectl delete statefulset web
```

----- UNIT 22 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
Patch the `web` StatefulSet to apply the `RollingUpdate` update strategy:
UNIT TEXT:
<<<
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate"}}}'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 23 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > Rolling Updates > Forced Rollback
Type: paragraph
Context before:
In this state, it's not enough to revert the Pod template to a good configuration.
Due to a [known issue](https://github.com/kubernetes/kubernetes/issues/67250),
StatefulSet will continue to wait for the broken Pod to become Ready
(which never happens) before it will attempt to revert it back to the working
configuration.
UNIT TEXT:
<<<
After reverting the template, you must also delete any Pods that StatefulSet had
already attempted to run with the bad configuration.
StatefulSet will then begin to recreate the Pods using the reverted template.
>>>

----- UNIT 24 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: paragraph
Context before:
```
k8s.gcr.io/nginx-slim:0.8
k8s.gcr.io/nginx-slim:0.8
k8s.gcr.io/nginx-slim:0.8

```
UNIT TEXT:
<<<
All the Pods in the StatefulSet are now running the previous container image.
>>>
Context after:
Note:
You can also use `kubectl rollout status sts/<name>` to view
the status of a rolling update to a StatefulSet

----- UNIT 25 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```
Server:    10.0.0.10
Address 1: 10.0.0.10 kube-dns.kube-system.svc.cluster.local

Name:      web-0.nginx
Address 1: 10.244.1.6

nslookup web-1.nginx
Server:    10.0.0.10
Address 1: 10.0.0.10 kube-dns.kube-system.svc.cluster.local

Name:      web-1.nginx
Address 1: 10.244.2.6
```
>>>
Context after:
(and now exit the container shell: `exit`)

----- UNIT 26 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: paragraph
Context before:
```
NAME      READY     STATUS              RESTARTS   AGE
web-0     1/1       Running             0          4m
web-1     1/1       Running             0          4m
web-2     0/1       ContainerCreating   0          11s
web-2     1/1       Running   0         18s
```
UNIT TEXT:
<<<
Get the Pod's container:
>>>
Context after:
```shell
kubectl get pod web-2 --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'
```

----- UNIT 27 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Using StatefulSets
Type: list
Context before:
StatefulSets are valuable for applications that require one or more of the
following.
UNIT TEXT:
<<<
* Stable, unique network identifiers.
* Stable, persistent storage.
* Ordered, graceful deployment and scaling.
* Ordered, automated rolling updates.
>>>
Context after:
In the above, stable is synonymous with persistence across Pod (re)scheduling.
If an application doesn't require any stable identifiers or ordered deployment,
deletion, or scaling, you should deploy your application using a workload object
that provides a set of stateless replicas.
[Deployment](/docs/concepts/workloads/controllers/deployment/) or
[ReplicaSet](/docs/concepts/workloads/controllers/replicaset/) may be better suited to your stateless needs.

----- UNIT 28 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate","rollingUpdate":{"partition":3}}}}'
```
UNIT TEXT:
<<<
```
statefulset.apps/web patched
```
>>>
Context after:
Patch the StatefulSet again to change the container's image:

----- UNIT 29 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
```shell
# Run this in the dns-test container shell
nslookup web-0.nginx
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
Server:    10.0.0.10
Address 1: 10.0.0.10 kube-dns.kube-system.svc.cluster.local

Name:      web-0.nginx
Address 1: 10.244.1.7

nslookup web-1.nginx
Server:    10.0.0.10
Address 1: 10.0.0.10 kube-dns.kube-system.svc.cluster.local

Name:      web-1.nginx
Address 1: 10.244.2.8
```

----- UNIT 30 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Limitations
Type: list
UNIT TEXT:
<<<
* The storage for a given Pod must either be provisioned by a [PersistentVolume Provisioner](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/persistent-volume-provisioning/README.md) based on the requested `storage class`, or pre-provisioned by an admin.
* Deleting and/or scaling a StatefulSet down will *not* delete the volumes associated with the StatefulSet. This is done to ensure data safety, which is generally more valuable than an automatic purge of all related StatefulSet resources.
* StatefulSets currently require a [Headless Service](/docs/concepts/services-networking/service/#headless-services) to be responsible for the network identity of the Pods. You are responsible for creating this Service.
* StatefulSets do not provide any guarantees on the termination of pods when a StatefulSet is deleted. To achieve ordered and graceful termination of the pods in the StatefulSet, it is possible to scale the StatefulSet down to 0 prior to deletion.
* When using [Rolling Updates](#rolling-updates) with the default
  [Pod Management Policy](#pod-management-policies) (`OrderedReady`),
  it's possible to get into a broken state that requires
  [manual intervention to repair](#forced-rollback).
>>>

----- UNIT 31 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
Wait for `web-2` to be Running and Ready.
UNIT TEXT:
<<<
```shell
kubectl get pod -l app=nginx -w
```
>>>
Context after:
```
NAME      READY     STATUS              RESTARTS   AGE
web-0     1/1       Running             0          4m
web-1     1/1       Running             0          4m
web-2     0/1       ContainerCreating   0          11s
web-2     1/1       Running   0         18s
```

----- UNIT 32 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
kubectl apply -f web.yaml
```
UNIT TEXT:
<<<
```
service/nginx created
statefulset.apps/web created
```
>>>
Context after:
When all of the StatefulSet's Pods transition to Running and Ready, retrieve
the contents of their `index.html` files:

----- UNIT 33 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Ordinal Index
Type: paragraph
UNIT TEXT:
<<<
For a StatefulSet with N replicas, each Pod in the StatefulSet will be
assigned an integer ordinal, from 0 up through N-1, that is unique over the Set.
>>>

----- UNIT 34 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Cleaning up
Type: paragraph
Context before:
```shell
kubectl delete sts web
# sts is an abbreviation for statefulset
```
UNIT TEXT:
<<<
You can watch `kubectl get` to see those Pods being deleted.
>>>
Context after:
```shell
kubectl get pod -l app=nginx -w
```

----- UNIT 35 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
```shell
for i in 0 1; do kubectl exec "web-$i" -- sh -c 'hostname'; done
```
UNIT TEXT:
<<<
```
web-0
web-1
```
>>>
Context after:
Use [`kubectl run`](/docs/reference/generated/kubectl/kubectl-commands/#run) to execute
a container that provides the `nslookup` command from the `dnsutils` package.
Using `nslookup` on the Pods' hostnames, you can examine their in-cluster DNS
addresses:

----- UNIT 36 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: code_block
Context before:
In another terminal, create the StatefulSet and Service in the manifest:
UNIT TEXT:
<<<
```shell
kubectl apply -f web-parallel.yaml
```
>>>
Context after:
```
service/nginx created
statefulset.apps/web created
```

----- UNIT 37 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
```
service "nginx" deleted
```
UNIT TEXT:
<<<
...and the `web` StatefulSet:
>>>
Context after:
```shell
kubectl delete statefulset web
```

----- UNIT 38 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
Delete a Pod in the StatefulSet:
UNIT TEXT:
<<<
```shell
kubectl delete pod web-2
```
>>>
Context after:
```
pod "web-2" deleted
```

----- UNIT 39 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
In a second terminal, use
[`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) to delete all
the Pods in the StatefulSet:
UNIT TEXT:
<<<
```shell
kubectl delete pod -l app=nginx
```
>>>
Context after:
```
pod "web-0" deleted
pod "web-1" deleted
```

----- UNIT 40 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Objectives
Type: list
Context before:
After this tutorial, you will be familiar with the following.
UNIT TEXT:
<<<
* How to create a StatefulSet
* How a StatefulSet manages its Pods
* How to delete a StatefulSet
* How to scale a StatefulSet
* How to update a StatefulSet's Pods
>>>

Now answer with 40 JSON lines, n = 1..40.