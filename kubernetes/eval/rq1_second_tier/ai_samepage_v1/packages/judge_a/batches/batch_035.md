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
{"batch": "batch_035", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_035". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
Old value: v1.18
New value: v1.21

WHAT THE INCOMING DOCUMENT SAYS
~~~~
CoreDNS is the standard DNS implementation for kubeadm clusters. The older kube-dns option remains relevant when maintaining an existing cluster, but its kubeadm integration is deprecated as of Kubernetes v1.21 rather than v1.18. Review the release-specific kubeadm configuration and upgrade guidance before retaining kube-dns in a cluster.
~~~~

----- UNIT 1 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase control-plane
Type: paragraph
UNIT TEXT:
<<<
Using this phase you can create all required static Pod files for the control plane components.
>>>

----- UNIT 2 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap > (optional) Write init kubelet configuration
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.9" state="alpha"]]
>>>
Context after:
If kubeadm is invoked with `--feature-gates=DynamicKubeletConfig`:

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Running kubeadm without an internet connection
Type: paragraph
UNIT TEXT:
<<<
For running kubeadm without an internet connection you have to pre-pull the required control-plane images.
>>>
Context after:
You can list and pull the images using the `kubeadm config images` sub-command:

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/) to understand more about
`kubeadm init` phases
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to bootstrap a Kubernetes worker node and join it to the cluster
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a Kubernetes cluster to a newer version
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
>>>

----- UNIT 6 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using init phases with kubeadm
Type: paragraph
Context before:
To view the ordered list of phases and sub-phases you can call `kubeadm init --help`. The list will be located at the top of the help screen and each phase will have a description next to it.
Note that by calling `kubeadm init` all of the phases and sub-phases will be executed in this exact order.
UNIT TEXT:
<<<
Some phases have unique flags, so if you want to have a look at the list of available options add `--help`, for example:
>>>
Context after:
```shell
sudo kubeadm init phase control-plane controller-manager --help
```

----- UNIT 7 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate static Pod manifests for control plane components > API server
Type: paragraph
UNIT TEXT:
<<<
The static Pod manifest for the API server is affected by following parameters provided by the users:
>>>
Context after:
- The `apiserver-advertise-address` and `apiserver-bind-port` to bind to; if not provided, those value defaults to the IP address of
   the default network interface on the machine and port 6443
 - The `service-cluster-ip-range` to use for services
 - If an external etcd server is specified, the `etcd-servers` address and related TLS settings (`etcd-cafile`, `etcd-certfile`, `etcd-keyfile`);
   if an external etcd server is not be provided, a local etcd will be used (via host network)
 - If a cloud provider is specified, the corresponding `--cloud-provider` is configured, together with the `--

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Preflight checks
Type: paragraph
Context before:
`kubeadm` executes a set of preflight checks before starting the join, with the aim to verify preconditions and avoid common
cluster startup problems.
UNIT TEXT:
<<<
Please note that:
>>>
Context after:
1. `kubeadm join` preflight checks are basically a subset `kubeadm init` preflight checks
1. Starting from 1.9, kubeadm provides better support for CRI-generic functionality; in that case, docker specific controls
   are skipped or replaced by similar controls for crictl.
1. Starting from 1.9, kubeadm provides support for joining nodes running on Windows; in that case, linux specific controls are skipped.
1. In any case the user can skip specific preflight checks (or eventually all preflight checks) with the `--ignore-preflight-errors` option.

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Optional Dynamic Kubelet Configuration
Type: paragraph
UNIT TEXT:
<<<
To use this functionality call `kubeadm alpha kubelet config enable-dynamic`. It writes the kubelet init configuration
into `/var/lib/kubelet/config/init/kubelet` file.
>>>
Context after:
The init configuration is used for starting the kubelet on this specific node, providing an alternative for the kubelet drop-in file;
such configuration will be replaced by the kubelet base configuration as described in following steps.
See [set Kubelet parameters via a config file](/docs/tasks/administer-cluster/kubelet-config-file) for additional info.

----- UNIT 11 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Setup nodes certificate rotation with auto approval
Type: paragraph
UNIT TEXT:
<<<
Kubeadm ensures that certificate rotation is enabled for nodes, and that new certificate request for nodes will get its CSR request
automatically approved by the csrapprover controller.
>>>
Context after:
This is implemented by creating ClusterRoleBinding named `kubeadm:node-autoapprove-certificate-rotation` between the `system:nodes` group
and the default role `system:certificates.k8s.io:certificatesigningrequests:selfnodeclient`.

----- UNIT 12 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > Core design principles
Type: paragraph
UNIT TEXT:
<<<
The cluster that `kubeadm init` and `kubeadm join` set up should be:
>>>
Context after:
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
   - `kubect

----- UNIT 13 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > (optional) Write base kubelet configuration
Type: list
Context before:
If kubeadm is invoked with `--feature-gates=DynamicKubeletConfig`:
UNIT TEXT:
<<<
1. Write the kubelet base configuration into the `kubelet-base-config-v1.9` ConfigMap in the `kube-system` namespace
2. Creates RBAC rules for granting read access to that ConfigMap to all bootstrap tokens and all kubelet instances
   (that is `system:bootstrappers:kubeadm:default-node-token` and `system:nodes` groups)
3. Enable the dynamic kubelet configuration feature for the initial control-plane node by pointing `Node.spec.configSource` to the newly-created ConfigMap
>>>

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Before you begin
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]] [[version-check]]
>>>

----- UNIT 16 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase kubeconfig
Type: paragraph
UNIT TEXT:
<<<
You can create all required kubeconfig files by calling the `all` subcommand or call them individually.
>>>

----- UNIT 17 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate static Pod manifests for control plane components > API server
Type: list
Context before:
The static Pod manifest for the API server is affected by following parameters provided by the users:
UNIT TEXT:
<<<
- The `apiserver-advertise-address` and `apiserver-bind-port` to bind to; if not provided, those value defaults to the IP address of
   the default network interface on the machine and port 6443
 - The `service-cluster-ip-range` to use for services
 - If an external etcd server is specified, the `etcd-servers` address and related TLS settings (`etcd-cafile`, `etcd-certfile`, `etcd-keyfile`);
   if an external etcd server is not be provided, a local etcd will be used (via host network)
 - If a cloud provider is specified, the corresponding `--cloud-provider` is configured, together with the `--cloud-config` path
   if such file exists (this is experimental, alpha and will be removed in a future version)
>>>
Context after:
Other API server flags that are set unconditionally are:

----- UNIT 18 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap > (optional) Write init kubelet configuration
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. To make dynamic kubelet configuration work, flag `--dynamic-config-dir=/var/lib/kubelet/config/dynamic` should be specified in `/etc/systemd/system/kubelet.service.d/10-kubeadm.conf`
>>>

----- UNIT 19 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Tuning CoreDNS
Type: paragraph
UNIT TEXT:
<<<
When resource utilisation is a concern, it may be useful to tune the configuration of CoreDNS. For more details, check out the
[documentation on scaling CoreDNS](https://github.com/coredns/deployment/blob/master/kubernetes/Scaling_CoreDNS.md).
>>>

----- UNIT 20 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details
Type: paragraph
Context before:
`kubeadm init` and `kubeadm join` together provides a nice user experience for creating a best-practice but bare Kubernetes cluster from scratch.
However, it might not be obvious _how_ kubeadm does that.
UNIT TEXT:
<<<
This document provides additional details on what happen under the hood, with the aim of sharing knowledge on Kubernetes cluster best practices.
>>>

----- UNIT 21 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap > (optional) Write init kubelet configuration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.9" state="alpha"]]
UNIT TEXT:
<<<
If kubeadm is invoked with `--feature-gates=DynamicKubeletConfig`:
>>>
Context after:
1. Read the kubelet base configuration from the `kubelet-base-config-v1.9` ConfigMap in the `kube-system` namespace using the
   Bootstrap Token credentials, and write it to disk as kubelet init configuration file `/var/lib/kubelet/config/init/kubelet`
2. As soon as kubelet starts with the Node's own credential (`/etc/kubernetes/kubelet.conf`), update current node configuration
   specifying that the source for the node/kubelet configuration is the above ConfigMap.

----- UNIT 22 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Discovery cluster-info > Shared token discovery
Type: list
Context before:
In order to prevent "man in the middle" attacks, several steps are taken:
UNIT TEXT:
<<<
- First, the CA certificate is retrieved via insecure connection (this is possible because `kubeadm init` granted access to `cluster-info` users for `system:unauthenticated` )
- Then the CA certificate goes trough following validation steps:
  - Basic validation: using the token ID against a JWT signature
  - Pub key validation: using provided `--discovery-token-ca-cert-hash`. This value is available in the output of `kubeadm init` or can
    be calculated using standard tools (the hash is calculated over the bytes of the Subject Public Key Info (SPKI) object as in RFC7469).
    The `--discovery-token-ca-cert-hash flag` may be repeated multiple times to allow more than one public key.
  - As a additional validation, the CA certificate is retrieved via secure connection and then compared with the CA retrieved initially
>>>
Context after:
Please note that:

----- UNIT 23 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Upgrading an existing cluster with kubeadm
Type: paragraph
Context before:
In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
**You should save your existing ConfigMap if you have customized it.** You may re-apply your
customizations after the new ConfigMap is up and running.
UNIT TEXT:
<<<
If you are running CoreDNS in Kubernetes version 1.11 and later, during upgrade,
your existing Corefile will be retained.
>>>

----- UNIT 24 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate the necessary certificates
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. If a given certificate and private key pair both exist, and its content is evaluated compliant with the above specs, the existing files will
   be used and the generation phase for the given certificate skipped. This means the user can, for example, copy an existing CA to
   `/etc/kubernetes/pki/ca.{crt,key}`, and then kubeadm will use those files for signing the rest of the certs.
   See also [using custom certificates](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs#custom-certificates)
2. Only for the CA, it is possible to provide the `ca.crt` file but not the `ca.key` file, if all other certificates and kubeconfig files
   already are in place kubeadm recognize this condition and activates the ExternalCA , which also implies the `csrsigner`controller in
   controller-manager won't be started
3. If kubeadm is running in [external CA mode](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs#external-ca-mode);
   all the certificates must be provided by the user, because kubeadm cannot generate them by itself
4. In case of kubeadm is executed in the `--dry-run` mode, certificates files are written in a temporary folder
5. Certificate generation can be invoked individually with the [`kubeadm init phase certs all`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-certs) command
>>>

----- UNIT 25 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase upload-certs
Type: paragraph
UNIT TEXT:
<<<
Use the following phase to upload control-plane certificates to the cluster.
By default the certs and encryption key expire after two hours.
>>>

----- UNIT 26 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Create the public cluster-info ConfigMap
Type: paragraph
Context before:
This phase creates the `cluster-info` ConfigMap in the `kube-public` namespace.
UNIT TEXT:
<<<
Additionally it creates a Role and a RoleBinding granting access to the ConfigMap for unauthenticated users
(i.e. users in RBAC group `system:unauthenticated`).
>>>
Context after:
Please note that:

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase certs
Type: paragraph
UNIT TEXT:
<<<
Can be used to create all required certificates by kubeadm.
>>>

----- UNIT 28 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Running kubeadm without an internet connection
Type: code_block
Context before:
You can list and pull the images using the `kubeadm config images` sub-command:
UNIT TEXT:
<<<
```shell
kubeadm config images list
kubeadm config images pull
```
>>>
Context after:
All images that kubeadm requires such as `k8s.gcr.io/kube-*`, `k8s.gcr.io/etcd` and `k8s.gcr.io/pause` support multiple architectures.

----- UNIT 29 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using custom images
Type: paragraph
Context before:
By default, kubeadm pulls images from `k8s.gcr.io`. If the
requested Kubernetes version is a CI label (such as `ci/latest`)
`gcr.io/kubernetes-ci-images` is used.
UNIT TEXT:
<<<
You can override this behavior by using [kubeadm with a configuration file](#config-file).
Allowed customization are:
>>>
Context after:
* To provide an alternative `imageRepository` to be used instead of
  `k8s.gcr.io`.
* To set `useHyperKubeImage` to `true` to use the HyperKube image.
* To provide a specific `imageRepository` and `imageTag` for etcd or DNS add-on.

----- UNIT 30 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Preflight checks
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. Preflight checks can be invoked individually with the [`kubeadm init phase preflight`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-preflight) command
>>>

----- UNIT 31 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate static Pod manifests for control plane components
Type: list
Context before:
Static Pod manifest share a set of common properties:
UNIT TEXT:
<<<
- All static Pods are deployed on `kube-system` namespace
- All static Pods get `tier:control-plane` and `component:{component-name}` labels
- All static Pods use the `system-node-critical` priority class
- `hostNetwork: true` is set on all static Pods to allow control plane startup before a network is configured; as a consequence:
  * The `address` that the controller-manager and the scheduler use to refer the API server is `127.0.0.1`
  * If using a local etcd server, `etcd-servers` address will be set to `127.0.0.1:2379`
- Leader election is enabled for both the controller-manager and the scheduler
- Controller-manager and the scheduler will reference kubeconfig files with their respective, unique identities
- All static Pods get any extra flags specified by the user as described in [passing custom arguments to control plane components](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/)
- All static Pods get any extra Volumes specified by the user (Host path)
>>>
Context after:
Please note that:

----- UNIT 32 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase kubelet-finialize
Type: paragraph
UNIT TEXT:
<<<
Use the following phase to update settings relevant to the kubelet after TLS
bootstrap. You can use the `all` subcommand to run all `kubelet-finalize`
phases.
>>>

----- UNIT 33 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Preflight checks
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. `kubeadm join` preflight checks are basically a subset `kubeadm init` preflight checks
1. Starting from 1.9, kubeadm provides better support for CRI-generic functionality; in that case, docker specific controls
   are skipped or replaced by similar controls for crictl.
1. Starting from 1.9, kubeadm provides support for joining nodes running on Windows; in that case, linux specific controls are skipped.
1. In any case the user can skip specific preflight checks (or eventually all preflight checks) with the `--ignore-preflight-errors` option.
>>>

----- UNIT 34 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Preflight checks
Type: paragraph
UNIT TEXT:
<<<
Kubeadm executes a set of preflight checks before starting the init, with the aim to verify preconditions and avoid common cluster startup problems.
The user can skip specific preflight checks or all of them with the `--ignore-preflight-errors` option.
>>>
Context after:
- [warning] If the Kubernetes version to use (specified with the `--kubernetes-version` flag) is at least one minor version higher than the kubeadm CLI version.
- Kubernetes system requirements:
  - if running on linux:
    - [error] if Kernel is older than the minimum required version
    - [error] if required cgroups subsystem aren't in set up
  - if using docker:
    - [warning/error] if Docker service does not exist, if it is disabled, if it is not active.
    - [error] if Docker endpoint does not exist or does not work
    - [warning] if docker version is not in the list of validated dock

----- UNIT 35 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase upload-config
Type: paragraph
UNIT TEXT:
<<<
You can use this command to upload the kubeadm configuration to your cluster.
Alternatively, you can use [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
>>>

----- UNIT 36 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Upgrading an existing cluster with kubeadm
Type: paragraph
Context before:
In Kubernetes version 1.13 and later the `CoreDNS` feature gate is removed and CoreDNS
is used by default. Follow the guide outlined [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase#cmd-phase-addon) if you want
your upgraded cluster to use kube-dns.
UNIT TEXT:
<<<
In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
**You should save your existing ConfigMap if you have customized it.** You may re-apply your
customizations after the new ConfigMap is up and running.
>>>
Context after:
If you are running CoreDNS in Kubernetes version 1.11 and later, during upgrade,
your existing Corefile will be retained.

----- UNIT 37 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Uploading control-plane certificates to the cluster
Type: code_block
Context before:
The following command can be used to generate a new key on demand:
UNIT TEXT:
<<<
```shell
kubeadm certs certificate-key
```
>>>

----- UNIT 38 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Setup auto approval for new bootstrap tokens
Type: paragraph
UNIT TEXT:
<<<
Kubeadm ensures that the Bootstrap Token will get its CSR request automatically approved by the csrapprover controller.
>>>
Context after:
This is implemented by creating ClusterRoleBinding named `kubeadm:node-autoapprove-bootstrap` between
the `system:bootstrappers:kubeadm:default-node-token` group and the default role `system:certificates.k8s.io:certificatesigningrequests:nodeclient`.

----- UNIT 39 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Setup auto approval for new bootstrap tokens
Type: paragraph
Context before:
Kubeadm ensures that the Bootstrap Token will get its CSR request automatically approved by the csrapprover controller.
UNIT TEXT:
<<<
This is implemented by creating ClusterRoleBinding named `kubeadm:node-autoapprove-bootstrap` between
the `system:bootstrappers:kubeadm:default-node-token` group and the default role `system:certificates.k8s.io:certificatesigningrequests:nodeclient`.
>>>
Context after:
The role `system:certificates.k8s.io:certificatesigningrequests:nodeclient` should be created as well, granting
POST permission to `/apis/certificates.k8s.io/certificatesigningrequests/nodeclient`.

----- UNIT 40 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Save the kubeadm ClusterConfiguration in a ConfigMap for later reference
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. Before saving the ClusterConfiguration, sensitive information like the token is stripped from the configuration
2. Upload of control plane node configuration can be invoked individually with the [`kubeadm init phase upload-config`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-upload-config) command
>>>

Now answer with 40 JSON lines, n = 1..40.