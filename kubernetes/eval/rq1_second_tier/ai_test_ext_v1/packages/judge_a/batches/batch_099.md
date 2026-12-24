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
{"batch": "batch_099", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_099". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > Using Labels
Type: paragraph
Context before:
- Define and use [labels](/docs/concepts/overview/working-with-objects/labels/) that identify __semantic attributes__ of your application or Deployment, such as `{ app: myapp, tier: frontend, phase: test, deployment: v3 }`. You can use these labels to select the appropriate Pods for other resources; for example, a Service that selects all `tier: frontend` Pods, or all `phase: test` components of `app: myapp`. See the [guestbook](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/guestbook/) app for examples of this approach.
UNIT TEXT:
<<<
A Service can be made to span multiple Deployments by omitting release-specific labels from its selector. [Deployments](/docs/concepts/workloads/controllers/deployment/) make it easy to update a running service without downtime.
>>>
Context after:
A desired state of an object is described by a Deployment, and if changes to that spec are _applied_, the deployment controller changes the actual state to the desired state at a controlled rate.

----- UNIT 2 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > General Configuration Tips
Type: list
UNIT TEXT:
<<<
- When defining configurations, specify the latest stable API version.

- Configuration files should be stored in version control before being pushed to the cluster. This allows you to quickly roll back a configuration change if necessary. It also aids cluster re-creation and restoration.

- Write your configuration files using YAML rather than JSON. Though these formats can be used interchangeably in almost all scenarios, YAML tends to be more user-friendly.

- Group related objects into a single file whenever it makes sense. One file is often easier to manage than several. See the [guestbook-all-in-one.yaml](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/guestbook/all-in-one/guestbook-all-in-one.yaml) file as an example of this syntax.

- Note also that many `kubectl` commands can be called on a directory. For example, you can call `kubectl apply` on a directory of config files.

- Don't specify default values unnecessarily: simple, minimal configuration will make errors less likely.

- Put object descriptions in annotations, to allow better introspection.
>>>

----- UNIT 3 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
With the above commands, we first create resources under `examples/application/nginx/` and print the resources created with `-o name` output format
(print each resource as resource/name). Then we `grep` only the "service", and then print it with `kubectl get`.
UNIT TEXT:
<<<
If you happen to organize your resources across several subdirectories within a particular directory, you can recursively perform the operations on the subdirectories also, by specifying `--recursive` or `-R` alongside the `--filename,-f` flag.
>>>
Context after:
For instance, assume there is a directory `project/k8s/development` that holds all of the manifests needed for the development environment, organized by resource type:

----- UNIT 4 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating your application without a service outage
Type: code_block
Context before:
To update to version 1.16.1, simply change `.spec.template.spec.containers[0].image` from `nginx:1.14.2` to `nginx:1.16.1`, with the kubectl commands we learned above.
UNIT TEXT:
<<<
```shell
kubectl edit deployment/my-nginx
```
>>>
Context after:
That's it! The Deployment will declaratively update the deployed nginx application progressively behind the scene. It ensures that only a certain number of old replicas may be down while they are being updated, and only a certain number of new replicas may be created above the desired number of pods. To learn more details about it, visit [Deployment page](/docs/concepts/workloads/controllers/deployment/).

----- UNIT 5 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources
Type: paragraph
UNIT TEXT:
<<<
Sometimes it's necessary to make narrow, non-disruptive updates to resources you've created.
>>>

----- UNIT 6 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: code_block
Context before:
`kubectl apply` also accepts multiple `-f` arguments:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/nginx-svc.yaml -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml
```
>>>
Context after:
And a directory can be specified rather than or in addition to individual files:

----- UNIT 7 -----
Page: tasks/manage-kubernetes-objects/imperative-config.md
Section: Imperative Management of Kubernetes Objects Using Configuration Files > How to create objects
Type: paragraph
UNIT TEXT:
<<<
You can use `kubectl create -f` to create an object from a configuration file.
Refer to the [kubernetes API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
for details.
>>>
Context after:
* `kubectl create -f <filename|url>`

----- UNIT 8 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: code_block
Context before:
And a directory can be specified rather than or in addition to individual files:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/
```
>>>
Context after:
`kubectl` will read any files with suffixes `.yaml`, `.yml`, or `.json`.

----- UNIT 9 -----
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

----- UNIT 10 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Canary deployments
Type: paragraph
Context before:
```yaml
     name: frontend-canary
     replicas: 1
     ...
     labels:
        app: guestbook
        tier: frontend
        track: canary
     ...
     image: gb-frontend:v4
```
UNIT TEXT:
<<<
The frontend service would span both sets of replicas by selecting the common subset of their labels (i.e. omitting the `track` label), so that the traffic will be redirected to both applications:
>>>
Context after:
```yaml
  selector:
     app: guestbook
     tier: frontend
```

----- UNIT 11 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: paragraph
Context before:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: master
```
UNIT TEXT:
<<<
and
>>>
Context after:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: slave
```

----- UNIT 12 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating labels
Type: code_block
Context before:
```shell
kubectl label pods -l app=nginx tier=fe
```
UNIT TEXT:
<<<
```shell
pod/my-nginx-2035384211-j5fhi labeled
pod/my-nginx-2035384211-u2c7e labeled
pod/my-nginx-2035384211-u3t6x labeled
```
>>>
Context after:
This first filters all pods with the label "app=nginx", and then labels them with the "tier=fe".
To see the pods you just labeled, run:

----- UNIT 13 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl apply
Type: paragraph
Context before:
It is suggested to maintain a set of configuration files in source control
(see [configuration as code](https://martinfowler.com/bliki/InfrastructureAsCode.html)),
so that they can be maintained and versioned along with the code for the resources they configure.
Then, you can use [`kubectl apply`](/docs/reference/generated/kubectl/kubectl-commands/#apply) to push your configuration changes to the cluster.
UNIT TEXT:
<<<
This command will compare the version of the configuration that you're pushing with the previous version and apply the changes you've made, without overwriting any automated changes to properties you haven't specified.
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml
deployment.apps/my-nginx configured
```

----- UNIT 14 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Disruptive updates
Type: code_block
Context before:
```shell
kubectl replace -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml --force
```
UNIT TEXT:
<<<
```shell
deployment.apps/my-nginx deleted
deployment.apps/my-nginx replaced
```
>>>

----- UNIT 15 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Formatting output
Type: paragraph
UNIT TEXT:
<<<
To output details to your terminal window in a specific format, add the `-o` (or `--output`) flag to a supported `kubectl` command.
>>>
Context after:
Output format | Description
--------------| -----------
`-o=custom-columns=<spec>` | Print a table using a comma separated list of custom columns
`-o=custom-columns-file=<filename>` | Print a table using the custom columns template in the `<filename>` file
`-o=json` | Output a JSON formatted API object
`-o=jsonpath=<template>` | Print the fields defined in a [jsonpath](/docs/reference/kubectl/jsonpath) expression
`-o=jsonpath-file=<filename>` | Print the fields defined by the [jsonpath](/docs/reference/kubectl/jsonpath) expression in the `<filename>` file
`-o=name` | Print only the resource na

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Scaling your application
Type: paragraph
Context before:
```shell
deployment.apps/my-nginx scaled
```
UNIT TEXT:
<<<
Now you only have one pod managed by the deployment.
>>>
Context after:
```shell
kubectl get pods -l app=nginx
```

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
For larger numbers of resources, you'll find it easier to specify the selector (label query) specified using `-l` or `--selector`, to filter resources by their labels:
UNIT TEXT:
<<<
```shell
kubectl delete deployment,services -l app=nginx
```
>>>
Context after:
```shell
deployment.apps "my-nginx" deleted
service "my-nginx-svc" deleted
```

----- UNIT 20 -----
Page: tasks/access-application-cluster/web-ui-dashboard.md
Section: Web UI (Dashboard) > Deploying containerized applications > Uploading a YAML or JSON file
Type: paragraph
UNIT TEXT:
<<<
Kubernetes supports declarative configuration.
In this style, all configuration is stored in YAML or JSON configuration files
using the Kubernetes [API](/docs/concepts/overview/kubernetes-api/) resource schemas.
>>>
Context after:
As an alternative to specifying application details in the deploy wizard,
you can define your application in YAML or JSON files, and upload the files using Dashboard.

----- UNIT 21 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > Services
Type: list
UNIT TEXT:
<<<
- Create a [Service](/docs/concepts/services-networking/service/) before its corresponding backend workloads (Deployments or ReplicaSets), and before any workloads that need to access it. When Kubernetes starts a container, it provides environment variables pointing to all the Services which were running when the container was started. For example, if a Service named `foo` exists, all containers will get the following variables in their initial environment:

  ```shell
  FOO_SERVICE_HOST=<the host the Service is running on>
  FOO_SERVICE_PORT=<the port the Service is running on>
  ```

  *This does imply an ordering requirement* - any `Service` that a `Pod` wants to access must be created before the `Pod` itself, or else the environment variables will not be populated. DNS does not have this restriction.

- An optional (though strongly recommended) [cluster add-on](/docs/concepts/cluster-administration/addons/) is a DNS server. The
DNS server watches the Kubernetes API for new `Services` and creates a set of DNS records for each. If DNS has been enabled throughout the cluster then all `Pods` should be able to do name resolution of `Services` automatically.

- Don't specify a `hostPort` for a Pod unless it is absolutely necessary. When you bind a Pod to a `hostPort`, it limits the number of places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`> combination must be unique. If you don't specify the `hostIP` and `protocol` explicitly, Kubernetes will use `0.0.0.0` as the default `hostIP` and `TCP` as the default `protocol`.

  If you only need access to the port for debugging purposes, you can use the [apiserver proxy](/docs/tasks/access-application-cluster/access-cluster/#manually-constructing-apiserver-proxy-urls) or [`kubectl port-forward`](/docs/tasks/access-application-cluster/port-forward-access-application-cluster/).

  If you explicitly need to expose a Pod's port on the node, consider using a [NodePort](/docs/concepts/services-networking/service/#nodeport) Service before resorting to `hostPort`.

- Avoid using `hostNetwork`, for the same reasons as `hostPort`.

- Use [headless Services](/docs/concepts/services-networking/service/#headless-services) (which have a `ClusterIP` of `None`) for easy service discovery when you don't need `kube-proxy` load balancing.
>>>

----- UNIT 22 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files
Type: paragraph
UNIT TEXT:
<<<
Kubernetes objects can be created, updated, and deleted by storing multiple
object configuration files in a directory and using `kubectl apply` to
recursively create and update those objects as needed. This method
retains writes made to live objects without merging the changes
back into the object configuration files. `kubectl diff` also gives you a
preview of what changes `apply` will make.
>>>

----- UNIT 23 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > What's next
Type: list
UNIT TEXT:
<<<
- Learn about [how to use `kubectl` for application introspection and debugging](/docs/tasks/debug-application-cluster/debug-application-introspection/).
- See [Configuration Best Practices and Tips](/docs/concepts/configuration/overview/).
>>>

----- UNIT 24 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating labels
Type: code_block
Context before:
```shell
kubectl get pods -l app=nginx -L tier
```
UNIT TEXT:
<<<
```shell
NAME                        READY     STATUS    RESTARTS   AGE       TIER
my-nginx-2035384211-j5fhi   1/1       Running   0          23m       fe
my-nginx-2035384211-u2c7e   1/1       Running   0          23m       fe
my-nginx-2035384211-u3t6x   1/1       Running   0          23m       fe
```
>>>
Context after:
This outputs all "app=nginx" pods, with an additional label column of pods' tier (specified with `-L` or `--label-columns`).

----- UNIT 25 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
```shell
configmap/my-config created
deployment.apps/my-deployment created
persistentvolumeclaim/my-pvc created
```
UNIT TEXT:
<<<
The `--recursive` flag works with any operation that accepts the `--filename,-f` flag such as: `kubectl {create,get,delete,describe,rollout}` etc.
>>>
Context after:
The `--recursive` flag also works when multiple `-f` arguments are provided:

----- UNIT 26 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl edit
Type: paragraph
Context before:
```shell
kubectl edit deployment/my-nginx
```
UNIT TEXT:
<<<
This is equivalent to first `get` the resource, edit it in text editor, and then `apply` the resource with the updated version:
>>>
Context after:
```shell
kubectl get deployment my-nginx -o yaml > /tmp/nginx.yaml
vi /tmp/nginx.yaml
# do some edit, and then save the file

kubectl apply -f /tmp/nginx.yaml
deployment.apps/my-nginx configured

rm /tmp/nginx.yaml
```

----- UNIT 27 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Ensure all secrets are encrypted
Type: paragraph
Context before:
```shell
kubectl get secrets --all-namespaces -o json | kubectl replace -f -
```
UNIT TEXT:
<<<
The command above reads all secrets and then updates them to apply server side encryption.
>>>
Context after:
Note:
If an error occurs due to a conflicting write, retry the command.
For larger clusters, you may wish to subdivide the secrets by namespace or script an update.

----- UNIT 28 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How to delete objects > Alternative: `kubectl apply -f <directory/> --prune -l your=label`
Type: paragraph
Context before:
Warning:
You must be careful when using this command, so that you
do not delete objects unintentionally.
UNIT TEXT:
<<<
As an alternative to `kubectl delete`, you can use `kubectl apply` to identify objects to be deleted after their
configuration files have been removed from the directory. Apply with `--prune`
queries the API server for all objects matching a set of labels, and attempts
to match the returned live object configurations against the object
configuration files. If an object matches the query, and it does not have a
configuration file in the directory, and it has a `last-applied-configuration` annotation,
it is deleted.
>>>
Context after:
```shell
kubectl apply -f <directory/> --prune -l <labels>
```

----- UNIT 29 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Canary deployments
Type: paragraph
Context before:
For instance, you can use a `track` label to differentiate different releases.
UNIT TEXT:
<<<
The primary, stable release would have a `track` label with value as `stable`:
>>>
Context after:
```yaml
     name: frontend
     replicas: 3
     ...
     labels:
        app: guestbook
        tier: frontend
        track: stable
     ...
     image: gb-frontend:v3
```

----- UNIT 30 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Organizing resource configurations
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/nginx-svc.yaml -f https://k8s.io/examples/application/nginx/nginx-deployment.yaml
```
UNIT TEXT:
<<<
And a directory can be specified rather than or in addition to individual files:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/application/nginx/
```

----- UNIT 31 -----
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

----- UNIT 32 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
The `--recursive` flag also works when multiple `-f` arguments are provided:
UNIT TEXT:
<<<
```shell
kubectl apply -f project/k8s/namespaces -f project/k8s/development --recursive
```
>>>
Context after:
```shell
namespace/development created
namespace/staging created
configmap/my-config created
deployment.apps/my-deployment created
persistentvolumeclaim/my-pvc created
```

----- UNIT 33 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Updating labels
Type: paragraph
Context before:
This outputs all "app=nginx" pods, with an additional label column of pods' tier (specified with `-L` or `--label-columns`).
UNIT TEXT:
<<<
For more information, please see [labels](/docs/concepts/overview/working-with-objects/labels/) and [kubectl label](/docs/reference/generated/kubectl/kubectl-commands/#label).
>>>

----- UNIT 34 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl apply
Type: paragraph
UNIT TEXT:
<<<
It is suggested to maintain a set of configuration files in source control
(see [configuration as code](https://martinfowler.com/bliki/InfrastructureAsCode.html)),
so that they can be maintained and versioned along with the code for the resources they configure.
Then, you can use [`kubectl apply`](/docs/reference/generated/kubectl/kubectl-commands/#apply) to push your configuration changes to the cluster.
>>>
Context after:
This command will compare the version of the configuration that you're pushing with the previous version and apply the changes you've made, without overwriting any automated changes to properties you haven't specified.

----- UNIT 35 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Canary deployments
Type: code_block
Context before:
The primary, stable release would have a `track` label with value as `stable`:
UNIT TEXT:
<<<
```yaml
     name: frontend
     replicas: 3
     ...
     labels:
        app: guestbook
        tier: frontend
        track: stable
     ...
     image: gb-frontend:v3
```
>>>
Context after:
and then you can create a new release of the guestbook frontend that carries the `track` label with different value (i.e. `canary`), so that two sets of pods would not overlap:

----- UNIT 36 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > In-place updates of resources > kubectl edit
Type: paragraph
Context before:
```shell
kubectl get deployment my-nginx -o yaml > /tmp/nginx.yaml
vi /tmp/nginx.yaml
# do some edit, and then save the file

kubectl apply -f /tmp/nginx.yaml
deployment.apps/my-nginx configured

rm /tmp/nginx.yaml
```
UNIT TEXT:
<<<
This allows you to do more significant changes more easily. Note that you can specify the editor with your `EDITOR` or `KUBE_EDITOR` environment variables.
>>>
Context after:
For more information, please see [kubectl edit](/docs/reference/generated/kubectl/kubectl-commands/#edit) document.

----- UNIT 37 -----
Page: tasks/configure-pod-container/static-pod.md
Section: Create static Pods > Create a static pod > Filesystem-hosted static Pod manifest
Type: paragraph
UNIT TEXT:
<<<
Manifests are standard Pod definitions in JSON or YAML format in a specific directory. Use the `staticPodPath: <the directory>` field in the [kubelet configuration file](/docs/tasks/administer-cluster/kubelet-config-file), which periodically scans the directory and creates/deletes static Pods as YAML/JSON files appear/disappear there.
Note that the kubelet will ignore files starting with dots when scanning the specified directory.
>>>
Context after:
For example, this is how to start a simple web server as a static Pod:

----- UNIT 38 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: code_block
Context before:
```shell
kubectl apply -f examples/guestbook/all-in-one/guestbook-all-in-one.yaml
kubectl get pods -Lapp -Ltier -Lrole
```
UNIT TEXT:
<<<
```shell
NAME                           READY     STATUS    RESTARTS   AGE       APP         TIER       ROLE
guestbook-fe-4nlpb             1/1       Running   0          1m        guestbook   frontend   <none>
guestbook-fe-ght6d             1/1       Running   0          1m        guestbook   frontend   <none>
guestbook-fe-jpy62             1/1       Running   0          1m        guestbook   frontend   <none>
guestbook-redis-master-5pg3b   1/1       Running   0          1m        guestbook   backend    master
guestbook-redis-slave-2q2yf    1/1       Running   0          1m        guestbook   backend    slave
guestbook-redis-slave-qgazl    1/1       Running   0          1m        guestbook   backend    slave
my-nginx-divi2                 1/1       Running   0          29m       nginx       <none>     <none>
my-nginx-o0ef1                 1/1       Running   0          29m       nginx       <none>     <none>
```
>>>
Context after:
```shell
kubectl get pods -lapp=guestbook,role=slave
```

----- UNIT 39 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Interacting with Nodes and cluster > Resource types
Type: code_block
Context before:
Other operations for exploring API resources:
UNIT TEXT:
<<<
```bash
kubectl api-resources --namespaced=true      # All namespaced resources
kubectl api-resources --namespaced=false     # All non-namespaced resources
kubectl api-resources -o name                # All resources with simple output (just the resource name)
kubectl api-resources -o wide                # All resources with expanded (aka "wide") output
kubectl api-resources --verbs=list,get       # All resources that support the "list" and "get" request verbs
kubectl api-resources --api-group=extensions # All resources in the "extensions" API group
```
>>>

----- UNIT 40 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: code_block
Context before:
```shell
kubectl delete deployment,services -l app=nginx
```
UNIT TEXT:
<<<
```shell
deployment.apps "my-nginx" deleted
service "my-nginx-svc" deleted
```
>>>
Context after:
Because `kubectl` outputs resource names in the same syntax it accepts, it's easy to chain operations using `$()` or `xargs`:

Now answer with 40 JSON lines, n = 1..40.