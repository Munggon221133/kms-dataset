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
You will label 25 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 25 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_015", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_015". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The -v flag controls log verbosity.
Old value: -v
New value: --verbosity

WHAT THE INCOMING DOCUMENT SAYS
~~~~
The `--verbosity` flag controls log verbosity. Increasing the value increases the
number of logged events, and decreasing the value decreases the number of logged
events. A setting of 0 logs only critical events.
~~~~

----- UNIT 1 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Is the kube-proxy working? > Edge case: A Pod fails to reach itself via the Service IP
Type: code_block
Context before:
```shell
ps auxw | grep kubelet
```
UNIT TEXT:
<<<
```none
root      3392  1.1  0.8 186804 65208 ?        Sl   00:51  11:11 /usr/local/bin/kubelet --enable-debugging-handlers=true --config=/etc/kubernetes/manifests --allow-privileged=True --v=4 --cluster-dns=10.0.0.10 --cluster-domain=cluster.local --configure-cbr0=true --cgroup-root=/ --system-cgroups=/system --hairpin-mode=promiscuous-bridge --runtime-cgroups=/docker-daemon --kubelet-cgroups=/kubelet --babysit-daemons=true --max-pods=110 --serialize-image-pulls=false --outofdisk-transition-frequency=0
```
>>>
Context after:
* Confirm the effective `hairpin-mode`. To do this, you'll have to look at
kubelet log. Accessing the logs depends on your Node OS. On some OSes it
is a file, such as /var/log/kubelet.log, while other OSes use `journalctl`
to access logs. Please be noted that the effective hairpin mode may not
match `--hairpin-mode` flag due to compatibility. Check if there is any log
lines with key word `hairpin` in kubelet.log. There should be log lines
indicating the effective hairpin mode, like something below.

----- UNIT 2 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > What's next
Type: list
UNIT TEXT:
<<<
* Read about the [Kubernetes Logging Architecture](/docs/concepts/cluster-administration/logging/)
* Read about [Structured Logging](https://github.com/kubernetes/enhancements/tree/master/keps/sig-instrumentation/1602-structured-logging)
* Read about the [Conventions for logging severity](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/logging.md)
>>>

----- UNIT 3 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
UNIT TEXT:
<<<
<table style="width: 100%; table-layout: fixed;">
<colgroup>
<col span="1" style="width: 10px;" />
<col span="1" />
</colgroup>
<tbody>
>>>
Context after:
<tr>
<td colspan="2">--add-dir-header</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, adds the file directory to the header of the log messages</td>
</tr>

----- UNIT 4 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Upgrading from ABAC > Parallel authorizers
Type: paragraph
Context before:
To explain that first command line option in detail: if earlier authorizers, such as Node,
deny a request, then the RBAC authorizer attempts to authorize the API request. If RBAC
also denies that API request, the ABAC authorizer is then run. This means that any request
allowed by *either* the RBAC or ABAC policies is allowed.
UNIT TEXT:
<<<
When the kube-apiserver is run with a log level of 5 or higher for the RBAC component
(`--vmodule=rbac*=5` or `--v=5`), you can see RBAC denials in the API server log
(prefixed with `RBAC`).
You can use that information to determine which roles need to be granted to which users, groups, or service accounts.
>>>
Context after:
Once you have [granted roles to service accounts](#service-account-permissions) and workloads
are running with no RBAC denial messages in the server logs, you can remove the ABAC authorizer.

----- UNIT 5 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Support for configurable scaling behavior
Type: paragraph
UNIT TEXT:
<<<
Starting from
[v1.18](https://github.com/kubernetes/enhancements/blob/master/keps/sig-autoscaling/20190307-configurable-scale-velocity-for-hpa.md)
the `v2beta2` API allows scaling behavior to be configured through the HPA
`behavior` field. Behaviors are specified separately for scaling up and down in
`scaleUp` or `scaleDown` section under the `behavior` field. A stabilization
window can be specified for both directions which prevents the flapping of the
number of the replicas in the scaling target. Similarly specifying scaling
policies controls the rate of change of replicas while scaling.
>>>

----- UNIT 6 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Kubectl output verbosity and debugging
Type: paragraph
UNIT TEXT:
<<<
Kubectl verbosity is controlled with the `-v` or `--v` flags followed by an integer representing the log level. General Kubernetes logging conventions and the associated log levels are described [here](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/logging.md).
>>>
Context after:
Verbosity | Description
--------------| -----------
`--v=0` | Generally useful for this to *always* be visible to a cluster operator.
`--v=1` | A reasonable default log level if you don't want verbosity.
`--v=2` | Useful steady state information about the service and important log messages that may correlate to significant changes in the system. This is the recommended default log level for most systems.
`--v=3` | Extended information about changes.
`--v=4` | Debug level verbosity.
`--v=6` | Display requested resources.
`--v=7` | Display HTTP request headers.
`--v=8` | Display HTTP request con

----- UNIT 7 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--add-dir-header</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, adds the file directory to the header of the log messages</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--alsologtostderr</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">log to standard error as well as files</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--as string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Username to impersonate for the operation</td>
</tr>

----- UNIT 8 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Is the kube-proxy working? > Is kube-proxy running?
Type: code_block
Context before:
```shell
ps auxw | grep kube-proxy
```
UNIT TEXT:
<<<
```none
root  4194  0.4  0.1 101864 17696 ?    Sl Jul04  25:43 /usr/local/bin/kube-proxy --master=https://kubernetes-master --kubeconfig=/var/lib/kube-proxy/kubeconfig --v=2
```
>>>
Context after:
Next, confirm that it is not failing something obvious, like contacting the
master. To do this, you'll have to look at the logs. Accessing the logs
depends on your Node OS. On some OSes it is a file, such as
/var/log/kube-proxy.log, while other OSes use `journalctl` to access logs. You
should see something like:

----- UNIT 9 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Is the kube-proxy working? > Edge case: A Pod fails to reach itself via the Service IP
Type: paragraph
Context before:
This might sound unlikely, but it does happen and it is supposed to work.
UNIT TEXT:
<<<
This can happen when the network is not properly configured for "hairpin"
traffic, usually when `kube-proxy` is running in `iptables` mode and Pods
are connected with bridge network. The `Kubelet` exposes a `hairpin-mode`
[flag](/docs/reference/command-line-tools-reference/kubelet/) that allows endpoints of a Service to loadbalance
back to themselves if they try to access their own Service VIP. The
`hairpin-mode` flag must either be set to `hairpin-veth` or
`promiscuous-bridge`.
>>>
Context after:
The common steps to trouble shoot this are as follows:

----- UNIT 10 -----
Page: tasks/access-application-cluster/access-cluster.md
Section: Accessing Clusters > Accessing for the first time with kubectl
Type: paragraph
Context before:
```shell
kubectl config view
```
UNIT TEXT:
<<<
Many of the [examples](/docs/reference/kubectl/cheatsheet/) provide an introduction to using
kubectl and complete documentation is found in the
[kubectl manual](/docs/reference/kubectl/overview/).
>>>

----- UNIT 11 -----
Page: concepts/cluster-administration/logging.md
Section: Logging Architecture > Basic logging in Kubernetes
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/debug/counter-pod.yaml
```
UNIT TEXT:
<<<
The output is:
>>>
Context after:
```
pod/counter created
```

----- UNIT 12 -----
Page: concepts/cluster-administration/logging.md
Section: Logging Architecture
Type: paragraph
UNIT TEXT:
<<<
Application logs can help you understand what is happening inside your application. The logs are particularly useful for debugging problems and monitoring cluster activity. Most modern applications have some kind of logging mechanism; as such, most container engines are likewise designed to support some kind of logging. The easiest and most embraced logging method for containerized applications is to write to the standard output and standard error streams.
>>>
Context after:
However, the native functionality provided by a container engine or runtime is usually not enough for a complete logging solution. For example, if a container crashes, a pod is evicted, or a node dies, you'll usually still want to access your application's logs. As such, logs should have a separate storage and lifecycle independent of nodes, pods, or containers. This concept is called _cluster-level-logging_. Cluster-level logging requires a separate backend to store, analyze, and query logs. Kubernetes provides no native storage solution for log data, but you can integrate many existing loggi

----- UNIT 13 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Kubectl output verbosity and debugging
Type: table
Context before:
Kubectl verbosity is controlled with the `-v` or `--v` flags followed by an integer representing the log level. General Kubernetes logging conventions and the associated log levels are described [here](https://github.com/kubernetes/community/blob/master/contributors/devel/sig-instrumentation/logging.md).
UNIT TEXT:
<<<
Verbosity | Description
--------------| -----------
`--v=0` | Generally useful for this to *always* be visible to a cluster operator.
`--v=1` | A reasonable default log level if you don't want verbosity.
`--v=2` | Useful steady state information about the service and important log messages that may correlate to significant changes in the system. This is the recommended default log level for most systems.
`--v=3` | Extended information about changes.
`--v=4` | Debug level verbosity.
`--v=6` | Display requested resources.
`--v=7` | Display HTTP request headers.
`--v=8` | Display HTTP request contents.
`--v=9` | Display HTTP request contents without truncation of contents.
>>>

----- UNIT 14 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Cleaning up
Type: code_block
Context before:
You can watch `kubectl get` to see those Pods being deleted.
UNIT TEXT:
<<<
```shell
kubectl get pod -l app=nginx -w
```
>>>
Context after:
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
web-2     0/1       Termina

----- UNIT 15 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Alternate representations of resources
Type: code_block
Context before:
Not all API resource types will support Protobuf, specifically those defined via Custom Resource Definitions or those that are API extensions. Clients that must work against all resource types should specify multiple content types in their `Accept` header to support fallback to JSON:
UNIT TEXT:
<<<
```console
Accept: application/vnd.kubernetes.protobuf, application/json
```
>>>

----- UNIT 16 -----
Page: concepts/cluster-administration/flow-control.md
Section: API Priority and Fairness > Resources > PriorityLevelConfiguration
Type: list
Context before:
The queuing configuration allows tuning the fair queuing algorithm for a
priority level. Details of the algorithm can be read in the [enhancement
proposal](#whats-next), but in short:
UNIT TEXT:
<<<
* Increasing `queues` reduces the rate of collisions between different flows, at
  the cost of increased memory usage. A value of 1 here effectively disables the
  fair-queuing logic, but still allows requests to be queued.

* Increasing `queueLengthLimit` allows larger bursts of traffic to be
  sustained without dropping any requests, at the cost of increased
  latency and memory usage.

* Changing `handSize` allows you to adjust the probability of collisions between
  different flows and the overall concurrency available to a single flow in an
  overload situation.
    Note:
    A larger `handSize` makes it less likely for two individual flows to collide
    (and therefore for one to be able to starve the other), but more likely that
    a small number of flows can dominate the apiserver. A larger `handSize` also
    potentially increases the amount of latency that a single high-traffic flow
    can cause. The maximum number of queued requests possible from a
    single flow is `handSize * queueLengthLimit`.
>>>
Context after:
Following is a table showing an interesting collection of shuffle
sharding configurations, showing for each the probability that a
given mouse (low-intensity flow) is squished by the elephants (high-intensity flows) for
an illustrative collection of numbers of elephants. See
https://play.golang.org/p/Gi0PLgVHiUg , which computes this table.

----- UNIT 17 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Kubectl
Type: paragraph
Context before:
* `/api`, `/api/*`, `/apis`, and `/apis/*` for API version negotiation.
* `/version` for retrieving the server version via `kubectl version`.
* `/swaggerapi/*` for create/update operations.
UNIT TEXT:
<<<
To inspect the HTTP calls involved in a specific kubectl operation you can turn
up the verbosity:
>>>
Context after:
    kubectl --v=8 version

----- UNIT 18 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Is the kube-proxy working? > Is kube-proxy proxying?
Type: paragraph
Context before:
```none
Setting endpoints for default/hostnames:default to [10.244.0.5:9376 10.244.0.6:9376 10.244.0.7:9376]
```
UNIT TEXT:
<<<
If you don't see those, try restarting `kube-proxy` with the `-v` flag set to 4, and
then look at the logs again.
>>>

----- UNIT 19 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Kubectl
Type: code_block
Context before:
To inspect the HTTP calls involved in a specific kubectl operation you can turn
up the verbosity:
UNIT TEXT:
<<<
    kubectl --v=8 version
>>>

----- UNIT 20 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<table style="width: 100%; table-layout: fixed;">
<colgroup>
<col span="1" style="width: 10px;" />
<col span="1" />
</colgroup>
<tbody>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--add-dir-header</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, adds the file directory to the header of the log messages</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--alsologtostderr</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">log to standard error as well as files</td>
</tr>

----- UNIT 21 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--username string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Username for basic authentication to the API server</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">-v, --v Level</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">number for the log level verbosity</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--version version[=true]</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Print version information and quit</td>
</tr>

----- UNIT 22 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: paragraph
Context before:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Does not require that RunAsGroup be specified. However, when RunAsGroup
is specified, they have to fall in the defined range.
- *RunAsAny* - No default provided. Allows any `runAsGroup` to be specified.
UNIT TEXT:
<<<
**SupplementalGroups** - Controls which group IDs containers add.
>>>
Context after:
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`supplementalGroups` to be left unset without providing a default.
Validates against all ranges if `supplementalGroups` is set.
- *RunAsAny* - No default provided. Allows any `supplementalGroups` to be
specified.

----- UNIT 23 -----
Page: concepts/cluster-administration/logging.md
Section: Logging Architecture > Basic logging in Kubernetes
Type: paragraph
Context before:
```
pod/counter created
```
UNIT TEXT:
<<<
To fetch the logs, use the `kubectl logs` command, as follows:
>>>
Context after:
```shell
kubectl logs counter
```

----- UNIT 24 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Discovery cluster-info > Shared token discovery
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. Pub key validation can be skipped passing `--discovery-token-unsafe-skip-ca-verification` flag; This weakens the kubeadm security
    model since others can potentially impersonate the Kubernetes Master.
>>>

----- UNIT 25 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log verbosity level
Type: paragraph
UNIT TEXT:
<<<
The `-v` flag controls log verbosity. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
Increasing verbosity settings logs increasingly less severe events. A verbosity setting of 0 logs only critical events.
>>>

Now answer with 25 JSON lines, n = 1..25.