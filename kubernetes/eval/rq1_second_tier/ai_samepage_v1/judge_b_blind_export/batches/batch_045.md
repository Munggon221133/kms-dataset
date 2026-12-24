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
{"batch": "batch_045", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_045". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
cat ./kubectl-whoami
```
UNIT TEXT:
<<<
The next few examples assume that you already made `kubectl-whoami` have
the following contents:
>>>
Context after:
```shell
#!/bin/bash

# this plugin makes use of the `kubectl config` command in order to output
# information about the current user, based on the currently selected context
kubectl config view --template='{{ range .contexts }}{{ if eq .name "'$(kubectl config current-context)'" }}Current user: {{ printf "%s\n" .context.user }}{{ end }}{{ end }}'
```

----- UNIT 2 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Introduction
Type: paragraph
UNIT TEXT:
<<<
The kubectl completion script for Bash can be generated with the command `kubectl completion bash`. Sourcing the completion script in your shell enables kubectl autocompletion.
>>>
Context after:
However, the completion script depends on [**bash-completion**](https://github.com/scop/bash-completion), which means that you have to install this software first (you can test if you have bash-completion already installed by running `type _init_completion`).

----- UNIT 3 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: code_block
Context before:
`kubectl apply` - Apply or Update a resource from a file or stdin.
UNIT TEXT:
<<<
```shell
# Create a service using the definition in example-service.yaml.
kubectl apply -f example-service.yaml

# Create a replication controller using the definition in example-controller.yaml.
kubectl apply -f example-controller.yaml

# Create the objects that are defined in any .yaml, .yml, or .json file within the <directory> directory.
kubectl apply -f <directory>
```
>>>
Context after:
`kubectl get` - List one or more resources.

----- UNIT 4 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
You can think of plugins as a means to build more complex functionality on top
of the existing kubectl commands:
UNIT TEXT:
<<<
```shell
cat ./kubectl-whoami
```
>>>
Context after:
The next few examples assume that you already made `kubectl-whoami` have
the following contents:

----- UNIT 5 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: code_block
Context before:
If you get an error like `complete:13: command not found: compdef`, then add the following to the beginning of your `~/.zshrc` file:
UNIT TEXT:
<<<
```zsh
autoload -Uz compinit
compinit
```
>>>

----- UNIT 6 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Server-side columns > Examples
Type: code_block
Context before:
To print information about the status of a pod, use a command like the following:
UNIT TEXT:
<<<
```shell
kubectl get pods <pod-name> --server-print=false
```
>>>
Context after:
The output is similar to:

----- UNIT 7 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```
The following kubectl-compatible plugins are available:

/usr/local/bin/kubectl-hello
/usr/local/bin/kubectl-foo
/usr/local/bin/kubectl-bar
```
UNIT TEXT:
<<<
`kubectl plugin list` also warns you about plugins that are not
executable, or that are shadowed by other plugins; for example:
>>>
Context after:
```shell
sudo chmod -x /usr/local/bin/kubectl-foo # remove execute permission
kubectl plugin list
```

----- UNIT 8 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > What's next
Type: list
UNIT TEXT:
<<<
* Start using the [kubectl](/docs/reference/generated/kubectl/kubectl-commands/) commands.

* To find out more about plugins, take a look at the [example cli plugin](https://github.com/kubernetes/sample-cli-plugin).
>>>

----- UNIT 9 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax
Type: table
Context before:
Depending on the `kubectl` operation, the following output formats are supported:
UNIT TEXT:
<<<
Output format | Description
--------------| -----------
`-o custom-columns=<spec>` | Print a table using a comma separated list of [custom columns](#custom-columns).
`-o custom-columns-file=<filename>` | Print a table using the [custom columns](#custom-columns) template in the `<filename>` file.
`-o json` | Output a JSON formatted API object.
`-o jsonpath=<template>` | Print the fields defined in a [jsonpath](/docs/reference/kubectl/jsonpath/) expression.
`-o jsonpath-file=<filename>` | Print the fields defined by the [jsonpath](/docs/reference/kubectl/jsonpath/) expression in the `<filename>` file.
`-o name` | Print only the resource name and nothing else.
`-o wide` | Output in the plain-text format with any additional information. For pods, the node name is included.
`-o yaml` | Output a YAML formatted API object.
>>>

----- UNIT 10 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: paragraph
Context before:
```
NAME          RSRC
metadata.name metadata.resourceVersion
```
UNIT TEXT:
<<<
The result of running either command is similar to:
>>>
Context after:
```
NAME           RSRC
submit-queue   610995
```

----- UNIT 11 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: code_block
Context before:
`kubectl describe` - Display detailed state of one or more resources, including the uninitialized ones by default.
UNIT TEXT:
<<<
```shell
# Display the details of the node with name <node-name>.
kubectl describe nodes <node-name>

# Display the details of the pod with name <pod-name>.
kubectl describe pods/<pod-name>

# Display the details of all the pods that are managed by the replication controller named <rc-name>.
# Remember: Any pods that are created by the replication controller get prefixed with the name of the replication controller.
kubectl describe pods <rc-name>

# Describe all pods
kubectl describe pods
```
>>>
Context after:
Note:
The `kubectl get` command is usually used for retrieving one or more
resources of the same resource type. It features a rich set of flags that allows
you to customize the output format using the `-o` or `--output` flag, for example.
You can specify the `-w` or `--watch` flag to start watching updates to a particular
object. The `kubectl describe` command is more focused on describing the many
related aspects of a specified resource. It may invoke several API calls to the
API server to build a view for the user. For example, the `kubectl describe node`
command retrieves not only the infor

----- UNIT 12 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Download as part of the Google Cloud SDK
Type: paragraph
UNIT TEXT:
<<<
You can install kubectl as part of the Google Cloud SDK.
>>>
Context after:
1. Install the [Google Cloud SDK](https://cloud.google.com/sdk/).

2. Run the `kubectl` installation command:

   ```shell
   gcloud components install kubectl
   ```

3. Test to ensure the version you installed is up-to-date:

   ```shell
   kubectl version --client
   ```

----- UNIT 13 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Introduction
Type: paragraph
Context before:
The kubectl completion script for Bash can be generated with the command `kubectl completion bash`. Sourcing the completion script in your shell enables kubectl autocompletion.
UNIT TEXT:
<<<
However, the completion script depends on [**bash-completion**](https://github.com/scop/bash-completion), which means that you have to install this software first (you can test if you have bash-completion already installed by running `type _init_completion`).
>>>

----- UNIT 14 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: paragraph
Context before:
For example, if you are intending to run a Kubernetes cluster on your laptop (locally), you will need a tool like Minikube to be installed first and then re-run the commands stated above.
UNIT TEXT:
<<<
If kubectl cluster-info returns the url response but you can't access your cluster, to check whether it is configured properly, use:
>>>
Context after:
```shell
kubectl cluster-info dump
```

----- UNIT 15 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Operations
Type: table
Context before:
The following table includes short descriptions and the general syntax for all of the `kubectl` operations:
UNIT TEXT:
<<<
Operation | Syntax | Description
-------------------- | -------------------- | --------------------
`alpha` | `kubectl alpha SUBCOMMAND [flags]` | List the available commands that correspond to alpha features, which are not enabled in Kubernetes clusters by default.
`annotate` | <code>kubectl annotate (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) KEY_1=VAL_1 ... KEY_N=VAL_N [--overwrite] [--all] [--resource-version=version] [flags]</code> | Add or update the annotations of one or more resources.
`api-resources` | `kubectl api-resources [flags]` | List the API resources that are available.
`api-versions` | `kubectl api-versions [flags]` | List the API versions that are available.
`apply` | `kubectl apply -f FILENAME [flags]`| Apply a configuration change to a resource from a file or stdin.
`attach` | `kubectl attach POD -c CONTAINER [-i] [-t] [flags]` | Attach to a running container either to view the output stream or interact with the container (stdin).
`auth` | `kubectl auth [flags] [options]` | Inspect authorization.
`autoscale` | <code>kubectl autoscale (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) [--min=MINPODS] --max=MAXPODS [--cpu-percent=CPU] [flags]</code> | Automatically scale the set of pods that are managed by a replication controller.
`certificate` | `kubectl certificate SUBCOMMAND [options]` | Modify certificate resources.
`cluster-info` | `kubectl cluster-info [flags]` | Display endpoint information about the master and services in the cluster.
`completion` | `kubectl completion SHELL [options]` | Output shell completion code for the specified shell (bash or zsh).
`config` | `kubectl config SUBCOMMAND [flags]` | Modifies kubeconfig files. See the individual subcommands for details.
`convert` | `kubectl convert -f FILENAME [options]` | Convert config files between different API versions. Both YAML and JSON formats are accepted.
`cordon` | `kubectl cordon NODE [options]` | Mark node as unschedulable.
`cp` | `kubectl cp <file-spec-src> <file-spec-dest> [options]` | Copy files and directories to and from containers.
`create` | `kubectl create -f FILENAME [flags]` | Create one or more resources from a file or stdin.
`delete` | <code>kubectl delete (-f FILENAME &#124; TYPE [NAME &#124; /NAME &#124; -l label &#124; --all]) [flags]</code> | Delete resources either from a file, stdin, or specifying label selectors, names, resource selectors, or resources.
`describe` | <code>kubectl describe (-f FILENAME &#124; TYPE [NAME_PREFIX &#124; /NAME &#124; -l label]) [flags]</code> | Display the detailed state of one or more resources.
`diff` | `kubectl diff -f FILENAME [flags]`| Diff file or stdin against live configuration.
`drain` | `kubectl drain NODE [options]` | Drain node in preparation for maintenance.
`edit` | <code>kubectl edit (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) [flags]</code> | Edit and update the definition of one or more resources on the server by using the default editor.
`exec` | `kubectl exec POD [-c CONTAINER] [-i] [-t] [flags] [-- COMMAND [args...]]` | Execute a command against a container in a pod.
`explain` | `kubectl explain [--recursive=false] [flags]` | Get documentation of various resources. For instance pods, nodes, services, etc.
`expose` | <code>kubectl expose (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) [--port=port] [--protocol=TCP&#124;UDP] [--target-port=number-or-name] [--name=name] [--external-ip=external-ip-of-service] [--type=type] [flags]</code> | Expose a replication controller, service, or pod as a new Kubernetes service.
`get` | <code>kubectl get (-f FILENAME &#124; TYPE [NAME &#124; /NAME &#124; -l label]) [--watch] [--sort-by=FIELD] [[-o &#124; --output]=OUTPUT_FORMAT] [flags]</code> | List one or more resources.
`kustomize` | `kubectl kustomize <dir> [flags] [options]` | List a set of API resources generated from instructions in a kustomization.yaml file. The argument must be the path to the directory containing the file, or a git repository URL with a path suffix specifying same with respect to the repository root.
`label` | <code>kubectl label (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) KEY_1=VAL_1 ... KEY_N=VAL_N [--overwrite] [--all] [--resource-version=version] [flags]</code> | Add or update the labels of one or more resources.
`logs` | `kubectl logs POD [-c CONTAINER] [--follow] [flags]` | Print the logs for a container in a pod.
`options` | `kubectl options` | List of global command-line options, which apply to all commands.
`patch` | <code>kubectl patch (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) --patch PATCH [flags]</code> | Update one or more fields of a resource by using the strategic merge patch process.
`plugin` | `kubectl plugin [flags] [options]` | Provides utilities for interacting with plugins.
`port-forward` | `kubectl port-forward POD [LOCAL_PORT:]REMOTE_PORT [...[LOCAL_PORT_N:]REMOTE_PORT_N] [flags]` | Forward one or more local ports to a pod.
`proxy` | `kubectl proxy [--port=PORT] [--www=static-dir] [--www-prefix=prefix] [--api-prefix=prefix] [flags]` | Run a proxy to the Kubernetes API server.
`replace` | `kubectl replace -f FILENAME` | Replace a resource from a file or stdin.
`rollout` | `kubectl rollout SUBCOMMAND [options]` | Manage the rollout of a resource. Valid resource types include: deployments, daemonsets and statefulsets.
`run` | <code>kubectl run NAME --image=image [--env="key=value"] [--port=port] [--dry-run=server&#124;client&#124;none] [--overrides=inline-json] [flags]</code> | Run a specified image on the cluster.
`scale` | <code>kubectl scale (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) --replicas=COUNT [--resource-version=version] [--current-replicas=count] [flags]</code> | Update the size of the specified replication controller.
`set` | `kubectl set SUBCOMMAND [options]` | Configure application resources.
`taint` | `kubectl taint NODE NAME KEY_1=VAL_1:TAINT_EFFECT_1 ... KEY_N=VAL_N:TAINT_EFFECT_N [options]` | Update the taints on one or more nodes.
`top` | `kubectl top [flags] [options]` | Display Resource (CPU/Memory/Storage) usage.
`uncordon` | `kubectl uncordon NODE [options]` | Mark node as schedulable.
`version` | `kubectl version [--client] [flags]` | Display the Kubernetes version running on the client and server.
`wait` | <code>kubectl wait ([-f FILENAME] &#124; resource.group/resource.name &#124; resource.group [(-l label &#124; --all)]) [--for=delete&#124;--for condition=available] [options]</code> | Experimental: Wait for a specific condition on one or many resources.
>>>
Context after:
To learn more about command operations, see the [kubectl](/docs/reference/kubectl/kubectl/) reference documentation.

----- UNIT 16 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Context
Type: code_block
Context before:
To choose the current context:
UNIT TEXT:
<<<
```
kubectl config use-context
```
>>>

----- UNIT 17 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
Context before:
ut format and include additional information (such as node name).
kubectl get pods -o wide

# List the replication controller with the specified name in plain-text output format. Tip: You can shorten and replace the 'replicationcontroller' resource type with the alias 'rc'.
kubectl get replicationcontroller <rc-name>

# List all replication controllers and services together in plain-text output format.
kubectl get rc,services

# List all daemon sets in plain-text output format.
kubectl get ds

# List all pods running on node server01
kubectl get pods --field-selector=spec.nodeName=server01
```
UNIT TEXT:
<<<
`kubectl describe` - Display detailed state of one or more resources, including the uninitialized ones by default.
>>>
Context after:
```shell
# Display the details of the node with name <node-name>.
kubectl describe nodes <node-name>

# Display the details of the pod with name <pod-name>.
kubectl describe pods/<pod-name>

# Display the details of all the pods that are managed by the replication controller named <rc-name>.
# Remember: Any pods that are created by the replication controller get prefixed with the name of the replication controller.
kubectl describe pods <rc-name>

# Describe all pods
kubectl describe pods
```

----- UNIT 18 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: paragraph
UNIT TEXT:
<<<
bash-completion is provided by many package managers (see [here](https://github.com/scop/bash-completion#installation)). You can install it with `apt-get install bash-completion` or `yum install bash-completion`, etc.
>>>
Context after:
The above commands create `/usr/share/bash-completion/bash_completion`, which is the main script of bash-completion. Depending on your package manager, you have to manually source this file in your `~/.bashrc` file.

----- UNIT 19 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
Context before:
```shell
# Return a snapshot of the logs from pod <pod-name>.
kubectl logs <pod-name>

# Start streaming the logs from pod <pod-name>. This is similar to the 'tail -f' Linux command.
kubectl logs -f <pod-name>
```
UNIT TEXT:
<<<
`kubectl diff` - View a diff of the proposed updates to a cluster.
>>>
Context after:
```shell
# Diff resources included in "pod.json".
kubectl diff -f pod.json

# Diff file read from stdin.
cat service.yaml | kubectl diff -f -
```

----- UNIT 20 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Merging kubeconfig files
Type: paragraph
UNIT TEXT:
<<<
To see your configuration, enter this command:
>>>
Context after:
```shell
kubectl config view
```

----- UNIT 21 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: code_block
Context before:
If you have an alias for kubectl, you can extend shell completion to work with that alias:
UNIT TEXT:
<<<
```bash
echo 'alias k=kubectl' >>~/.bashrc
echo 'complete -F __start_kubectl k' >>~/.bashrc
```
>>>
Context after:
Note:
bash-completion sources all completion scripts in `/etc/bash_completion.d`.

----- UNIT 22 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
Context before:
```bash
echo 'alias k=kubectl' >>~/.bashrc
echo 'complete -F __start_kubectl k' >>~/.bashrc
```
UNIT TEXT:
<<<
Note:
bash-completion sources all completion scripts in `/etc/bash_completion.d`.
>>>
Context after:
Both approaches are equivalent. After reloading your shell, kubectl autocompletion should be working.

----- UNIT 23 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: paragraph
Context before:
```
The connection to the server <server-name:port> was refused - did you specify the right host or port?
```
UNIT TEXT:
<<<
For example, if you are intending to run a Kubernetes cluster on your laptop (locally), you will need a tool like Minikube to be installed first and then re-run the commands stated above.
>>>
Context after:
If kubectl cluster-info returns the url response but you can't access your cluster, to check whether it is configured properly, use:

----- UNIT 24 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options
Type: paragraph
UNIT TEXT:
<<<
Use the following sections for information about how you can format or sort the output of certain commands. For details about which commands support the various output options, see the [kubectl](/docs/reference/kubectl/kubectl/) reference documentation.
>>>

----- UNIT 25 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
```bash
chmod a+x ./kubectl-hello

# and move it to a location in our PATH
sudo mv ./kubectl-hello /usr/local/bin
sudo chown root:root /usr/local/bin

# You have now created and "installed" a kubectl plugin.
# You can begin using this plugin by invoking it from kubectl as if it were a regular command
kubectl hello
```
UNIT TEXT:
<<<
```
hello world
```
>>>
Context after:
```shell
# You can "uninstall" a plugin, by removing it from the folder in your
# $PATH where you placed it
sudo rm /usr/local/bin/kubectl-hello
```

----- UNIT 26 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
Use the following set of examples to help you familiarize yourself with writing and using `kubectl` plugins:
UNIT TEXT:
<<<
```shell
# create a simple plugin in any language and name the resulting executable file
# so that it begins with the prefix "kubectl-"
cat ./kubectl-hello
```
>>>
Context after:
```shell
#!/bin/sh

# this plugin prints the words "hello world"
echo "hello world"
```

----- UNIT 27 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
Context before:
Note:
bash-completion sources all completion scripts in `/etc/bash_completion.d`.
UNIT TEXT:
<<<
Both approaches are equivalent. After reloading your shell, kubectl autocompletion should be working.
>>>

----- UNIT 28 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install kubectl binary with curl on Windows
Type: paragraph
Context before:
amd64/kubectl.exe).

   Or if you have `curl` installed, use this command:

   ```bash
   curl -LO https://storage.googleapis.com/kubernetes-release/release/[[param "fullversion"]]/bin/windows/amd64/kubectl.exe
   ```

   To find out the latest stable version (for example, for scripting), take a look at [https://storage.googleapis.com/kubernetes-release/release/stable.txt](https://storage.googleapis.com/kubernetes-release/release/stable.txt).

2. Add the binary in to your PATH.

3. Test to ensure the version of `kubectl` is the same as downloaded:

   ```bash
   kubectl version --client
   ```
UNIT TEXT:
<<<
Note:
[Docker Desktop for Windows](https://docs.docker.com/docker-for-windows/#kubernetes) adds its own version of `kubectl` to PATH.
If you have installed Docker Desktop before, you may need to place your PATH entry before the one added by the Docker Desktop installer or remove the Docker Desktop's `kubectl`.
>>>

----- UNIT 29 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > What's next
Type: list
UNIT TEXT:
<<<
* [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
* [`kubectl config`](/docs/reference/generated/kubectl/kubectl-commands#config)
>>>

----- UNIT 30 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
# You can "uninstall" a plugin, by removing it from the folder in your
# $PATH where you placed it
sudo rm /usr/local/bin/kubectl-hello
```
UNIT TEXT:
<<<
In order to view all of the plugins that are available to `kubectl`, use
the `kubectl plugin list` subcommand:
>>>
Context after:
```shell
kubectl plugin list
```

----- UNIT 31 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax > Example
Type: paragraph
Context before:
```shell
kubectl get pod web-pod-13je7 -o yaml
```
UNIT TEXT:
<<<
Remember: See the [kubectl](/docs/reference/kubectl/kubectl/) reference documentation
for details about which output format is supported by each command.
>>>

----- UNIT 32 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Syntax
Type: paragraph
UNIT TEXT:
<<<
Use the following syntax to run `kubectl` commands from your terminal window:
>>>
Context after:
```shell
kubectl [command] [TYPE] [NAME] [flags]
```

----- UNIT 33 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
Context before:
ctl, you can extend shell completion to work with that alias:

    ```bash
    echo 'alias k=kubectl' >>~/.bash_profile
    echo 'complete -F __start_kubectl k' >>~/.bash_profile
    ```

- If you installed kubectl with Homebrew (as explained [above](#install-with-homebrew-on-macos)), then the kubectl completion script should already be in `/usr/local/etc/bash_completion.d/kubectl`. In that case, you don't need to do anything.

   Note:
   The Homebrew installation of bash-completion v2 sources all the files in the `BASH_COMPLETION_COMPAT_DIR` directory, that's why the latter two methods work.
UNIT TEXT:
<<<
In any case, after reloading your shell, kubectl completion should be working.
>>>
Context after:
The kubectl completion script for Zsh can be generated with the command `kubectl completion zsh`. Sourcing the completion script in your shell enables kubectl autocompletion.

----- UNIT 34 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: code_block
Context before:
where the `template.txt` file contains:
UNIT TEXT:
<<<
```
NAME          RSRC
metadata.name metadata.resourceVersion
```
>>>
Context after:
The result of running either command is similar to:

----- UNIT 35 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: paragraph
UNIT TEXT:
<<<
Inline:
>>>
Context after:
```shell
kubectl get pods <pod-name> -o custom-columns=NAME:.metadata.name,RSRC:.metadata.resourceVersion
```

----- UNIT 36 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Introduction
Type: paragraph
Context before:
However, the kubectl completion script depends on [**bash-completion**](https://github.com/scop/bash-completion) which you thus have to previously install.
UNIT TEXT:
<<<
Warning:
There are two versions of bash-completion, v1 and v2. V1 is for Bash 3.2 (which is the default on macOS), and v2 is for Bash 4.1+. The kubectl completion script **doesn't work** correctly with bash-completion v1 and Bash 3.2. It requires **bash-completion v2** and **Bash 4.1+**. Thus, to be able to correctly use kubectl completion on macOS, you have to install and use Bash 4.1+ ([*instructions*](https://itnext.io/upgrading-bash-on-macos-7138bd1066ba)). The following instructions assume that you use Bash 4.1+ (that is, any Bash version of 4.1 or newer).
>>>

----- UNIT 37 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Resource types
Type: paragraph
Context before:
The following table includes a list of all the supported resource types and their abbreviated aliases.
UNIT TEXT:
<<<
(This output can be retrieved from `kubectl api-resources`, and was accurate as of Kubernetes 1.19.1.)
>>>
Context after:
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
| `podte

----- UNIT 38 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install with Powershell from PSGallery
Type: paragraph
Context before:
1. Run the installation commands (making sure to specify a `DownloadLocation`):

   ```powershell
   Install-Script -Name 'install-kubectl' -Scope CurrentUser -Force
   install-kubectl.ps1 [-DownloadLocation <path>]
    ```

   Note:
   If you do not specify a `DownloadLocation`, `kubectl` will be installed in the user's temp Directory.

   The installer creates `$HOME/.kube` and instructs it to create a config file.

2. Test to ensure the version you installed is up-to-date:

   ```powershell
   kubectl version --client
   ```
UNIT TEXT:
<<<
Note:
Updating the installation is performed by rerunning the two commands listed in step 1.
>>>

----- UNIT 39 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: paragraph
Context before:
```bash
export BASH_COMPLETION_COMPAT_DIR="/usr/local/etc/bash_completion.d"
[[ -r "/usr/local/etc/profile.d/bash_completion.sh" ]] && . "/usr/local/etc/profile.d/bash_completion.sh"
```
UNIT TEXT:
<<<
Reload your shell and verify that bash-completion v2 is correctly installed with `type _init_completion`.
>>>

----- UNIT 40 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: code_block
Context before:
`kubectl delete` - Delete resources either from a file, stdin, or specifying label selectors, names, resource selectors, or resources.
UNIT TEXT:
<<<
```shell
# Delete a pod using the type and name specified in the pod.yaml file.
kubectl delete -f pod.yaml

# Delete all the pods and services that have the label '<label-key>=<label-value>'.
kubectl delete pods,services -l <label-key>=<label-value>

# Delete all pods, including uninitialized ones.
kubectl delete pods --all
```
>>>
Context after:
`kubectl exec` - Execute a command against a container in a pod.

Now answer with 40 JSON lines, n = 1..40.