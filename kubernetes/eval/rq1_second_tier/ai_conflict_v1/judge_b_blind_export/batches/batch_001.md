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
You will label 19 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 19 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_001", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_001". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
Old value: v1.18
New value: kube-dns usage with kubeadm is supported with no planned removal (no deprecation)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
<!-- overview -->
kubeadm installs a DNS addon in every cluster it creates, so that workloads can discover Services
by name. This page summarizes the addon types you can select and the settings that go with them.

<!-- body -->

## Supported addon types

kubeadm supports two DNS addon types:

* `CoreDNS`, which is the default
* `kube-dns`

Both types are fully supported by kubeadm. Kube-dns usage with kubeadm is supported and there is no
plan to remove it from kubeadm. You can choose either type according to the needs of your
environment, for example when your existing tooling is built around the kube-dns Pod layout.

## Selecting a type

The type is chosen in the `dns` field of the `ClusterConfiguration` object:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```

When the field is omitted, kubeadm installs CoreDNS. Pass the file to `kubeadm init` using `--config`:

```bash
kubeadm init --config=cluster.yaml
```

## Installing only the DNS addon

If the control plane is already running, you can install just the DNS addon with the phase command:

```bash
kubeadm init phase addon coredns --config=cluster.yaml
```

The same command is used for both addon types. The configuration file decides which one is
deployed, so the command name does not need to be adjusted when you select `kube-dns`.

## Image settings

The `dns` field also accepts `imageRepository` and `imageTag`. They are applied to the DNS image only:

```yaml
dns:
  type: "kube-dns"
  imageRepository: registry.example.com/mirror
  imageTag: "1.14.13"
```

Use these settings when your nodes pull images from a private registry. Make sure every image that the
chosen addon type needs is available in that registry before you run `kubeadm init`.

## Behavior of the Pods

Both addon types label their Pods with `k8s-app=kube-dns` and expose the cluster DNS Service in the
`kube-system` namespace. Pods in the cluster receive the Service address in their `/etc/resolv.conf`,
which kubelet writes according to its `clusterDNS` and `clusterDomain` settings.

You can check the addon with:

```bash
kubectl --namespace=kube-system get pods -l k8s-app=kube-dns
kubectl --namespace=kube-system get service kube-dns
```

## Troubleshooting

* If the DNS Pods stay in `Pending`, check that a Pod network add-on is installed, because the addon
  Pods cannot be scheduled on a node that is not ready.
* If lookups time out, review the upstream resolvers that the node uses, because the DNS Pods forward
  external queries to them.
* If the Pods crash repeatedly on a node that uses a local caching resolver, check whether the node's
  `resolv.conf` points to a loopback address, which can cause forwarding loops.

## {{% heading "whatsnext" %}}

* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) for the full list of phases
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a control-plane node
~~~~

----- UNIT 1 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Init workflow
Type: list
Context before:
`kubeadm init` bootstraps a Kubernetes control-plane node by executing the
following steps:
UNIT TEXT:
<<<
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
>>>

----- UNIT 2 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0 > What's New (Major Themes) > RuntimeClass feature graduates to General Availability.
Type: paragraph
UNIT TEXT:
<<<
The `node.k8s.io` API groups are promoted from `v1beta1` to `v1`. `v1beta1` is now deprecated and will be removed in a future release, please start using `v1`. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
>>>

----- UNIT 3 -----
Page: reference/using-api/deprecation-policy.md
Section: Kubernetes Deprecation Policy > Deprecating a feature or behavior
Type: list
Context before:
As a feature moves through the stages, the associated feature gate evolves.
The feature life cycle matched to its corresponding feature gate is:
UNIT TEXT:
<<<
* Alpha: the feature gate is disabled by default and can be enabled by the user.
  * Beta: the feature gate is enabled by default and can be disabled by the user.
  * GA: the feature gate is deprecated (see ["Deprecation"](#deprecation)) and becomes
  non-operational.
  * GA, deprecation window complete: the feature gate is removed and calls to it are
  no longer accepted.
>>>

----- UNIT 4 -----
Page: tasks/administer-cluster/extended-resource-node.md
Section: Advertise Extended Resources for a Node > Discussion > Storage example
Type: paragraph
Context before:
```yaml
Capacity:
 ...
 example.com/special-storage: 8
```
UNIT TEXT:
<<<
If you want to allow arbitrary requests for special storage, you
could advertise special storage in chunks of size 1 byte. In that case, you would advertise
800Gi resources of type example.com/special-storage.
>>>
Context after:
```yaml
Capacity:
 ...
 example.com/special-storage:  800Gi
```

----- UNIT 5 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates for user accounts
Type: code_block
Context before:
1. For each config, generate an x509 cert/key pair with the given CN and O.

1. Run `kubectl` as follows for each config:
UNIT TEXT:
<<<
```shell
KUBECONFIG=<filename> kubectl config set-cluster default-cluster --server=https://<host ip>:6443 --certificate-authority <path-to-kubernetes-ca> --embed-certs
KUBECONFIG=<filename> kubectl config set-credentials <credential-name> --client-key <path-to-key>.pem --client-certificate <path-to-cert>.pem --embed-certs
KUBECONFIG=<filename> kubectl config set-context default-system --cluster default-cluster --user <credential-name>
KUBECONFIG=<filename> kubectl config use-context default-system
```
>>>
Context after:
These files are used as follows:

----- UNIT 6 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > Not possible to join a v1.18 Node to a v1.17 cluster due to missing RBAC
Type: paragraph
Context before:
In v1.18 kubeadm added prevention for joining a Node in the cluster if a Node with the same name already exists.
This required adding RBAC for the bootstrap-token user to be able to GET a Node object.
UNIT TEXT:
<<<
However this causes an issue where `kubeadm join` from v1.18 cannot join a cluster created by kubeadm v1.17.
>>>
Context after:
To workaround the issue you have two options:

----- UNIT 7 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Installing kube-dns instead of CoreDNS with kubeadm
Type: paragraph
Context before:
Note:
In Kubernetes 1.11, CoreDNS has graduated to General Availability (GA)
and is installed by default.
UNIT TEXT:
<<<
Warning:
In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.
>>>
Context after:
To install kube-dns on versions prior to 1.13, set the `CoreDNS` feature gate
value to `false`:

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Installing kube-dns instead of CoreDNS with kubeadm
Type: paragraph
UNIT TEXT:
<<<
Note:
In Kubernetes 1.11, CoreDNS has graduated to General Availability (GA)
and is installed by default.
>>>
Context after:
Warning:
In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase addon
Type: code_block
Context before:
To use kube-dns instead of CoreDNS you have to pass a configuration file:
UNIT TEXT:
<<<
```bash
# for installing a DNS addon only
kubeadm init phase addon coredns --config=someconfig.yaml
```
>>>
Context after:
The file has to contain a [`dns`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#DNS) field in[`ClusterConfiguration`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#ClusterConfiguration)
and also a type for the addon - `kube-dns` (default value is `CoreDNS`).

----- UNIT 11 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase addon
Type: paragraph
Context before:
You can install all the available addons with the `all` subcommand, or
install them selectively.
UNIT TEXT:
<<<
To use kube-dns instead of CoreDNS you have to pass a configuration file:
>>>
Context after:
```bash
# for installing a DNS addon only
kubeadm init phase addon coredns --config=someconfig.yaml
```

----- UNIT 12 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Raw Block Volume Support
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="stable"]]
>>>
Context after:
The following volume plugins support raw block volumes, including dynamic provisioning where
applicable:

----- UNIT 13 -----
Page: concepts/scheduling-eviction/taint-and-toleration.md
Section: Taints and Tolerations > Taint based Evictions
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="stable"]]
>>>
Context after:
The `NoExecute` taint effect, mentioned above, affects pods that are already
running on the node as follows

----- UNIT 14 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > cinder > OpenStack CSI migration
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="beta"]]
>>>
Context after:
The `CSIMigration` feature for Cinder, when enabled, redirects all plugin operations
from the existing in-tree plugin to the `cinder.csi.openstack.org` Container
Storage Interface (CSI) Driver. In order to use this feature, the [Openstack Cinder CSI
Driver](https://github.com/kubernetes/cloud-provider-openstack/blob/master/docs/using-cinder-csi-plugin.md)
must be installed on the cluster and the `CSIMigration` and `CSIMigrationOpenStack`
beta features must be enabled.

----- UNIT 15 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate kubeconfig files for control plane components
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. `ca.crt` certificate is embedded in all the kubeconfig files.
2. If a given kubeconfig file exists, and its content is evaluated compliant with the above specs, the existing file will be used and the generation phase for the given kubeconfig skipped
3. If kubeadm is running in [ExternalCA mode](/docs/reference/setup-tools/kubeadm/kubeadm-init/#external-ca-mode), all the required kubeconfig must be provided by the user as well, because kubeadm cannot generate any of them by itself
4. In case of kubeadm is executed in the `--dry-run` mode, kubeconfig files are written in a temporary folder
5. Kubeconfig files generation can be invoked individually with the [`kubeadm init phase kubeconfig all`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-kubeconfig) command
>>>

----- UNIT 16 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase addon
Type: paragraph
Context before:
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```
UNIT TEXT:
<<<
Please note that kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
>>>
Context after:
For more details on each field in the `v1beta2` configuration you can navigate to our
[API reference pages.] (https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2)

----- UNIT 17 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:


To start using your cluster, you need to run the following as a regular user:

  mkdir -p $HOME/.kube
  sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
  sudo chown $(id -u):$(id -g) $HOME/.kube/config

You should now deploy a Pod network to the cluster.
Run "kubectl apply -f [podnetwork].yaml" with one of the options listed at:
  /docs/concepts/cluster-administration/addons/

You can now join any number of machines by running the following on each node
as root:

  kubeadm join <control-plane-host>:<control-plane-port> --token <token> --discovery-token-ca-cert-hash sha256:<hash>
```
UNIT TEXT:
<<<
To make kubectl work for your non-root user, run these commands, which are
also part of the `kubeadm init` output:
>>>
Context after:
```bash
mkdir -p $HOME/.kube
sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
sudo chown $(id -u):$(id -g) $HOME/.kube/config
```

----- UNIT 18 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Install addons > DNS
Type: list
UNIT TEXT:
<<<
- In Kubernetes version 1.18 kube-dns usage with kubeadm is deprecated and will be removed in a future release
- The CoreDNS service is named `kube-dns`. This is done to prevent any interruption
in service when the user is switching the cluster DNS from kube-dns to CoreDNS or vice-versa
the `--config` method described [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon)
- A ServiceAccount for CoreDNS/kube-dns is created in the `kube-system` namespace.
- The `kube-dns` ServiceAccount is bound to the privileges in the `system:kube-dns` ClusterRole
>>>

----- UNIT 19 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Install addons
Type: paragraph
UNIT TEXT:
<<<
Kubeadm installs the internal DNS server and the kube-proxy addon components via the API server.
Please note that:
>>>
Context after:
1. This phase can be invoked individually with the [`kubeadm init phase addon all`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon) command.

Now answer with 19 JSON lines, n = 1..19.