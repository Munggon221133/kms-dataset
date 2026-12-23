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
{"batch": "batch_018", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_018". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The base directory for the reference-docs repository is $GOPATH/src/github.com/kubernetes-sigs/reference-docs.
Old value: $GOPATH/src/github.com/kubernetes-sigs/reference-docs
New value: $GOPATH/src/k8s.io/reference-docs

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -74,3 +74,5 @@
 [kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs)
-repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
+repository is `$GOPATH/src/k8s.io/reference-docs.`
+Starting with Kubernetes v1.21, this location replaces
+`$GOPATH/src/github.com/kubernetes-sigs/reference-docs`, which is no longer used.
 The remaining steps refer to your base directory as `<rdocs-base>`.
~~~~

----- UNIT 1 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Setting up the local repositories
Type: code_block
Context before:
If you don't already have the kubernetes/website repository, get it now:
UNIT TEXT:
<<<
```shell
git clone https://github.com/<your-username>/website $GOPATH/src/github.com/<your-username>/website
```
>>>
Context after:
Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:

----- UNIT 2 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > gitRepo (deprecated)
Type: paragraph
Context before:
Warning:
The `gitRepo` volume type is deprecated. To provision a container with a git repo, mount an [EmptyDir](#emptydir) into an InitContainer that clones the repo using git, then mount the [EmptyDir](#emptydir) into the Pod's container.
UNIT TEXT:
<<<
A `gitRepo` volume is an example of a volume plugin. This plugin
mounts an empty directory and clones a git repository into this directory
for your Pod to use.
>>>
Context after:
Here is an example of a `gitRepo` volume:

----- UNIT 3 -----
Page: contribute/new-content/overview.md
Section: Contributing new content overview > Tools for contributors
Type: paragraph
UNIT TEXT:
<<<
The [doc contributors tools](https://github.com/kubernetes/website/tree/master/content/en/docs/doc-contributor-tools) directory in the `kubernetes/website` repository contains tools to help your contribution journey go more smoothly.
>>>

----- UNIT 4 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
cd <k8s-base>
git checkout v1.17.0
git pull https://github.com/kubernetes/kubernetes v1.17.0
```
UNIT TEXT:
<<<
If you do not need to edit the `kubectl` source code, follow the instructions for
[Setting build variables](#setting-build-variables).
>>>

----- UNIT 5 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Customizing reference.yml
Type: code_block
Context before:
In `reference.yml`, `files` contains a list of `src` and `dst` fields.
The `src` field contains the location of a generated Markdown file in the cloned
`kubernetes-sigs/reference-docs` build directory, and the `dst` field specifies
where to copy this file in the cloned `kubernetes/website` repository.
For example:
UNIT TEXT:
<<<
```yaml
repos:
- name: reference-docs
  remote: https://github.com/kubernetes-sigs/reference-docs.git
  files:
  - src: gen-compdocs/build/kube-apiserver.md
    dst: content/en/docs/reference/command-line-tools-reference/kube-apiserver.md
  ...
```
>>>
Context after:
Note that when there are many files to be copied from the same source directory
to the same destination directory, you can use wildcards in the value given to
`src`. You must provide the directory name as the value for `dst`.
For example:

----- UNIT 6 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Getting the docs repository
Type: paragraph
Context before:
```shell
mkdir github.com
cd github.com
git clone git@github.com:<your_github_username>/website.git
```
UNIT TEXT:
<<<
Determine the base directory of your clone. For example, if you followed the
preceding step to get the repository, your base directory is
`github.com/website.` The remaining steps refer to your base directory as
`<web-base>`.
>>>
Context after:
Note:
If you want to change the content of the component tools and API reference,
see the [contributing upstream guide](/docs/contribute/generate-ref-docs/contribute-upstream).

----- UNIT 7 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: code_block
Context before:
Create a local workspace and set your `GOPATH`.
UNIT TEXT:
<<<
```shell
mkdir -p $HOME/<workspace>

export GOPATH=$HOME/<workspace>
```
>>>
Context after:
Get a local clone of the following repositories:

----- UNIT 8 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request
Type: paragraph
UNIT TEXT:
<<<
Note:
**Code developers**: If you are documenting a new feature for an
upcoming Kubernetes release, see
[Document a new feature](/docs/contribute/new-content/new-features/).
>>>
Context after:
To contribute new content pages or improve existing content pages, open a pull request (PR). Make sure you follow all the requirements in the [Before you begin](/docs/contribute/new-content/overview/#before-you-begin) section.

----- UNIT 9 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
git clone https://github.com/<your-username>/website $GOPATH/src/github.com/<your-username>/website
```
UNIT TEXT:
<<<
Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:
>>>
Context after:
```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```

----- UNIT 10 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > What's next
Type: list
Context before:
To generate the individual reference documentation by manually setting up the required build repositories and
running the build targets, see the following guides:
UNIT TEXT:
<<<
* [Generating Reference Documentation for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
* [Generating Reference Documentation for kubectl Commands](/docs/contribute/generate-ref-docs/kubectl/)
* [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/)
>>>

----- UNIT 11 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Cloning the Kubernetes repository
Type: code_block
Context before:
If you don't already have the kubernetes/kubernetes repository, get it now:
UNIT TEXT:
<<<
```shell
mkdir $GOPATH/src
cd $GOPATH/src
go get github.com/kubernetes/kubernetes
```
>>>
Context after:
Determine the base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: setup/production-environment/container-runtimes.md
Section: Container runtimes > Container runtimes > Docker
Type: code_block
Context before:
```shell
# Set up the Docker daemon
cat <<EOF | sudo tee /etc/docker/daemon.json
{
  "exec-opts": ["native.cgroupdriver=systemd"],
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "100m"
  },
  "storage-driver": "overlay2",
  "storage-opts": [
    "overlay2.override_kernel_check=true"
  ]
}
EOF
```
UNIT TEXT:
<<<
```shell
# Create /etc/systemd/system/docker.service.d
sudo mkdir -p /etc/systemd/system/docker.service.d
```
>>>
Context after:
```shell
# Restart Docker
sudo systemctl daemon-reload
sudo systemctl restart docker
```

----- UNIT 14 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: code_block
Context before:
Remove the spf13 package from `$GOPATH/src/k8s.io/kubernetes/vendor/github.com`.
UNIT TEXT:
<<<
```shell
rm -rf $GOPATH/src/k8s.io/kubernetes/vendor/github.com/spf13
```
>>>
Context after:
The kubernetes/kubernetes repository provides the `kubectl` and `kustomize` source code.

----- UNIT 15 -----
Page: concepts/configuration/secret.md
Section: Secrets > Use cases > Use-Case: Pods with prod / test credentials
Type: code_block
Context before:
Both containers will have the following files present on their filesystems with the values for each container's environment:
UNIT TEXT:
<<<
```
/etc/secret-volume/username
/etc/secret-volume/password
```
>>>
Context after:
Note how the specs for the two Pods differ only in one field; this facilitates
creating Pods with different capabilities from a common Pod template.

----- UNIT 16 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Optional Dynamic Kubelet Configuration
Type: paragraph
Context before:
To use this functionality call `kubeadm alpha kubelet config enable-dynamic`. It writes the kubelet init configuration
into `/var/lib/kubelet/config/init/kubelet` file.
UNIT TEXT:
<<<
The init configuration is used for starting the kubelet on this specific node, providing an alternative for the kubelet drop-in file;
such configuration will be replaced by the kubelet base configuration as described in following steps.
See [set Kubelet parameters via a config file](/docs/tasks/administer-cluster/kubelet-config-file) for additional info.
>>>
Context after:
Please note that:

----- UNIT 17 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: code_block
Context before:
In your local k8s.io/kubernetes repository, check out the branch of interest,
and make sure it is up to date. For example, if you want to generate docs for
Kubernetes 1.17, you could use these commands:
UNIT TEXT:
<<<
```shell
cd <k8s-base>
git checkout v1.17.0
git pull https://github.com/kubernetes/kubernetes v1.17.0
```
>>>
Context after:
If you do not need to edit the `kubectl` source code, follow the instructions for
[Setting build variables](#setting-build-variables).

----- UNIT 18 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart
Type: paragraph
UNIT TEXT:
<<<
This page shows how to use the `update-imported-docs` script to generate
the Kubernetes reference documentation. The script automates
the build setup and generates the reference documentation for a release.
>>>

----- UNIT 19 -----
Page: contribute/generate-ref-docs/kubernetes-components.md
Section: Generating Reference Pages for Kubernetes Components and Tools
Type: paragraph
UNIT TEXT:
<<<
This page shows how to build the Kubernetes component and tool reference pages.
>>>

----- UNIT 20 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > ELB Access Logs on AWS
Type: paragraph
UNIT TEXT:
<<<
There are several annotations to manage access logs for ELB Services on AWS.
>>>
Context after:
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-enabled`
controls whether access logs are enabled.

----- UNIT 21 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Editing the kubectl source code
Type: paragraph
UNIT TEXT:
<<<
The kubectl command reference documentation is automatically generated from
the kubectl source code. If you want to change the reference documentation, the first step
is to change one or more comments in the kubectl source code. Make the change in your
local kubernetes/kubernetes repository, and then submit a pull request to the master branch of
[github.com/kubernetes/kubernetes](https://github.com/kubernetes/kubernetes).
>>>
Context after:
[PR 56673](https://github.com/kubernetes/kubernetes/pull/56673/files)
is an example of a pull request that fixes a typo in the kubectl source code.

----- UNIT 22 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection
Type: paragraph
UNIT TEXT:
<<<
The role of the Kubernetes garbage collector is to delete certain objects
that once had an owner, but no longer have an owner.
>>>

----- UNIT 23 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Cloning the Kubernetes repository
Type: paragraph
Context before:
```shell
mkdir $GOPATH/src
cd $GOPATH/src
go get github.com/kubernetes/kubernetes
```
UNIT TEXT:
<<<
Determine the base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.
>>>
Context after:
Determine the base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.

----- UNIT 24 -----
Page: setup/production-environment/tools/kubeadm/ha-topology.md
Section: Options for Highly Available topology
Type: paragraph
UNIT TEXT:
<<<
This page explains the two options for configuring the topology of your highly available (HA) Kubernetes clusters.
>>>
Context after:
You can set up an HA cluster:

----- UNIT 25 -----
Page: tasks/manage-kubernetes-objects/kustomization.md
Section: Declarative Management of Kubernetes Objects Using Kustomize > Bases and Overlays
Type: paragraph
Context before:
**bases** and **overlays**. A **base** is a directory with a `kustomization.yaml`, which contains a
set of resources and associated customization. A base could be either a local directory or a directory from a remote repo,
as long as a `kustomization.yaml` is present inside. An **overlay** is a directory with a `kustomization.yaml` that refers to other
kustomization directories as its `bases`. A **base** has no knowledge of an overlay and can be used in multiple overlays.
An overlay may have multiple bases and it composes all resources
from bases and may also have customization on top of them.
UNIT TEXT:
<<<
Here is an example of a base:
>>>
Context after:
```shell
# Create a directory to hold the base
mkdir base
# Create a base/deployment.yaml
cat <<EOF > base/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-nginx
spec:
  selector:
    matchLabels:
      run: my-nginx
  replicas: 2
  template:
    metadata:
      labels:
        run: my-nginx
    spec:
      containers:
      - name: my-nginx
        image: nginx
EOF

# Create a base/service.yaml file
cat <<EOF > base/service.yaml
apiVersion: v1
kind: Service
metadata:
  name: my-nginx
  labels:
    run: my-nginx
spec:
  ports:
  - port: 80
    protocol: TCP
  selector:

----- UNIT 26 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
mkdir -p $HOME/<workspace>

export GOPATH=$HOME/<workspace>
```
UNIT TEXT:
<<<
Get a local clone of the following repositories:
>>>
Context after:
```shell
go get -u github.com/spf13/pflag
go get -u github.com/spf13/cobra
go get -u gopkg.in/yaml.v2
go get -u github.com/kubernetes-sigs/reference-docs
```

----- UNIT 27 -----
Page: concepts/cluster-administration/system-metrics.md
Section: Metrics For Kubernetes System Components > Metric lifecycle
Type: paragraph
Context before:
Hidden metrics are no longer published for scraping, but are still available for use. To use a hidden metric, please refer to the [Show hidden metrics](#show-hidden-metrics) section.
UNIT TEXT:
<<<
Deleted metrics are no longer published and cannot be used.
>>>

----- UNIT 28 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Setting up the local repositories
Type: list
Context before:
```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```
UNIT TEXT:
<<<
* The base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository is
`$GOPATH/src/k8s.io/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

* The base directory of your clone of the
[kubernetes/website](https://github.com/kubernetes/website) repository is
`$GOPATH/src/github.com/<your username>/website.`
The remaining steps refer to your base directory as `<web-base>`.

* The base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs)
repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
>>>

----- UNIT 29 -----
Page: contribute/generate-ref-docs/kubernetes-components.md
Section: Generating Reference Pages for Kubernetes Components and Tools > What's next
Type: list
UNIT TEXT:
<<<
* [Generating Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
* [Generating Reference Documentation for kubectl Commands](/docs/contribute/generate-ref-docs/kubectl/)
* [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/)
* [Contributing to the Upstream Kubernetes Project for Documentation](/docs/contribute/generate-ref-docs/contribute-upstream/)
>>>

----- UNIT 30 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Editing the Kubernetes source code > Generating the OpenAPI spec and related files
Type: paragraph
Context before:
[PR 57758](https://github.com/kubernetes/kubernetes/pull/57758)
is an example of a pull request that fixes a typo in the Kubernetes source code.
UNIT TEXT:
<<<
Note:
It can be tricky to determine the correct source file to be changed. In the
preceding example, the authoritative source file is in the `staging` directory
in the `kubernetes/kubernetes` repository. But in your situation,the `staging` directory
might not be the place to find the authoritative source. For guidance, check the
`README` files in
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes/tree/master/staging)
repository and in related repositories, such as
[kubernetes/apiserver](https://github.com/kubernetes/apiserver/blob/master/README.md).
>>>

----- UNIT 31 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code
Type: paragraph
Context before:
This page shows how to contribute to the upstream `kubernetes/kubernetes` project.
You can fix bugs found in the Kubernetes API documentation or the content of
the Kubernetes components such as `kubeadm`, `kube-apiserver`, and `kube-controller-manager`.
UNIT TEXT:
<<<
If you instead want to regenerate the reference documentation for the Kubernetes
API or the `kube-*` components from the upstream code, see the following instructions:
>>>
Context after:
- [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/)
- [Generating Reference Documentation for the Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)

----- UNIT 32 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Customizing reference.yml
Type: paragraph
Context before:
Note:
The `generate-command` is an optional entry, which can be used to run a
given command or a short script to generate the docs from within a repository.
UNIT TEXT:
<<<
In `reference.yml`, `files` contains a list of `src` and `dst` fields.
The `src` field contains the location of a generated Markdown file in the cloned
`kubernetes-sigs/reference-docs` build directory, and the `dst` field specifies
where to copy this file in the cloned `kubernetes/website` repository.
For example:
>>>
Context after:
```yaml
repos:
- name: reference-docs
  remote: https://github.com/kubernetes-sigs/reference-docs.git
  files:
  - src: gen-compdocs/build/kube-apiserver.md
    dst: content/en/docs/reference/command-line-tools-reference/kube-apiserver.md
  ...
```

----- UNIT 33 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Setting up the local repositories
Type: paragraph
Context before:
```shell
git clone https://github.com/<your-username>/website $GOPATH/src/github.com/<your-username>/website
```
UNIT TEXT:
<<<
Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:
>>>
Context after:
```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```

----- UNIT 34 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Lifecycle of a volume and claim > Storage Object in Use Protection
Type: paragraph
Context before:
Note:
PVC is in active use by a Pod when a Pod object exists that is using the PVC.
UNIT TEXT:
<<<
If a user deletes a PVC in active use by a Pod, the PVC is not removed immediately. PVC removal is postponed until the PVC is no longer actively used by any Pods. Also, if an admin deletes a PV that is bound to a PVC, the PV is not removed immediately. PV removal is postponed until the PV is no longer bound to a PVC.
>>>
Context after:
You can see that a PVC is protected when the PVC's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pvc-protection`:

----- UNIT 35 -----
Page: tasks/manage-kubernetes-objects/kustomization.md
Section: Declarative Management of Kubernetes Objects Using Kustomize > Bases and Overlays
Type: code_block
Context before:
This base can be used in multiple overlays. You can add different `namePrefix` or other cross-cutting fields
in different overlays. Here are two overlays using the same base.
UNIT TEXT:
<<<
```shell
mkdir dev
cat <<EOF > dev/kustomization.yaml
bases:
- ../base
namePrefix: dev-
EOF

mkdir prod
cat <<EOF > prod/kustomization.yaml
bases:
- ../base
namePrefix: prod-
EOF
```
>>>

----- UNIT 36 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code
Type: list
Context before:
If you instead want to regenerate the reference documentation for the Kubernetes
API or the `kube-*` components from the upstream code, see the following instructions:
UNIT TEXT:
<<<
- [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/)
- [Generating Reference Documentation for the Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
>>>

----- UNIT 37 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands
Type: paragraph
UNIT TEXT:
<<<
This page shows how to generate the `kubectl` command reference.
>>>
Context after:
Note:
This topic shows how to generate reference documentation for
[kubectl commands](/docs/reference/generated/kubectl/kubectl-commands)
like
[kubectl apply](/docs/reference/generated/kubectl/kubectl-commands#apply) and
[kubectl taint](/docs/reference/generated/kubectl/kubectl-commands#taint).
This topic does not show how to generate the
[kubectl](/docs/reference/generated/kubectl/kubectl-commands/)
options reference page. For instructions on how to generate the kubectl options
reference page, see
[Generating Reference Pages for Kubernetes Components and Tools](/docs/contribute/generate-ref-d

----- UNIT 38 -----
Page: concepts/workloads/pods/pod-lifecycle.md
Section: Pod Lifecycle > Pod conditions > Status for Pod readiness
Type: paragraph
Context before:
The `kubectl patch` command does not support patching object status.
To set these `status.conditions` for the pod, applications and
operators should use
the `PATCH` action.
You can use a [Kubernetes client library](/docs/reference/using-api/client-libraries/) to
write code that sets custom Pod conditions for Pod readiness.
UNIT TEXT:
<<<
For a Pod that uses custom conditions, that Pod is evaluated to be ready **only**
when both the following statements apply:
>>>
Context after:
* All containers in the Pod are ready.
* All conditions specified in `readinessGates` are `True`.

----- UNIT 39 -----
Page: concepts/security/controlling-access.md
Section: Controlling Access to the Kubernetes API > Authentication
Type: paragraph
UNIT TEXT:
<<<
Once TLS is established, the HTTP request moves to the Authentication step.
This is shown as step **1** in the diagram.
The cluster creation script or cluster admin configures the API server to run
one or more Authenticator modules.
Authenticators are described in more detail in
[Authentication](/docs/reference/access-authn-authz/authentication/).
>>>
Context after:
The input to the authentication step is the entire HTTP request; however, it typically
just examines the headers and/or client certificate.

----- UNIT 40 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
go get -u github.com/spf13/pflag
go get -u github.com/spf13/cobra
go get -u gopkg.in/yaml.v2
go get -u github.com/kubernetes-sigs/reference-docs
```
UNIT TEXT:
<<<
If you don't already have the kubernetes/website repository, get it now:
>>>
Context after:
```shell
git clone https://github.com/<your-username>/website $GOPATH/src/github.com/<your-username>/website
```

Now answer with 40 JSON lines, n = 1..40.