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
You will label 29 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 29 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_029", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_029". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kubeadm upgrade node phases support was introduced in v1.15.0.
Old value: v1.15.0
New value: v1.18.0

WHAT THE INCOMING DOCUMENT SAYS
~~~~
For the change effective in Kubernetes v1.21, kubeadm upgrade node phase support is listed as available beginning with v1.18.0 rather than v1.15.0. The phases are intended for use as part of a supported kubeadm upgrade, after the cluster's control-plane upgrade has completed. A worker node upgrade updates local kubelet configuration and related files; it does not independently upgrade the API server.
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
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Before you begin
Type: paragraph
UNIT TEXT:
<<<
You should be familiar with [PKI certificates and requirements in Kubernetes](/docs/setup/best-practices/certificates/).
>>>

----- UNIT 3 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > How it works
Type: paragraph
Context before:
ady` state
  - The control plane is healthy
- Enforces the version skew policies.
- Makes sure the control plane images are available or available to pull to the machine.
- Generates replacements and/or uses user supplied overwrites if component configs require version upgrades.
- Upgrades the control plane components or rollbacks if any of them fails to come up.
- Applies the new `kube-dns` and `kube-proxy` manifests and makes sure that all necessary RBAC rules are created.
- Creates new certificate and key files of the API server and backs up old files if they're about to expire in 180 days.
UNIT TEXT:
<<<
`kubeadm upgrade node` does the following on additional control plane nodes:
>>>
Context after:
- Fetches the kubeadm `ClusterConfiguration` from the cluster.
- Optionally backups the kube-apiserver certificate.
- Upgrades the static Pod manifests for the control plane components.
- Upgrades the kubelet configuration for this node.

----- UNIT 4 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade guidance
Type: paragraph
Context before:
In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
automatically renew the kubeadm managed certificates on this node, including those stored in kubeconfig files.
To opt-out, it is possible to pass the flag `--certificate-renewal=false`. For more details about certificate
renewal see the [certificate management documentation](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).
UNIT TEXT:
<<<
Note:
The commands `kubeadm upgrade apply` and `kubeadm upgrade plan` have a legacy `--config`
flag which makes it possible to reconfigure the cluster, while performing planning or upgrade of that particular
control-plane node. Please be aware that the upgrade workflow was not designed for this scenario and there are
reports of unexpected results.
>>>

----- UNIT 5 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.15" state="stable"]]
UNIT TEXT:
<<<
Client certificates generated by [kubeadm](/docs/reference/setup-tools/kubeadm/) expire after 1 year. This page explains how to manage certificate renewals with kubeadm.
>>>

----- UNIT 6 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > External CA mode
Type: paragraph
Context before:
Instead, run the controller-manager standalone with `--controllers=csrsigner` and
point to the CA certificate and key.
UNIT TEXT:
<<<
[PKI certificates and requirements](/docs/setup/best-practices/certificates/) includes guidance on
setting up a cluster to use an external CA.
>>>

----- UNIT 7 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/) if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
>>>

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > Upgrading control plane nodes > Call "kubeadm upgrade"
Type: paragraph
Context before:
- Upgrade kubeadm:
UNIT TEXT:
<<<
# replace x in [[skew]].x-00 with the latest patch version
    apt-mark unhold kubeadm && \
    apt-get update && apt-get install -y kubeadm=[[skew]].x-00 && \
    apt-mark hold kubeadm
    -
    # since apt-get version 1.1 you can also use the following method
    apt-get update && \
    apt-get install -y --allow-change-held-packages kubeadm=[[skew]].x-00

    # replace x in [[skew]].x-0 with the latest patch version
    yum install -y kubeadm-[[skew]].x-0 --disableexcludes=kubernetes
>>>
Context after:
- Verify that the download works and has the expected version:

    ```shell
    kubeadm version
    ```

- Verify the upgrade plan:

    ```shell
    kubeadm upgrade plan
    ```

    This command checks that your cluster can be upgraded, and fetches the versions you can upgrade to.
    It also shows a table with the component config version states.

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/kubeadm-reset.md
Section: kubeadm reset > Reset workflow
Type: paragraph
Context before:
`kubeadm reset` is responsible for cleaning up a node local file system from files that were created using
the `kubeadm init` or `kubeadm join` commands. For control-plane nodes `reset` also removes the local stacked
etcd member of this node from the etcd cluster and also removes this node's information from the kubeadm
`ClusterStatus` object. `ClusterStatus` is a kubeadm managed Kubernetes API object that holds a list of kube-apiserver endpoints.
UNIT TEXT:
<<<
`kubeadm reset phase` can be used to execute the separate phases of the above workflow.
To skip a list of phases you can use the `--skip-phases` flag, which works in a similar way to
the `kubeadm join` and `kubeadm init` phase runners.
>>>

----- UNIT 11 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade guidance
Type: paragraph
UNIT TEXT:
<<<
The steps for performing a upgrade using kubeadm are outlined in [this document](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
For older versions of kubeadm, please refer to older documentation sets of the Kubernetes website.
>>>
Context after:
You can use `kubeadm upgrade diff` to see the changes that would be applied to static pod manifests.

----- UNIT 12 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How to create objects
Type: paragraph
Context before:
Note:
Add the `-R` flag to recursively process directories.
UNIT TEXT:
<<<
Here's an example of an object configuration file:
>>>
Context after:
[[codenew file="application/simple_deployment.yaml"]]

----- UNIT 13 -----
Page: concepts/cluster-administration/system-logs.md
Section: System Logs > Klog > JSON log format
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="alpha"]]
UNIT TEXT:
<<<
Warning:
JSON output does not support many standard klog flags. For list of unsupported klog flags, see the [Command line tool reference](/docs/reference/command-line-tools-reference/).
>>>
Context after:
Not all logs are guaranteed to be written in JSON format (for example, during process start). If you intend to parse logs, make sure you can handle log lines that are not JSON as well.

----- UNIT 14 -----
Page: setup/production-environment/tools/kops.md
Section: Installing Kubernetes with kops > Creating a cluster > (1/5) Install kops > Installation
Type: paragraph
Context before:
```shell
$(curl -s https://api.github.com/repos/kubernetes/kops/releases/latest | grep tag_name | cut -d '"' -f 4)
```
UNIT TEXT:
<<<
For example, to download kops version v1.15.0 type:
>>>
Context after:
```shell
curl -LO  https://github.com/kubernetes/kops/releases/download/1.15.0/kops-darwin-amd64
```

----- UNIT 15 -----
Page: tasks/administer-cluster/out-of-resource.md
Section: Configure Out of Resource Handling > Reclaiming node level resources > Without `imagefs`
Type: paragraph
UNIT TEXT:
<<<
If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space in the following order:
>>>
Context after:
1. Delete dead Pods and their containers
1. Delete all unused images

----- UNIT 16 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: code_block
Context before:
You can use the `check-expiration` subcommand to check when certificates expire:
UNIT TEXT:
<<<
```
kubeadm certs check-expiration
```
>>>
Context after:
The output is similar to this:

----- UNIT 17 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade node
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_upgrade_node.md"]]
>>>

----- UNIT 18 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a Kubernetes cluster to a newer version
>>>

----- UNIT 19 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: paragraph
UNIT TEXT:
<<<
You can use the `check-expiration` subcommand to check when certificates expire:
>>>
Context after:
```
kubeadm certs check-expiration
```

----- UNIT 20 -----
Page: tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md
Section: Upgrading Windows nodes
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.18" state="beta"]]
UNIT TEXT:
<<<
This page explains how to upgrade a Windows node [created with kubeadm](/docs/tasks/administer-cluster/kubeadm/adding-windows-nodes).
>>>

----- UNIT 21 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > Upgrading control plane nodes > Call "kubeadm upgrade"
Type: paragraph
Context before:
- Verify that the download works and has the expected version:

    ```shell
    kubeadm version
    ```

- Verify the upgrade plan:

    ```shell
    kubeadm upgrade plan
    ```

    This command checks that your cluster can be upgraded, and fetches the versions you can upgrade to.
    It also shows a table with the component config version states.
UNIT TEXT:
<<<
Note:
`kubeadm upgrade` also automatically renews the certificates that it manages on this node.
To opt-out of certificate renewal the flag `--certificate-renewal=false` can be used.
For more information see the [certificate management guide](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).
>>>
Context after:
Note:
If `kubeadm upgrade plan` shows any component configs that require manual upgrade, users must provide
a config file with replacement configs to `kubeadm upgrade apply` via the `--config` command line flag.
Failing to do so will cause `kubeadm upgrade apply` to exit with an error and not perform an upgrade.

----- UNIT 22 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
Context before:
This feature is designed for addressing the simplest use cases;
if you don't have specific requirements on certificate renewal and perform Kubernetes version upgrades regularly (less than 1 year in between each upgrade), kubeadm will take care of keeping your cluster up to date and reasonably secure.
UNIT TEXT:
<<<
Note:
It is a best practice to upgrade your cluster frequently in order to stay secure.
>>>
Context after:
If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.

----- UNIT 23 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
UNIT TEXT:
<<<
kubeadm renews all the certificates during control plane [upgrade](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
>>>
Context after:
This feature is designed for addressing the simplest use cases;
if you don't have specific requirements on certificate renewal and perform Kubernetes version upgrades regularly (less than 1 year in between each upgrade), kubeadm will take care of keeping your cluster up to date and reasonably secure.

----- UNIT 24 -----
Page: tasks/access-application-cluster/configure-access-multiple-clusters.md
Section: Configure Access to Multiple Clusters > Define clusters, users, and contexts
Type: paragraph
Context before:
```shell
kubectl config --kubeconfig=config-demo use-context exp-scratch
```
UNIT TEXT:
<<<
Now any `kubectl` command you give will apply to the default namespace of
the `scratch` cluster. And the command will use the credentials of the user
listed in the `exp-scratch` context.
>>>
Context after:
View configuration associated with the new current context, `exp-scratch`.

----- UNIT 25 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md
Section: kubeadm upgrade phase > What's next
Type: list
UNIT TEXT:
<<<
* [kubeadm init](/docs/reference/setup-tools/kubeadm/kubeadm-init/) to bootstrap a Kubernetes control-plane node
* [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) to connect a node to the cluster
* [kubeadm reset](/docs/reference/setup-tools/kubeadm/kubeadm-reset/) to revert any changes made to this host by `kubeadm init` or `kubeadm join`
* [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/) to upgrade a kubeadm node
* [kubeadm alpha](/docs/reference/setup-tools/kubeadm/kubeadm-alpha/) to try experimental functionality
>>>

----- UNIT 26 -----
Page: setup/production-environment/tools/kops.md
Section: Installing Kubernetes with kops > Creating a cluster > (1/5) Install kops > Installation
Type: paragraph
Context before:
```shell
sudo mv kops-darwin-amd64 /usr/local/bin/kops
```
UNIT TEXT:
<<<
You can also install kops using [Homebrew](https://brew.sh/).
>>>
Context after:
```shell
brew update && brew install kops
```

----- UNIT 27 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade
Type: paragraph
UNIT TEXT:
<<<
`kubeadm upgrade` is a user-friendly command that wraps complex upgrading logic
behind one command, with support for both planning an upgrade and actually performing it.
>>>

----- UNIT 28 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > Upgrading control plane nodes > Call "kubeadm upgrade"
Type: paragraph
UNIT TEXT:
<<<
**For the first control plane node**
>>>
Context after:
- Upgrade kubeadm:

----- UNIT 29 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > Upgrading control plane nodes > Call "kubeadm upgrade"
Type: code_block
Context before:
Same as the first control plane node but use:
UNIT TEXT:
<<<
```
sudo kubeadm upgrade node
```
>>>
Context after:
instead of:

Now answer with 29 JSON lines, n = 1..29.