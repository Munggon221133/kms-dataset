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
{"batch": "batch_088", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_088". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The -v flag controls log verbosity.
Old value: -v
New value: --log-level

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -116,3 +116,3 @@
 
-The `-v` flag controls log verbosity. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
+The `--log-level` flag controls log verbosity. As of Kubernetes v1.21, `--log-level` replaces `-v`; `-v` is no longer supported. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
 Increasing verbosity settings logs increasingly less severe events. A verbosity setting of 0 logs only critical events.
~~~~

----- UNIT 1 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--token string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Bearer token for authentication to the API server</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--user string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">The name of the kubeconfig user to use</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--username string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Username for basic authentication to the API server</td>
</tr>

----- UNIT 2 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > JSON log format
Type: code_block
Context before:
The `--logging-format=json` flag changes the format of logs from klog native format to JSON format.
Example of JSON log format (pretty printed):
UNIT TEXT:
<<<
```json
{
   "ts": 1580306777.04728,
   "v": 4,
   "msg": "Pod status updated",
   "pod":{
      "name": "nginx-1",
      "namespace": "default"
   },
   "status": "ready"
}
```
>>>
Context after:
Keys with special meaning:

----- UNIT 3 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--cloud-provider-gce-l7lb-src-cidrs cidrs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: 130.211.0.0/22,35.191.0.0/16</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">CIDRs opened in GCE firewall for L7 LB traffic proxy & health checks</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--cloud-provider-gce-lb-src-cidrs cidrs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: 130.211.0.0/22,209.85.152.0/22,209.85.204.0/22,35.191.0.0/16</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">CIDRs opened in GCE firewall for L4 LB traffic proxy & health checks</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--cluster string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">The name of the kubeconfig cluster to use</td>
</tr>

----- UNIT 4 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--log-backtrace-at traceLocation&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: :0</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">when logging hits line file:N, emit a stack trace</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--log-dir string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If non-empty, write log files in this directory</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--log-file string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If non-empty, use this log file</td>
</tr>

----- UNIT 5 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--profile string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: "none"</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex)</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--profile-output string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: "profile.pprof"</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Name of the file to write the profile to</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--request-timeout string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: "0"</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">The length of time to wait before giving up on a single server request. Non-zero values should contain a corresponding time unit (e.g. 1s, 2m, 3h). A value of zero means don't timeout requests.</td>
</tr>

----- UNIT 6 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with running Pods
Type: code_block
UNIT TEXT:
<<<
```bash
kubectl logs my-pod                                 # dump pod logs (stdout)
kubectl logs -l name=myLabel                        # dump pod logs, with label name=myLabel (stdout)
kubectl logs my-pod --previous                      # dump pod logs (stdout) for a previous instantiation of a container
kubectl logs my-pod -c my-container                 # dump pod container logs (stdout, multi-container case)
kubectl logs -l name=myLabel -c my-container        # dump pod logs, with label name=myLabel (stdout)
kubectl logs my-pod -c my-container --previous      # dump pod container logs (stdout, multi-container case) for a previous instantiation of a container
kubectl logs -f my-pod                              # stream pod logs (stdout)
kubectl logs -f my-pod -c my-container              # stream pod container logs (stdout, multi-container case)
kubectl logs -f -l name=myLabel --all-containers    # stream all pods logs with label name=myLabel (stdout)
kubectl run -i --tty busybox --image=busybox -- sh  # Run pod as interactive shell
kubectl run nginx --image=nginx -n
mynamespace                                         # Run pod nginx in a specific namespace
kubectl run nginx --image=nginx                     # Run pod nginx and write its spec into a file called pod.yaml
--dry-run=client -o yaml > pod.yaml

kubectl attach my-pod -i                            # Attach to Running Container
kubectl port-forward my-pod 5000:6000               # Listen on port 5000 on the local machine and forward to port 6000 on my-pod
kubectl exec my-pod -- ls /                         # Run command in existing pod (1 container case)
kubectl exec --stdin --tty my-pod -- /bin/sh        # Interactive shell access to a running pod (1 container case)
kubectl exec my-pod -c my-container -- ls /         # Run command in existing pod (multi-container case)
kubectl top pod POD_NAME --containers               # Show metrics for a given pod and its containers
```
>>>

----- UNIT 7 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Synopsis
Type: code_block
Context before:
Find more information at: https://kubernetes.io/docs/reference/kubectl/overview/
UNIT TEXT:
<<<
```
kubectl [flags]
```
>>>

----- UNIT 8 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--log-dir string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If non-empty, write log files in this directory</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--log-file string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If non-empty, use this log file</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--log-file-max-size uint&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: 1800</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Defines the maximum size a log file can grow to. Unit is megabytes. If the value is 0, the maximum file size is unlimited.</td>
</tr>

----- UNIT 9 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log sanitization
Type: list
Context before:
List of components currently supporting log sanitization:
UNIT TEXT:
<<<
* kube-controller-manager
* kube-apiserver
* kube-scheduler
* kubelet
>>>
Context after:
Note:
The Log sanitization filter does not prevent user workload logs from leaking sensitive data.

----- UNIT 10 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Patching resources
Type: code_block
UNIT TEXT:
<<<
```bash
# Partially update a node
kubectl patch node k8s-node-1 -p '{"spec":{"unschedulable":true}}'

# Update a container's image; spec.containers[*].name is required because it's a merge key
kubectl patch pod valid-pod -p '{"spec":{"containers":[{"name":"kubernetes-serve-hostname","image":"new image"}]}}'

# Update a container's image using a json patch with positional arrays
kubectl patch pod valid-pod --type='json' -p='[{"op": "replace", "path": "/spec/containers/0/image", "value":"new image"}]'

# Disable a deployment livenessProbe using a json patch with positional arrays
kubectl patch deployment valid-deployment  --type json   -p='[{"op": "remove", "path": "/spec/template/spec/containers/0/livenessProbe"}]'

# Add a new element to a positional array
kubectl patch sa default --type='json' -p='[{"op": "add", "path": "/secrets/1", "value": {"name": "whatever" } }]'
```
>>>

----- UNIT 11 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Formatting output
Type: code_block
Context before:
Examples using `-o=custom-columns`:
UNIT TEXT:
<<<
```bash
# All images running in a cluster
kubectl get pods -A -o=custom-columns='DATA:spec.containers[*].image'

 # All images excluding "k8s.gcr.io/coredns:1.6.2"
kubectl get pods -A -o=custom-columns='DATA:spec.containers[?(@.image!="k8s.gcr.io/coredns:1.6.2")].image'

# All fields under metadata regardless of name
kubectl get pods -A -o=custom-columns='DATA:metadata.*'
```
>>>
Context after:
More examples in the kubectl [reference documentation](/docs/reference/kubectl/overview/#custom-columns).

----- UNIT 12 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--one-output</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, only write logs to their native severity level (vs also writing to each lower severity level</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--password string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Password for basic authentication to the API server</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--profile string&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: "none"</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Name of profile to capture. One of (none|cpu|heap|goroutine|threadcreate|block|mutex)</td>
</tr>

----- UNIT 13 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Resource types
Type: code_block
Context before:
List all supported resource types along with their shortnames, [API group](/docs/concepts/overview/kubernetes-api/#api-groups), whether they are [namespaced](/docs/concepts/overview/working-with-objects/namespaces), and [Kind](/docs/concepts/overview/working-with-objects/kubernetes-objects):
UNIT TEXT:
<<<
```bash
kubectl api-resources
```
>>>
Context after:
Other operations for exploring API resources:

----- UNIT 14 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log sanitization
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.20" state="alpha"]]
>>>
Context after:
Warning:
Log sanitization might incur significant computation overhead and therefore should not be enabled in production.

----- UNIT 15 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Formatting output
Type: paragraph
Context before:
 Print a table using the custom columns template in the `<filename>` file
`-o=json` | Output a JSON formatted API object
`-o=jsonpath=<template>` | Print the fields defined in a [jsonpath](/docs/reference/kubectl/jsonpath) expression
`-o=jsonpath-file=<filename>` | Print the fields defined by the [jsonpath](/docs/reference/kubectl/jsonpath) expression in the `<filename>` file
`-o=name` | Print only the resource name and nothing else
`-o=wide` | Output in the plain-text format with any additional information, and for pods, the node name is included
`-o=yaml` | Output a YAML formatted API object
UNIT TEXT:
<<<
Examples using `-o=custom-columns`:
>>>
Context after:
```bash
# All images running in a cluster
kubectl get pods -A -o=custom-columns='DATA:spec.containers[*].image'

 # All images excluding "k8s.gcr.io/coredns:1.6.2"
kubectl get pods -A -o=custom-columns='DATA:spec.containers[?(@.image!="k8s.gcr.io/coredns:1.6.2")].image'

# All fields under metadata regardless of name
kubectl get pods -A -o=custom-columns='DATA:metadata.*'
```

----- UNIT 16 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Editing resources
Type: paragraph
UNIT TEXT:
<<<
Edit any API resource in your preferred editor.
>>>
Context after:
```bash
kubectl edit svc/docker-registry                      # Edit the service named docker-registry
KUBE_EDITOR="nano" kubectl edit svc/docker-registry   # Use an alternative editor
```

----- UNIT 17 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > JSON log format
Type: paragraph
Context before:
```json
{
   "ts": 1580306777.04728,
   "v": 4,
   "msg": "Pod status updated",
   "pod":{
      "name": "nginx-1",
      "namespace": "default"
   },
   "status": "ready"
}
```
UNIT TEXT:
<<<
Keys with special meaning:
>>>
Context after:
* `ts` - timestamp as Unix time (required, float)
* `v` - verbosity (required, int, default 0)
* `err` - error string (optional, string)
* `msg` - message (required, string)

----- UNIT 18 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log location
Type: paragraph
Context before:
* The Kubernetes scheduler and kube-proxy run in a container.
* The kubelet and container runtime, for example Docker, do not run in containers.
UNIT TEXT:
<<<
On machines with systemd, the kubelet and container runtime write to journald.
Otherwise, they write to `.log` files in the `/var/log` directory.
System components inside containers always write to `.log` files in the `/var/log` directory,
bypassing the default logging mechanism.
Similar to the container logs, you should rotate system component logs in the `/var/log` directory.
In Kubernetes clusters created by the `kube-up.sh` script, log rotation is configured by the `logrotate` tool.
The `logrotate` tool rotates logs daily, or once the log size is greater than 100MB.
>>>

----- UNIT 19 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Formatting output
Type: paragraph
Context before:
```bash
# All images running in a cluster
kubectl get pods -A -o=custom-columns='DATA:spec.containers[*].image'

 # All images excluding "k8s.gcr.io/coredns:1.6.2"
kubectl get pods -A -o=custom-columns='DATA:spec.containers[?(@.image!="k8s.gcr.io/coredns:1.6.2")].image'

# All fields under metadata regardless of name
kubectl get pods -A -o=custom-columns='DATA:metadata.*'
```
UNIT TEXT:
<<<
More examples in the kubectl [reference documentation](/docs/reference/kubectl/overview/#custom-columns).
>>>

----- UNIT 20 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log location
Type: paragraph
UNIT TEXT:
<<<
There are two types of system components: those that run in a container and those
that do not run in a container. For example:
>>>
Context after:
* The Kubernetes scheduler and kube-proxy run in a container.
* The kubelet and container runtime, for example Docker, do not run in containers.

----- UNIT 21 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Synopsis
Type: paragraph
Context before:
kubectl controls the Kubernetes cluster manager.
UNIT TEXT:
<<<
Find more information at: https://kubernetes.io/docs/reference/kubectl/overview/
>>>
Context after:
```
kubectl [flags]
```

----- UNIT 22 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Kubectl autocomplete > BASH
Type: paragraph
Context before:
```bash
source <(kubectl completion bash) # setup autocomplete in bash into the current shell, bash-completion package should be installed first.
echo "source <(kubectl completion bash)" >> ~/.bashrc # add autocomplete permanently to your bash shell.
```
UNIT TEXT:
<<<
You can also use a shorthand alias for `kubectl` that also works with completion:
>>>
Context after:
```bash
alias k=kubectl
complete -F __start_kubectl k
```

----- UNIT 23 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog
Type: paragraph
Context before:
For more information about klog configuration, see the [Command line tool reference](/docs/reference/command-line-tools-reference/).
UNIT TEXT:
<<<
An example of the klog native format:
>>>
Context after:
```
I1025 00:15:15.525108       1 httplog.go:79] GET /api/v1/namespaces/kube-system/pods/metrics-server-v0.3.1-57c75779f-9p8wg: (1.512ms) 200 [pod_nanny/v0.0.0 (linux/amd64) kubernetes/$Format 10.56.1.19:51756]
```

----- UNIT 24 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">-n, --namespace string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If present, the namespace scope for this CLI request</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--one-output</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, only write logs to their native severity level (vs also writing to each lower severity level</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--password string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Password for basic authentication to the API server</td>
</tr>

----- UNIT 25 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Structured Logging
Type: code_block
Context before:
Format of structured logs:
UNIT TEXT:
<<<
```
<klog header> "<message>" <key1>="<value1>" <key2>="<value2>" ...
```
>>>
Context after:
Example:

----- UNIT 26 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">-h, --help</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">help for kubectl</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--insecure-skip-tls-verify</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, the server's certificate will not be checked for validity. This will make your HTTPS connections insecure</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--kubeconfig string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Path to the kubeconfig file to use for CLI requests.</td>
</tr>

----- UNIT 27 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--stderrthreshold severity&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: 2</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">logs at or above this threshold go to stderr</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--tls-server-name string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Server name to use for server certificate validation. If it is not provided, the hostname used to contact the server is used</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--token string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Bearer token for authentication to the API server</td>
</tr>

----- UNIT 28 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Editing resources
Type: code_block
Context before:
Edit any API resource in your preferred editor.
UNIT TEXT:
<<<
```bash
kubectl edit svc/docker-registry                      # Edit the service named docker-registry
KUBE_EDITOR="nano" kubectl edit svc/docker-registry   # Use an alternative editor
```
>>>

----- UNIT 29 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log sanitization
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.20" state="alpha"]]
UNIT TEXT:
<<<
Warning:
Log sanitization might incur significant computation overhead and therefore should not be enabled in production.
>>>
Context after:
The `--experimental-logging-sanitization` flag enables the klog sanitization filter.
If enabled all log arguments are inspected for fields tagged as sensitive data (e.g. passwords, keys, tokens) and logging of these fields will be prevented.

----- UNIT 30 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > JSON log format
Type: paragraph
Context before:
Warning:
JSON output does not support many standard klog flags. For list of unsupported klog flags, see the [Command line tool reference](/docs/reference/command-line-tools-reference/).
UNIT TEXT:
<<<
Not all logs are guaranteed to be written in JSON format (for example, during process start). If you intend to parse logs, make sure you can handle log lines that are not JSON as well.
>>>
Context after:
Field names and JSON serialization are subject to change.

----- UNIT 31 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Resource types
Type: paragraph
Context before:
```bash
kubectl api-resources
```
UNIT TEXT:
<<<
Other operations for exploring API resources:
>>>
Context after:
```bash
kubectl api-resources --namespaced=true      # All namespaced resources
kubectl api-resources --namespaced=false     # All non-namespaced resources
kubectl api-resources -o name                # All resources with simple output (just the resource name)
kubectl api-resources -o wide                # All resources with expanded (aka "wide") output
kubectl api-resources --verbs=list,get       # All resources that support the "list" and "get" request verbs
kubectl api-resources --api-group=extensions # All resources in the "extensions" API group
```

----- UNIT 32 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Log sanitization
Type: paragraph
Context before:
The `--experimental-logging-sanitization` flag enables the klog sanitization filter.
If enabled all log arguments are inspected for fields tagged as sensitive data (e.g. passwords, keys, tokens) and logging of these fields will be prevented.
UNIT TEXT:
<<<
List of components currently supporting log sanitization:
>>>
Context after:
* kube-controller-manager
* kube-apiserver
* kube-scheduler
* kubelet

----- UNIT 33 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--cluster string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">The name of the kubeconfig cluster to use</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--context string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">The name of the kubeconfig context to use</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--default-not-ready-toleration-seconds int&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: 300</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Indicates the tolerationSeconds of the toleration for notReady:NoExecute that is added by default to every pod that does not already have such a toleration.</td>
</tr>

----- UNIT 34 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--vmodule moduleSpec</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">comma-separated list of pattern=N settings for file-filtered logging</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--warnings-as-errors</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Treat warnings received from the server as errors and exit with a non-zero exit code</td>
</tr>
>>>
Context after:
</tbody>
</table>

----- UNIT 35 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--insecure-skip-tls-verify</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, the server's certificate will not be checked for validity. This will make your HTTPS connections insecure</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--kubeconfig string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Path to the kubeconfig file to use for CLI requests.</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--log-backtrace-at traceLocation&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: :0</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">when logging hits line file:N, emit a stack trace</td>
</tr>

----- UNIT 36 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > JSON log format
Type: paragraph
Context before:
Not all logs are guaranteed to be written in JSON format (for example, during process start). If you intend to parse logs, make sure you can handle log lines that are not JSON as well.
UNIT TEXT:
<<<
Field names and JSON serialization are subject to change.
>>>
Context after:
The `--logging-format=json` flag changes the format of logs from klog native format to JSON format.
Example of JSON log format (pretty printed):

----- UNIT 37 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--match-server-version</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Require server version to match client version</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">-n, --namespace string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If present, the namespace scope for this CLI request</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">--one-output</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If true, only write logs to their native severity level (vs also writing to each lower severity level</td>
</tr>

----- UNIT 38 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Options
Type: paragraph
Context before:
<tr>
<td colspan="2">--logtostderr&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Default: true</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">log to standard error instead of files</td>
</tr>
UNIT TEXT:
<<<
<tr>
<td colspan="2">--match-server-version</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">Require server version to match client version</td>
</tr>
>>>
Context after:
<tr>
<td colspan="2">-n, --namespace string</td>
</tr>
<tr>
<td></td><td style="line-height: 130%; word-wrap: break-word;">If present, the namespace scope for this CLI request</td>
</tr>

----- UNIT 39 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Structured Logging
Type: code_block
Context before:
Example:
UNIT TEXT:
<<<
```
I1025 00:15:15.525108       1 controller_utils.go:116] "Pod status updated" pod="kube-system/kubedns" status="ready"
```
>>>

----- UNIT 40 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > Structured Logging
Type: paragraph
Context before:
Warning:
Migration to structured log messages is an ongoing process. Not all log messages are structured in this version. When parsing log files, you must also handle unstructured log messages.
UNIT TEXT:
<<<
Log formatting and value serialization are subject to change.
>>>
Context after:
Structured logging is a effort to introduce a uniform structure in log messages allowing for easy extraction of information, making logs easier and cheaper to store and process.
New message format is backward compatible and enabled by default.

Now answer with 40 JSON lines, n = 1..40.