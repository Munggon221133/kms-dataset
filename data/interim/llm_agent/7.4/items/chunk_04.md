# 7.4 check items, chunk 04 (25 items)

## Item 1f9d54f524

### Existing text (from `reference/access-authn-authz/bootstrap-tokens.md`)

```markdown
Tokens authenticate as the username `system:bootstrap:<token id>` and are members
of the group `system:bootstrappers`. Additional groups may be specified in the
token's Secret.
```

### New page

````markdown
---
title: Planning Bootstrap Token Lifetimes and Access
content_type: concept
weight: 25
---

<!-- overview -->
This page describes operational patterns for using bootstrap tokens in a cluster
that is created and extended over time. It covers how to choose token lifetimes,
how to scope the permissions of bootstrapping clients, and how to audit token use.

It complements [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/),
which describes the token format and the Secret that backs each token.

<!-- body -->
## Choosing a token lifetime

A bootstrap token is a bearer credential, so the shorter its life, the smaller
the window in which a leaked token can be abused. The `expiration` field of the
token Secret holds an absolute UTC time. Pick a value that covers the time your
automation needs to join nodes, and no longer.

Typical patterns are:

* **Single-use join tokens.** Create a token with a lifetime of a few minutes
  for each node that is about to join, and let the `tokencleaner` controller
  remove it afterwards.
* **Autoscaling pools.** Create a token with a lifetime that is a little longer
  than the maximum time a node takes to start, and rotate the token on a
  schedule that is shorter than its lifetime.
* **Manual joins.** Create a token with a lifetime of one or two hours for an
  administrator who is adding a machine by hand.

Tokens without an `expiration` field never expire. Avoid them for anything other
than short-lived test clusters.

## Separating authentication from signing

Each token Secret has two `usage-bootstrap-*` fields. They are independent, so
you can create tokens for different purposes:

| Purpose | `usage-bootstrap-authentication` | `usage-bootstrap-signing` |
|---------|----------------------------------|---------------------------|
| Join nodes | `"true"` | `"false"` or unset |
| Verify the `cluster-info` ConfigMap only | unset | `"true"` |
| Both | `"true"` | `"true"` |

A token that is only allowed to sign cannot be used to call the API server, which
limits the damage if it is shared widely with clients that only need to verify the
discovery information.

## Scoping permissions with groups

Users that authenticate with a bootstrap token are members of the group
`system:bootstrappers`. You can grant permissions to everything that authenticates
this way by binding a role to that group.

For finer control, give each class of token its own extra group with the
`auth-extra-groups` field. Every extra group must start with
`system:bootstrappers:`. For example, a token for worker nodes and a token for
ingress nodes can carry different groups:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: bootstrap-token-5c0a1d
  namespace: kube-system
type: bootstrap.kubernetes.io/token
stringData:
  token-id: 5c0a1d
  token-secret: 3f9b2e7a1c4d8e60
  expiration: 2021-03-10T03:22:11Z
  usage-bootstrap-authentication: "true"
  auth-extra-groups: system:bootstrappers:worker
```

You can then write a `ClusterRoleBinding` that targets only
`system:bootstrappers:worker`, and keep the permissions of other token classes
separate:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: bootstrap-worker-csr
subjects:
- kind: Group
  name: system:bootstrappers:worker
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:node-bootstrapper
  apiGroup: rbac.authorization.k8s.io
```

Keep the bindings small. A bootstrapping client normally needs only enough access
to submit a certificate signing request and to read the discovery information.

## Auditing token use

Because the token ID is public, it is safe to record in logs. When the API server
audit log is enabled, requests authenticated with a bootstrap token carry a user
name of the form `system:bootstrap:<token id>`. You can search the audit log for
that prefix to answer questions such as:

* Which tokens were used in the last day?
* Which tokens made requests outside the paths a joining node should call?
* Did any token continue to be used close to its expiry?

Do not write the Token Secret value to logs, command history or shared chat
channels.

## Cleaning up

Enable the `tokencleaner` controller so that expired tokens are removed without
manual work:

```
--controllers=*,tokencleaner
```

You can also list the tokens that exist at any time:

```shell
kubectl get secrets --namespace kube-system \
  --field-selector type=bootstrap.kubernetes.io/token
```

Review the output regularly and delete any token that is no longer needed, even
if it has not yet expired.

## Caveats

* Tokens are stored as ordinary Secrets in the `kube-system` namespace. Anyone who
  can read Secrets there can read every token, so restrict access with RBAC and
  consider enabling encryption at rest.
* Signing and authentication use the same shared secret. Do not distribute one
  token to many clients if you rely on the signature to establish trust.
* Changing the `expiration` of a token that is already in use does not disconnect
  clients that hold a valid client certificate. It only affects new
  authentications that use the token.

## {{% heading "whatsnext" %}}

* Read about the [token format and Secret fields](/docs/reference/access-authn-authz/bootstrap-tokens/).
* Learn how [kubeadm manages tokens](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
* See [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).

````

## Item 8c4b181132

### Existing text (from `tasks/service-catalog/install-service-catalog-using-helm.md`)

```markdown
* Understand the key concepts of [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/).
* Service Catalog requires a Kubernetes cluster running version 1.7 or higher.
* You must have a Kubernetes cluster with cluster DNS enabled.
    * If you are using a cloud-based Kubernetes cluster or Minikube, you may already have cluster DNS enabled.
    * If you are using `hack/local-up-cluster.sh`, ensure that the `KUBE_ENABLE_CLUSTER_DNS` environment variable is set, then run the install script.
* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) v1.7 or higher. Make sure it is configured to connect to the Kubernetes cluster.
* Install [Helm](https://helm.sh/) v2.7.0 or newer.
    * Follow the [Helm install instructions](https://helm.sh/docs/intro/install/).
    * If you already have an appropriate version of Helm installed, execute `helm init` to install Tiller, the server-side component of Helm.
```

### New page

````markdown
---
title: Prepare a Cluster for Service Catalog
content_type: task
weight: 35
---

<!-- overview -->
This page lists what you need to prepare before you add Service Catalog to a
cluster, and shows how to check each item.

## {{% heading "prerequisites" %}}

* Administrator access to the cluster.
* Network access from the cluster to the service brokers that you plan to use.

<!-- steps -->

## Check the versions

Service Catalog requires Kubernetes version 1.16 or higher. `kubectl` must be
configured to connect to a cluster of that version. Check both versions with:

```shell
kubectl version --short
```

The output shows the version of the client and of the server. Make sure that
the server version meets the requirement before you continue.

## Check that the API aggregation layer is enabled

Service Catalog adds its own API server and registers it with the aggregation
layer. Confirm that the aggregator is active:

```shell
kubectl get apiservices
```

The list should contain the built-in entries such as `v1.apps` and
`v1.batch`. If the list is empty or the command fails, review the API server
configuration.

## Check RBAC

Installing Service Catalog creates ClusterRoles and ClusterRoleBindings. Your
user must be allowed to create them. A quick test:

```shell
kubectl auth can-i create clusterroles
kubectl auth can-i create clusterrolebindings
```

Both commands must print `yes`.

## Choose a namespace

Service Catalog is usually installed in its own namespace. Create it up front
if you want control over labels and quotas:

```shell
kubectl create namespace catalog
```

## Decide how to install

You can install Service Catalog in two ways:

| Method   | Suited for                                                       |
|----------|------------------------------------------------------------------|
| Helm     | Clusters where you already manage releases with Helm             |
| `sc` tool | Clusters where you want a single command and no Helm dependency |

Both methods deploy the same components: an API server and a controller
manager.

## Plan storage for the API server

The Service Catalog API server stores its objects either in a dedicated etcd
instance or through CustomResourceDefinitions. The choice affects backup and
upgrade procedures:

* With a dedicated etcd, you back up that etcd separately from the cluster
  data.
* With CustomResourceDefinitions, the objects are part of the normal cluster
  backup.

Decide which storage fits your operations before you install.

## Plan for brokers

Each broker is registered with a ClusterServiceBroker object. Prepare the
following information for every broker:

1. The URL of the broker.
2. The authentication method and its credentials.
3. The CA bundle, if the broker uses a certificate that is not publicly trusted.

Keep the credentials in a Secret and reference the Secret from the broker
object. Do not place credentials in the manifest itself.

## Test connectivity

Before you register a broker, test that a Pod in the cluster can reach it:

```shell
kubectl run broker-test --image=busybox --restart=Never --rm -it -- wget -qO- <broker-url>/v2/catalog
```

A response in JSON confirms that the broker is reachable and that it answers
catalog requests.

## {{% heading "whatsnext" %}}

* Read about [Service Catalog](/docs/concepts/extend-kubernetes/service-catalog/)
* Learn how to [install Service Catalog using Helm](/docs/tasks/service-catalog/install-service-catalog-using-helm/)
* Learn how to [install Service Catalog using the sc tool](/docs/tasks/service-catalog/install-service-catalog-using-sc/)

````

## Item 55a142b5ab

### Existing text (from `contribute/generate-ref-docs/contribute-upstream.md`)

```markdown
Determine the base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) repository.
For example, if you followed the preceding step to get the repository, your
base directory is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.
```

### New page

````markdown
---
title: Generating Reference Documentation for the Kubernetes API
content_type: task
weight: 50
---

<!-- overview -->

This page shows how to update the Kubernetes API reference documentation.

The Kubernetes API reference documentation is built from the
[Kubernetes OpenAPI spec](https://github.com/kubernetes/kubernetes/blob/master/api/openapi-spec/swagger.json)
using the [kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) generation code.

If you find bugs in the generated documentation, you need to
[fix them upstream](/docs/contribute/generate-ref-docs/contribute-upstream/).

If you need only to regenerate the reference documentation from the [OpenAPI](https://github.com/OAI/OpenAPI-Specification)
spec, continue reading this page.



## {{% heading "prerequisites" %}}


{{< include "prerequisites-ref-docs.md" >}}



<!-- steps -->

## Setting up the local repositories

Create a local workspace and set your `GOPATH`.

```shell
mkdir -p $HOME/<workspace>

export GOPATH=$HOME/<workspace>
```

Get a local clone of the following repositories:

```shell
go get -u github.com/kubernetes-sigs/reference-docs

go get -u github.com/go-openapi/loads
go get -u github.com/go-openapi/spec
```

If you don't already have the kubernetes/website repository, get it now:

```shell
git clone https://github.com/<your-username>/website $GOPATH/src/github.com/<your-username>/website
```

Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:

```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```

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
repository is `$GOPATH/src/k8s.io/reference-docs.`
Starting with Kubernetes v1.21, this location replaces
`$GOPATH/src/github.com/kubernetes-sigs/reference-docs`, which is no longer used.
The remaining steps refer to your base directory as `<rdocs-base>`.

## Generating the API reference docs

This section shows how to generate the
[published Kubernetes API reference documentation](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/).

### Setting build variables

* Set `K8S_ROOT` to `<k8s-base>`.
* Set `WEB_ROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.

For example:

```shell
export WEB_ROOT=$(GOPATH)/src/github.com/<your-username>/website
export K8S_ROOT=$(GOPATH)/src/k8s.io/kubernetes
export K8S_RELEASE=1.17
```

### Creating versioned directory and fetching Open API spec

The `updateapispec` build target creates the versioned  build directory.
After the directory is created, the Open API spec is fetched from the
`<k8s-base>` repository. These steps ensure that the version
of the configuration files and Kubernetes Open API spec match the release version.
The versioned directory name follows the pattern of `v<major>_<minor>`.

In the `<rdocs-base>` directory, run the following build target:

```shell
cd <rdocs-base>
make updateapispec
```

### Building the API reference docs

The `copyapi` target builds the API reference and
copies the generated files to directories in `<web-base>`.
Run the following command in `<rdocs-base>`:

```shell
cd <rdocs-base>
make copyapi
```

Verify that these two files have been generated:

```shell
[ -e "<rdocs-base>/gen-apidocs/generators/build/index.html" ] && echo "index.html built" || echo "no index.html"
[ -e "<rdocs-base>/gen-apidocs/generators/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
```

Go to the base of your local `<web-base>`, and
view which files have been modified:

```shell
cd <web-base>
git status
```

The output is similar to:

```
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/css/bootstrap.min.css
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/css/font-awesome.min.css
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/css/stylesheet.css
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/FontAwesome.otf
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.eot
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.svg
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.ttf
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.woff
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.woff2
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/index.html
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/js/jquery.scrollTo.min.js
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/js/navData.js
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/js/scroll.js
```

## Updating the API reference index pages

When generating reference documentation for a new release, update the file,
`<web-base>/content/en/docs/reference/kubernetes-api/api-index.md` with the new
version number.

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

## Locally test the API reference

Publish a local version of the API reference.
Verify the [local preview](http://localhost:1313/docs/reference/generated/kubernetes-api/{{< param "version">}}/).

```shell
cd <web-base>
git submodule update --init --recursive --depth 1 # if not already done
make container-serve
```

## Commit the changes

In `<web-base>` run `git add` and `git commit` to commit the change.

Submit your changes as a
[pull request](/docs/contribute/new-content/open-a-pr/) to the
[kubernetes/website](https://github.com/kubernetes/website) repository.
Monitor your pull request, and respond to reviewer comments as needed. Continue
to monitor your pull request until it has been merged.


## {{% heading "whatsnext" %}}

* [Generating Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
* [Generating Reference Docs for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
* [Generating Reference Documentation for kubectl Commands](/docs/contribute/generate-ref-docs/kubectl/)



````

## Item afe7bf428d

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
What this example would do is write the manifest files for the control plane and etcd in `/etc/kubernetes/manifests` based on the configuration in `configfile.yaml`. This allows you to modify the files and then skip these phases using `--skip-phases`. By calling the last command you will create a control plane node with the custom manifest files.
```

### New page

````markdown
---
title: Inspecting and Debugging Static Pods Created by kubeadm
content_type: concept
weight: 95
---

<!-- overview -->

kubeadm runs the control plane components of a cluster as static Pods. This page
describes how to inspect those Pods, how to tell them apart from ordinary Pods, and how to
troubleshoot the most common problems you may meet on a control plane node.

<!-- body -->

## What a static Pod is

A static Pod is managed directly by the kubelet on a specific node. The API server does not
control it. The kubelet watches a local directory for manifest files and keeps one Pod
running for each file it finds. For a kubeadm cluster, that directory is `/etc/kubernetes/manifests`.

Because the kubelet creates the Pod itself, it also creates a read-only *mirror Pod* in the
API server so that the Pod is visible through `kubectl`. Deleting the mirror Pod with `kubectl delete`
does not stop the container. The kubelet recreates the mirror Pod immediately.

## Recognizing mirror Pods

Mirror Pods carry the node name as a suffix, and they have an owner reference that points at
the Node object. You can list the control plane mirror Pods like this:

```shell
kubectl get pods -n kube-system -l tier=control-plane -o wide
```

To confirm that a Pod is a mirror Pod, look at its annotations and owner:

```shell
kubectl get pod kube-apiserver-<node-name> -n kube-system -o yaml | grep -A3 -E "mirror|ownerReferences"
```

The annotation `kubernetes.io/config.mirror` is present on mirror Pods.

## Inspecting the generated manifests

Each control plane component has its own file. A typical control plane node contains these files:

| File | Component |
|------|-----------|
| `kube-apiserver.yaml` | API server |
| `kube-controller-manager.yaml` | Controller manager |
| `kube-scheduler.yaml` | Scheduler |
| `etcd.yaml` | Local etcd member, only when etcd is not external |

You can read these files directly on the node, for example to check the flags passed to a component:

```shell
sudo grep -- "--" /etc/kubernetes/manifests/kube-apiserver.yaml
```

## Temporarily stopping a component

If you need to stop a control plane component for troubleshooting, you can move its manifest
out of the watched directory. The kubelet notices that the file is gone and stops the container.
Move the file back to start the component again.

```shell
sudo mkdir -p /root/manifests-parked
sudo mv /etc/kubernetes/manifests/kube-scheduler.yaml /root/manifests-parked/
# ... perform your investigation ...
sudo mv /root/manifests-parked/kube-scheduler.yaml /etc/kubernetes/manifests/
```

Do not keep backup copies of manifests inside the watched directory. The kubelet reads
every file there, so a copy such as `kube-scheduler.yaml.bak` is ignored only if it does not
look like a manifest. A copy with a `.yaml` or `.json` suffix will start a duplicate Pod.

## Reading component logs without the API server

When the API server is down, `kubectl logs` does not work. Use the container runtime on the node instead.
With a runtime that implements the Container Runtime Interface, `crictl` is the usual tool:

```shell
sudo crictl ps -a | grep kube-apiserver
sudo crictl logs <container-id>
```

The kubelet's own log is often more useful in this situation, because it records why a static
Pod failed to start:

```shell
sudo journalctl -u kubelet --since "10 minutes ago"
```

## Common problems

* **A component does not start after a manual edit.** Check the kubelet log for YAML parse
  errors. The kubelet skips a file it cannot parse and does not report the failure through the API.
* **The Pod restarts in a loop.** Look at the container exit code and logs with `crictl`.
  A wrong flag value in the manifest is the most frequent cause.
* **An edited manifest has no effect.** The kubelet compares the file contents with the running
  Pod. Make sure you saved the file in the directory the kubelet watches and that the
  file is not a hidden file, because files that start with a dot are ignored.
* **Changes disappear after an upgrade.** `kubeadm upgrade` regenerates the manifests for the
  control plane. Put persistent customizations in the kubeadm configuration, for example through
  `extraArgs` in the `ClusterConfiguration`, rather than editing the files by hand.

## Customizing manifests through configuration

The `ClusterConfiguration` API lets you pass extra arguments, volumes and environment values
to each component. kubeadm merges them into the generated manifest:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
apiServer:
  extraArgs:
    audit-log-maxage: "30"
  extraVolumes:
  - name: audit
    hostPath: /var/log/kubernetes/audit
    mountPath: /var/log/kubernetes/audit
    pathType: DirectoryOrCreate
```

This approach survives upgrades, and you can keep the file in version control.

## {{% heading "whatsnext" %}}

* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a cluster
* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) to run individual control plane steps

````

## Item 8024f5ae83

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
title: Managing Bootstrap Tokens with kubeadm
content_type: reference
weight: 45
---

<!-- overview -->

This page describes practical ways to create, inspect and limit bootstrap
tokens when you build a cluster with kubeadm. A bootstrap token is a
short-lived credential that lets a node authenticate to the API server for
the first time and request its own certificates. The page covers the format
of a token, its lifetime, the extra options of `kubeadm token create`, and
the checks that you should run before you hand a token to an automation job.

<!-- body -->

## Token format

A token has two parts separated by a dot: a token ID of six characters and a
token secret of sixteen characters. Both parts use lowercase letters and
digits and must match this regular expression:

```
[a-z0-9]{6}\.[a-z0-9]{16}
```

The token ID is public. It identifies the Secret that stores the token and
is visible in the cluster. The secret part is what proves possession, and it
must be treated as a credential.

Generate a well-formed token locally, without contacting the cluster:

```shell
kubeadm token generate
```

## Where tokens are stored

Each token is stored as a Secret of type `bootstrap.kubernetes.io/token` in
the `kube-system` namespace. The name of the Secret is `bootstrap-token-`
followed by the token ID. You can list them with:

```shell
kubectl get secrets -n kube-system --field-selector type=bootstrap.kubernetes.io/token
```

Because tokens are ordinary Secrets, anyone who can read Secrets in
`kube-system` can read the secret part of every active token. Limit that
permission accordingly.

## Create a token with extra options

`kubeadm token create` accepts several options that control how the token can
be used:

| Option | Purpose |
|--------|---------|
| `--ttl` | Lifetime of the token. A value of `0` means that the token never expires. |
| `--usages` | What the token can be used for, such as `signing` and `authentication`. |
| `--groups` | Extra groups to which the authenticated node is added. |
| `--description` | Free text that explains why the token exists. |
| `--print-join-command` | Print a complete `kubeadm join` command instead of only the token. |

Example of a token that is valid for two hours and carries a description:

```shell
kubeadm token create --ttl 2h --description "worker pool upgrade"
```

The default lifetime is 24 hours. After that time, the token controller
removes the Secret, and nodes can no longer use the token.

## Inspect existing tokens

List all tokens, with their remaining lifetime, usages and groups:

```shell
kubeadm token list
```

Review the list regularly. A token without an expiry, or one that carries a
group with wider permissions than needed, is a risk, because it can be used
to join an unwanted node to the cluster.

## Revoke a token

To invalidate a token before it expires, delete it by its ID or by the whole
value:

```shell
kubeadm token delete abcdef
```

Deleting the token does not remove nodes that have already joined with it.
Those nodes keep the client certificates that they obtained.

## Pair a token with CA verification

A token proves to the cluster that the joining node is allowed to join. It
does not prove to the node that it is talking to the right cluster. To close
that gap, give the joining node the hash of the CA public key:

```shell
kubeadm join 203.0.113.10:6443 --discovery-token-ca-cert-hash sha256:<hash>
```

Without the hash, the node must run in an unsafe mode, and a person in the
middle of the connection could capture the token.

## Recommendations for automation

* Create a separate token for each job and give it the shortest lifetime that
  the job needs.
* Pass tokens through a secret store or an environment variable of the job,
  and do not write them into logs or into version control.
* Check `kubeadm token list` after the job finishes, and delete any token
  that is still listed.
* Combine the token with `--discovery-token-ca-cert-hash` on every join.

## {{% heading "whatsnext" %}}

* Read about [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/).
* See the [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) command reference.
* Learn about [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).

````

## Item 0f4a4355d5

### Existing text (from `concepts/storage/dynamic-provisioning.md`)

```markdown
- Marking one `StorageClass` object as *default*;
- Making sure that the [`DefaultStorageClass` admission controller](/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass)
  is enabled on the API server.
```

### New page

````markdown
---
reviewers:
- jsafrane
- saad-ali
- thockin
- msau42
- xing-yang
title: Persistent Volumes
feature:
  title: Storage orchestration
  description: >
    Automatically mount the storage system of your choice, whether from local storage, a public cloud provider such as <a href="https://cloud.google.com/storage/">GCP</a> or <a href="https://aws.amazon.com/products/storage/">AWS</a>, or a network storage system such as NFS, iSCSI, Gluster, Ceph, Cinder, or Flocker.

content_type: concept
weight: 20
---

<!-- overview -->

This document describes the current state of _persistent volumes_ in Kubernetes. Familiarity with [volumes](/docs/concepts/storage/volumes/) is suggested.

<!-- body -->

## Introduction

Managing storage is a distinct problem from managing compute instances. The PersistentVolume subsystem provides an API for users and administrators that abstracts details of how storage is provided from how it is consumed. To do this, we introduce two new API resources:  PersistentVolume and PersistentVolumeClaim.

A _PersistentVolume_ (PV) is a piece of storage in the cluster that has been provisioned by an administrator or dynamically provisioned using [Storage Classes](/docs/concepts/storage/storage-classes/). It is a resource in the cluster just like a node is a cluster resource. PVs are volume plugins like Volumes, but have a lifecycle independent of any individual Pod that uses the PV. This API object captures the details of the implementation of the storage, be that NFS, iSCSI, or a cloud-provider-specific storage system.

A _PersistentVolumeClaim_ (PVC) is a request for storage by a user. It is similar to a Pod. Pods consume node resources and PVCs consume PV resources. Pods can request specific levels of resources (CPU and Memory).  Claims can request specific size and access modes (e.g., they can be mounted ReadWriteOnce, ReadOnlyMany or ReadWriteMany, see [AccessModes](#access-modes)).

While PersistentVolumeClaims allow a user to consume abstract storage resources, it is common that users need PersistentVolumes with varying properties, such as performance, for different problems. Cluster administrators need to be able to offer a variety of PersistentVolumes that differ in more ways than just size and access modes, without exposing users to the details of how those volumes are implemented. For these needs, there is the _StorageClass_ resource.

See the [detailed walkthrough with working examples](/docs/tasks/configure-pod-container/configure-persistent-volume-storage/).

## Lifecycle of a volume and claim

PVs are resources in the cluster. PVCs are requests for those resources and also act as claim checks to the resource. The interaction between PVs and PVCs follows this lifecycle:

### Provisioning

There are two ways PVs may be provisioned: statically or dynamically.

#### Static

A cluster administrator creates a number of PVs. They carry the details of the real storage, which is available for use by cluster users. They exist in the Kubernetes API and are available for consumption.

#### Dynamic

When none of the static PVs the administrator created match a user's PersistentVolumeClaim,
the cluster may try to dynamically provision a volume specially for the PVC.
This provisioning is based on StorageClasses: the PVC must request a
[storage class](/docs/concepts/storage/storage-classes/) and
the administrator must have created and configured that class for dynamic
provisioning to occur. Claims that request the class `""` effectively disable
dynamic provisioning for themselves.

To enable dynamic storage provisioning based on storage class, the cluster administrator
needs to enable the `StorageClassDefaulting` [admission controller](/docs/reference/access-authn-authz/admission-controllers/#storageclassdefaulting)
on the API server. Starting with Kubernetes v1.21, `StorageClassDefaulting` replaces the
`DefaultStorageClass` admission controller, which is no longer supported.
This can be done, for example, by ensuring that `StorageClassDefaulting` is
among the comma-delimited, ordered list of values for the `--enable-admission-plugins` flag of
the API server component. For more information on API server command-line flags,
check [kube-apiserver](/docs/admin/kube-apiserver/) documentation.

### Binding

A user creates, or in the case of dynamic provisioning, has already created, a PersistentVolumeClaim with a specific amount of storage requested and with certain access modes. A control loop in the master watches for new PVCs, finds a matching PV (if possible), and binds them together. If a PV was dynamically provisioned for a new PVC, the loop will always bind that PV to the PVC. Otherwise, the user will always get at least what they asked for, but the volume may be in excess of what was requested. Once bound, PersistentVolumeClaim binds are exclusive, regardless of how they were bound. A PVC to PV binding is a one-to-one mapping, using a ClaimRef which is a bi-directional binding between the PersistentVolume and the PersistentVolumeClaim.

Claims will remain unbound indefinitely if a matching volume does not exist. Claims will be bound as matching volumes become available. For example, a cluster provisioned with many 50Gi PVs would not match a PVC requesting 100Gi. The PVC can be bound when a 100Gi PV is added to the cluster.

### Using

Pods use claims as volumes. The cluster inspects the claim to find the bound volume and mounts that volume for a Pod. For volumes that support multiple access modes, the user specifies which mode is desired when using their claim as a volume in a Pod.

Once a user has a claim and that claim is bound, the bound PV belongs to the user for as long as they need it. Users schedule Pods and access their claimed PVs by including a `persistentVolumeClaim` section in a Pod's `volumes` block. See [Claims As Volumes](#claims-as-volumes) for more details on this.

### Storage Object in Use Protection
The purpose of the Storage Object in Use Protection feature is to ensure that PersistentVolumeClaims (PVCs) in active use by a Pod and PersistentVolume (PVs) that are bound to PVCs are not removed from the system, as this may result in data loss.

{{< note >}}
PVC is in active use by a Pod when a Pod object exists that is using the PVC.
{{< /note >}}

If a user deletes a PVC in active use by a Pod, the PVC is not removed immediately. PVC removal is postponed until the PVC is no longer actively used by any Pods. Also, if an admin deletes a PV that is bound to a PVC, the PV is not removed immediately. PV removal is postponed until the PV is no longer bound to a PVC.

You can see that a PVC is protected when the PVC's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pvc-protection`:

```shell
kubectl describe pvc hostpath
Name:          hostpath
Namespace:     default
StorageClass:  example-hostpath
Status:        Terminating
Volume:
Labels:        <none>
Annotations:   volume.beta.kubernetes.io/storage-class=example-hostpath
               volume.beta.kubernetes.io/storage-provisioner=example.com/hostpath
Finalizers:    [kubernetes.io/pvc-protection]
...
```

You can see that a PV is protected when the PV's status is `Terminating` and the `Finalizers` list includes `kubernetes.io/pv-protection` too:

```shell
kubectl describe pv task-pv-volume
Name:            task-pv-volume
Labels:          type=local
Annotations:     <none>
Finalizers:      [kubernetes.io/pv-protection]
StorageClass:    standard
Status:          Terminating
Claim:
Reclaim Policy:  Delete
Access Modes:    RWO
Capacity:        1Gi
Message:
Source:
    Type:          HostPath (bare host directory volume)
    Path:          /tmp/data
    HostPathType:
Events:            <none>
```

### Reclaiming

When a user is done with their volume, they can delete the PVC objects from the API that allows reclamation of the resource. The reclaim policy for a PersistentVolume tells the cluster what to do with the volume after it has been released of its claim. Currently, volumes can either be Retained, Recycled, or Deleted.

#### Retain

The `Retain` reclaim policy allows for manual reclamation of the resource. When the PersistentVolumeClaim is deleted, the PersistentVolume still exists and the volume is considered "released". But it is not yet available for another claim because the previous claimant's data remains on the volume. An administrator can manually reclaim the volume with the following steps.

1. Delete the PersistentVolume. The associated storage asset in external infrastructure (such as an AWS EBS, GCE PD, Azure Disk, or Cinder volume) still exists after the PV is deleted.
1. Manually clean up the data on the associated storage asset accordingly.
1. Manually delete the associated storage asset, or if you want to reuse the same storage asset, create a new PersistentVolume with the storage asset definition.

#### Delete

For volume plugins that support the `Delete` reclaim policy, deletion removes both the PersistentVolume object from Kubernetes, as well as the associated storage asset in the external infrastructure, such as an AWS EBS, GCE PD, Azure Disk, or Cinder volume. Volumes that were dynamically provisioned inherit the [reclaim policy of their StorageClass](#reclaim-policy), which defaults to `Delete`. The administrator should configure the StorageClass according to users' expectations; otherwise, the PV must be edited or patched after it is created. See [Change the Reclaim Policy of a PersistentVolume](/docs/tasks/administer-cluster/change-pv-reclaim-policy/).

#### Recycle

{{< warning >}}
The `Recycle` reclaim policy is deprecated. Instead, the recommended approach is to use dynamic provisioning.
{{< /warning >}}

If supported by the underlying volume plugin, the `Recycle` reclaim policy performs a basic scrub (`rm -rf /thevolume/*`) on the volume and makes it available again for a new claim.

However, an administrator can configure a custom recycler Pod template using
the Kubernetes controller manager command line arguments as described in the
[reference](/docs/reference/command-line-tools-reference/kube-controller-manager/).
The custom recycler Pod template must contain a `volumes` specification, as
shown in the example below:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pv-recycler
  namespace: default
spec:
  restartPolicy: Never
  volumes:
  - name: vol
    hostPath:
      path: /any/path/it/will/be/replaced
  containers:
  - name: pv-recycler
    image: "k8s.gcr.io/busybox"
    command: ["/bin/sh", "-c", "test -e /scrub && rm -rf /scrub/..?* /scrub/.[!.]* /scrub/*  && test -z \"$(ls -A /scrub)\" || exit 1"]
    volumeMounts:
    - name: vol
      mountPath: /scrub
```

However, the particular path specified in the custom recycler Pod template in the `volumes` part is replaced with the particular path of the volume that is being recycled.

### Reserving a PersistentVolume

The control plane can [bind PersistentVolumeClaims to matching PersistentVolumes](#binding) in the
cluster. However, if you want a PVC to bind to a specific PV, you need to pre-bind them.

By specifying a PersistentVolume in a PersistentVolumeClaim, you declare a binding between that specific PV and PVC.
If the PersistentVolume exists and has not reserved PersistentVolumeClaims through its `claimRef` field, then the PersistentVolume and PersistentVolumeClaim will be bound.

The binding happens regardless of some volume matching criteria, including node affinity.
The control plane still checks that [storage class](/docs/concepts/storage/storage-classes/), access modes, and requested storage size are valid.

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: foo-pvc
  namespace: foo
spec:
  storageClassName: "" # Empty string must be explicitly set otherwise default StorageClass will be set
  volumeName: foo-pv
  ...
```

This method does not guarantee any binding privileges to the PersistentVolume. If other PersistentVolumeClaims could use the PV that you specify, you first need to reserve that storage volume. Specify the relevant PersistentVolumeClaim in the `claimRef` field of the PV so that other PVCs can not bind to it.

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: foo-pv
spec:
  storageClassName: ""
  claimRef:
    name: foo-pvc
    namespace: foo
  ...
```

This is useful if you want to consume PersistentVolumes that have their `claimPolicy` set
to `Retain`, including cases where you are reusing an existing PV.

### Expanding Persistent Volumes Claims

{{< feature-state for_k8s_version="v1.11" state="beta" >}}

Support for expanding PersistentVolumeClaims (PVCs) is now enabled by default. You can expand
the following types of volumes:

* gcePersistentDisk
* awsElasticBlockStore
* Cinder
* glusterfs
* rbd
* Azure File
* Azure Disk
* Portworx
* FlexVolumes
* CSI

You can only expand a PVC if its storage class's `allowVolumeExpansion` field is set to true.

``` yaml
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: gluster-vol-default
provisioner: kubernetes.io/glusterfs
parameters:
  resturl: "http://192.168.10.100:8080"
  restuser: ""
  secretNamespace: ""
  secretName: ""
allowVolumeExpansion: true
```

To request a larger volume for a PVC, edit the PVC object and specify a larger
size. This triggers expansion of the volume that backs the underlying PersistentVolume. A
new PersistentVolume is never created to satisfy the claim. Instead, an existing volume is resized.

#### CSI Volume expansion

{{< feature-state for_k8s_version="v1.16" state="beta" >}}

Support for expanding CSI volumes is enabled by default but it also requires a specific CSI driver to support volume expansion. Refer to documentation of the specific CSI driver for more information.


#### Resizing a volume containing a file system

You can only resize volumes containing a file system if the file system is XFS, Ext3, or Ext4.

When a volume contains a file system, the file system is only resized when a new Pod is using
the PersistentVolumeClaim in `ReadWrite` mode. File system expansion is either done when a Pod is starting up
or when a Pod is running and the underlying file system supports online expansion.

FlexVolumes allow resize if the driver is set with the `RequiresFSResize` capability to `true`.
The FlexVolume can be resized on Pod restart.

#### Resizing an in-use PersistentVolumeClaim

{{< feature-state for_k8s_version="v1.15" state="beta" >}}

{{< note >}}
Expanding in-use PVCs is available as beta since Kubernetes 1.15, and as alpha since 1.11. The `ExpandInUsePersistentVolumes` feature must be enabled, which is the case automatically for many clusters for beta features. Refer to the [feature gate](/docs/reference/command-line-tools-reference/feature-gates/) documentation for more information.
{{< /note >}}

In this case, you don't need to delete and recreate a Pod or deployment that is using an existing PVC.
Any in-use PVC automatically becomes available to its Pod as soon as its file system has been expanded.
This feature has no effect on PVCs that are not in use by a Pod or deployment. You must create a Pod that
uses the PVC before the expansion can complete.


Similar to other volume types - FlexVolume volumes can also be expanded when in-use by a Pod.

{{< note >}}
FlexVolume resize is possible only when the underlying driver supports resize.
{{< /note >}}

{{< note >}}
Expanding EBS volumes is a time-consuming operation. Also, there is a per-volume quota of one modification every 6 hours.
{{< /note >}}

#### Recovering from Failure when Expanding Volumes

If expanding underlying storage fails, the cluster administrator can manually recover the Persistent Volume Claim (PVC) state and cancel the resize requests. Otherwise, the resize requests are continuously retried by the controller without administrator intervention.

1. Mark the PersistentVolume(PV) that is bound to the PersistentVolumeClaim(PVC) with `Retain` reclaim policy.
2. Delete the PVC. Since PV has `Retain` reclaim policy - we will not lose any data when we recreate the PVC.
3. Delete the `claimRef` entry from PV specs, so as new PVC can bind to it. This should make the PV `Available`.
4. Re-create the PVC with smaller size than PV and set `volumeName` field of the PVC to the name of the PV. This should bind new PVC to existing PV.
5. Don't forget to restore the reclaim policy of the PV.


## Types of Persistent Volumes

PersistentVolume types are implemented as plugins. Kubernetes currently supports the following plugins:

* [`awsElasticBlockStore`](/docs/concepts/storage/volumes/#awselasticblockstore) - AWS Elastic Block Store (EBS)
* [`azureDisk`](/docs/concepts/sotrage/volumes/#azuredisk) - Azure Disk
* [`azureFile`](/docs/concepts/storage/volumes/#azurefile) - Azure File
* [`cephfs`](/docs/concepts/storage/volumes/#cephfs) - CephFS volume
* [`cinder`](/docs/concepts/storage/volumes/#cinder) - Cinder (OpenStack block storage)
  (**deprecated**)
* [`csi`](/docs/concepts/storage/volumes/#csi) - Container Storage Interface (CSI)
* [`fc`](/docs/concepts/storage/volumes/#fc) - Fibre Channel (FC) storage
* [`flexVolume`](/docs/concepts/storage/volumes/#flexVolume) - FlexVolume
* [`flocker`](/docs/concepts/storage/volumes/#flocker) - Flocker storage
* [`gcePersistentDisk`](/docs/concepts/storage/volumes/#gcepersistentdisk) - GCE Persistent Disk
* [`glusterfs`](/docs/concepts/storage/volumes/#glusterfs) - Glusterfs volume
* [`hostPath`](/docs/concepts/storage/volumes/#hostpath) - HostPath volume
  (for single node testing only; WILL NOT WORK in a multi-node cluster;
  consider using `local` volume instead)
* [`iscsi`](/docs/concepts/storage/volumes/#iscsi) - iSCSI (SCSI over IP) storage
* [`local`](/docs/concepts/storage/volumes/#local) - local storage devices
  mounted on nodes.
* [`nfs`](/docs/concepts/storage/volumes/#nfs) - Network File System (NFS) storage
* `photonPersistentDisk` - Photon controller persistent disk.
  (This volume type no longer works since the removal of the corresponding
  cloud provider.)
* [`portworxVolume`](/docs/concepts/storage/volumes/#portworxvolume) - Portworx volume
* [`quobyte`](/docs/concepts/storage/volumes/#quobyte) - Quobyte volume
* [`rbd`](/docs/concepts/storage/volumes/#rbd) - Rados Block Device (RBD) volume
* [`scaleIO`](/docs/concepts/storage/volumes/#scaleio) - ScaleIO volume
  (**deprecated**)
* [`storageos`](/docs/concepts/storage/volumes/#storageos) - StorageOS volume
* [`vsphereVolume`](/docs/concepts/storage/volumes/#vspherevolume) - vSphere VMDK volume

## Persistent Volumes

Each PV contains a spec and status, which is the specification and status of the volume.
The name of a PersistentVolume object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: pv0003
spec:
  capacity:
    storage: 5Gi
  volumeMode: Filesystem
  accessModes:
    - ReadWriteOnce
  persistentVolumeReclaimPolicy: Recycle
  storageClassName: slow
  mountOptions:
    - hard
    - nfsvers=4.1
  nfs:
    path: /tmp
    server: 172.17.0.2
```

{{< note >}}
Helper programs relating to the volume type may be required for consumption of a PersistentVolume within a cluster.  In this example, the PersistentVolume is of type NFS and the helper program /sbin/mount.nfs is required to support the mounting of NFS filesystems.
{{< /note >}}

### Capacity

Generally, a PV will have a specific storage capacity.  This is set using the PV's `capacity` attribute.  See the Kubernetes [Resource Model](https://git.k8s.io/community/contributors/design-proposals/scheduling/resources.md) to understand the units expected by `capacity`.

Currently, storage size is the only resource that can be set or requested.  Future attributes may include IOPS, throughput, etc.

### Volume Mode

{{< feature-state for_k8s_version="v1.18" state="stable" >}}

Kubernetes supports two `volumeModes` of PersistentVolumes: `Filesystem` and `Block`.

`volumeMode` is an optional API parameter.
`Filesystem` is the default mode used when `volumeMode` parameter is omitted.

A volume with `volumeMode: Filesystem` is *mounted* into Pods into a directory. If the volume
is backed by a block device and the device is empty, Kuberneretes creates a filesystem
on the device before mounting it for the first time.

You can set the value of `volumeMode` to `Block` to use a volume as a raw block device.
Such volume is presented into a Pod as a block device, without any filesystem on it.
This mode is useful to provide a Pod the fastest possible way to access a volume, without
any filesystem layer between the Pod and the volume. On the other hand, the application
running in the Pod must know how to handle a raw block device.
See [Raw Block Volume Support](#raw-block-volume-support)
for an example on how to use a volume with `volumeMode: Block` in a Pod.

### Access Modes

A PersistentVolume can be mounted on a host in any way supported by the resource provider. As shown in the table below, providers will have different capabilities and each PV's access modes are set to the specific modes supported by that particular volume.  For example, NFS can support multiple read/write clients, but a specific NFS PV might be exported on the server as read-only. Each PV gets its own set of access modes describing that specific PV's capabilities.

The access modes are:

* ReadWriteOnce -- the volume can be mounted as read-write by a single node
* ReadOnlyMany -- the volume can be mounted read-only by many nodes
* ReadWriteMany -- the volume can be mounted as read-write by many nodes

In the CLI, the access modes are abbreviated to:

* RWO - ReadWriteOnce
* ROX - ReadOnlyMany
* RWX - ReadWriteMany

> __Important!__ A volume can only be mounted using one access mode at a time, even if it supports many.  For example, a GCEPersistentDisk can be mounted as ReadWriteOnce by a single node or ReadOnlyMany by many nodes, but not at the same time.


| Volume Plugin        | ReadWriteOnce          | ReadOnlyMany          | ReadWriteMany|
| :---                 | :---:                  | :---:                 | :---:        |
| AWSElasticBlockStore | &#x2713;               | -                     | -            |
| AzureFile            | &#x2713;               | &#x2713;              | &#x2713;     |
| AzureDisk            | &#x2713;               | -                     | -            |
| CephFS               | &#x2713;               | &#x2713;              | &#x2713;     |
| Cinder               | &#x2713;               | -                     | -            |
| CSI                  | depends on the driver  | depends on the driver | depends on the driver |
| FC                   | &#x2713;               | &#x2713;              | -            |
| FlexVolume           | &#x2713;               | &#x2713;              | depends on the driver |
| Flocker              | &#x2713;               | -                     | -            |
| GCEPersistentDisk    | &#x2713;               | &#x2713;              | -            |
| Glusterfs            | &#x2713;               | &#x2713;              | &#x2713;     |
| HostPath             | &#x2713;               | -                     | -            |
| iSCSI                | &#x2713;               | &#x2713;              | -            |
| Quobyte              | &#x2713;               | &#x2713;              | &#x2713;     |
| NFS                  | &#x2713;               | &#x2713;              | &#x2713;     |
| RBD                  | &#x2713;               | &#x2713;              | -            |
| VsphereVolume        | &#x2713;               | -                     | - (works when Pods are collocated)  |
| PortworxVolume       | &#x2713;               | -                     | &#x2713;     |
| ScaleIO              | &#x2713;               | &#x2713;              | -            |
| StorageOS            | &#x2713;               | -                     | -            |

### Class

A PV can have a class, which is specified by setting the
`storageClassName` attribute to the name of a
[StorageClass](/docs/concepts/storage/storage-classes/).
A PV of a particular class can only be bound to PVCs requesting
that class. A PV with no `storageClassName` has no class and can only be bound
to PVCs that request no particular class.

In the past, the annotation `volume.beta.kubernetes.io/storage-class` was used instead
of the `storageClassName` attribute. This annotation is still working; however,
it will become fully deprecated in a future Kubernetes release.

### Reclaim Policy

Current reclaim policies are:

* Retain -- manual reclamation
* Recycle -- basic scrub (`rm -rf /thevolume/*`)
* Delete -- associated storage asset such as AWS EBS, GCE PD, Azure Disk, or OpenStack Cinder volume is deleted

Currently, only NFS and HostPath support recycling. AWS EBS, GCE PD, Azure Disk, and Cinder volumes support deletion.

### Mount Options

A Kubernetes administrator can specify additional mount options for when a Persistent Volume is mounted on a node.

{{< note >}}
Not all Persistent Volume types support mount options.
{{< /note >}}

The following volume types support mount options:

* AWSElasticBlockStore
* AzureDisk
* AzureFile
* CephFS
* Cinder (OpenStack block storage)
* GCEPersistentDisk
* Glusterfs
* NFS
* Quobyte Volumes
* RBD (Ceph Block Device)
* StorageOS
* VsphereVolume
* iSCSI

Mount options are not validated, so mount will simply fail if one is invalid.

In the past, the annotation `volume.beta.kubernetes.io/mount-options` was used instead
of the `mountOptions` attribute. This annotation is still working; however,
it will become fully deprecated in a future Kubernetes release.

### Node Affinity

{{< note >}}
For most volume types, you do not need to set this field. It is automatically populated for [AWS EBS](/docs/concepts/storage/volumes/#awselasticblockstore), [GCE PD](/docs/concepts/storage/volumes/#gcepersistentdisk) and [Azure Disk](/docs/concepts/storage/volumes/#azuredisk) volume block types. You need to explicitly set this for [local](/docs/concepts/storage/volumes/#local) volumes.
{{< /note >}}

A PV can specify [node affinity](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#volumenodeaffinity-v1-core) to define constraints that limit what nodes this volume can be accessed from. Pods that use a PV will only be scheduled to nodes that are selected by the node affinity.

### Phase

A volume will be in one of the following phases:

* Available -- a free resource that is not yet bound to a claim
* Bound -- the volume is bound to a claim
* Released -- the claim has been deleted, but the resource is not yet reclaimed by the cluster
* Failed -- the volume has failed its automatic reclamation

The CLI will show the name of the PVC bound to the PV.

## PersistentVolumeClaims

Each PVC contains a spec and status, which is the specification and status of the claim.
The name of a PersistentVolumeClaim object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: myclaim
spec:
  accessModes:
    - ReadWriteOnce
  volumeMode: Filesystem
  resources:
    requests:
      storage: 8Gi
  storageClassName: slow
  selector:
    matchLabels:
      release: "stable"
    matchExpressions:
      - {key: environment, operator: In, values: [dev]}
```

### Access Modes

Claims use the same conventions as volumes when requesting storage with specific access modes.

### Volume Modes

Claims use the same convention as volumes to indicate the consumption of the volume as either a filesystem or block device.

### Resources

Claims, like Pods, can request specific quantities of a resource. In this case, the request is for storage. The same [resource model](https://git.k8s.io/community/contributors/design-proposals/scheduling/resources.md) applies to both volumes and claims.

### Selector

Claims can specify a [label selector](/docs/concepts/overview/working-with-objects/labels/#label-selectors) to further filter the set of volumes. Only the volumes whose labels match the selector can be bound to the claim. The selector can consist of two fields:

* `matchLabels` - the volume must have a label with this value
* `matchExpressions` - a list of requirements made by specifying key, list of values, and operator that relates the key and values. Valid operators include In, NotIn, Exists, and DoesNotExist.

All of the requirements, from both `matchLabels` and `matchExpressions`, are ANDed together – they must all be satisfied in order to match.

### Class

A claim can request a particular class by specifying the name of a
[StorageClass](/docs/concepts/storage/storage-classes/)
using the attribute `storageClassName`.
Only PVs of the requested class, ones with the same `storageClassName` as the PVC, can
be bound to the PVC.

PVCs don't necessarily have to request a class. A PVC with its `storageClassName` set
equal to `""` is always interpreted to be requesting a PV with no class, so it
can only be bound to PVs with no class (no annotation or one set equal to
`""`). A PVC with no `storageClassName` is not quite the same and is treated differently
by the cluster, depending on whether the
[`StorageClassDefaulting` admission plugin](/docs/reference/access-authn-authz/admission-controllers/#storageclassdefaulting)
is turned on.

* If the admission plugin is turned on, the administrator may specify a
  default StorageClass. All PVCs that have no `storageClassName` can be bound only to
  PVs of that default. Specifying a default StorageClass is done by setting the
  annotation `storageclass.kubernetes.io/is-default-class` equal to `true` in
  a StorageClass object. If the administrator does not specify a default, the
  cluster responds to PVC creation as if the admission plugin were turned off. If
  more than one default is specified, the admission plugin forbids the creation of
  all PVCs.
* If the admission plugin is turned off, there is no notion of a default
  StorageClass. All PVCs that have no `storageClassName` can be bound only to PVs that
  have no class. In this case, the PVCs that have no `storageClassName` are treated the
  same way as PVCs that have their `storageClassName` set to `""`.

Depending on installation method, a default StorageClass may be deployed
to a Kubernetes cluster by addon manager during installation.

When a PVC specifies a `selector` in addition to requesting a StorageClass,
the requirements are ANDed together: only a PV of the requested class and with
the requested labels may be bound to the PVC.

{{< note >}}
Currently, a PVC with a non-empty `selector` can't have a PV dynamically provisioned for it.
{{< /note >}}

In the past, the annotation `volume.beta.kubernetes.io/storage-class` was used instead
of `storageClassName` attribute. This annotation is still working; however,
it won't be supported in a future Kubernetes release.

## Claims As Volumes

Pods access storage by using the claim as a volume. Claims must exist in the same namespace as the Pod using the claim. The cluster finds the claim in the Pod's namespace and uses it to get the PersistentVolume backing the claim. The volume is then mounted to the host and into the Pod.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: mypod
spec:
  containers:
    - name: myfrontend
      image: nginx
      volumeMounts:
      - mountPath: "/var/www/html"
        name: mypd
  volumes:
    - name: mypd
      persistentVolumeClaim:
        claimName: myclaim
```

### A Note on Namespaces

PersistentVolumes binds are exclusive, and since PersistentVolumeClaims are namespaced objects, mounting claims with "Many" modes (`ROX`, `RWX`) is only possible within one namespace.

## Raw Block Volume Support

{{< feature-state for_k8s_version="v1.18" state="stable" >}}

The following volume plugins support raw block volumes, including dynamic provisioning where
applicable:

* AWSElasticBlockStore
* AzureDisk
* CSI
* FC (Fibre Channel)
* GCEPersistentDisk
* iSCSI
* Local volume
* OpenStack Cinder
* RBD (Ceph Block Device)
* VsphereVolume

### PersistentVolume using a Raw Block Volume {#persistent-volume-using-a-raw-block-volume}

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: block-pv
spec:
  capacity:
    storage: 10Gi
  accessModes:
    - ReadWriteOnce
  volumeMode: Block
  persistentVolumeReclaimPolicy: Retain
  fc:
    targetWWNs: ["50060e801049cfd1"]
    lun: 0
    readOnly: false
```
### PersistentVolumeClaim requesting a Raw Block Volume {#persistent-volume-claim-requesting-a-raw-block-volume}

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: block-pvc
spec:
  accessModes:
    - ReadWriteOnce
  volumeMode: Block
  resources:
    requests:
      storage: 10Gi
```

### Pod specification adding Raw Block Device path in container

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pod-with-block-volume
spec:
  containers:
    - name: fc-container
      image: fedora:26
      command: ["/bin/sh", "-c"]
      args: [ "tail -f /dev/null" ]
      volumeDevices:
        - name: data
          devicePath: /dev/xvda
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName: block-pvc
```

{{< note >}}
When adding a raw block device for a Pod, you specify the device path in the container instead of a mount path.
{{< /note >}}

### Binding Block Volumes

If a user requests a raw block volume by indicating this using the `volumeMode` field in the PersistentVolumeClaim spec, the binding rules differ slightly from previous releases that didn't consider this mode as part of the spec.
Listed is a table of possible combinations the user and admin might specify for requesting a raw block device. The table indicates if the volume will be bound or not given the combinations:
Volume binding matrix for statically provisioned volumes:

| PV volumeMode | PVC volumeMode  | Result           |
| --------------|:---------------:| ----------------:|
|   unspecified | unspecified     | BIND             |
|   unspecified | Block           | NO BIND          |
|   unspecified | Filesystem      | BIND             |
|   Block       | unspecified     | NO BIND          |
|   Block       | Block           | BIND             |
|   Block       | Filesystem      | NO BIND          |
|   Filesystem  | Filesystem      | BIND             |
|   Filesystem  | Block           | NO BIND          |
|   Filesystem  | unspecified     | BIND             |

{{< note >}}
Only statically provisioned volumes are supported for alpha release. Administrators should take care to consider these values when working with raw block devices.
{{< /note >}}

## Volume Snapshot and Restore Volume from Snapshot Support

{{< feature-state for_k8s_version="v1.20" state="stable" >}}

Volume snapshots only support the out-of-tree CSI volume plugins. For details, see [Volume Snapshots](/docs/concepts/storage/volume-snapshots/).
In-tree volume plugins are deprecated. You can read about the deprecated volume plugins in the [Volume Plugin FAQ](https://github.com/kubernetes/community/blob/master/sig-storage/volume-plugin-faq.md).

### Create a PersistentVolumeClaim from a Volume Snapshot {#create-persistent-volume-claim-from-volume-snapshot}

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: restore-pvc
spec:
  storageClassName: csi-hostpath-sc
  dataSource:
    name: new-snapshot-test
    kind: VolumeSnapshot
    apiGroup: snapshot.storage.k8s.io
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

## Volume Cloning

[Volume Cloning](/docs/concepts/storage/volume-pvc-datasource/) only available for CSI volume plugins.

### Create PersistentVolumeClaim from an existing PVC {#create-persistent-volume-claim-from-an-existing-pvc}

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: cloned-pvc
spec:
  storageClassName: my-csi-plugin
  dataSource:
    name: existing-src-pvc-name
    kind: PersistentVolumeClaim
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

## Writing Portable Configuration

If you're writing configuration templates or examples that run on a wide range of clusters
and need persistent storage, it is recommended that you use the following pattern:

- Include PersistentVolumeClaim objects in your bundle of config (alongside
  Deployments, ConfigMaps, etc).
- Do not include PersistentVolume objects in the config, since the user instantiating
  the config may not have permission to create PersistentVolumes.
- Give the user the option of providing a storage class name when instantiating
  the template.
  - If the user provides a storage class name, put that value into the
    `persistentVolumeClaim.storageClassName` field.
    This will cause the PVC to match the right storage
    class if the cluster has StorageClasses enabled by the admin.
  - If the user does not provide a storage class name, leave the
    `persistentVolumeClaim.storageClassName` field as nil. This will cause a
    PV to be automatically provisioned for the user with the default StorageClass
    in the cluster. Many cluster environments have a default StorageClass installed,
    or administrators can create their own default StorageClass.
- In your tooling, watch for PVCs that are not getting bound after some time
  and surface this to the user, as this may indicate that the cluster has no
  dynamic storage support (in which case the user should create a matching PV)
  or the cluster has no storage system (in which case the user cannot deploy
  config requiring PVCs).

  ## {{% heading "whatsnext" %}}


* Learn more about [Creating a PersistentVolume](/docs/tasks/configure-pod-container/configure-persistent-volume-storage/#create-a-persistentvolume).
* Learn more about [Creating a PersistentVolumeClaim](/docs/tasks/configure-pod-container/configure-persistent-volume-storage/#create-a-persistentvolumeclaim).
* Read the [Persistent Storage design document](https://git.k8s.io/community/contributors/design-proposals/storage/persistent-storage.md).

### Reference

* [PersistentVolume](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#persistentvolume-v1-core)
* [PersistentVolumeSpec](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#persistentvolumespec-v1-core)
* [PersistentVolumeClaim](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#persistentvolumeclaim-v1-core)
* [PersistentVolumeClaimSpec](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#persistentvolumeclaimspec-v1-core)

````

## Item 83e45cee52

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
reviewers:
- sig-cluster-lifecycle
title: Certificate Management with kubeadm
content_type: task
weight: 10
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.15" state="stable" >}}

Client certificates generated by [kubeadm](/docs/reference/setup-tools/kubeadm/) expire after 1 year. This page explains how to manage certificate renewals with kubeadm.

## {{% heading "prerequisites" %}}


You should be familiar with [PKI certificates and requirements in Kubernetes](/docs/setup/best-practices/certificates/).

<!-- steps -->

## Using custom certificates {#custom-certificates}

By default, kubeadm generates all the certificates needed for a cluster to run.
You can override this behavior by providing your own certificates.

To do so, you must place them in whatever directory is specified by the
`--pki-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
By default this is `/etc/kubernetes/pki`.

Starting with Kubernetes v1.21, the `--pki-dir` flag replaces `--cert-dir`;
`--cert-dir` is no longer supported.

If a given certificate and private key pair exists before running `kubeadm init`,
kubeadm does not overwrite them. This means you can, for example, copy an existing
CA into `/etc/kubernetes/pki/ca.crt` and `/etc/kubernetes/pki/ca.key`,
and kubeadm will use this CA for signing the rest of the certificates.

## External CA mode {#external-ca-mode}

It is also possible to provide just the `ca.crt` file and not the
`ca.key` file (this is only available for the root CA file, not other cert pairs).
If all other certificates and kubeconfig files are in place, kubeadm recognizes
this condition and activates the "External CA" mode. kubeadm will proceed without the
CA key on disk.

Instead, run the controller-manager standalone with `--controllers=csrsigner` and
point to the CA certificate and key.

[PKI certificates and requirements](/docs/setup/best-practices/certificates/) includes guidance on
setting up a cluster to use an external CA.

## Check certificate expiration

You can use the `check-expiration` subcommand to check when certificates expire:

```
kubeadm certs check-expiration
```

The output is similar to this:

```
CERTIFICATE                EXPIRES                  RESIDUAL TIME   CERTIFICATE AUTHORITY   EXTERNALLY MANAGED
admin.conf                 Dec 30, 2020 23:36 UTC   364d                                    no
apiserver                  Dec 30, 2020 23:36 UTC   364d            ca                      no
apiserver-etcd-client      Dec 30, 2020 23:36 UTC   364d            etcd-ca                 no
apiserver-kubelet-client   Dec 30, 2020 23:36 UTC   364d            ca                      no
controller-manager.conf    Dec 30, 2020 23:36 UTC   364d                                    no
etcd-healthcheck-client    Dec 30, 2020 23:36 UTC   364d            etcd-ca                 no
etcd-peer                  Dec 30, 2020 23:36 UTC   364d            etcd-ca                 no
etcd-server                Dec 30, 2020 23:36 UTC   364d            etcd-ca                 no
front-proxy-client         Dec 30, 2020 23:36 UTC   364d            front-proxy-ca          no
scheduler.conf             Dec 30, 2020 23:36 UTC   364d                                    no

CERTIFICATE AUTHORITY   EXPIRES                  RESIDUAL TIME   EXTERNALLY MANAGED
ca                      Dec 28, 2029 23:36 UTC   9y              no
etcd-ca                 Dec 28, 2029 23:36 UTC   9y              no
front-proxy-ca          Dec 28, 2029 23:36 UTC   9y              no
```

The command shows expiration/residual time for the client certificates in the `/etc/kubernetes/pki` folder and for the client certificate embedded in the KUBECONFIG files used by kubeadm (`admin.conf`, `controller-manager.conf` and `scheduler.conf`).

Additionally, kubeadm informs the user if the certificate is externally managed; in this case, the user should take care of managing certificate renewal manually/using other tools.

{{< warning >}}
`kubeadm` cannot manage certificates signed by an external CA.
{{< /warning >}}

{{< note >}}
`kubelet.conf` is not included in the list above because kubeadm configures kubelet for automatic certificate renewal.
{{< /note >}}

{{< warning >}}
On nodes created with `kubeadm init`, prior to kubeadm version 1.17, there is a
[bug](https://github.com/kubernetes/kubeadm/issues/1753) where you manually have to modify the contents of `kubelet.conf`. After `kubeadm init` finishes, you should update `kubelet.conf` to point to the
rotated kubelet client certificates, by replacing `client-certificate-data` and `client-key-data` with:

```yaml
client-certificate: /var/lib/kubelet/pki/kubelet-client-current.pem
client-key: /var/lib/kubelet/pki/kubelet-client-current.pem
```
{{< /warning >}}

## Automatic certificate renewal

kubeadm renews all the certificates during control plane [upgrade](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).

This feature is designed for addressing the simplest use cases;
if you don't have specific requirements on certificate renewal and perform Kubernetes version upgrades regularly (less than 1 year in between each upgrade), kubeadm will take care of keeping your cluster up to date and reasonably secure.

{{< note >}}
It is a best practice to upgrade your cluster frequently in order to stay secure.
{{< /note >}}

If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.

{{< warning >}}
Prior to kubeadm version 1.17 there is a [bug](https://github.com/kubernetes/kubeadm/issues/1818)
where the default value for `--certificate-renewal` is `false` for the `kubeadm upgrade node`
command. In that case, you should explicitly set `--certificate-renewal=true`.
{{< /warning >}}

## Manual certificate renewal

You can renew your certificates manually at any time with the `kubeadm certs renew` command.

This command performs the renewal using CA (or front-proxy-CA) certificate and key stored in `/etc/kubernetes/pki`.

{{< warning >}}
If you are running an HA cluster, this command needs to be executed on all the control-plane nodes.
{{< /warning >}}

{{< note >}}
`certs renew` uses the existing certificates as the authoritative source for attributes (Common Name, Organization, SAN, etc.) instead of the kubeadm-config ConfigMap. It is strongly recommended to keep them both in sync.
{{< /note >}}

`kubeadm certs renew` provides the following options:

The Kubernetes certificates normally reach their expiration date after one year.

- `--csr-only` can be used to renew certificates with an external CA by generating certificate signing requests (without actually renewing certificates in place); see next paragraph for more information.

- It's also possible to renew a single certificate instead of all.

## Renew certificates with the Kubernetes certificates API

This section provide more details about how to execute manual certificate renewal using the Kubernetes certificates API.

{{< caution >}}
These are advanced topics for users who need to integrate their organization's certificate infrastructure into a kubeadm-built cluster. If the default kubeadm configuration satisfies your needs, you should let kubeadm manage certificates instead.
{{< /caution >}}

### Set up a signer

The Kubernetes Certificate Authority does not work out of the box.
You can configure an external signer such as [cert-manager](https://docs.cert-manager.io/en/latest/tasks/issuers/setup-ca.html), or you can use the built-in signer.

The built-in signer is part of [`kube-controller-manager`](/docs/reference/command-line-tools-reference/kube-controller-manager/).

To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.

If you're creating a new cluster, you can use a kubeadm [configuration file](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2):

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
controllerManager:
  extraArgs:
    cluster-signing-cert-file: /etc/kubernetes/pki/ca.crt
    cluster-signing-key-file: /etc/kubernetes/pki/ca.key
```

### Create certificate signing requests (CSR)

You can create the certificate signing requests for the Kubernetes certificates API with `kubeadm certs renew --use-api`.

If you set up an external signer such as [cert-manager](https://github.com/jetstack/cert-manager), certificate signing requests (CSRs) are automatically approved.
Otherwise, you must manually approve certificates with the [`kubectl certificate`](/docs/setup/best-practices/certificates/) command.
The following kubeadm command outputs the name of the certificate to approve, then blocks and waits for approval to occur:

```shell
sudo kubeadm certs renew apiserver --use-api &
```
The output is similar to this:
```
[1] 2890
[certs] certificate request "kubeadm-cert-kube-apiserver-ld526" created
```

### Approve certificate signing requests (CSR)

If you set up an external signer, certificate signing requests (CSRs) are automatically approved.

Otherwise, you must manually approve certificates with the [`kubectl certificate`](/docs/setup/best-practices/certificates/) command. e.g.

```shell
kubectl certificate approve kubeadm-cert-kube-apiserver-ld526
```
The output is similar to this:
```shell
certificatesigningrequest.certificates.k8s.io/kubeadm-cert-kube-apiserver-ld526 approved
```

You can view a list of pending certificates with `kubectl get csr`.

## Renew certificates with external CA

This section provide more details about how to execute manual certificate renewal using an external CA.

To better integrate with external CAs, kubeadm can also produce certificate signing requests (CSRs).
A CSR represents a request to a CA for a signed certificate for a client.
In kubeadm terms, any certificate that would normally be signed by an on-disk CA can be produced as a CSR instead. A CA, however, cannot be produced as a CSR.

### Create certificate signing requests (CSR)

You can create certificate signing requests with `kubeadm certs renew --csr-only`.

Both the CSR and the accompanying private key are given in the output.
You can pass in a directory with `--csr-dir` to output the CSRs to the specified location.
If `--csr-dir` is not specified, the default certificate directory (`/etc/kubernetes/pki`) is used.

Certificates can be renewed with `kubeadm certs renew --csr-only`.
As with `kubeadm init`, an output directory can be specified with the `--csr-dir` flag.

A CSR contains a certificate's name, domains, and IPs, but it does not specify usages.
It is the responsibility of the CA to specify [the correct cert usages](/docs/setup/best-practices/certificates/#all-certificates)
when issuing a certificate.

* In `openssl` this is done with the
  [`openssl ca` command](https://superuser.com/questions/738612/openssl-ca-keyusage-extension).
* In `cfssl` you specify
  [usages in the config file](https://github.com/cloudflare/cfssl/blob/master/doc/cmd/cfssl.txt#L170).

After a certificate is signed using your preferred method, the certificate and the private key must be copied to the PKI directory (by default `/etc/kubernetes/pki`).

## Certificate authority (CA) rotation {#certificate-authority-rotation}

Kubeadm does not support rotation or replacement of CA certificates out of the box.

For more information about manual rotation or replacement of CA, see [manual rotation of CA certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/).

````

## Item bc08709ce3

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
title: Joining Nodes to a kubeadm Cluster
content_type: reference
weight: 50
---

<!-- overview -->

This page explains how to add worker nodes and additional control-plane
nodes to a cluster that was created with kubeadm. It covers the credentials
that a joining node needs, the commands to run, and how to check the result.

<!-- body -->

## What a joining node needs

A node that joins a cluster must be able to do two things: find the API
server and trust it, and prove to the API server that it is allowed to join.
kubeadm uses these inputs:

* The address of the API server or of a load balancer in front of it.
* A bootstrap token, which authenticates the node during the first contact.
* The hash of the cluster CA public key, which lets the node verify the server.

## Provide the bootstrap token

The bootstrap token is provided to `kubeadm init` and `kubeadm join` with the
`--bootstrap-token` flag. The same flag is used on both commands, so that you
can choose the value in advance and start all machines at the same time.

On the first control-plane node:

```shell
kubeadm init --bootstrap-token abcdef.0123456789abcdef
```

On each worker node:

```shell
kubeadm join 203.0.113.10:6443 \
  --bootstrap-token abcdef.0123456789abcdef \
  --discovery-token-ca-cert-hash sha256:<hash>
```

If you do not supply a value to `kubeadm init`, it generates a token and
prints a ready-to-use `kubeadm join` command at the end of its output.

## Token requirements

A token has the form of a six character ID, a dot and a sixteen character
secret, using lowercase letters and digits only. A value that does not match
this format is rejected before any change is made to the cluster.

You can create a valid value with:

```shell
kubeadm token generate
```

## Print a join command later

If you did not save the output of `kubeadm init`, create a fresh token and
print the full command from a control-plane node:

```shell
kubeadm token create --print-join-command
```

The command prints the address, the token and the CA hash in one line that
you can copy to the joining machine.

## Join a control-plane node

To add another control-plane node, the joining machine also needs the
certificates that the control plane shares. Provide them through a key that
kubeadm uses to decrypt an uploaded Secret:

```shell
kubeadm init phase upload-certs --upload-certs
```

The command prints a certificate key. Pass it to the join command together
with the control-plane flag:

```shell
kubeadm join 203.0.113.10:6443 \
  --bootstrap-token abcdef.0123456789abcdef \
  --discovery-token-ca-cert-hash sha256:<hash> \
  --control-plane \
  --certificate-key <key>
```

The uploaded certificates are kept for a limited time, so run the join
command soon after you create the key.

## Verify the joined node

From a machine with a working kubeconfig, list the nodes:

```shell
kubectl get nodes
```

A node that has joined appears in the list. Its status becomes `Ready` once
the network plugin is running on it. If the node does not appear, check the
output of `kubeadm join` and the kubelet log on the node.

## Troubleshooting

* An `x509` error means the CA hash or the CA bundle does not match the cluster.
* A message that the token is invalid or has expired means that you should
  create a fresh one on a control-plane node.
* A timeout during discovery usually points to a firewall rule that blocks
  port 6443 between the node and the API server.

## {{% heading "whatsnext" %}}

* See the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) reference.
* Read about [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/).
* Learn about [creating a cluster with kubeadm](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/).

````

## Item f509c0df0c

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-join.md`)

```markdown
You can also call `join` for a control-plane node with `--certificate-key` to copy certificates to this node,
if the `kubeadm init` command was called with `--upload-certs`.
```

### New page

````markdown
---
title: Managing Control-Plane Certificate Distribution with kubeadm
content_type: concept
weight: 45
---

<!-- overview -->

When you build a highly available control plane with kubeadm, the first control-plane
node creates the cluster certificates and the other nodes need copies of them. This page
describes the options kubeadm offers for distributing those certificates and some
operational points to keep in mind.

<!-- body -->

## Two ways to distribute certificates

You can give additional control-plane nodes the shared certificates in one of two ways:

* **Manual copy.** You copy the files from the first node to each new node yourself, for
  example with `scp`, before you run `kubeadm join`.
* **Automatic upload.** You add the flag `--upload-certs` to `kubeadm init`. kubeadm then
  encrypts the certificates and stores them in a Secret in the `kube-system` namespace,
  and `kubeadm join --control-plane` downloads and decrypts them.

The automatic route removes the need for shell access between nodes, which suits
environments where nodes are created by automation.

## The decryption key

The uploaded certificates are encrypted. The key that decrypts them is passed to
`kubeadm init` and `kubeadm join` with the `--certificate-key` flag. If you do not supply
one to `init`, kubeadm generates a key and prints it at the end of the run.

The key is not stored in the cluster. Only the encrypted data is stored there, so a
person who can read the Secret still cannot use the certificates without the key.

## Key format

The value is a 32-byte key written as 64 hexadecimal characters. You can create one
yourself instead of letting kubeadm do it:

```shell
kubeadm certs certificate-key
```

```
f8e7c2a1d9b04e5f3a6c8b7d1e2f4a5b6c7d8e9f0a1b2c3d4e5f60718293a4b5
```

Generating the key ahead of time is useful when your automation needs to know it before
`init` completes, for example to hand it to the systems that will run `join`.

## Handling the key safely

Treat the key as a secret:

* Do not leave it in shell history on shared machines, and do not commit it to a
  repository.
* Pass it to automation through a secret store rather than a plain environment file.
* Prefer a key that you use for one cluster only.

The key is only useful while the encrypted Secret still exists, so the exposure window is
limited.

## Lifetime of the uploaded certificates

The Secret that holds the encrypted certificates has a short lifetime of two hours, after
which it is deleted by the cluster. To distribute the certificates after that, run the
upload phase again:

```shell
kubeadm init phase upload-certs --upload-certs
```

The command prints a key. Pass that key to the `join` command of the next control-plane
node. If you give the phase a key of your own, it uses that one.

## A typical join sequence

On a node that already belongs to the control plane, create a token for the join:

```shell
kubeadm token create --print-join-command
```

Then run the printed command on the joining node, adding the control-plane options:

```shell
kubeadm join 192.0.2.10:6443 --token <token> \
    --discovery-token-ca-cert-hash sha256:<hash> \
    --control-plane --certificate-key <key>
```

## Troubleshooting

If a joining node reports that it cannot download the certificates:

1. Check that the Secret has not expired by listing Secrets in `kube-system`. If it has
   gone, run the upload phase again.
2. Check that the key you pass is the one that belongs to the current upload. Each upload
   can use a different key.
3. Check that the node can reach the API endpoint you passed to `join`.

If decryption fails, kubeadm reports an error. The usual cause is a mistyped or truncated
key, so compare its length with the expected 64 characters.

## Removing the uploaded data early

If you no longer need the uploaded certificates, you do not have to wait for the lifetime
to end. Delete the Secret directly:

```shell
kubectl -n kube-system delete secret kubeadm-certs
```

Doing so means that any control-plane node that has not joined yet will need a fresh upload.

## {{% heading "whatsnext" %}}

* Read the [kubeadm certs](/docs/reference/setup-tools/kubeadm/kubeadm-certs/) reference.
* Read the [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) reference.
* Read [Creating Highly Available clusters with kubeadm](/docs/setup/production-environment/tools/kubeadm/high-availability/).

````

## Item b7056fbfb3

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`](/docs/reference/generated/kubectl/kubectl-commands#delete) with the `--cascade=false` option.
When using the REST API or the `client-go` library, you must set `propagationPolicy` to `Orphan`.
For example:
```

### New page

````markdown
---
title: Delete workloads and control their Pods
content_type: task
weight: 75
---

<!-- overview -->
This page explains how to delete a workload object, such as a StatefulSet or a Deployment,
and how to decide what happens to the Pods that the object manages.

Kubernetes tracks which objects own which Pods through owner references. When you delete
an owner, the {{< glossary_tooltip text="garbage collector" term_id="garbage-collection" >}}
decides what to do with the dependents, based on the deletion mode that you request.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Deletion modes

You can choose between three behaviors when you delete an owner object:

* Background: the owner is removed first, and the dependents are removed afterwards.
* Foreground: the dependents are removed first, and the owner is removed last.
* Orphan: the owner is removed, and the dependents stay in the cluster.

With `kubectl`, the mode is selected with the `--cascade` option of `kubectl delete`.

## Delete a StatefulSet and its Pods

By default, deleting a StatefulSet scales it down to 0 and removes the Pods:

```shell
kubectl delete -f web.yaml
```

## Delete a StatefulSet and keep its Pods

If you want to delete just the StatefulSet and not the Pods, use `--cascade=detach`:

```shell
kubectl delete -f web.yaml --cascade=detach
```

By passing `--cascade=detach` to `kubectl delete`, the Pods managed by the StatefulSet
are left behind even after the StatefulSet object itself is deleted. If the Pods have a
label `app=myapp`, you can delete them as follows:

```shell
kubectl delete pods -l app=myapp
```

## Check what remains

After the delete finishes, list what is left in the namespace:

```shell
kubectl get statefulset,pods,pvc,service
```

Pods that were left behind have no owner. Nothing recreates them if they fail, and they do
not receive rolling updates.

## Persistent Volumes

The PersistentVolumeClaims created from a StatefulSet template are not removed when you
delete the StatefulSet, in either mode. This is by design, because the data is often more
valuable than the Pods. Delete the claims yourself when you do not need the data anymore.

## Headless Services

A StatefulSet usually has a headless Service that provides stable network identity.
The Service is a separate object, so remove it separately:

```shell
kubectl delete service nginx
```

## Safe deletion practices

* Run `kubectl get ... -o yaml` and store the manifest before you delete an object.
* Use `--dry-run=client` to review what a command would do.
* Use labels consistently, so that a label selector reaches exactly the objects you intend.
* Delete in a staging namespace first when you try a mode that you have not used before.

## Troubleshooting

If a delete seems to hang, check for finalizers on the object:

```shell
kubectl get statefulset web -o jsonpath='{.metadata.finalizers}'
```

A foreground delete adds a finalizer that stays until the dependents are gone. If the
dependents cannot terminate, for example because a node is unreachable, the owner stays
in the `Terminating` state.

## {{% heading "whatsnext" %}}

* Learn more about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [garbage collection](/docs/concepts/workloads/controllers/garbage-collection/).
* See how to [scale a StatefulSet](/docs/tasks/run-application/scale-stateful-set/).

````

## Item bb13738654

### Existing text (from `concepts/workloads/controllers/replicaset.md`)

```markdown
As with all other Kubernetes API objects, a ReplicaSet needs the `apiVersion`, `kind`, and `metadata` fields.
For ReplicaSets, the kind is always just ReplicaSet.
In Kubernetes 1.9 the API version `apps/v1` on the ReplicaSet kind is the current version and is enabled by default. The API version `apps/v1beta2` is deprecated.
Refer to the first lines of the `frontend.yaml` example for guidance.
```

### New page

````markdown
---
title: Write Batch Job Manifests
content_type: task
weight: 35
---

<!-- overview -->

This page walks through the structure of a manifest for a Job or a CronJob and shows
how to submit it, inspect it, and troubleshoot it.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

<!-- steps -->

## Required fields

A Kubernetes object config needs only `kind` and `metadata` fields. The API server fills in the
group and version from the endpoint you submit to, so an `apiVersion` line is optional
in a manifest. Even so, many teams include it for readability.

A Job config also needs a `.spec` section, which describes the pod template and the
completion behavior.

## A minimal Job

Save the following as `pi-job.yaml`:

```yaml
kind: Job
metadata:
  name: pi
spec:
  template:
    spec:
      containers:
      - name: pi
        image: perl
        command: ["perl", "-Mbignum=bpi", "-wle", "print bpi(2000)"]
      restartPolicy: Never
  backoffLimit: 4
```

Submit it:

```shell
kubectl apply -f pi-job.yaml
```

Watch the Job until it completes:

```shell
kubectl get job pi --watch
```

## Read the output

Find the pod that the Job created and print its log:

```shell
pods=$(kubectl get pods --selector=job-name=pi --output=jsonpath='{.items[*].metadata.name}')
kubectl logs $pods
```

The log contains the digits of pi that the container computed.

## Choose a completion strategy

The `.spec` section controls how many pods must finish and how many may run at once.

- `completions` sets the number of successful pods required.
- `parallelism` sets the number of pods that run at the same time.
- `backoffLimit` limits retries before the Job is marked as failed.

A Job with neither `completions` nor `parallelism` runs one pod to completion.

## Scheduling with a CronJob

A CronJob wraps a Job template with a schedule in standard cron format. A CronJob config
needs `kind` and `metadata` fields, a `schedule`, and a `jobTemplate`:

```yaml
kind: CronJob
metadata:
  name: hello
spec:
  schedule: "*/1 * * * *"
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: hello
            image: busybox
            command: ["date"]
          restartPolicy: OnFailure
```

The `concurrencyPolicy` field decides what happens when a run starts while the
previous one is still active: `Allow`, `Forbid`, or `Replace`.

## Troubleshoot a Job

If no pods appear, describe the Job and read its events:

```shell
kubectl describe job pi
```

Typical causes are an image that cannot be pulled, a quota that blocks pod creation,
or a pod template with an invalid field. If pods start but fail, read their logs and
check the `backoffLimit`.

## Clean up

Remove the objects when you finish:

```shell
kubectl delete job pi
kubectl delete cronjob hello
```

Deleting a Job also deletes the pods that it created.

## {{% heading "whatsnext" %}}

* Read about [Jobs](/docs/concepts/workloads/controllers/job/).
* Read about [CronJobs](/docs/concepts/workloads/controllers/cron-jobs/).

````

## Item 6214ba18f8

### Existing text (from `reference/access-authn-authz/bootstrap-tokens.md`)

```markdown
Tokens authenticate as the username `system:bootstrap:<token id>` and are members
of the group `system:bootstrappers`. Additional groups may be specified in the
token's Secret.
```

### New page

````markdown
---
title: Authentication Identities in the API Server
content_type: concept
weight: 30
---

<!-- overview -->
Every request that reaches the Kubernetes API server is associated with an
identity, made up of a user name, a list of groups, and optional extra
attributes. This page summarizes the identities that the built-in authenticators
produce, and how you can use them in authorization rules.

<!-- body -->
## Identity attributes

After a request is authenticated, the API server attaches the following
attributes to it:

* **User name** - a string that identifies the end user or workload, such as
  `kube-admin` or `system:serviceaccount:default:build`.
* **UID** - a string that identifies the end user and is intended to be more
  consistent and unique than the user name.
* **Groups** - a set of strings that each indicate the user's membership in a
  named logical collection of users.
* **Extra fields** - a map of strings to lists of strings that holds additional
  information the authorizer may find useful.

The authorization layer reads these values. It does not care which authenticator
produced them.

## Identities by authentication method

Different authentication methods produce different user names and groups.

| Method | User name | Groups |
|--------|-----------|--------|
| Service account token | `system:serviceaccount:<namespace>:<name>` | `system:serviceaccounts`, `system:serviceaccounts:<namespace>` |
| Bootstrap token | `system:bootstrap:<token id>` | `system:bootstrap-users` |
| Client certificate | the certificate's common name | the certificate's organization fields |
| Anonymous request | `system:anonymous` | `system:unauthenticated` |

Requests that are authenticated by any method other than anonymous access are
also placed in the `system:authenticated` group.

## Bootstrap token identities

Bootstrap tokens are bearer tokens that are used while a cluster is being
created or while nodes are joining it. A user that authenticates with a bootstrap
token has the user name `system:bootstrap:<token id>` and belongs to the group
`system:bootstrap-users`. Additional groups can be listed in the token's Secret
through the `auth-extra-groups` field.

You can bind a role to the group in the same way as to any other group:

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: bootstrap-users-read-info
subjects:
- kind: Group
  name: system:bootstrap-users
  apiGroup: rbac.authorization.k8s.io
roleRef:
  kind: ClusterRole
  name: system:public-info-viewer
  apiGroup: rbac.authorization.k8s.io
```

Keep the permissions that you grant to this group small. A bootstrapping client
needs only enough access to join the cluster.

## Service account identities

A service account token authenticates as
`system:serviceaccount:<namespace>:<name>`. The token also places the user in two
groups:

* `system:serviceaccounts`, which contains every service account in the cluster.
* `system:serviceaccounts:<namespace>`, which contains every service account in
  one namespace.

Granting a role to the namespace group is a convenient way to give every workload
in a namespace the same permissions.

## Anonymous requests

When anonymous access is enabled, requests that are not rejected by another
authenticator are treated as anonymous. They get the user name
`system:anonymous` and the group `system:unauthenticated`.

Use the following API server flag to disable anonymous access:

```
--anonymous-auth=false
```

If you disable it, requests without valid credentials receive an HTTP 401
response rather than being evaluated against the authorization rules.

## Inspecting your own identity

You can ask the API server what identity it assigns to your credentials:

```shell
kubectl auth can-i --list
```

To see the full set of attributes, use the `SelfSubjectAccessReview` API or ask
your cluster administrator to enable audit logging, which records the user name
and groups of each request.

## Design guidance

When you write authorization rules that depend on identities, follow these
practices:

* Prefer binding roles to groups instead of individual users. Group-based rules
  are easier to review.
* Do not create user names or groups that begin with `system:`. The prefix is
  reserved for the cluster's own components.
* Review role bindings for the `system:authenticated` and
  `system:unauthenticated` groups carefully, as they match a very large number of
  requests.
* Use audit logs to confirm that each identity only calls the endpoints you
  expect.

## {{% heading "whatsnext" %}}

* Read about [authorization modes](/docs/reference/access-authn-authz/authorization/).
* Learn about [RBAC](/docs/reference/access-authn-authz/rbac/).
* See [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/).

````

## Item f4fe834703

### Existing text (from `tasks/manage-kubernetes-objects/imperative-config.md`)

```markdown
Warning:
Updating objects with the `replace` command drops all
parts of the spec not specified in the configuration file. This
should not be used with objects whose specs are partially managed
by the cluster, such as Services of type `LoadBalancer`, where
the `externalIPs` field is managed independently from the configuration
file. Independently managed fields must be copied to the configuration
file to prevent `replace` from dropping them.
```

### New page

````markdown
---
title: Inspecting Live Objects Before Imperative Changes
content_type: task
weight: 45
---

<!-- overview -->
Before you run an imperative command such as `kubectl replace` against a live object, it helps to see
how the live object differs from your configuration file. This page shows several ways to inspect an
object and its fields, and how to reduce the risk of overwriting data that you did not write yourself.

## {{% heading "prerequisites" %}}

Install [`kubectl`](/docs/tasks/tools/install-kubectl/) and make sure it can reach your cluster.

<!-- steps -->

## Why live objects differ from files

A configuration file contains only the fields that you chose to write. A live object usually contains
more. The API server fills in defaults, controllers record observed state in `status`, and some
fields are written by other components after the object is created. Services of type `LoadBalancer`
are a typical example, because their `externalIPs` field is managed independently from the configuration.

Because of this, a file that you wrote months ago may no longer describe the whole object.

## Compare a file with the live object

Use `kubectl diff` to preview the effect of applying a file. The command prints the differences
without changing anything:

```shell
kubectl diff -f service.yaml
```

Lines that begin with `-` exist only in the live object, and lines that begin with `+` come from your
file. If a field that you did not write shows up as removed, a replace operation would drop it.

## Export the live object

To capture the complete state of an object, write it to a file:

```shell
kubectl get service my-service -o yaml > my-service-live.yaml
```

Edit this export and use it as the source for your next change. Remove read-only metadata such as
`resourceVersion`, `uid` and `creationTimestamp` before you commit the file to version control, because
they are specific to the live copy.

## Read a single field

When you only need one value, ask for it directly with a JSONPath expression:

```shell
kubectl get service my-service -o jsonpath='{.spec.externalIPs}'
```

An empty result means the field has no value on the live object at the moment you ask.

## Update only what you mean to change

If your goal is to change a single field, prefer a targeted command over replacing the whole object.
You can use `kubectl patch` to modify one field and leave the rest of the spec in place:

```shell
kubectl patch service my-service -p '{"spec":{"sessionAffinity":"ClientIP"}}'
```

You can also use `kubectl edit` to change the live object in your editor. The command fetches the full
object, so every field is present when you save.

## Protect against accidental overwrites

* Run `kubectl diff` before every `replace` operation.
* Keep an exported copy of the live object so you can restore it if needed.
* Use `kubectl replace --save-config` only if you intend to switch the object to declarative
  management later.
* Record in your repository which fields are owned by the cluster, so that other people do not copy
  them into configuration files by mistake.

## Check the result

After the change, read the object again and confirm that the fields you care about are intact:

```shell
kubectl get service my-service -o yaml
```

Compare the output with your export. Any field that is missing was dropped by the operation, and you can
restore it by applying the exported file.

## {{% heading "whatsnext" %}}

* [Imperative Management of Kubernetes Objects Using Configuration Files](/docs/tasks/manage-kubernetes-objects/imperative-config/)
* [Managing Kubernetes Objects Using Imperative Commands](/docs/tasks/manage-kubernetes-objects/imperative-command/)
* [Kubernetes Object Management](/docs/concepts/overview/working-with-objects/object-management/)

````

## Item c9fc961352

### Existing text (from `contribute/review/for-approvers.md`)

```markdown
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
```

### New page

```markdown
---
title: Pull Request Workflow in SIG Docs
content_type: concept
weight: 26
---

<!-- overview -->

This page describes the life of a pull request in the Kubernetes documentation
repository, from the first push to the merge. It explains who does what at each stage and
which comments control the process.

<!-- body -->

## Stages of a pull request

A pull request passes through these stages:

1. The author opens the pull request and signs the contributor agreement if required.
2. Automated checks run, including a build of the site preview.
3. A reviewer reads the change and leaves comments.
4. The author addresses the comments by pushing more commits.
5. A reviewer adds the `lgtm` label.
6. An approver adds the `approve` label.
7. The bot merges the pull request when all conditions are met.

## Controlling the process with comments

The bot responds to comments that begin with a slash. These are the main ones:

* `/lgtm` adds the `lgtm` label. Any member of the organization can use it.
* `/approve` adds the `approve` label. Only approvers can use it.
* `/pause` adds the `do-not-merge/pause` label, which prevents the pull request from being
  merged automatically. Anyone can use it.
* `/assign` and `/cc` direct attention to a person.

The `/pause` comment is the way to keep a pull request from merging while a question is
still open. The bot leaves the labels `lgtm` and `approve` in place, but the
`do-not-merge/pause` label stops the merge until it is cancelled.

## Writing good review comments

Clear review comments save time for everyone:

* Point at the exact line and describe the change you propose.
* Separate required changes from optional suggestions. Prefix optional ones with
  `nit:`.
* Explain why a change matters, especially for style rules, so that the author learns
  the reasoning and can apply it next time.
* Keep a polite tone and assume good intent.

## Handling long-running pull requests

Large changes can remain open for weeks. To keep them manageable:

* Split the change into several pull requests when it covers unrelated topics.
* Rebase on the main branch from time to time to avoid conflicts.
* Summarize open points in the description, so that a returning reviewer can see the
  status at a glance.

If a pull request has no activity for a long period, the bot may mark it as stale and
eventually close it. The author can reopen it by commenting `/reopen`.

## Labels you may see

| Label | Meaning |
|---|---|
| `lgtm` | A reviewer is satisfied with the change |
| `approve` | An approver accepts the change |
| `do-not-merge/pause` | The merge is prevented until the label is cancelled |
| `size/XS` to `size/XXL` | The size of the diff |
| `language/en` | The language of the content |

## Working with several reviewers

When more than one person reviews a pull request, agree who takes the lead. The lead
collects feedback, confirms that comments have been addressed, and asks an approver
to take the final look. This avoids duplicated effort and conflicting requests.

## {{% heading "whatsnext" %}}

* Read about [participating in SIG Docs](/docs/contribute/participate/).
* Learn about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).
* Read the [guide for approvers](/docs/contribute/review/for-approvers/).

```

## Item ca590cf86a

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
Please note that using `localhost` or `127.0.0.1` as a `host` is
risky unless you take great care to run this webhook on all hosts
which run an apiserver which might need to make calls to this
webhook. Such installs are likely to be non-portable, i.e., not easy
to turn up in a new cluster.
```

### New page

````markdown
---
title: Verify TLS and Reachability of a Webhook Endpoint
content_type: task
weight: 70
---

<!-- overview -->

Webhook-based extensions such as CRD conversion webhooks and admission webhooks
are called by `kube-apiserver` over HTTPS. When a webhook is configured with a `url`,
a handful of small mistakes account for most failed calls: a certificate that does
not match the name in the URL, a missing CA bundle, or a port that the apiserver
cannot reach. This page shows how to check each of these before you register the
webhook with the cluster.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You also need `openssl` and `curl` on a machine that has the same network view as
your control plane nodes, and a webhook server you can already start.

<!-- steps -->

## Decide how the webhook is addressed

A `url` has the form `scheme://host:port/path`. The `host` should not refer to a service running in the cluster; use
a service reference by specifying the `service` field instead.

Whichever form you pick, the name or address that the apiserver connects to is the
name that the serving certificate has to cover. Keep a note of it, because the
checks below use it.

## Inspect the serving certificate

Print the subject alternative names (SANs) of the certificate your webhook serves:

```shell
openssl x509 -in webhook-server.crt -noout -ext subjectAltName
```

The output lists every DNS name and IP address the certificate is valid for:

```
X509v3 Subject Alternative Name:
    DNS:webhook.example.com, IP Address:10.0.0.12
```

The name used in the webhook configuration must appear in this list. Go's TLS
verification, which the apiserver uses, ignores the common name (CN) field, so a
certificate that only sets a CN will be rejected even when it looks correct.

## Confirm the certificate chains to your CA bundle

The `caBundle` field holds a PEM-encoded CA certificate, base64 encoded when it is
written into a manifest. Verify that the serving certificate is signed by the same
CA you intend to publish:

```shell
openssl verify -CAfile ca.crt webhook-server.crt
```

A result of `webhook-server.crt: OK` means the chain is valid. Then produce the value
for the manifest:

```shell
base64 -w0 ca.crt
```

If you keep the CA in a file next to the manifest, regenerate the encoded value
whenever the CA is rotated. A stale `caBundle` is a common reason for a webhook
that worked for months and then began to fail.

## Test the endpoint with curl

Run the request from a control plane node, or from a machine on the same network,
because that is where the apiserver makes the call:

```shell
curl --cacert ca.crt https://webhook.example.com:8443/convert \
  -H 'Content-Type: application/json' \
  -d '{"apiVersion":"apiextensions.k8s.io/v1","kind":"ConversionReview","request":{}}'
```

Interpret the result as follows:

- A TLS error such as `certificate is valid for ... not ...` means the SAN list does
  not cover the name in the URL.
- A connection timeout points to a firewall rule or a route problem between the
  control plane and the webhook server.
- An HTTP error from the application means the network path and TLS are fine, and
  you should look at the webhook's own logs.

An empty `request` is not a valid review, so expect the application to reject it with
an error of its own. What matters at this stage is that the error comes from your
server and not from the network or TLS layer.

## Set a sensible timeout

Calls to a webhook block the API request that triggered them. Keep the server fast
and set `timeoutSeconds` in the webhook configuration where the API supports it, so a
slow server cannot hold up unrelated requests. A value of a few seconds is a
reasonable starting point; raise it only if the work the webhook does demands it.

## Read the apiserver logs

When a call fails, the apiserver logs the reason. On a control plane node that runs
the apiserver as a static pod, look at the container log:

```shell
kubectl logs -n kube-system kube-apiserver-<node-name> | grep -i webhook
```

Messages that mention `x509`, `connection refused` or `context deadline exceeded`
map directly onto the three failure classes described above.

## Keep the checks in a script

Because the checks are cheap, put the SAN listing, the `openssl verify` command and
the `curl` call in one script and run it whenever you rotate certificates or move
the webhook to a different machine. Running it in CI against a staging cluster
catches problems before they reach production.

## {{% heading "whatsnext" %}}

* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/).
* Read about
  [versions in CustomResourceDefinitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/).

````

## Item d3034cc7b6

### Existing text (from `tasks/administer-cluster/cpu-management-policies.md`)

```markdown
This pod runs in the `Guaranteed` QoS class because `requests` are equal to `limits`.
But the container's resource limit for the CPU resource is a fraction. It runs in
the shared pool.
```

### New page

````markdown
---
title: Resource Classes and Node Protection
content_type: concept
weight: 96
---

<!-- overview -->

Every Pod belongs to a Quality of Service (QoS) class that tells the kubelet how much
protection the Pod deserves when the node runs short of resources. This page summarizes the
classes, how they map to node behavior, and how to write Pod specs that land in the class you want.

<!-- body -->

## The three classes

| Class | Criteria |
|-------|----------|
| `Guaranteed` | Every container specifies CPU and memory requests and limits, and requests are at least half of limits |
| `Burstable` | At least one container has a request or limit, and the Pod does not meet the `Guaranteed` criteria |
| `BestEffort` | No container specifies any request or limit |

A Pod is in the `Guaranteed` class when requests and limits are specified for every container and
requests are at least half of limits. The class is assigned by the API server at creation time and is
stored in `status.qosClass`.

## Example specs

A Pod in the `Guaranteed` class:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: qos-guaranteed
spec:
  containers:
  - name: app
    image: nginx
    resources:
      requests:
        cpu: "1"
        memory: 512Mi
      limits:
        cpu: "2"
        memory: 1Gi
```

A Pod in the `Burstable` class has a request for only one resource, or a request below half
of the limit:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: qos-burstable
spec:
  containers:
  - name: app
    image: nginx
    resources:
      requests:
        memory: 128Mi
      limits:
        memory: 1Gi
```

A Pod in the `BestEffort` class has no resources section at all:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: qos-besteffort
spec:
  containers:
  - name: app
    image: nginx
```

## Why the class matters

The kubelet uses the class in several places:

* **Eviction.** When a node is under pressure, `BestEffort` Pods are evicted first, then
  `Burstable` Pods that exceed their requests. `Guaranteed` Pods are evicted last.
* **OOM handling.** Containers in `Guaranteed` Pods get a low `oom_score_adj`, so the kernel
  prefers other victims when memory runs out.
* **cgroup layout.** The kubelet groups the cgroups of Pods by class, which lets the kernel
  treat each class as a unit.
* **CPU pinning.** With the `static` CPU manager policy, only containers in `Guaranteed` Pods
  that request an integer number of CPUs receive exclusive cores.

## Checking the class

```shell
kubectl get pod qos-guaranteed -o jsonpath='{.status.qosClass}{"\n"}'
```

To list every Pod together with its class:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,NAME:.metadata.name,QOS:.status.qosClass
```

## Practical advice

* Run critical system add-ons and databases as `Guaranteed`, so they are the last to be evicted.
* Use `Burstable` for most application workloads. It allows a Pod to use spare capacity.
* Reserve `BestEffort` for work that can be restarted at any time, such as batch jobs.
* Define requests and limits for every container, including init containers, because a single
  container without them lowers the class of the whole Pod.
* Use a LimitRange in each namespace to give defaults to Pods that omit resources. Defaults
  are applied before the class is computed.

## Troubleshooting

* **Pod is `Burstable` although you expected `Guaranteed`.** Look for a container that lacks a CPU or
  memory request or limit, or one whose request is below half of the limit.
* **Frequent evictions on a node.** Many `Burstable` Pods are using more than they requested.
  Raise the requests, or add capacity.

## {{% heading "whatsnext" %}}

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
* [Configure Out of Resource Handling](/docs/tasks/administer-cluster/out-of-resource/)
* [Control CPU Management Policies on the Node](/docs/tasks/administer-cluster/cpu-management-policies/)

````

## Item 3e7a1e6f6f

### Existing text (from `tasks/tls/manual-rotation-of-ca-certificates.md`)

````markdown
1. Distribute the new CA certificates and private keys
   (ex: `ca.crt`, `ca.key`, `front-proxy-ca.crt`, and `front-proxy-ca.key`)
   to all your control plane nodes in the Kubernetes certificates directory.

1. Update kube-controller-manager's `--root-ca-file` to
   include both old and new CA. Then restart the component.

   Any service account created after this point will get secrets that include both old and new CAs.

   Note:
   The files specified by the kube-controller-manager flags `--client-ca-file` and `--cluster-signing-cert-file`
   cannot be CA bundles. If these flags and `--root-ca-file` point to the same `ca.crt` file which is now a
   bundle (includes both old and new CA) you will face an error. To workaround this problem you can copy the new CA to a separate
   file and make the flags `--client-ca-file` and `--cluster-signing-cert-file` point to the copy. Once `ca.crt` is no longer
   a bundle you can restore the problem flags to point to `ca.crt` and delete the copy.

1. Update all service account tokens to include both old and new CA certificates.

   If any pods are started before new CA is used by API servers, they will get this update and trust both old and new CAs.

   ```shell
   base64_encoded_ca="$(base64 <path to file containing both old and new CAs>)"

   for namespace in $(kubectl get ns --no-headers | awk '{print $1}'); do
       for token in $(kubectl get secrets --namespace "$namespace" --field-selector type=kubernetes.io/service-account-token -o name); do
           kubectl get $token --namespace "$namespace" -o yaml | \
             /bin/sed "s/\(ca.crt:\).*/\1 ${base64_encoded_ca}" | \
             kubectl apply -f -
       done
   done
   ```

1. Restart all pods using in-cluster configs (ex: kube-proxy, coredns, etc) so they can use the updated certificate authority data from *ServiceAccount* secrets.

   * Make sure coredns, kube-proxy and other pods using in-cluster configs are working as expected.

1. Append the both old and new CA to the file against `--client-ca-file` and `--kubelet-certificate-authority` flag in the `kube-apiserver` configuration.

1. Append the both old and new CA to the file against `--client-ca-file` flag in the `kube-scheduler` configuration.

1. Update certificates for user accounts by replacing the content of `client-certificate-data` and `client-key-data` respectively.

   For information about creating certificates for individual user accounts, see
   [Configure certificates for user accounts](/docs/setup/best-practices/certificates/#configure-certificates-for-user-accounts).

   Additionally, update the `certificate-authority-data` section in the kubeconfig files,
   respectively with Base64-encoded old and new certificate authority data

1. Follow below steps in a rolling fashion.

   1. Restart any other *[aggregated api servers](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/)*
      or *webhook handlers* to trust the new CA certificates.

   1. Restart the kubelet by update the file against `clientCAFile` in kubelet configuration and
      `certificate-authority-data` in kubelet.conf to use both the old and new CA on all nodes.

      If your kubelet is not using client certificate rotation update `client-certificate-data` and
      `client-key-data` in kubelet.conf on all nodes along with the kubelet client certificate file
      usually found in `/var/lib/kubelet/pki`.

   1. Restart API servers with the certificates (`apiserver.crt`, `apiserver-kubelet-client.crt` and
      `front-proxy-client.crt`) signed by new CA.
      You can use the existing private keys or new private keys.
      If you changed the private keys then update these in the Kubernetes certificates directory as well.

      Since the pod trusts both old and new CAs, there will be a momentarily disconnection
      after which the pod's kube client will reconnect to the new API server
      that uses the certificate signed by the new CA.

      * Restart Scheduler to use the new CAs.

      * Make sure control plane components logs no TLS errors.

      Note:
      To generate certificates and private keys for your cluster using the `openssl` command line tool, see [Certificates (`openssl`)](/docs/concepts/cluster-administration/certificates/#openssl).
      You can also use [`cfssl`](/docs/concepts/cluster-administration/certificates/#cfssl).

   1. Annotate any Daemonsets and Deployments to trigger pod replacement in a safer rolling fashion.

      Example:

      ```shell
      for namespace in $(kubectl get namespace -o jsonpath='{.items[*].metadata.name}'); do
          for name in $(kubectl get deployments -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch deployment -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
          for name in $(kubectl get daemonset -n $namespace -o jsonpath='{.items[*].metadata.name}'); do
              kubectl patch daemonset -n ${namespace} ${name} -p '{"spec":{"template":{"metadata":{"annotations":{"ca-rotation": "1"}}}}}';
          done
      done
      ```

      Note:
      To limit the number of concurrent disruptions that your application experiences,
      see [configure pod disruption budget](/docs/tasks/run-application/configure-pdb/).

1. If your cluster is using bootstrap tokens to join nodes, update the ConfigMap `cluster-info` in the `kube-public` namespace with new CA.

   ```shell
   base64_encoded_ca="$(base64 /etc/kubernetes/pki/ca.crt)"

   kubectl get cm/cluster-info --namespace kube-public -o yaml | \
       /bin/sed "s/\(certificate-authority-data:\).*/\1 ${base64_encoded_ca}" | \
       kubectl apply -f -
   ```

1. Verify the cluster functionality.

   1. Validate the logs from control plane components, along with the kubelet and the
      kube-proxy are not throwing any tls errors, see
      [looking at the logs](/docs/tasks/debug-application-cluster/debug-cluster/#looking-at-logs).

   1. Validate logs from any aggregated api servers and pods using in-cluster config.

1. Once the cluster functionality is successfully verified:

   1. Update all service account tokens to include new CA certificate only.

      * All pods using an in-cluster kubeconfig will eventually need to be restarted to pick up the new SA secret for the old CA to be completely untrusted.

   1. Restart the control plane components by removing the old CA from the kubeconfig files and the files against `--client-ca-file`, `--root-ca-file` flags resp.

   1. Restart kubelet by removing the old CA from file against the `clientCAFile` flag and kubelet kubeconfig file.
````

### New page

````markdown
---
title: Bootstrap Discovery Objects in a kubeadm Cluster
content_type: concept
weight: 98
---

<!-- overview -->

A kubeadm cluster creates a handful of objects that exist only to let nodes find the
cluster and join it securely. This page lists those objects, explains how they relate and
shows how to check them.

<!-- body -->

## Overview of the objects

During `kubeadm init`, the bootstrap phases create these discovery-related objects:

| Object | Kind | Namespace |
|--------|------|-----------|
| `cluster-info` | ConfigMap | `kube-discovery` |
| `kubeadm:bootstrap-signer-clusterinfo` | Role | `kube-discovery` |
| `kubeadm:bootstrap-signer-clusterinfo` | RoleBinding | `kube-discovery` |
| `bootstrap-token-<id>` | Secret | `kube-system` |

The `cluster-info` ConfigMap lives in the `kube-discovery` namespace. It holds a kubeconfig
with the cluster CA certificate and the API server endpoint, plus one signature per bootstrap token.

## The cluster-info ConfigMap

The ConfigMap has a single data key named `kubeconfig`, and one `jws-kubeconfig-<token-id>`
key for each signing token. The kubeconfig has no credentials. It only tells a joining node where
the API server is and which CA to trust.

Read it with:

```shell
kubectl -n kube-discovery get configmap cluster-info -o yaml
```

## Access for unauthenticated users

The Role and RoleBinding in the `kube-discovery` namespace grant the `get` verb on the
`cluster-info` ConfigMap to the `system:unauthenticated` group. No other object in that
namespace is readable by anonymous clients.

You can check the grant with an impersonated request:

```shell
kubectl auth can-i get configmap/cluster-info \
  -n kube-discovery --as system:anonymous --as-group system:unauthenticated
```

The answer should be `yes`. For any other ConfigMap name, the answer should be `no`.

## Bootstrap token secrets

Each bootstrap token is stored as a Secret of type `bootstrap.kubernetes.io/token` in the
`kube-system` namespace. The Secret name is `bootstrap-token-` followed by the six-character
token ID. The token controller uses these Secrets to authenticate joining nodes and to sign
the `cluster-info` ConfigMap.

List them with:

```shell
kubectl -n kube-system get secrets --field-selector type=bootstrap.kubernetes.io/token
```

## How a node uses the objects

1. The node connects to the API server and requests `cluster-info` from the `kube-discovery`
   namespace without credentials.
2. It checks the signature that matches its token ID, using the token secret.
3. It compares the CA public key hash with the value passed to `--discovery-token-ca-cert-hash`.
4. It uses the endpoint and CA from the kubeconfig to perform a TLS bootstrap.

If the hash check is skipped with `--discovery-token-unsafe-skip-ca-verification`, step 3 provides no protection.
Use that flag only in isolated environments.

## Troubleshooting

* **Discovery times out.** Make sure the API server port is reachable from the joining node.
* **Signature not found.** The token that the node uses may have expired. Create another one
  with `kubeadm token create`.
* **Anonymous read is denied.** Verify that the Role and RoleBinding in `kube-discovery` exist.
* **Hash mismatch.** Recompute the CA hash on the control plane node and run the join command again.

## Backing up the objects

When you export the cluster state for a backup, include the discovery ConfigMap together with
its Role and RoleBinding:

```shell
kubectl -n kube-discovery get configmap,role,rolebinding -o yaml > discovery-backup.yaml
```

The bootstrap token Secrets contain sensitive values, so store them separately and with stricter
permissions than the rest of the backup.

## {{% heading "whatsnext" %}}

* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) to manage bootstrap tokens
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control plane node

````

## Item 1c888dbc57

### Existing text (from `concepts/containers/images.md`)

```markdown
- set the `imagePullPolicy` of the container to `Always`.
- omit the `imagePullPolicy` and use `:latest` as the tag for the image to use.
- omit the `imagePullPolicy` and the tag for the image to use.
- enable the [AlwaysPullImages](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) admission controller.
```

### New page

````markdown
---
title: Container image tags and pull policies
content_type: concept
weight: 16
---

<!-- overview -->
Every container in a Pod refers to an image, and the kubelet must decide whether to fetch that image from a
registry before it starts the container. This page explains the pieces of that decision: the image reference,
the pull policy, and the way the two are chosen.

<!-- body -->
## Image references

An image reference has up to three parts: a registry host, a repository path, and a tag or digest.

* `registry.example/team/app:1.4.2` names a tag.
* `registry.example/team/app@sha256:<digest>` names exact content.
* `app` has no registry and no tag. The runtime fills in its configured defaults for these parts.

Tags are labels that point at an image, and they can be reassigned. For this reason, many teams use specific
version tags, or digests, for anything that runs in production.

## Pull policies

The `imagePullPolicy` field of a container accepts three values:

| Value | Behavior |
|-------|----------|
| `IfNotPresent` | The image is fetched only if it is absent from the node. |
| `Always` | The kubelet checks with the registry on every container start and fetches when the content differs. |
| `Never` | The kubelet does not fetch the image. The container starts only if the image is already on the node. |

## Choosing the default

If `imagePullPolicy` is omitted and the image tag is `:latest` or omitted, `Never` is applied. In that case
the kubelet uses only images that already exist on the node, and a Pod whose image is missing reports the
`ErrImageNeverPull` status.

For other tags, the omitted policy resolves to `IfNotPresent`.

An example of a container that depends on the default:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: default-policy-demo
spec:
  containers:
  - name: app
    image: registry.example/team/app:latest
```

To make the behavior explicit, and to avoid surprises when someone copies the manifest elsewhere, set the field:

```yaml
    imagePullPolicy: IfNotPresent
```

## Preloading images on nodes

When the policy relies on images that are already on the node, you are responsible for placing them there.
Common methods are:

1. Baking the images into the machine image that nodes boot from.
2. Pulling them with the runtime's client tool during node provisioning.
3. Running a DaemonSet that references the images so each node fetches a copy.

Whichever method you choose, verify the result on a node with the runtime's listing command, for example
`crictl images`.

## Private registries

Images from a private registry need credentials. Provide them through `imagePullSecrets` on the Pod or on its
service account:

```yaml
spec:
  imagePullSecrets:
  - name: regcred
```

The Secret must be in the same namespace as the Pod. The credentials are used when the kubelet contacts the
registry.

## Troubleshooting

Check the Events of a Pod with `kubectl describe pod <pod-name>`. Typical reasons include:

* `ErrImagePull` and `ImagePullBackOff`: the registry could not be reached, or the image name is wrong.
* `ErrImageNeverPull`: the policy forbids a fetch and the image is absent from the node.
* `InvalidImageName`: the image reference cannot be parsed.

## {{% heading "whatsnext" %}}

* [Images](/docs/concepts/containers/images/)
* [Container Environment](/docs/concepts/containers/container-environment/)
* [Runtime Class](/docs/concepts/containers/runtime-class/)

````

## Item 4c0c1f924d

### Existing text (from `setup/release/notes.md`)

```markdown
- A bug was fixed in kubelet where exec probe timeouts were not respected. This may result in unexpected behavior since the default timeout (if not specified) is `1s` which may be too small for some exec probes. Ensure that pods relying on this behavior are updated to correctly handle probe timeouts. See [configure probe](https://docs.k8s.io/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/#configure-probes) section of the documentation for more details.

  - This change in behavior may be unexpected for some clusters and can be disabled by turning off the `ExecProbeTimeout` feature gate. This gate will be locked and removed in future releases so that exec probe timeouts are always respected. ([#94115](https://github.com/kubernetes/kubernetes/pull/94115), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Testing]
- RuntimeClass feature graduates to General Availability. Promote `node.k8s.io` API groups from `v1beta1` to `v1`. `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- API priority and fairness graduated to beta. 1.19 servers with APF turned on should not be run in a multi-server cluster with 1.20+ servers. ([#96527](https://github.com/kubernetes/kubernetes/pull/96527), [@adtac](https://github.com/adtac)) [SIG API Machinery and Testing]
- For CSI drivers, kubelet no longer creates the target_path for NodePublishVolume in accordance with the CSI spec. Kubelet also no longer checks if staging and target paths are mounts or corrupted. CSI drivers need to be idempotent and do any necessary mount verification. ([#88759](https://github.com/kubernetes/kubernetes/pull/88759), [@andyzhangx](https://github.com/andyzhangx)) [SIG Storage]
- Kubeadm: http://git.k8s.io/enhancements/keps/sig-cluster-lifecycle/kubeadm/2067-rename-master-label-taint/README.md ([#95382](https://github.com/kubernetes/kubernetes/pull/95382), [@neolit123](https://github.com/neolit123)) [SIG Cluster Lifecycle]
  - The label applied to control-plane nodes "node-role.kubernetes.io/master" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Introduce a new label "node-role.kubernetes.io/control-plane" that will be applied in parallel to "node-role.kubernetes.io/master" until the removal of the "node-role.kubernetes.io/master" label.
  - Make "kubeadm upgrade apply" add the "node-role.kubernetes.io/control-plane" label on existing nodes that only have the "node-role.kubernetes.io/master" label during upgrade.
  - Please adapt your tooling built on top of kubeadm to use the "node-role.kubernetes.io/control-plane" label.
  - The taint applied to control-plane nodes "node-role.kubernetes.io/master:NoSchedule" is now deprecated and will be removed in a future release after a GA deprecation period.
  - Apply toleration for a new, future taint "node-role.kubernetes.io/control-plane:NoSchedule" to the kubeadm CoreDNS / kube-dns managed manifests. Note that this taint is not yet applied to kubeadm control-plane nodes.
  - Please adapt your workloads to tolerate the same future taint preemptively.

- Kubeadm: improve the validation of serviceSubnet and podSubnet.
  ServiceSubnet has to be limited in size, due to implementation details, and the mask can not allocate more than 20 bits.
  PodSubnet validates against the corresponding cluster "--node-cidr-mask-size" of the kube-controller-manager, it fail if the values are not compatible.
  kubeadm no longer sets the node-mask automatically on IPv6 deployments, you must check that your IPv6 service subnet mask is compatible with the default node mask /64 or set it accordenly.
  Previously, for IPv6, if the podSubnet had a mask lower than /112, kubeadm calculated a node-mask to be multiple of eight and splitting the available bits to maximise the number used for nodes. ([#95723](https://github.com/kubernetes/kubernetes/pull/95723), [@aojea](https://github.com/aojea)) [SIG Cluster Lifecycle]
- The deprecated flag --experimental-kustomize is now removed from kubeadm commands. Use --experimental-patches instead, which was introduced in 1.19. Migration infromation available in --help description for --exprimental-patches. ([#94871](https://github.com/kubernetes/kubernetes/pull/94871), [@neolit123](https://github.com/neolit123))
- Windows hyper-v container featuregate is deprecated in 1.20 and will be removed in 1.21 ([#95505](https://github.com/kubernetes/kubernetes/pull/95505), [@wawa0210](https://github.com/wawa0210)) [SIG Node and Windows]
- The kube-apiserver ability to serve on an insecure port, deprecated since v1.10, has been removed. The insecure address flags `--address` and `--insecure-bind-address` have no effect in kube-apiserver and will be removed in v1.24. The insecure port flags `--port` and `--insecure-port` may only be set to 0 and will be removed in v1.24. ([#95856](https://github.com/kubernetes/kubernetes/pull/95856), [@knight42](https://github.com/knight42), [SIG API Machinery, Node, Testing])
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- `TokenRequest` and `TokenRequestProjection` are now GA features. The following flags are required by the API server:
  - `--service-account-issuer`, should be set to a URL identifying the API server that will be stable over the cluster lifetime.
  - `--service-account-key-file`, set to one or more files containing one or more public keys used to verify tokens.
  - `--service-account-signing-key-file`, set to a file containing a private key to use to sign service account tokens. Can be the same file given to `kube-controller-manager` with `--service-account-private-key-file`. ([#95896](https://github.com/kubernetes/kubernetes/pull/95896), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle]
- kubeadm: make the command "kubeadm alpha kubeconfig user" accept a "--config" flag and remove the following flags:
  - apiserver-advertise-address / apiserver-bind-port: use either localAPIEndpoint from InitConfiguration or controlPlaneEndpoint from ClusterConfiguration.
  - cluster-name: use clusterName from ClusterConfiguration
  - cert-dir: use certificatesDir from ClusterConfiguration ([#94879](https://github.com/kubernetes/kubernetes/pull/94879), [@knight42](https://github.com/knight42)) [SIG Cluster Lifecycle]
- Resolves non-deterministic behavior of the garbage collection controller when ownerReferences with incorrect data are encountered. Events with a reason of `OwnerRefInvalidNamespace` are recorded when namespace mismatches between child and owner objects are detected. The [kubectl-check-ownerreferences](https://github.com/kubernetes-sigs/kubectl-check-ownerreferences) tool can be run prior to upgrading to locate existing objects with invalid ownerReferences.
  - A namespaced object with an ownerReference referencing a uid of a namespaced kind which does not exist in the same namespace is now consistently treated as though that owner does not exist, and the child object is deleted.
  - A cluster-scoped object with an ownerReference referencing a uid of a namespaced kind is now consistently treated as though that owner is not resolvable, and the child object is ignored by the garbage collector. ([#92743](https://github.com/kubernetes/kubernetes/pull/92743), [@liggitt](https://github.com/liggitt)) [SIG API Machinery, Apps and Testing]
```

### New page

````markdown
---
title: Managing service account signing keys
content_type: concept
weight: 55
---

<!-- overview -->
Service account tokens are signed credentials. This page describes practical considerations for the keys
involved in signing and verifying them, and complements
[Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/).

<!-- body -->
## Key roles in the control plane

Two components handle service account keys, and each needs a different half of the key pair:

| Component | Flag | Key material |
|-----------|------|--------------|
| `kube-controller-manager` | `--service-account-private-key-file` | Private key, used to sign tokens |
| `kube-apiserver` | `--service-account-key-file` | Public key, used to verify tokens |

The `--service-account-key-file` flag of the API server may be given more than once. Each occurrence
adds another public key that the API server accepts when it verifies a token. This is the basis for key
rotation without downtime.

## Key format and generation

The files are PEM-encoded. An RSA key of at least 2048 bits is a reasonable choice. You can generate a pair
with `openssl`:

```shell
openssl genrsa -out sa.key 2048
openssl rsa -in sa.key -pubout -out sa.pub
```

kubeadm generates this pair for you and stores it as `sa.key` and `sa.pub` in `/etc/kubernetes/pki`.
When you build a cluster by hand, keep the private key readable only by the account that runs
`kube-controller-manager`.

```shell
chmod 600 sa.key
```

## Rotating the key pair

Rotating the signing key without invalidating tokens that are already in use takes several steps:

1. Generate a second key pair.
2. Give the API server the public keys of both pairs by repeating `--service-account-key-file`, and
   restart every API server instance.
3. Give `kube-controller-manager` the private key of the second pair through
   `--service-account-private-key-file`, and restart it.
4. Wait until all workloads have been issued tokens signed with the second key.
5. Remove the public key of the first pair from the API server flags, and restart the API servers again.

Tokens signed with the first key keep working throughout steps 2 to 4, because the API server still holds
the corresponding public key. If you skip step 2 and replace the key in one move, every token that was signed
with the first key is rejected with an authentication error.

## Highly available control planes

In a cluster with several control-plane nodes, every `kube-controller-manager` instance must use the same
private key, even though only the elected leader signs tokens at any given moment. If the instances use
different keys, a leader change causes tokens to be signed with a key that the API servers may not trust.

Distribute the key file to all control-plane nodes before you start the components, and distribute the
public key to every API server.

## Diagnosing token problems

Typical symptoms and their usual causes:

* `Unauthorized` responses for Pods that previously worked: the public key held by the API server does not
  match the private key used for signing.
* Secrets of type `kubernetes.io/service-account-token` that stay empty: the token controller has no private
  key, so it cannot populate the `token` field.
* Failures that affect only some API server instances: the public key file differs between control-plane nodes.

To inspect a token, decode the payload section of the JWT and check the `iss` and `sub` claims. Do this on
a trusted workstation, because a token is a credential.

```shell
kubectl get secret <secret-name> -o jsonpath='{.data.token}' | base64 -d | cut -d. -f2
```

## {{% heading "whatsnext" %}}

* [Managing Service Accounts](/docs/reference/access-authn-authz/service-accounts-admin/)
* [Authenticating](/docs/reference/access-authn-authz/authentication/)
* [Configure Service Accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/)

````

## Item 1d1031d7f1

### Existing text (from `reference/access-authn-authz/admission-controllers.md`)

```markdown
* **Prevents** kubelets from adding/removing/updating labels with a `node-restriction.kubernetes.io/` prefix.
This label prefix is reserved for administrators to label their `Node` objects for workload isolation purposes,
and kubelets will not be allowed to modify labels with that prefix.
* **Allows** kubelets to add/remove/update these labels and label prefixes:
  * `kubernetes.io/hostname`
  * `kubernetes.io/arch`
  * `kubernetes.io/os`
  * `beta.kubernetes.io/instance-type`
  * `node.kubernetes.io/instance-type`
  * `failure-domain.beta.kubernetes.io/region` (deprecated)
  * `failure-domain.beta.kubernetes.io/zone` (deprecated)
  * `topology.kubernetes.io/region`
  * `topology.kubernetes.io/zone`
  * `kubelet.kubernetes.io/`-prefixed labels
  * `node.kubernetes.io/`-prefixed labels
```

### New page

````markdown
---
title: Node Location Labels for Placement
content_type: concept
weight: 65
---

<!-- overview -->
Kubernetes components and tools read a number of labels from nodes to decide where
to place workloads and how to route traffic. This page lists the labels that
describe the location of a node, and explains how the networking features of the
cluster use them.

<!-- body -->
## Location labels

A node can carry labels that describe where it runs. The following labels are
read by the scheduler and by the networking components:

* `kubernetes.io/hostname` - the name of the node.
* `topology.kubernetes.io/zone` - the zone in which the node runs.
* `topology.kubernetes.io/area` - the region in which the node runs.

The area label groups several zones. All the zones that share the same
`topology.kubernetes.io/area` value belong to the same geographic region, such as
a cloud provider's data center group.

Cloud providers set these labels automatically when they register a node. On
bare-metal clusters, you assign them yourself:

```shell
kubectl label node worker-1 topology.kubernetes.io/zone=rack-a
kubectl label node worker-1 topology.kubernetes.io/area=dc-east
```

## Viewing the labels

List the labels as columns to see how your nodes are distributed:

```shell
kubectl get nodes -L topology.kubernetes.io/zone -L topology.kubernetes.io/area
```

Nodes that report an empty value will not match any rule that depends on the
missing label.

## Using the labels in Service routing

The `topologyKeys` field of a Service lists the labels that the cluster uses to
pick endpoints for a client. Each entry is tried in order, and the first entry that
has available backends is used.

A Service that prefers endpoints on the same node, then the same zone, then the
same region, and finally any endpoint, is written as follows:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: my-app
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
  topologyKeys:
    - "kubernetes.io/hostname"
    - "topology.kubernetes.io/zone"
    - "topology.kubernetes.io/area"
    - "*"
```

The catch-all entry `"*"` must be the last entry in the list. If you omit it and no
endpoint matches, the Service has no backend for that client and connections fail.

## Using the labels in EndpointSlices

EndpointSlices record the location of each endpoint. The topology map of an
endpoint can include the following keys:

* `kubernetes.io/hostname` - the node on which the endpoint runs.
* `topology.kubernetes.io/zone` - the zone of the endpoint.
* `topology.kubernetes.io/area` - the region of the endpoint.

The EndpointSlice controller copies these values from the node that hosts each
Pod. Consumers such as kube-proxy can then filter endpoints by location.

## Using the labels in scheduling

The scheduler can use the same labels for placement decisions. For example, a Pod
topology spread constraint can use the zone label to distribute replicas evenly:

```yaml
topologySpreadConstraints:
- maxSkew: 1
  topologyKey: topology.kubernetes.io/zone
  whenUnsatisfiable: DoNotSchedule
  labelSelector:
    matchLabels:
      app: my-app
```

You can also spread by region with the area label as the `topologyKey`, when the
workload needs to survive the loss of a whole region.

## Rules for label values

Label values follow the usual Kubernetes syntax. A value must be 63 characters or
fewer, begin and end with an alphanumeric character, and may contain dashes,
underscores and dots in between.

Keep these practices in mind:

* Use the same naming scheme across all nodes. A typo creates a separate zone or
  region that no other node shares.
* Do not reuse one value for both a zone and an area.
* Apply the labels at node registration time so that workloads are never
  scheduled onto an unlabeled node.

## Troubleshooting

If traffic is not routed as you expect, check each layer in turn:

1. Confirm that every node has the zone and area labels.
2. Confirm that the Pods of the Service run on labeled nodes.
3. Inspect the EndpointSlices of the Service and read the topology of each
   endpoint.
4. Review the `topologyKeys` list for typos, and verify that the catch-all entry is
   last.

## {{% heading "whatsnext" %}}

* Read about [Service topology](/docs/concepts/services-networking/service-topology/).
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* See [Pod topology spread constraints](/docs/concepts/workloads/pods/pod-topology-spread-constraints/).

````

## Item 18ca48ddd7

### Existing text (from `tasks/run-application/force-delete-stateful-set-pod.md`)

```markdown
For the above to lead to graceful termination, the Pod **must not** specify a
`pod.Spec.TerminationGracePeriodSeconds` of 0. The practice of setting a
`pod.Spec.TerminationGracePeriodSeconds` of 0 seconds is unsafe and strongly discouraged
for StatefulSet Pods. Graceful deletion is safe and will ensure that the Pod
[shuts down gracefully](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
before the kubelet deletes the name from the apiserver.
```

### New page

````markdown
---
title: Safe Shutdown of Stateful Workloads
content_type: task
weight: 56
---

<!-- overview -->
This page describes practices for stopping stateful Pods without losing data or
splitting a cluster, and the settings that control how long a Pod has to stop.

## {{% heading "prerequisites" %}}

You need a running StatefulSet and `kubectl` access to the cluster.

<!-- steps -->

## Why shutdown matters

A stateful application often holds data in memory that must be written out, or
holds a role such as primary or leader that must be passed on. A process that is
killed too early can corrupt data or leave other replicas waiting for a leader
that is gone.

## The grace period

Every Pod has a termination grace period. It is the time between the moment the
kubelet asks containers to stop and the moment it forces them. The setting is
`pod.Spec.TerminationGracePeriodSeconds`, and the default is 30 seconds.

A StatefulSet should not specify a `pod.Spec.TerminationGracePeriodSeconds` of
less than 30. Values below this give the application too little time to finish
writes and hand over its role. Choose a larger value if the application needs it:

```yaml
spec:
  template:
    spec:
      terminationGracePeriodSeconds: 90
```

## Using preStop hooks

A `preStop` hook runs before the stop signal is sent. Use it to tell the
application to drain connections or to step down:

```yaml
lifecycle:
  preStop:
    exec:
      command: ["/bin/sh", "-c", "app-admin drain"]
```

The hook runs inside the grace period, so size the period to cover both the hook
and the time the process needs after the signal.

## Handling signals

The container process receives `SIGTERM` first. Make sure the main process is the
one that handles it. When a shell script is the entrypoint, start the real
program with `exec`, so the signal reaches it:

```shell
#!/bin/sh
exec /usr/local/bin/app --config /etc/app/app.conf
```

## Deleting a single Pod

To remove one replica for maintenance, delete the Pod and let the controller
re-create it:

```shell
kubectl delete pod web-2
```

Check progress with:

```shell
kubectl get pod web-2 -w
```

The Pod shows `Terminating` until the process exits. The controller creates the
replacement with the same name and the same persistent volume claim.

## Draining a node

When you drain a node, each Pod on it is evicted in turn and receives the full
grace period. Combine a drain with a PodDisruptionBudget, so that the number of
unavailable replicas stays within what the application can tolerate:

```yaml
apiVersion: policy/v1beta1
kind: PodDisruptionBudget
metadata:
  name: web-pdb
spec:
  maxUnavailable: 1
  selector:
    matchLabels:
      app: web
```

## Checking the result

After a Pod stops, confirm that the application shut down cleanly by reading its
logs from the previous container instance:

```shell
kubectl logs web-2 --previous
```

Look for the application's own shutdown messages. If they are missing, the process
was probably killed before it could finish, and the grace period should be
reviewed.

## Troubleshooting

* A Pod stuck in `Terminating` often runs on a node that is not reporting. Check
  the node status first.
* Hooks with no timeout can consume the whole grace period. Add a timeout inside
  the hook command.
* Repeated forced kills point to a grace period that is too small for the
  application.

## {{% heading "whatsnext" %}}

* Read about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Read about [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/).

````

## Item fc470ad0e5

### Existing text (from `tasks/debug-application-cluster/debug-application.md`)

```markdown
* **You don't have enough resources**: You may have exhausted the supply of CPU or Memory in your cluster, in this case
you need to delete Pods, adjust resource requests, or add new nodes to your cluster. See
[Compute Resources document](/docs/concepts/configuration/manage-resources-containers/) for more information.

* **You are using `hostPort`**: When you bind a Pod to a `hostPort` there are a limited number of places that pod can be
scheduled. In most cases, `hostPort` is unnecessary, try using a Service object to expose your Pod. If you do require
`hostPort` then you can only schedule as many Pods as there are nodes in your Kubernetes cluster.
```

### New page

````markdown
---
reviewers:
- bprashanth
title: Debug Pods and ReplicationControllers
content_type: task
---

<!-- overview -->

This page shows how to debug Pods and ReplicationControllers.

## {{% heading "prerequisites" %}}


{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

* You should be familiar with the basics of
  {{< glossary_tooltip text="Pods" term_id="pod" >}} and with 
  Pods' [lifecycles](/docs/concepts/workloads/pods/pod-lifecycle/).

<!-- steps -->

## Debugging Pods

The first step in debugging a pod is taking a look at it. Check the current
state of the pod and recent events with the following command:

```shell
kubectl describe pods ${POD_NAME}
```

Look at the state of the containers in the pod. Are they all `Running`?  Have
there been recent restarts?

Continue debugging depending on the state of the pods.

### My pod stays pending

If a pod is stuck in `Pending` it means that it can not be scheduled onto a
node. Generally this is because there are insufficient resources of one type or
another that prevent scheduling. Look at the output of the `kubectl describe
...` command above. There should be messages from the scheduler about why it
can not schedule your pod. Reasons include:

#### Insufficient resources

You may have exhausted the supply of CPU or Memory in your cluster. In this
case you can try several things:

* Add more nodes to the cluster.

* [Terminate unneeded pods](/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination)
  to make room for pending pods.

* Check that the pod is not larger than your nodes. For example, if all
  nodes have a capacity of `cpu:1`, then a pod with a request of `cpu: 1.1`
  will never be scheduled.

    You can check node capacities with the `kubectl get nodes -o <format>`
    command. Here are some example command lines that extract just the necessary
    information:

    ```shell
    kubectl get nodes -o yaml | egrep '\sname:|cpu:|memory:'
    kubectl get nodes -o json | jq '.items[] | {name: .metadata.name, cap: .status.capacity}'
    ```

  The [resource quota](/docs/concepts/policy/resource-quotas/)
  feature can be configured to limit the total amount of
  resources that can be consumed. If used in conjunction with namespaces, it can
  prevent one team from hogging all the resources.

#### Using hostPort

Starting with Kubernetes v1.21, binding a pod to a `hostPort` does not restrict
where the pod can be scheduled: the kubelet remaps conflicting host ports, so
several pods that request the same `hostPort` can run on one node. The earlier
behavior, in which a `hostPort` limited the number of places the pod could be
scheduled, no longer applies. In most cases, `hostPort` is still unnecessary; try
using a service object to expose your pod.

### My pod stays waiting

If a pod is stuck in the `Waiting` state, then it has been scheduled to a
worker node, but it can't run on that machine. Again, the information from
`kubectl describe ...` should be informative. The most common cause of
`Waiting` pods is a failure to pull the image. There are three things to check:

* Make sure that you have the name of the image correct.
* Have you pushed the image to the repository?
* Run a manual `docker pull <image>` on your machine to see if the image can be
  pulled.

### My pod is crashing or otherwise unhealthy

Once your pod has been scheduled, the methods described in [Debug Running Pods](
/docs/tasks/debug-application-cluster/debug-running-pod/) are available for debugging.


## Debugging ReplicationControllers

ReplicationControllers are fairly straightforward. They can either create pods
or they can't. If they can't create pods, then please refer to the
[instructions above](#debugging-pods) to debug your pods.

You can also use `kubectl describe rc ${CONTROLLER_NAME}` to inspect events
related to the replication controller.



````

## Item d5b0bfc66e

### Existing text (from `concepts/policy/pid-limiting.md`)

```markdown
Kubernetes allows you to reserve a number of process IDs for the system use. To
configure the reservation, use the parameter `pid=<number>` in the
`--system-reserved` and `--kube-reserved` command line options to the kubelet.
The value you specified declares that the specified number of process IDs will
be reserved for the system as a whole and for Kubernetes system daemons
respectively.
```

### New page

````markdown
---
title: Reserving Node Resources for Daemons
content_type: concept
weight: 65
---

<!-- overview -->

This page explains how to keep part of a Node's capacity away from Pods so that
operating system daemons and Kubernetes daemons always have room to run. It also
describes how the reservation relates to what the scheduler sees.

<!-- body -->

## Why reserve resources

Pods can consume all the CPU and memory of a Node unless something holds a share
back. When that happens, system daemons compete with workloads, and the Node can
become unresponsive. A reservation protects the daemons by lowering the amount of
allocatable resources that the Node reports.

## How the kubelet reserves resources

The kubelet reserves resources for system daemons through the `--reserved-resources`
option. You give the option a list of resource names and quantities, for example:

```shell
kubelet --reserved-resources=cpu=500m,memory=1Gi,ephemeral-storage=1Gi,pid=1000
```

The same setting is available in the kubelet configuration file:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
reservedResources:
  cpu: 500m
  memory: 1Gi
  ephemeral-storage: 1Gi
  pid: "1000"
```

The reserved quantities cover both operating system daemons, such as `sshd`, and
Kubernetes daemons, such as the kubelet and the container runtime. There is a single
option for both groups, so you add the two budgets together when you choose the values.

## What the scheduler sees

A Node reports `capacity` and `allocatable` in its status. The scheduler places Pods
against `allocatable` only. The kubelet computes that value as:

```
allocatable = capacity - reserved-resources - eviction-threshold
```

You can compare the two values on a running Node:

```shell
kubectl get node my-node -o jsonpath='{.status.capacity}{"\n"}{.status.allocatable}{"\n"}'
```

## Sizing the reservation

A common approach is to scale the reservation with the size of the Node. The following
table shows a reasonable baseline for memory:

| Node memory | Reserved memory |
|-------------|-----------------|
| 4Gi | 1Gi |
| 8Gi | 1.8Gi |
| 16Gi | 2.6Gi |
| 64Gi | 5.6Gi |

For CPU, reserve a larger share of the first cores and a smaller share of the
remaining ones. Measure the real usage of the daemons on a representative Node and
adjust from there.

## Eviction thresholds

Hard eviction thresholds are subtracted from allocatable memory in addition to the
reservation. With a hard threshold of `memory.available<500Mi`, the scheduler sees
500Mi less memory than the machine reports, on top of the reserved amount.

## Enforcing the reservation

By default the reservation only lowers the reported allocatable value. To make the
kubelet constrain the daemons with cgroups, name the cgroup and list the reservation
in `enforceNodeAllocatable`:

```yaml
enforceNodeAllocatable:
- pods
- reserved-resources
reservedResourcesCgroup: /system.slice
```

Create the cgroup before you start the kubelet. The kubelet does not create it, and it
fails to start when the cgroup is missing.

## Practical guidance

* Keep reservations identical on Nodes of the same size.
* Restart the kubelet after you change them.
* Watch daemon usage for a while before you enforce limits through cgroups.
* Leave some headroom for the container runtime on Nodes that run many Pods.

## {{% heading "whatsnext" %}}

* Read [Reserve Compute Resources for System Daemons](/docs/tasks/administer-cluster/reserve-compute-resources/)
* Read [Process ID Limits And Reservations](/docs/concepts/policy/pid-limiting/)

````

## Item 668c5a7cdc

### Existing text (from `tasks/administer-cluster/dns-debugging-resolution.md`)

```markdown
Linux's libc (a.k.a. glibc) has a limit for the DNS `nameserver` records to 3 by default. What's more, for the glibc versions which are older than glibc-2.17-222 ([the new versions update see this issue](https://access.redhat.com/solutions/58028)), the allowed number of DNS `search` records has been limited to 6 ([see this bug from 2005](https://bugzilla.redhat.com/show_bug.cgi?id=168253)). Kubernetes needs to consume 1 `nameserver` record and 3 `search` records. This means that if a local installation already uses 3 `nameserver`s or uses more than 3 `search`es while your glibc version is in the affected list, some of those settings will be lost. To work around the DNS `nameserver` records limit, the node can run `dnsmasq`, which will provide more `nameserver` entries. You can also use kubelet's `--resolv-conf` flag. To fix the DNS `search` records limit, consider upgrading your linux distribution or upgrading to an unaffected version of glibc.
```

### New page

````markdown
---
title: Configuring Node-Level DNS for Pods
content_type: task
weight: 26
---

<!-- overview -->
Pods receive their DNS settings from the kubelet, the Pod's `dnsPolicy` and a resolver file on the node. This page describes the kubelet options that control these settings and explains how to check that a node is configured as intended.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}

You need a cluster with a DNS add-on such as CoreDNS, and shell access to at least one node.

<!-- steps -->
## How the resolver file is built

When the kubelet starts a Pod, it writes an `/etc/resolv.conf` file into the Pod. The content depends on the Pod's `dnsPolicy`:

- `ClusterFirst`: names inside the cluster domain are sent to the cluster DNS service, and other names are sent to the upstream resolvers of the node.
- `Default`: the Pod inherits the resolver configuration of the node.
- `ClusterFirstWithHostNet`: the same as `ClusterFirst`, for Pods that use the host network.
- `None`: the Pod provides all settings through `dnsConfig`.

The upstream resolvers come from a file on the node. The kubelet's `--dns-resolv-path` flag sets the DNS resolution file path that the kubelet reads for this purpose. When the flag is omitted, the kubelet reads `/etc/resolv.conf` on the node.

## Kubelet settings that affect Pods

Three kubelet options influence what ends up inside a Pod:

- `--cluster-dns` lists the IP addresses of the cluster DNS service that are written as nameservers.
- `--cluster-domain` sets the cluster domain that is used to build search paths such as `svc.cluster.local`.
- `--dns-resolv-path` selects the file that provides the upstream nameservers and search paths.

For nodes that use a kubelet configuration file, these options correspond to `clusterDNS`, `clusterDomain` and `dnsResolvPath`:

```yaml
apiVersion: kubelet.config.k8s.io/v1beta1
kind: KubeletConfiguration
clusterDNS:
- 10.96.0.10
clusterDomain: cluster.local
dnsResolvPath: /run/systemd/resolve/resolv.conf
```

## Checking a node

Look at the kubelet's command line and configuration to see which file it uses:

```shell
ps -o args= -C kubelet
sudo grep -i dnsResolvPath /var/lib/kubelet/config.yaml
```

Then print the file the setting points to:

```shell
cat /run/systemd/resolve/resolv.conf
```

The `nameserver` lines in this file are what a Pod with the `Default` policy inherits.

## Checking a Pod

Create a short-lived Pod and print its resolver file:

```shell
kubectl run dns-check --image=busybox:1.28 --restart=Never --command -- sleep 3600
kubectl exec dns-check -- cat /etc/resolv.conf
```

For a Pod with the `ClusterFirst` policy, the output has one `nameserver` set to the cluster DNS address:

```
nameserver 10.96.0.10
search default.svc.cluster.local svc.cluster.local cluster.local
options ndots:5
```

Remove the test Pod when you are finished:

```shell
kubectl delete pod dns-check
```

## Per-Pod customization

If only one workload needs different settings, use the Pod's `dnsConfig` instead of altering the whole node:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: custom-dns
spec:
  containers:
  - name: app
    image: busybox:1.28
    command: ["sleep", "3600"]
  dnsPolicy: ClusterFirst
  dnsConfig:
    nameservers:
    - 192.0.2.53
    options:
    - name: ndots
      value: "2"
```

Reducing `ndots` lowers the number of search-path lookups for external names.

## Guidelines

- Edits to the node's resolver file affect only Pods created afterward. Running Pods keep the file that was written when they started.
- A loopback address such as `127.0.0.53` in the node file is not usable from inside a Pod, because loopback inside a Pod refers to the Pod itself. Point the kubelet to a file that lists real upstream addresses.
- Keep the number of `nameserver` and `search` entries small. Resolvers honor only a limited number of each.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).
* Follow the guide to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).
* Learn how to [customize DNS service](/docs/tasks/administer-cluster/dns-custom-nameservers/).

````

## Item 1fd0983ca7

### Existing text (from `tasks/debug-application-cluster/debug-pod-replication-controller.md`)

```markdown
When you bind a pod to a `hostPort` there are a limited number of places that
the pod can be scheduled. In most cases, `hostPort` is unnecessary; try using a
service object to expose your pod. If you do require `hostPort` then you can
only schedule as many pods as there are nodes in your container cluster.
```

### New page

````markdown
---
title: Troubleshooting Pod Placement
content_type: task
weight: 46
---

<!-- overview -->
This page lists common reasons a Pod is placed on an unexpected node, or is not
placed at all, and how to check for each of them.

<!-- steps -->

## Check the Pod events

Start with the events recorded for the Pod:

```shell
kubectl describe pod <pod-name>
```

The `Events` section shows messages from the scheduler. Typical messages mention
insufficient CPU or memory, node selectors that match no node, taints that the
Pod does not tolerate, or volume zone conflicts.

## Resource requests

The scheduler places a Pod only on a node that has enough unreserved CPU and
memory to satisfy the sum of the container requests. Compare requests with node
capacity:

```shell
kubectl describe node <node-name>
```

Read the `Allocated resources` section. If every node is close to its allocatable
limit, reduce the requests or add nodes.

## Node selectors and affinity

A `nodeSelector` or a `nodeAffinity` rule restricts the set of eligible nodes.
List the labels on your nodes and compare:

```shell
kubectl get nodes --show-labels
```

A single mistyped label key is enough to leave the Pod in `Pending`.

## Taints and tolerations

A node taint repels Pods that do not tolerate it. Show the taints:

```shell
kubectl get nodes -o custom-columns=NAME:.metadata.name,TAINTS:.spec.taints
```

Add a toleration to the Pod, or remove the taint from the node, depending on the
intent of your cluster layout.

## Using hostPort

When you bind a Pod to a `hostPort`, it restricts the Pod to at most one replica
per zone, because the scheduler reserves the port across every node in a zone.
In most cases, `hostPort` is unnecessary; try using a Service to expose your Pod.

If you do require `hostPort`, plan the number of replicas around the number of
zones in your cluster:

```yaml
ports:
- containerPort: 80
  hostPort: 8080
```

## Topology spread

A `topologySpreadConstraints` entry controls how evenly replicas are distributed
across zones or nodes. Combine it with the checks above when replicas pile up in
one failure domain.

```yaml
topologySpreadConstraints:
- maxSkew: 1
  topologyKey: topology.kubernetes.io/zone
  whenUnsatisfiable: DoNotSchedule
  labelSelector:
    matchLabels:
      app: web
```

Verify the result with:

```shell
kubectl get pods -l app=web -o wide
```

## Persistent volumes

A Pod that uses a `PersistentVolumeClaim` can only run where the bound volume is
reachable. For zonal storage, the Pod must be placed in the same zone as the
volume. Check the claim and the volume:

```shell
kubectl get pvc
kubectl describe pv <volume-name>
```

Look for a node affinity section on the volume.

## Priority and preemption

When the cluster is full, a higher priority Pod can evict lower priority Pods.
If a Pod disappears shortly after it started, look at its events for a
`Preempted` reason and review the PriorityClass assigned to your workloads.

## Next steps

* Read about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).
* Read [Debug Pods](/docs/tasks/debug-application-cluster/debug-application/).

````

