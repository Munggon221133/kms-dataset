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
{"batch": "batch_107", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_107". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The kubeconfig file can be specified with the --kubeconfig flag.
Old value: --kubeconfig
New value: --kube-config-file

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -22,3 +22,5 @@
 variable or by setting the
-[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.
+[`--kube-config-file`](/docs/reference/generated/kubectl/kubectl/) flag.
+Starting with Kubernetes v1.21, the `--kube-config-file` flag replaces `--kubeconfig`;
+the `--kubeconfig` flag is no longer supported.
 
@@ -82,3 +84,3 @@
 
-1. If the `--kubeconfig` flag is set, use only the specified file. Do not merge.
+1. If the `--kube-config-file` flag is set, use only the specified file. Do not merge.
    Only one instance of this flag is allowed.
~~~~

----- UNIT 1 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
kubectl plugin list
```
UNIT TEXT:
<<<
The output is similar to:
>>>
Context after:
```
The following kubectl-compatible plugins are available:

/usr/local/bin/kubectl-hello
/usr/local/bin/kubectl-foo
/usr/local/bin/kubectl-bar
```

----- UNIT 2 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects > Syntax > Example
Type: code_block
Context before:
To print a list of pods sorted by name, you run:
UNIT TEXT:
<<<
```shell
kubectl get pods --sort-by=.metadata.name
```
>>>

----- UNIT 3 -----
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

----- UNIT 4 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: code_block
Context before:
Set the current context:
UNIT TEXT:
<<<
```shell
kubectl config --kubeconfig=config-demo use-context dev-frontend
```
>>>
Context after:
Now whenever you enter a `kubectl` command, the action will apply to the cluster,
and namespace listed in the `dev-frontend` context. And the command will use
the credentials of the user listed in the `dev-frontend` context.

----- UNIT 5 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
```bash
chmod a+x ./kubectl-hello

# and move it to a location in our PATH
sudo mv ./kubectl-hello /usr/local/bin
sudo chown root:root /usr/local/bin

# You have now created and "installed" a kubectl plugin.
# You can begin using this plugin by invoking it from kubectl as if it were a regular command
kubectl hello
```
UNIT TEXT:
<<<
```
hello world
```
>>>
Context after:
```shell
# You can "uninstall" a plugin, by removing it from the folder in your
# $PATH where you placed it
sudo rm /usr/local/bin/kubectl-hello
```

----- UNIT 6 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Linux
Type: code_block
UNIT TEXT:
<<<
```shell
export KUBECONFIG=$KUBECONFIG:config-demo:config-demo-2
```
>>>

----- UNIT 7 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Merging kubeconfig files
Type: list
Context before:
Here are the rules that `kubectl` uses when it merges kubeconfig files:
UNIT TEXT:
<<<
1. If the `--kubeconfig` flag is set, use only the specified file. Do not merge.
   Only one instance of this flag is allowed.

   Otherwise, if the `KUBECONFIG` environment variable is set, use it as a
   list of files that should be merged.
   Merge the files listed in the `KUBECONFIG` environment variable
   according to these rules:

   * Ignore empty filenames.
   * Produce errors for files with content that cannot be deserialized.
   * The first file to set a particular value or map key wins.
   * Never change the value or map key.
     Example: Preserve the context of the first file to set `current-context`.
     Example: If two files specify a `red-user`, use only values from the first file's `red-user`.
     Even if the second file has non-conflicting entries under `red-user`, discard them.

   For an example of setting the `KUBECONFIG` environment variable, see
   [Setting the KUBECONFIG environment variable](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/#set-the-kubeconfig-environment-variable).

   Otherwise, use the default kubeconfig file, `$HOME/.kube/config`, with no merging.

1. Determine the context to use based on the first hit in this chain:

    1. Use the `--context` command-line flag if it exists.
    1. Use the `current-context` from the merged kubeconfig files.

   An empty context is allowed at this point.

1. Determine the cluster and user. At this point, there might or might not be a context.
   Determine the cluster and user based on the first hit in this chain,
   which is run twice: once for user and once for cluster:

   1. Use a command-line flag if it exists: `--user` or `--cluster`.
   1. If the context is non-empty, take the user or cluster from the context.

   The user and cluster can be empty at this point.

1. Determine the actual cluster information to use. At this point, there might or
   might not be cluster information.
   Build each piece of the cluster information based on this chain; the first hit wins:

   1. Use command line flags if they exist: `--server`, `--certificate-authority`, `--insecure-skip-tls-verify`.
   1. If any cluster information attributes exist from the merged kubeconfig files, use them.
   1. If there is no server location, fail.

1. Determine the actual user information to use. Build user information using the same
   rules as cluster information, except allow only one authentication
   technique per user:

   1. Use command line flags if they exist: `--client-certificate`, `--client-key`, `--username`, `--password`, `--token`.
   1. Use the `user` fields from the merged kubeconfig files.
   1. If there are two conflicting techniques, fail.

1. For any information still missing, use default values and potentially
   prompt for authentication information.
>>>

----- UNIT 8 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: list
Context before:
```shell
kubectl config --kubeconfig=config-demo set-credentials developer --client-certificate=fake-cert-file --client-key=fake-key-seefile
kubectl config --kubeconfig=config-demo set-credentials experimenter --username=exp --password=some-password
```
UNIT TEXT:
<<<
Note:
- To delete a user you can run `kubectl --kubeconfig=config-demo config unset users.<name>`
- To remove a cluster, you can run `kubectl --kubeconfig=config-demo config unset clusters.<name>`
- To remove a context, you can run `kubectl --kubeconfig=config-demo config unset contexts.<name>`
>>>
Context after:
Add context details to your configuration file:

----- UNIT 9 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Resource types
Type: table
Context before:
(This output can be retrieved from `kubectl api-resources`, and was accurate as of Kubernetes 1.19.1.)
UNIT TEXT:
<<<
| NAME | SHORTNAMES | APIGROUP | NAMESPACED | KIND |
|---|---|---|---|---|
| `bindings` | | | true | Binding |
| `componentstatuses` | `cs` | | false | ComponentStatus |
| `configmaps` | `cm` | | true | ConfigMap |
| `endpoints` | `ep` | | true | Endpoints |
| `events` | `ev` | | true | Event |
| `limitranges` | `limits` | | true | LimitRange |
| `namespaces` | `ns` | | false | Namespace |
| `nodes` | `no` | | false | Node |
| `persistentvolumeclaims` | `pvc` | | true | PersistentVolumeClaim |
| `persistentvolumes` | `pv` | | false | PersistentVolume |
| `pods` | `po` | | true | Pod |
| `podtemplates` | | | true | PodTemplate |
| `replicationcontrollers` | `rc` | | true | ReplicationController |
| `resourcequotas` | `quota` | | true | ResourceQuota |
| `secrets` | | | true | Secret |
| `serviceaccounts` | `sa` | | true | ServiceAccount |
| `services` | `svc` | | true | Service |
| `mutatingwebhookconfigurations` | | admissionregistration.k8s.io | false | MutatingWebhookConfiguration |
| `validatingwebhookconfigurations` | | admissionregistration.k8s.io | false | ValidatingWebhookConfiguration |
| `customresourcedefinitions` | `crd,crds` | apiextensions.k8s.io | false | CustomResourceDefinition |
| `apiservices` | | apiregistration.k8s.io | false | APIService |
| `controllerrevisions` | | apps | true | ControllerRevision |
| `daemonsets` | `ds` | apps | true | DaemonSet |
| `deployments` | `deploy` | apps | true | Deployment |
| `replicasets` | `rs` | apps | true | ReplicaSet |
| `statefulsets` | `sts` | apps | true | StatefulSet |
| `tokenreviews` | | authentication.k8s.io | false | TokenReview |
| `localsubjectaccessreviews` | | authorization.k8s.io | true | LocalSubjectAccessReview |
| `selfsubjectaccessreviews` | | authorization.k8s.io | false | SelfSubjectAccessReview |
| `selfsubjectrulesreviews` | | authorization.k8s.io | false | SelfSubjectRulesReview |
| `subjectaccessreviews` | | authorization.k8s.io | false | SubjectAccessReview |
| `horizontalpodautoscalers` | `hpa` | autoscaling | true | HorizontalPodAutoscaler |
| `cronjobs` | `cj` | batch | true | CronJob |
| `jobs` | | batch | true | Job |
| `certificatesigningrequests` | `csr` | certificates.k8s.io | false | CertificateSigningRequest |
| `leases` | | coordination.k8s.io | true | Lease |
| `endpointslices` | | discovery.k8s.io | true | EndpointSlice |
| `events` | `ev` | events.k8s.io | true | Event |
| `ingresses` | `ing` | extensions | true | Ingress |
| `flowschemas` | | flowcontrol.apiserver.k8s.io | false | FlowSchema |
| `prioritylevelconfigurations` | | flowcontrol.apiserver.k8s.io | false | PriorityLevelConfiguration |
| `ingressclasses` | | networking.k8s.io | false | IngressClass |
| `ingresses` | `ing` | networking.k8s.io | true | Ingress |
| `networkpolicies` | `netpol` | networking.k8s.io | true | NetworkPolicy |
| `runtimeclasses` | | node.k8s.io | false | RuntimeClass |
| `poddisruptionbudgets` | `pdb` | policy | true | PodDisruptionBudget |
| `podsecuritypolicies` | `psp` | policy | false | PodSecurityPolicy |
| `clusterrolebindings` | | rbac.authorization.k8s.io | false | ClusterRoleBinding |
| `clusterroles` | | rbac.authorization.k8s.io | false | ClusterRole |
| `rolebindings` | | rbac.authorization.k8s.io | true | RoleBinding |
| `roles` | | rbac.authorization.k8s.io | true | Role |
| `priorityclasses` | `pc` | scheduling.k8s.io | false | PriorityClass |
| `csidrivers` | | storage.k8s.io | false | CSIDriver |
| `csinodes` | | storage.k8s.io | false | CSINode |
| `storageclasses` | `sc` | storage.k8s.io | false | StorageClass |
| `volumeattachments` | | storage.k8s.io | false | VolumeAttachment |
>>>

----- UNIT 10 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
You can think of plugins as a means to build more complex functionality on top
of the existing kubectl commands:
UNIT TEXT:
<<<
```shell
cat ./kubectl-whoami
```
>>>
Context after:
The next few examples assume that you already made `kubectl-whoami` have
the following contents:

----- UNIT 11 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Upgrading and rolling back etcd clusters
Type: list
Context before:
As of Kubernetes v1.13.0, etcd2 is no longer supported as a storage backend for
new or existing Kubernetes clusters. The timeline for Kubernetes support for
etcd2 and etcd3 is as follows:
UNIT TEXT:
<<<
- Kubernetes v1.0: etcd2 only
- Kubernetes v1.5.1: etcd3 support added, new clusters still default to etcd2
- Kubernetes v1.6.0: new clusters created with `kube-up.sh` default to etcd3,
                     and `kube-apiserver` defaults to etcd3
- Kubernetes v1.9.0: deprecation of etcd2 storage backend announced
- Kubernetes v1.13.0: etcd2 storage backend removed, `kube-apiserver` will
                      refuse to start with `--storage-backend=etcd2`, with the
                      message `etcd2 is no longer a supported storage backend`
>>>
Context after:
Before upgrading a v1.12.x kube-apiserver using `--storage-backend=etcd2` to
v1.13.x, etcd v2 data must be migrated to the v3 storage backend and
kube-apiserver invocations must be changed to use `--storage-backend=etcd3`.

----- UNIT 12 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Custom columns > Examples
Type: paragraph
Context before:
```shell
kubectl get pods <pod-name> -o custom-columns=NAME:.metadata.name,RSRC:.metadata.resourceVersion
```
UNIT TEXT:
<<<
Template file:
>>>
Context after:
```shell
kubectl get pods <pod-name> -o custom-columns-file=template.txt
```

----- UNIT 13 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: code_block
Context before:
The output shows merged information from all the files listed in your `KUBECONFIG`
environment variable. In particular, notice that the merged information has the
`dev-ramp-up` context from the `config-demo-2` file and the three contexts from
the `config-demo` file:
UNIT TEXT:
<<<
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
>>>
Context after:
For more information about how kubeconfig files are merged, see
[Organizing Cluster Access Using kubeconfig Files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: reference/kubectl/kubectl.md
Section: kubectl > Synopsis
Type: paragraph
Context before:
kubectl controls the Kubernetes cluster manager.
UNIT TEXT:
<<<
Find more information at: https://kubernetes.io/docs/reference/kubectl/overview/
>>>
Context after:
```
kubectl [flags]
```

----- UNIT 16 -----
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

----- UNIT 17 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Server-side columns > Examples
Type: code_block
Context before:
The output is similar to:
UNIT TEXT:
<<<
```
NAME       AGE
pod-name   1m
```
>>>

----- UNIT 18 -----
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

----- UNIT 19 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Server-side columns > Examples
Type: paragraph
UNIT TEXT:
<<<
To print information about the status of a pod, use a command like the following:
>>>
Context after:
```shell
kubectl get pods <pod-name> --server-print=false
```

----- UNIT 20 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax
Type: table
Context before:
Depending on the `kubectl` operation, the following output formats are supported:
UNIT TEXT:
<<<
Output format | Description
--------------| -----------
`-o custom-columns=<spec>` | Print a table using a comma separated list of [custom columns](#custom-columns).
`-o custom-columns-file=<filename>` | Print a table using the [custom columns](#custom-columns) template in the `<filename>` file.
`-o json` | Output a JSON formatted API object.
`-o jsonpath=<template>` | Print the fields defined in a [jsonpath](/docs/reference/kubectl/jsonpath/) expression.
`-o jsonpath-file=<filename>` | Print the fields defined by the [jsonpath](/docs/reference/kubectl/jsonpath/) expression in the `<filename>` file.
`-o name` | Print only the resource name and nothing else.
`-o wide` | Output in the plain-text format with any additional information. For pods, the node name is included.
`-o yaml` | Output a YAML formatted API object.
>>>

----- UNIT 21 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Formatting output > Syntax
Type: code_block
UNIT TEXT:
<<<
```shell
kubectl [command] [TYPE] [NAME] -o <output_format>
```
>>>
Context after:
Depending on the `kubectl` operation, the following output formats are supported:

----- UNIT 22 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: code_block
Context before:
Running the above command gives you an output containing the user for the
current context in your KUBECONFIG file:
UNIT TEXT:
<<<
```shell
# make the file executable
sudo chmod +x ./kubectl-whoami

# and move it into your PATH
sudo mv ./kubectl-whoami /usr/local/bin

kubectl whoami
Current user: plugins-user
```
>>>

----- UNIT 23 -----
Page: tasks/configure-pod-container/configure-gmsa.md
Section: Configure GMSA for Windows Pods and containers > Before you begin > Install webhooks to validate GMSA users
Type: paragraph
UNIT TEXT:
<<<
Two webhooks need to be configured on the Kubernetes cluster to populate and validate GMSA credential spec references at the Pod or container level:
>>>
Context after:
1. A mutating webhook that expands references to GMSAs (by name from a Pod specification) into the full credential spec in JSON form within the Pod spec.

1. A validating webhook ensures all references to GMSAs are authorized to be used by the Pod service account.

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Merging kubeconfig files
Type: paragraph
Context before:
```shell
kubectl config view
```
UNIT TEXT:
<<<
As described previously, the output might be from a single kubeconfig file,
or it might be the result of merging several kubeconfig files.
>>>
Context after:
Here are the rules that `kubectl` uses when it merges kubeconfig files:

----- UNIT 26 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
cat ./kubectl-whoami
```
UNIT TEXT:
<<<
The next few examples assume that you already made `kubectl-whoami` have
the following contents:
>>>
Context after:
```shell
#!/bin/bash

# this plugin makes use of the `kubectl config` command in order to output
# information about the current user, based on the currently selected context
kubectl config view --template='{{ range .contexts }}{{ if eq .name "'$(kubectl config current-context)'" }}Current user: {{ printf "%s\n" .context.user }}{{ end }}{{ end }}'
```

----- UNIT 27 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
#!/bin/sh

# this plugin prints the words "hello world"
echo "hello world"
```
UNIT TEXT:
<<<
With a plugin written, let's make it executable:
>>>
Context after:
```bash
chmod a+x ./kubectl-hello

# and move it to a location in our PATH
sudo mv ./kubectl-hello /usr/local/bin
sudo chown root:root /usr/local/bin

# You have now created and "installed" a kubectl plugin.
# You can begin using this plugin by invoking it from kubectl as if it were a regular command
kubectl hello
```

----- UNIT 28 -----
Page: setup/production-environment/tools/kubeadm/kubelet-integration.md
Section: Configuring each kubelet in your cluster using kubeadm > The kubelet drop-in file for systemd
Type: list
Context before:
This file specifies the default locations for all of the files managed by kubeadm for the kubelet.
UNIT TEXT:
<<<
- The KubeConfig file to use for the TLS Bootstrap is `/etc/kubernetes/bootstrap-kubelet.conf`,
  but it is only used if `/etc/kubernetes/kubelet.conf` does not exist.
- The KubeConfig file with the unique kubelet identity is `/etc/kubernetes/kubelet.conf`.
- The file containing the kubelet's ComponentConfig is `/var/lib/kubelet/config.yaml`.
- The dynamic environment file that contains `KUBELET_KUBEADM_ARGS` is sourced from `/var/lib/kubelet/kubeadm-flags.env`.
- The file that can contain user-specified flag overrides with `KUBELET_EXTRA_ARGS` is sourced from
  `/etc/default/kubelet` (for DEBs), or `/etc/sysconfig/kubelet` (for RPMs). `KUBELET_EXTRA_ARGS`
  is last in the flag chain and has the highest priority in the event of conflicting settings.
>>>

----- UNIT 29 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Common operations
Type: paragraph
UNIT TEXT:
<<<
Use the following set of examples to help you familiarize yourself with running the commonly used `kubectl` operations:
>>>
Context after:
`kubectl apply` - Apply or Update a resource from a file or stdin.

----- UNIT 30 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: code_block
UNIT TEXT:
<<<
```shell
$Env:KUBECONFIG=("config-demo;config-demo-2")
```
>>>
Context after:
In your `config-exercise` directory, enter this command:

----- UNIT 31 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Examples: Creating and using plugins
Type: paragraph
Context before:
```shell
#!/bin/bash

# this plugin makes use of the `kubectl config` command in order to output
# information about the current user, based on the currently selected context
kubectl config view --template='{{ range .contexts }}{{ if eq .name "'$(kubectl config current-context)'" }}Current user: {{ printf "%s\n" .context.user }}{{ end }}{{ end }}'
```
UNIT TEXT:
<<<
Running the above command gives you an output containing the user for the
current context in your KUBECONFIG file:
>>>
Context after:
```shell
# make the file executable
sudo chmod +x ./kubectl-whoami

# and move it into your PATH
sudo mv ./kubectl-whoami /usr/local/bin

kubectl whoami
Current user: plugins-user
```

----- UNIT 32 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Context
Type: paragraph
Context before:
A *context* element in a kubeconfig file is used to group access parameters
under a convenient name. Each context has three parameters: cluster, namespace, and user.
By default, the `kubectl` command-line tool uses parameters from
the *current context* to communicate with the cluster.
UNIT TEXT:
<<<
To choose the current context:
>>>
Context after:
```
kubectl config use-context
```

----- UNIT 33 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap > (optional) Write init kubelet configuration
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. To make dynamic kubelet configuration work, flag `--dynamic-config-dir=/var/lib/kubelet/config/dynamic` should be specified in `/etc/systemd/system/kubelet.service.d/10-kubeadm.conf`
>>>

----- UNIT 34 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects > Syntax > Example
Type: paragraph
UNIT TEXT:
<<<
To print a list of pods sorted by name, you run:
>>>
Context after:
```shell
kubectl get pods --sort-by=.metadata.name
```

----- UNIT 35 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Resource types
Type: paragraph
Context before:
The following table includes a list of all the supported resource types and their abbreviated aliases.
UNIT TEXT:
<<<
(This output can be retrieved from `kubectl api-resources`, and was accurate as of Kubernetes 1.19.1.)
>>>
Context after:
| NAME | SHORTNAMES | APIGROUP | NAMESPACED | KIND |
|---|---|---|---|---|
| `bindings` | | | true | Binding |
| `componentstatuses` | `cs` | | false | ComponentStatus |
| `configmaps` | `cm` | | true | ConfigMap |
| `endpoints` | `ep` | | true | Endpoints |
| `events` | `ev` | | true | Event |
| `limitranges` | `limits` | | true | LimitRange |
| `namespaces` | `ns` | | false | Namespace |
| `nodes` | `no` | | false | Node |
| `persistentvolumeclaims` | `pvc` | | true | PersistentVolumeClaim |
| `persistentvolumes` | `pv` | | false | PersistentVolume |
| `pods` | `po` | | true | Pod |
| `podte

----- UNIT 36 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How apply calculates differences and merges changes > Merging changes to primitive fields
Type: table
Context before:
Note:
`-` is used for "not applicable" because the value is not used.
UNIT TEXT:
<<<
| Field in object configuration file | Field in live object configuration | Field in last-applied-configuration | Action |
|-------------------------------------|------------------------------------|-------------------------------------|-------------------------------------------|
| Yes | Yes | - | Set live to configuration file value. |
| Yes | No | - | Set live to local configuration. |
| No | - | Yes | Clear from live configuration. |
| No | - | No | Do nothing. Keep live value. |
>>>

----- UNIT 37 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Set the KUBECONFIG environment variable > Windows PowerShell
Type: paragraph
Context before:
```shell
$Env:KUBECONFIG=("config-demo;config-demo-2")
```
UNIT TEXT:
<<<
In your `config-exercise` directory, enter this command:
>>>
Context after:
```shell
kubectl config view
```

----- UNIT 38 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Syntax
Type: paragraph
UNIT TEXT:
<<<
Use the following syntax to run `kubectl` commands from your terminal window:
>>>
Context after:
```shell
kubectl [command] [TYPE] [NAME] [flags]
```

----- UNIT 39 -----
Page: reference/kubectl/overview.md
Section: Overview of kubectl > Output options > Sorting list objects > Syntax
Type: code_block
UNIT TEXT:
<<<
```shell
kubectl [command] [TYPE] [NAME] --sort-by=<jsonpath_exp>
```
>>>

----- UNIT 40 -----
Page: tasks/tools/_index.md
Section: Install Tools > kubectl
Type: paragraph
Context before:
<a class="btn btn-primary" href="/docs/tasks/tools/install-kubectl/" role="button" aria-label="View kubectl Install and Set Up Guide">View kubectl Install and Set Up Guide</a>
UNIT TEXT:
<<<
You can also read the
[`kubectl` reference documentation](/docs/reference/kubectl/).
>>>

Now answer with 40 JSON lines, n = 1..40.