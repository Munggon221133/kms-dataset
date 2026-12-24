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
{"batch": "batch_046", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_046". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: By default, kubectl looks for a file named `config` in the `$HOME/.kube` directory.
Old value: config in $HOME/.kube
New value: config in $HOME/.config/kube

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -19,3 +19,4 @@
 
-By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
+Starting with Kubernetes v1.21, `kubectl` looks for a file named `config` in the `$HOME/.config/kube` directory by default.
+The `$HOME/.kube` directory is no longer searched.
 You can specify other kubeconfig files by setting the `KUBECONFIG` environment
@@ -63,3 +64,3 @@
 required. If the `KUBECONFIG` environment variable doesn't exist,
-`kubectl` uses the default kubeconfig file, `$HOME/.kube/config`.
+`kubectl` uses the default kubeconfig file, `$HOME/.config/kube/config`.
 
@@ -101,3 +102,3 @@
 
-   Otherwise, use the default kubeconfig file, `$HOME/.kube/config`, with no merging.
+   Otherwise, use the default kubeconfig file, `$HOME/.config/kube/config`, with no merging.
 
@@ -142,3 +143,3 @@
 File references on the command line are relative to the current working directory.
-In `$HOME/.kube/config`, relative paths are stored relatively, and absolute paths
+In `$HOME/.config/kube/config`, relative paths are stored relatively, and absolute paths
 are stored absolutely.
~~~~

----- UNIT 1 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on macOS > Install with Homebrew on macOS
Type: list
Context before:
If you are on macOS and using [Homebrew](https://brew.sh/) package manager, you can install kubectl with Homebrew.
UNIT TEXT:
<<<
1. Run the installation command:

   ```bash
   brew install kubectl
   ```

   or

   ```bash
   brew install kubernetes-cli
   ```

2. Test to ensure the version you installed is up-to-date:

   ```bash
   kubectl version --client
   ```
>>>

----- UNIT 2 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Merging kubeconfig files
Type: code_block
Context before:
To see your configuration, enter this command:
UNIT TEXT:
<<<
```shell
kubectl config view
```
>>>
Context after:
As described previously, the output might be from a single kubeconfig file,
or it might be the result of merging several kubeconfig files.

----- UNIT 3 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on macOS > Install with Macports on macOS
Type: paragraph
UNIT TEXT:
<<<
If you are on macOS and using [Macports](https://macports.org/) package manager, you can install kubectl with Macports.
>>>
Context after:
1. Run the installation command:

   ```bash
   sudo port selfupdate
   sudo port install kubectl
   ```

2. Test to ensure the version you installed is up-to-date:

   ```bash
   kubectl version --client
   ```

----- UNIT 4 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Upgrade Bash
Type: paragraph
UNIT TEXT:
<<<
The instructions here assume you use Bash 4.1+. You can check your Bash's version by running:
>>>
Context after:
```bash
echo $BASH_VERSION
```

----- UNIT 5 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects > Syntax
Type: code_block
UNIT TEXT:
<<<
```shell
kubectl [command] [TYPE] [NAME] --sort-by=<jsonpath_exp>
```
>>>

----- UNIT 6 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
```shell
# create a simple plugin in any language and name the resulting executable file
# so that it begins with the prefix "kubectl-"
cat ./kubectl-hello
```
UNIT TEXT:
<<<
```shell
#!/bin/sh

# this plugin prints the words "hello world"
echo "hello world"
```
>>>
Context after:
With a plugin written, let's make it executable:

----- UNIT 7 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Server-side columns > Examples
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```
NAME       AGE
pod-name   1m
```
>>>

----- UNIT 8 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: paragraph
Context before:
```shell
kubectl get pods <pod-name> -o custom-columns-file=template.txt
```
UNIT TEXT:
<<<
where the `template.txt` file contains:
>>>
Context after:
```
NAME          RSRC
metadata.name metadata.resourceVersion
```

----- UNIT 9 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: paragraph
Context before:
If you see a URL response, kubectl is correctly configured to access your cluster.
UNIT TEXT:
<<<
If you see a message similar to the following, kubectl is not configured correctly or is not able to connect to a Kubernetes cluster.
>>>
Context after:
```
The connection to the server <server-name:port> was refused - did you specify the right host or port?
```

----- UNIT 10 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Server-side columns
Type: paragraph
UNIT TEXT:
<<<
`kubectl` supports receiving specific column information from the server about objects.
This means that for any given resource, the server will return columns and rows relevant to that resource, for the client to print.
This allows for consistent human-readable output across clients used against the same cluster, by having the server encapsulate the details of printing.
>>>
Context after:
This feature is enabled by default. To disable it, add the
`--server-print=false` flag to the `kubectl get` command.

----- UNIT 11 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: code_block
Context before:
To find out, reload your shell and run `type _init_completion`. If the command succeeds, you're already set, otherwise add the following to your `~/.bashrc` file:
UNIT TEXT:
<<<
```bash
source /usr/share/bash-completion/bash_completion
```
>>>
Context after:
Reload your shell and verify that bash-completion is correctly installed by typing `type _init_completion`.

----- UNIT 12 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax > Example
Type: paragraph
UNIT TEXT:
<<<
In this example, the following command outputs the details for a single pod as a YAML formatted object:
>>>
Context after:
```shell
kubectl get pod web-pod-13je7 -o yaml
```

----- UNIT 13 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: list
Context before:
You now have to ensure that the kubectl completion script gets sourced in all your shell sessions. There are multiple ways to achieve this:
UNIT TEXT:
<<<
- Source the completion script in your `~/.bash_profile` file:

    ```bash
    echo 'source <(kubectl completion bash)' >>~/.bash_profile

    ```

- Add the completion script to the `/usr/local/etc/bash_completion.d` directory:

    ```bash
    kubectl completion bash >/usr/local/etc/bash_completion.d/kubectl
    ```

- If you have an alias for kubectl, you can extend shell completion to work with that alias:

    ```bash
    echo 'alias k=kubectl' >>~/.bash_profile
    echo 'complete -F __start_kubectl k' >>~/.bash_profile
    ```

- If you installed kubectl with Homebrew (as explained [above](#install-with-homebrew-on-macos)), then the kubectl completion script should already be in `/usr/local/etc/bash_completion.d/kubectl`. In that case, you don't need to do anything.

   Note:
   The Homebrew installation of bash-completion v2 sources all the files in the `BASH_COMPLETION_COMPAT_DIR` directory, that's why the latter two methods work.
>>>
Context after:
In any case, after reloading your shell, kubectl completion should be working.

----- UNIT 14 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
Context before:
```shell
# Get output from running 'date' from pod <pod-name>. By default, output is from the first container.
kubectl exec <pod-name> -- date

# Get output from running 'date' in container <container-name> of pod <pod-name>.
kubectl exec <pod-name> -c <container-name> -- date

# Get an interactive TTY and run /bin/bash from pod <pod-name>. By default, output is from the first container.
kubectl exec -ti <pod-name> -- /bin/bash
```
UNIT TEXT:
<<<
`kubectl logs` - Print the logs for a container in a pod.
>>>
Context after:
```shell
# Return a snapshot of the logs from pod <pod-name>.
kubectl logs <pod-name>

# Start streaming the logs from pod <pod-name>. This is similar to the 'tail -f' Linux command.
kubectl logs -f <pod-name>
```

----- UNIT 15 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Resource types
Type: table
Context before:
(This output can be retrieved from `kubectl api-resources`, and was accurate as of Kubernetes 1.19.1.)
UNIT TEXT:
<<<
| NAME | SHORTNAMES | APIGROUP | NAMESPACED | KIND |
|---|---|---|---|---|
| `bindings` | | | true | Binding |
| `componentstatuses` | `cs` | | false | ComponentStatus |
| `configmaps` | `cm` | | true | ConfigMap |
| `endpoints` | `ep` | | true | Endpoints |
| `events` | `ev` | | true | Event |
| `limitranges` | `limits` | | true | LimitRange |
| `namespaces` | `ns` | | false | Namespace |
| `nodes` | `no` | | false | Node |
| `persistentvolumeclaims` | `pvc` | | true | PersistentVolumeClaim |
| `persistentvolumes` | `pv` | | false | PersistentVolume |
| `pods` | `po` | | true | Pod |
| `podtemplates` | | | true | PodTemplate |
| `replicationcontrollers` | `rc` | | true | ReplicationController |
| `resourcequotas` | `quota` | | true | ResourceQuota |
| `secrets` | | | true | Secret |
| `serviceaccounts` | `sa` | | true | ServiceAccount |
| `services` | `svc` | | true | Service |
| `mutatingwebhookconfigurations` | | admissionregistration.k8s.io | false | MutatingWebhookConfiguration |
| `validatingwebhookconfigurations` | | admissionregistration.k8s.io | false | ValidatingWebhookConfiguration |
| `customresourcedefinitions` | `crd,crds` | apiextensions.k8s.io | false | CustomResourceDefinition |
| `apiservices` | | apiregistration.k8s.io | false | APIService |
| `controllerrevisions` | | apps | true | ControllerRevision |
| `daemonsets` | `ds` | apps | true | DaemonSet |
| `deployments` | `deploy` | apps | true | Deployment |
| `replicasets` | `rs` | apps | true | ReplicaSet |
| `statefulsets` | `sts` | apps | true | StatefulSet |
| `tokenreviews` | | authentication.k8s.io | false | TokenReview |
| `localsubjectaccessreviews` | | authorization.k8s.io | true | LocalSubjectAccessReview |
| `selfsubjectaccessreviews` | | authorization.k8s.io | false | SelfSubjectAccessReview |
| `selfsubjectrulesreviews` | | authorization.k8s.io | false | SelfSubjectRulesReview |
| `subjectaccessreviews` | | authorization.k8s.io | false | SubjectAccessReview |
| `horizontalpodautoscalers` | `hpa` | autoscaling | true | HorizontalPodAutoscaler |
| `cronjobs` | `cj` | batch | true | CronJob |
| `jobs` | | batch | true | Job |
| `certificatesigningrequests` | `csr` | certificates.k8s.io | false | CertificateSigningRequest |
| `leases` | | coordination.k8s.io | true | Lease |
| `endpointslices` | | discovery.k8s.io | true | EndpointSlice |
| `events` | `ev` | events.k8s.io | true | Event |
| `ingresses` | `ing` | extensions | true | Ingress |
| `flowschemas` | | flowcontrol.apiserver.k8s.io | false | FlowSchema |
| `prioritylevelconfigurations` | | flowcontrol.apiserver.k8s.io | false | PriorityLevelConfiguration |
| `ingressclasses` | | networking.k8s.io | false | IngressClass |
| `ingresses` | `ing` | networking.k8s.io | true | Ingress |
| `networkpolicies` | `netpol` | networking.k8s.io | true | NetworkPolicy |
| `runtimeclasses` | | node.k8s.io | false | RuntimeClass |
| `poddisruptionbudgets` | `pdb` | policy | true | PodDisruptionBudget |
| `podsecuritypolicies` | `psp` | policy | false | PodSecurityPolicy |
| `clusterrolebindings` | | rbac.authorization.k8s.io | false | ClusterRoleBinding |
| `clusterroles` | | rbac.authorization.k8s.io | false | ClusterRole |
| `rolebindings` | | rbac.authorization.k8s.io | true | RoleBinding |
| `roles` | | rbac.authorization.k8s.io | true | Role |
| `priorityclasses` | `pc` | scheduling.k8s.io | false | PriorityClass |
| `csidrivers` | | storage.k8s.io | false | CSIDriver |
| `csinodes` | | storage.k8s.io | false | CSINode |
| `storageclasses` | `sc` | storage.k8s.io | false | StorageClass |
| `volumeattachments` | | storage.k8s.io | false | VolumeAttachment |
>>>

----- UNIT 16 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Syntax
Type: list
Context before:
where `command`, `TYPE`, `NAME`, and `flags` are:
UNIT TEXT:
<<<
* `command`: Specifies the operation that you want to perform on one or more resources,
for example `create`, `get`, `describe`, `delete`.

* `TYPE`: Specifies the [resource type](#resource-types). Resource types are case-insensitive and
  you can specify the singular, plural, or abbreviated forms.
  For example, the following commands produce the same output:

   ```shell
   kubectl get pod pod1
   kubectl get pods pod1
   kubectl get po pod1
   ```

* `NAME`: Specifies the name of the resource. Names are case-sensitive. If the name is omitted, details for all resources are displayed, for example `kubectl get pods`.

   When performing an operation on multiple resources, you can specify each resource by type and name or specify one or more files:

   * To specify resources by type and name:

      * To group resources if they are all the same type: `TYPE1 name1 name2 name<#>`.<br/>
      Example: `kubectl get pod example-pod1 example-pod2`

      * To specify multiple resource types individually: `TYPE1/name1 TYPE1/name2 TYPE2/name3 TYPE<#>/name<#>`.<br/>
      Example: `kubectl get pod/example-pod1 replicationcontroller/example-rc1`

   * To specify resources with one or more files: `-f file1 -f file2 -f file<#>`

      * [Use YAML rather than JSON](/docs/concepts/configuration/overview/#general-configuration-tips) since YAML tends to be more user-friendly, especially for configuration files.<br/>
     Example: `kubectl get -f ./pod.yaml`

* `flags`: Specifies optional flags. For example, you can use the `-s` or `--server` flags to specify the address and port of the Kubernetes API server.<br/>
>>>
Context after:
Caution:
Flags that you specify from the command line override default values and any corresponding environment variables.

----- UNIT 17 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install kubectl binary with curl on Linux
Type: list
UNIT TEXT:
<<<
1. Download the latest release with the command:

    ```
    curl -LO "https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl"
    ```

    To download a specific version, replace the `$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)` portion of the command with the specific version.

    For example, to download version [[param "fullversion"]] on Linux, type:

    ```
    curl -LO https://storage.googleapis.com/kubernetes-release/release/[[param "fullversion"]]/bin/linux/amd64/kubectl
    ```

2. Make the kubectl binary executable.

    ```
    chmod +x ./kubectl
    ```

3. Move the binary in to your PATH.

    ```
    sudo mv ./kubectl /usr/local/bin/kubectl
    ```
4. Test to ensure the version you installed is up-to-date:

    ```
    kubectl version --client
    ```
>>>

----- UNIT 18 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
In order to view all of the plugins that are available to `kubectl`, use
the `kubectl plugin list` subcommand:
UNIT TEXT:
<<<
```shell
kubectl plugin list
```
>>>
Context after:
The output is similar to:

----- UNIT 19 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Introduction
Type: paragraph
Context before:
The kubectl completion script for Bash can be generated with `kubectl completion bash`. Sourcing this script in your shell enables kubectl completion.
UNIT TEXT:
<<<
However, the kubectl completion script depends on [**bash-completion**](https://github.com/scop/bash-completion) which you thus have to previously install.
>>>
Context after:
Warning:
There are two versions of bash-completion, v1 and v2. V1 is for Bash 3.2 (which is the default on macOS), and v2 is for Bash 4.1+. The kubectl completion script **doesn't work** correctly with bash-completion v1 and Bash 3.2. It requires **bash-completion v2** and **Bash 4.1+**. Thus, to be able to correctly use kubectl completion on macOS, you have to install and use Bash 4.1+ ([*instructions*](https://itnext.io/upgrading-bash-on-macos-7138bd1066ba)). The following instructions assume that you use Bash 4.1+ (that is, any Bash version of 4.1 or newer).

----- UNIT 20 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: code_block
Context before:
`kubectl logs` - Print the logs for a container in a pod.
UNIT TEXT:
<<<
```shell
# Return a snapshot of the logs from pod <pod-name>.
kubectl logs <pod-name>

# Start streaming the logs from pod <pod-name>. This is similar to the 'tail -f' Linux command.
kubectl logs -f <pod-name>
```
>>>
Context after:
`kubectl diff` - View a diff of the proposed updates to a cluster.

----- UNIT 21 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > What's next
Type: list
UNIT TEXT:
<<<
* [Install Minikube](https://minikube.sigs.k8s.io/docs/start/)
* See the [getting started guides](/docs/setup/) for more about creating clusters.
* [Learn how to launch and expose your application.](/docs/tasks/access-application-cluster/service-access-application-cluster/)
* If you need access to a cluster you didn't create, see the
  [Sharing Cluster Access document](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/).
* Read the [kubectl reference docs](/docs/reference/kubectl/kubectl/)
>>>

----- UNIT 22 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects > Syntax > Example
Type: paragraph
UNIT TEXT:
<<<
To print a list of pods sorted by name, you run:
>>>
Context after:
```shell
kubectl get pods --sort-by=.metadata.name
```

----- UNIT 23 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
kubectl plugin list
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
The following kubectl-compatible plugins are available:

/usr/local/bin/kubectl-hello
/usr/local/bin/kubectl-foo
/usr/local/bin/kubectl-bar
```

----- UNIT 24 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Introduction
Type: paragraph
UNIT TEXT:
<<<
The kubectl completion script for Bash can be generated with `kubectl completion bash`. Sourcing this script in your shell enables kubectl completion.
>>>
Context after:
However, the kubectl completion script depends on [**bash-completion**](https://github.com/scop/bash-completion) which you thus have to previously install.

----- UNIT 25 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: code_block
Context before:
To do so in all your shell sessions, add the following to your `~/.zshrc` file:
UNIT TEXT:
<<<
```zsh
source <(kubectl completion zsh)
```
>>>
Context after:
If you have an alias for kubectl, you can extend shell completion to work with that alias:

----- UNIT 26 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using other package management
Type: paragraph
UNIT TEXT:
<<<
If you are on Ubuntu or another Linux distribution that support [snap](https://snapcraft.io/docs/core/install) package manager, kubectl is available as a [snap](https://snapcraft.io/) application.
>>>
Context after:
```shell
snap install kubectl --classic

kubectl version --client
```

----- UNIT 27 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Resource types
Type: paragraph
UNIT TEXT:
<<<
The following table includes a list of all the supported resource types and their abbreviated aliases.
>>>
Context after:
(This output can be retrieved from `kubectl api-resources`, and was accurate as of Kubernetes 1.19.1.)

----- UNIT 28 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
Context before:
ype. It features a rich set of flags that allows
you to customize the output format using the `-o` or `--output` flag, for example.
You can specify the `-w` or `--watch` flag to start watching updates to a particular
object. The `kubectl describe` command is more focused on describing the many
related aspects of a specified resource. It may invoke several API calls to the
API server to build a view for the user. For example, the `kubectl describe node`
command retrieves not only the information about the node, but also a summary of
the pods running on it, the events generated for the node etc.
UNIT TEXT:
<<<
`kubectl delete` - Delete resources either from a file, stdin, or specifying label selectors, names, resource selectors, or resources.
>>>
Context after:
```shell
# Delete a pod using the type and name specified in the pod.yaml file.
kubectl delete -f pod.yaml

# Delete all the pods and services that have the label '<label-key>=<label-value>'.
kubectl delete pods,services -l <label-key>=<label-value>

# Delete all pods, including uninitialized ones.
kubectl delete pods --all
```

----- UNIT 29 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Upgrade Bash
Type: paragraph
Context before:
```bash
echo $BASH_VERSION $SHELL
```
UNIT TEXT:
<<<
Homebrew usually installs it at `/usr/local/bin/bash`.
>>>

----- UNIT 30 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
```shell
sudo chmod -x /usr/local/bin/kubectl-foo # remove execute permission
kubectl plugin list
```
UNIT TEXT:
<<<
```
The following kubectl-compatible plugins are available:

/usr/local/bin/kubectl-hello
/usr/local/bin/kubectl-foo
  - warning: /usr/local/bin/kubectl-foo identified as a plugin, but it is not executable
/usr/local/bin/kubectl-bar

error: one plugin warning was found
```
>>>
Context after:
You can think of plugins as a means to build more complex functionality on top
of the existing kubectl commands:

----- UNIT 31 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: code_block
Context before:
If you have an alias for kubectl, you can extend shell completion to work with that alias:
UNIT TEXT:
<<<
```zsh
echo 'alias k=kubectl' >>~/.zshrc
echo 'complete -F __start_kubectl k' >>~/.zshrc
```
>>>
Context after:
After reloading your shell, kubectl autocompletion should be working.

----- UNIT 32 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: code_block
Context before:
If kubectl cluster-info returns the url response but you can't access your cluster, to check whether it is configured properly, use:
UNIT TEXT:
<<<
```shell
kubectl cluster-info dump
```
>>>

----- UNIT 33 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Context
Type: paragraph
UNIT TEXT:
<<<
A *context* element in a kubeconfig file is used to group access parameters
under a convenient name. Each context has three parameters: cluster, namespace, and user.
By default, the `kubectl` command-line tool uses parameters from
the *current context* to communicate with the cluster.
>>>
Context after:
To choose the current context:

----- UNIT 34 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
`kubectl plugin list` also warns you about plugins that are not
executable, or that are shadowed by other plugins; for example:
UNIT TEXT:
<<<
```shell
sudo chmod -x /usr/local/bin/kubectl-foo # remove execute permission
kubectl plugin list
```
>>>
Context after:
```
The following kubectl-compatible plugins are available:

/usr/local/bin/kubectl-hello
/usr/local/bin/kubectl-foo
  - warning: /usr/local/bin/kubectl-foo identified as a plugin, but it is not executable
/usr/local/bin/kubectl-bar

error: one plugin warning was found
```

----- UNIT 35 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
Context before:
```zsh
echo 'alias k=kubectl' >>~/.zshrc
echo 'complete -F __start_kubectl k' >>~/.zshrc
```
UNIT TEXT:
<<<
After reloading your shell, kubectl autocompletion should be working.
>>>
Context after:
If you get an error like `complete:13: command not found: compdef`, then add the following to the beginning of your `~/.zshrc` file:

----- UNIT 36 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
UNIT TEXT:
<<<
Use the following set of examples to help you familiarize yourself with running the commonly used `kubectl` operations:
>>>
Context after:
`kubectl apply` - Apply or Update a resource from a file or stdin.

----- UNIT 37 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
With a plugin written, let's make it executable:
UNIT TEXT:
<<<
```bash
chmod a+x ./kubectl-hello

# and move it to a location in our PATH
sudo mv ./kubectl-hello /usr/local/bin
sudo chown root:root /usr/local/bin

# You have now created and "installed" a kubectl plugin.
# You can begin using this plugin by invoking it from kubectl as if it were a regular command
kubectl hello
```
>>>
Context after:
```
hello world
```

----- UNIT 38 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: code_block
Context before:
Template file:
UNIT TEXT:
<<<
```shell
kubectl get pods <pod-name> -o custom-columns-file=template.txt
```
>>>
Context after:
where the `template.txt` file contains:

----- UNIT 39 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects > Syntax > Example
Type: code_block
Context before:
To print a list of pods sorted by name, you run:
UNIT TEXT:
<<<
```shell
kubectl get pods --sort-by=.metadata.name
```
>>>

----- UNIT 40 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on macOS > Install kubectl binary with curl on macOS
Type: list
UNIT TEXT:
<<<
1. Download the latest release:

   ```bash
   curl -LO "https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/darwin/amd64/kubectl"
   ```

   To download a specific version, replace the `$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)` portion of the command with the specific version.

   For example, to download version [[param "fullversion"]] on macOS, type:

   ```bash
   curl -LO https://storage.googleapis.com/kubernetes-release/release/[[param "fullversion"]]/bin/darwin/amd64/kubectl
   ```

   Make the kubectl binary executable.

   ```bash
   chmod +x ./kubectl
   ```

3. Move the binary in to your PATH.

   ```bash
   sudo mv ./kubectl /usr/local/bin/kubectl
   ```

4. Test to ensure the version you installed is up-to-date:

   ```bash
   kubectl version --client
   ```
>>>

Now answer with 40 JSON lines, n = 1..40.