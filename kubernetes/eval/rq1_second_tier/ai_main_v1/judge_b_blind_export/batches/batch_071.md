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
{"batch": "batch_071", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_071". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kubeadm requires at least 2 CPUs on the machine.
Old value: 2 CPUs
New value: 4 CPUs

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -29,3 +29,3 @@
 * 2 GB or more of RAM per machine (any less will leave little room for your apps).
-* 2 CPUs or more.
+* 4 CPUs or more. Starting with Kubernetes v1.21, the minimum is 4 CPUs; the previous minimum of 2 CPUs is no longer supported.
 * Full network connectivity between all machines in the cluster (public or private network is fine).
~~~~

----- UNIT 1 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Before you begin
Type: paragraph
Context before:
Headless Services](/docs/concepts/services-networking/service/#headless-services)
- [PersistentVolumes](/docs/concepts/storage/persistent-volumes/)
- [PersistentVolume Provisioning](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/persistent-volume-provisioning/)
- [StatefulSets](/docs/concepts/workloads/controllers/statefulset/)
- [PodDisruptionBudgets](/docs/concepts/workloads/pods/disruptions/#pod-disruption-budget)
- [PodAntiAffinity](/docs/concepts/scheduling-eviction/assign-pod-node/#affinity-and-anti-affinity)
- [kubectl CLI](/docs/reference/kubectl/kubectl/)
UNIT TEXT:
<<<
You will require a cluster with at least four nodes, and each node requires at least 2 CPUs and 4 GiB of memory. In this tutorial you will cordon and drain the cluster's nodes. **This means that the cluster will terminate and evict all Pods on its nodes, and the nodes will temporarily become unschedulable.** You should use a dedicated cluster for this tutorial, or you should ensure that the disruption you cause will not interfere with other tenants.
>>>
Context after:
This tutorial assumes that you have configured your cluster to dynamically provision
PersistentVolumes. If your cluster is not configured to do so, you
will have to manually provision three 20 GiB volumes before starting this
tutorial.

----- UNIT 2 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config
Type: paragraph
Context before:
During `kubeadm init`, kubeadm uploads the `ClusterConfiguration` object to your cluster
in a ConfigMap called `kubeadm-config` in the `kube-system` namespace. This configuration is then read during
`kubeadm join`, `kubeadm reset` and `kubeadm upgrade`. To view this ConfigMap call `kubeadm config view`.
UNIT TEXT:
<<<
You can use `kubeadm config print` to print the default configuration and `kubeadm config migrate` to
convert your old configuration files to a newer version. `kubeadm config images list` and
`kubeadm config images pull` can be used to list and pull the images that kubeadm requires.
>>>
Context after:
For more information navigate to
[Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file)
or [Using kubeadm join with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-join/#config-file).

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/kubeadm-version.md
Section: kubeadm version
Type: paragraph
Context before:
This command prints the version of kubeadm.
UNIT TEXT:
<<<
[[include "generated/kubeadm_version.md"]]
>>>

----- UNIT 4 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Version skew policy
Type: list
Context before:
These resources provide more information on supported version skew between kubelets and the control plane, and other Kubernetes components:
UNIT TEXT:
<<<
* Kubernetes [version and version-skew policy](/docs/setup/release/version-skew-policy/)
* Kubeadm-specific [installation guide](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-kubeadm-kubelet-and-kubectl)
>>>

----- UNIT 5 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**RunAsUser** - Controls which user ID the containers are run with.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MustRunAsNonRoot* - Requires that the pod be submitted with a non-zero
`runAsUser` or have the `USER` directive defined (using a numeric UID) in the
image. Pods which have specified neither `runAsNonRoot` nor `runAsUser` settings
will be mutated to set `runAsNonRoot=true`, thus requiring a defined non-zero
numeric `USER` directive in the container. No default provided. Setting
`allowPrivilegeEscalation=false` is strongly recommended with this strategy.
- *RunAsAny* - No default provided. Allows any `runAsUser` to be specified.
>>>
Context after:
**RunAsGroup** - Controls which primary group ID the containers are run with.

----- UNIT 6 -----
Page: setup/production-environment/container-runtimes.md
Section: Container runtimes > Container runtimes > containerd > systemd
Type: paragraph
Context before:
```
[plugins."io.containerd.grpc.v1.cri".containerd.runtimes.runc]
  ...
  [plugins."io.containerd.grpc.v1.cri".containerd.runtimes.runc.options]
    SystemdCgroup = true
```
UNIT TEXT:
<<<
When using kubeadm, manually configure the
[cgroup driver for kubelet](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#configure-cgroup-driver-used-by-kubelet-on-control-plane-node).
>>>

----- UNIT 7 -----
Page: setup/production-environment/container-runtimes.md
Section: Container runtimes
Type: paragraph
Context before:
You need to install a
container runtime
into each node in the cluster so that Pods can run there. This page outlines
what is involved and describes related tasks for setting up nodes.
UNIT TEXT:
<<<
This page lists details for using several common container runtimes with
Kubernetes, on Linux:
>>>
Context after:
- [containerd](#containerd)
- [CRI-O](#cri-o)
- [Docker](#docker)

----- UNIT 8 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing kubeadm on your hosts
Type: paragraph
UNIT TEXT:
<<<
See ["Installing kubeadm"](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/).
>>>
Context after:
Note:
If you have already installed kubeadm, run `apt-get update &&
apt-get upgrade` or `yum update` to get the latest version of kubeadm.

----- UNIT 9 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements
Type: paragraph
UNIT TEXT:
<<<
Kubernetes requires PKI certificates for authentication over TLS.
If you install Kubernetes with [kubeadm](/docs/reference/setup-tools/kubeadm/kubeadm/), the certificates that your cluster requires are automatically generated.
You can also generate your own certificates -- for example, to keep your private keys more secure by not storing them on the API server.
This page explains the certificates that your cluster requires.
>>>

----- UNIT 10 -----
Page: tasks/configure-pod-container/configure-persistent-volume-storage.md
Section: Configure a Pod to Use a PersistentVolume for Storage > Access control
Type: paragraph
UNIT TEXT:
<<<
Storage configured with a group ID (GID) allows writing only by Pods using the same
GID. Mismatched or missing GIDs cause permission denied errors. To reduce the
need for coordination with users, an administrator can annotate a PersistentVolume
with a GID. Then the GID is automatically added to any Pod that uses the
PersistentVolume.
>>>
Context after:
Use the `pv.beta.kubernetes.io/gid` annotation as follows:

----- UNIT 11 -----
Page: setup/production-environment/tools/kubeadm/high-availability.md
Section: Creating Highly Available clusters with kubeadm > Before you begin
Type: paragraph
UNIT TEXT:
<<<
For both methods you need this infrastructure:
>>>
Context after:
- Three machines that meet [kubeadm's minimum requirements](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin) for
  the control-plane nodes
- Three machines that meet [kubeadm's minimum
  requirements](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin) for the workers
- Full network connectivity between all machines in the cluster (public or
  private network)
- sudo privileges on all machines
- SSH access from one device to all nodes in the system
- `kubeadm` and `kubelet` installed on all machines. `kubectl` is optional.

----- UNIT 12 -----
Page: setup/production-environment/tools/kubeadm/high-availability.md
Section: Creating Highly Available clusters with kubeadm > Before you begin
Type: paragraph
Context before:
- Three machines that meet [kubeadm's minimum requirements](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin) for
  the control-plane nodes
- Three machines that meet [kubeadm's minimum
  requirements](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin) for the workers
- Full network connectivity between all machines in the cluster (public or
  private network)
- sudo privileges on all machines
- SSH access from one device to all nodes in the system
- `kubeadm` and `kubelet` installed on all machines. `kubectl` is optional.
UNIT TEXT:
<<<
For the external etcd cluster only, you also need:
>>>
Context after:
- Three additional machines for etcd members

----- UNIT 13 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
UNIT TEXT:
<<<
You will install these packages on all of your machines:
>>>
Context after:
* `kubeadm`: the command to bootstrap the cluster.

* `kubelet`: the component that runs on all of the machines in your cluster
    and does things like starting pods and containers.

* `kubectl`: the command line util to talk to your cluster.

----- UNIT 14 -----
Page: tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md
Section: Communicate Between Containers in the Same Pod Using a Shared Volume > Creating a Pod that runs two Containers
Type: paragraph
Context before:
```
root@two-containers:/# curl localhost
```
UNIT TEXT:
<<<
The output shows that nginx serves a web page written by the debian container:
>>>
Context after:
```
Hello from the debian container
```

----- UNIT 15 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Preflight checks
Type: list
Context before:
Kubeadm executes a set of preflight checks before starting the init, with the aim to verify preconditions and avoid common cluster startup problems.
The user can skip specific preflight checks or all of them with the `--ignore-preflight-errors` option.
UNIT TEXT:
<<<
- [warning] If the Kubernetes version to use (specified with the `--kubernetes-version` flag) is at least one minor version higher than the kubeadm CLI version.
- Kubernetes system requirements:
  - if running on linux:
    - [error] if Kernel is older than the minimum required version
    - [error] if required cgroups subsystem aren't in set up
  - if using docker:
    - [warning/error] if Docker service does not exist, if it is disabled, if it is not active.
    - [error] if Docker endpoint does not exist or does not work
    - [warning] if docker version is not in the list of validated docker versions
  - If using other cri engine:
    - [error] if crictl socket does not answer
- [error] if user is not root
- [error] if the machine hostname is not a valid DNS subdomain
- [warning] if the host name cannot be reached via network lookup
- [error] if kubelet version is lower that the minimum kubelet version supported by kubeadm (current minor -1)
- [error] if kubelet version is at least one minor higher than the required controlplane version (unsupported version skew)
- [warning] if kubelet service does not exist or if it is disabled
- [warning] if firewalld is active
- [error] if API server bindPort or ports 10250/10251/10252 are used
- [Error] if `/etc/kubernetes/manifest` folder already exists and it is not empty
- [Error] if `/proc/sys/net/bridge/bridge-nf-call-iptables` file does not exist/does not contain 1
- [Error] if advertise address is ipv6 and `/proc/sys/net/bridge/bridge-nf-call-ip6tables` does not exist/does not contain 1.
- [Error] if swap is on
- [Error] if `conntrack`, `ip`, `iptables`, `mount`, `nsenter` commands are not present in the command path
- [warning] if `ebtables`, `ethtool`, `socat`, `tc`, `touch`, `crictl` commands are not present in the command path
- [warning] if extra arg flags for API server, controller manager, scheduler contains some invalid options
- [warning] if connection to https://API.AdvertiseAddress:API.BindPort goes through proxy
- [warning] if connection to services subnet goes through proxy (only first address checked)
- [warning] if connection to Pods subnet goes through proxy (only first address checked)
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
>>>
Context after:
Please note that:

----- UNIT 16 -----
Page: concepts/workloads/controllers/replicationcontroller.md
Section: ReplicationController > Alternatives to ReplicationController > DaemonSet
Type: paragraph
UNIT TEXT:
<<<
Use a [`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/) instead of a ReplicationController for pods that provide a
machine-level function, such as machine monitoring or machine logging. These pods have a lifetime that is tied
to a machine lifetime: the pod needs to be running on the machine before other pods start, and are
safe to terminate when the machine is otherwise ready to be rebooted/shutdown.
>>>

----- UNIT 17 -----
Page: concepts/security/controlling-access.md
Section: Controlling Access to the Kubernetes API > Admission control
Type: paragraph
Context before:
The available Admission Control modules are described in [Admission Controllers](/docs/reference/access-authn-authz/admission-controllers/).
UNIT TEXT:
<<<
Once a request passes all admission controllers, it is validated using the validation routines
for the corresponding API object, and then written to the object store (shown as step **4**).
>>>

----- UNIT 18 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > JSON log format
Type: list
Context before:
Keys with special meaning:
UNIT TEXT:
<<<
* `ts` - timestamp as Unix time (required, float)
* `v` - verbosity (required, int, default 0)
* `err` - error string (optional, string)
* `msg` - message (required, string)
>>>
Context after:
List of components currently supporting JSON format:

----- UNIT 19 -----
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

----- UNIT 20 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Version skew policy
Type: paragraph
UNIT TEXT:
<<<
The `kubeadm` tool of version v[[skew]] may deploy clusters with a control plane of version v[[skew]] or v[[skew]].
`kubeadm` v[[skew]] can also upgrade an existing kubeadm-created cluster of version v[[skew]].
>>>
Context after:
Due to that we can't see into the future, kubeadm CLI v[[skew]] may or may not be able to deploy v[[skew]] clusters.

----- UNIT 21 -----
Page: concepts/configuration/secret.md
Section: Secrets > Using Secrets > Using Secrets as files from a Pod > Consuming Secret values from volumes
Type: paragraph
Context before:
```
1f2d1e2e67df
```
UNIT TEXT:
<<<
The program in a container is responsible for reading the secrets from the
files.
>>>

----- UNIT 22 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**RunAsGroup** - Controls which primary group ID the containers are run with.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Does not require that RunAsGroup be specified. However, when RunAsGroup
is specified, they have to fall in the defined range.
- *RunAsAny* - No default provided. Allows any `runAsGroup` to be specified.
>>>
Context after:
**SupplementalGroups** - Controls which group IDs containers add.

----- UNIT 23 -----
Page: reference/kubectl/cheatsheet.md
Section: kubectl Cheat Sheet > Kubectl autocomplete > BASH
Type: code_block
UNIT TEXT:
<<<
```bash
source <(kubectl completion bash) # setup autocomplete in bash into the current shell, bash-completion package should be installed first.
echo "source <(kubectl completion bash)" >> ~/.bashrc # add autocomplete permanently to your bash shell.
```
>>>
Context after:
You can also use a shorthand alias for `kubectl` that also works with completion:

----- UNIT 24 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
Recall that by setting `-cpu "2"`, you configured the Container to attempt to use 2 CPUs, but the Container is only being allowed to use about 1 CPU. The container's CPU use is being throttled, because the container is attempting to use more CPU resources than its limit.
UNIT TEXT:
<<<
Note:
Another possible explanation for the CPU use being below 1.0 is that the Node might not have
enough CPU resources available. Recall that the prerequisites for this exercise require your cluster to have at least 1 CPU available for use. If your Container runs on a Node that has only 1 CPU, the Container cannot use more than 1 CPU regardless of the CPU limit specified for the Container.
>>>

----- UNIT 25 -----
Page: reference/tools.md
Section: Tools > Kubeadm
Type: paragraph
UNIT TEXT:
<<<
[`kubeadm`](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/) is the command line tool for easily provisioning a secure Kubernetes cluster on top of physical or cloud servers or virtual machines (currently in alpha).
>>>

----- UNIT 26 -----
Page: concepts/configuration/manage-resources-containers.md
Section: Managing Resources for Containers > Extended resources > Consuming extended resources
Type: paragraph
Context before:
**Example:**
UNIT TEXT:
<<<
The Pod below requests 2 CPUs and 1 "example.com/foo" (an extended resource).
>>>
Context after:
```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  containers:
  - name: my-container
    image: myimage
    resources:
      requests:
        cpu: 2
        example.com/foo: 1
      limits:
        example.com/foo: 1
```

----- UNIT 27 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
If you join a node with a different architecture to your cluster, make sure that your deployed DaemonSets
have container image support for this architecture.
UNIT TEXT:
<<<
`kubeadm init` first runs a series of prechecks to ensure that the machine
is ready to run Kubernetes. These prechecks expose warnings and exit on errors. `kubeadm init`
then downloads and installs the cluster control plane components. This may take several minutes.
After it finishes you should see:
>>>
Context after:
```none
Your Kubernetes control-plane has initialized successfully!

To start using your cluster, you need to run the following as a regular user:

  mkdir -p $HOME/.kube
  sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
  sudo chown $(id -u):$(id -g) $HOME/.kube/config

You should now deploy a Pod network to the cluster.
Run "kubectl apply -f [podnetwork].yaml" with one of the options listed at:
  /docs/concepts/cluster-administration/addons/

You can now join any number of machines by running the following on each node
as root:

  kubeadm join <control-plane-host>:<control-plane-por

----- UNIT 28 -----
Page: tasks/administer-cluster/network-policy-provider/romana-network-policy.md
Section: Romana for NetworkPolicy > Before you begin
Type: paragraph
UNIT TEXT:
<<<
Complete steps 1, 2, and 3 of the [kubeadm getting started guide](/docs/reference/setup-tools/kubeadm/).
>>>

----- UNIT 29 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Before you begin
Type: list
Context before:
To follow this guide, you need:
UNIT TEXT:
<<<
- One or more machines running a deb/rpm-compatible Linux OS; for example: Ubuntu or CentOS.
- 2 GiB or more of RAM per machine--any less leaves little room for your
   apps.
- At least 2 CPUs on the machine that you use as a control-plane node.
- Full network connectivity among all machines in the cluster. You can use either a
  public or a private network.
>>>
Context after:
You also need to use a version of `kubeadm` that can deploy the version
of Kubernetes that you want to use in your new cluster.

----- UNIT 30 -----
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

----- UNIT 31 -----
Page: setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md
Section: Troubleshooting kubeadm
Type: paragraph
UNIT TEXT:
<<<
As with any program, you might run into an error installing or running kubeadm.
This page lists some common failure scenarios and have provided steps that can help you understand and fix the problem.
>>>
Context after:
If your problem is not listed below, please follow the following steps:

----- UNIT 32 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > kubeadm config view
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_config_view.md"]]
>>>

----- UNIT 33 -----
Page: concepts/policy/pod-security-policy.md
Section: Pod Security Policies > Policy Reference > Users and groups
Type: list
Context before:
**SupplementalGroups** - Controls which group IDs containers add.
UNIT TEXT:
<<<
- *MustRunAs* - Requires at least one `range` to be specified. Uses the
minimum value of the first range as the default. Validates against all ranges.
- *MayRunAs* - Requires at least one `range` to be specified. Allows
`supplementalGroups` to be left unset without providing a default.
Validates against all ranges if `supplementalGroups` is set.
- *RunAsAny* - No default provided. Allows any `supplementalGroups` to be
specified.
>>>

----- UNIT 34 -----
Page: tasks/administer-cluster/network-policy-provider/cilium-network-policy.md
Section: Use Cilium for NetworkPolicy > Deploying Cilium on Minikube for Basic Testing
Type: code_block
Context before:
Mount the BPF filesystem:
UNIT TEXT:
<<<
```shell
minikube ssh -- sudo mount bpffs -t bpf /sys/fs/bpf
```
>>>
Context after:
For minikube you can deploy this simple ''all-in-one'' YAML file that includes
DaemonSet configurations for Cilium as well as appropriate RBAC settings:

----- UNIT 35 -----
Page: setup/production-environment/windows/intro-windows-in-kubernetes.md
Section: Intro to Windows support in Kubernetes > Supported Functionality and Limitations > Supported Functionality > Container Runtime > CRI-ContainerD
Type: paragraph
Context before:
Learn how to [install ContainerD on a Windows](/docs/setup/production-environment/container-runtimes/#install-containerd).
UNIT TEXT:
<<<
Caution:
There is a [known limitation](/docs/tasks/configure-pod-container/configure-gmsa/#gmsa-limitations) when using GMSA with ContainerD to access Windows network shares which requires a kernel patch. Updates to address this limitation are currently available for Windows Server, Version 2004 and will be available for Windows Server 2019 in early 2021. Check for updates on the [Microsoft Windows Containers issue tracker](https://github.com/microsoft/Windows-Containers/issues/44).
>>>

----- UNIT 36 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: list
Context before:
The nodes are where your workloads (containers and Pods, etc) run. To add new nodes to your cluster do the following for each machine:
UNIT TEXT:
<<<
* SSH to the machine
* Become root (e.g. `sudo su -`)
* Run the command that was output by `kubeadm init`. For example:
>>>
Context after:
```bash
kubeadm join --token <token> <control-plane-host>:<control-plane-port> --discovery-token-ca-cert-hash sha256:<hash>
```

----- UNIT 37 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Before you begin
Type: paragraph
Context before:
[Kubernetes' version and version skew support policy](/docs/setup/release/version-skew-policy/#supported-versions) applies to `kubeadm` as well as to Kubernetes overall.
Check that policy to learn about what versions of Kubernetes and `kubeadm`
are supported. This page is written for Kubernetes [[param "version"]].
UNIT TEXT:
<<<
The `kubeadm` tool's overall feature state is General Availability (GA). Some sub-features are
still under active development. The implementation of creating the cluster may change
slightly as the tool evolves, but the overall implementation should be pretty stable.
>>>
Context after:
Note:
Any commands under `kubeadm alpha` are, by definition, supported on an alpha level.

----- UNIT 38 -----
Page: setup/production-environment/tools/kubeadm/high-availability.md
Section: Creating Highly Available clusters with kubeadm > Before you begin
Type: list
Context before:
For the external etcd cluster only, you also need:
UNIT TEXT:
<<<
- Three additional machines for etcd members
>>>

----- UNIT 39 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: paragraph
Context before:
Note:
Hosts/SAN listed above are the recommended ones for getting a working cluster; if required by a specific setup, it is possible to add additional SANs on all the server certificates.
UNIT TEXT:
<<<
Note:
For kubeadm users only:
>>>
Context after:
* The scenario where you are copying to your cluster CA certificates without private keys is referred as external CA in the kubeadm documentation.
* If you are comparing the above list with a kubeadm generated PKI, please be aware that `kube-etcd`, `kube-etcd-peer` and `kube-etcd-healthcheck-client` certificates
  are not generated in case of external etcd.

----- UNIT 40 -----
Page: tutorials/clusters/seccomp.md
Section: Restrict a Container's Syscalls with Seccomp > Create a Local Kubernetes Cluster with Kind
Type: code_block
Context before:
If observing the filesystem of that container, one should see that the
`profiles/` directory has been successfully loaded into the default seccomp path
of the kubelet. Use `docker exec` to run a command in the Pod:
UNIT TEXT:
<<<
```
docker exec -it 6a96207fed4b ls /var/lib/kubelet/seccomp/profiles
```
>>>
Context after:
```
audit.json  fine-grained.json  violation.json
```

Now answer with 40 JSON lines, n = 1..40.