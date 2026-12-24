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
{"batch": "batch_037", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_037". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: For example, to build docs for Kubernetes 1.17, set K8S_RELEASE to 1.17.
Old value: 1.17
New value: 1.21

WHAT THE INCOMING DOCUMENT SAYS
~~~~
For Kubernetes v1.21 documentation, set `K8S_RELEASE` to `1.21` instead of `1.17`. This value identifies the Kubernetes API source release used when generating the reference. It does not change the version of the generator itself or automatically select the documentation branch; keep those inputs aligned.

```bash
export K8S_RELEASE=1.21
export K8S_ROOT="$PWD/kubernetes"
```
~~~~

----- UNIT 1 -----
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

----- UNIT 2 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Locally test the API reference
Type: paragraph
UNIT TEXT:
<<<
Publish a local version of the API reference.
Verify the [local preview](http://localhost:1313/docs/reference/generated/kubernetes-api/[[param "version"]]/).
>>>
Context after:
```shell
cd <web-base>
git submodule update --init --recursive --depth 1 # if not already done
make container-serve
```

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: tasks/administer-cluster/enabling-endpointslices.md
Section: Enabling EndpointSlices > Enabling EndpointSlices
Type: list
Context before:
EndpointSlice functionality in Kubernetes is made up of several different
components, most are enabled by default:
UNIT TEXT:
<<<
* _The EndpointSlice API_: EndpointSlices are part of the
  `discovery.k8s.io/v1beta1` API. This is beta and enabled by default since
  Kubernetes 1.17. All components listed below are dependent on this API being
  enabled.
* _The EndpointSlice Controller_: This controller maintains EndpointSlices for Services and the Pods
  they reference. This is controlled by the `EndpointSlice` feature gate. It has
  been enabled by default since Kubernetes 1.18.
* _The EndpointSliceMirroring Controller_: This controller mirrors custom Endpoints to
  EndpointSlices. This is controlled by the `EndpointSlice` feature gate. It has
  been enabled by default since Kubernetes 1.19.
* _Kube-Proxy_: When kube-proxy
  is configured to use EndpointSlices, it can support higher numbers of Service
  endpoints. This is controlled by the `EndpointSliceProxying` feature gate on
  Linux and `WindowsEndpointSliceProxying` on Windows. It has been enabled by
  default on Linux since Kubernetes 1.19. It is not enabled by default for
  Windows nodes. To configure kube-proxy to use EndpointSlices on Windows, you
  can enable the `WindowsEndpointSliceProxying` [feature
  gate](/docs/reference/command-line-tools-reference/feature-gates/) on
  kube-proxy.
>>>

----- UNIT 5 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Cherry picking your change into a release branch
Type: paragraph
Context before:
Your change is now in the master branch, which is used for development of the next
Kubernetes release. If you want your change to appear in the docs for a Kubernetes
version that has already been released, you need to propose that your change be
cherry picked into the release branch.
UNIT TEXT:
<<<
For example, suppose the master branch is being used to develop Kubernetes 1.10,
and you want to backport your change to the release-1.15 branch. For instructions
on how to do this, see
[Propose a Cherry Pick](https://git.k8s.io/community/contributors/devel/sig-release/cherry-picks.md).
>>>
Context after:
Monitor your cherry-pick pull request until it is merged into the release branch.

----- UNIT 6 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Locally test the documentation
Type: code_block
Context before:
Build the Kubernetes documentation in your local `<web-base>`.
UNIT TEXT:
<<<
```shell
cd <web-base>
git submodule update --init --recursive --depth 1 # if not already done
make container-serve
```
>>>
Context after:
View the [local preview](https://localhost:1313/docs/reference/generated/kubectl/kubectl-commands/).

----- UNIT 7 -----
Page: concepts/configuration/pod-priority-preemption.md
Section: Pod Priority and Preemption > Non-preempting PriorityClass
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="beta"]]
UNIT TEXT:
<<<
Pods with `PreemptionPolicy: Never` will be placed in the scheduling queue
ahead of lower-priority pods,
but they cannot preempt other pods.
A non-preempting pod waiting to be scheduled will stay in the scheduling queue,
until sufficient resources are free,
and it can be scheduled.
Non-preempting pods,
like other pods,
are subject to scheduler back-off.
This means that if the scheduler tries these pods and they cannot be scheduled,
they will be retried with lower frequency,
allowing other pods with lower priority to be scheduled before them.
>>>
Context after:
Non-preempting pods may still be preempted by other,
high-priority pods.

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Updating the API reference index pages
Type: list
Context before:
When generating reference documentation for a new release, update the file,
`<web-base>/content/en/docs/reference/kubernetes-api/api-index.md` with the new
version number.
UNIT TEXT:
<<<
* Open `<web-base>/content/en/docs/reference/kubernetes-api/api-index.md` for editing,
  and update the API reference version number. For example:

    ```
    ---
    title: v1.17
    ---

    [Kubernetes API v1.17](/docs/reference/generated/kubernetes-api/v1.17/)
    ```

* Open `<web-base>/content/en/docs/reference/_index.md` for editing, and add a
  new link for the latest API reference. Remove the oldest API reference version.
  There should be five links to the most recent API references.
>>>

----- UNIT 10 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Locate the generated files
Type: paragraph
UNIT TEXT:
<<<
Verify that these two files have been generated:
>>>
Context after:
```shell
[ -e "<rdocs-base>/gen-kubectldocs/generators/build/index.html" ] && echo "index.html built" || echo "no index.html"
[ -e "<rdocs-base>/gen-kubectldocs/generators/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
```

----- UNIT 11 -----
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

----- UNIT 12 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Commit the changes
Type: paragraph
UNIT TEXT:
<<<
In `<web-base>` run `git add` and `git commit` to commit the change.
>>>
Context after:
Submit your changes as a
[pull request](/docs/contribute/new-content/open-a-pr/) to the
[kubernetes/website](https://github.com/kubernetes/website) repository.
Monitor your pull request, and respond to reviewer comments as needed. Continue
to monitor your pull request until it has been merged.

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Editing the kubectl source code
Type: paragraph
Context before:
[PR 56673](https://github.com/kubernetes/kubernetes/pull/56673/files)
is an example of a pull request that fixes a typo in the kubectl source code.
UNIT TEXT:
<<<
Monitor your pull request, and respond to reviewer comments. Continue to monitor your
pull request until it is merged into the master branch of the kubernetes/kubernetes repository.
>>>

----- UNIT 15 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Overview of update-imported-docs
Type: list
Context before:
The script requires two arguments to run successfully:
UNIT TEXT:
<<<
* A YAML configuration file (`reference.yml`)
* A release version, for example:`1.17`
>>>
Context after:
The configuration file contains a `generate-command` field.
The `generate-command` field defines a series of build instructions
from `kubernetes-sigs/reference-docs/Makefile`. The `K8S_RELEASE` variable
determines the version of the release.

----- UNIT 16 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Building the API reference docs
Type: code_block
Context before:
Verify that these two files have been generated:
UNIT TEXT:
<<<
```shell
[ -e "<rdocs-base>/gen-apidocs/generators/build/index.html" ] && echo "index.html built" || echo "no index.html"
[ -e "<rdocs-base>/gen-apidocs/generators/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
```
>>>
Context after:
Go to the base of your local `<web-base>`, and
view which files have been modified:

----- UNIT 17 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Creating a pull request
Type: paragraph
UNIT TEXT:
<<<
Create a pull request to the `kubernetes/website` repository. Monitor your
pull request, and respond to review comments as needed. Continue to monitor
your pull request until it is merged.
>>>
Context after:
A few minutes after your pull request is merged, your updated reference
topics will be visible in the
[published documentation](/docs/home).

----- UNIT 18 -----
Page: tasks/administer-cluster/enabling-service-topology.md
Section: Enabling Service Topology > Prerequisites
Type: list
Context before:
The following prerequisites are needed in order to enable topology aware service
routing:
UNIT TEXT:
<<<
* Kubernetes 1.17 or later
   * Kube-proxy running in iptables mode or IPVS mode
   * Enable [Endpoint Slices](/docs/concepts/services-networking/endpoint-slices/)
>>>

----- UNIT 19 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Locate the copied files
Type: paragraph
Context before:
```
static/docs/reference/generated/kubectl/kubectl-commands.html
static/docs/reference/generated/kubectl/navData.js
```
UNIT TEXT:
<<<
The output may also include:
>>>
Context after:
```
static/docs/reference/generated/kubectl/scroll.js
static/docs/reference/generated/kubectl/stylesheet.css
static/docs/reference/generated/kubectl/tabvisibility.js
static/docs/reference/generated/kubectl/node_modules/bootstrap/dist/css/bootstrap.min.css
static/docs/reference/generated/kubectl/node_modules/highlight.js/styles/default.css
static/docs/reference/generated/kubectl/node_modules/jquery.scrollto/jquery.scrollTo.min.js
static/docs/reference/generated/kubectl/node_modules/jquery/dist/jquery.min.js
static/docs/reference/generated/kubectl/node_modules/font-awesome/css/font-awesome.min.c

----- UNIT 20 -----
Page: concepts/scheduling-eviction/assign-pod-node.md
Section: Assigning Pods to Nodes > nodeSelector > Step Zero: Prerequisites
Type: paragraph
UNIT TEXT:
<<<
This example assumes that you have a basic understanding of Kubernetes pods and that you have [set up a Kubernetes cluster](/docs/setup/).
>>>

----- UNIT 21 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Choosing a method for adding custom resources > Advanced features and flexibility
Type: table
Context before:
Aggregated APIs offer more advanced API features and customization of other features; for example, the storage layer.
UNIT TEXT:
<<<
| Feature | Description | CRDs | Aggregated API |
| ------- | ----------- | ---- | -------------- |
| Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes. Most validation can be specified in the CRD using [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation). Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook-alpha-in-1-8-beta-in-1-9). | Yes, arbitrary validation checks |
| Defaulting | See above | Yes, either via [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
| Multi-versioning | Allows serving the same object through two API versions. Can help ease API changes like renaming fields. Less important if you control your client versions. | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning) | Yes |
| Custom Storage | If you need storage with a different performance mode (for example, a time-series database instead of key-value store) or isolation for security (for example, encryption of sensitive information, etc.) | No | Yes |
| Custom Business Logic | Perform arbitrary checks or actions when creating, reading, updating or deleting an object | Yes, using [Webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks). | Yes |
| Scale Subresource | Allows systems like HorizontalPodAutoscaler and PodDisruptionBudget interact with your new resource | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#scale-subresource) | Yes |
| Status Subresource | Allows fine-grained access control where user writes the spec section and the controller writes the status section. Allows incrementing object Generation on custom resource data mutation (requires separate spec and status sections in the resource) | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#status-subresource) | Yes |
| Other Subresources | Add operations other than CRUD, such as "logs" or "exec". | No | Yes |
| strategic-merge-patch | The new endpoints support PATCH with `Content-Type: application/strategic-merge-patch+json`. Useful for updating objects that may be modified both locally, and by the server. For more information, see ["Update API Objects in Place Using kubectl patch"](/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/) | No | Yes |
| Protocol Buffers | The new resource supports clients that want to use Protocol Buffers | No | Yes |
| OpenAPI Schema | Is there an OpenAPI (swagger) schema for the types that can be dynamically fetched from the server? Is the user protected from misspelling field names by ensuring only allowed fields are set? Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation) schema (GA in 1.16). | Yes |
>>>

----- UNIT 22 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Building the API reference docs
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```
static/docs/reference/generated/kubernetes-api/[[param "version"]]/css/bootstrap.min.css
static/docs/reference/generated/kubernetes-api/[[param "version"]]/css/font-awesome.min.css
static/docs/reference/generated/kubernetes-api/[[param "version"]]/css/stylesheet.css
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/FontAwesome.otf
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.eot
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.svg
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.ttf
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.woff
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.woff2
static/docs/reference/generated/kubernetes-api/[[param "version"]]/index.html
static/docs/reference/generated/kubernetes-api/[[param "version"]]/js/jquery.scrollTo.min.js
static/docs/reference/generated/kubernetes-api/[[param "version"]]/js/navData.js
static/docs/reference/generated/kubernetes-api/[[param "version"]]/js/scroll.js
```
>>>

----- UNIT 23 -----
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

----- UNIT 24 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Running the update-imported-docs tool
Type: code_block
Context before:
For example:
UNIT TEXT:
<<<
```shell
./update-imported-docs reference.yml 1.17
```
>>>

----- UNIT 25 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Building the API reference docs
Type: paragraph
UNIT TEXT:
<<<
The `copyapi` target builds the API reference and
copies the generated files to directories in `<web-base>`.
Run the following command in `<rdocs-base>`:
>>>
Context after:
```shell
cd <rdocs-base>
make copyapi
```

----- UNIT 26 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Checking out a release tag in k8s.io/kubernetes
Type: code_block
Context before:
In your local `<k8s-base>` repository, checkout the branch that has
the version of Kubernetes that you want to document. For example, if you want
to generate docs for Kubernetes 1.17, checkout the `v1.17.0` tag. Make sure
you local branch is up to date.
UNIT TEXT:
<<<
```shell
cd <k8s-base>
git checkout v1.17.0
git pull https://github.com/kubernetes/kubernetes v1.17.0
```
>>>

----- UNIT 27 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Setting up the local repositories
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
go get -u github.com/kubernetes-sigs/reference-docs

go get -u github.com/go-openapi/loads
go get -u github.com/go-openapi/spec
```

----- UNIT 28 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Cherry picking your change into a release branch
Type: paragraph
Context before:
Monitor your cherry-pick pull request until it is merged into the release branch.
UNIT TEXT:
<<<
Note:
Proposing a cherry pick requires that you have permission to set a label and a
milestone in your pull request. If you don't have those permissions, you will
need to work with someone who can set the label and milestone for you.
>>>

----- UNIT 29 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting up the local repositories
Type: paragraph
Context before:
s/website) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/<your-username>/website.`
The remaining steps refer to your base directory as `<web-base>`.

* Determine the base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
UNIT TEXT:
<<<
In your local k8s.io/kubernetes repository, check out the branch of interest,
and make sure it is up to date. For example, if you want to generate docs for
Kubernetes 1.17, you could use these commands:
>>>
Context after:
```shell
cd <k8s-base>
git checkout v1.17.0
git pull https://github.com/kubernetes/kubernetes v1.17.0
```

----- UNIT 30 -----
Page: contribute/_index.md
Section: Contribute to K8s docs > Get involved with SIG Docs
Type: paragraph
UNIT TEXT:
<<<
[SIG Docs](/docs/contribute/participate/) is the group of contributors who
publish and maintain Kubernetes documentation and the website. Getting
involved with SIG Docs is a great way for Kubernetes contributors (feature
development or otherwise) to have a large impact on the Kubernetes project.
>>>
Context after:
SIG Docs communicates with different methods:

----- UNIT 31 -----
Page: tasks/extend-kubectl/kubectl-plugins.md
Section: Extend kubectl with plugins > Distributing kubectl plugins > Source code
Type: paragraph
UNIT TEXT:
<<<
You can publish the source code; for example, as a Git repository. If you
choose this option, someone who wants to use that plugin must fetch the code,
set up a build environment (if it needs compiling), and deploy the plugin.
If you also make compiled packages available, or use Krew, that will make
installs easier.
>>>

----- UNIT 32 -----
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

----- UNIT 33 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Customizing reference.yml
Type: paragraph
UNIT TEXT:
<<<
Open `<web-base>/update-imported-docs/reference.yml` for editing.
Do not change the content for the `generate-command` field unless you understand
how the command is used to build the references.
You should not need to update `reference.yml`. At times, changes in the
upstream source code, may require changes to the configuration file
(for example: golang version dependencies and third-party library changes).
If you encounter build issues, contact the SIG-Docs team on the
[#sig-docs Kubernetes Slack channel](https://kubernetes.slack.com).
>>>
Context after:
Note:
The `generate-command` is an optional entry, which can be used to run a
given command or a short script to generate the docs from within a repository.

----- UNIT 34 -----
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

----- UNIT 35 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Building the API reference docs
Type: paragraph
Context before:
```shell
cd <web-base>
git status
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
static/docs/reference/generated/kubernetes-api/[[param "version"]]/css/bootstrap.min.css
static/docs/reference/generated/kubernetes-api/[[param "version"]]/css/font-awesome.min.css
static/docs/reference/generated/kubernetes-api/[[param "version"]]/css/stylesheet.css
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/FontAwesome.otf
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.eot
static/docs/reference/generated/kubernetes-api/[[param "version"]]/fonts/fontawesome-webfont.svg
static/docs/reference/generated/kubernetes-api

----- UNIT 36 -----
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

----- UNIT 37 -----
Page: tutorials/stateful-application/cassandra.md
Section: Example: Deploying Cassandra with a StatefulSet > Creating a headless Service for Cassandra > Validating (optional)
Type: code_block
Context before:
The response is
UNIT TEXT:
<<<
```
NAME        TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)    AGE
cassandra   ClusterIP   None         <none>        9042/TCP   45s
```
>>>
Context after:
If you don't see a Service named `cassandra`, that means creation failed. Read
[Debug Services](/docs/tasks/debug-application-cluster/debug-service/)
for help troubleshooting common issues.

----- UNIT 38 -----
Page: contribute/style/hugo-shortcodes/index.md
Section: Custom Hugo Shortcodes > Feature state > Feature state code
Type: paragraph
UNIT TEXT:
<<<
The displayed Kubernetes version defaults to that of the page or the site. This can be changed by passing the <code>for_k8s_version</code> shortcode parameter.
>>>
Context after:
```
{{< feature-state for_k8s_version="v1.10" state="stable" >}}
```

----- UNIT 39 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Creating a versioned directory
Type: paragraph
UNIT TEXT:
<<<
The `createversiondirs` build target creates a versioned directory
and copies the kubectl reference configuration files to the versioned directory.
The versioned directory name follows the pattern of `v<major>_<minor>`.
>>>
Context after:
In the `<rdocs-base>` directory, run the following build target:

----- UNIT 40 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pod Management Policy > Parallel Pod Management
Type: code_block
Context before:
Keep the second terminal open, and, in another terminal window scale the
StatefulSet:
UNIT TEXT:
<<<
```shell
kubectl scale statefulset/web --replicas=4
```
>>>
Context after:
```
statefulset.apps/web scaled
```

Now answer with 40 JSON lines, n = 1..40.