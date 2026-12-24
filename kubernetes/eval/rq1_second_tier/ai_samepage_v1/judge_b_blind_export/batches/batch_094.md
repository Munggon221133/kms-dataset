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
{"batch": "batch_094", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_094". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
```shell
kubectl get pod -l app=nginx -w
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS              RESTARTS   AGE
web-0     1/1       Running             0          4m
web-1     1/1       Running             0          4m
web-2     0/1       ContainerCreating   0          11s
web-2     1/1       Running   0         18s
```
>>>
Context after:
Get the Pod's container image:

----- UNIT 2 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
Note:
If you instead see **403 Forbidden** responses for the above curl command,
you will need to fix the permissions of the directory mounted by the `volumeMounts`
(due to a [bug when using hostPath volumes](https://github.com/kubernetes/kubernetes/issues/2630)),
by running:
UNIT TEXT:
<<<
`for i in 0 1; do kubectl exec web-$i -- chmod 755 /usr/share/nginx/html; done`
>>>
Context after:
before retrying the `curl` command above.

----- UNIT 3 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
```shell
kubectl get pod web-1 --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'
```
UNIT TEXT:
<<<
```
k8s.gcr.io/nginx-slim:0.8
```
>>>
Context after:
`web-1` was restored to its original configuration because the Pod's ordinal
was less than the partition. When a partition is specified, all Pods with an
ordinal that is greater than or equal to the partition will be updated when the
StatefulSet's `.spec.template` is updated. If a Pod that has an ordinal less
than the partition is deleted or otherwise terminated, it will be restored to
its original configuration.

----- UNIT 4 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet
Type: paragraph
UNIT TEXT:
<<<
Scaling a StatefulSet refers to increasing or decreasing the number of replicas.
This is accomplished by updating the `replicas` field. You can use either
[`kubectl scale`](/docs/reference/generated/kubectl/kubectl-commands/#scale) or
[`kubectl patch`](/docs/reference/generated/kubectl/kubectl-commands/#patch) to scale a StatefulSet.
>>>

----- UNIT 5 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > What's next
Type: list
UNIT TEXT:
<<<
* Follow an example of [deploying a stateful application](/docs/tutorials/stateful-application/basic-stateful-set/).
* Follow an example of [deploying Cassandra with Stateful Sets](/docs/tutorials/stateful-application/cassandra/).
* Follow an example of [running a replicated stateful application](/docs/tasks/run-application/run-replicated-stateful-application/).
>>>

----- UNIT 6 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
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
>>>
Context after:
Get the `web-1` Pod's container image:

----- UNIT 7 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Phased Roll Outs
Type: code_block
Context before:
The partition is currently set to `2`. Set the partition to `0`:
UNIT TEXT:
<<<
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate","rollingUpdate":{"partition":0}}}}'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 8 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
Patch the StatefulSet to decrement the partition:
UNIT TEXT:
<<<
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate","rollingUpdate":{"partition":2}}}}'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 9 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
Wait for the StatefulSet to restart them, and for both Pods to transition to
Running and Ready:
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

----- UNIT 10 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: paragraph
Context before:
```
web-0
web-1
```
UNIT TEXT:
<<<
Even though you deleted both the StatefulSet and the `web-0` Pod, it still
serves the hostname originally entered into its `index.html` file. This is
because the StatefulSet never deletes the PersistentVolumes associated with a
Pod. When you recreated the StatefulSet and it relaunched `web-0`, its original
PersistentVolume was remounted.
>>>

----- UNIT 11 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
In one terminal window, watch the Pods in the StatefulSet.
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
In another terminal, delete the StatefulSet again. This time, omit the
`--cascade=false` parameter.

----- UNIT 12 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
Context before:
Cluster Domain | Service (ns/name) | StatefulSet (ns/name) | StatefulSet Domain | Pod DNS | Pod Hostname |
-------------- | ----------------- | ----------------- | -------------- | ------- | ------------ |
 cluster.local | default/nginx | default/web | nginx.default.svc.cluster.local | web-{0..N-1}.nginx.default.svc.cluster.local | web-{0..N-1} |
 cluster.local | foo/nginx | foo/web | nginx.foo.svc.cluster.local | web-{0..N-1}.nginx.foo.svc.cluster.local | web-{0..N-1} |
 kube.local | foo/nginx | foo/web | nginx.foo.svc.kube.local | web-{0..N-1}.nginx.foo.svc.kube.local | web-{0..N-1} |
UNIT TEXT:
<<<
Note:
Cluster Domain will be set to `cluster.local` unless
[otherwise configured](/docs/concepts/services-networking/dns-pod-service/).
>>>

----- UNIT 13 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: paragraph
Context before:
```
pod "web-1" deleted
```
UNIT TEXT:
<<<
Wait for the `web-1` Pod to be Running and Ready.
>>>
Context after:
```shell
kubectl get pod -l app=nginx -w
```

----- UNIT 14 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
Even though you completely deleted the StatefulSet, and all of its Pods, the
Pods are recreated with their PersistentVolumes mounted, and `web-0` and
`web-1` continue to serve their hostnames.
UNIT TEXT:
<<<
Finally, delete the `nginx` Service...
>>>
Context after:
```shell
kubectl delete service nginx
```

----- UNIT 15 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Storage
Type: paragraph
UNIT TEXT:
<<<
Kubernetes creates one [PersistentVolume](/docs/concepts/storage/persistent-volumes/) for each
VolumeClaimTemplate. In the nginx example above, each Pod will receive a single PersistentVolume
with a StorageClass of `my-storage-class` and 1 Gib of provisioned storage. If no StorageClass
is specified, then the default StorageClass will be used. When a Pod is (re)scheduled
onto a node, its `volumeMounts` mount the PersistentVolumes associated with its
PersistentVolume Claims. Note that, the PersistentVolumes associated with the
Pods' PersistentVolume Claims are not deleted when the Pods, or StatefulSet are deleted.
This must be done manually.
>>>

----- UNIT 16 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
```shell
kubectl get pod -w -l app=nginx
```
UNIT TEXT:
<<<
In a second terminal, delete all of the StatefulSet's Pods:
>>>
Context after:
```shell
kubectl delete pod -l app=nginx
```

----- UNIT 17 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: code_block
Context before:
In another terminal, use `kubectl patch` to scale the StatefulSet back down to
three replicas:
UNIT TEXT:
<<<
```shell
kubectl patch sts web -p '{"spec":{"replicas":3}}'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 18 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: paragraph
Context before:
[[codenew file="application/web/web-parallel.yaml"]]
UNIT TEXT:
<<<
Download the example above, and save it to a file named `web-parallel.yaml`
>>>
Context after:
This manifest is identical to the one you downloaded above except that the `.spec.podManagementPolicy`
of the `web` StatefulSet is set to `Parallel`.

----- UNIT 19 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: paragraph
Context before:
```
statefulset.apps/web scaled
```
UNIT TEXT:
<<<
Examine the output of the `kubectl get` command in the first terminal, and wait
for the three additional Pods to transition to Running and Ready.
>>>
Context after:
```shell
kubectl get pods -w -l app=nginx
```

----- UNIT 20 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: code_block
Context before:
```shell
kubectl get pods -w -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS              RESTARTS   AGE
web-0     1/1       Running             0          3h
web-1     1/1       Running             0          3h
web-2     1/1       Running             0          55s
web-3     1/1       Running             0          36s
web-4     0/1       ContainerCreating   0          18s
NAME      READY     STATUS    RESTARTS   AGE
web-4     1/1       Running   0          19s
web-4     1/1       Terminating   0         24s
web-4     1/1       Terminating   0         24s
web-3     1/1       Terminating   0         42s
web-3     1/1       Terminating   0         42s
```
>>>

----- UNIT 21 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
```shell
kubectl patch statefulset web --type='json' -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/image", "value":"k8s.gcr.io/nginx-slim:0.7"}]'
```
UNIT TEXT:
<<<
```
statefulset.apps/web patched
```
>>>
Context after:
Delete a Pod in the StatefulSet:

----- UNIT 22 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
In one terminal, watch the StatefulSet's Pods:
UNIT TEXT:
<<<
```shell
kubectl get pod -w -l app=nginx
```
>>>
Context after:
In a second terminal, delete all of the StatefulSet's Pods:

----- UNIT 23 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
```
service/nginx created
statefulset.apps/web created
```
UNIT TEXT:
<<<
When all of the StatefulSet's Pods transition to Running and Ready, retrieve
the contents of their `index.html` files:
>>>
Context after:
```shell
for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```

----- UNIT 24 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Use `kubectl exec` and `kubectl run` to view the Pods' hostnames and in-cluster
DNS entries. First, view the Pods' hostnames:
>>>
Context after:
```shell
for i in 0 1; do kubectl exec web-$i -- sh -c 'hostname'; done
```

----- UNIT 25 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
When all of the StatefulSet's Pods transition to Running and Ready, retrieve
the contents of their `index.html` files:
UNIT TEXT:
<<<
```shell
for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```
>>>
Context after:
```
web-0
web-1
```

----- UNIT 26 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Phased Roll Outs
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
NAME      READY     STATUS              RESTARTS   AGE
web-0     1/1       Running             0          3m
web-1     0/1       ContainerCreating   0          11s
web-2     1/1       Running             0          2m
web-1     1/1       Running   0         18s
web-0     1/1       Terminating   0         3m
web-0     1/1       Terminating   0         3m
web-0     0/1       Terminating   0         3m
web-0     0/1       Terminating   0         3m
web-0     0/1       Terminating   0         3m
web-0     0/1       Terminating   0         3m
web-0     0/1       Pending   0         0s
web-0    

----- UNIT 27 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
```shell
for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```
UNIT TEXT:
<<<
```
web-0
web-1
```
>>>
Context after:
Even though you deleted both the StatefulSet and the `web-0` Pod, it still
serves the hostname originally entered into its `index.html` file. This is
because the StatefulSet never deletes the PersistentVolumes associated with a
Pod. When you recreated the StatefulSet and it relaunched `web-0`, its original
PersistentVolume was remounted.

----- UNIT 28 -----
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
Note:
If you instead see **403 Forbidden** responses for the above curl command,
you will need to fix the permissions of the directory mounted by the `volumeMounts`
(due to a [bug when using hostPath volumes](https://github.com/kubernetes/kubernetes/issues/2630)),
by running:
>>>
Context after:
`for i in 0 1; do kubectl exec web-$i -- chmod 755 /usr/share/nginx/html; done`

----- UNIT 29 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
kubectl delete statefulset web
```
UNIT TEXT:
<<<
```
statefulset.apps "web" deleted
```
>>>
Context after:
Examine the output of the `kubectl get` command running in the first terminal,
and wait for all of the Pods to transition to Terminating.

----- UNIT 30 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
In another terminal, watch the Pods in the StatefulSet:
UNIT TEXT:
<<<
```shell
kubectl get pod -l app=nginx -w
```
>>>
Context after:
The output is simular to:

----- UNIT 31 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```
UNIT TEXT:
<<<
```
web-0
web-1
```
>>>
Context after:
Even though you completely deleted the StatefulSet, and all of its Pods, the
Pods are recreated with their PersistentVolumes mounted, and `web-0` and
`web-1` continue to serve their hostnames.

----- UNIT 32 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: paragraph
Context before:
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     0/1       Pending   0          0s
web-0     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-1     0/1       Pending   0         0s
web-0     0/1       ContainerCreating   0         0s
web-1     0/1       ContainerCreating   0         0s
web-0     1/1       Running   0         10s
web-1     1/1       Running   0         10s
```
UNIT TEXT:
<<<
The StatefulSet controller launched both `web-0` and `web-1` at the same time.
>>>
Context after:
Keep the second terminal open, and, in another terminal window scale the
StatefulSet:

----- UNIT 33 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
In one terminal, watch the StatefulSet's Pods:
UNIT TEXT:
<<<
```shell
kubectl get pod -w -l app=nginx
```
>>>
Context after:
In a second terminal, use
[`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands/#delete) to delete all
the Pods in the StatefulSet:

----- UNIT 34 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Examining the Pod's Ordinal Index
Type: paragraph
UNIT TEXT:
<<<
Get the StatefulSet's Pods:
>>>
Context after:
```shell
kubectl get pods -l app=nginx
```

----- UNIT 35 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
UNIT TEXT:
<<<
Each Pod in a StatefulSet derives its hostname from the name of the StatefulSet
and the ordinal of the Pod. The pattern for the constructed hostname
is `$(statefulset name)-$(ordinal)`. The example above will create three Pods
named `web-0,web-1,web-2`.
A StatefulSet can use a [Headless Service](/docs/concepts/services-networking/service/#headless-services)
to control the domain of its Pods. The domain managed by this Service takes the form:
`$(service name).$(namespace).svc.cluster.local`, where "cluster.local" is the
cluster domain.
As each Pod is created, it gets a matching DNS subdomain, taking the form:
`$(podname).$(governing service domain)`, where the governing service is defined
by the `serviceName` field on the StatefulSet.
>>>
Context after:
Depending on how DNS is configured in your cluster, you may not be able to look up the DNS
name for a newly-run Pod immediately. This behavior can occur when other clients in the
cluster have already sent queries for the hostname of the Pod before it was created.
Negative caching (normal in DNS) means that the results of previous failed lookups are
remembered and reused, even after the Pod is running, for at least a few seconds.

----- UNIT 36 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: paragraph
Context before:
h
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
UNIT TEXT:
<<<
The StatefulSet controller scaled the number of replicas. As with
[StatefulSet creation](#ordered-pod-creation), the StatefulSet controller
created each Pod sequentially with respect to its ordinal index, and it
waited for each Pod's predecessor to be Running and Ready before launching the
subsequent Pod.
>>>

----- UNIT 37 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Components
Type: paragraph
UNIT TEXT:
<<<
The example below demonstrates the components of a StatefulSet.
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  ports:
  - port: 80
    name: web
  clusterIP: None
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: nginx # has to match .spec.template.metadata.labels
  serviceName: "nginx"
  replicas: 3 # by default is 1
  template:
    metadata:
      labels:
        app: nginx # has to match .spec.selector.matchLabels
    spec:
      terminationGracePeriodSeconds: 10
      containers:
      - name: nginx
        image: k8s.gc

----- UNIT 38 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Pod Identity > Stable Network ID
Type: paragraph
Context before:
- Query the Kubernetes API directly (for example, using a watch) rather than relying on DNS lookups.
- Decrease the time of caching in your Kubernetes DNS provider (typically this means editing the config map for CoreDNS, which currently caches for 30 seconds).
UNIT TEXT:
<<<
As mentioned in the [limitations](#limitations) section, you are responsible for
creating the [Headless Service](/docs/concepts/services-networking/service/#headless-services)
responsible for the network identity of the pods.
>>>
Context after:
Here are some examples of choices for Cluster Domain, Service name,
StatefulSet name, and how that affects the DNS names for the StatefulSet's Pods.

----- UNIT 39 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
In a second terminal, recreate the StatefulSet. Note that, unless
you deleted the `nginx` Service (which you should not have), you will see
an error indicating that the Service already exists.
UNIT TEXT:
<<<
```shell
kubectl apply -f web.yaml
```
>>>
Context after:
```
statefulset.apps/web created
service/nginx unchanged
```

----- UNIT 40 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
```
pod "web-0" deleted
pod "web-1" deleted
```
UNIT TEXT:
<<<
Examine the output of the `kubectl get` command in the first terminal, and wait
for all of the Pods to transition to Running and Ready.
>>>
Context after:
```shell
kubectl get pod -w -l app=nginx
```

Now answer with 40 JSON lines, n = 1..40.