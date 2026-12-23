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
{"batch": "batch_019", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_019". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Get a local clone of the following repositories:
UNIT TEXT:
<<<
```shell
go get -u github.com/kubernetes-sigs/reference-docs

go get -u github.com/go-openapi/loads
go get -u github.com/go-openapi/spec
```
>>>
Context after:
If you don't already have the kubernetes/website repository, get it now:

----- UNIT 2 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Overview of update-imported-docs
Type: paragraph
Context before:
* Component and tool reference pages
* The `kubectl` command reference
* The Kubernetes API reference
UNIT TEXT:
<<<
The `update-imported-docs` script generates the Kubernetes reference documentation
from the Kubernetes source code. The script creates a temporary directory
under `/tmp` on your machine and clones the required repositories: `kubernetes/kubernetes` and
`kubernetes-sigs/reference-docs` into this directory.
The script sets your `GOPATH` to this temporary directory.
Three additional environment variables are set:
>>>
Context after:
* `K8S_RELEASE`
* `K8S_ROOT`
* `K8S_WEBROOT`

----- UNIT 3 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > What's next
Type: list
UNIT TEXT:
<<<
* [Generating Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
* [Generating Reference Documentation for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
* [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/)
>>>

----- UNIT 4 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
rm -rf $GOPATH/src/k8s.io/kubernetes/vendor/github.com/spf13
```
UNIT TEXT:
<<<
The kubernetes/kubernetes repository provides the `kubectl` and `kustomize` source code.
>>>
Context after:
* Determine the base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/k8s.io/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

* Determine the base directory of your clone of the
[kubernetes/website](https://github.com/kubernetes/website) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/<your-username>/website.`
The rema

----- UNIT 5 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > nfs
Type: paragraph
Context before:
Note:
You must have your own NFS server running with the share exported before you can use it.
UNIT TEXT:
<<<
See the [NFS example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/volumes/nfs) for more details.
>>>

----- UNIT 6 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Creating versioned directory and fetching Open API spec
Type: paragraph
UNIT TEXT:
<<<
The `updateapispec` build target creates the versioned build directory.
After the directory is created, the Open API spec is fetched from the
`<k8s-base>` repository. These steps ensure that the version
of the configuration files and Kubernetes Open API spec match the release version.
The versioned directory name follows the pattern of `v<major>_<minor>`.
>>>
Context after:
In the `<rdocs-base>` directory, run the following build target:

----- UNIT 7 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API
Type: paragraph
UNIT TEXT:
<<<
This page shows how to update the Kubernetes API reference documentation.
>>>
Context after:
The Kubernetes API reference documentation is built from the
[Kubernetes OpenAPI spec](https://github.com/kubernetes/kubernetes/blob/master/api/openapi-spec/swagger.json)
using the [kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) generation code.

----- UNIT 8 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Overview of update-imported-docs
Type: list
Context before:
The `update-imported-docs` script performs the following steps:
UNIT TEXT:
<<<
1. Clones the related repositories specified in a configuration file. For the
   purpose of generating reference docs, the repository that is cloned by
   default is `kubernetes-sigs/reference-docs`.
1. Runs commands under the cloned repositories to prepare the docs generator and
   then generates the HTML and Markdown files.
1. Copies the generated HTML and Markdown files to a local clone of the `<web-base>`
   repository under locations specified in the configuration file.
1. Updates `kubectl` command links from `kubectl`.md to the refer to
   the sections in the `kubectl` command reference.
>>>
Context after:
When the generated files are in your local clone of the `<web-base>`
repository, you can submit them in a [pull request](/docs/contribute/new-content/open-a-pr/)
to `<web-base>`.

----- UNIT 9 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```
UNIT TEXT:
<<<
Remove the spf13 package from `$GOPATH/src/k8s.io/kubernetes/vendor/github.com`.
>>>
Context after:
```shell
rm -rf $GOPATH/src/k8s.io/kubernetes/vendor/github.com/spf13
```

----- UNIT 10 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Upgrading and rolling back etcd clusters
Type: paragraph
UNIT TEXT:
<<<
As of Kubernetes v1.13.0, etcd2 is no longer supported as a storage backend for
new or existing Kubernetes clusters. The timeline for Kubernetes support for
etcd2 and etcd3 is as follows:
>>>
Context after:
- Kubernetes v1.0: etcd2 only
- Kubernetes v1.5.1: etcd3 support added, new clusters still default to etcd2
- Kubernetes v1.6.0: new clusters created with `kube-up.sh` default to etcd3,
                     and `kube-apiserver` defaults to etcd3
- Kubernetes v1.9.0: deprecation of etcd2 storage backend announced
- Kubernetes v1.13.0: etcd2 storage backend removed, `kube-apiserver` will
                      refuse to start with `--storage-backend=etcd2`, with the
                      message `etcd2 is no longer a supported storage backend`

----- UNIT 11 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Cloning the Kubernetes repository
Type: paragraph
Context before:
Determine the base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.
UNIT TEXT:
<<<
Determine the base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
>>>

----- UNIT 12 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > Local ephemeral storage > Configurations for local ephemeral storage
Type: paragraph
Context before:
The kubelet also writes
[node-level container logs](/docs/concepts/cluster-administration/logging/#logging-at-the-node-level)
and treats these similarly to ephemeral local storage.
UNIT TEXT:
<<<
The kubelet writes logs to files inside its configured log directory (`/var/log`
by default); and has a base directory for other locally stored data
(`/var/lib/kubelet` by default).
>>>
Context after:
Typically, both `/var/lib/kubelet` and `/var/log` are on the system root filesystem,
and the kubelet is designed with that layout in mind.

----- UNIT 13 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Generating the published reference docs
Type: paragraph
Context before:
The preceding section showed how to edit a source file and then generate
several files, including `api/openapi-spec/swagger.json` in the
`kubernetes/kubernetes` repository.
The `swagger.json` file is the OpenAPI definition file to use for generating
the API reference documentation.
UNIT TEXT:
<<<
You are now ready to follow the [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/) guide to generate the
[published Kubernetes API reference documentation](/docs/reference/generated/kubernetes-api/[[param "version"]]/).
>>>

----- UNIT 14 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
UNIT TEXT:
<<<
Create a local workspace and set your `GOPATH`.
>>>
Context after:
```shell
mkdir -p $HOME/<workspace>

export GOPATH=$HOME/<workspace>
```

----- UNIT 15 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: code_block
Context before:
Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:
UNIT TEXT:
<<<
```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```
>>>
Context after:
Remove the spf13 package from `$GOPATH/src/k8s.io/kubernetes/vendor/github.com`.

----- UNIT 16 -----
Page: contribute/style/write-new-topic.md
Section: Writing a new topic > Including code from another file
Type: code_block
Context before:
where `<RELPATH>` is the path to the file to include, relative to the
`examples` directory. The following Hugo shortcode references a YAML
file located at `/content/en/examples/pods/storage/gce-volume.yaml`.
UNIT TEXT:
<<<
```none
{{< codenew file="pods/storage/gce-volume.yaml" >}}
```
>>>
Context after:
Note:
To show raw Hugo shortcodes as in the above example and prevent Hugo
from interpreting them, use C-style comments directly after the `<` and before
the `>` characters. View the code for this page for an example.

----- UNIT 17 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: code_block
Context before:
Get a local clone of the following repositories:
UNIT TEXT:
<<<
```shell
go get -u github.com/spf13/pflag
go get -u github.com/spf13/cobra
go get -u gopkg.in/yaml.v2
go get -u github.com/kubernetes-sigs/reference-docs
```
>>>
Context after:
If you don't already have the kubernetes/website repository, get it now:

----- UNIT 18 -----
Page: concepts/cluster-administration/flow-control.md
Section: API Priority and Fairness > Diagnostics
Type: code_block
Context before:
Every HTTP response from an API server with the priority and fairness feature
enabled has two extra headers: `X-Kubernetes-PF-FlowSchema-UID` and
`X-Kubernetes-PF-PriorityLevel-UID`, noting the flow schema that matched the request
and the priority level to which it was assigned, respectively. The API objects'
names are not included in these headers in case the requesting user does not
have permission to view them, so when debugging you can use a command like
UNIT TEXT:
<<<
```shell
kubectl get flowschemas -o custom-columns="uid:{metadata.uid},name:{metadata.name}"
kubectl get prioritylevelconfigurations -o custom-columns="uid:{metadata.uid},name:{metadata.name}"
```
>>>
Context after:
to get a mapping of UIDs to names for both FlowSchemas and
PriorityLevelConfigurations.

----- UNIT 19 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: list
Context before:
The kubernetes/kubernetes repository provides the `kubectl` and `kustomize` source code.
UNIT TEXT:
<<<
* Determine the base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/k8s.io/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

* Determine the base directory of your clone of the
[kubernetes/website](https://github.com/kubernetes/website) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/<your-username>/website.`
The remaining steps refer to your base directory as `<web-base>`.

* Determine the base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
>>>
Context after:
In your local k8s.io/kubernetes repository, check out the branch of interest,
and make sure it is up to date. For example, if you want to generate docs for
Kubernetes 1.17, you could use these commands:

----- UNIT 20 -----
Page: tasks/manage-kubernetes-objects/kustomization.md
Section: Declarative Management of Kubernetes Objects Using Kustomize > Bases and Overlays
Type: paragraph
UNIT TEXT:
<<<
Kustomize has the concepts of **bases** and **overlays**. A **base** is a directory with a `kustomization.yaml`, which contains a
set of resources and associated customization. A base could be either a local directory or a directory from a remote repo,
as long as a `kustomization.yaml` is present inside. An **overlay** is a directory with a `kustomization.yaml` that refers to other
kustomization directories as its `bases`. A **base** has no knowledge of an overlay and can be used in multiple overlays.
An overlay may have multiple bases and it composes all resources
from bases and may also have customization on top of them.
>>>
Context after:
Here is an example of a base:

----- UNIT 21 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Getting the docs repository
Type: paragraph
Context before:
Determine the base directory of your clone. For example, if you followed the
preceding step to get the repository, your base directory is
`github.com/website.` The remaining steps refer to your base directory as
`<web-base>`.
UNIT TEXT:
<<<
Note:
If you want to change the content of the component tools and API reference,
see the [contributing upstream guide](/docs/contribute/generate-ref-docs/contribute-upstream).
>>>

----- UNIT 22 -----
Page: tasks/kubelet-credential-provider/kubelet-credential-provider.md
Section: Configure a kubelet image credential provider > Configuring the Kubelet > Configure a kubelet credential provider
Type: paragraph
Context before:
* `name`: the name of the plugin which MUST match the name of the executable binary that exists in the directory passed into `--image-credential-provider-bin-dir`.
* `matchImages`: a list of strings used to match against images in order to determine if this provider should be invoked. More on this below.
* `defaultCacheDuration`: the default duration the kubelet will cache credentials in-memory if a cache duration was not specified by the plugin.
* `apiVersion`: the api version that the kubelet and the exec plugin will use when communicating.
UNIT TEXT:
<<<
Each credential provider can also be given optional args and environment variables as well. Consult the plugin implementors to determine what set of arguments and environment variables are required for a given plugin.
>>>

----- UNIT 23 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Setting up the local repositories
Type: code_block
Context before:
Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:
UNIT TEXT:
<<<
```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```
>>>
Context after:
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
repository is `$GOP

----- UNIT 24 -----
Page: contribute/new-content/open-a-pr.md
Section: Opening a pull request > Work from a local fork > Create a branch
Type: list
UNIT TEXT:
<<<
1. Decide which branch base to your work on:
>>>
Context after:
- For improvements to existing content, use `upstream/master`.
  - For new content about existing features, use `upstream/master`.
  - For localized content, use the localization's conventions. For more information, see [localizing Kubernetes documentation](/docs/contribute/localization/).
  - For new features in an upcoming Kubernetes release, use the feature branch. For more information, see [documenting for a release](/docs/contribute/new-content/new-features/).
  - For long-running efforts that multiple SIG Docs contributors collaborate on,
    like content reorganization, use a specific f

----- UNIT 25 -----
Page: tasks/inject-data-application/environment-variable-expose-pod-information.md
Section: Expose Pod Information to Containers Through Environment Variables > Use Pod fields as values for environment variables
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/inject/dapi-envars-pod.yaml
```
UNIT TEXT:
<<<
Verify that the Container in the Pod is running:
>>>
Context after:
```shell
kubectl get pods
```

----- UNIT 26 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code > Cloning the Kubernetes repository
Type: paragraph
UNIT TEXT:
<<<
If you don't already have the kubernetes/kubernetes repository, get it now:
>>>
Context after:
```shell
mkdir $GOPATH/src
cd $GOPATH/src
go get github.com/kubernetes/kubernetes
```

----- UNIT 27 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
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

----- UNIT 28 -----
Page: reference/_index.md
Section: Reference > CLI Reference
Type: list
UNIT TEXT:
<<<
* [kubectl](/docs/reference/kubectl/overview/) - Main CLI tool for running commands and managing Kubernetes clusters.
    * [JSONPath](/docs/reference/kubectl/jsonpath/) - Syntax guide for using [JSONPath expressions](https://goessner.net/articles/JsonPath/) with kubectl.
* [kubeadm](/docs/reference/setup-tools/kubeadm/) - CLI tool to easily provision a secure Kubernetes cluster.
>>>

----- UNIT 29 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with external CA > Create certificate signing requests (CSR)
Type: paragraph
Context before:
You can create certificate signing requests with `kubeadm certs renew --csr-only`.
UNIT TEXT:
<<<
Both the CSR and the accompanying private key are given in the output.
You can pass in a directory with `--csr-dir` to output the CSRs to the specified location.
If `--csr-dir` is not specified, the default certificate directory (`/etc/kubernetes/pki`) is used.
>>>
Context after:
Certificates can be renewed with `kubeadm certs renew --csr-only`.
As with `kubeadm init`, an output directory can be specified with the `--csr-dir` flag.

----- UNIT 30 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Checking out a release tag in k8s.io/kubernetes
Type: paragraph
UNIT TEXT:
<<<
In your local `<k8s-base>` repository, checkout the branch that has
the version of Kubernetes that you want to document. For example, if you want
to generate docs for Kubernetes 1.17, checkout the `v1.17.0` tag. Make sure
you local branch is up to date.
>>>
Context after:
```shell
cd <k8s-base>
git checkout v1.17.0
git pull https://github.com/kubernetes/kubernetes v1.17.0
```

----- UNIT 31 -----
Page: contribute/generate-ref-docs/kubernetes-components.md
Section: Generating Reference Pages for Kubernetes Components and Tools > Before you begin
Type: paragraph
Context before:
Start with the [Prerequisites section](/docs/contribute/generate-ref-docs/quickstart/#before-you-begin)
in the Reference Documentation Quickstart guide.
UNIT TEXT:
<<<
Follow the [Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
to generate the Kubernetes component and tool reference pages.
>>>

----- UNIT 32 -----
Page: tasks/manage-kubernetes-objects/kustomization.md
Section: Declarative Management of Kubernetes Objects Using Kustomize > Bases and Overlays
Type: paragraph
Context before:
nd: Deployment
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
    run: my-nginx
EOF
# Create a base/kustomization.yaml
cat <<EOF > base/kustomization.yaml
resources:
- deployment.yaml
- service.yaml
EOF
```
UNIT TEXT:
<<<
This base can be used in multiple overlays. You can add different `namePrefix` or other cross-cutting fields
in different overlays. Here are two overlays using the same base.
>>>
Context after:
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

----- UNIT 33 -----
Page: tasks/manage-kubernetes-objects/kustomization.md
Section: Declarative Management of Kubernetes Objects Using Kustomize > Bases and Overlays
Type: code_block
Context before:
Here is an example of a base:
UNIT TEXT:
<<<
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
    run: my-nginx
EOF
# Create a base/kustomization.yaml
cat <<EOF > base/kustomization.yaml
resources:
- deployment.yaml
- service.yaml
EOF
```
>>>
Context after:
This base can be used in multiple overlays. You can add different `namePrefix` or other cross-cutting fields
in different overlays. Here are two overlays using the same base.

----- UNIT 34 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Translating content > Source files
Type: list
Context before:
To find source files for the most recent release:
UNIT TEXT:
<<<
1. Navigate to the Kubernetes website repository at https://github.com/kubernetes/website.
2. Select the `release-1.X` branch for the most recent version.
>>>
Context after:
The latest version is [[latest-version]], so the most recent release branch is [`[[release-branch]]`](https://github.com/kubernetes/website/tree/[[release-branch]]).

----- UNIT 35 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands
Type: paragraph
Context before:
This page shows how to generate the `kubectl` command reference.
UNIT TEXT:
<<<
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
[Generating Reference Pages for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/).
>>>

----- UNIT 36 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > What's next
Type: list
UNIT TEXT:
<<<
* [Generating Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
* [Generating Reference Docs for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
* [Generating Reference Documentation for kubectl Commands](/docs/contribute/generate-ref-docs/kubectl/)
>>>

----- UNIT 37 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Command-line utilities > `kubectl create clusterrole`
Type: paragraph
UNIT TEXT:
<<<
Creates a ClusterRole. Examples:
>>>
Context after:
* Create a ClusterRole named "pod-reader" that allows user to perform `get`, `watch` and `list` on pods:

    ```shell
    kubectl create clusterrole pod-reader --verb=get,list,watch --resource=pods
    ```

* Create a ClusterRole named "pod-reader" with resourceNames specified:

    ```shell
    kubectl create clusterrole pod-reader --verb=get --resource=pods --resource-name=readablepod --resource-name=anotherpod
    ```

* Create a ClusterRole named "foo" with apiGroups specified:

    ```shell
    kubectl create clusterrole foo --verb=get,list,watch --resource=replicasets.apps
    ```

* Cr

----- UNIT 38 -----
Page: contribute/generate-ref-docs/kubernetes-components.md
Section: Generating Reference Pages for Kubernetes Components and Tools > Before you begin
Type: paragraph
UNIT TEXT:
<<<
Start with the [Prerequisites section](/docs/contribute/generate-ref-docs/quickstart/#before-you-begin)
in the Reference Documentation Quickstart guide.
>>>
Context after:
Follow the [Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
to generate the Kubernetes component and tool reference pages.

----- UNIT 39 -----
Page: contribute/generate-ref-docs/contribute-upstream.md
Section: Contributing to the Upstream Kubernetes Code
Type: paragraph
UNIT TEXT:
<<<
This page shows how to contribute to the upstream `kubernetes/kubernetes` project.
You can fix bugs found in the Kubernetes API documentation or the content of
the Kubernetes components such as `kubeadm`, `kube-apiserver`, and `kube-controller-manager`.
>>>
Context after:
If you instead want to regenerate the reference documentation for the Kubernetes
API or the `kube-*` components from the upstream code, see the following instructions:

----- UNIT 40 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation > Avoiding collisions
Type: paragraph
Context before:
To ensure each Service receives a unique IP, an internal allocator atomically
updates a global allocation map in etcd
prior to creating each Service. The map object must exist in the registry for
Services to get IP address assignments, otherwise creations will
fail with a message indicating an IP address could not be allocated.
UNIT TEXT:
<<<
In the control plane, a background controller is responsible for creating that
map (needed to support migrating from older versions of Kubernetes that used
in-memory locking). Kubernetes also uses controllers to check for invalid
assignments (eg due to administrator intervention) and for cleaning up allocated
IP addresses that are no longer used by any Services.
>>>

Now answer with 40 JSON lines, n = 1..40.