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
{"batch": "batch_091", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_091". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: StatefulSet Basics > Creating a StatefulSet > Ordered Pod Creation
Type: code_block
Context before:
```shell
kubectl get pods -w -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     0/1       Pending   0          0s
web-0     0/1       Pending   0         0s
web-0     0/1       ContainerCreating   0         0s
web-0     1/1       Running   0         19s
web-1     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-1     0/1       ContainerCreating   0         0s
web-1     1/1       Running   0         18s
```
>>>
Context after:
Notice that the `web-1` Pod is not launched until the `web-0` Pod is
_Running_ (see [Pod Phase](/docs/concepts/workloads/pods/pod-lifecycle/#pod-phase))
and _Ready_ (see `type` in [Pod Conditions](/docs/concepts/workloads/pods/pod-lifecycle/#pod-conditions)).

----- UNIT 2 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees
Type: paragraph
Context before:
* For a StatefulSet with N replicas, when Pods are being deployed, they are created sequentially, in order from {0..N-1}.
* When Pods are being deleted, they are terminated in reverse order, from {N-1..0}.
* Before a scaling operation is applied to a Pod, all of its predecessors must be Running and Ready.
* Before a Pod is terminated, all of its successors must be completely shutdown.
UNIT TEXT:
<<<
The StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of 0. This practice is unsafe and strongly discouraged. For further explanation, please refer to [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).
>>>
Context after:
When the nginx example above is created, three Pods will be deployed in the order
web-0, web-1, web-2. web-1 will not be deployed before web-0 is
[Running and Ready](/docs/concepts/workloads/pods/pod-lifecycle/), and web-2 will not be deployed until
web-1 is Running and Ready. If web-0 should fail, after web-1 is Running and Ready, but before
web-2 is launched, web-2 will not be launched until web-0 is successfully relaunched and
becomes Running and Ready.

----- UNIT 3 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets
Type: paragraph
Context before:
StatefulSet is the workload API object used to manage stateful applications.
UNIT TEXT:
<<<
[[glossary_definition length="all" term_id="statefulset"]]
>>>

----- UNIT 4 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate"}}}'
```
UNIT TEXT:
<<<
```
statefulset.apps/web patched
```
>>>
Context after:
In one terminal window, patch the `web` StatefulSet to change the container
image again:

----- UNIT 5 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
Get the Pods to view their container images:
UNIT TEXT:
<<<
```shell
for p in 0 1 2; do kubectl get pod "web-$p" --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'; echo; done
```
>>>
Context after:
```
k8s.gcr.io/nginx-slim:0.8
k8s.gcr.io/nginx-slim:0.8
k8s.gcr.io/nginx-slim:0.8

```

----- UNIT 6 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: paragraph
UNIT TEXT:
<<<
In one terminal, watch the StatefulSet's Pods:
>>>
Context after:
```shell
kubectl get pods -w -l app=nginx
```

----- UNIT 7 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
which starts a new shell. In that new shell, run:
UNIT TEXT:
<<<
```shell
# Run this in the dns-test container shell
nslookup web-0.nginx
```
>>>
Context after:
The output is similar to:

----- UNIT 8 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: paragraph
Context before:
The Pods in the StatefulSet are updated in reverse ordinal order. The
StatefulSet controller terminates each Pod, and waits for it to transition to Running and
Ready prior to updating the next Pod. Note that, even though the StatefulSet
controller will not proceed to update the next Pod until its ordinal successor
is Running and Ready, it will restore any Pod that fails during the update to
its current version.
UNIT TEXT:
<<<
Pods that have already received the update will be restored to the updated version,
and Pods that have not yet received the update will be restored to the previous
version. In this way, the controller attempts to continue to keep the application
healthy and the update consistent in the presence of intermittent failures.
>>>
Context after:
Get the Pods to view their container images:

----- UNIT 9 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
(and now exit the container shell: `exit`)
>>>
Context after:
The CNAME of the headless service points to SRV records (one for each Pod that
is Running and Ready). The SRV records point to A record entries that
contain the Pods' IP addresses.

----- UNIT 10 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Creating a StatefulSet > Ordered Pod Creation
Type: paragraph
UNIT TEXT:
<<<
For a StatefulSet with _n_ replicas, when Pods are being deployed, they are
created sequentially, ordered from _{0..n-1}_. Examine the output of the
`kubectl get` command in the first terminal. Eventually, the output will
look like the example below.
>>>
Context after:
```shell
kubectl get pods -w -l app=nginx
```

----- UNIT 11 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
Context before:
Depending on how DNS is configured in your cluster, you may not be able to look up the DNS
name for a newly-run Pod immediately. This behavior can occur when other clients in the
cluster have already sent queries for the hostname of the Pod before it was created.
Negative caching (normal in DNS) means that the results of previous failed lookups are
remembered and reused, even after the Pod is running, for at least a few seconds.
UNIT TEXT:
<<<
If you need to discover Pods promptly after they are created, you have a few options:
>>>
Context after:
- Query the Kubernetes API directly (for example, using a watch) rather than relying on DNS lookups.
- Decrease the time of caching in your Kubernetes DNS provider (typically this means editing the config map for CoreDNS, which currently caches for 30 seconds).

----- UNIT 12 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
```shell
kubectl patch statefulset web --type='json' -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/image", "value":"gcr.io/google_containers/nginx-slim:0.8"}]'
```
UNIT TEXT:
<<<
```
statefulset.apps/web patched
```
>>>
Context after:
In another terminal, watch the Pods in the StatefulSet:

----- UNIT 13 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
```shell
for i in 0 1; do kubectl exec web-$i -- sh -c 'hostname'; done
```
UNIT TEXT:
<<<
```
web-0
web-1
```
>>>
Context after:
then, run:

----- UNIT 14 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees > Pod Management Policies
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes 1.7 and later, StatefulSet allows you to relax its ordering guarantees while
preserving its uniqueness and identity guarantees via its `.spec.podManagementPolicy` field.
>>>

----- UNIT 15 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
Use [`kubectl run`](/docs/reference/generated/kubectl/kubectl-commands/#run) to execute
a container that provides the `nslookup` command from the `dnsutils` package.
Using `nslookup` on the Pods' hostnames, you can examine their in-cluster DNS
addresses:
UNIT TEXT:
<<<
```shell
kubectl run -i --tty --image busybox:1.28 dns-test --restart=Never --rm
```
>>>
Context after:
which starts a new shell. In that new shell, run:

----- UNIT 16 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
`for i in 0 1; do kubectl exec web-$i -- chmod 755 /usr/share/nginx/html; done`
UNIT TEXT:
<<<
before retrying the `curl` command above.
>>>
Context after:
In one terminal, watch the StatefulSet's Pods:

----- UNIT 17 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: paragraph
UNIT TEXT:
<<<
In one terminal window, watch the Pods in the StatefulSet:
>>>
Context after:
```shell
kubectl get pods -w -l app=nginx
```

----- UNIT 18 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
Context before:
tname
is `$(statefulset name)-$(ordinal)`. The example above will create three Pods
named `web-0,web-1,web-2`.
A StatefulSet can use a [Headless Service](/docs/concepts/services-networking/service/#headless-services)
to control the domain of its Pods. The domain managed by this Service takes the form:
`$(service name).$(namespace).svc.cluster.local`, where "cluster.local" is the
cluster domain.
As each Pod is created, it gets a matching DNS subdomain, taking the form:
`$(podname).$(governing service domain)`, where the governing service is defined
by the `serviceName` field on the StatefulSet.
UNIT TEXT:
<<<
Depending on how DNS is configured in your cluster, you may not be able to look up the DNS
name for a newly-run Pod immediately. This behavior can occur when other clients in the
cluster have already sent queries for the hostname of the Pod before it was created.
Negative caching (normal in DNS) means that the results of previous failed lookups are
remembered and reused, even after the Pod is running, for at least a few seconds.
>>>
Context after:
If you need to discover Pods promptly after they are created, you have a few options:

----- UNIT 19 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: paragraph
Context before:
```
statefulset.apps/web patched
```
UNIT TEXT:
<<<
Patch the StatefulSet again to change the container's image:
>>>
Context after:
```shell
kubectl patch statefulset web --type='json' -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/image", "value":"k8s.gcr.io/nginx-slim:0.7"}]'
```

----- UNIT 20 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Cleaning up
Type: code_block
Context before:
```shell
kubectl get pod -l app=nginx -w
```
UNIT TEXT:
<<<
```
web-3     1/1       Terminating   0         9m
web-2     1/1       Terminating   0         9m
web-3     1/1       Terminating   0         9m
web-2     1/1       Terminating   0         9m
web-1     1/1       Terminating   0         44m
web-0     1/1       Terminating   0         44m
web-0     0/1       Terminating   0         44m
web-3     0/1       Terminating   0         9m
web-2     0/1       Terminating   0         9m
web-1     0/1       Terminating   0         44m
web-0     0/1       Terminating   0         44m
web-2     0/1       Terminating   0         9m
web-2     0/1       Terminating   0         9m
web-2     0/1       Terminating   0         9m
web-1     0/1       Terminating   0         44m
web-1     0/1       Terminating   0         44m
web-1     0/1       Terminating   0         44m
web-0     0/1       Terminating   0         44m
web-0     0/1       Terminating   0         44m
web-0     0/1       Terminating   0         44m
web-3     0/1       Terminating   0         9m
web-3     0/1       Terminating   0         9m
web-3     0/1       Terminating   0         9m
```
>>>
Context after:
During deletion, a StatefulSet removes all Pods concurrently; it does not wait for
a Pod's ordinal successor to terminate prior to deleting that Pod.

----- UNIT 21 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: paragraph
Context before:
```shell
kubectl get pod -l app=nginx -w
```
UNIT TEXT:
<<<
In another terminal, create the StatefulSet and Service in the manifest:
>>>
Context after:
```shell
kubectl apply -f web-parallel.yaml
```

----- UNIT 22 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
Get the PersistentVolumeClaims for `web-0` and `web-1`:
UNIT TEXT:
<<<
```shell
kubectl get pvc -l app=nginx
```
>>>
Context after:
The output is similar to:

----- UNIT 23 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
```
service "nginx" deleted
```
UNIT TEXT:
<<<
Recreate the StatefulSet and headless Service one more time:
>>>
Context after:
```shell
kubectl apply -f web.yaml
```

----- UNIT 24 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Creating a StatefulSet > Ordered Pod Creation
Type: code_block
Context before:
For a StatefulSet with _n_ replicas, when Pods are being deployed, they are
created sequentially, ordered from _{0..n-1}_. Examine the output of the
`kubectl get` command in the first terminal. Eventually, the output will
look like the example below.
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     0/1       Pending   0          0s
web-0     0/1       Pending   0         0s
web-0     0/1       ContainerCreating   0         0s
web-0     1/1       Running   0         19s
web-1     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-1     0/1       ContainerCreating   0         0s
web-1     1/1       Running   0         18s
```

----- UNIT 25 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
The output is simular to:
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          7m
web-1     1/1       Running   0          7m
web-2     1/1       Running   0          8m
web-2     1/1       Terminating   0         8m
web-2     1/1       Terminating   0         8m
web-2     0/1       Terminating   0         8m
web-2     0/1       Terminating   0         8m
web-2     0/1       Terminating   0         8m
web-2     0/1       Terminating   0         8m
web-2     0/1       Pending   0         0s
web-2     0/1       Pending   0         0s
web-2     0/1       ContainerCreating   0         0s
web-2     1/1       Running   0         19s
web-1     1/1       Terminating   0         8m
web-1     0/1       Terminating   0         8m
web-1     0/1       Terminating   0         8m
web-1     0/1       Terminating   0         8m
web-1     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-1     0/1       ContainerCreating   0         0s
web-1     1/1       Running   0         6s
web-0     1/1       Terminating   0         7m
web-0     1/1       Terminating   0         7m
web-0     0/1       Terminating   0         7m
web-0     0/1       Terminating   0         7m
web-0     0/1       Terminating   0         7m
web-0     0/1       Terminating   0         7m
web-0     0/1       Pending   0         0s
web-0     0/1       Pending   0         0s
web-0     0/1       ContainerCreating   0         0s
web-0     1/1       Running   0         10s
```
>>>
Context after:
The Pods in the StatefulSet are updated in reverse ordinal order. The
StatefulSet controller terminates each Pod, and waits for it to transition to Running and
Ready prior to updating the next Pod. Note that, even though the StatefulSet
controller will not proceed to update the next Pod until its ordinal successor
is Running and Ready, it will restore any Pod that fails during the update to
its current version.

----- UNIT 26 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Cleaning up
Type: code_block
Context before:
You should have two terminals open, ready for you to run `kubectl` commands as
part of cleanup.
UNIT TEXT:
<<<
```shell
kubectl delete sts web
# sts is an abbreviation for statefulset
```
>>>
Context after:
You can watch `kubectl get` to see those Pods being deleted.

----- UNIT 27 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
Get the Pod's container image:
UNIT TEXT:
<<<
```shell
kubectl get pod web-2 --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'
```
>>>
Context after:
```
k8s.gcr.io/nginx-slim:0.8
```

----- UNIT 28 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: code_block
Context before:
```shell
kubectl patch sts web -p '{"spec":{"replicas":3}}'
```
UNIT TEXT:
<<<
```
statefulset.apps/web patched
```
>>>
Context after:
Wait for `web-4` and `web-3` to transition to Terminating.

----- UNIT 29 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
```shell
kubectl get pod -w -l app=nginx
```
UNIT TEXT:
<<<
In a second terminal, use
[`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) to delete all
the Pods in the StatefulSet:
>>>
Context after:
```shell
kubectl delete pod -l app=nginx
```

----- UNIT 30 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
UNIT TEXT:
<<<
Get the PersistentVolumeClaims for `web-0` and `web-1`:
>>>
Context after:
```shell
kubectl get pvc -l app=nginx
```

----- UNIT 31 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
```shell
kubectl delete pod -l app=nginx
```
UNIT TEXT:
<<<
```
pod "web-0" deleted
pod "web-1" deleted
```
>>>
Context after:
Examine the output of the `kubectl get` command in the first terminal, and wait
for all of the Pods to transition to Running and Ready.

----- UNIT 32 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > Rolling Updates > Forced Rollback
Type: paragraph
Context before:
If you update the Pod template to a configuration that never becomes Running and
Ready (for example, due to a bad binary or application-level configuration error),
StatefulSet will stop the rollout and wait.
UNIT TEXT:
<<<
In this state, it's not enough to revert the Pod template to a good configuration.
Due to a [known issue](https://github.com/kubernetes/kubernetes/issues/67250),
StatefulSet will continue to wait for the broken Pod to become Ready
(which never happens) before it will attempt to revert it back to the working
configuration.
>>>
Context after:
After reverting the template, you must also delete any Pods that StatefulSet had
already attempted to run with the bad configuration.
StatefulSet will then begin to recreate the Pods using the reverted template.

----- UNIT 33 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
Examine the output of the `kubectl get` command in the first terminal, and wait
for all of the Pods to transition to Running and Ready.
UNIT TEXT:
<<<
```shell
kubectl get pod -w -l app=nginx
```
>>>
Context after:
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

----- UNIT 34 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies > Rolling Updates > Forced Rollback
Type: paragraph
Context before:
When using [Rolling Updates](#rolling-updates) with the default
[Pod Management Policy](#pod-management-policies) (`OrderedReady`),
it's possible to get into a broken state that requires manual intervention to repair.
UNIT TEXT:
<<<
If you update the Pod template to a configuration that never becomes Running and
Ready (for example, due to a bad binary or application-level configuration error),
StatefulSet will stop the rollout and wait.
>>>
Context after:
In this state, it's not enough to revert the Pod template to a good configuration.
Due to a [known issue](https://github.com/kubernetes/kubernetes/issues/67250),
StatefulSet will continue to wait for the broken Pod to become Ready
(which never happens) before it will attempt to revert it back to the working
configuration.

----- UNIT 35 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
Recreate the StatefulSet and headless Service one more time:
UNIT TEXT:
<<<
```shell
kubectl apply -f web.yaml
```
>>>
Context after:
```
service/nginx created
statefulset.apps/web created
```

----- UNIT 36 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: paragraph
Context before:
```
statefulset.apps/web patched
```
UNIT TEXT:
<<<
Wait for `web-4` and `web-3` to transition to Terminating.
>>>
Context after:
```shell
kubectl get pods -w -l app=nginx
```

----- UNIT 37 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees
Type: list
UNIT TEXT:
<<<
* For a StatefulSet with N replicas, when Pods are being deployed, they are created sequentially, in order from {0..N-1}.
* When Pods are being deleted, they are terminated in reverse order, from {N-1..0}.
* Before a scaling operation is applied to a Pod, all of its predecessors must be Running and Ready.
* Before a Pod is terminated, all of its successors must be completely shutdown.
>>>
Context after:
The StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of 0. This practice is unsafe and strongly discouraged. For further explanation, please refer to [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).

----- UNIT 38 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
Write the Pods' hostnames to their `index.html` files and verify that the NGINX
webservers serve the hostnames:
UNIT TEXT:
<<<
```shell
for i in 0 1; do kubectl exec "web-$i" -- sh -c 'echo "$(hostname)" > /usr/share/nginx/html/index.html'; done

for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```
>>>
Context after:
```
web-0
web-1
```

----- UNIT 39 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
```
web-0
web-1
```
UNIT TEXT:
<<<
Use [`kubectl run`](/docs/reference/generated/kubectl/kubectl-commands/#run) to execute
a container that provides the `nslookup` command from the `dnsutils` package.
Using `nslookup` on the Pods' hostnames, you can examine their in-cluster DNS
addresses:
>>>
Context after:
```shell
kubectl run -i --tty --image busybox:1.28 dns-test --restart=Never --rm
```

----- UNIT 40 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: code_block
Context before:
In one terminal, watch the StatefulSet's Pods:
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
In another terminal, use `kubectl patch` to scale the StatefulSet back down to
three replicas:

Now answer with 40 JSON lines, n = 1..40.