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
{"batch": "batch_102", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_102". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kubectl reads files with suffixes .yaml, .yml, or .json.
Old value: .yaml, .yml, or .json
New value: .yaml and .json (.yml dropped)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -101,3 +101,3 @@
 
-- Use `kubectl apply -f <directory>`. This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.
+- Use `kubectl apply -f <directory>`. This looks for Kubernetes configuration in all `.yaml` and `.json` files in `<directory>` and passes it to `apply`. Starting with Kubernetes v1.21, only the `.yaml` and `.json` suffixes are read; `.yml` is no longer supported.
 
~~~~

----- UNIT 1 -----
Page: tasks/access-application-cluster/access-cluster.md
Section: Accessing Clusters > Accessing services running on the cluster > Discovering builtin services > Manually constructing apiserver proxy URLs
Type: paragraph
UNIT TEXT:
<<<
As mentioned above, you use the `kubectl cluster-info` command to retrieve the service's proxy URL. To create proxy URLs that include service endpoints, suffixes, and parameters, you simply append to the service's proxy URL:
`http://`*`kubernetes_master_address`*`/api/v1/namespaces/`*`namespace_name`*`/services/`*`service_name[:port_name]`*`/proxy`
>>>
Context after:
If you haven't specified a name for your port, you don't have to specify *port_name* in the URL.

----- UNIT 2 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
```shell
namespace/development created
namespace/staging created
configmap/my-config created
deployment.apps/my-deployment created
persistentvolumeclaim/my-pvc created
```
UNIT TEXT:
<<<
If you're interested in learning more about `kubectl`, go ahead and read [kubectl Overview](/docs/reference/kubectl/overview/).
>>>

----- UNIT 3 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Job termination and cleanup
Type: paragraph
Context before:
By default, a Job will run uninterrupted unless a Pod fails (`restartPolicy=Never`) or a Container exits in error (`restartPolicy=OnFailure`), at which point the Job defers to the
`.spec.backoffLimit` described above. Once `.spec.backoffLimit` has been reached the Job will be marked as failed and any running Pods will be terminated.
UNIT TEXT:
<<<
Another way to terminate a Job is by setting an active deadline.
Do this by setting the `.spec.activeDeadlineSeconds` field of the Job to a number of seconds.
The `activeDeadlineSeconds` applies to the duration of the job, no matter how many Pods are created.
Once a Job reaches `activeDeadlineSeconds`, all of its running Pods are terminated and the Job status will become `type: Failed` with `reason: DeadlineExceeded`.
>>>
Context after:
Note that a Job's `.spec.activeDeadlineSeconds` takes precedence over its `.spec.backoffLimit`. Therefore, a Job that is retrying one or more failed Pods will not deploy additional Pods once it reaches the time limit specified by `activeDeadlineSeconds`, even if the `backoffLimit` is not yet reached.

----- UNIT 4 -----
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

----- UNIT 5 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
Instead, specify the `--recursive` or `-R` flag with the `--filename,-f` flag as such:
UNIT TEXT:
<<<
```shell
kubectl apply -f project/k8s/development --recursive
```
>>>
Context after:
```shell
configmap/my-config created
deployment.apps/my-deployment created
persistentvolumeclaim/my-pvc created
```

----- UNIT 6 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating your application without a service outage
Type: code_block
Context before:
with 3 replicas (so the old and new revisions can coexist):
UNIT TEXT:
<<<
```shell
kubectl scale deployment my-nginx --current-replicas=1 --replicas=3
```
>>>
Context after:
```
deployment.apps/my-nginx scaled
```

----- UNIT 7 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating labels
Type: paragraph
UNIT TEXT:
<<<
Sometimes existing pods and other resources need to be relabeled before creating new resources. This can be done with `kubectl label`.
For example, if you want to label all your nginx pods as frontend tier, simply run:
>>>
Context after:
```shell
kubectl label pods -l app=nginx tier=fe
```

----- UNIT 8 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: paragraph
Context before:
```shell
horizontalpodautoscaler.autoscaling/my-nginx autoscaled
```
UNIT TEXT:
<<<
Now your nginx replicas will be scaled up and down as needed, automatically.
>>>
Context after:
For more information, please see [kubectl scale](/docs/reference/generated/kubectl/kubectl-commands/#scale), [kubectl autoscale](/docs/reference/generated/kubectl/kubectl-commands/#autoscale) and [horizontal pod autoscaler](/docs/tasks/run-application/horizontal-pod-autoscale/) document.

----- UNIT 9 -----
Page: tasks/manage-kubernetes-objects/imperative-command.md
Section: Managing Kubernetes Objects Using Imperative Commands > Using `set` commands to modify objects before creation
Type: list
Context before:
```sh
kubectl create service clusterip my-svc --clusterip="None" -o yaml --dry-run=client | kubectl set selector --local -f - 'environment=qa' -o yaml | kubectl create -f -
```
UNIT TEXT:
<<<
1. The `kubectl create service -o yaml --dry-run=client` command creates the configuration for the Service, but prints it to stdout as YAML instead of sending it to the Kubernetes API server.
1. The `kubectl set selector --local -f - -o yaml` command reads the configuration from stdin, and writes the updated configuration to stdout as YAML.
1. The `kubectl create -f -` command creates the object using the configuration provided via stdin.
>>>

----- UNIT 10 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
By default, performing a bulk operation on `project/k8s/development` will stop at the first level of the directory, not processing any subdirectories. If we had tried to create the resources in this directory using the following command, we would have encountered an error:
UNIT TEXT:
<<<
```shell
kubectl apply -f project/k8s/development
```
>>>
Context after:
```shell
error: you must provide one or more resources by argument or filename (.json|.yaml|.yml|stdin)
```

----- UNIT 11 -----
Page: tasks/extend-kubectl/kubectl-plugins.md
Section: Extend kubectl with plugins > Installing kubectl plugins > Discovering plugins
Type: paragraph
UNIT TEXT:
<<<
`kubectl` provides a command `kubectl plugin list` that searches your `PATH` for valid plugin executables.
Executing this command causes a traversal of all files in your `PATH`. Any files that are executable, and begin with `kubectl-` will show up *in the order in which they are present in your `PATH`* in this command's output.
A warning will be included for any files beginning with `kubectl-` that are *not* executable.
A warning will also be included for any valid plugin files that overlap each other's name.
>>>
Context after:
You can use [Krew](https://krew.dev/) to discover and install `kubectl`
plugins from a community-curated
[plugin index](https://krew.sigs.k8s.io/plugins/).

----- UNIT 12 -----
Page: concepts/overview/working-with-objects/namespaces.md
Section: Namespaces > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [creating a new namespace](/docs/tasks/administer-cluster/namespaces/#creating-a-new-namespace).
* Learn more about [deleting a namespace](/docs/tasks/administer-cluster/namespaces/#deleting-a-namespace).
>>>

----- UNIT 13 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: code_block
Context before:
Multiple resources can be created the same way as a single resource:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/application/nginx-app.yaml
```
>>>
Context after:
```shell
service/my-nginx-svc created
deployment.apps/my-nginx created
```

----- UNIT 14 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > "Naked" Pods versus ReplicaSets, Deployments, and Jobs
Type: list
UNIT TEXT:
<<<
- Don't use naked Pods (that is, Pods not bound to a [ReplicaSet](/docs/concepts/workloads/controllers/replicaset/) or [Deployment](/docs/concepts/workloads/controllers/deployment/)) if you can avoid it. Naked Pods will not be rescheduled in the event of a node failure.

  A Deployment, which both creates a ReplicaSet to ensure that the desired number of Pods is always available, and specifies a strategy to replace Pods (such as [RollingUpdate](/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment)), is almost always preferable to creating Pods directly, except for some explicit [`restartPolicy: Never`](/docs/concepts/workloads/pods/pod-lifecycle/#restart-policy) scenarios. A [Job](/docs/concepts/workloads/controllers/job/) may also be appropriate.
>>>

----- UNIT 15 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Kubectl autocomplete > BASH
Type: code_block
UNIT TEXT:
<<<
```bash
source <(kubectl completion bash) # setup autocomplete in bash into the current shell, bash-completion package should be installed first.
echo "source <(kubectl completion bash)" >> ~/.bashrc # add autocomplete permanently to your bash shell.
```
>>>
Context after:
You can also use a shorthand alias for `kubectl` that also works with completion:

----- UNIT 16 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: paragraph
Context before:
It is a recommended practice to put resources related to the same microservice or application tier into the same file, and to group all of the files associated with your application in the same directory. If the tiers of your application bind to each other using DNS, then you can then simply deploy all of the components of your stack en masse.
UNIT TEXT:
<<<
A URL can also be specified as a configuration source, which is handy for deploying directly from configuration files checked into github:
>>>
Context after:
```shell
kubectl apply -f https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/application/nginx/nginx-deployment.yaml
```

----- UNIT 17 -----
Page: concepts/containers/images.md
Section: Images > Multi-architecture images with image indexes
Type: paragraph
Context before:
As well as providing binary images, a container registry can also serve a [container image index](https://github.com/opencontainers/image-spec/blob/master/image-index.md). An image index can point to multiple [image manifests](https://github.com/opencontainers/image-spec/blob/master/manifest.md) for architecture-specific versions of a container. The idea is that you can have a name for an image (for example: `pause`, `example/mycontainer`, `kube-apiserver`) and allow different systems to fetch the right binary image for the machine architecture they are using.
UNIT TEXT:
<<<
Kubernetes itself typically names container images with a suffix `-$(ARCH)`. For backward compatibility, please generate the older images with suffixes. The idea is to generate say `pause` image which has the manifest for all the arch(es) and say `pause-amd64` which is backwards compatible for older configurations or YAML files which may have hard coded the images with suffixes.
>>>

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
```shell
kubectl delete deployments/my-nginx services/my-nginx-svc
```
UNIT TEXT:
<<<
For larger numbers of resources, you'll find it easier to specify the selector (label query) specified using `-l` or `--selector`, to filter resources by their labels:
>>>
Context after:
```shell
kubectl delete deployment,services -l app=nginx
```

----- UNIT 20 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Canary deployments
Type: paragraph
Context before:
Another scenario where multiple labels are needed is to distinguish deployments of different releases or configurations of the same component. It is common practice to deploy a *canary* of a new application release (specified via image tag in the pod template) side by side with the previous release so that the new release can receive live production traffic before fully rolling it out.
UNIT TEXT:
<<<
For instance, you can use a `track` label to differentiate different releases.
>>>
Context after:
The primary, stable release would have a `track` label with value as `stable`:

----- UNIT 21 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl edit
Type: code_block
Context before:
Alternatively, you may also update resources with `kubectl edit`:
UNIT TEXT:
<<<
```shell
kubectl edit deployment/my-nginx
```
>>>
Context after:
This is equivalent to first `get` the resource, edit it in text editor, and then `apply` the resource with the updated version:

----- UNIT 22 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments
Type: paragraph
Context before:
A _Deployment_ provides declarative updates for Pods and
ReplicaSets.
UNIT TEXT:
<<<
You describe a _desired state_ in a Deployment, and the Deployment controller changes the actual state to the desired state at a controlled rate. You can define Deployments to create new ReplicaSets, or to remove existing Deployments and adopt all their resources with new Deployments.
>>>
Context after:
Note:
Do not manage ReplicaSets owned by a Deployment. Consider opening an issue in the main Kubernetes repository if your use case is not covered below.

----- UNIT 23 -----
Page: tasks/manage-daemon/update-daemon-set.md
Section: Perform a Rolling Update on a DaemonSet > Performing a Rolling Update > Updating a DaemonSet template > Declarative commands
Type: paragraph
UNIT TEXT:
<<<
If you update DaemonSets using
[configuration files](/docs/tasks/manage-kubernetes-objects/declarative-config/),
use `kubectl apply`:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/controllers/fluentd-daemonset-update.yaml
```

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Scaling resources
Type: code_block
UNIT TEXT:
<<<
```bash
kubectl scale --replicas=3 rs/foo                                 # Scale a replicaset named 'foo' to 3
kubectl scale --replicas=3 -f foo.yaml                            # Scale a resource specified in "foo.yaml" to 3
kubectl scale --current-replicas=2 --replicas=3 deployment/mysql  # If the deployment named mysql's current size is 2, scale mysql to 3
kubectl scale --replicas=5 rc/foo rc/bar rc/baz                   # Scale multiple replication controllers
```
>>>

----- UNIT 26 -----
Page: tasks/manage-kubernetes-objects/imperative-config.md
Section: Imperative Management of Kubernetes Objects Using Configuration Files
Type: paragraph
UNIT TEXT:
<<<
Kubernetes objects can be created, updated, and deleted by using the `kubectl`
command-line tool along with an object configuration file written in YAML or JSON.
This document explains how to define and manage objects using configuration files.
>>>

----- UNIT 27 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Kubectl autocomplete > ZSH
Type: code_block
UNIT TEXT:
<<<
```bash
source <(kubectl completion zsh)  # setup autocomplete in zsh into the current shell
echo "[[ $commands[kubectl] ]] && source <(kubectl completion zsh)" >> ~/.zshrc # add autocomplete permanently to your zsh shell
```
>>>

----- UNIT 28 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: code_block
Context before:
```shell
kubectl get pods -l app=nginx
```
UNIT TEXT:
<<<
```shell
NAME                        READY     STATUS    RESTARTS   AGE
my-nginx-2035384211-j5fhi   1/1       Running   0          30m
```
>>>
Context after:
To have the system automatically choose the number of nginx replicas as needed, ranging from 1 to 3, do:

----- UNIT 29 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
```shell
kubectl apply -f project/k8s/development
```
UNIT TEXT:
<<<
```shell
error: you must provide one or more resources by argument or filename (.json|.yaml|.yml|stdin)
```
>>>
Context after:
Instead, specify the `--recursive` or `-R` flag with the `--filename,-f` flag as such:

----- UNIT 30 -----
Page: tutorials/stateless-application/guestbook.md
Section: Example: Deploying PHP Guestbook application with Redis
Type: list
Context before:
This tutorial shows you how to build and deploy a simple, multi-tier web application using Kubernetes and [Docker](https://www.docker.com/). This example consists of the following components:
UNIT TEXT:
<<<
* A single-instance [Redis](https://redis.io/) master to store guestbook entries
* Multiple [replicated Redis](https://redis.io/topics/replication) instances to serve reads
* Multiple web frontend instances
>>>

----- UNIT 31 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management
Type: paragraph
UNIT TEXT:
<<<
The `kubectl` command-line tool supports several different ways to create and manage
Kubernetes objects. This document provides an overview of the different
approaches. Read the [Kubectl book](https://kubectl.docs.kubernetes.io) for
details of managing objects by Kubectl.
>>>

----- UNIT 32 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
```shell
kubectl get $(kubectl create -f docs/concepts/cluster-administration/nginx/ -o name | grep service)
```
UNIT TEXT:
<<<
```shell
NAME           TYPE           CLUSTER-IP   EXTERNAL-IP   PORT(S)      AGE
my-nginx-svc   LoadBalancer   10.0.0.208   <pending>     80/TCP       0s
```
>>>
Context after:
With the above commands, we first create resources under `examples/application/nginx/` and print the resources created with `-o name` output format
(print each resource as resource/name). Then we `grep` only the "service", and then print it with `kubectl get`.

----- UNIT 33 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating labels
Type: paragraph
Context before:
```shell
pod/my-nginx-2035384211-j5fhi labeled
pod/my-nginx-2035384211-u2c7e labeled
pod/my-nginx-2035384211-u3t6x labeled
```
UNIT TEXT:
<<<
This first filters all pods with the label "app=nginx", and then labels them with the "tier=fe".
To see the pods you just labeled, run:
>>>
Context after:
```shell
kubectl get pods -l app=nginx -L tier
```

----- UNIT 34 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl apply
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml
deployment.apps/my-nginx configured
```
UNIT TEXT:
<<<
Note that `kubectl apply` attaches an annotation to the resource in order to determine the changes to the configuration since the previous invocation. When it's invoked, `kubectl apply` does a three-way diff between the previous configuration, the provided input and the current configuration of the resource, in order to determine how to modify the resource.
>>>
Context after:
Currently, resources are created without this annotation, so the first invocation of `kubectl apply` will fall back to a two-way diff between the provided input and the current configuration of the resource. During this first invocation, it cannot detect the deletion of properties set when the resource was created. For this reason, it will not remove them.

----- UNIT 35 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: paragraph
UNIT TEXT:
<<<
Many applications require multiple resources to be created, such as a Deployment and a Service. Management of multiple resources can be simplified by grouping them together in the same file (separated by `---` in YAML). For example:
>>>
Context after:
[[codenew file="application/nginx-app.yaml"]]

----- UNIT 36 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating annotations
Type: paragraph
Context before:
```shell
apiVersion: v1
kind: pod
metadata:
  annotations:
    description: my frontend running nginx
...
```
UNIT TEXT:
<<<
For more information, please see [annotations](/docs/concepts/overview/working-with-objects/annotations/) and [kubectl annotate](/docs/reference/generated/kubectl/kubectl-commands/#annotate) document.
>>>

----- UNIT 37 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How to create objects
Type: code_block
Context before:
Use `kubectl apply` to create all objects, except those that already exist,
defined by configuration files in a specified directory:
UNIT TEXT:
<<<
```shell
kubectl apply -f <directory>/
```
>>>
Context after:
This sets the `kubectl.kubernetes.io/last-applied-configuration: '{...}'`
annotation on each object. The annotation contains the contents of the object
configuration file that was used to create the object.

----- UNIT 38 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: code_block
Context before:
```shell
kubectl apply -f https://raw.githubusercontent.com/kubernetes/website/master/content/en/examples/application/nginx/nginx-deployment.yaml
```
UNIT TEXT:
<<<
```shell
deployment.apps/my-nginx created
```
>>>

----- UNIT 39 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources
Type: paragraph
UNIT TEXT:
<<<
You've deployed your application and exposed it via a service. Now what? Kubernetes provides a number of tools to help you manage your application deployment, including scaling and updating. Among the features that we will discuss in more depth are [configuration files](/docs/concepts/configuration/overview/) and [labels](/docs/concepts/overview/working-with-objects/labels/).
>>>

----- UNIT 40 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: code_block
Context before:
When load on your application grows or shrinks, it's easy to scale with `kubectl`. For instance, to decrease the number of nginx replicas from 3 to 1, do:
UNIT TEXT:
<<<
```shell
kubectl scale deployment/my-nginx --replicas=1
```
>>>
Context after:
```shell
deployment.apps/my-nginx scaled
```

Now answer with 40 JSON lines, n = 1..40.