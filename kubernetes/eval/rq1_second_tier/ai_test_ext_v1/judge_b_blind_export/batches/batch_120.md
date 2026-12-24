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
{"batch": "batch_120", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_120". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kubeadm phases can be skipped using the --skip-phases flag.
Old value: --skip-phases
New value: --omit-phases

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -22,4 +22,5 @@
 `kubeadm reset phase` can be used to execute the separate phases of the above workflow.
-To skip a list of phases you can use the `--skip-phases` flag, which works in a similar way to
+To skip a list of phases you can use the `--omit-phases` flag, which works in a similar way to
 the `kubeadm join` and `kubeadm init` phase runners.
+Starting with Kubernetes v1.21, `--omit-phases` replaces `--skip-phases`; `--skip-phases` is no longer supported.
 
~~~~

----- UNIT 1 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Adding kube-proxy parameters
Type: paragraph
UNIT TEXT:
<<<
For information about kube-proxy parameters in the kubeadm configuration see:
>>>
Context after:
- [kube-proxy](https://godoc.org/k8s.io/kubernetes/pkg/proxy/apis/config#KubeProxyConfiguration)

----- UNIT 2 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Securing your installation even more
Type: paragraph
UNIT TEXT:
<<<
The defaults for kubeadm may not work for everyone. This section documents how to tighten up a kubeadm installation
at the cost of some usability.
>>>

----- UNIT 3 -----
Page: tasks/administer-cluster/cluster-upgrade.md
Section: Upgrade A Cluster > Post-upgrade tasks > Switch your cluster's storage API version
Type: paragraph
Context before:
The objects that are serialized into etcd for a cluster's internal
representation of the Kubernetes resources active in the cluster are
written using a particular version of the API.
UNIT TEXT:
<<<
When the supported API changes, these objects may need to be rewritten
in the newer API. Failure to do this will eventually result in resources
that are no longer decodable or usable by the Kubernetes API server.
>>>
Context after:
For each affected object, fetch it using the latest supported API and then
write it back also using the latest supported API.

----- UNIT 4 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Ensure all secrets are encrypted
Type: code_block
Context before:
Since secrets are encrypted on write, performing an update on a secret will encrypt that content.
UNIT TEXT:
<<<
```shell
kubectl get secrets --all-namespaces -o json | kubectl replace -f -
```
>>>
Context after:
The command above reads all secrets and then updates them to apply server side encryption.

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using kubeadm init with a configuration file
Type: paragraph
Context before:
If your configuration is not using the latest version it is **recommended** that you migrate using
the [kubeadm config migrate](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.
UNIT TEXT:
<<<
For more information on the fields and usage of the configuration you can navigate to our API reference
page and pick a version from [the list](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm#pkg-subdirectories).
>>>

----- UNIT 6 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery with CA pinning
Type: paragraph
UNIT TEXT:
<<<
This is the default mode in kubeadm. In this mode, kubeadm downloads
the cluster configuration (including root CA) and validates it using the token
as well as validating that the root CA public key matches the provided hash and
that the API server certificate is valid under the root CA.
>>>
Context after:
The CA key hash has the format `sha256:<hex_encoded_hash>`. By default, the hash value is returned in the `kubeadm join` command printed at the end of `kubeadm init` or in the output of `kubeadm token create --print-join-command`. It is in a standard format (see [RFC7469](https://tools.ietf.org/html/rfc7469#section-2.4)) and can also be calculated by 3rd party tools or provisioning systems. For example, using the OpenSSL CLI:

----- UNIT 7 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery without CA pinning
Type: paragraph
Context before:
This mode relies only on the symmetric token to sign
(HMAC-SHA256) the discovery information that establishes the root of trust for
the control-plane. To use the mode the joining nodes must skip the hash validation of the
CA public key, using `--discovery-token-unsafe-skip-ca-verification`. You should consider
using one of the other modes if possible.
UNIT TEXT:
<<<
**Example `kubeadm join` command:**
>>>
Context after:
```shell
kubeadm join --token abcdef.1234567890abcdef --discovery-token-unsafe-skip-ca-verification 1.2.3.4:6443
```

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/kubeadm-reset-phase.md
Section: kubeadm reset phase > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
* [kubeadm alpha](/docs/reference/setup-tools/kubeadm/kubeadm-alpha/) to try experimental functionality
>>>

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Securing your installation even more > Turning off public access to the cluster-info ConfigMap
Type: code_block
Context before:
* Fetch the `cluster-info` file from the API Server:
UNIT TEXT:
<<<
```shell
kubectl -n kube-public get cm cluster-info -o yaml | grep "kubeconfig:" -A11 | grep "apiVersion" -A10 | sed "s/    //" | tee cluster-info.yaml
```
>>>
Context after:
The output is similar to this:

----- UNIT 11 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using init phases with kubeadm
Type: code_block
Context before:
Some phases have unique flags, so if you want to have a look at the list of available options add `--help`, for example:
UNIT TEXT:
<<<
```shell
sudo kubeadm init phase control-plane controller-manager --help
```
>>>
Context after:
You can also use `--help` to see the list of sub-phases for a certain parent phase:

----- UNIT 12 -----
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

----- UNIT 13 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Securing your installation even more > Turning off public access to the cluster-info ConfigMap
Type: paragraph
Context before:
```shell
kubectl -n kube-public delete rolebinding kubeadm:bootstrap-signer-clusterinfo
```
UNIT TEXT:
<<<
These commands should be run after `kubeadm init` but before `kubeadm join`.
>>>

----- UNIT 14 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Default policies > Default deny all egress traffic
Type: paragraph
Context before:
[[codenew file="service/networking/network-policy-default-deny-egress.yaml"]]
UNIT TEXT:
<<<
This ensures that even pods that aren't selected by any other NetworkPolicy will not be allowed egress traffic. This policy does not
change the default ingress isolation behavior.
>>>

----- UNIT 15 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join
Type: paragraph
UNIT TEXT:
<<<
This command initializes a Kubernetes worker node and joins it to the cluster.
>>>
Context after:
[[include "generated/kubeadm_join.md"]]

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Securing your installation even more > Turning off public access to the cluster-info ConfigMap
Type: paragraph
UNIT TEXT:
<<<
In order to achieve the joining flow using the token as the only piece of validation information, a
 ConfigMap with some data needed for validation of the control-plane node's identity is exposed publicly by
default. While there is no private data in this ConfigMap, some users might wish to turn
it off regardless. Doing so will disable the ability to use the `--discovery-token` flag of the
`kubeadm join` flow. Here are the steps to do so:
>>>
Context after:
* Fetch the `cluster-info` file from the API Server:

----- UNIT 18 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > The join workflow
Type: list
Context before:
For control-plane nodes additional steps are performed:
UNIT TEXT:
<<<
1. Downloading certificates shared among control-plane nodes from the cluster
  (if explicitly requested by the user).

1. Generating control-plane component manifests, certificates and kubeconfig.

1. Adding new local etcd member.

1. Adding this node to the ClusterStatus of the kubeadm cluster.
>>>

----- UNIT 19 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery without CA pinning
Type: paragraph
Context before:
- Still protects against many network-level attacks.

- The token can be generated ahead of time and shared with the control-plane node and
  worker nodes, which can then bootstrap in parallel without coordination. This
  allows it to be used in many provisioning scenarios.
UNIT TEXT:
<<<
**Disadvantages:**
>>>
Context after:
- If an attacker is able to steal a bootstrap token via some vulnerability,
  they can use that token (along with network-level access) to impersonate the
  control-plane node to other bootstrapping nodes. This may or may not be an appropriate
  tradeoff in your environment.

----- UNIT 20 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using kubeadm init with a configuration file
Type: paragraph
Context before:
It's possible to configure `kubeadm init` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
Mixing `--config` with others flags may not be allowed in some cases.
UNIT TEXT:
<<<
The default configuration can be printed out using the
[kubeadm config print](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.
>>>
Context after:
If your configuration is not using the latest version it is **recommended** that you migrate using
the [kubeadm config migrate](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

----- UNIT 21 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > File or HTTPS-based discovery
Type: list
Context before:
**Example `kubeadm join` commands:**
UNIT TEXT:
<<<
- `kubeadm join --discovery-file path/to/file.conf` (local file)

- `kubeadm join --discovery-file https://url/file.conf` (remote HTTPS URL)
>>>
Context after:
**Advantages:**

----- UNIT 22 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs > kubeadm certs certificate-key
Type: paragraph
UNIT TEXT:
<<<
This command can be used to generate a new control-plane certificate key.
The key can be passed as `--certificate-key` to [`kubeadm init`](/docs/reference/setup-tools/kubeadm/kubeadm-init)
and [`kubeadm join`](/docs/reference/setup-tools/kubeadm/kubeadm-join)
to enable the automatic copy of certificates when joining additional control-plane nodes.
>>>

----- UNIT 23 -----
Page: reference/setup-tools/kubeadm/kubeadm-join-phase.md
Section: kubeadm join phase > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
* [kubeadm alpha](/docs/reference/setup-tools/kubeadm/kubeadm-alpha/) to try experimental functionality
>>>

----- UNIT 24 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using kubeadm join with a configuration file
Type: paragraph
Context before:
If your configuration is not using the latest version it is **recommended** that you migrate using
the [kubeadm config migrate](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.
UNIT TEXT:
<<<
For more information on the fields and usage of the configuration you can navigate to our API reference
page and pick a version from [the list](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm#pkg-subdirectories).
>>>

----- UNIT 25 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery with CA pinning
Type: code_block
Context before:
The CA key hash has the format `sha256:<hex_encoded_hash>`. By default, the hash value is returned in the `kubeadm join` command printed at the end of `kubeadm init` or in the output of `kubeadm token create --print-join-command`. It is in a standard format (see [RFC7469](https://tools.ietf.org/html/rfc7469#section-2.4)) and can also be calculated by 3rd party tools or provisioning systems. For example, using the OpenSSL CLI:
UNIT TEXT:
<<<
```shell
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | openssl dgst -sha256 -hex | sed 's/^.* //'
```
>>>
Context after:
**Example `kubeadm join` commands:**

----- UNIT 26 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using init phases with kubeadm
Type: code_block
Context before:
An example:
UNIT TEXT:
<<<
```shell
sudo kubeadm init phase control-plane all --config=configfile.yaml
sudo kubeadm init phase etcd local --config=configfile.yaml
# you can now modify the control plane and etcd manifest files
sudo kubeadm init --skip-phases=control-plane,etcd --config=configfile.yaml
```
>>>
Context after:
What this example would do is write the manifest files for the control plane and etcd in `/etc/kubernetes/manifests` based on the configuration in `configfile.yaml`. This allows you to modify the files and then skip these phases using `--skip-phases`. By calling the last command you will create a control plane node with the custom manifest files.

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery with CA pinning
Type: paragraph
Context before:
```shell
kubeadm join --discovery-token abcdef.1234567890abcdef --discovery-token-ca-cert-hash sha256:1234..cdef 1.2.3.4:6443
```
UNIT TEXT:
<<<
For control-plane nodes:
>>>
Context after:
```shell
kubeadm join --discovery-token abcdef.1234567890abcdef --discovery-token-ca-cert-hash sha256:1234..cdef --control-plane 1.2.3.4:6443
```

----- UNIT 28 -----
Page: tasks/administer-cluster/kubeadm/adding-windows-nodes.md
Section: Adding Windows nodes > Getting Started: Adding a Windows Node to Your Cluster > Joining a Windows worker node > Run `kubeadm` to join the node
Type: paragraph
UNIT TEXT:
<<<
Use the command that was given to you when you ran `kubeadm init` on a control plane host.
If you no longer have this command, or the token has expired, you can run `kubeadm token create --print-join-command`
(on a control plane host) to generate a new token and join command.
>>>

----- UNIT 29 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using kubeadm join with a configuration file
Type: paragraph
UNIT TEXT:
<<<
Caution:
The config file is still considered beta and may change in future versions.
>>>
Context after:
It's possible to configure `kubeadm join` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `JoinConfiguration` structure. Mixing `--config` with others flags may not be
allowed in some cases.

----- UNIT 30 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase
Type: paragraph
UNIT TEXT:
<<<
`kubeadm init phase` enables you to invoke atomic steps of the bootstrap process.
Hence, you can let kubeadm do some of the work and you can fill in the gaps
if you wish to apply customization.
>>>
Context after:
`kubeadm init phase` is consistent with the [kubeadm init workflow](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-workflow),
and behind the scene both use the same code.

----- UNIT 31 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery without CA pinning
Type: paragraph
Context before:
```shell
kubeadm join --token abcdef.1234567890abcdef --discovery-token-unsafe-skip-ca-verification 1.2.3.4:6443
```
UNIT TEXT:
<<<
**Advantages:**
>>>
Context after:
- Still protects against many network-level attacks.

- The token can be generated ahead of time and shared with the control-plane node and
  worker nodes, which can then bootstrap in parallel without coordination. This
  allows it to be used in many provisioning scenarios.

----- UNIT 32 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Uploading control-plane certificates to the cluster
Type: paragraph
Context before:
By adding the flag `--upload-certs` to `kubeadm init` you can temporary upload
the control-plane certificates to a Secret in the cluster. Please note that this Secret
will expire automatically after 2 hours. The certificates are encrypted using
a 32byte key that can be specified using `--certificate-key`. The same key can be used
to download the certificates when additional control-plane nodes are joining, by passing
`--control-plane` and `--certificate-key` to `kubeadm join`.
UNIT TEXT:
<<<
The following phase command can be used to re-upload the certificates after expiration:
>>>
Context after:
```shell
kubeadm init phase upload-certs --upload-certs --certificate-key=SOME_VALUE --config=SOME_YAML_FILE
```

----- UNIT 33 -----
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

----- UNIT 34 -----
Page: concepts/overview/components.md
Section: Kubernetes Components > What's next
Type: list
UNIT TEXT:
<<<
* Learn about [Nodes](/docs/concepts/architecture/nodes/)
* Learn about [Controllers](/docs/concepts/architecture/controller/)
* Learn about [kube-scheduler](/docs/concepts/scheduling-eviction/kube-scheduler/)
* Read etcd's official [documentation](https://etcd.io/docs/)
>>>

----- UNIT 35 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Init workflow
Type: paragraph
UNIT TEXT:
<<<
`kubeadm init` bootstraps a Kubernetes control-plane node by executing the
following steps:
>>>
Context after:
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apise

----- UNIT 36 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using init phases with kubeadm
Type: paragraph
Context before:
```shell
sudo kubeadm init phase control-plane --help
```
UNIT TEXT:
<<<
`kubeadm init` also exposes a flag called `--skip-phases` that can be used to skip certain phases. The flag accepts a list of phase names and the names can be taken from the above ordered list.
>>>
Context after:
An example:

----- UNIT 37 -----
Page: reference/setup-tools/kubeadm/_index.md
Section: Kubeadm > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join) to bootstrap a Kubernetes worker node and join it to the cluster
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade) to upgrade a Kubernetes cluster to a newer version
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config) if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token) to manage tokens for `kubeadm join`
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
* [kubeadm version](/docs/reference/setup-tools/kubeadm/kubeadm-version) to print the kubeadm version
* [kubeadm alpha](/docs/reference/setup-tools/kubeadm/kubeadm-alpha) to preview a set of features made available for gathering feedback from the community
>>>

----- UNIT 38 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust
Type: paragraph
UNIT TEXT:
<<<
The kubeadm discovery has several options, each with security tradeoffs.
The right method for your environment depends on how you provision nodes and the
security expectations you have about your network and node lifecycles.
>>>

----- UNIT 39 -----
Page: tasks/debug-application-cluster/crictl.md
Section: Debugging Kubernetes nodes with crictl > Example crictl commands > List containers
Type: code_block
Context before:
The output is similar to this:
UNIT TEXT:
<<<
```
CONTAINER ID        IMAGE                                                                                                             CREATED             STATE               NAME                       ATTEMPT
1f73f2d81bf98       busybox@sha256:141c253bc4c3fd0a201d32dc1f493bcf3fff003b6df416dea4f41046e0f37d47                                   7 minutes ago       Running             sh                         1
9c5951df22c78       busybox@sha256:141c253bc4c3fd0a201d32dc1f493bcf3fff003b6df416dea4f41046e0f37d47                                   8 minutes ago       Exited              sh                         0
87d3992f84f74       nginx@sha256:d0a8828cccb73397acb0073bf34f4d7d8aa315263f1e7806bf8c55d8ac139d5f                                     8 minutes ago       Running             nginx                      0
1941fb4da154f       k8s-gcrio.azureedge.net/hyperkube-amd64@sha256:00d814b1f7763f4ab5be80c58e98140dfc69df107f253d7fdd714b30a714260a   18 hours ago        Running             kube-proxy                 0
```
>>>
Context after:
List running containers:

----- UNIT 40 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Running kubeadm without an internet connection
Type: paragraph
Context before:
For running kubeadm without an internet connection you have to pre-pull the required control-plane images.
UNIT TEXT:
<<<
You can list and pull the images using the `kubeadm config images` sub-command:
>>>
Context after:
```shell
kubeadm config images list
kubeadm config images pull
```

Now answer with 40 JSON lines, n = 1..40.