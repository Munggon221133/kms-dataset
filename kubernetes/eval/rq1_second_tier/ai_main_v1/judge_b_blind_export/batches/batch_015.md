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
{"batch": "batch_015", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_015". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kubeadm saves the admin kubeconfig at /etc/kubernetes/admin.conf.
Old value: /etc/kubernetes/admin.conf
New value: /etc/kubernetes/admin/kubeconfig

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -33,3 +33,3 @@
    API server, each with its own identity, as well as an additional
-   kubeconfig file for administration named `admin.conf`.
+   kubeconfig file for administration named `kubeconfig`, stored in `/etc/kubernetes/admin/`.
 
@@ -252,3 +252,5 @@
 Once the cluster is up, you can grab the admin credentials from the control-plane node
-at `/etc/kubernetes/admin.conf` and use that to talk to the cluster.
+at `/etc/kubernetes/admin/kubeconfig` and use that to talk to the cluster.
+Starting with Kubernetes v1.21, `kubeadm` saves the admin kubeconfig file at
+`/etc/kubernetes/admin/kubeconfig`; the `/etc/kubernetes/admin.conf` file is no longer written.
 
~~~~

----- UNIT 1 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Hostname wildcards
Type: paragraph
Context before:
| Host | Host header | Match? |
| ----------- |-------------------| --------------------------------------------------|
| `*.foo.com` | `bar.foo.com` | Matches based on shared suffix |
| `*.foo.com` | `baz.bar.foo.com` | No match, wildcard only covers a single DNS label |
| `*.foo.com` | `foo.com` | No match, wildcard only covers a single DNS label |
UNIT TEXT:
<<<
[[codenew file="service/networking/ingress-wildcard-host.yaml"]]
>>>

----- UNIT 2 -----
Page: tasks/debug-application-cluster/logging-stackdriver.md
Section: Logging Using Stackdriver > Verifying your Logging Agent Deployment
Type: code_block
Context before:
```shell
kubectl delete pod counter
```
UNIT TEXT:
<<<
```
pod "counter" deleted
```
>>>
Context after:
and then recreating it:

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade guidance
Type: paragraph
Context before:
To use kube-dns with upgrades in Kubernetes v1.13.0 and later please follow [this guide](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).
UNIT TEXT:
<<<
In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
automatically renew the kubeadm managed certificates on this node, including those stored in kubeconfig files.
To opt-out, it is possible to pass the flag `--certificate-renewal=false`. For more details about certificate
renewal see the [certificate management documentation](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).
>>>
Context after:
Note:
The commands `kubeadm upgrade apply` and `kubeadm upgrade plan` have a legacy `--config`
flag which makes it possible to reconfigure the cluster, while performing planning or upgrade of that particular
control-plane node. Please be aware that the upgrade workflow was not designed for this scenario and there are
reports of unexpected results.

----- UNIT 4 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase upload-config
Type: paragraph
UNIT TEXT:
<<<
You can use this command to upload the kubeadm configuration to your cluster.
Alternatively, you can use [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
>>>

----- UNIT 5 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters
Type: paragraph
Context before:
This page shows how to configure access to multiple clusters by using
configuration files. After your clusters, users, and contexts are defined in
one or more configuration files, you can quickly switch between clusters by using the
`kubectl config use-context` command.
UNIT TEXT:
<<<
Note:
A file that is used to configure access to a cluster is sometimes called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.
>>>

----- UNIT 6 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: paragraph
UNIT TEXT:
<<<
In order for kubectl to find and access a Kubernetes cluster, it needs a
[kubeconfig file](/docs/concepts/configuration/organize-cluster-access-kubeconfig/),
which is created automatically when you create a cluster using
[kube-up.sh](https://github.com/kubernetes/kubernetes/blob/master/cluster/kube-up.sh)
or successfully deploy a Minikube cluster.
By default, kubectl configuration is located at `~/.kube/config`.
>>>
Context after:
Check that kubectl is properly configured by getting the cluster state:

----- UNIT 7 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > (Optional) Controlling your cluster from machines other than the control-plane node
Type: code_block
Context before:
In order to get a kubectl on some other computer (e.g. laptop) to talk to your
cluster, you need to copy the administrator kubeconfig file from your control-plane node
to your workstation like this:
UNIT TEXT:
<<<
```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf get nodes
```
>>>
Context after:
Note:
The example above assumes SSH access is enabled for root. If that is not the
case, you can copy the `admin.conf` file to be accessible by some other user
and `scp` using that other user instead.

----- UNIT 8 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
```bash
mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```
UNIT TEXT:
<<<
Alternatively, if you are the `root` user, you can run:
>>>
Context after:
```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
```

----- UNIT 9 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
```
UNIT TEXT:
<<<
Make a record of the `kubeadm join` command that `kubeadm init` outputs. You
need this command to [join nodes to your cluster](#join-nodes).
>>>
Context after:
The token is used for mutual authentication between the control-plane node and the joining
nodes. The token included here is secret. Keep it safe, because anyone with this
token can add authenticated nodes to your cluster. These tokens can be listed,
created, and deleted with the `kubeadm token` command. See the
[kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm-token/).

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate kubeconfig files for control plane components
Type: paragraph
Context before:
er.conf`; inside this file is embedded a client
  certificate with controller-manager identity. This client cert should have the CN `system:kube-controller-manager`, as defined
by default [RBAC core components roles](/docs/reference/access-authn-authz/rbac/#core-component-roles)
- A kubeconfig file for scheduler, `/etc/kubernetes/scheduler.conf`; inside this file is embedded a client certificate with scheduler identity.
  This client cert should have the CN `system:kube-scheduler`, as defined by default [RBAC core components roles](/docs/reference/access-authn-authz/rbac/#core-component-roles)
UNIT TEXT:
<<<
Additionally, a kubeconfig file for kubeadm itself and the admin is generated and saved into the `/etc/kubernetes/admin.conf` file.
The "admin" here is defined as the actual person(s) that is administering the cluster and wants to have full control (**root**) over the cluster.
The embedded client certificate for admin should be in the `system:masters` organization, as defined by default
[RBAC user facing role bindings](/docs/reference/access-authn-authz/rbac/#user-facing-roles). It should also include a
CN. Kubeadm uses the `kubernetes-admin` CN.
>>>
Context after:
Please note that:

----- UNIT 11 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init
Type: paragraph
Context before:
This command initializes a Kubernetes control-plane node.
UNIT TEXT:
<<<
[[include "generated/kubeadm_init.md"]]
>>>

----- UNIT 12 -----
Page: tasks/manage-kubernetes-objects/imperative-command.md
Section: Managing Kubernetes Objects Using Imperative Commands > Using `--edit` to modify objects before creation
Type: list
Context before:
```sh
kubectl create service clusterip my-svc --clusterip="None" -o yaml --dry-run=client > /tmp/srv.yaml
kubectl create --edit -f /tmp/srv.yaml
```
UNIT TEXT:
<<<
1. The `kubectl create service` command creates the configuration for the Service and saves it to `/tmp/srv.yaml`.
1. The `kubectl create --edit` command opens the configuration file for editing before it creates the object.
>>>

----- UNIT 13 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Automating kubeadm
Type: paragraph
Context before:
Once the cluster is up, you can grab the admin credentials from the control-plane node
at `/etc/kubernetes/admin.conf` and use that to talk to the cluster.
UNIT TEXT:
<<<
Note that this style of bootstrap has some relaxed security guarantees because
it does not allow the root CA hash to be validated with
`--discovery-token-ca-cert-hash` (since it's not generated when the nodes are
provisioned). For details, see the [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/).
>>>

----- UNIT 14 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using join phases with kubeadm
Type: paragraph
Context before:
To view the ordered list of phases and sub-phases you can call `kubeadm join --help`. The list will be located
at the top of the help screen and each phase will have a description next to it.
Note that by calling `kubeadm join` all of the phases and sub-phases will be executed in this exact order.
UNIT TEXT:
<<<
Some phases have unique flags, so if you want to have a look at the list of available options add `--help`, for example:
>>>
Context after:
```shell
kubeadm join phase kubelet-start --help
```

----- UNIT 15 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config
Type: paragraph
Context before:
You can use `kubeadm config print` to print the default configuration and `kubeadm config migrate` to
convert your old configuration files to a newer version. `kubeadm config images list` and
`kubeadm config images pull` can be used to list and pull the images that kubeadm requires.
UNIT TEXT:
<<<
For more information navigate to
[Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file)
or [Using kubeadm join with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-join/#config-file).
>>>
Context after:
In Kubernetes v1.13.0 and later to list/pull kube-dns images instead of the CoreDNS image
the `--config` method described [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon)
has to be used.

----- UNIT 16 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
To customize control plane components, including optional IPv6 assignment to liveness probe for control plane components and etcd server, provide extra arguments to each component as documented in [custom arguments](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/).
UNIT TEXT:
<<<
To run `kubeadm init` again, you must first [tear down the cluster](#tear-down).
>>>
Context after:
If you join a node with a different architecture to your cluster, make sure that your deployed DaemonSets
have container image support for this architecture.

----- UNIT 17 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Writing, reading, and updating versioned CustomResourceDefinition objects
Type: paragraph
UNIT TEXT:
<<<
When an object is written, it is persisted at the version designated as the
storage version at the time of the write. If the storage version changes,
existing objects are never converted automatically. However, newly-created
or updated objects are written at the new storage version. It is possible for an
object to have been written at a version that is no longer served.
>>>
Context after:
When you read an object, you specify the version as part of the path. If you
specify a version that is different from the object's persisted version,
Kubernetes returns the object to you at the version you requested, but the
persisted object is neither changed on disk, nor converted in any way
(other than changing the `apiVersion` string) while serving the request.
You can request an object at any version that is currently served.

----- UNIT 18 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing a Pod network add-on
Type: code_block
Context before:
You can install a Pod network add-on with the following command on the
control-plane node or a node that has the kubeconfig credentials:
UNIT TEXT:
<<<
```bash
kubectl apply -f <add-on.yaml>
```
>>>
Context after:
You can install only one Pod network per cluster.

----- UNIT 19 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
UNIT TEXT:
<<<
For more information about `kubeadm init` arguments, see the [kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm/).
>>>
Context after:
To configure `kubeadm init` with a configuration file see [Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file).

----- UNIT 20 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > Constants and well-known values and paths
Type: list
Context before:
The Kubernetes directory `/etc/kubernetes` is a constant in the application, since it is clearly the given path
in a majority of cases, and the most intuitive location; other constants paths and file names are:
UNIT TEXT:
<<<
- `/etc/kubernetes/manifests` as the path where kubelet should look for static Pod manifests. Names of static Pod manifests are:
    - `etcd.yaml`
    - `kube-apiserver.yaml`
    - `kube-controller-manager.yaml`
    - `kube-scheduler.yaml`
- `/etc/kubernetes/` as the path where kubeconfig files with identities for control plane components are stored. Names of kubeconfig files are:
    - `kubelet.conf` (`bootstrap-kubelet.conf` during TLS bootstrap)
    - `controller-manager.conf`
    - `scheduler.conf`
    - `admin.conf` for the cluster admin and kubeadm itself
- Names of certificates and key files :
    - `ca.crt`, `ca.key` for the Kubernetes certificate authority
    - `apiserver.crt`, `apiserver.key` for the API server certificate
    - `apiserver-kubelet-client.crt`, `apiserver-kubelet-client.key` for the client certificate used by the API server to connect to the kubelets securely
    - `sa.pub`, `sa.key` for the key used by the controller manager when signing ServiceAccount
    - `front-proxy-ca.crt`, `front-proxy-ca.key` for the front proxy certificate authority
    - `front-proxy-client.crt`, `front-proxy-client.key` for the front proxy client
>>>

----- UNIT 21 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > Core design principles
Type: list
Context before:
The cluster that `kubeadm init` and `kubeadm join` set up should be:
UNIT TEXT:
<<<
- **Secure**: It should adopt latest best-practices like:
   - enforcing RBAC
   - using the Node Authorizer
   - using secure communication between the control plane components
   - using secure communication between the API server and the kubelets
   - lock-down the kubelet API
   - locking down access to the API for system components like the kube-proxy and CoreDNS
   - locking down what a Bootstrap Token can access
 - **Easy to use**: The user should not have to run anything more than a couple of commands:
   - `kubeadm init`
   - `export KUBECONFIG=/etc/kubernetes/admin.conf`
   - `kubectl apply -f <network-of-choice.yaml>`
   - `kubeadm join --token <token> <endpoint>:<port>`
 - **Extendable**:
   - It should _not_ favor any particular network provider. Configuring the cluster network is out-of-scope
   - It should provide the possibility to use a config file for customizing various parameters
>>>

----- UNIT 22 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl
Type: paragraph
UNIT TEXT:
<<<
The kubectl command line tool lets you control Kubernetes clusters.
For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other [kubeconfig](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
files by setting the KUBECONFIG environment variable or by setting the
[`--kubeconfig`](/docs/concepts/configuration/organize-cluster-access-kubeconfig/) flag.
>>>
Context after:
This overview covers `kubectl` syntax, describes the command operations, and provides common examples.
For details about each command, including all the supported flags and subcommands, see the
[kubectl](/docs/reference/generated/kubectl/kubectl-commands/) reference documentation.
For installation instructions see [installing kubectl](/docs/tasks/tools/install-kubectl/).

----- UNIT 23 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate kubeconfig files for control plane components
Type: list
Context before:
Kubeadm generates kubeconfig files with identities for control plane components:
UNIT TEXT:
<<<
- A kubeconfig file for the kubelet to use during TLS bootstrap - /etc/kubernetes/bootstrap-kubelet.conf. Inside this file there is a bootstrap-token or embedded client certificates for authenticating this node with the cluster.
  This client cert should:
    - Be in the `system:nodes` organization, as required by the [Node Authorization](/docs/reference/access-authn-authz/node/) module
    - Have the Common Name (CN) `system:node:<hostname-lowercased>`
- A kubeconfig file for controller-manager, `/etc/kubernetes/controller-manager.conf`; inside this file is embedded a client
  certificate with controller-manager identity. This client cert should have the CN `system:kube-controller-manager`, as defined
by default [RBAC core components roles](/docs/reference/access-authn-authz/rbac/#core-component-roles)
- A kubeconfig file for scheduler, `/etc/kubernetes/scheduler.conf`; inside this file is embedded a client certificate with scheduler identity.
  This client cert should have the CN `system:kube-scheduler`, as defined by default [RBAC core components roles](/docs/reference/access-authn-authz/rbac/#core-component-roles)
>>>
Context after:
Additionally, a kubeconfig file for kubeadm itself and the admin is generated and saved into the `/etc/kubernetes/admin.conf` file.
The "admin" here is defined as the actual person(s) that is administering the cluster and wants to have full control (**root**) over the cluster.
The embedded client certificate for admin should be in the `system:masters` organization, as defined by default
[RBAC user facing role bindings](/docs/reference/access-authn-authz/rbac/#user-facing-roles). It should also include a
CN. Kubeadm uses the `kubernetes-admin` CN.

----- UNIT 24 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > External CA mode
Type: paragraph
UNIT TEXT:
<<<
It is also possible to provide just the `ca.crt` file and not the
`ca.key` file (this is only available for the root CA file, not other cert pairs).
If all other certificates and kubeconfig files are in place, kubeadm recognizes
this condition and activates the "External CA" mode. kubeadm will proceed without the
CA key on disk.
>>>
Context after:
Instead, run the controller-manager standalone with `--controllers=csrsigner` and
point to the CA certificate and key.

----- UNIT 25 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using join phases with kubeadm
Type: code_block
Context before:
For example:
UNIT TEXT:
<<<
```shell
sudo kubeadm join --skip-phases=preflight --config=config.yaml
```
>>>

----- UNIT 26 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: code_block
Context before:
Alternatively, if you are the `root` user, you can run:
UNIT TEXT:
<<<
```bash
export KUBECONFIG=/etc/kubernetes/admin.conf
```
>>>
Context after:
Make a record of the `kubeadm join` command that `kubeadm init` outputs. You
need this command to [join nodes to your cluster](#join-nodes).

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Save the kubeadm ClusterConfiguration in a ConfigMap for later reference
Type: paragraph
UNIT TEXT:
<<<
kubeadm saves the configuration passed to `kubeadm init` in a ConfigMap named `kubeadm-config` under `kube-system` namespace.
>>>
Context after:
This will ensure that kubeadm actions executed in future (e.g `kubeadm upgrade`) will be able to determine the actual/current cluster
state and make new decisions based on that data.

----- UNIT 28 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: list
Context before:
You will install these packages on all of your machines:
UNIT TEXT:
<<<
* `kubeadm`: the command to bootstrap the cluster.

* `kubelet`: the component that runs on all of the machines in your cluster
    and does things like starting pods and containers.

* `kubectl`: the command line util to talk to your cluster.
>>>
Context after:
kubeadm **will not** install or manage `kubelet` or `kubectl` for you, so you will
need to ensure they match the version of the Kubernetes control plane you want
kubeadm to install for you. If you do not, there is a risk of a version skew occurring that
can lead to unexpected, buggy behaviour. However, _one_ minor version skew between the
kubelet and the control plane is supported, but the kubelet version may never exceed the API
server version. For example, the kubelet running 1.7.0 should be fully compatible with a 1.8.0 API server,
but not vice versa.

----- UNIT 29 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using join phases with kubeadm
Type: paragraph
UNIT TEXT:
<<<
Kubeadm allows you join a node to the cluster in phases using `kubeadm join phase`.
>>>
Context after:
To view the ordered list of phases and sub-phases you can call `kubeadm join --help`. The list will be located
at the top of the help screen and each phase will have a description next to it.
Note that by calling `kubeadm join` all of the phases and sub-phases will be executed in this exact order.

----- UNIT 30 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > The join workflow
Type: paragraph
UNIT TEXT:
<<<
`kubeadm join` bootstraps a Kubernetes worker node or a control-plane node and adds it to the cluster.
This action consists of the following steps for worker nodes:
>>>
Context after:
1. kubeadm downloads necessary cluster information from the API server.
   By default, it uses the bootstrap token and the CA key hash to verify the
   authenticity of that data. The root CA can also be discovered directly via a
   file or URL.

1. Once the cluster information is known, kubelet can start the TLS bootstrapping
   process.

   The TLS bootstrap uses the shared token to temporarily authenticate
   with the Kubernetes API server to submit a certificate signing request (CSR); by
   default the control plane signs this CSR request automatically.

1. Finally, kubeadm configures the l

----- UNIT 31 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Securing your installation even more > Turning off auto-approval of node client certificates
Type: paragraph
Context before:
```shell
kubectl delete clusterrolebinding kubeadm:node-autoapprove-bootstrap
```
UNIT TEXT:
<<<
After that, `kubeadm join` will block until the admin has manually approved the CSR in flight:
>>>
Context after:
```shell
kubectl get csr
```

----- UNIT 32 -----
Page: concepts/scheduling-eviction/scheduler-perf-tuning.md
Section: Scheduler Performance Tuning > Setting the threshold
Type: paragraph
UNIT TEXT:
<<<
The `percentageOfNodesToScore` option accepts whole numeric values between 0
and 100. The value 0 is a special number which indicates that the kube-scheduler
should use its compiled-in default.
If you set `percentageOfNodesToScore` above 100, kube-scheduler acts as if you
had set a value of 100.
>>>
Context after:
To change the value, edit the kube-scheduler configuration file (this is likely
to be `/etc/kubernetes/config/kube-scheduler.yaml`), then restart the scheduler.

----- UNIT 33 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using join phases with kubeadm
Type: paragraph
Context before:
Similar to the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-phases)
command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.
UNIT TEXT:
<<<
For example:
>>>
Context after:
```shell
sudo kubeadm join --skip-phases=preflight --config=config.yaml
```

----- UNIT 34 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > `coredns` (or `kube-dns`) is stuck in the `Pending` state
Type: paragraph
UNIT TEXT:
<<<
This is **expected** and part of the design. kubeadm is network provider-agnostic, so the admin
should [install the pod network solution](/docs/concepts/cluster-administration/addons/)
of choice. You have to install a Pod Network
before CoreDNS may be deployed fully. Hence the `Pending` state before the network is set up.
>>>

----- UNIT 35 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Automating kubeadm
Type: list
Context before:
Rather than copying the token you obtained from `kubeadm init` to each node, as
in the [basic kubeadm tutorial](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/), you can parallelize the
token distribution for easier automation. To implement this automation, you must
know the IP address that the control-plane node will have after it is started,
or use a DNS name or an address of a load balancer.
UNIT TEXT:
<<<
1. Generate a token. This token must have the form `<6 character string>.<16
   character string>`. More formally, it must match the regex:
   `[a-z0-9]{6}\.[a-z0-9]{16}`.

   kubeadm can generate a token for you:

   ```shell
    kubeadm token generate
   ```

1. Start both the control-plane node and the worker nodes concurrently with this token.
   As they come up they should find each other and form the cluster. The same
   `--token` argument can be used on both `kubeadm init` and `kubeadm join`.

1. Similar can be done for `--certificate-key` when joining additional control-plane
   nodes. The key can be generated using:

   ```shell
   kubeadm certs certificate-key
   ```
>>>
Context after:
Once the cluster is up, you can grab the admin credentials from the control-plane node
at `/etc/kubernetes/admin.conf` and use that to talk to the cluster.

----- UNIT 36 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > (Optional) Proxying API Server to localhost
Type: code_block
Context before:
If you want to connect to the API Server from outside the cluster you can use
`kubectl proxy`:
UNIT TEXT:
<<<
```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf proxy
```
>>>
Context after:
You can now access the API Server locally at `http://localhost:8001/api/v1`

----- UNIT 37 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Discovery cluster-info > File/https discovery
Type: paragraph
Context before:
If `kubeadm join` is invoked with `--discovery-file`, file discovery is used; this file can be a local file or downloaded via an HTTPS URL; in case of HTTPS, the host installed CA bundle is used to verify the connection.
UNIT TEXT:
<<<
With file discovery, the cluster CA certificates is provided into the file itself; in fact, the discovery file is a kubeconfig
file with only `server` and `certificate-authority-data` attributes set, as described in [`kubeadm join`](/docs/reference/setup-tools/kubeadm/kubeadm-join/#file-or-https-based-discovery) reference doc;
when the connection with the cluster is established, kubeadm try to access the `cluster-info` ConfigMap, and if available, uses it.
>>>

----- UNIT 38 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate kubeconfig files for control plane components
Type: paragraph
Context before:
Additionally, a kubeconfig file for kubeadm itself and the admin is generated and saved into the `/etc/kubernetes/admin.conf` file.
The "admin" here is defined as the actual person(s) that is administering the cluster and wants to have full control (**root**) over the cluster.
The embedded client certificate for admin should be in the `system:masters` organization, as defined by default
[RBAC user facing role bindings](/docs/reference/access-authn-authz/rbac/#user-facing-roles). It should also include a
CN. Kubeadm uses the `kubernetes-admin` CN.
UNIT TEXT:
<<<
Please note that:
>>>
Context after:
1. `ca.crt` certificate is embedded in all the kubeconfig files.
2. If a given kubeconfig file exists, and its content is evaluated compliant with the above specs, the existing file will be used and the generation phase for the given kubeconfig skipped
3. If kubeadm is running in [ExternalCA mode](/docs/reference/setup-tools/kubeadm/kubeadm-init/#external-ca-mode), all the required kubeconfig must be provided by the user as well, because kubeadm cannot generate any of them by itself
4. In case of kubeadm is executed in the `--dry-run` mode, kubeconfig files are written in a temporary folder
5.

----- UNIT 39 -----
Page: reference/access-authn-authz/bootstrap-tokens.md
Section: Authenticating with Bootstrap Tokens > Token Format
Type: paragraph
Context before:
Bootstrap Tokens take the form of `abcdef.0123456789abcdef`. More formally,
they must match the regular expression `[a-z0-9]{6}\.[a-z0-9]{16}`.
UNIT TEXT:
<<<
The first part of the token is the "Token ID" and is considered public
information. It is used when referring to a token without leaking the secret
part used for authentication. The second part is the "Token Secret" and should
only be shared with trusted parties.
>>>

----- UNIT 40 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using join phases with kubeadm
Type: paragraph
Context before:
```shell
kubeadm join phase kubelet-start --help
```
UNIT TEXT:
<<<
Similar to the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-phases)
command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.
>>>
Context after:
For example:

Now answer with 40 JSON lines, n = 1..40.