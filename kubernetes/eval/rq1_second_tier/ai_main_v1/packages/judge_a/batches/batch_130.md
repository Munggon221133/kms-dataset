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
{"batch": "batch_130", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_130". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Service Catalog requires Kubernetes 1.7 or higher.
Old value: 1.7
New value: 1.19

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -24,4 +24,4 @@
 * Install the [cfssl](https://github.com/cloudflare/cfssl) tool needed for generating SSL artifacts.
-* Service Catalog requires Kubernetes version 1.7+.
-* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.7+ cluster.
+* Service Catalog requires Kubernetes version 1.19+. As of Kubernetes v1.21, the minimum supported version is 1.19; version 1.7 is no longer supported.
+* [Install and setup kubectl](/docs/tasks/tools/install-kubectl/) so that it is configured to connect to a Kubernetes v1.19+ cluster.
 * The kubectl user must be bound to the *cluster-admin* role for it to install Service Catalog. To ensure that this is true, run the following command:
~~~~

----- UNIT 1 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Deployment and Scaling Guarantees > Pod Management Policies
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes 1.7 and later, StatefulSet allows you to relax its ordering guarantees while
preserving its uniqueness and identity guarantees via its `.spec.podManagementPolicy` field.
>>>

----- UNIT 2 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Architecture
Type: paragraph
UNIT TEXT:
<<<
Service Catalog uses the [Open service broker API](https://github.com/openservicebrokerapi/servicebroker) to communicate with service brokers, acting as an intermediary for the Kubernetes API Server to negotiate the initial provisioning and retrieve the credentials necessary for the application to use a managed service.
>>>
Context after:
It is implemented as an extension API server and a controller, using etcd for storage. It also uses the [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) available in Kubernetes 1.7+ to present its API.

----- UNIT 3 -----
Page: tutorials/services/source-ip.md
Section: Using Source IP > Before you begin > Terminology
Type: paragraph
Context before:
This document makes use of the following terms:
UNIT TEXT:
<<<
[NAT](https://en.wikipedia.org/wiki/Network_address_translation)
: network address translation
>>>
Context after:
[Source NAT](https://en.wikipedia.org/wiki/Network_address_translation#SNAT)
: replacing the source IP on a packet; in this page, that usually means replacing with the IP address of a node.

----- UNIT 4 -----
Page: tasks/administer-cluster/cluster-upgrade.md
Section: Upgrade A Cluster > Upgrade approaches > Manual deployments
Type: paragraph
Context before:
- etcd (all instances)
- kube-apiserver (all control plane hosts)
- kube-controller-manager
- kube-scheduler
- cloud controller manager, if you use one
UNIT TEXT:
<<<
At this point you should
[install the latest version of `kubectl`](/docs/tasks/tools/install-kubectl/).
>>>
Context after:
For each node in your cluster, [drain](/docs/tasks/administer-cluster/safely-drain-node/)
that node and then either replace it with a new node that uses the [[skew]]
kubelet, or upgrade the kubelet on that node and bring the node back into service.

----- UNIT 5 -----
Page: tasks/run-application/configure-pdb.md
Section: Specifying a Disruption Budget for your Application > Specifying a PodDisruptionBudget
Type: paragraph
Context before:
[[codenew file="policy/zookeeper-pod-disruption-budget-minavailable.yaml"]]
UNIT TEXT:
<<<
Example PDB Using maxUnavailable (Kubernetes 1.7 or higher):
>>>
Context after:
[[codenew file="policy/zookeeper-pod-disruption-budget-maxunavailable.yaml"]]

----- UNIT 6 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Add the service-catalog Helm repository
Type: code_block
Context before:
Check to make sure that it installed successfully by executing the following command:
UNIT TEXT:
<<<
```shell
helm search repo service-catalog
```
>>>
Context after:
If the installation was successful, the command should output the following:

----- UNIT 7 -----
Page: tasks/administer-cluster/securing-a-cluster.md
Section: Securing a Cluster > Protecting cluster components from compromise > Encrypt secrets at rest
Type: paragraph
Context before:
In general, the etcd database will contain any information accessible via the Kubernetes API
and may grant an attacker significant visibility into the state of your cluster. Always encrypt
your backups using a well reviewed backup and encryption solution, and consider using full disk
encryption where possible.
UNIT TEXT:
<<<
Kubernetes supports [encryption at rest](/docs/tasks/administer-cluster/encrypt-data/), a feature introduced in 1.7, and beta since 1.13. This will encrypt `Secret` resources in etcd, preventing
parties that gain access to your etcd backups from viewing the content of those secrets. While
this feature is currently beta, it offers an additional level of defense when backups
are not encrypted or an attacker gains read access to etcd.
>>>

----- UNIT 8 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Verifying kubectl configuration
Type: paragraph
Context before:
If you see a URL response, kubectl is correctly configured to access your cluster.
UNIT TEXT:
<<<
If you see a message similar to the following, kubectl is not configured correctly or is not able to connect to a Kubernetes cluster.
>>>
Context after:
```
The connection to the server <server-name:port> was refused - did you specify the right host or port?
```

----- UNIT 9 -----
Page: tasks/debug-application-cluster/debug-running-pod.md
Section: Debug Running Pods > Debugging using a copy of the Pod > Copying a Pod while changing container images
Type: code_block
Context before:
Don't forget to clean up the debugging Pod when you're finished with it:
UNIT TEXT:
<<<
```shell
kubectl delete pod myapp myapp-debug
```
>>>

----- UNIT 10 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Controlling how the garbage collector deletes dependents > Foreground cascading deletion
Type: paragraph
Context before:
Once the "deletion in progress" state is set, the garbage
collector deletes the object's dependents. Once the garbage collector has deleted all
"blocking" dependents (objects with `ownerReference.blockOwnerDeletion=true`), it deletes
the owner object.
UNIT TEXT:
<<<
Note that in the "foregroundDeletion", only dependents with
`ownerReference.blockOwnerDeletion=true` block the deletion of the owner object.
Kubernetes version 1.7 added an [admission controller](/docs/reference/access-authn-authz/admission-controllers/#ownerreferencespermissionenforcement) that controls user access to set
`blockOwnerDeletion` to true based on delete permissions on the owner object, so that
unauthorized dependents cannot delay deletion of an owner object.
>>>
Context after:
If an object's `ownerReferences` field is set by a controller (such as Deployment or ReplicaSet),
blockOwnerDeletion is set automatically and you do not need to manually modify this field.

----- UNIT 11 -----
Page: tasks/service-catalog/install-service-catalog-using-sc.md
Section: Install Service Catalog using SC > Uninstall Service Catalog
Type: paragraph
UNIT TEXT:
<<<
If you would like to uninstall Service Catalog from your Kubernetes cluster using the `sc` tool, run:
>>>
Context after:
```shell
sc uninstall
```

----- UNIT 12 -----
Page: tasks/run-application/configure-pdb.md
Section: Specifying a Disruption Budget for your Application > Specifying a PodDisruptionBudget
Type: list
Context before:
A `PodDisruptionBudget` has three fields:
UNIT TEXT:
<<<
* A label selector `.spec.selector` to specify the set of
pods to which it applies. This field is required.
* `.spec.minAvailable` which is a description of the number of pods from that
set that must still be available after the eviction, even in the absence
of the evicted pod. `minAvailable` can be either an absolute number or a percentage.
* `.spec.maxUnavailable` (available in Kubernetes 1.7 and higher) which is a description
of the number of pods from that set that can be unavailable after the eviction.
It can be either an absolute number or a percentage.
>>>
Context after:
Note:
For versions 1.8 and earlier: When creating a `PodDisruptionBudget`
object using the `kubectl` command line tool, the `minAvailable` field has a
default value of 1 if neither `minAvailable` nor `maxUnavailable` is specified.

----- UNIT 13 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Add the service-catalog Helm repository
Type: paragraph
UNIT TEXT:
<<<
Once Helm is installed, add the *service-catalog* Helm repository to your local machine by executing the following command:
>>>
Context after:
```shell
helm repo add svc-cat https://svc-catalog-charts.storage.googleapis.com
```

----- UNIT 14 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm
Type: paragraph
Context before:
[[glossary_definition length="all" prepend="Service Catalog is" term_id="service-catalog"]]
UNIT TEXT:
<<<
Use [Helm](https://helm.sh/) to install Service Catalog on your Kubernetes cluster.
Up to date information on this process can be found at the
[kubernetes-sigs/service-catalog](https://github.com/kubernetes-sigs/service-catalog/blob/master/docs/install.md) repo.
>>>

----- UNIT 15 -----
Page: contribute/new-content/new-features.md
Section: Documenting a feature for a release > For documentation contributors
Type: paragraph
UNIT TEXT:
<<<
In general, documentation contributors don't write content from scratch for a release.
Instead, they work with the SIG creating a new feature to refine the draft documentation and make it release ready.
>>>
Context after:
After you've chosen a feature to document or assist, ask about it in the `#sig-docs`
Slack channel, in a weekly SIG Docs meeting, or directly on the PR filed by the
feature SIG. If you're given the go-ahead, you can edit into the PR using one of
the techniques described in
[Commit into another person's PR](/docs/contribute/review/for-approvers/#commit-into-another-persons-pr).

----- UNIT 16 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Install Service Catalog in your Kubernetes cluster
Type: code_block
Context before:
```shell
helm install catalog svc-cat/catalog --namespace catalog
```
UNIT TEXT:
<<<
```shell
helm install svc-cat/catalog --name catalog --namespace catalog
```
>>>

----- UNIT 17 -----
Page: tasks/administer-cluster/reconfigure-kubelet.md
Section: Reconfigure a Node's Kubelet in a Live Cluster > Before you begin
Type: paragraph
UNIT TEXT:
<<<
You need to have a Kubernetes cluster.
You also need kubectl v1.11 or higher, configured to communicate with your cluster.
[[version-check]]
Your cluster API server version (eg v1.12) must be no more than one minor
version away from the version of kubectl that you are using. For example,
if your cluster is running v1.16 then you can use kubectl v1.15, v1.16
or v1.17; other combinations
[aren't supported](/docs/setup/release/version-skew-policy/#kubectl).
>>>
Context after:
Some of the examples use the command line tool
[jq](https://stedolan.github.io/jq/). You do not need `jq` to complete the task,
because there are manual alternatives.

----- UNIT 18 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using other package management
Type: paragraph
UNIT TEXT:
<<<
If you are on Ubuntu or another Linux distribution that support [snap](https://snapcraft.io/docs/core/install) package manager, kubectl is available as a [snap](https://snapcraft.io/) application.
>>>
Context after:
```shell
snap install kubectl --classic

kubectl version --client
```

----- UNIT 19 -----
Page: concepts/workloads/controllers/statefulset.md
Section: StatefulSets > Update Strategies
Type: paragraph
UNIT TEXT:
<<<
In Kubernetes 1.7 and later, StatefulSet's `.spec.updateStrategy` field allows you to configure
and disable automated rolling updates for containers, labels, resource request/limits, and
annotations for the Pods in a StatefulSet.
>>>

----- UNIT 20 -----
Page: concepts/extend-kubernetes/api-extension/apiserver-aggregation.md
Section: Extending the Kubernetes API with the aggregation layer
Type: paragraph
UNIT TEXT:
<<<
The aggregation layer allows Kubernetes to be extended with additional APIs, beyond what is offered by the core Kubernetes APIs.
The additional APIs can either be ready-made solutions such as [service-catalog](/docs/concepts/extend-kubernetes/service-catalog/), or APIs that you develop yourself.
>>>
Context after:
The aggregation layer is different from [Custom Resources](/docs/concepts/extend-kubernetes/api-extension/custom-resources/), which are a way to make the kube-apiserver recognise new kinds of object.

----- UNIT 21 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with the Kubernetes certificates API > Set up a signer
Type: paragraph
Context before:
The Kubernetes Certificate Authority does not work out of the box.
You can configure an external signer such as [cert-manager](https://docs.cert-manager.io/en/latest/tasks/issuers/setup-ca.html), or you can use the built-in signer.
UNIT TEXT:
<<<
The built-in signer is part of [`kube-controller-manager`](/docs/reference/command-line-tools-reference/kube-controller-manager/).
>>>
Context after:
To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.

----- UNIT 22 -----
Page: concepts/workloads/controllers/garbage-collection.md
Section: Garbage Collection > Controlling how the garbage collector deletes dependents > Additional note on Deployments
Type: paragraph
UNIT TEXT:
<<<
Prior to 1.7, When using cascading deletes with Deployments you *must* use `propagationPolicy: Foreground`
to delete not only the ReplicaSets created, but also their Pods. If this type of _propagationPolicy_
is not used, only the ReplicaSets will be deleted, and the Pods will be orphaned.
See [kubeadm/#149](https://github.com/kubernetes/kubeadm/issues/149#issuecomment-284766613) for more information.
>>>

----- UNIT 23 -----
Page: tasks/service-catalog/install-service-catalog-using-helm.md
Section: Install Service Catalog using Helm > Install Service Catalog in your Kubernetes cluster
Type: code_block
Context before:
Install Service Catalog from the root of the Helm repository using the following command:
UNIT TEXT:
<<<
```shell
helm install catalog svc-cat/catalog --namespace catalog
```
>>>
Context after:
```shell
helm install svc-cat/catalog --name catalog --namespace catalog
```

----- UNIT 24 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using native package management
Type: paragraph
Context before:
sudo apt-get update && sudo apt-get install -y apt-transport-https gnupg2 curl
curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
echo "deb https://apt.kubernetes.io/ kubernetes-xenial main" | sudo tee -a /etc/apt/sources.list.d/kubernetes.list
sudo apt-get update
sudo apt-get install -y kubectl
UNIT TEXT:
<<<
cat <<EOF > /etc/yum.repos.d/kubernetes.repo
[kubernetes]
name=Kubernetes
baseurl=https://packages.cloud.google.com/yum/repos/kubernetes-el7-x86_64
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
EOF
yum install -y kubectl
>>>

----- UNIT 25 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Example use case
Type: paragraph
Context before:
An application developer wants to use message queuing as part of their application running in a Kubernetes cluster.
However, they do not want to deal with the overhead of setting such a service up and administering it themselves.
Fortunately, there is a cloud provider that offers message queuing as a managed service through its service broker.
UNIT TEXT:
<<<
A cluster operator can setup Service Catalog and use it to communicate with the cloud provider's service broker to provision an instance of the message queuing service and make it available to the application within the Kubernetes cluster.
The application developer therefore does not need to be concerned with the implementation details or management of the message queue.
The application can simply use it as a service.
>>>

----- UNIT 26 -----
Page: tasks/service-catalog/install-service-catalog-using-sc.md
Section: Install Service Catalog using SC
Type: paragraph
UNIT TEXT:
<<<
[[glossary_definition length="all" prepend="Service Catalog is" term_id="service-catalog"]]
>>>
Context after:
You can use the GCP [Service Catalog Installer](https://github.com/GoogleCloudPlatform/k8s-service-catalog#installation)
tool to easily install or uninstall Service Catalog on your Kubernetes cluster, linking it to
Google Cloud projects.

----- UNIT 27 -----
Page: tasks/administer-cluster/cluster-upgrade.md
Section: Upgrade A Cluster > Upgrade approaches > kubeadm
Type: paragraph
Context before:
If your cluster was deployed using the `kubeadm` tool, refer to
[Upgrading kubeadm clusters](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/)
for detailed information on how to upgrade the cluster.
UNIT TEXT:
<<<
Once you have upgraded the cluster, remember to
[install the latest version of `kubectl`](/docs/tasks/tools/install-kubectl/).
>>>

----- UNIT 28 -----
Page: tutorials/stateless-application/expose-external-ip-address.md
Section: Exposing an External IP Address to Access an Application in a Cluster > Before you begin
Type: list
UNIT TEXT:
<<<
* Install [kubectl](/docs/tasks/tools/install-kubectl/).
* Use a cloud provider like Google Kubernetes Engine or Amazon Web Services to
  create a Kubernetes cluster. This tutorial creates an
  [external load balancer](/docs/tasks/access-application-cluster/create-external-load-balancer/),
  which requires a cloud provider.
* Configure `kubectl` to communicate with your Kubernetes API server. For instructions, see the
  documentation for your cloud provider.
>>>

----- UNIT 29 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog
Type: paragraph
UNIT TEXT:
<<<
[[glossary_definition length="all" prepend="Service Catalog is" term_id="service-catalog"]]
>>>
Context after:
A service broker, as defined by the [Open service broker API spec](https://github.com/openservicebrokerapi/servicebroker/blob/v2.13/spec.md), is an endpoint for a set of managed services offered and maintained by a third-party, which could be a cloud provider such as AWS, GCP, or Azure.
Some examples of managed services are Microsoft Azure Cloud Queue, Amazon Simple Queue Service, and Google Cloud Pub/Sub, but they can be any software offering that can be used by an application.

----- UNIT 30 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Architecture > API Resources
Type: paragraph
UNIT TEXT:
<<<
Service Catalog installs the `servicecatalog.k8s.io` API and provides the following Kubernetes resources:
>>>
Context after:
* `ClusterServiceBroker`: An in-cluster representation of a service broker, encapsulating its server connection details.
These are created and managed by cluster operators who wish to use that broker server to make new types of managed services available within their cluster.
* `ClusterServiceClass`: A managed service offered by a particular service broker.
When a new `ClusterServiceBroker` resource is added to the cluster, the Service Catalog controller connects to the service broker to obtain a list of available managed services. It then creates a new `ClusterServiceClass` resource correspon

----- UNIT 31 -----
Page: tasks/service-catalog/install-service-catalog-using-sc.md
Section: Install Service Catalog using SC
Type: paragraph
Context before:
You can use the GCP [Service Catalog Installer](https://github.com/GoogleCloudPlatform/k8s-service-catalog#installation)
tool to easily install or uninstall Service Catalog on your Kubernetes cluster, linking it to
Google Cloud projects.
UNIT TEXT:
<<<
Service Catalog itself can work with any kind of managed service, not just Google Cloud.
>>>

----- UNIT 32 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Example use case
Type: paragraph
UNIT TEXT:
<<<
An application developer wants to use message queuing as part of their application running in a Kubernetes cluster.
However, they do not want to deal with the overhead of setting such a service up and administering it themselves.
Fortunately, there is a cloud provider that offers message queuing as a managed service through its service broker.
>>>
Context after:
A cluster operator can setup Service Catalog and use it to communicate with the cloud provider's service broker to provision an instance of the message queuing service and make it available to the application within the Kubernetes cluster.
The application developer therefore does not need to be concerned with the implementation details or management of the message queue.
The application can simply use it as a service.

----- UNIT 33 -----
Page: tasks/access-application-cluster/configure-dns-cluster.md
Section: Configure DNS for a Cluster
Type: paragraph
UNIT TEXT:
<<<
Kubernetes offers a DNS cluster addon, which most of the supported environments enable by default. In Kubernetes version 1.11 and later, CoreDNS is recommended and is installed by default with kubeadm.
>>>
Context after:
For more information on how to configure CoreDNS for a Kubernetes cluster, see the [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/). An example demonstrating how to use Kubernetes DNS with kube-dns, see the [Kubernetes DNS sample plugin](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns).

----- UNIT 34 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl
Type: paragraph
UNIT TEXT:
<<<
The Kubernetes command-line tool, [kubectl](/docs/reference/kubectl/kubectl/), allows
you to run commands against Kubernetes clusters.
You can use kubectl to deploy applications, inspect and manage cluster resources,
and view logs. For a complete list of kubectl operations, see
[Overview of kubectl](/docs/reference/kubectl/overview/).
>>>

----- UNIT 35 -----
Page: setup/production-environment/tools/kubespray.md
Section: Installing Kubernetes with Kubespray > Feedback
Type: list
UNIT TEXT:
<<<
* Slack Channel: [#kubespray](https://kubernetes.slack.com/messages/kubespray/) (You can get your invite [here](https://slack.k8s.io/))
* [GitHub Issues](https://github.com/kubernetes-sigs/kubespray/issues)
>>>

----- UNIT 36 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog > Architecture
Type: paragraph
Context before:
Service Catalog uses the [Open service broker API](https://github.com/openservicebrokerapi/servicebroker) to communicate with service brokers, acting as an intermediary for the Kubernetes API Server to negotiate the initial provisioning and retrieve the credentials necessary for the application to use a managed service.
UNIT TEXT:
<<<
It is implemented as an extension API server and a controller, using etcd for storage. It also uses the [aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/) available in Kubernetes 1.7+ to present its API.
>>>
Context after:
<br>

----- UNIT 37 -----
Page: tasks/inject-data-application/environment-variable-expose-pod-information.md
Section: Expose Pod Information to Containers Through Environment Variables > Use Pod fields as values for environment variables
Type: paragraph
Context before:
```shell
kubectl exec -it dapi-envars-fieldref -- sh
```
UNIT TEXT:
<<<
In your shell, view the environment variables:
>>>
Context after:
```shell
/# printenv
```

----- UNIT 38 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install kubectl binary with curl on Linux
Type: list
UNIT TEXT:
<<<
1. Download the latest release with the command:

    ```
    curl -LO "https://storage.googleapis.com/kubernetes-release/release/$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)/bin/linux/amd64/kubectl"
    ```

    To download a specific version, replace the `$(curl -s https://storage.googleapis.com/kubernetes-release/release/stable.txt)` portion of the command with the specific version.

    For example, to download version [[param "fullversion"]] on Linux, type:

    ```
    curl -LO https://storage.googleapis.com/kubernetes-release/release/[[param "fullversion"]]/bin/linux/amd64/kubectl
    ```

2. Make the kubectl binary executable.

    ```
    chmod +x ./kubectl
    ```

3. Move the binary in to your PATH.

    ```
    sudo mv ./kubectl /usr/local/bin/kubectl
    ```
4. Test to ensure the version you installed is up-to-date:

    ```
    kubectl version --client
    ```
>>>

----- UNIT 39 -----
Page: concepts/extend-kubernetes/service-catalog.md
Section: Service Catalog
Type: paragraph
Context before:
A service broker, as defined by the [Open service broker API spec](https://github.com/openservicebrokerapi/servicebroker/blob/v2.13/spec.md), is an endpoint for a set of managed services offered and maintained by a third-party, which could be a cloud provider such as AWS, GCP, or Azure.
Some examples of managed services are Microsoft Azure Cloud Queue, Amazon Simple Queue Service, and Google Cloud Pub/Sub, but they can be any software offering that can be used by an application.
UNIT TEXT:
<<<
Using Service Catalog, a cluster operator can browse the list of managed services offered by a service broker, provision an instance of a managed service, and bind with it to make it available to an application in the Kubernetes cluster.
>>>

----- UNIT 40 -----
Page: tasks/tools/install-kubectl.md
Section: Install and Set Up kubectl > Install kubectl on Linux > Install using other package management
Type: code_block
Context before:
If you are on Ubuntu or another Linux distribution that support [snap](https://snapcraft.io/docs/core/install) package manager, kubectl is available as a [snap](https://snapcraft.io/) application.
UNIT TEXT:
<<<
```shell
snap install kubectl --classic

kubectl version --client
```
>>>
Context after:
If you are on Linux and using [Homebrew](https://docs.brew.sh/Homebrew-on-Linux) package manager, kubectl is available for [installation](https://docs.brew.sh/Homebrew-on-Linux#install).

Now answer with 40 JSON lines, n = 1..40.