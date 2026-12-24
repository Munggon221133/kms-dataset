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
{"batch": "batch_038", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_038". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Setting up the local repositories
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

----- UNIT 3 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0-alpha.1 > Changes by Kind > Other (Cleanup or Flake)
Type: list
UNIT TEXT:
<<<
- --cache-dir sets cache directory for both http and discovery, defaults to $HOME/.kube/cache ([#92910](https://github.com/kubernetes/kubernetes/pull/92910), [@soltysh](https://github.com/soltysh)) [SIG API Machinery and CLI]
- Adds a bootstrapping ClusterRole, ClusterRoleBinding and group for /metrics, /livez/*, /readyz/*, & /healthz/- endpoints. ([#93311](https://github.com/kubernetes/kubernetes/pull/93311), [@logicalhan](https://github.com/logicalhan)) [SIG API Machinery, Auth, Cloud Provider and Instrumentation]
- Base-images: Update to debian-iptables:buster-v1.3.0
  - Uses iptables 1.8.5
  - base-images: Update to debian-base:buster-v1.2.0
  - cluster/images/etcd: Build etcd:3.4.13-1 image
    - Uses debian-base:buster-v1.2.0 ([#94733](https://github.com/kubernetes/kubernetes/pull/94733), [@justaugustus](https://github.com/justaugustus)) [SIG API Machinery, Release and Testing]
- Build: Update to debian-base@v2.1.2 and debian-iptables@v12.1.1 ([#93667](https://github.com/kubernetes/kubernetes/pull/93667), [@justaugustus](https://github.com/justaugustus)) [SIG API Machinery, Release and Testing]
- Build: Update to debian-base@v2.1.3 and debian-iptables@v12.1.2 ([#93916](https://github.com/kubernetes/kubernetes/pull/93916), [@justaugustus](https://github.com/justaugustus)) [SIG API Machinery, Release and Testing]
- Build: Update to go-runner:buster-v2.0.0 ([#94167](https://github.com/kubernetes/kubernetes/pull/94167), [@justaugustus](https://github.com/justaugustus)) [SIG Release]
- Fix kubelet to properly log when a container is started. Before, sometimes the log said that a container is dead and was restarted when it was started for the first time. This only happened when using pods with initContainers and regular containers. ([#91469](https://github.com/kubernetes/kubernetes/pull/91469), [@rata](https://github.com/rata)) [SIG Node]
- Fix: license issue in blob disk feature ([#92824](https://github.com/kubernetes/kubernetes/pull/92824), [@andyzhangx](https://github.com/andyzhangx)) [SIG Cloud Provider]
- Fixes the flooding warning messages about setting volume ownership for configmap/secret volumes ([#92878](https://github.com/kubernetes/kubernetes/pull/92878), [@jvanz](https://github.com/jvanz)) [SIG Instrumentation, Node and Storage]
- Fixes the message about no auth for metrics in scheduler. ([#94035](https://github.com/kubernetes/kubernetes/pull/94035), [@zhouya0](https://github.com/zhouya0)) [SIG Scheduling]
- Kube-up: defaults to limiting critical pods to the kube-system namespace to match behavior prior to 1.17 ([#93121](https://github.com/kubernetes/kubernetes/pull/93121), [@liggitt](https://github.com/liggitt)) [SIG Cloud Provider and Scheduling]
- Kubeadm: Separate argument key/value in log msg ([#94016](https://github.com/kubernetes/kubernetes/pull/94016), [@mrueg](https://github.com/mrueg)) [SIG Cluster Lifecycle]
- Kubeadm: remove support for the "ci/k8s-master" version label. This label has been removed in the Kubernetes CI release process and would no longer work in kubeadm. You can use the "ci/latest" version label instead. See kubernetes/test-infra&#35;18517 ([#93626](https://github.com/kubernetes/kubernetes/pull/93626), [@vikkyomkar](https://github.com/vikkyomkar)) [SIG Cluster Lifecycle]
- Kubeadm: remove the CoreDNS check for known image digests when applying the addon ([#94506](https://github.com/kubernetes/kubernetes/pull/94506), [@neolit123](https://github.com/neolit123)) [SIG Cluster Lifecycle]
- Kubernetes is now built with go1.15.0 ([#93939](https://github.com/kubernetes/kubernetes/pull/93939), [@justaugustus](https://github.com/justaugustus)) [SIG Release and Testing]
- Kubernetes is now built with go1.15.0-rc.2 ([#93827](https://github.com/kubernetes/kubernetes/pull/93827), [@justaugustus](https://github.com/justaugustus)) [SIG API Machinery, CLI, Cloud Provider, Cluster Lifecycle, Instrumentation, Node, Release and Testing]
- Lock ExternalPolicyForExternalIP to default, this feature gate will be removed in 1.22. ([#94581](https://github.com/kubernetes/kubernetes/pull/94581), [@knabben](https://github.com/knabben)) [SIG Network]
- Service.beta.kubernetes.io/azure-load-balancer-disable-tcp-reset is removed. All Standard load balancers will always enable tcp resets. ([#94297](https://github.com/kubernetes/kubernetes/pull/94297), [@MarcPow](https://github.com/MarcPow)) [SIG Cloud Provider]
- Stop propagating SelfLink (deprecated in 1.16) in kube-apiserver ([#94397](https://github.com/kubernetes/kubernetes/pull/94397), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery and Testing]
- Strip unnecessary security contexts on Windows ([#93475](https://github.com/kubernetes/kubernetes/pull/93475), [@ravisantoshgudimetla](https://github.com/ravisantoshgudimetla)) [SIG Node, Testing and Windows]
- To ensure the code be strong, add unit test for GetAddressAndDialer ([#93180](https://github.com/kubernetes/kubernetes/pull/93180), [@FreeZhang61](https://github.com/FreeZhang61)) [SIG Node]
- Update CNI plugins to v0.8.7 ([#94367](https://github.com/kubernetes/kubernetes/pull/94367), [@justaugustus](https://github.com/justaugustus)) [SIG Cloud Provider, Network, Node, Release and Testing]
- Update Golang to v1.14.5
  - Update repo-infra to 0.0.7 (to support go1.14.5 and go1.13.13)
    - Includes:
      - bazelbuild/bazel-toolchains@3.3.2
      - bazelbuild/rules_go@v0.22.7 ([#93088](https://github.com/kubernetes/kubernetes/pull/93088), [@justaugustus](https://github.com/justaugustus)) [SIG Release and Testing]
- Update Golang to v1.14.6
  - Update repo-infra to 0.0.8 (to support go1.14.6 and go1.13.14)
    - Includes:
      - bazelbuild/bazel-toolchains@3.4.0
      - bazelbuild/rules_go@v0.22.8 ([#93198](https://github.com/kubernetes/kubernetes/pull/93198), [@justaugustus](https://github.com/justaugustus)) [SIG Release and Testing]
- Update cri-tools to [v1.19.0](https://github.com/kubernetes-sigs/cri-tools/releases/tag/v1.19.0) ([#94307](https://github.com/kubernetes/kubernetes/pull/94307), [@xmudrii](https://github.com/xmudrii)) [SIG Cloud Provider]
- Update default etcd server version to 3.4.9 ([#92349](https://github.com/kubernetes/kubernetes/pull/92349), [@jingyih](https://github.com/jingyih)) [SIG API Machinery, Cloud Provider, Cluster Lifecycle and Testing]
- Update etcd client side to v3.4.13 ([#94259](https://github.com/kubernetes/kubernetes/pull/94259), [@jingyih](https://github.com/jingyih)) [SIG API Machinery and Cloud Provider]
- `kubectl get ingress` now prefers the `networking.k8s.io/v1` over `extensions/v1beta1` (deprecated since v1.14). To explicitly request the deprecated version, use `kubectl get ingress.v1beta1.extensions`. ([#94309](https://github.com/kubernetes/kubernetes/pull/94309), [@liggitt](https://github.com/liggitt)) [SIG API Machinery and CLI]
>>>

----- UNIT 4 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Updating the API reference index pages
Type: paragraph
UNIT TEXT:
<<<
When generating reference documentation for a new release, update the file,
`<web-base>/content/en/docs/reference/kubernetes-api/api-index.md` with the new
version number.
>>>
Context after:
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

----- UNIT 5 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Setting build variables
Type: list
UNIT TEXT:
<<<
* Set `K8S_ROOT` to `<k8s-base>`.
* Set `WEB_ROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
>>>
Context after:
For example:

----- UNIT 6 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Locate the generated files
Type: code_block
Context before:
Verify that these two files have been generated:
UNIT TEXT:
<<<
```shell
[ -e "<rdocs-base>/gen-kubectldocs/generators/build/index.html" ] && echo "index.html built" || echo "no index.html"
[ -e "<rdocs-base>/gen-kubectldocs/generators/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
```
>>>

----- UNIT 7 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API
Type: paragraph
Context before:
If you find bugs in the generated documentation, you need to
[fix them upstream](/docs/contribute/generate-ref-docs/contribute-upstream/).
UNIT TEXT:
<<<
If you need only to regenerate the reference documentation from the [OpenAPI](https://github.com/OAI/OpenAPI-Specification)
spec, continue reading this page.
>>>

----- UNIT 8 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > How Daemon Pods are scheduled > Scheduled by default scheduler
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for-kubernetes-version="1.17" state="stable"]]
>>>
Context after:
A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:

----- UNIT 9 -----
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

----- UNIT 10 -----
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

----- UNIT 11 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Alternate representations of resources
Type: list
Context before:
For example:
UNIT TEXT:
<<<
1. List all of the pods on a cluster in Protobuf format.

   ```console
   GET /api/v1/pods
   Accept: application/vnd.kubernetes.protobuf
   ---
   200 OK
   Content-Type: application/vnd.kubernetes.protobuf

   ... binary encoded PodList object
   ```

2. Create a pod by sending Protobuf encoded data to the server, but request a response in JSON.

   ```console
   POST /api/v1/namespaces/test/pods
   Content-Type: application/vnd.kubernetes.protobuf
   Accept: application/json
   ... binary encoded Pod object
   ---
   200 OK
   Content-Type: application/json

   {
     "kind": "Pod",
     "apiVersion": "v1",
     ...
   }
   ```
>>>
Context after:
Not all API resource types will support Protobuf, specifically those defined via Custom Resource Definitions or those that are API extensions. Clients that must work against all resource types should specify multiple content types in their `Accept` header to support fallback to JSON:

----- UNIT 12 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0-rc.0 > Changes by Kind > Feature
Type: list
UNIT TEXT:
<<<
- Kubernetes is now built using go1.15.5
  - build: Update to k/repo-infra@v0.1.2 (supports go1.15.5) ([#95776](https://github.com/kubernetes/kubernetes/pull/95776), [@justaugustus](https://github.com/justaugustus)) [SIG Cloud Provider, Instrumentation, Release and Testing]
>>>

----- UNIT 13 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Creating a pull request
Type: paragraph
Context before:
Create a pull request to the `kubernetes/website` repository. Monitor your
pull request, and respond to review comments as needed. Continue to monitor
your pull request until it is merged.
UNIT TEXT:
<<<
A few minutes after your pull request is merged, your updated reference
topics will be visible in the
[published documentation](/docs/home).
>>>

----- UNIT 14 -----
Page: concepts/workloads/pods/disruptions.md
Section: Disruptions > How to perform Disruptive Actions on your Cluster
Type: list
Context before:
If you are a Cluster Administrator, and you need to perform a disruptive action on all
the nodes in your cluster, such as a node or system software upgrade, here are some options:
UNIT TEXT:
<<<
- Accept downtime during the upgrade.
- Failover to another complete replica cluster.
   - No downtime, but may be costly both for the duplicated nodes
     and for human effort to orchestrate the switchover.
- Write disruption tolerant applications and use PDBs.
   - No downtime.
   - Minimal resource duplication.
   - Allows more automation of cluster administration.
   - Writing disruption-tolerant applications is tricky, but the work to tolerate voluntary
     disruptions largely overlaps with work to support autoscaling and tolerating
     involuntary disruptions.
>>>

----- UNIT 15 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Running the doc generation code
Type: paragraph
Context before:
```shell
cd <rdocs-base>
make copycli
```
UNIT TEXT:
<<<
The `copycli` command cleans the temporary build directory, generates the kubectl command files,
and copies the collated kubectl command reference HTML page and assets to `<web-base>`.
>>>

----- UNIT 16 -----
Page: reference/setup-tools/kubeadm/kubeadm-reset.md
Section: kubeadm reset
Type: paragraph
UNIT TEXT:
<<<
Performs a best effort revert of changes made by `kubeadm init` or `kubeadm join`.
>>>
Context after:
[[include "generated/kubeadm_reset.md"]]

----- UNIT 17 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Setting build variables
Type: paragraph
UNIT TEXT:
<<<
Go to `<rdocs-base>`. On you command line, set the following environment variables.
>>>
Context after:
* Set `K8S_ROOT` to `<k8s-base>`.
* Set `K8S_WEBROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Locate the copied files
Type: code_block
Context before:
The output may also include:
UNIT TEXT:
<<<
```
static/docs/reference/generated/kubectl/scroll.js
static/docs/reference/generated/kubectl/stylesheet.css
static/docs/reference/generated/kubectl/tabvisibility.js
static/docs/reference/generated/kubectl/node_modules/bootstrap/dist/css/bootstrap.min.css
static/docs/reference/generated/kubectl/node_modules/highlight.js/styles/default.css
static/docs/reference/generated/kubectl/node_modules/jquery.scrollto/jquery.scrollTo.min.js
static/docs/reference/generated/kubectl/node_modules/jquery/dist/jquery.min.js
static/docs/reference/generated/kubectl/node_modules/font-awesome/css/font-awesome.min.css
```
>>>

----- UNIT 20 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Building the API reference docs
Type: code_block
Context before:
Go to the base of your local `<web-base>`, and
view which files have been modified:
UNIT TEXT:
<<<
```shell
cd <web-base>
git status
```
>>>
Context after:
The output is similar to:

----- UNIT 21 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
Context before:
If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
UNIT TEXT:
<<<
Warning:
Prior to kubeadm version 1.17 there is a [bug](https://github.com/kubernetes/kubeadm/issues/1818)
where the default value for `--certificate-renewal` is `false` for the `kubeadm upgrade node`
command. In that case, you should explicitly set `--certificate-renewal=true`.
>>>

----- UNIT 22 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Setting build variables
Type: paragraph
Context before:
* Set `K8S_ROOT` to `<k8s-base>`.
* Set `WEB_ROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
UNIT TEXT:
<<<
For example:
>>>
Context after:
```shell
export WEB_ROOT=$(GOPATH)/src/github.com/<your-username>/website
export K8S_ROOT=$(GOPATH)/src/k8s.io/kubernetes
export K8S_RELEASE=1.17
```

----- UNIT 23 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "prerequisites-ref-docs.md"]]
>>>

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > Default NIC When using flannel as the pod network in Vagrant
Type: list
Context before:
```sh
Error from server (NotFound): the server could not find the requested resource
```
UNIT TEXT:
<<<
- If you're using flannel as the pod network inside Vagrant, then you will have to specify the default interface name for flannel.

  Vagrant typically assigns two interfaces to all VMs. The first, for which all hosts are assigned the IP address `10.0.2.15`, is for external traffic that gets NATed.

  This may lead to problems with flannel, which defaults to the first interface on a host. This leads to all hosts thinking they have the same public IP address. To prevent this, pass the `--iface eth1` flag to flannel so that the second interface is chosen.
>>>

----- UNIT 26 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > What's next
Type: list
UNIT TEXT:
<<<
* [Generating Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
* [Generating Reference Documentation for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
* [Generating Reference Documentation for the Kubernetes API](/docs/contribute/generate-ref-docs/kubernetes-api/)
>>>

----- UNIT 27 -----
Page: contribute/generate-ref-docs/quickstart.md
Section: Quickstart > Overview of update-imported-docs
Type: paragraph
Context before:
* A YAML configuration file (`reference.yml`)
* A release version, for example:`1.17`
UNIT TEXT:
<<<
The configuration file contains a `generate-command` field.
The `generate-command` field defines a series of build instructions
from `kubernetes-sigs/reference-docs/Makefile`. The `K8S_RELEASE` variable
determines the version of the release.
>>>
Context after:
The `update-imported-docs` script performs the following steps:

----- UNIT 28 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Adding and committing changes in kubernetes/website
Type: paragraph
UNIT TEXT:
<<<
Run `git add` and `git commit` to commit the files.
>>>

----- UNIT 29 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Locally test the API reference
Type: code_block
Context before:
Publish a local version of the API reference.
Verify the [local preview](http://localhost:1313/docs/reference/generated/kubernetes-api/[[param "version"]]/).
UNIT TEXT:
<<<
```shell
cd <web-base>
git submodule update --init --recursive --depth 1 # if not already done
make container-serve
```
>>>

----- UNIT 30 -----
Page: contribute/generate-ref-docs/kubernetes-api.md
Section: Generating Reference Documentation for the Kubernetes API > Generating the API reference docs > Building the API reference docs
Type: code_block
Context before:
The `copyapi` target builds the API reference and
copies the generated files to directories in `<web-base>`.
Run the following command in `<rdocs-base>`:
UNIT TEXT:
<<<
```shell
cd <rdocs-base>
make copyapi
```
>>>
Context after:
Verify that these two files have been generated:

----- UNIT 31 -----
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

----- UNIT 32 -----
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

----- UNIT 33 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release
Type: paragraph
UNIT TEXT:
<<<
Each major Kubernetes release introduces new features that require documentation. New releases also bring updates to existing features and documentation (such as upgrading a feature from alpha to beta).
>>>
Context after:
Generally, the SIG responsible for a feature submits draft documentation of the
feature as a pull request to the appropriate development branch of the
`kubernetes/website` repository, and someone on the SIG Docs team provides
editorial feedback or edits the draft directly. This section covers the branching
conventions and process used during a release by both groups.

----- UNIT 34 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: paragraph
Context before:
- These fields cannot be set:
  - `definitions`,
  - `dependencies`,
  - `deprecated`,
  - `discriminator`,
  - `id`,
  - `patternProperties`,
  - `readOnly`,
  - `writeOnly`,
  - `xml`,
  - `$ref`.
- The field `uniqueItems` cannot be set to `true`.
- The field `additionalProperties` cannot be set to `false`.
- The field `additionalProperties` is mutually exclusive with `properties`.
UNIT TEXT:
<<<
The `default` field can be set when the [Defaulting feature](#defaulting) is enabled,
which is the case with `apiextensions.k8s.io/v1` CustomResourceDefinitions.
Defaulting is in GA since 1.17 (beta since 1.16 with the `CustomResourceDefaulting`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
enabled, which is the case automatically for many clusters for beta features).
>>>
Context after:
Refer to the [structural schemas](#specifying-a-structural-schema) section for other
restrictions and CustomResourceDefinition features.

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: tasks/administer-cluster/reserve-compute-resources.md
Section: Reserve Compute Resources for System Daemons > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
Your Kubernetes server must be at or later than version 1.17 to use
the kubelet command line option `--reserved-cpus` to set an
[explicitly reserved CPU list](#explicitly-reserved-cpu-list).
>>>

----- UNIT 37 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Running the doc generation code
Type: paragraph
UNIT TEXT:
<<<
In your local `<rdocs-base>`, run the `copycli` build target. The command runs as `root`:
>>>
Context after:
```shell
cd <rdocs-base>
make copycli
```

----- UNIT 38 -----
Page: contribute/generate-ref-docs/kubernetes-components.md
Section: Generating Reference Pages for Kubernetes Components and Tools
Type: paragraph
UNIT TEXT:
<<<
This page shows how to build the Kubernetes component and tool reference pages.
>>>

----- UNIT 39 -----
Page: contribute/advanced.md
Section: Advanced contributing > Coordinate docs for a Kubernetes release
Type: paragraph
UNIT TEXT:
<<<
SIG Docs [approvers](/docs/contribute/participate/roles-and-responsibilities/#approvers)
can coordinate docs for a Kubernetes release.
>>>
Context after:
Each Kubernetes release is coordinated by a team of people participating in the
sig-release Special Interest Group (SIG). Others on the release team for a given
release include an overall release lead, as well as representatives from
sig-testing and others. To find out more about Kubernetes release processes,
refer to
[https://github.com/kubernetes/sig-release](https://github.com/kubernetes/sig-release).

----- UNIT 40 -----
Page: contribute/generate-ref-docs/kubectl.md
Section: Generating Reference Documentation for kubectl Commands > Cherry picking your change into a release branch
Type: paragraph
UNIT TEXT:
<<<
Your change is now in the master branch, which is used for development of the next
Kubernetes release. If you want your change to appear in the docs for a Kubernetes
version that has already been released, you need to propose that your change be
cherry picked into the release branch.
>>>
Context after:
For example, suppose the master branch is being used to develop Kubernetes 1.10,
and you want to backport your change to the release-1.15 branch. For instructions
on how to do this, see
[Propose a Cherry Pick](https://git.k8s.io/community/contributors/devel/sig-release/cherry-picks.md).

Now answer with 40 JSON lines, n = 1..40.