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
You will label 16 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 16 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_003", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_003". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: kubeadm upgrade node phases support was introduced in v1.15.0.
Old value: v1.15.0
New value: v1.17.0

WHAT THE INCOMING DOCUMENT SAYS
~~~~
Support for `kubeadm upgrade node` phases was introduced in v1.17.0. In that
release the feature is preliminary: only the `node` sub-command exposes phases,
and phases for other sub-commands such as `apply` are not provided.
~~~~

----- UNIT 1 -----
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

----- UNIT 2 -----
Page: concepts/services-networking/dns-pod-service.md
Section: DNS for Services and Pods > Pods > Pod's DNS Config
Type: code_block
Context before:
For IPv6 setup, search path and name server should be setup like this:
UNIT TEXT:
<<<
```shell
kubectl exec -it dns-example -- cat /etc/resolv.conf
```
>>>
Context after:
The output is similar to this:

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade guidance
Type: paragraph
Context before:
You can use `kubeadm upgrade diff` to see the changes that would be applied to static pod manifests.
UNIT TEXT:
<<<
To use kube-dns with upgrades in Kubernetes v1.13.0 and later please follow [this guide](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon).
>>>
Context after:
In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
automatically renew the kubeadm managed certificates on this node, including those stored in kubeconfig files.
To opt-out, it is possible to pass the flag `--certificate-renewal=false`. For more details about certificate
renewal see the [certificate management documentation](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs).

----- UNIT 4 -----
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

----- UNIT 7 -----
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
curl -LO  https://github.com/kubernetes/kops/releases/download/1.15.0/kops-linux-amd64
```

----- UNIT 8 -----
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

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md
Section: kubeadm upgrade phase
Type: paragraph
UNIT TEXT:
<<<
In v1.15.0, kubeadm introduced preliminary support for `kubeadm upgrade node` phases.
Phases for other `kubeadm upgrade` sub-commands such as `apply`, could be added in the
following releases.
>>>

----- UNIT 10 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > External CA mode
Type: paragraph
Context before:
It is also possible to provide just the `ca.crt` file and not the
`ca.key` file (this is only available for the root CA file, not other cert pairs).
If all other certificates and kubeconfig files are in place, kubeadm recognizes
this condition and activates the "External CA" mode. kubeadm will proceed without the
CA key on disk.
UNIT TEXT:
<<<
Instead, run the controller-manager standalone with `--controllers=csrsigner` and
point to the CA certificate and key.
>>>
Context after:
[PKI certificates and requirements](/docs/setup/best-practices/certificates/) includes guidance on
setting up a cluster to use an external CA.

----- UNIT 11 -----
Page: tasks/administer-cluster/kubeadm/upgrading-windows-nodes.md
Section: Upgrading Windows nodes > Upgrading worker nodes > Upgrade the kubelet configuration
Type: list
UNIT TEXT:
<<<
1. From the Windows node, call the following command to sync new kubelet configuration:

    ```powershell
    kubeadm upgrade node
    ```
>>>

----- UNIT 12 -----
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

----- UNIT 13 -----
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

----- UNIT 14 -----
Page: reference/setup-tools/kubeadm/kubeadm-upgrade.md
Section: kubeadm upgrade > kubeadm upgrade apply
Type: paragraph
UNIT TEXT:
<<<
[[include "generated/kubeadm_upgrade_apply.md"]]
>>>

----- UNIT 15 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > Upgrading control plane nodes > Call "kubeadm upgrade"
Type: paragraph
Context before:
 was upgraded to "v[[skew]].x". Enjoy!

    [upgrade/kubelet] Now that your control plane is upgraded, please proceed with upgrading your kubelets if you haven't already done so.
    ```

- Manually upgrade your CNI provider plugin.

    Your Container Network Interface (CNI) provider may have its own upgrade instructions to follow.
    Check the [addons](/docs/concepts/cluster-administration/addons/) page to
    find your CNI provider and see whether additional upgrade steps are required.

    This step is not required on additional control plane nodes if the CNI provider runs as a DaemonSet.
UNIT TEXT:
<<<
**For the other control plane nodes**
>>>
Context after:
Same as the first control plane node but use:

----- UNIT 16 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
Context before:
If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
UNIT TEXT:
<<<
Warning:
Prior to kubeadm version 1.17 there is a [bug](https://github.com/kubernetes/kubeadm/issues/1818)
where the default value for `--certificate-renewal` is `false` for the `kubeadm upgrade node`
command. In that case, you should explicitly set `--certificate-renewal=true`.
>>>

Now answer with 16 JSON lines, n = 1..16.