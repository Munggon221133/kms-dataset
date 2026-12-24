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
{"batch": "batch_132", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_132". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm
Type: list
Context before:
The `kubeadm` tool is good if you need:
UNIT TEXT:
<<<
- A simple way for you to try out Kubernetes, possibly for the first time.
- A way for existing users to automate setting up a cluster and test their application.
- A building block in other ecosystem and/or installer tools with a larger
  scope.
>>>
Context after:
You can install and use `kubeadm` on various machines: your laptop, a set
of cloud servers, a Raspberry Pi, and more. Whether you're deploying into the
cloud or on-premises, you can integrate `kubeadm` into provisioning systems such
as Ansible or Terraform.

----- UNIT 2 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > (Optional) Controlling your cluster from machines other than the control-plane node
Type: paragraph
Context before:
Note:
The example above assumes SSH access is enabled for root. If that is not the
case, you can copy the `admin.conf` file to be accessible by some other user
and `scp` using that other user instead.
UNIT TEXT:
<<<
The `admin.conf` file gives the user _superuser_ privileges over the cluster.
This file should be used sparingly. For normal users, it's recommended to
generate an unique credential to which you grant privileges. You can do
this with the `kubeadm alpha kubeconfig user --client-name <CN>`
command. That command will print out a KubeConfig file to STDOUT which you
should save to a file and distribute to your user. After that, grant
privileges by using `kubectl create (cluster)rolebinding`.
>>>

----- UNIT 3 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
od +x {kubeadm,kubelet,kubectl}

RELEASE_VERSION="v0.4.0"
curl -sSL "https://raw.githubusercontent.com/kubernetes/release/${RELEASE_VERSION}/cmd/kubepkg/templates/latest/deb/kubelet/lib/systemd/system/kubelet.service" | sed "s:/usr/bin:${DOWNLOAD_DIR}:g" | sudo tee /etc/systemd/system/kubelet.service
sudo mkdir -p /etc/systemd/system/kubelet.service.d
curl -sSL "https://raw.githubusercontent.com/kubernetes/release/${RELEASE_VERSION}/cmd/kubepkg/templates/latest/deb/kubeadm/10-kubeadm.conf" | sed "s:/usr/bin:${DOWNLOAD_DIR}:g" | sudo tee /etc/systemd/system/kubelet.service.d/10-kubeadm.conf
```
UNIT TEXT:
<<<
Enable and start `kubelet`:
>>>
Context after:
```bash
systemctl enable --now kubelet
```

----- UNIT 4 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
Note:
The Flatcar Container Linux distribution mounts the `/usr` directory as a read-only filesystem.
Before bootstrapping your cluster, you need to take additional steps to configure a writable directory.
See the [Kubeadm Troubleshooting guide](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/#usr-mounted-read-only/) to learn how to set up a writable directory.
UNIT TEXT:
<<<
The kubelet is now restarting every few seconds, as it waits in a crashloop for
kubeadm to tell it what to do.
>>>

----- UNIT 5 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing runtime
Type: table
Context before:
If you don't specify a runtime, kubeadm automatically tries to detect an installed
container runtime by scanning through a list of well known Unix domain sockets.
The following table lists container runtimes and their associated socket paths:
UNIT TEXT:
<<<
| Runtime | Path to Unix domain socket |
|------------|-----------------------------------|
| Docker | `/var/run/docker.sock` |
| containerd | `/run/containerd/containerd.sock` |
| CRI-O | `/var/run/crio/crio.sock` |
>>>
Context after:
<br />
If both Docker and containerd are detected, Docker takes precedence. This is
needed because Docker 18.09 ships with containerd and both are detectable even if you only
installed Docker.
If any other two or more runtimes are detected, kubeadm exits with an error.

----- UNIT 6 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Check required ports > Worker node(s)
Type: paragraph
Context before:
Any port numbers marked with * are overridable, so you will need to ensure any
custom ports you provide are also open.
UNIT TEXT:
<<<
Although etcd ports are included in control-plane nodes, you can also host your own
etcd cluster externally or on custom ports.
>>>
Context after:
The pod network plugin you use (see below) may also require certain ports to be
open. Since this differs with each pod network plugin, please see the
documentation for the plugins about what port(s) those need.

----- UNIT 7 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: code_block
Context before:
Install crictl (required for kubeadm / Kubelet Container Runtime Interface (CRI))
UNIT TEXT:
<<<
```bash
CRICTL_VERSION="v1.17.0"
curl -L "https://github.com/kubernetes-sigs/cri-tools/releases/download/${CRICTL_VERSION}/crictl-${CRICTL_VERSION}-linux-amd64.tar.gz" | sudo tar -C $DOWNLOAD_DIR -xz
```
>>>
Context after:
Install `kubeadm`, `kubelet`, `kubectl` and add a `kubelet` systemd service:

----- UNIT 8 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up > Remove the node
Type: paragraph
UNIT TEXT:
<<<
Talking to the control-plane node with the appropriate credentials, run:
>>>
Context after:
```bash
kubectl drain <node name> --delete-local-data --force --ignore-daemonsets
```

----- UNIT 9 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: paragraph
Context before:
Note:
To specify an IPv6 tuple for `<control-plane-host>:<control-plane-port>`, IPv6 address must be enclosed in square brackets, for example: `[fd00::101]:2073`.
UNIT TEXT:
<<<
The output should look something like:
>>>
Context after:
```
[preflight] Running pre-flight checks

... (log output of join workflow) ...

Node join complete:
* Certificate signing request sent to control-plane and response
  received.
* Kubelet informed of new secure connection details.

Run 'kubectl get nodes' on control-plane to see this machine join.
```

----- UNIT 10 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Initializing your control-plane node
Type: code_block
Context before:
To initialize the control-plane node run:
UNIT TEXT:
<<<
```bash
kubeadm init <args>
```
>>>

----- UNIT 11 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Check required ports > Control-plane node(s)
Type: table
UNIT TEXT:
<<<
| Protocol | Direction | Port Range | Purpose | Used By |
|----------|-----------|------------|-------------------------|---------------------------|
| TCP | Inbound | 6443* | Kubernetes API server | All |
| TCP | Inbound | 2379-2380 | etcd server client API | kube-apiserver, etcd |
| TCP | Inbound | 10250 | kubelet API | Self, Control plane |
| TCP | Inbound | 10251 | kube-scheduler | Self |
| TCP | Inbound | 10252 | kube-controller-manager | Self |
>>>

----- UNIT 12 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Configure cgroup driver used by kubelet on control-plane node
Type: paragraph
Context before:
```bash
sudo systemctl daemon-reload
sudo systemctl restart kubelet
```
UNIT TEXT:
<<<
The automatic detection of cgroup driver for other container runtimes
like CRI-O and containerd is work in progress.
>>>

----- UNIT 13 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: code_block
Context before:
* SSH to the machine
* Become root (e.g. `sudo su -`)
* Run the command that was output by `kubeadm init`. For example:
UNIT TEXT:
<<<
```bash
kubeadm join --token <token> <control-plane-host>:<control-plane-port> --discovery-token-ca-cert-hash sha256:<hash>
```
>>>
Context after:
If you do not have the token, you can get it by running the following command on the control-plane node:

----- UNIT 14 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
yum.repos.d/kubernetes.repo
[kubernetes]
name=Kubernetes
baseurl=https://packages.cloud.google.com/yum/repos/kubernetes-el7-\$basearch
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
exclude=kubelet kubeadm kubectl
EOF

# Set SELinux in permissive mode (effectively disabling it)
sudo setenforce 0
sudo sed -i 's/^SELINUX=enforcing$/SELINUX=permissive/' /etc/selinux/config

sudo yum install -y kubelet kubeadm kubectl --disableexcludes=kubernetes

sudo systemctl enable --now kubelet
```
UNIT TEXT:
<<<
**Notes:**
>>>
Context after:
- Setting SELinux in permissive mode by running `setenforce 0` and `sed ...` effectively disables it.
    This is required to allow containers to access the host filesystem, which is needed by pod networks for example.
    You have to do this until SELinux support is improved in the kubelet.

  - You can leave SELinux enabled if you know how to configure it but it may require settings that are not supported by kubeadm.

----- UNIT 15 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
```bash
systemctl enable --now kubelet
```
UNIT TEXT:
<<<
Note:
The Flatcar Container Linux distribution mounts the `/usr` directory as a read-only filesystem.
Before bootstrapping your cluster, you need to take additional steps to configure a writable directory.
See the [Kubeadm Troubleshooting guide](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/#usr-mounted-read-only/) to learn how to set up a writable directory.
>>>
Context after:
The kubelet is now restarting every few seconds, as it waits in a crashloop for
kubeadm to tell it what to do.

----- UNIT 16 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing a Pod network add-on
Type: paragraph
Context before:
See a list of add-ons that implement the
[Kubernetes networking model](/docs/concepts/cluster-administration/networking/#how-to-implement-the-kubernetes-networking-model).
UNIT TEXT:
<<<
You can install a Pod network add-on with the following command on the
control-plane node or a node that has the kubeconfig credentials:
>>>
Context after:
```bash
kubectl apply -f <add-on.yaml>
```

----- UNIT 17 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > (Optional) Controlling your cluster from machines other than the control-plane node
Type: paragraph
Context before:
```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf get nodes
```
UNIT TEXT:
<<<
Note:
The example above assumes SSH access is enabled for root. If that is not the
case, you can copy the `admin.conf` file to be accessible by some other user
and `scp` using that other user instead.
>>>
Context after:
The `admin.conf` file gives the user _superuser_ privileges over the cluster.
This file should be used sparingly. For normal users, it's recommended to
generate an unique credential to which you grant privileges. You can do
this with the `kubeadm alpha kubeconfig user --client-name <CN>`
command. That command will print out a KubeConfig file to STDOUT which you
should save to a file and distribute to your user. After that, grant
privileges by using `kubectl create (cluster)rolebinding`.

----- UNIT 18 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing a Pod network add-on
Type: paragraph
Context before:
You can install only one Pod network per cluster.
UNIT TEXT:
<<<
Once a Pod network has been installed, you can confirm that it is working by
checking that the CoreDNS Pod is `Running` in the output of `kubectl get pods --all-namespaces`.
And once the CoreDNS Pod is up and running, you can continue by joining your nodes.
>>>
Context after:
If your network is not working or CoreDNS is not in the `Running` state, check out the
[troubleshooting guide](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/)
for `kubeadm`.

----- UNIT 19 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: code_block
Context before:
If you don't have the value of `--discovery-token-ca-cert-hash`, you can get it by running the following command chain on the control-plane node:
UNIT TEXT:
<<<
```bash
openssl x509 -pubkey -in /etc/kubernetes/pki/ca.crt | openssl rsa -pubin -outform der 2>/dev/null | \
   openssl dgst -sha256 -hex | sed 's/^.* //'
```
>>>
Context after:
The output is similar to:

----- UNIT 20 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
For information about installing `kubectl`, see [Install and set up kubectl](/docs/tasks/tools/install-kubectl/).
UNIT TEXT:
<<<
Warning:
These instructions exclude all Kubernetes packages from any system upgrades.
This is because kubeadm and Kubernetes require
[special attention to upgrade](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
>>>
Context after:
For more information on version skews, see:

----- UNIT 21 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Installing a Pod network add-on
Type: list
Context before:
**You must deploy a
Container Network Interface
(CNI) based Pod network add-on so that your Pods can communicate with each other.
Cluster DNS (CoreDNS) will not start up before a network is installed.**
UNIT TEXT:
<<<
- Take care that your Pod network must not overlap with any of the host
  networks: you are likely to see problems if there is any overlap.
  (If you find a collision between your network plugin's preferred Pod
  network and some of your host networks, you should think of a suitable
  CIDR block to use instead, then use that during `kubeadm init` with
  `--pod-network-cidr` and as a replacement in your network plugin's YAML).

- By default, `kubeadm` sets up your cluster to use and enforce use of
  [RBAC](/docs/reference/access-authn-authz/rbac/) (role based access
  control).
  Make sure that your Pod network plugin supports RBAC, and so do any manifests
  that you use to deploy it.

- If you want to use IPv6--either dual-stack, or single-stack IPv6 only
  networking--for your cluster, make sure that your Pod network plugin
  supports IPv6.
  IPv6 support was added to CNI in [v0.6.0](https://github.com/containernetworking/cni/releases/tag/v0.6.0).
>>>
Context after:
Note:
Currently Calico is the only CNI plugin that the kubeadm project performs e2e tests against.
If you find an issue related to a CNI plugin you should log a ticket in its respective issue
tracker instead of the kubeadm or kubernetes issue trackers.

----- UNIT 22 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Joining your nodes
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```console
8cb2de97839780a412b93877f8507ad6c94f73add17d5d7058e91741c9d5ec78
```
>>>
Context after:
Note:
To specify an IPv6 tuple for `<control-plane-host>:<control-plane-port>`, IPv6 address must be enclosed in square brackets, for example: `[fd00::101]:2073`.

----- UNIT 23 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Check required ports > Worker node(s)
Type: paragraph
Context before:
| Protocol | Direction | Port Range | Purpose | Used By |
|----------|-----------|-------------|-----------------------|-------------------------|
| TCP | Inbound | 10250 | kubelet API | Self, Control plane |
| TCP | Inbound | 30000-32767 | NodePort Services† | All |
UNIT TEXT:
<<<
† Default port range for [NodePort Services](/docs/concepts/services-networking/service/).
>>>
Context after:
Any port numbers marked with * are overridable, so you will need to ensure any
custom ports you provide are also open.

----- UNIT 24 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: code_block
Context before:
Enable and start `kubelet`:
UNIT TEXT:
<<<
```bash
systemctl enable --now kubelet
```
>>>
Context after:
Note:
The Flatcar Container Linux distribution mounts the `/usr` directory as a read-only filesystem.
Before bootstrapping your cluster, you need to take additional steps to configure a writable directory.
See the [Kubeadm Troubleshooting guide](/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm/#usr-mounted-read-only/) to learn how to set up a writable directory.

----- UNIT 25 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: list
Context before:
**Notes:**
UNIT TEXT:
<<<
- Setting SELinux in permissive mode by running `setenforce 0` and `sed ...` effectively disables it.
    This is required to allow containers to access the host filesystem, which is needed by pod networks for example.
    You have to do this until SELinux support is improved in the kubelet.

  - You can leave SELinux enabled if you know how to configure it but it may require settings that are not supported by kubeadm.
>>>
Context after:
Install CNI plugins (required for most pod network):

----- UNIT 26 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Configure cgroup driver used by kubelet on control-plane node
Type: code_block
Context before:
Restarting the kubelet is required:
UNIT TEXT:
<<<
```bash
sudo systemctl daemon-reload
sudo systemctl restart kubelet
```
>>>
Context after:
The automatic detection of cgroup driver for other container runtimes
like CRI-O and containerd is work in progress.

----- UNIT 27 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
kubeadm **will not** install or manage `kubelet` or `kubectl` for you, so you will
need to ensure they match the version of the Kubernetes control plane you want
kubeadm to install for you. If you do not, there is a risk of a version skew occurring that
can lead to unexpected, buggy behaviour. However, _one_ minor version skew between the
kubelet and the control plane is supported, but the kubelet version may never exceed the API
server version. For example, the kubelet running 1.7.0 should be fully compatible with a 1.8.0 API server,
but not vice versa.
UNIT TEXT:
<<<
For information about installing `kubectl`, see [Install and set up kubectl](/docs/tasks/tools/install-kubectl/).
>>>
Context after:
Warning:
These instructions exclude all Kubernetes packages from any system upgrades.
This is because kubeadm and Kubernetes require
[special attention to upgrade](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).

----- UNIT 28 -----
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

----- UNIT 29 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > Control plane node isolation
Type: paragraph
Context before:
```bash
kubectl taint nodes --all node-role.kubernetes.io/master-
```
UNIT TEXT:
<<<
With output looking something like:
>>>
Context after:
```
node "test-01" untainted
taint "node-role.kubernetes.io/master:" not found
taint "node-role.kubernetes.io/master:" not found
```

----- UNIT 30 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: code_block
Context before:
Note:
The DOWNLOAD_DIR variable must be set to a writable directory.
If you are running Flatcar Container Linux, set DOWNLOAD_DIR=/opt/bin.
UNIT TEXT:
<<<
```bash
DOWNLOAD_DIR=/usr/local/bin
sudo mkdir -p $DOWNLOAD_DIR
```
>>>
Context after:
Install crictl (required for kubeadm / Kubelet Container Runtime Interface (CRI))

----- UNIT 31 -----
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

----- UNIT 32 -----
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

----- UNIT 33 -----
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

----- UNIT 34 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > More information
Type: paragraph
Context before:
Make a record of the `kubeadm join` command that `kubeadm init` outputs. You
need this command to [join nodes to your cluster](#join-nodes).
UNIT TEXT:
<<<
The token is used for mutual authentication between the control-plane node and the joining
nodes. The token included here is secret. Keep it safe, because anyone with this
token can add authenticated nodes to your cluster. These tokens can be listed,
created, and deleted with the `kubeadm token` command. See the
[kubeadm reference guide](/docs/reference/setup-tools/kubeadm/kubeadm-token/).
>>>

----- UNIT 35 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing runtime
Type: paragraph
Context before:
| Runtime | Path to Unix domain socket |
|------------|-----------------------------------|
| Docker | `/var/run/docker.sock` |
| containerd | `/run/containerd/containerd.sock` |
| CRI-O | `/var/run/crio/crio.sock` |
UNIT TEXT:
<<<
<br />
If both Docker and containerd are detected, Docker takes precedence. This is
needed because Docker 18.09 ships with containerd and both are detectable even if you only
installed Docker.
If any other two or more runtimes are detected, kubeadm exits with an error.
>>>
Context after:
The kubelet integrates with Docker through the built-in `dockershim` CRI implementation.

----- UNIT 36 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Limitations > Platform compatibility
Type: paragraph
UNIT TEXT:
<<<
kubeadm deb/rpm packages and binaries are built for amd64, arm (32-bit), arm64, ppc64le, and s390x
following the [multi-platform
proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/multi-platform.md).
>>>
Context after:
Multiplatform container images for the control plane and addons are also supported since v1.12.

----- UNIT 37 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Configure cgroup driver used by kubelet on control-plane node
Type: paragraph
Context before:
For further details, please read [Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file).
UNIT TEXT:
<<<
Please mind, that you **only** have to do that if the cgroup driver of your CRI
is not `cgroupfs`, because that is the default value in the kubelet already.
>>>
Context after:
Note:
Since `--cgroup-driver` flag has been deprecated by the kubelet, if you have that in `/var/lib/kubelet/kubeadm-flags.env`
or `/etc/default/kubelet`(`/etc/sysconfig/kubelet` for RPMs), please remove it and use the KubeletConfiguration instead
(stored in `/var/lib/kubelet/config.yaml` by default).

----- UNIT 38 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Instructions > (Optional) Proxying API Server to localhost
Type: paragraph
Context before:
```bash
scp root@<control-plane-host>:/etc/kubernetes/admin.conf .
kubectl --kubeconfig ./admin.conf proxy
```
UNIT TEXT:
<<<
You can now access the API Server locally at `http://localhost:8001/api/v1`
>>>

----- UNIT 39 -----
Page: setup/production-environment/tools/kubeadm/install-kubeadm.md
Section: Installing kubeadm > Installing kubeadm, kubelet and kubectl
Type: paragraph
Context before:
```bash
CRICTL_VERSION="v1.17.0"
curl -L "https://github.com/kubernetes-sigs/cri-tools/releases/download/${CRICTL_VERSION}/crictl-${CRICTL_VERSION}-linux-amd64.tar.gz" | sudo tar -C $DOWNLOAD_DIR -xz
```
UNIT TEXT:
<<<
Install `kubeadm`, `kubelet`, `kubectl` and add a `kubelet` systemd service:
>>>
Context after:
```bash
RELEASE="$(curl -sSL https://dl.k8s.io/release/stable.txt)"
cd $DOWNLOAD_DIR
sudo curl -L --remote-name-all https://storage.googleapis.com/kubernetes-release/release/${RELEASE}/bin/linux/amd64/{kubeadm,kubelet,kubectl}
sudo chmod +x {kubeadm,kubelet,kubectl}

RELEASE_VERSION="v0.4.0"
curl -sSL "https://raw.githubusercontent.com/kubernetes/release/${RELEASE_VERSION}/cmd/kubepkg/templates/latest/deb/kubelet/lib/systemd/system/kubelet.service" | sed "s:/usr/bin:${DOWNLOAD_DIR}:g" | sudo tee /etc/systemd/system/kubelet.service
sudo mkdir -p /etc/systemd/system/kubelet.service.d
curl -sSL "

----- UNIT 40 -----
Page: setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md
Section: Creating a cluster with kubeadm > Clean up > Remove the node
Type: paragraph
Context before:
```bash
kubectl drain <node name> --delete-local-data --force --ignore-daemonsets
```
UNIT TEXT:
<<<
Before removing the node, reset the state installed by `kubeadm`:
>>>
Context after:
```bash
kubeadm reset
```

Now answer with 40 JSON lines, n = 1..40.