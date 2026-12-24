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
{"batch": "batch_090", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_090". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees
Type: paragraph
Context before:
The StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of 0. This practice is unsafe and strongly discouraged. For further explanation, please refer to [force deleting StatefulSet Pods](/docs/tasks/run-application/force-delete-stateful-set-pod/).
UNIT TEXT:
<<<
When the nginx example above is created, three Pods will be deployed in the order
web-0, web-1, web-2. web-1 will not be deployed before web-0 is
[Running and Ready](/docs/concepts/workloads/pods/pod-lifecycle/), and web-2 will not be deployed until
web-1 is Running and Ready. If web-0 should fail, after web-1 is Running and Ready, but before
web-2 is launched, web-2 will not be launched until web-0 is successfully relaunched and
becomes Running and Ready.
>>>
Context after:
If a user were to scale the deployed example by patching the StatefulSet such that
`replicas=1`, web-2 would be terminated first. web-1 would not be terminated until web-2
is fully shutdown and deleted. If web-0 were to fail after web-2 has been terminated and
is completely shutdown, but prior to web-1's termination, web-1 would not be terminated
until web-0 is Running and Ready.

----- UNIT 2 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: paragraph
UNIT TEXT:
<<<
`Parallel` pod management tells the StatefulSet controller to launch or
terminate all Pods in parallel, and not to wait for Pods to become Running
and Ready or completely terminated prior to launching or terminating another
Pod.
>>>
Context after:
[[codenew file="application/web/web-parallel.yaml"]]

----- UNIT 3 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Ordered Pod Termination
Type: code_block
Context before:
```shell
kubectl get pvc -l app=nginx
```
UNIT TEXT:
<<<
```
NAME        STATUS    VOLUME                                     CAPACITY   ACCESSMODES   AGE
www-web-0   Bound     pvc-15c268c7-b507-11e6-932f-42010a800002   1Gi        RWO           13h
www-web-1   Bound     pvc-15c79307-b507-11e6-932f-42010a800002   1Gi        RWO           13h
www-web-2   Bound     pvc-e1125b27-b508-11e6-932f-42010a800002   1Gi        RWO           13h
www-web-3   Bound     pvc-e1176df6-b508-11e6-932f-42010a800002   1Gi        RWO           13h
www-web-4   Bound     pvc-e11bb5f8-b508-11e6-932f-42010a800002   1Gi        RWO           13h

```
>>>
Context after:
There are still five PersistentVolumeClaims and five PersistentVolumes.
When exploring a Pod's [stable storage](#writing-to-stable-storage), we saw that the PersistentVolumes mounted to the Pods of a StatefulSet are not deleted when the StatefulSet's Pods are deleted. This is still true when Pod deletion is caused by scaling the StatefulSet down.

----- UNIT 4 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: paragraph
Context before:
```
statefulset.apps/web scaled
```
UNIT TEXT:
<<<
Examine the output of the terminal where the `kubectl get` command is running.
>>>
Context after:
```
web-3     0/1       Pending   0         0s
web-3     0/1       Pending   0         0s
web-3     0/1       Pending   0         7s
web-3     0/1       ContainerCreating   0         7s
web-2     1/1       Running   0         10s
web-3     1/1       Running   0         26s
```

----- UNIT 5 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: paragraph
UNIT TEXT:
<<<
You can roll out a canary to test a modification by decrementing the `partition`
you specified [above](#staging-an-update).
>>>
Context after:
Patch the StatefulSet to decrement the partition:

----- UNIT 6 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
(and now exit the container shell: `exit`)
UNIT TEXT:
<<<
The CNAME of the headless service points to SRV records (one for each Pod that
is Running and Ready). The SRV records point to A record entries that
contain the Pods' IP addresses.
>>>
Context after:
In one terminal, watch the StatefulSet's Pods:

----- UNIT 7 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
```shell
kubectl get pods -l app=nginx
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          6m
web-1     1/1       Running   0          7m
web-2     1/1       Running   0          5m
```
>>>
Context after:
Even though `web` has been deleted, all of the Pods are still Running and Ready.
Delete `web-0`:

----- UNIT 8 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
```shell
kubectl delete pod web-1
```
UNIT TEXT:
<<<
```
pod "web-1" deleted
```
>>>
Context after:
Wait for the `web-1` Pod to be Running and Ready.

----- UNIT 9 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update
Type: code_block
Context before:
In one terminal window, patch the `web` StatefulSet to change the container
image again:
UNIT TEXT:
<<<
```shell
kubectl patch statefulset web --type='json' -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/image", "value":"gcr.io/google_containers/nginx-slim:0.8"}]'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 10 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Objectives
Type: paragraph
Context before:
StatefulSets are intended to be used with stateful applications and distributed
systems. However, the administration of stateful applications and
distributed systems on Kubernetes is a broad, complex topic. In order to
demonstrate the basic features of a StatefulSet, and not to conflate the former
topic with the latter, you will deploy a simple web application using a StatefulSet.
UNIT TEXT:
<<<
After this tutorial, you will be familiar with the following.
>>>
Context after:
* How to create a StatefulSet
* How a StatefulSet manages its Pods
* How to delete a StatefulSet
* How to scale a StatefulSet
* How to update a StatefulSet's Pods

----- UNIT 11 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Cleaning up
Type: paragraph
UNIT TEXT:
<<<
You should have two terminals open, ready for you to run `kubectl` commands as
part of cleanup.
>>>
Context after:
```shell
kubectl delete sts web
# sts is an abbreviation for statefulset
```

----- UNIT 12 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Components
Type: list
Context before:
In the above example:
UNIT TEXT:
<<<
* A Headless Service, named `nginx`, is used to control the network domain.
* The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
* The `volumeClaimTemplates` will provide stable storage using [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) provisioned by a PersistentVolume Provisioner.
>>>
Context after:
The name of a StatefulSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

----- UNIT 13 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
```shell
kubectl delete statefulset web --cascade=false
```
UNIT TEXT:
<<<
```
statefulset.apps "web" deleted
```
>>>
Context after:
Get the Pods, to examine their status:

----- UNIT 14 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: code_block
Context before:
```shell
kubectl delete service nginx
```
UNIT TEXT:
<<<
```
service "nginx" deleted
```
>>>
Context after:
Recreate the StatefulSet and headless Service one more time:

----- UNIT 15 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Before you begin
Type: paragraph
Context before:
* [Pods](/docs/concepts/workloads/pods/)
* [Cluster DNS](/docs/concepts/services-networking/dns-pod-service/)
* [Headless Services](/docs/concepts/services-networking/service/#headless-services)
* [PersistentVolumes](/docs/concepts/storage/persistent-volumes/)
* [PersistentVolume Provisioning](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/persistent-volume-provisioning/)
* [StatefulSets](/docs/concepts/workloads/controllers/statefulset/)
* The [kubectl](/docs/reference/kubectl/kubectl/) command line tool
UNIT TEXT:
<<<
Note:
This tutorial assumes that your cluster is configured to dynamically provision
PersistentVolumes. If your cluster is not configured to do so, you
will have to manually provision two 1 GiB volumes prior to starting this
tutorial.
>>>

----- UNIT 16 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Components
Type: paragraph
Context before:
y default is 1
  template:
    metadata:
      labels:
        app: nginx # has to match .spec.selector.matchLabels
    spec:
      terminationGracePeriodSeconds: 10
      containers:
      - name: nginx
        image: k8s.gcr.io/nginx-slim:0.8
        ports:
        - containerPort: 80
          name: web
        volumeMounts:
        - name: www
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates:
  - metadata:
      name: www
    spec:
      accessModes: [ "ReadWriteOnce" ]
      storageClassName: "my-storage-class"
      resources:
        requests:
          storage: 1Gi
```
UNIT TEXT:
<<<
In the above example:
>>>
Context after:
* A Headless Service, named `nginx`, is used to control the network domain.
* The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
* The `volumeClaimTemplates` will provide stable storage using [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) provisioned by a PersistentVolume Provisioner.

----- UNIT 17 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
Patch the StatefulSet again to change the container's image:
UNIT TEXT:
<<<
```shell
kubectl patch statefulset web --type='json' -p='[{"op": "replace", "path": "/spec/template/spec/containers/0/image", "value":"k8s.gcr.io/nginx-slim:0.7"}]'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 18 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: code_block
Context before:
```shell
kubectl scale sts web --replicas=5
```
UNIT TEXT:
<<<
```
statefulset.apps/web scaled
```
>>>
Context after:
Examine the output of the `kubectl get` command in the first terminal, and wait
for the three additional Pods to transition to Running and Ready.

----- UNIT 19 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Objectives
Type: paragraph
UNIT TEXT:
<<<
StatefulSets are intended to be used with stateful applications and distributed
systems. However, the administration of stateful applications and
distributed systems on Kubernetes is a broad, complex topic. In order to
demonstrate the basic features of a StatefulSet, and not to conflate the former
topic with the latter, you will deploy a simple web application using a StatefulSet.
>>>
Context after:
After this tutorial, you will be familiar with the following.

----- UNIT 20 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Cascading Delete
Type: paragraph
Context before:
As you saw in the [Scaling Down](#scaling-down) section, the Pods
are terminated one at a time, with respect to the reverse order of their ordinal
indices. Before terminating a Pod, the StatefulSet controller waits for
the Pod's successor to be completely terminated.
UNIT TEXT:
<<<
Note:
Although a cascading delete removes a StatefulSet together with its Pods,
the cascade does not delete the headless Service associated with the StatefulSet.
You must delete the `nginx` Service manually.
>>>
Context after:
```shell
kubectl delete service nginx
```

----- UNIT 21 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: paragraph
Context before:
```
statefulset.apps/web patched
```
UNIT TEXT:
<<<
Delete a Pod in the StatefulSet:
>>>
Context after:
```shell
kubectl delete pod web-2
```

----- UNIT 22 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
(and now exit the container shell: `exit`)
UNIT TEXT:
<<<
The Pods' ordinals, hostnames, SRV records, and A record names have not changed,
but the IP addresses associated with the Pods may have changed. In the cluster
used for this tutorial, they have. This is why it is important not to configure
other applications to connect to Pods in a StatefulSet by IP address.
>>>
Context after:
If you need to find and connect to the active members of a StatefulSet, you
should query the CNAME of the headless Service
(`nginx.default.svc.cluster.local`). The SRV records associated with the
CNAME will contain only the Pods in the StatefulSet that are Running and
Ready.

----- UNIT 23 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: code_block
Context before:
```shell
kubectl apply -f web.yaml
```
UNIT TEXT:
<<<
```
statefulset.apps/web created
service/nginx unchanged
```
>>>
Context after:
Ignore the error. It only indicates that an attempt was made to create the _nginx_
headless Service even though that Service already exists.

----- UNIT 24 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Up
Type: paragraph
Context before:
```shell
kubectl get pods -w -l app=nginx
```
UNIT TEXT:
<<<
In another terminal window, use `kubectl scale` to scale the number of replicas
to 5:
>>>
Context after:
```shell
kubectl scale sts web --replicas=5
```

----- UNIT 25 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Using StatefulSets
Type: paragraph
UNIT TEXT:
<<<
StatefulSets are valuable for applications that require one or more of the
following.
>>>
Context after:
* Stable, unique network identifiers.
* Stable, persistent storage.
* Ordered, graceful deployment and scaling.
* Ordered, automated rolling updates.

----- UNIT 26 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees > Pod Management Policies > Parallel Pod Management
Type: paragraph
UNIT TEXT:
<<<
`Parallel` pod management tells the StatefulSet controller to launch or
terminate all Pods in parallel, and to not wait for Pods to become Running
and Ready or completely terminated prior to launching or terminating another
Pod. This option only affects the behavior for scaling operations. Updates are not
affected.
>>>

----- UNIT 27 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Creating a StatefulSet
Type: code_block
Context before:
```shell
kubectl get service nginx
```
UNIT TEXT:
<<<
```
NAME      TYPE         CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
nginx     ClusterIP    None         <none>        80/TCP    12s
```
>>>
Context after:
...then get the `web` StatefulSet, to verify that both were created successfully:

----- UNIT 28 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Staging an Update
Type: code_block
Context before:
Patch the `web` StatefulSet to add a partition to the `updateStrategy` field:
UNIT TEXT:
<<<
```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate","rollingUpdate":{"partition":3}}}}'
```
>>>
Context after:
```
statefulset.apps/web patched
```

----- UNIT 29 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Creating a StatefulSet > Ordered Pod Creation
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Notice that the `web-1` Pod is not launched until the `web-0` Pod is
_Running_ (see [Pod Phase](/docs/concepts/workloads/pods/pod-lifecycle/#pod-phase))
and _Ready_ (see `type` in [Pod Conditions](/docs/concepts/workloads/pods/pod-lifecycle/#pod-conditions)).
>>>

----- UNIT 30 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: code_block
Context before:
then, run:
UNIT TEXT:
<<<
```
kubectl run -i --tty --image busybox:1.28 dns-test --restart=Never --rm /bin/sh
```
>>>
Context after:
which starts a new shell.
In that new shell, run:

----- UNIT 31 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
```shell
for i in 0 1; do kubectl exec "web-$i" -- sh -c 'echo "$(hostname)" > /usr/share/nginx/html/index.html'; done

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
Note:
If you instead see **403 Forbidden** responses for the above curl command,
you will need to fix the permissions of the directory mounted by the `volumeMounts`
(due to a [bug when using hostPath volumes](https://github.com/kubernetes/kubernetes/issues/2630)),
by running:

----- UNIT 32 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Components
Type: paragraph
Context before:
* A Headless Service, named `nginx`, is used to control the network domain.
* The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
* The `volumeClaimTemplates` will provide stable storage using [PersistentVolumes](/docs/concepts/storage/persistent-volumes/) provisioned by a PersistentVolume Provisioner.
UNIT TEXT:
<<<
The name of a StatefulSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>

----- UNIT 33 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
```
pod "web-0" deleted
pod "web-1" deleted
```
UNIT TEXT:
<<<
Wait for the StatefulSet to restart them, and for both Pods to transition to
Running and Ready:
>>>
Context after:
```shell
kubectl get pod -w -l app=nginx
```

----- UNIT 34 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: paragraph
Context before:
```
statefulset.apps/web patched
```
UNIT TEXT:
<<<
Wait for `web-2` to be Running and Ready.
>>>
Context after:
```shell
kubectl get pod -l app=nginx -w
```

----- UNIT 35 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Updating StatefulSets > Rolling Update > Rolling Out a Canary
Type: code_block
Context before:
```shell
kubectl get pod web-2 --template '{{range $i, $c := .spec.containers}}{{$c.image}}{{end}}'
```
UNIT TEXT:
<<<
```
k8s.gcr.io/nginx-slim:0.7

```
>>>
Context after:
When you changed the `partition`, the StatefulSet controller automatically
updated the `web-2` Pod because the Pod's ordinal was greater than or equal to
the `partition`.

----- UNIT 36 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: code_block
Context before:
Verify the web servers continue to serve their hostnames:
UNIT TEXT:
<<<
```
for i in 0 1; do kubectl exec -i -t "web-$i" -- curl http://localhost/; done
```
>>>
Context after:
```
web-0
web-1
```

----- UNIT 37 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Using Stable Network Identities
Type: paragraph
Context before:
```shell
kubectl run -i --tty --image busybox:1.28 dns-test --restart=Never --rm
```
UNIT TEXT:
<<<
which starts a new shell. In that new shell, run:
>>>
Context after:
```shell
# Run this in the dns-test container shell
nslookup web-0.nginx
```

----- UNIT 38 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Examining the Pod's Ordinal Index
Type: code_block
Context before:
Get the StatefulSet's Pods:
UNIT TEXT:
<<<
```shell
kubectl get pods -l app=nginx
```
>>>
Context after:
```
NAME      READY     STATUS    RESTARTS   AGE
web-0     1/1       Running   0          1m
web-1     1/1       Running   0          1m
```

----- UNIT 39 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Scaling a StatefulSet > Scaling Down
Type: code_block
Context before:
Wait for `web-4` and `web-3` to transition to Terminating.
UNIT TEXT:
<<<
```shell
kubectl get pods -w -l app=nginx
```
>>>
Context after:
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
web-3     1/1       Terminating   

----- UNIT 40 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
The StatefulSet controller created two
PersistentVolumeClaims
that are bound to two
PersistentVolumes.
UNIT TEXT:
<<<
As the cluster used in this tutorial is configured to dynamically provision PersistentVolumes,
the PersistentVolumes were created and bound automatically.
>>>
Context after:
The NGINX webserver, by default, serves an index file from
`/usr/share/nginx/html/index.html`. The `volumeMounts` field in the
StatefulSet's `spec` ensures that the `/usr/share/nginx/html` directory is
backed by a PersistentVolume.

Now answer with 40 JSON lines, n = 1..40.