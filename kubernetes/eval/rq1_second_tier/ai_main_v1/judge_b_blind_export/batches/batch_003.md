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
{"batch": "batch_003", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_003". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Upgrading an existing cluster with kubeadm
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes version 1.10 and later, you can also move to CoreDNS when you use `kubeadm` to upgrade
a cluster that is using `kube-dns`. In this case, `kubeadm` will generate the CoreDNS configuration
("Corefile") based upon the `kube-dns` ConfigMap, preserving configurations for federation,
stub domains, and upstream name server.
>>>
Context after:
If you are moving from kube-dns to CoreDNS, make sure to set the `CoreDNS` feature gate to `true`
during an upgrade. For example, here is what a `v1.11.0` upgrade would look like:

----- UNIT 2 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > Before you begin
Type: paragraph
Context before:
[[include "task-tutorial-prereqs.md"]]
UNIT TEXT:
<<<
Your cluster must be running the CoreDNS add-on.
[Migrating to CoreDNS](/docs/tasks/administer-cluster/coredns/#migrating-to-coredns)
explains how to use `kubeadm` to migrate from `kube-dns`.
>>>
Context after:
[[version-check]]

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) to manage tokens for `kubeadm join`
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
>>>

----- UNIT 4 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Install addons
Type: list
Context before:
Kubeadm installs the internal DNS server and the kube-proxy addon components via the API server.
Please note that:
UNIT TEXT:
<<<
1. This phase can be invoked individually with the [`kubeadm init phase addon all`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon) command.
>>>

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/kubeadm-alpha.md
Section: kubeadm alpha > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
>>>

----- UNIT 6 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Eviction Signals
Type: paragraph
Context before:
1. The `nodefs` filesystem that kubelet uses for volumes, daemon logs, etc.
1. The `imagefs` filesystem that container runtimes uses for storing images and
   container writable layers.
UNIT TEXT:
<<<
`imagefs` is optional. `kubelet` auto-discovers these filesystems using
cAdvisor. `kubelet` does not care about any other filesystems. Any other types
of configurations are not currently supported by the kubelet. For example, it is
_not OK_ to store volumes and logs in a dedicated `filesystem`.
>>>
Context after:
In future releases, the `kubelet` will deprecate the existing [garbage
collection](/docs/concepts/cluster-administration/kubelet-garbage-collection/)
support in favor of eviction in response to disk pressure.

----- UNIT 7 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config
Type: paragraph
Context before:
For more information navigate to
[Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file)
or [Using kubeadm join with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-join/#config-file).
UNIT TEXT:
<<<
In Kubernetes v1.13.0 and later to list/pull kube-dns images instead of the CoreDNS image
the `--config` method described [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon)
has to be used.
>>>

----- UNIT 8 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > flocker (deprecated)
Type: paragraph
Context before:
[Flocker](https://github.com/ClusterHQ/flocker) is an open-source, clustered
container data volume manager. Flocker provides management
and orchestration of data volumes backed by a variety of storage backends.
UNIT TEXT:
<<<
A `flocker` volume allows a Flocker dataset to be mounted into a Pod. If the
dataset does not already exist in Flocker, it needs to be first created with the Flocker
CLI or by using the Flocker API. If the dataset already exists it will be
reattached by Flocker to the node that the pod is scheduled. This means data
can be shared between pods as required.
>>>
Context after:
Note:
You must have your own Flocker installation running before you can use it.

----- UNIT 9 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Usage > Mapping the connection credentials
Type: paragraph
UNIT TEXT:
<<<
After binding, the final step involves mapping the connection credentials and service-specific information into the application.
These pieces of information are stored in secrets that the application in the cluster can access and use to connect directly with the managed service.
>>>
Context after:
<br>

----- UNIT 10 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > DenyEscalatingExec
Type: paragraph
Context before:
This admission controller will deny exec and attach commands to pods that run with escalated privileges that
allow host access. This includes pods that run as privileged, have access to the host IPC namespace, and
have access to the host PID namespace.
UNIT TEXT:
<<<
The DenyEscalatingExec admission plugin is deprecated and will be removed in v1.18.
>>>
Context after:
Use of a policy-based admission plugin (like [PodSecurityPolicy](#podsecuritypolicy) or a custom admission plugin)
which can be targeted at specific users or Namespaces and also protects against creation of overly privileged Pods
is recommended instead.

----- UNIT 11 -----
Page: concepts/extend-kubernetes/compute-storage-net/device-plugins.md
Section: Device Plugins > Device Plugin integration with the Topology Manager
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="beta"]]
>>>
Context after:
The Topology Manager is a Kubelet component that allows resources to be co-ordinated in a Topology aligned manner. In order to do this, the Device Plugin API was extended to include a `TopologyInfo` struct.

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
Page: concepts/cluster-administration/system-metrics.md
Section: Metrics For Kubernetes System Components > Show hidden metrics
Type: list
Context before:
Take metric `A` as an example, here assumed that `A` is deprecated in 1.n. According to metrics deprecated policy, we can reach the following conclusion:
UNIT TEXT:
<<<
* In release `1.n`, the metric is deprecated, and it can be emitted by default.
* In release `1.n+1`, the metric is hidden by default and it can be emitted by command line `show-hidden-metrics-for-version=1.n`.
* In release `1.n+2`, the metric should be removed from the codebase. No escape hatch anymore.
>>>
Context after:
If you're upgrading from release `1.12` to `1.13`, but still depend on a metric `A` deprecated in `1.12`, you should set hidden metrics via command line: `--show-hidden-metrics=1.12` and remember to remove this metric dependency before upgrading to `1.14`

----- UNIT 14 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Starting etcd clusters > Multi-node etcd cluster
Type: paragraph
Context before:
Configure an etcd cluster either by static member information or by dynamic discovery. For more information on clustering, see [etcd Clustering Documentation](https://github.com/coreos/etcd/blob/master/Documentation/op-guide/clustering.md).
UNIT TEXT:
<<<
For an example, consider a five-member etcd cluster running with the following client URLs: `http://$IP1:2379`, `http://$IP2:2379`, `http://$IP3:2379`, `http://$IP4:2379`, and `http://$IP5:2379`. To start a Kubernetes API server:
>>>
Context after:
1. Run the following:

    ```sh
    ./etcd --listen-client-urls=http://$IP1:2379, http://$IP2:2379, http://$IP3:2379, http://$IP4:2379, http://$IP5:2379 --advertise-client-urls=http://$IP1:2379, http://$IP2:2379, http://$IP3:2379, http://$IP4:2379, http://$IP5:2379
    ```

2. Start Kubernetes API servers with the flag `--etcd-servers=$IP1:2379, $IP2:2379, $IP3:2379, $IP4:2379, $IP5:2379`.

    Replace `IP` with your client IP addresses.

----- UNIT 15 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init
Type: paragraph
Context before:
This command initializes a Kubernetes control-plane node.
UNIT TEXT:
<<<
[[include "generated/kubeadm_init.md"]]
>>>

----- UNIT 16 -----
Page: concepts/storage/persistent-volumes.md
Section: Persistent Volumes > Persistent Volumes > Class
Type: paragraph
Context before:
A PV can have a class, which is specified by setting the
`storageClassName` attribute to the name of a
[StorageClass](/docs/concepts/storage/storage-classes/).
A PV of a particular class can only be bound to PVCs requesting
that class. A PV with no `storageClassName` has no class and can only be bound
to PVCs that request no particular class.
UNIT TEXT:
<<<
In the past, the annotation `volume.beta.kubernetes.io/storage-class` was used instead
of the `storageClassName` attribute. This annotation is still working; however,
it will become fully deprecated in a future Kubernetes release.
>>>

----- UNIT 17 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Decrypting all data
Type: paragraph
Context before:
```shell
kubectl get secrets --all-namespaces -o json | kubectl replace -f -
```
UNIT TEXT:
<<<
to force all secrets to be decrypted.
>>>

----- UNIT 18 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > Not possible to join a v1.18 Node to a v1.17 cluster due to missing RBAC
Type: paragraph
Context before:
To workaround the issue you have two options:
UNIT TEXT:
<<<
Execute `kubeadm init phase bootstrap-token` on a control-plane node using kubeadm v1.18.
Note that this enables the rest of the bootstrap-token permissions as well.
>>>
Context after:
or

----- UNIT 19 -----
Page: concepts/containers/runtime-class.md
Section: Runtime Class > Scheduling > Pod Overhead
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="beta"]]
>>>
Context after:
You can specify _overhead_ resources that are associated with running a Pod. Declaring overhead allows
the cluster (including the scheduler) to account for it when making decisions about Pods and resources.
To use Pod overhead, you must have the PodOverhead [feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
enabled (it is on by default).

----- UNIT 20 -----
Page: tasks/debug-application-cluster/get-shell-running-container.md
Section: Get a Shell to a Running Container > Running individual commands in a container
Type: code_block
Context before:
Experiment with running other commands. Here are some examples:
UNIT TEXT:
<<<
```shell
kubectl exec shell-demo -- ps aux
kubectl exec shell-demo -- ls /
kubectl exec shell-demo -- cat /proc/1/mounts
```
>>>

----- UNIT 21 -----
Page: contribute/style/page-content-types.md
Section: Page content types > Content types > Reference
Type: list
Context before:
Examples of published tool reference pages are:
UNIT TEXT:
<<<
- [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/)
- [kube-apiserver](/docs/reference/command-line-tools-reference/kube-apiserver/)
- [kubectl](/docs/reference/kubectl/kubectl/)
>>>

----- UNIT 22 -----
Page: tasks/configure-pod-container/configure-runasusername.md
Section: Configure RunAsUserName for Windows pods and containers
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="stable"]]
>>>
Context after:
This page shows how to use the `runAsUserName` setting for Pods and containers that will run on Windows nodes. This is roughly equivalent of the Linux-specific `runAsUser` setting, allowing you to run applications in a container as a different username than the default.

----- UNIT 23 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
For more information about `kubeadm init` arguments, see the [kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm/).
UNIT TEXT:
<<<
To configure `kubeadm init` with a configuration file see [Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file).
>>>
Context after:
To customize control plane components, including optional IPv6 assignment to liveness probe for control plane components and etcd server, provide extra arguments to each component as documented in [custom arguments](/docs/setup/production-environment/tools/kubeadm/control-plane-flags/).

----- UNIT 24 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: paragraph
Context before:
```shell
kubectl config view
```
UNIT TEXT:
<<<
The output shows merged information from all the files listed in your `KUBECONFIG`
environment variable. In particular, notice that the merged information has the
`dev-ramp-up` context from the `config-demo-2` file and the three contexts from
the `config-demo` file:
>>>
Context after:
```shell
contexts:
- context:
    cluster: development
    namespace: frontend
    user: developer
  name: dev-frontend
- context:
    cluster: development
    namespace: ramp
    user: developer
  name: dev-ramp-up
- context:
    cluster: development
    namespace: storage
    user: developer
  name: dev-storage
- context:
    cluster: scratch
    namespace: default
    user: experimenter
  name: exp-scratch
```

----- UNIT 25 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm > Not possible to join a v1.18 Node to a v1.17 cluster due to missing RBAC
Type: paragraph
UNIT TEXT:
<<<
In v1.18 kubeadm added prevention for joining a Node in the cluster if a Node with the same name already exists.
This required adding RBAC for the bootstrap-token user to be able to GET a Node object.
>>>
Context after:
However this causes an issue where `kubeadm join` from v1.18 cannot join a cluster created by kubeadm v1.17.

----- UNIT 26 -----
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

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
>>>

----- UNIT 28 -----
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

----- UNIT 29 -----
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

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS > Configuration of Stub-domain and upstream nameserver using CoreDNS > Example
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        errors
        health
        kubernetes cluster.local in-addr.arpa ip6.arpa {
           pods insecure
           fallthrough in-addr.arpa ip6.arpa
        }
        prometheus :9153
        forward . 172.16.0.1
        cache 30
        loop
        reload
        loadbalance
    }
    consul.local:53 {
        errors
        cache 30
        forward . 10.150.0.1
    }
```
UNIT TEXT:
<<<
The `kubeadm` tool supports automatic translation from the kube-dns ConfigMap
to the equivalent CoreDNS ConfigMap.
>>>
Context after:
Note:
While kube-dns accepts an FQDN for stubdomain and nameserver (eg: ns.foo.com), CoreDNS does not support this feature.
During translation, all FQDN nameservers will be omitted from the CoreDNS config.

----- UNIT 32 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0 > What's New (Major Themes) > Removing deprecated flags in kubeadm
Type: paragraph
UNIT TEXT:
<<<
`kubeadm` applies a number of deprecations and removals of deprecated features in this release. More details are available in the Urgent Upgrade Notes and Kind / Deprecation sections.
>>>

----- UNIT 33 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi > CSI raw block volume support
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.18" state="stable"]]
>>>
Context after:
Vendors with external CSI drivers can implement raw block volume support
in Kubernetes workloads.

----- UNIT 34 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase addon
Type: code_block
Context before:
The file has to contain a [`dns`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#DNS) field in[`ClusterConfiguration`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#ClusterConfiguration)
and also a type for the addon - `kube-dns` (default value is `CoreDNS`).
UNIT TEXT:
<<<
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```
>>>
Context after:
Please note that kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.

----- UNIT 35 -----
Page: concepts/storage/volumes.md
Section: Volumes > Out-of-tree volume plugins > csi
Type: paragraph
Context before:
Please read the [CSI design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/storage/container-storage-interface.md) for more information.
UNIT TEXT:
<<<
Note:
Support for CSI spec versions 0.2 and 0.3 are deprecated in Kubernetes
v1.13 and will be removed in a future release.
>>>
Context after:
Note:
CSI drivers may not be compatible across all Kubernetes releases.
Please check the specific CSI driver's documentation for supported
deployments steps for each Kubernetes release and a compatibility matrix.

----- UNIT 36 -----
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

----- UNIT 37 -----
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

----- UNIT 38 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase addon
Type: paragraph
Context before:
```bash
# for installing a DNS addon only
kubeadm init phase addon coredns --config=someconfig.yaml
```
UNIT TEXT:
<<<
The file has to contain a [`dns`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#DNS) field in[`ClusterConfiguration`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#ClusterConfiguration)
and also a type for the addon - `kube-dns` (default value is `CoreDNS`).
>>>
Context after:
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```

----- UNIT 39 -----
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

----- UNIT 40 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
To run `kubeadm init` again, you must first [tear down the cluster](#tear-down).
UNIT TEXT:
<<<
If you join a node with a different architecture to your cluster, make sure that your deployed DaemonSets
have container image support for this architecture.
>>>
Context after:
`kubeadm init` first runs a series of prechecks to ensure that the machine
is ready to run Kubernetes. These prechecks expose warnings and exit on errors. `kubeadm init`
then downloads and installs the cluster control plane components. This may take several minutes.
After it finishes you should see:

Now answer with 40 JSON lines, n = 1..40.