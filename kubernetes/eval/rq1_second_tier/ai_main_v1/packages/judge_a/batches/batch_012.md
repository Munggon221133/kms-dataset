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
{"batch": "batch_012", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_012". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: By default, kubectl looks for a file named `config` in the `$HOME/.kube` directory.
Old value: config in $HOME/.kube
New value: config in $HOME/.config/kube

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -19,3 +19,4 @@
 
-By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
+Starting with Kubernetes v1.21, `kubectl` looks for a file named `config` in the `$HOME/.config/kube` directory by default.
+The `$HOME/.kube` directory is no longer searched.
 You can specify other kubeconfig files by setting the `KUBECONFIG` environment
@@ -63,3 +64,3 @@
 required. If the `KUBECONFIG` environment variable doesn't exist,
-`kubectl` uses the default kubeconfig file, `$HOME/.kube/config`.
+`kubectl` uses the default kubeconfig file, `$HOME/.config/kube/config`.
 
@@ -101,3 +102,3 @@
 
-   Otherwise, use the default kubeconfig file, `$HOME/.kube/config`, with no merging.
+   Otherwise, use the default kubeconfig file, `$HOME/.config/kube/config`, with no merging.
 
@@ -142,3 +143,3 @@
 File references on the command line are relative to the current working directory.
-In `$HOME/.kube/config`, relative paths are stored relatively, and absolute paths
+In `$HOME/.config/kube/config`, relative paths are stored relatively, and absolute paths
 are stored absolutely.
~~~~

----- UNIT 1 -----
Page: concepts/storage/volume-pvc-datasource.md
Section: CSI Volume Cloning > Introduction
Type: paragraph
UNIT TEXT:
<<<
The CSI Volume Cloning feature adds support for specifying existing PVCs in the `dataSource` field to indicate a user would like to clone a volume.
>>>
Context after:
A Clone is defined as a duplicate of an existing Kubernetes Volume that can be consumed as any standard Volume would be. The only difference is that upon provisioning, rather than creating a "new" empty Volume, the back end device creates an exact duplicate of the specified Volume.

----- UNIT 2 -----
Page: contribute/localization.md
Section: Localizing Kubernetes documentation > Minimum required content > Setting up the OWNERS files
Type: paragraph
Context before:
```yaml
# See the OWNERS docs at https://go.k8s.io/owners

# This is the localization project for Spanish.
# Teams and members are visible at https://github.com/orgs/kubernetes/teams.

reviewers:
- sig-docs-es-reviews

approvers:
- sig-docs-es-owners

labels:
- language/es
```
UNIT TEXT:
<<<
After adding the language-specific `OWNERS` file, update the [root `OWNERS_ALIASES`](https://git.k8s.io/website/OWNERS_ALIASES) file with the new Kubernetes teams for the localization, `sig-docs-**-owners` and `sig-docs-**-reviews`.
>>>
Context after:
For each team, add the list of GitHub users requested in [Add your localization team in GitHub](#add-your-localization-team-in-github), in alphabetical order.

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: tasks/administer-cluster/network-policy-provider/cilium-network-policy.md
Section: Use Cilium for NetworkPolicy
Type: paragraph
Context before:
This page shows how to use Cilium for NetworkPolicy.
UNIT TEXT:
<<<
For background on Cilium, read the [Introduction to Cilium](https://docs.cilium.io/en/stable/intro).
>>>

----- UNIT 5 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable
Type: paragraph
UNIT TEXT:
<<<
See whether you have an environment variable named `KUBECONFIG`. If so, save the
current value of your `KUBECONFIG` environment variable, so you can restore it later.
For example:
>>>

----- UNIT 6 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: paragraph
Context before:
```shell
$Env:KUBECONFIG_SAVED=$ENV:KUBECONFIG
```
UNIT TEXT:
<<<
The `KUBECONFIG` environment variable is a list of paths to configuration files. The list is
colon-delimited for Linux and Mac, and semicolon-delimited for Windows. If you have
a `KUBECONFIG` environment variable, familiarize yourself with the configuration files
in the list.
>>>
Context after:
Temporarily append two paths to your `KUBECONFIG` environment variable. For example:

----- UNIT 7 -----
Page: tasks/inject-data-application/downward-api-volume-expose-pod-information.md
Section: Expose Pod Information to Containers Through Files > Store Container fields
Type: paragraph
Context before:
Look at the `items` array under `downwardAPI`. Each element of the array is a
DownwardAPIVolumeFile.
UNIT TEXT:
<<<
The first element specifies that in the Container named `client-container`,
the value of the `limits.cpu` field in the format specified by `1m` should be
stored in a file named `cpu_limit`. The `divisor` field is optional and has the
default value of `1` which means cores for cpu and bytes for memory.
>>>
Context after:
Create the Pod:

----- UNIT 8 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > The KUBECONFIG environment variable
Type: paragraph
UNIT TEXT:
<<<
The `KUBECONFIG` environment variable holds a list of kubeconfig files.
For Linux and Mac, the list is colon-delimited. For Windows, the list
is semicolon-delimited. The `KUBECONFIG` environment variable is not
required. If the `KUBECONFIG` environment variable doesn't exist,
`kubectl` uses the default kubeconfig file, `$HOME/.kube/config`.
>>>
Context after:
If the `KUBECONFIG` environment variable does exist, `kubectl` uses
an effective configuration that is the result of merging the files
listed in the `KUBECONFIG` environment variable.

----- UNIT 9 -----
Page: tasks/tools/_index.md
Section: Install Tools > kubectl
Type: paragraph
UNIT TEXT:
<<<
The Kubernetes command-line tool, `kubectl`, allows you to run commands against
Kubernetes clusters. You can use `kubectl` to deploy applications, inspect and
manage cluster resources, and view logs.
>>>
Context after:
See [Install and Set Up `kubectl`](/docs/tasks/tools/install-kubectl/) for
information about how to download and install `kubectl` and set it up for
accessing your cluster.

----- UNIT 10 -----
Page: tasks/administer-cluster/kubelet-config-file.md
Section: Set Kubelet parameters via a config file > Start a Kubelet process configured via the config file
Type: paragraph
Context before:
Note that command line flags which target the same value as a config file will override that value.
This helps ensure backwards compatibility with the command-line API.
UNIT TEXT:
<<<
Note that relative file paths in the Kubelet config file are resolved relative to the
location of the Kubelet config file, whereas relative paths in command line flags are resolved
relative to the Kubelet's current working directory.
>>>
Context after:
Note that some default values differ between command-line flags and the Kubelet config file.
If `--config` is provided and the values are not specified via the command line, the
defaults for the `KubeletConfiguration` version apply.
In the above example, this version is `kubelet.config.k8s.io/v1beta1`.

----- UNIT 11 -----
Page: reference/using-api/server-side-apply.md
Section: Server-Side Apply > Upgrading from client-side apply to server-side apply
Type: paragraph
Context before:
```shell
kubectl apply --server-side [--dry-run=server]
```
UNIT TEXT:
<<<
By default, field management of the object transfers from client-side apply to
kubectl server-side apply without encountering conflicts.
>>>
Context after:
Caution:
Keep the `last-applied-configuration` annotation up to date.
The annotation infers client-side apply's managed fields.
Any fields not managed by client-side apply raise conflicts.

----- UNIT 12 -----
Page: tasks/configmap-secret/managing-secret-using-config-file.md
Section: Managing Secret using Configuration File > Create the Config file
Type: paragraph
Context before:
```
MWYyZDFlMmU2N2Rm
```
UNIT TEXT:
<<<
Write a Secret config file that looks like this:
>>>
Context after:
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecret
type: Opaque
data:
  username: YWRtaW4=
  password: MWYyZDFlMmU2N2Rm
```

----- UNIT 13 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: paragraph
Context before:
The `KUBECONFIG` environment variable is a list of paths to configuration files. The list is
colon-delimited for Linux and Mac, and semicolon-delimited for Windows. If you have
a `KUBECONFIG` environment variable, familiarize yourself with the configuration files
in the list.
UNIT TEXT:
<<<
Temporarily append two paths to your `KUBECONFIG` environment variable. For example:
>>>

----- UNIT 14 -----
Page: concepts/cluster-administration/logging.md
Section: Logging Architecture > Cluster-level logging architectures > Using a sidecar container with the logging agent > Sidecar container with a logging agent
Type: paragraph
Context before:
[[codenew file="admin/logging/two-files-counter-pod-agent-sidecar.yaml"]]
UNIT TEXT:
<<<
After some time you can find log messages in the Stackdriver interface.
>>>
Context after:
Remember, that this is just an example and you can actually replace fluentd
with any logging agent, reading from any source inside an application
container.

----- UNIT 15 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Using labels effectively
Type: paragraph
Context before:
```yaml
     labels:
        app: guestbook
        tier: frontend
```
UNIT TEXT:
<<<
while the Redis master and slave would have different `tier` labels, and perhaps even an additional `role` label:
>>>
Context after:
```yaml
     labels:
        app: guestbook
        tier: backend
        role: master
```

----- UNIT 16 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl
Type: paragraph
Context before:
The kubectl command line tool lets you control Kubernetes clusters.
For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other [kubeconfig](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
files by setting the KUBECONFIG environment variable or by setting the
[`--kubeconfig`](/docs/concepts/configuration/organize-cluster-access-kubeconfig/) flag.
UNIT TEXT:
<<<
This overview covers `kubectl` syntax, describes the command operations, and provides common examples.
For details about each command, including all the supported flags and subcommands, see the
[kubectl](/docs/reference/generated/kubectl/kubectl-commands/) reference documentation.
For installation instructions see [installing kubectl](/docs/tasks/tools/install-kubectl/).
>>>

----- UNIT 17 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: code_block
Context before:
In your `config-exercise` directory, enter this command:
UNIT TEXT:
<<<
```shell
kubectl config view
```
>>>
Context after:
The output shows merged information from all the files listed in your `KUBECONFIG`
environment variable. In particular, notice that the merged information has the
`dev-ramp-up` context from the `config-demo-2` file and the three contexts from
the `config-demo` file:

----- UNIT 18 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Linux
Type: code_block
UNIT TEXT:
<<<
```shell
export KUBECONFIG=$KUBECONFIG:config-demo:config-demo-2
```
>>>

----- UNIT 19 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Supporting multiple clusters, users, and authentication mechanisms
Type: list
Context before:
Suppose you have several clusters, and your users and components authenticate
in a variety of ways. For example:
UNIT TEXT:
<<<
- A running kubelet might authenticate using certificates.
- A user might authenticate using tokens.
- Administrators might have sets of certificates that they provide to individual users.
>>>
Context after:
With kubeconfig files, you can organize your clusters, users, and namespaces.
You can also define contexts to quickly and easily switch between
clusters and namespaces.

----- UNIT 20 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Pods in a StatefulSet > Writing to Stable Storage
Type: paragraph
Context before:
As the cluster used in this tutorial is configured to dynamically provision PersistentVolumes,
the PersistentVolumes were created and bound automatically.
UNIT TEXT:
<<<
The NGINX webserver, by default, serves an index file from
`/usr/share/nginx/html/index.html`. The `volumeMounts` field in the
StatefulSet's `spec` ensures that the `/usr/share/nginx/html` directory is
backed by a PersistentVolume.
>>>
Context after:
Write the Pods' hostnames to their `index.html` files and verify that the NGINX
webservers serve the hostnames:

----- UNIT 21 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > API objects > Aggregated ClusterRoles > Role examples
Type: paragraph
Context before:
The following examples are excerpts from Role or ClusterRole objects, showing only
the `rules` section.
UNIT TEXT:
<<<
Allow reading `"pods"` resources in the core
API Group:
>>>
Context after:
```yaml
rules:
- apiGroups: [""]
  #
  # at the HTTP level, the name of the resource for accessing Pod
  # objects is "pods"
  resources: ["pods"]
  verbs: ["get", "list", "watch"]
```

----- UNIT 22 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking > How to implement the Kubernetes networking model
Type: paragraph
Context before:
There are a number of ways that this network model can be implemented. This
document is not an exhaustive study of the various methods, but hopefully serves
as an introduction to various technologies and serves as a jumping-off point.
UNIT TEXT:
<<<
The following networking options are sorted alphabetically - the order does not
imply any preferential status.
>>>
Context after:
[[thirdparty-content]]

----- UNIT 23 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Configuration
Type: paragraph
Context before:
ble.
      provideClusterInfo: true
clusters:
- name: my-cluster
  cluster:
    server: "https://172.17.4.100:6443"
    certificate-authority: "/etc/kubernetes/ca.pem"
    extensions:
    - name: client.authentication.k8s.io/exec # reserved extension name for per cluster exec config
      extension:
        arbitrary: config
        this: can be provided via the KUBERNETES_EXEC_INFO environment variable upon setting provideClusterInfo
        you: ["can", "put", "anything", "here"]
contexts:
- name: my-cluster
  context:
    cluster: my-cluster
    user: my-user
current-context: my-cluster
```
UNIT TEXT:
<<<
Relative command paths are interpreted as relative to the directory of the config file. If
KUBECONFIG is set to `/home/jane/kubeconfig` and the exec command is `./bin/example-client-go-exec-plugin`,
the binary `/home/jane/bin/example-client-go-exec-plugin` is executed.
>>>
Context after:
```yaml
- name: my-user
  user:
    exec:
      # Path relative to the directory of the kubeconfig
      command: "./bin/example-client-go-exec-plugin"
      apiVersion: "client.authentication.k8s.io/v1beta1"
```

----- UNIT 24 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Explore the $HOME/.kube directory
Type: paragraph
Context before:
If you already have a cluster, and you can use `kubectl` to interact with
the cluster, then you probably have a file named `config` in the `$HOME/.kube`
directory.
UNIT TEXT:
<<<
Go to `$HOME/.kube`, and see what files are there. Typically, there is a file named
`config`. There might also be other configuration files in this directory. Briefly
familiarize yourself with the contents of these files.
>>>

----- UNIT 25 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Create a second configuration file
Type: paragraph
UNIT TEXT:
<<<
In your `config-exercise` directory, create a file named `config-demo-2` with this content:
>>>
Context after:
```shell
apiVersion: v1
kind: Config
preferences: {}

contexts:
- context:
    cluster: development
    namespace: ramp
    user: developer
  name: dev-ramp-up
```

----- UNIT 26 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files
Type: paragraph
UNIT TEXT:
<<<
Use kubeconfig files to organize information about clusters, users, namespaces, and
authentication mechanisms. The `kubectl` command-line tool uses kubeconfig files to
find the information it needs to choose a cluster and communicate with the API server
of a cluster.
>>>
Context after:
Note:
A file that is used to configure access to clusters is called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.

----- UNIT 27 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files
Type: paragraph
Context before:
Note:
A file that is used to configure access to clusters is called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.
UNIT TEXT:
<<<
By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.
>>>
Context after:
For step-by-step instructions on creating and specifying kubeconfig files, see
[Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters).

----- UNIT 28 -----
Page: tutorials/stateful-application/basic-stateful-set.md
Section: StatefulSet Basics > Deleting StatefulSets > Non-Cascading Delete
Type: paragraph
Context before:
```
statefulset.apps "web" deleted
```
UNIT TEXT:
<<<
Get the Pods, to examine their status:
>>>
Context after:
```shell
kubectl get pods -l app=nginx
```

----- UNIT 29 -----
Page: reference/access-authn-authz/abac.md
Section: Using ABAC Authorization > Kubectl
Type: paragraph
Context before:
* `/api`, `/api/*`, `/apis`, and `/apis/*` for API version negotiation.
* `/version` for retrieving the server version via `kubectl version`.
* `/swaggerapi/*` for create/update operations.
UNIT TEXT:
<<<
To inspect the HTTP calls involved in a specific kubectl operation you can turn
up the verbosity:
>>>
Context after:
    kubectl --v=8 version

----- UNIT 30 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Append $HOME/.kube/config to your KUBECONFIG environment variable > Windows Powershell
Type: paragraph
Context before:
```shell
$Env:KUBECONFIG="$Env:KUBECONFIG;$HOME\.kube\config"
```
UNIT TEXT:
<<<
View configuration information merged from all the files that are now listed
in your `KUBECONFIG` environment variable. In your config-exercise directory, enter:
>>>
Context after:
```shell
kubectl config view
```

----- UNIT 31 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files
Type: paragraph
Context before:
Use kubeconfig files to organize information about clusters, users, namespaces, and
authentication mechanisms. The `kubectl` command-line tool uses kubeconfig files to
find the information it needs to choose a cluster and communicate with the API server
of a cluster.
UNIT TEXT:
<<<
Note:
A file that is used to configure access to clusters is called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.
>>>
Context after:
By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.

----- UNIT 32 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters
Type: paragraph
UNIT TEXT:
<<<
This page shows how to configure access to multiple clusters by using
configuration files. After your clusters, users, and contexts are defined in
one or more configuration files, you can quickly switch between clusters by using the
`kubectl config use-context` command.
>>>
Context after:
Note:
A file that is used to configure access to a cluster is sometimes called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.

----- UNIT 33 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Configuration
Type: code_block
Context before:
Relative command paths are interpreted as relative to the directory of the config file. If
KUBECONFIG is set to `/home/jane/kubeconfig` and the exec command is `./bin/example-client-go-exec-plugin`,
the binary `/home/jane/bin/example-client-go-exec-plugin` is executed.
UNIT TEXT:
<<<
```yaml
- name: my-user
  user:
    exec:
      # Path relative to the directory of the kubeconfig
      command: "./bin/example-client-go-exec-plugin"
      apiVersion: "client.authentication.k8s.io/v1beta1"
```
>>>

----- UNIT 34 -----
Page: tutorials/stateful-application/zookeeper.md
Section: Running ZooKeeper, A Distributed System Coordinator > Creating a ZooKeeper Ensemble > Facilitating Leader Election
Type: paragraph
Context before:
The A records in [Kubernetes DNS](/docs/concepts/services-networking/dns-pod-service/) resolve the FQDNs to the Pods' IP addresses. If Kubernetes reschedules the Pods, it will update the A records with the Pods' new IP addresses, but the A records names will not change.
UNIT TEXT:
<<<
ZooKeeper stores its application configuration in a file named `zoo.cfg`. Use `kubectl exec` to view the contents of the `zoo.cfg` file in the `zk-0` Pod.
>>>
Context after:
```shell
kubectl exec zk-0 -- cat /opt/zookeeper/conf/zoo.cfg
```

----- UNIT 35 -----
Page: tasks/run-application/horizontal-pod-autoscale-walkthrough.md
Section: Horizontal Pod Autoscaler Walkthrough > Autoscaling on multiple metrics and custom metrics
Type: paragraph
Context before:
```shell
kubectl get hpa.v2beta2.autoscaling -o yaml > /tmp/hpa-v2.yaml
```
UNIT TEXT:
<<<
Open the `/tmp/hpa-v2.yaml` file in an editor, and you should see YAML which looks like this:
>>>
Context after:
```yaml
apiVersion: autoscaling/v2beta2
kind: HorizontalPodAutoscaler
metadata:
  name: php-apache
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: php-apache
  minReplicas: 1
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 50
status:
  observedGeneration: 1
  lastScaleTime: <some-time>
  currentReplicas: 1
  desiredReplicas: 1
  currentMetrics:
  - type: Resource
    resource:
      name: cpu
      current:
        averageUtilization: 0
        averageValue: 0
```

----- UNIT 36 -----
Page: concepts/storage/storage-capacity.md
Section: Storage Capacity > Scheduling
Type: list
Context before:
Storage capacity information is used by the Kubernetes scheduler if:
UNIT TEXT:
<<<
- the `CSIStorageCapacity` feature gate is true,
- a Pod uses a volume that has not been created yet,
- that volume uses a StorageClass which references a CSI driver and
  uses `WaitForFirstConsumer` [volume binding
  mode](/docs/concepts/storage/storage-classes/#volume-binding-mode),
  and
- the `CSIDriver` object for the driver has `StorageCapacity` set to
  true.
>>>
Context after:
In that case, the scheduler only considers nodes for the Pod which
have enough storage available to them. This check is very
simplistic and only compares the size of the volume against the
capacity listed in `CSIStorageCapacity` objects with a topology that
includes the node.

----- UNIT 37 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Where certificates are stored
Type: paragraph
UNIT TEXT:
<<<
If you install Kubernetes with kubeadm, certificates are stored in `/etc/kubernetes/pki`. All paths in this documentation are relative to that directory.
>>>

----- UNIT 38 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: paragraph
Context before:
Suppose you have two clusters, one for development work and one for scratch work.
In the `development` cluster, your frontend developers work in a namespace called `frontend`,
and your storage developers work in a namespace called `storage`. In your `scratch` cluster,
developers work in the default namespace, or they create auxiliary namespaces as they
see fit. Access to the development cluster requires authentication by certificate. Access
to the scratch cluster requires authentication by username and password.
UNIT TEXT:
<<<
Create a directory named `config-exercise`. In your
`config-exercise` directory, create a file named `config-demo` with this content:
>>>
Context after:
```shell
apiVersion: v1
kind: Config
preferences: {}

clusters:
- cluster:
  name: development
- cluster:
  name: scratch

users:
- name: developer
- name: experimenter

contexts:
- context:
  name: dev-frontend
- context:
  name: dev-storage
- context:
  name: exp-scratch
```

----- UNIT 39 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > File references
Type: paragraph
UNIT TEXT:
<<<
File and path references in a kubeconfig file are relative to the location of the kubeconfig file.
File references on the command line are relative to the current working directory.
In `$HOME/.kube/config`, relative paths are stored relatively, and absolute paths
are stored absolutely.
>>>

----- UNIT 40 -----
Page: setup/production-environment/tools/kubeadm/high-availability.md
Section: Creating Highly Available clusters with kubeadm > External etcd nodes > Set up the first control plane node
Type: list
Context before:
The following steps are similar to the stacked etcd setup:
UNIT TEXT:
<<<
1. Run `sudo kubeadm init --config kubeadm-config.yaml --upload-certs` on this node.

1. Write the output join commands that are returned to a text file for later use.

1. Apply the CNI plugin of your choice. The given example is for Weave Net:

    ```sh
    kubectl apply -f "https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n')"
    ```
>>>

Now answer with 40 JSON lines, n = 1..40.