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
{"batch": "batch_044", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_044". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Overview of kubectl > Syntax
Type: paragraph
Context before:
Caution:
Flags that you specify from the command line override default values and any corresponding environment variables.
UNIT TEXT:
<<<
If you need help, just run `kubectl help` from the terminal window.
>>>

----- UNIT 2 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using native package management
Type: paragraph
Context before:
sudo apt-get update && sudo apt-get install -y apt-transport-https gnupg2 curl
curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
echo "deb https://apt.kubernetes.io/ kubernetes-xenial main" | sudo tee -a /etc/apt/sources.list.d/kubernetes.list
sudo apt-get update
sudo apt-get install -y kubectl
UNIT TEXT:
<<<
cat <<EOF > /etc/yum.repos.d/kubernetes.repo
[kubernetes]
name=Kubernetes
baseurl=https://packages.cloud.google.com/yum/repos/kubernetes-el7-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOF
yum install -y kubectl
>>>

----- UNIT 3 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
#!/bin/sh

# this plugin prints the words "hello world"
echo "hello world"
```
UNIT TEXT:
<<<
With a plugin written, let's make it executable:
>>>
Context after:
```bash
chmod a+x ./kubectl-hello

# and move it to a location in our PATH
sudo mv ./kubectl-hello /usr/local/bin
sudo chown root:root /usr/local/bin

# You have now created and "installed" a kubectl plugin.
# You can begin using this plugin by invoking it from kubectl as if it were a regular command
kubectl hello
```

----- UNIT 4 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on macOS > Install with Macports on macOS
Type: list
Context before:
If you are on macOS and using [Macports](https://macports.org/) package manager, you can install kubectl with Macports.
UNIT TEXT:
<<<
1. Run the installation command:

   ```bash
   sudo port selfupdate
   sudo port install kubectl
   ```

2. Test to ensure the version you installed is up-to-date:

   ```bash
   kubectl version --client
   ```
>>>

----- UNIT 5 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: code_block
Context before:
Inline:
UNIT TEXT:
<<<
```shell
kubectl get pods <pod-name> -o custom-columns=NAME:.metadata.name,RSRC:.metadata.resourceVersion
```
>>>
Context after:
Template file:

----- UNIT 6 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
Context before:
- Source the completion script in your `~/.bashrc` file:

   ```bash
   echo 'source <(kubectl completion bash)' >>~/.bashrc
   ```
- Add the completion script to the `/etc/bash_completion.d` directory:

   ```bash
   kubectl completion bash >/etc/bash_completion.d/kubectl
   ```
UNIT TEXT:
<<<
If you have an alias for kubectl, you can extend shell completion to work with that alias:
>>>
Context after:
```bash
echo 'alias k=kubectl' >>~/.bashrc
echo 'complete -F __start_kubectl k' >>~/.bashrc
```

----- UNIT 7 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: paragraph
Context before:
```bash
source /usr/share/bash-completion/bash_completion
```
UNIT TEXT:
<<<
Reload your shell and verify that bash-completion is correctly installed by typing `type _init_completion`.
>>>

----- UNIT 8 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Download as part of the Google Cloud SDK
Type: list
Context before:
You can install kubectl as part of the Google Cloud SDK.
UNIT TEXT:
<<<
1. Install the [Google Cloud SDK](https://cloud.google.com/sdk/).

2. Run the `kubectl` installation command:

   ```shell
   gcloud components install kubectl
   ```

3. Test to ensure the version you installed is up-to-date:

   ```shell
   kubectl version --client
   ```
>>>

----- UNIT 9 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: paragraph
Context before:
Note:
As mentioned, these instructions assume you use Bash 4.1+, which means you will install bash-completion v2 (in contrast to Bash 3.2 and bash-completion v1, in which case kubectl completion won't work).
UNIT TEXT:
<<<
You can test if you have bash-completion v2 already installed with `type _init_completion`. If not, you can install it with Homebrew:
>>>
Context after:
```bash
brew install bash-completion@2
```

----- UNIT 10 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: paragraph
Context before:
bash-completion is provided by many package managers (see [here](https://github.com/scop/bash-completion#installation)). You can install it with `apt-get install bash-completion` or `yum install bash-completion`, etc.
UNIT TEXT:
<<<
The above commands create `/usr/share/bash-completion/bash_completion`, which is the main script of bash-completion. Depending on your package manager, you have to manually source this file in your `~/.bashrc` file.
>>>
Context after:
To find out, reload your shell and run `type _init_completion`. If the command succeeds, you're already set, otherwise add the following to your `~/.bashrc` file:

----- UNIT 11 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install on Windows using Chocolatey or Scoop
Type: paragraph
Context before:
  choco install kubernetes-cli
   ```

   ```powershell
   scoop install kubectl
   ```

2. Test to ensure the version you installed is up-to-date:

   ```powershell
   kubectl version --client
   ```

3. Navigate to your home directory:

   ```powershell
   # If you're using cmd.exe, run: cd %USERPROFILE%
   cd ~
   ```

4. Create the `.kube` directory:

   ```powershell
   mkdir .kube
   ```

5. Change to the `.kube` directory you just created:

   ```powershell
   cd .kube
   ```

6. Configure kubectl to use a remote Kubernetes cluster:

   ```powershell
   New-Item config -type file
   ```
UNIT TEXT:
<<<
Note:
Edit the config file with a text editor of your choice, such as Notepad.
>>>

----- UNIT 12 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
Context before:
Use the following set of examples to help you familiarize yourself with running the commonly used `kubectl` operations:
UNIT TEXT:
<<<
`kubectl apply` - Apply or Update a resource from a file or stdin.
>>>
Context after:
```shell
# Create a service using the definition in example-service.yaml.
kubectl apply -f example-service.yaml

# Create a replication controller using the definition in example-controller.yaml.
kubectl apply -f example-controller.yaml

# Create the objects that are defined in any .yaml, .yml, or .json file within the <directory> directory.
kubectl apply -f <directory>
```

----- UNIT 13 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Operations
Type: paragraph
UNIT TEXT:
<<<
The following table includes short descriptions and the general syntax for all of the `kubectl` operations:
>>>
Context after:
Operation | Syntax | Description
-------------------- | -------------------- | --------------------
`alpha` | `kubectl alpha SUBCOMMAND [flags]` | List the available commands that correspond to alpha features, which are not enabled in Kubernetes clusters by default.
`annotate` | <code>kubectl annotate (-f FILENAME &#124; TYPE NAME &#124; TYPE/NAME) KEY_1=VAL_1 ... KEY_N=VAL_N [--overwrite] [--all] [--resource-version=version] [flags]</code> | Add or update the annotations of one or more resources.
`api-resources` | `kubectl api-resources [flags]` | List the API resources that are available.
`a

----- UNIT 14 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Operations
Type: paragraph
Context before:
FECT_N [options]` | Update the taints on one or more nodes.
`top` | `kubectl top [flags] [options]` | Display Resource (CPU/Memory/Storage) usage.
`uncordon` | `kubectl uncordon NODE [options]` | Mark node as schedulable.
`version` | `kubectl version [--client] [flags]` | Display the Kubernetes version running on the client and server.
`wait` | <code>kubectl wait ([-f FILENAME] &#124; resource.group/resource.name &#124; resource.group [(-l label &#124; --all)]) [--for=delete&#124;--for condition=available] [options]</code> | Experimental: Wait for a specific condition on one or many resources.
UNIT TEXT:
<<<
To learn more about command operations, see the [kubectl](/docs/reference/kubectl/kubectl/) reference documentation.
>>>

----- UNIT 15 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax
Type: code_block
UNIT TEXT:
<<<
```shell
kubectl [command] [TYPE] [NAME] -o <output_format>
```
>>>
Context after:
Depending on the `kubectl` operation, the following output formats are supported:

----- UNIT 16 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install kubectl binary with curl on Windows
Type: list
UNIT TEXT:
<<<
1. Download the latest release [[param "fullversion"]] from [this link](https://storage.googleapis.com/kubernetes-release/release/[[param "fullversion"]]/bin/windows/amd64/kubectl.exe).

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
>>>
Context after:
Note:
[Docker Desktop for Windows](https://docs.docker.com/docker-for-windows/#kubernetes) adds its own version of `kubectl` to PATH.
If you have installed Docker Desktop before, you may need to place your PATH entry before the one added by the Docker Desktop installer or remove the Docker Desktop's `kubectl`.

----- UNIT 17 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install with Powershell from PSGallery
Type: list
Context before:
If you are on Windows and using [Powershell Gallery](https://www.powershellgallery.com/) package manager, you can install and update kubectl with Powershell.
UNIT TEXT:
<<<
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
>>>
Context after:
Note:
Updating the installation is performed by rerunning the two commands listed in step 1.

----- UNIT 18 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Upgrade Bash
Type: code_block
Context before:
Reload your shell and verify that the desired version is being used:
UNIT TEXT:
<<<
```bash
echo $BASH_VERSION $SHELL
```
>>>
Context after:
Homebrew usually installs it at `/usr/local/bin/bash`.

----- UNIT 19 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Upgrade Bash
Type: paragraph
Context before:
```bash
echo $BASH_VERSION
```
UNIT TEXT:
<<<
If it is too old, you can install/upgrade it using Homebrew:
>>>
Context after:
```bash
brew install bash
```

----- UNIT 20 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Context
Type: paragraph
Context before:
A *context* element in a kubeconfig file is used to group access parameters
under a convenient name. Each context has three parameters: cluster, namespace, and user.
By default, the `kubectl` command-line tool uses parameters from
the *current context* to communicate with the cluster.
UNIT TEXT:
<<<
To choose the current context:
>>>
Context after:
```
kubectl config use-context
```

----- UNIT 21 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using native package management
Type: paragraph
UNIT TEXT:
<<<
sudo apt-get update && sudo apt-get install -y apt-transport-https gnupg2 curl
curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
echo "deb https://apt.kubernetes.io/ kubernetes-xenial main" | sudo tee -a /etc/apt/sources.list.d/kubernetes.list
sudo apt-get update
sudo apt-get install -y kubectl
>>>
Context after:
cat <<EOF > /etc/yum.repos.d/kubernetes.repo
[kubernetes]
name=Kubernetes
baseurl=https://packages.cloud.google.com/yum/repos/kubernetes-el7-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOF
yum install -y kubectl

----- UNIT 22 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install with Powershell from PSGallery
Type: paragraph
UNIT TEXT:
<<<
If you are on Windows and using [Powershell Gallery](https://www.powershellgallery.com/) package manager, you can install and update kubectl with Powershell.
>>>
Context after:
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

----- UNIT 23 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Syntax
Type: paragraph
Context before:
e1 TYPE1/name2 TYPE2/name3 TYPE<#>/name<#>`.<br/>
      Example: `kubectl get pod/example-pod1 replicationcontroller/example-rc1`

   * To specify resources with one or more files: `-f file1 -f file2 -f file<#>`

      * [Use YAML rather than JSON](/docs/concepts/configuration/overview/#general-configuration-tips) since YAML tends to be more user-friendly, especially for configuration files.<br/>
     Example: `kubectl get -f ./pod.yaml`

* `flags`: Specifies optional flags. For example, you can use the `-s` or `--server` flags to specify the address and port of the Kubernetes API server.<br/>
UNIT TEXT:
<<<
Caution:
Flags that you specify from the command line override default values and any corresponding environment variables.
>>>
Context after:
If you need help, just run `kubectl help` from the terminal window.

----- UNIT 24 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Windows > Install on Windows using Chocolatey or Scoop
Type: list
UNIT TEXT:
<<<
1. To install kubectl on Windows you can use either [Chocolatey](https://chocolatey.org) package manager or [Scoop](https://scoop.sh) command-line installer.

   ```powershell
   choco install kubernetes-cli
   ```

   ```powershell
   scoop install kubectl
   ```

2. Test to ensure the version you installed is up-to-date:

   ```powershell
   kubectl version --client
   ```

3. Navigate to your home directory:

   ```powershell
   # If you're using cmd.exe, run: cd %USERPROFILE%
   cd ~
   ```

4. Create the `.kube` directory:

   ```powershell
   mkdir .kube
   ```

5. Change to the `.kube` directory you just created:

   ```powershell
   cd .kube
   ```

6. Configure kubectl to use a remote Kubernetes cluster:

   ```powershell
   New-Item config -type file
   ```
>>>
Context after:
Note:
Edit the config file with a text editor of your choice, such as Notepad.

----- UNIT 25 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output
Type: paragraph
UNIT TEXT:
<<<
The default output format for all `kubectl` commands is the human readable plain-text format. To output details to your terminal window in a specific format, you can add either the `-o` or `--output` flags to a supported `kubectl` command.
>>>

----- UNIT 26 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Server-side columns > Examples
Type: paragraph
Context before:
```shell
kubectl get pods <pod-name> --server-print=false
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
NAME       AGE
pod-name   1m
```

----- UNIT 27 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
UNIT TEXT:
<<<
You now need to ensure that the kubectl completion script gets sourced in all your shell sessions. There are two ways in which you can do this:
>>>
Context after:
- Source the completion script in your `~/.bashrc` file:

   ```bash
   echo 'source <(kubectl completion bash)' >>~/.bashrc
   ```
- Add the completion script to the `/etc/bash_completion.d` directory:

   ```bash
   kubectl completion bash >/etc/bash_completion.d/kubectl
   ```

----- UNIT 28 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
Context before:
```shell
# Create a service using the definition in example-service.yaml.
kubectl apply -f example-service.yaml

# Create a replication controller using the definition in example-controller.yaml.
kubectl apply -f example-controller.yaml

# Create the objects that are defined in any .yaml, .yml, or .json file within the <directory> directory.
kubectl apply -f <directory>
```
UNIT TEXT:
<<<
`kubectl get` - List one or more resources.
>>>
Context after:
```shell
# List all pods in plain-text output format.
kubectl get pods

# List all pods in plain-text output format and include additional information (such as node name).
kubectl get pods -o wide

# List the replication controller with the specified name in plain-text output format. Tip: You can shorten and replace the 'replicationcontroller' resource type with the alias 'rc'.
kubectl get replicationcontroller <rc-name>

# List all replication controllers and services together in plain-text output format.
kubectl get rc,services

# List all daemon sets in plain-text output format.
kubectl get

----- UNIT 29 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: code_block
Context before:
`kubectl diff` - View a diff of the proposed updates to a cluster.
UNIT TEXT:
<<<
```shell
# Diff resources included in "pod.json".
kubectl diff -f pod.json

# Diff file read from stdin.
cat service.yaml | kubectl diff -f -
```
>>>

----- UNIT 30 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: paragraph
Context before:
```shell
kubectl cluster-info
```
UNIT TEXT:
<<<
If you see a URL response, kubectl is correctly configured to access your cluster.
>>>
Context after:
If you see a message similar to the following, kubectl is not configured correctly or is not able to connect to a Kubernetes cluster.

----- UNIT 31 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax
Type: paragraph
Context before:
```shell
kubectl [command] [TYPE] [NAME] -o <output_format>
```
UNIT TEXT:
<<<
Depending on the `kubectl` operation, the following output formats are supported:
>>>
Context after:
Output format | Description
--------------| -----------
`-o custom-columns=<spec>` | Print a table using a comma separated list of [custom columns](#custom-columns).
`-o custom-columns-file=<filename>` | Print a table using the [custom columns](#custom-columns) template in the `<filename>` file.
`-o json` | Output a JSON formatted API object.
`-o jsonpath=<template>` | Print the fields defined in a [jsonpath](/docs/reference/kubectl/jsonpath/) expression.
`-o jsonpath-file=<filename>` | Print the fields defined by the [jsonpath](/docs/reference/kubectl/jsonpath/) expression in the `<filename>`

----- UNIT 32 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects
Type: paragraph
UNIT TEXT:
<<<
To output objects to a sorted list in your terminal window, you can add the `--sort-by` flag to a supported `kubectl` command. Sort your objects by specifying any numeric or string field with the `--sort-by` flag. To specify a field, use a [jsonpath](/docs/reference/kubectl/jsonpath/) expression.
>>>

----- UNIT 33 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on macOS > Install with Homebrew on macOS
Type: paragraph
UNIT TEXT:
<<<
If you are on macOS and using [Homebrew](https://brew.sh/) package manager, you can install kubectl with Homebrew.
>>>
Context after:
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

----- UNIT 34 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Install bash-completion
Type: paragraph
Context before:
```bash
brew install bash-completion@2
```
UNIT TEXT:
<<<
As stated in the output of this command, add the following to your `~/.bash_profile` file:
>>>
Context after:
```bash
export BASH_COMPLETION_COMPAT_DIR="/usr/local/etc/bash_completion.d"
[[ -r "/usr/local/etc/profile.d/bash_completion.sh" ]] && . "/usr/local/etc/profile.d/bash_completion.sh"
```

----- UNIT 35 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Before you begin
Type: paragraph
UNIT TEXT:
<<<
You must use a kubectl version that is within one minor version difference of your cluster.
For example, a v1.2 client should work with v1.1, v1.2, and v1.3 master.
Using the latest version of kubectl helps avoid unforeseen issues.
>>>

----- UNIT 36 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax > Example
Type: code_block
Context before:
In this example, the following command outputs the details for a single pod as a YAML formatted object:
UNIT TEXT:
<<<
```shell
kubectl get pod web-pod-13je7 -o yaml
```
>>>
Context after:
Remember: See the [kubectl](/docs/reference/kubectl/kubectl/) reference documentation
for details about which output format is supported by each command.

----- UNIT 37 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns
Type: paragraph
UNIT TEXT:
<<<
To define custom columns and output only the details that you want into a table, you can use the `custom-columns` option.
You can choose to define the custom columns inline or use a template file: `-o custom-columns=<spec>` or `-o custom-columns-file=<filename>`.
>>>

----- UNIT 38 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enabling shell autocompletion
Type: paragraph
UNIT TEXT:
<<<
kubectl provides autocompletion support for Bash and Zsh, which can save you a lot of typing.
>>>
Context after:
Below are the procedures to set up autocompletion for Bash (including the difference between Linux and macOS) and Zsh.

----- UNIT 39 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Upgrade Bash
Type: code_block
Context before:
If it is too old, you can install/upgrade it using Homebrew:
UNIT TEXT:
<<<
```bash
brew install bash
```
>>>
Context after:
Reload your shell and verify that the desired version is being used:

----- UNIT 40 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Optional kubectl configurations > Enable kubectl autocompletion
Type: paragraph
Context before:
```zsh
source <(kubectl completion zsh)
```
UNIT TEXT:
<<<
If you have an alias for kubectl, you can extend shell completion to work with that alias:
>>>
Context after:
```zsh
echo 'alias k=kubectl' >>~/.zshrc
echo 'complete -F __start_kubectl k' >>~/.zshrc
```

Now answer with 40 JSON lines, n = 1..40.