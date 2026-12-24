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
{"batch": "batch_052", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_052". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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

----- UNIT 2 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Considerations about apiserver-advertise-address and ControlPlaneEndpoint
Type: paragraph
Context before:
`--control-plane-endpoint` allows both IP addresses and DNS names that can map to IP addresses.
Please contact your network administrator to evaluate possible solutions with respect to such mapping.
UNIT TEXT:
<<<
Here is an example mapping:
>>>
Context after:
```
192.168.0.102 cluster-endpoint
```

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Discovery cluster-info
Type: paragraph
UNIT TEXT:
<<<
There are 2 main schemes for discovery. The first is to use a shared token along with the IP address of the API server.
The second is to provide a file (that is a subset of the standard kubeconfig file).
>>>

----- UNIT 4 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up
Type: paragraph
UNIT TEXT:
<<<
If you used disposable servers for your cluster, for testing, you can
switch those off and do no further clean up. You can use
`kubectl config delete-cluster` to delete your local references to the
cluster.
>>>
Context after:
However, if you want to deprovision your cluster more cleanly, you should
first [drain the node](/docs/reference/generated/kubectl/kubectl-commands#drain)
and make sure that the node is empty, then deconfigure the node.

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Running kubeadm without an internet connection
Type: paragraph
UNIT TEXT:
<<<
For running kubeadm without an internet connection you have to pre-pull the required control-plane images.
>>>
Context after:
You can list and pull the images using the `kubeadm config images` sub-command:

----- UNIT 6 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Objectives
Type: list
UNIT TEXT:
<<<
* Install a single control-plane Kubernetes cluster
* Install a Pod network on the cluster so that your Pods can
  talk to each other
>>>

----- UNIT 7 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design
Type: paragraph
Context before:
This is split into discovery (having the Node trust the Kubernetes Master) and TLS bootstrap (having the Kubernetes Master trust the Node).
UNIT TEXT:
<<<
see [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) or the corresponding [design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/cluster-lifecycle/bootstrap-discovery.md).
>>>

----- UNIT 8 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Uploading control-plane certificates to the cluster
Type: paragraph
UNIT TEXT:
<<<
By adding the flag `--upload-certs` to `kubeadm init` you can temporary upload
the control-plane certificates to a Secret in the cluster. Please note that this Secret
will expire automatically after 2 hours. The certificates are encrypted using
a 32byte key that can be specified using `--certificate-key`. The same key can be used
to download the certificates when additional control-plane nodes are joining, by passing
`--control-plane` and `--certificate-key` to `kubeadm join`.
>>>
Context after:
The following phase command can be used to re-upload the certificates after expiration:

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using init phases with kubeadm
Type: code_block
Context before:
You can also use `--help` to see the list of sub-phases for a certain parent phase:
UNIT TEXT:
<<<
```shell
sudo kubeadm init phase control-plane --help
```
>>>
Context after:
`kubeadm init` also exposes a flag called `--skip-phases` that can be used to skip certain phases. The flag accepts a list of phase names and the names can be taken from the above ordered list.

----- UNIT 10 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: code_block
Context before:
By default, tokens expire after 24 hours. If you are joining a node to the cluster after the current token has expired,
you can create a new token by running the following command on the control-plane node:
UNIT TEXT:
<<<
```bash
kubeadm token create
```
>>>
Context after:
The output is similar to this:

----- UNIT 11 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Limitations > Cluster resilience
Type: paragraph
Context before:
The cluster created here has a single control-plane node, with a single etcd database
running on it. This means that if the control-plane node fails, your cluster may lose
data and may need to be recreated from scratch.
UNIT TEXT:
<<<
Workarounds:
>>>
Context after:
* Regularly [back up etcd](https://coreos.com/etcd/docs/latest/admin_guide.html). The
  etcd data directory configured by kubeadm is at `/var/lib/etcd` on the control-plane node.

* Use multiple control-plane nodes. You can read
  [Options for Highly Available topology](/docs/setup/production-environment/tools/kubeadm/ha-topology/) to pick a cluster
  topology that provides [high-availability](/docs/setup/production-environment/tools/kubeadm/high-availability/).

----- UNIT 12 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up > Remove the node
Type: paragraph
Context before:
```bash
kubectl delete node <node name>
```
UNIT TEXT:
<<<
If you wish to start over simply run `kubeadm init` or `kubeadm join` with the
appropriate arguments.
>>>

----- UNIT 13 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up > Clean up the control plane
Type: paragraph
Context before:
You can use `kubeadm reset` on the control plane host to trigger a best-effort
clean up.
UNIT TEXT:
<<<
See the [`kubeadm reset`](/docs/reference/setup-tools/kubeadm/kubeadm-reset/)
reference documentation for more information about this subcommand and its
options.
>>>

----- UNIT 14 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Limitations > Cluster resilience
Type: paragraph
UNIT TEXT:
<<<
The cluster created here has a single control-plane node, with a single etcd database
running on it. This means that if the control-plane node fails, your cluster may lose
data and may need to be recreated from scratch.
>>>
Context after:
Workarounds:

----- UNIT 15 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate the necessary certificates
Type: paragraph
UNIT TEXT:
<<<
Kubeadm generates certificate and private key pairs for different purposes:
>>>
Context after:
- A self signed certificate authority for the Kubernetes cluster saved into `ca.crt` file and `ca.key` private key file
 - A serving certificate for the API server, generated using `ca.crt` as the CA, and saved into `apiserver.crt` file with
   its private key `apiserver.key`. This certificate should contain following alternative names:
     - The Kubernetes service's internal clusterIP (the first address in the services CIDR, e.g. `10.96.0.1` if service subnet is `10.96.0.0/12`)
     - Kubernetes DNS names, e.g. `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `c

----- UNIT 16 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up > Clean up the control plane
Type: paragraph
UNIT TEXT:
<<<
You can use `kubeadm reset` on the control plane host to trigger a best-effort
clean up.
>>>
Context after:
See the [`kubeadm reset`](/docs/reference/setup-tools/kubeadm/kubeadm-reset/)
reference documentation for more information about this subcommand and its
options.

----- UNIT 17 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining
Type: paragraph
Context before:
Kubeadm uses [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) for joining new nodes to an
existing cluster; for more details see also [design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/cluster-lifecycle/bootstrap-discovery.md).
UNIT TEXT:
<<<
`kubeadm init` ensures that everything is properly configured for this process, and this includes following steps as well as
setting API server and controller flags as already described in previous paragraphs.
Please note that:
>>>
Context after:
1. TLS bootstrapping for nodes can be configured with the [`kubeadm init phase bootstrap-token`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-bootstrap-token)
   command, executing all the configuration steps described in following paragraphs; alternatively, each step can be invoked individually

----- UNIT 18 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Preflight checks
Type: paragraph
Context before:
ng] if connection to Pods subnet goes through proxy (only first address checked)
- If external etcd is provided:
  - [Error] if etcd version is older than the minimum required version
  - [Error] if etcd certificates or keys are specified, but not provided
- If external etcd is NOT provided (and thus local etcd will be installed):
  - [Error] if ports 2379 is used
  - [Error] if Etcd.DataDir folder already exists and it is not empty
- If authorization mode is ABAC:
  - [Error] if abac_policy.json does not exist
- If authorization mode is WebHook
  - [Error] if webhook_authz.conf does not exist
UNIT TEXT:
<<<
Please note that:
>>>
Context after:
1. Preflight checks can be invoked individually with the [`kubeadm init phase preflight`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-preflight) command

----- UNIT 19 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate static Pod manifest for local etcd
Type: paragraph
UNIT TEXT:
<<<
If the user specified an external etcd this step will be skipped, otherwise kubeadm generates a static Pod manifest file for creating
a local etcd instance running in a Pod with following attributes:
>>>
Context after:
- listen on `localhost:2379` and use `HostNetwork=true`
- make a `hostPath` mount out from the `dataDir` to the host's filesystem
- Any extra flags specified by the user

----- UNIT 20 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Wait for the control plane to come up
Type: paragraph
UNIT TEXT:
<<<
kubeadm waits (upto 4m0s) until `localhost:6443/healthz` (kube-apiserver liveness) returns `ok`. However in order to detect
deadlock conditions, kubeadm fails fast if `localhost:10255/healthz` (kubelet liveness) or
`localhost:10255/healthz/syncloop` (kubelet readiness) don't return `ok` within 40s and 60s respectively.
>>>
Context after:
kubeadm relies on the kubelet to pull the control plane images and run them properly as static Pods.
After the control plane is up, kubeadm completes the tasks described in following paragraphs.

----- UNIT 21 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm
Type: paragraph
UNIT TEXT:
<<<
<img src="https://raw.githubusercontent.com/kubernetes/kubeadm/master/logos/stacked/color/kubeadm-stacked-color.png" align="right" width="150px">Creating a minimum viable Kubernetes cluster that conforms to best practices. In fact, you can use `kubeadm` to set up a cluster that will pass the [Kubernetes Conformance tests](https://kubernetes.io/blog/2017/10/software-conformance-certification).
`kubeadm` also supports other cluster
lifecycle functions, such as [bootstrap tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and cluster upgrades.
>>>
Context after:
The `kubeadm` tool is good if you need:

----- UNIT 22 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Limitations > Platform compatibility
Type: paragraph
Context before:
Multiplatform container images for the control plane and addons are also supported since v1.12.
UNIT TEXT:
<<<
Only some of the network providers offer solutions for all platforms. Please consult the list of
network providers above or the documentation from each provider to figure out whether the provider
supports your chosen platform.
>>>

----- UNIT 23 -----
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

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate the necessary certificates
Type: list
Context before:
Kubeadm generates certificate and private key pairs for different purposes:
UNIT TEXT:
<<<
- A self signed certificate authority for the Kubernetes cluster saved into `ca.crt` file and `ca.key` private key file
 - A serving certificate for the API server, generated using `ca.crt` as the CA, and saved into `apiserver.crt` file with
   its private key `apiserver.key`. This certificate should contain following alternative names:
     - The Kubernetes service's internal clusterIP (the first address in the services CIDR, e.g. `10.96.0.1` if service subnet is `10.96.0.0/12`)
     - Kubernetes DNS names, e.g. `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `cluster.local`, plus default DNS names `kubernetes.default.svc`, `kubernetes.default`, `kubernetes`
     - The node-name
     - The `--apiserver-advertise-address`
     - Additional alternative names specified by the user
 - A client certificate for the API server to connect to the kubelets securely, generated using `ca.crt` as the CA and saved into
   `apiserver-kubelet-client.crt` file with its private key `apiserver-kubelet-client.key`.
   This certificate should be in the `system:masters` organization
 - A private key for signing ServiceAccount Tokens saved into `sa.key` file along with its public key `sa.pub`
 - A certificate authority for the front proxy saved into `front-proxy-ca.crt` file with its key `front-proxy-ca.key`
 - A client cert for the front proxy client, generate using `front-proxy-ca.crt` as the CA and saved into `front-proxy-client.crt` file
   with its private key`front-proxy-client.key`
>>>
Context after:
Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.

----- UNIT 26 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing a Pod network add-on
Type: paragraph
UNIT TEXT:
<<<
Caution:
This section contains important information about networking setup and
deployment order.
Read all of this advice carefully before proceeding.
>>>
Context after:
**You must deploy a
Container Network Interface
(CNI) based Pod network add-on so that your Pods can communicate with each other.
Cluster DNS (CoreDNS) will not start up before a network is installed.**

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design
Type: paragraph
Context before:
Similarly to `kubeadm init`, also `kubeadm join` internal workflow consists of a sequence of atomic work tasks to perform.
UNIT TEXT:
<<<
This is split into discovery (having the Node trust the Kubernetes Master) and TLS bootstrap (having the Kubernetes Master trust the Node).
>>>
Context after:
see [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) or the corresponding [design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/cluster-lifecycle/bootstrap-discovery.md).

----- UNIT 28 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: paragraph
Context before:
```console
TOKEN                    TTL  EXPIRES              USAGES           DESCRIPTION            EXTRA GROUPS
8ewj1p.9r9hcjoqgajrj4gi  23h  2018-06-12T02:51:28Z authentication,  The default bootstrap  system:
                                                   signing          token generated by     bootstrappers:
                                                                    'kubeadm init'.        kubeadm:
                                                                                           default-node-token
```
UNIT TEXT:
<<<
By default, tokens expire after 24 hours. If you are joining a node to the cluster after the current token has expired,
you can create a new token by running the following command on the control-plane node:
>>>
Context after:
```bash
kubeadm token create
```

----- UNIT 29 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Version skew policy
Type: paragraph
Context before:
The `kubeadm` tool of version v[[skew]] may deploy clusters with a control plane of version v[[skew]] or v[[skew]].
`kubeadm` v[[skew]] can also upgrade an existing kubeadm-created cluster of version v[[skew]].
UNIT TEXT:
<<<
Due to that we can't see into the future, kubeadm CLI v[[skew]] may or may not be able to deploy v[[skew]] clusters.
>>>
Context after:
These resources provide more information on supported version skew between kubelets and the control plane, and other Kubernetes components:

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate the necessary certificates
Type: paragraph
Context before:
rt` as the CA and saved into
   `apiserver-kubelet-client.crt` file with its private key `apiserver-kubelet-client.key`.
   This certificate should be in the `system:masters` organization
 - A private key for signing ServiceAccount Tokens saved into `sa.key` file along with its public key `sa.pub`
 - A certificate authority for the front proxy saved into `front-proxy-ca.crt` file with its key `front-proxy-ca.key`
 - A client cert for the front proxy client, generate using `front-proxy-ca.crt` as the CA and saved into `front-proxy-client.crt` file
   with its private key`front-proxy-client.key`
UNIT TEXT:
<<<
Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.
>>>
Context after:
Please note that:

----- UNIT 32 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: paragraph
Context before:
```bash
kubeadm join --token <token> <control-plane-host>:<control-plane-port> --discovery-token-ca-cert-hash sha256:<hash>
```
UNIT TEXT:
<<<
If you do not have the token, you can get it by running the following command on the control-plane node:
>>>
Context after:
```bash
kubeadm token list
```

----- UNIT 33 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Preflight checks
Type: paragraph
UNIT TEXT:
<<<
`kubeadm` executes a set of preflight checks before starting the join, with the aim to verify preconditions and avoid common
cluster startup problems.
>>>
Context after:
Please note that:

----- UNIT 34 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Allow joining nodes to call CSR API
Type: paragraph
Context before:
Kubeadm ensures that users in `system:bootstrappers:kubeadm:default-node-token` group are able to access the certificate signing API.
UNIT TEXT:
<<<
This is implemented by creating a ClusterRoleBinding named `kubeadm:kubelet-bootstrap` between the group above and the default
RBAC role `system:node-bootstrapper`.
>>>

----- UNIT 35 -----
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

----- UNIT 36 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > How certificates are used by your cluster
Type: list
Context before:
Kubernetes requires PKI for the following operations:
UNIT TEXT:
<<<
* Client certificates for the kubelet to authenticate to the API server
* Server certificate for the API server endpoint
* Client certificates for administrators of the cluster to authenticate to the API server
* Client certificates for the API server to talk to the kubelets
* Client certificate for the API server to talk to etcd
* Client certificate/kubeconfig for the controller manager to talk to the API server
* Client certificate/kubeconfig for the scheduler to talk to the API server.
* Client and server certificates for the [front-proxy](/docs/tasks/extend-kubernetes/configure-aggregation-layer/)
>>>
Context after:
Note:
`front-proxy` certificates are required only if you run kube-proxy to support [an extension API server](/docs/tasks/extend-kubernetes/setup-extension-api-server/).

----- UNIT 37 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: paragraph
UNIT TEXT:
<<<
The nodes are where your workloads (containers and Pods, etc) run. To add new nodes to your cluster do the following for each machine:
>>>
Context after:
* SSH to the machine
* Become root (e.g. `sudo su -`)
* Run the command that was output by `kubeadm init`. For example:

----- UNIT 38 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up > Remove the node
Type: paragraph
Context before:
```bash
iptables -F && iptables -t nat -F && iptables -t mangle -F && iptables -X
```
UNIT TEXT:
<<<
If you want to reset the IPVS tables, you must run the following command:
>>>
Context after:
```bash
ipvsadm -C
```

----- UNIT 39 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Control plane node isolation
Type: paragraph
UNIT TEXT:
<<<
By default, your cluster will not schedule Pods on the control-plane node for security
reasons. If you want to be able to schedule Pods on the control-plane node, for example for a
single-machine Kubernetes cluster for development, run:
>>>
Context after:
```bash
kubectl taint nodes --all node-role.kubernetes.io/master-
```

----- UNIT 40 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Use kubeadm with CRI runtimes
Type: paragraph
UNIT TEXT:
<<<
By default kubeadm attempts to detect your container runtime. For more details on this detection, see
the [kubeadm CRI installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).
>>>

Now answer with 40 JSON lines, n = 1..40.