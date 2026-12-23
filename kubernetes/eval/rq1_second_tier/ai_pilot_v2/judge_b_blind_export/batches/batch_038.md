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
{"batch": "batch_038", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_038". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: By default, pod deletes are graceful with a grace period of 30 seconds.
Old value: 30 seconds
New value: 90 seconds

WHAT THE INCOMING DOCUMENT SAYS
~~~~
By default, pod deletes are graceful with a grace period of 90 seconds. A Pod
can set its own value with the `terminationGracePeriodSeconds` field, and the
`--grace-period` option of `kubectl delete` can override it for a single operation.
~~~~

----- UNIT 1 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Graceful Node Shutdown
Type: paragraph
Context before:
* `ShutdownGracePeriod`:
  * Specifies the total duration that the node should delay the shutdown by. This is the total grace period for pod termination for both regular and [critical pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/#marking-pod-as-critical).
* `ShutdownGracePeriodCriticalPods`:
  * Specifies the duration used to terminate [critical pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/#marking-pod-as-critical) during a node shutdown. This should be less than `ShutdownGracePeriod`.
UNIT TEXT:
<<<
For example, if `ShutdownGracePeriod=30s`, and `ShutdownGracePeriodCriticalPods=10s`, kubelet will delay the node shutdown by 30 seconds. During the shutdown, the first 20 (30-10) seconds would be reserved for gracefully terminating normal pods, and the last 10 seconds would be reserved for terminating [critical pods](/docs/tasks/administer-cluster/guaranteed-scheduling-critical-addon-pods/#marking-pod-as-critical).
>>>

----- UNIT 2 -----
Page: tasks/administer-cluster/ip-masq-agent.md
Section: IP Masquerade Agent User Guide > IP Masquerade Agent User Guide > **Key Terms**
Type: list
Context before:
The agent configuration file must be written in YAML or JSON syntax, and may contain three optional keys:
UNIT TEXT:
<<<
* **nonMasqueradeCIDRs:** A list of strings in [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation that specify the non-masquerade ranges.
* **masqLinkLocal:** A Boolean (true / false) which indicates whether to masquerade traffic to the link local prefix 169.254.0.0/16. False by default.
* **resyncInterval:** A time interval at which the agent attempts to reload config from disk. For example: '30s', where 's' means seconds, 'ms' means milliseconds, etc...
>>>
Context after:
Traffic to 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16) ranges will NOT be masqueraded. Any other traffic (assumed to be internet) will be masqueraded. An example of a local destination from a pod could be its Node's IP address as well as another node's address or one of the IP addresses in Cluster's IP range. Any other traffic will be masqueraded by default. The below entries show the default set of rules that are applied by the ip-masq-agent:

----- UNIT 3 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods > Forced Pod termination
Type: paragraph
Context before:
Setting the grace period to `0` forcibly and immediately deletes the Pod from the API
server. If the pod was still running on a node, that forcible deletion triggers the kubelet to
begin immediate cleanup.
UNIT TEXT:
<<<
Note:
You must specify an additional flag `--force` along with `--grace-period=0` in order to perform force deletions.
>>>
Context after:
When a force deletion is performed, the API server does not wait for confirmation
from the kubelet that the Pod has been terminated on the node it was running on. It
removes the Pod in the API immediately so a new Pod can be created with the same
name. On the node, Pods that are set to terminate immediately will still be given
a small grace period before being force killed.

----- UNIT 4 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: paragraph
Context before:
```shell
kubectl delete pods <pod> --grace-period=0 --force
```
UNIT TEXT:
<<<
If you're using any version of kubectl <= 1.4, you should omit the `--force` option and use:
>>>
Context after:
```shell
kubectl delete pods <pod> --grace-period=0
```

----- UNIT 5 -----
Page: tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md
Section: Configure Liveness, Readiness and Startup Probes > Define a liveness command
Type: paragraph
Context before:
```shell
/bin/sh -c "touch /tmp/healthy; sleep 30; rm -rf /tmp/healthy; sleep 600"
```
UNIT TEXT:
<<<
For the first 30 seconds of the container's life, there is a `/tmp/healthy` file.
So during the first 30 seconds, the command `cat /tmp/healthy` returns a success
code. After 30 seconds, `cat /tmp/healthy` returns a failure code.
>>>
Context after:
Create the Pod:

----- UNIT 6 -----
Page: concepts/configuration/pod-priority-preemption.md
Section: Pod Priority and Preemption > Troubleshooting > Pods are preempted, but the preemptor is not scheduled
Type: paragraph
UNIT TEXT:
<<<
When pods are preempted, they receive their requested graceful termination
period, which is by default 30 seconds. If the victim Pods do not terminate within
this period, they are forcibly terminated. Once all the victims go away, the
preemptor Pod can be scheduled.
>>>
Context after:
While the preemptor Pod is waiting for the victims to go away, a higher priority
Pod may be created that fits on the same Node. In this case, the scheduler will
schedule the higher priority Pod instead of the preemptor.

----- UNIT 7 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: list
Context before:
Kubernetes (versions 1.5 or newer) will not delete Pods just because a Node is unreachable.
The Pods running on an unreachable Node enter the 'Terminating' or 'Unknown' state after a
[timeout](/docs/concepts/architecture/nodes/#node-condition).
Pods may also enter these states when the user attempts graceful deletion of a Pod
on an unreachable Node.
The only ways in which a Pod in such a state can be removed from the apiserver are as follows:
UNIT TEXT:
<<<
* The Node object is deleted (either by you, or by the [Node Controller](/docs/concepts/architecture/nodes/)).
* The kubelet on the unresponsive Node starts responding, kills the Pod and removes the entry from the apiserver.
* Force deletion of the Pod by the user.
>>>
Context after:
The recommended best practice is to use the first or second approach. If a Node is confirmed to be dead (e.g. permanently disconnected from the network, powered down, etc), then delete the Node object. If the Node is suffering from a network partition, then try to resolve this or wait for it to resolve. When the partition heals, the kubelet will complete the deletion of the Pod and free up its name in the apiserver.

----- UNIT 8 -----
Page: concepts/containers/container-lifecycle-hooks.md
Section: Container Lifecycle Hooks > Container hooks
Type: paragraph
Context before:
There are two hooks that are exposed to Containers:
UNIT TEXT:
<<<
`PostStart`
>>>
Context after:
This hook is executed immediately after a container is created.
However, there is no guarantee that the hook will execute before the container ENTRYPOINT.
No parameters are passed to the handler.

----- UNIT 9 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: paragraph
Context before:
```shell
kubectl delete pods <pod>
```
UNIT TEXT:
<<<
For the above to lead to graceful termination, the Pod **must not** specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0. The practice of setting a
`pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged
for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
[shuts down gracefully](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
before the kubelet deletes the name from the apiserver.
>>>
Context after:
Kubernetes (versions 1.5 or newer) will not delete Pods just because a Node is unreachable.
The Pods running on an unreachable Node enter the 'Terminating' or 'Unknown' state after a
[timeout](/docs/concepts/architecture/nodes/#node-condition).
Pods may also enter these states when the user attempts graceful deletion of a Pod
on an unreachable Node.
The only ways in which a Pod in such a state can be removed from the apiserver are as follows:

----- UNIT 10 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods > Forced Pod termination
Type: paragraph
Context before:
By default, all deletes are graceful within 30 seconds. The `kubectl delete` command supports
the `--grace-period=<seconds>` option which allows you to override the default and specify your
own value.
UNIT TEXT:
<<<
Setting the grace period to `0` forcibly and immediately deletes the Pod from the API
server. If the pod was still running on a node, that forcible deletion triggers the kubelet to
begin immediate cleanup.
>>>
Context after:
Note:
You must specify an additional flag `--force` along with `--grace-period=0` in order to perform force deletions.

----- UNIT 11 -----
Page: tasks/administer-cluster/nodelocaldns.md
Section: Using NodeLocal DNSCache in Kubernetes clusters > Motivation
Type: list
UNIT TEXT:
<<<
* With the current DNS architecture, it is possible that Pods with the highest DNS QPS have to reach out to a different node, if there is no local kube-dns/CoreDNS instance.
Having a local cache will help improve the latency in such scenarios.

* Skipping iptables DNAT and connection tracking will help reduce [conntrack races](https://github.com/kubernetes/kubernetes/issues/56903) and avoid UDP DNS entries filling up conntrack table.

* Connections from local caching agent to kube-dns service can be upgraded to TCP. TCP conntrack entries will be removed on connection close in contrast with UDP entries that have to timeout ([default](https://www.kernel.org/doc/Documentation/networking/nf_conntrack-sysctl.txt) `nf_conntrack_udp_timeout` is 30 seconds)

* Upgrading DNS queries from UDP to TCP would reduce tail latency attributed to dropped UDP packets and DNS timeouts usually up to 30s (3 retries + 10s timeout). Since the nodelocal cache listens for UDP DNS queries, applications don't need to be changed.

* Metrics & visibility into dns requests at a node level.

* Negative caching can be re-enabled, thereby reducing number of queries to kube-dns service.
>>>

----- UNIT 12 -----
Page: concepts/containers/container-lifecycle-hooks.md
Section: Container Lifecycle Hooks > Container hooks > Hook handler implementations
Type: list
Context before:
Containers can access a hook by implementing and registering a handler for that hook.
There are two types of hook handlers that can be implemented for Containers:
UNIT TEXT:
<<<
* Exec - Executes a specific command, such as `pre-stop.sh`, inside the cgroups and namespaces of the Container.
Resources consumed by the command are counted against the Container.
* HTTP - Executes an HTTP request against a specific endpoint on the Container.
>>>

----- UNIT 13 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods
Type: paragraph
UNIT TEXT:
<<<
You can perform a graceful pod deletion with the following command:
>>>
Context after:
```shell
kubectl delete pods <pod>
```

----- UNIT 14 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Soft Eviction Thresholds
Type: paragraph
Context before:
A soft eviction threshold pairs an eviction threshold with a required
administrator-specified grace period. No action is taken by the `kubelet`
to reclaim resources associated with the eviction signal until that grace
period has been exceeded. If no grace period is provided, the `kubelet`
returns an error on startup.
UNIT TEXT:
<<<
In addition, if a soft eviction threshold has been met, an operator can
specify a maximum allowed Pod termination grace period to use when evicting
pods from the node. If specified, the `kubelet` uses the lesser value among
the `pod.Spec.TerminationGracePeriodSeconds` and the max allowed grace period.
If not specified, the `kubelet` kills Pods immediately with no graceful
termination.
>>>
Context after:
To configure soft eviction thresholds, the following flags are supported:

----- UNIT 15 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Create a Pod with a Seccomp profile for syscall auditing
Type: code_block
Context before:
```
kubectl get pod/audit-pod
```
UNIT TEXT:
<<<
```
NAME        READY   STATUS    RESTARTS   AGE
audit-pod   1/1     Running   0          30s
```
>>>
Context after:
In order to be able to interact with this endpoint exposed by this
container,create a NodePort Service that allows access to the endpoint from
inside the kind control plane container.

----- UNIT 16 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Thresholds > Soft Eviction Thresholds
Type: paragraph
UNIT TEXT:
<<<
A soft eviction threshold pairs an eviction threshold with a required
administrator-specified grace period. No action is taken by the `kubelet`
to reclaim resources associated with the eviction signal until that grace
period has been exceeded. If no grace period is provided, the `kubelet`
returns an error on startup.
>>>
Context after:
In addition, if a soft eviction threshold has been met, an operator can
specify a maximum allowed Pod termination grace period to use when evicting
pods from the node. If specified, the `kubelet` uses the lesser value among
the `pod.Spec.TerminationGracePeriodSeconds` and the max allowed grace period.
If not specified, the `kubelet` kills Pods immediately with no graceful
termination.

----- UNIT 17 -----
Page: concepts/workloads/pods/disruptions.md
Section: Disruptions > Pod disruption budgets
Type: paragraph
Context before:
Pods which are deleted or unavailable due to a rolling upgrade to an application do count
against the disruption budget, but workload resources (such as Deployment and StatefulSet)
are not limited by PDBs when doing rolling upgrades. Instead, the handling of failures
during application updates is configured in the spec for the specific workload resource.
UNIT TEXT:
<<<
When a pod is evicted using the eviction API, it is gracefully
[terminated](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination), honoring the
`terminationGracePeriodSeconds` setting in its [PodSpec](/docs/reference/generated/kubernetes-api/[[param "version"]]/#podspec-v1-core).)
>>>

----- UNIT 18 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods
Type: list
Context before:
An example flow:
UNIT TEXT:
<<<
1. You use the `kubectl` tool to manually delete a specific Pod, with the default grace period
   (30 seconds).
1. The Pod in the API server is updated with the time beyond which the Pod is considered "dead"
   along with the grace period.
   If you use `kubectl describe` to check on the Pod you're deleting, that Pod shows up as
   "Terminating".
   On the node where the Pod is running: as soon as the kubelet sees that a Pod has been marked
   as terminating (a graceful shutdown duration has been set), the kubelet begins the local Pod
   shutdown process.
   1. If one of the Pod's containers has defined a `preStop`
      [hook](/docs/concepts/containers/container-lifecycle-hooks/#hook-details), the kubelet
      runs that hook inside of the container. If the `preStop` hook is still running after the
      grace period expires, the kubelet requests a small, one-off grace period extension of 2
      seconds.
      Note:
      If the `preStop` hook needs longer to complete than the default grace period allows,
      you must modify `terminationGracePeriodSeconds` to suit this.

   1. The kubelet triggers the container runtime to send a TERM signal to process 1 inside each
      container.
      Note:
      The containers in the Pod receive the TERM signal at different times and in an arbitrary
      order. If the order of shutdowns matters, consider using a `preStop` hook to synchronize.

1. At the same time as the kubelet is starting graceful shutdown, the control plane removes that
   shutting-down Pod from Endpoints (and, if enabled, EndpointSlice) objects where these represent
   a Service with a configured
   selector.
   ReplicaSets and other workload resources
   no longer treat the shutting-down Pod as a valid, in-service replica. Pods that shut down slowly
   cannot continue to serve traffic as load balancers (like the service proxy) remove the Pod from
   the list of endpoints as soon as the termination grace period _begins_.
1. When the grace period expires, the kubelet triggers forcible shutdown. The container runtime sends
   `SIGKILL` to any processes still running in any container in the Pod.
   The kubelet also cleans up a hidden `pause` container if that container runtime uses one.
1. The kubelet triggers forcible removal of Pod object from the API server, by setting grace period
   to 0 (immediate deletion).
1. The API server deletes the Pod's API object, which is then no longer visible from any client.
>>>

----- UNIT 19 -----
Page: tasks/run-application/delete-stateful-set.md
Section: Delete a StatefulSet > Deleting a StatefulSet > Complete deletion of a StatefulSet
Type: code_block
Context before:
To simply delete everything in a StatefulSet, including the associated pods, you can run a series of commands similar to the following:
UNIT TEXT:
<<<
```shell
grace=$(kubectl get pods <stateful-set-pod> --template '{{.spec.terminationGracePeriodSeconds}}')
kubectl delete statefulset -l app=myapp
sleep $grace
kubectl delete pvc -l app=myapp

```
>>>
Context after:
In the example above, the Pods have the label `app=myapp`; substitute your own label as appropriate.

----- UNIT 20 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: code_block
Context before:
If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:
UNIT TEXT:
<<<
```shell
kubectl patch pod <pod> -p '{"metadata":{"finalizers":null}}'
```
>>>
Context after:
Always perform force deletion of StatefulSet Pods carefully and with complete knowledge of the risks involved.

----- UNIT 21 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: paragraph
Context before:
```shell
kubectl delete pods <pod> --grace-period=0
```
UNIT TEXT:
<<<
If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:
>>>
Context after:
```shell
kubectl patch pod <pod> -p '{"metadata":{"finalizers":null}}'
```

----- UNIT 22 -----
Page: tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md
Section: Configure Liveness, Readiness and Startup Probes > Define a liveness command
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/probe/exec-liveness.yaml
```
UNIT TEXT:
<<<
Within 30 seconds, view the Pod events:
>>>
Context after:
```shell
kubectl describe pod liveness-exec
```

----- UNIT 23 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: paragraph
UNIT TEXT:
<<<
Force deletions **do not** wait for confirmation from the kubelet that the Pod has been terminated. Irrespective of whether a force deletion is successful in killing a Pod, it will immediately free up the name from the apiserver. This would let the StatefulSet controller create a replacement Pod with that same identity; this can lead to the duplication of a still-running Pod, and if said Pod can still communicate with the other members of the StatefulSet, will violate the at most one semantics that StatefulSet is designed to guarantee.
>>>
Context after:
When you force delete a StatefulSet pod, you are asserting that the Pod in question will never again make contact with other Pods in the StatefulSet and its name can be safely freed up for a replacement to be created.

----- UNIT 24 -----
Page: tasks/access-application-cluster/create-external-load-balancer.md
Section: Create an External Load Balancer > Finding your IP address
Type: code_block
Context before:
You can find the IP address created for your service by getting the service
information through `kubectl`:
UNIT TEXT:
<<<
```bash
kubectl describe services example-service
```
>>>
Context after:
which should produce output like this:

----- UNIT 25 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Container probes > When should you use a startup probe?
Type: paragraph
Context before:
Startup probes are useful for Pods that have containers that take a long time to
come into service. Rather than set a long liveness interval, you can configure
a separate configuration for probing the container as it starts up, allowing
a time longer than the liveness interval would allow.
UNIT TEXT:
<<<
If your container usually starts in more than
`initialDelaySeconds + failureThreshold × periodSeconds`, you should specify a
startup probe that checks the same endpoint as the liveness probe. The default for
`periodSeconds` is 30s. You should then set its `failureThreshold` high enough to
allow the container to start, without changing the default values of the liveness
probe. This helps to protect against deadlocks.
>>>

----- UNIT 26 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods
Type: paragraph
Context before:
Typically, the container runtime sends a TERM signal to the main process in each
container. Many container runtimes respect the `STOPSIGNAL` value defined in the container
image and send this instead of TERM.
Once the grace period has expired, the KILL signal is sent to any remaining
processes, and the Pod is then deleted from the
API Server. If the kubelet or the
container runtime's management service is restarted while waiting for processes to terminate, the
cluster retries from the start including the full original grace period.
UNIT TEXT:
<<<
An example flow:
>>>
Context after:
1. You use the `kubectl` tool to manually delete a specific Pod, with the default grace period
   (30 seconds).
1. The Pod in the API server is updated with the time beyond which the Pod is considered "dead"
   along with the grace period.
   If you use `kubectl describe` to check on the Pod you're deleting, that Pod shows up as
   "Terminating".
   On the node where the Pod is running: as soon as the kubelet sees that a Pod has been marked
   as terminating (a graceful shutdown duration has been set), the kubelet begins the local Pod
   shutdown process.
   1. If one of the Pod's containers h

----- UNIT 27 -----
Page: concepts/policy/resource-quotas.md
Section: Resource Quotas > Viewing and Setting Quotas
Type: code_block
Context before:
```shell
kubectl get quota --namespace=myspace
```
UNIT TEXT:
<<<
```
NAME                    AGE
compute-resources       30s
object-counts           32s
```
>>>
Context after:
```shell
kubectl describe quota compute-resources --namespace=myspace
```

----- UNIT 28 -----
Page: tasks/run-application/force-delete-stateful-set-pod.md
Section: Force Delete StatefulSet Pods > Delete Pods > Force Deletion
Type: code_block
Context before:
If you're using any version of kubectl <= 1.4, you should omit the `--force` option and use:
UNIT TEXT:
<<<
```shell
kubectl delete pods <pod> --grace-period=0
```
>>>
Context after:
If even after these commands the pod is stuck on `Unknown` state, use the following command to remove the pod from the cluster:

----- UNIT 29 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Working with ReplicationControllers > Deleting just a ReplicationController
Type: paragraph
Context before:
You can delete a ReplicationController without affecting any of its pods.
UNIT TEXT:
<<<
Using kubectl, specify the `--cascade=false` option to [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete).
>>>
Context after:
When using the REST API or go client library, simply delete the ReplicationController object.

----- UNIT 30 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Termination of Pods
Type: paragraph
Context before:
The design aim is for you to be able to request deletion and know when processes
terminate, but also be able to ensure that deletes eventually complete.
When you request deletion of a Pod, the cluster records and tracks the intended grace period
before the Pod is allowed to be forcefully killed. With that forceful shutdown tracking in
place, the kubelet attempts graceful
shutdown.
UNIT TEXT:
<<<
Typically, the container runtime sends a TERM signal to the main process in each
container. Many container runtimes respect the `STOPSIGNAL` value defined in the container
image and send this instead of TERM.
Once the grace period has expired, the KILL signal is sent to any remaining
processes, and the Pod is then deleted from the
API Server. If the kubelet or the
container runtime's management service is restarted while waiting for processes to terminate, the
cluster retries from the start including the full original grace period.
>>>
Context after:
An example flow:

----- UNIT 31 -----
Page: tasks/debug-application-cluster/debug-application-introspection.md
Section: Application Introspection and Debugging > Example: debugging Pending Pods
Type: code_block
Context before:
```shell
kubectl get pod nginx-deployment-1006230814-6winp -o yaml
```
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Pod
metadata:
  annotations:
    kubernetes.io/created-by: |
      {"kind":"SerializedReference","apiVersion":"v1","reference":{"kind":"ReplicaSet","namespace":"default","name":"nginx-deployment-1006230814","uid":"4c84c175-f161-11e5-9a78-42010af00005","apiVersion":"extensions","resourceVersion":"133434"}}
  creationTimestamp: 2016-03-24T01:39:50Z
  generateName: nginx-deployment-1006230814-
  labels:
    app: nginx
    pod-template-hash: "1006230814"
  name: nginx-deployment-1006230814-6winp
  namespace: default
  resourceVersion: "133447"
  uid: 4c879808-f161-11e5-9a78-42010af00005
spec:
  containers:
  - image: nginx
    imagePullPolicy: Always
    name: nginx
    ports:
    - containerPort: 80
      protocol: TCP
    resources:
      limits:
        cpu: 500m
        memory: 128Mi
      requests:
        cpu: 500m
        memory: 128Mi
    terminationMessagePath: /dev/termination-log
    volumeMounts:
    - mountPath: /var/run/secrets/kubernetes.io/serviceaccount
      name: default-token-4bcbi
      readOnly: true
  dnsPolicy: ClusterFirst
  nodeName: kubernetes-node-wul5
  restartPolicy: Always
  securityContext: {}
  serviceAccount: default
  serviceAccountName: default
  terminationGracePeriodSeconds: 30
  volumes:
  - name: default-token-4bcbi
    secret:
      secretName: default-token-4bcbi
status:
  conditions:
  - lastProbeTime: null
    lastTransitionTime: 2016-03-24T01:39:51Z
    status: "True"
    type: Ready
  containerStatuses:
  - containerID: docker://90315cc9f513c724e9957a4788d3e625a078de84750f244a40f97ae355eb1149
    image: nginx
    imageID: docker://6f62f48c4e55d700cf3eb1b5e33fa051802986b77b874cc351cce539e5163707
    lastState: {}
    name: nginx
    ready: true
    restartCount: 0
    state:
      running:
        startedAt: 2016-03-24T01:39:51Z
  hostIP: 10.240.0.9
  phase: Running
  podIP: 10.244.0.6
  startTime: 2016-03-24T01:39:49Z
```
>>>

----- UNIT 32 -----
Page: tasks/debug-application-cluster/crictl.md
Section: Debugging Kubernetes nodes with crictl > Example crictl commands > Start a container
Type: paragraph
Context before:
```shell
crictl ps
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
CONTAINER ID        IMAGE               CREATED              STATE               NAME                ATTEMPT
3e025dd50a72d       busybox             About a minute ago   Running             busybox             0
```

----- UNIT 33 -----
Page: concepts/containers/container-lifecycle-hooks.md
Section: Container Lifecycle Hooks > Container hooks > Hook handler execution
Type: paragraph
Context before:
ll be `Terminating` and remain there until the Pod is
killed after its `terminationGracePeriodSeconds` expires.
This grace period applies to the total time it takes for both
the `PreStop` hook to execute and for the Container to stop normally.
If, for example, `terminationGracePeriodSeconds` is 60, and the hook
takes 55 seconds to complete, and the Container takes 10 seconds to stop
normally after receiving the signal, then the Container will be killed
before it can stop normally, since `terminationGracePeriodSeconds` is
less than the total time (55+10) it takes for these two things to happen.
UNIT TEXT:
<<<
If either a `PostStart` or `PreStop` hook fails,
it kills the Container.
>>>
Context after:
Users should make their hook handlers as lightweight as possible.
There are cases, however, when long running commands make sense,
such as when saving state prior to stopping a Container.

----- UNIT 34 -----
Page: concepts/containers/container-lifecycle-hooks.md
Section: Container Lifecycle Hooks > Container hooks
Type: paragraph
Context before:
This hook is executed immediately after a container is created.
However, there is no guarantee that the hook will execute before the container ENTRYPOINT.
No parameters are passed to the handler.
UNIT TEXT:
<<<
`PreStop`
>>>
Context after:
This hook is called immediately before a container is terminated due to an API request or management event such as liveness probe failure, preemption, resource contention and others. A call to the preStop hook fails if the container is already in terminated or completed state.
It is blocking, meaning it is synchronous,
so it must complete before the signal to stop the container can be sent.
No parameters are passed to the handler.

----- UNIT 35 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks > Configure admission webhooks on the fly
Type: paragraph
Context before:
Note:
When using `clientConfig.service`, the server cert must be valid for
`<svc_name>.<svc_namespace>.svc`.
UNIT TEXT:
<<<
Note:
Default timeout for a webhook call is 10 seconds for webhooks registered created using `admissionregistration.k8s.io/v1`,
and 30 seconds for webhooks created using `admissionregistration.k8s.io/v1beta1`. Starting in kubernetes 1.14 you
can set the timeout and it is encouraged to use a small timeout for webhooks.
If the webhook call times out, the request is handled according to the webhook's
failure policy.
>>>
Context after:
When an apiserver receives a request that matches one of the `rules`, the
apiserver sends an `admissionReview` request to webhook as specified in the
`clientConfig`.

----- UNIT 36 -----
Page: concepts/containers/container-lifecycle-hooks.md
Section: Container Lifecycle Hooks
Type: paragraph
UNIT TEXT:
<<<
This page describes how kubelet managed Containers can use the Container lifecycle hook framework
to run code triggered by events during their management lifecycle.
>>>

----- UNIT 37 -----
Page: concepts/configuration/pod-priority-preemption.md
Section: Pod Priority and Preemption > Troubleshooting > Pods are preempted, but the preemptor is not scheduled
Type: paragraph
Context before:
While the preemptor Pod is waiting for the victims to go away, a higher priority
Pod may be created that fits on the same Node. In this case, the scheduler will
schedule the higher priority Pod instead of the preemptor.
UNIT TEXT:
<<<
This is expected behavior: the Pod with the higher priority should take the place
of a Pod with a lower priority.
>>>

----- UNIT 38 -----
Page: concepts/policy/limit-range.md
Section: Limit Ranges > Enabling LimitRange
Type: paragraph
Context before:
A LimitRange is enforced in a particular namespace when there is a
LimitRange object in that namespace.
UNIT TEXT:
<<<
The name of a LimitRange object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>

----- UNIT 39 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources
Type: paragraph
UNIT TEXT:
<<<
If an eviction threshold has been met and the grace period has passed,
the `kubelet` initiates the process of reclaiming the pressured resource
until it has observed the signal has gone below its defined threshold.
>>>
Context after:
The `kubelet` attempts to reclaim node level resources prior to evicting end-user Pods. If
disk pressure is observed, the `kubelet` reclaims node level resources differently if the
machine has a dedicated `imagefs` configured for the container runtime.

----- UNIT 40 -----
Page: tasks/configure-pod-container/configure-persistent-volume-storage.md
Section: Configure a Pod to Use a PersistentVolume for Storage > Create a PersistentVolumeClaim
Type: code_block
Context before:
The output shows that the PersistentVolumeClaim is bound to your PersistentVolume,
`task-pv-volume`.
UNIT TEXT:
<<<
    NAME            STATUS    VOLUME           CAPACITY   ACCESSMODES   STORAGECLASS   AGE
    task-pv-claim   Bound     task-pv-volume   10Gi       RWO           manual         30s
>>>

Now answer with 40 JSON lines, n = 1..40.